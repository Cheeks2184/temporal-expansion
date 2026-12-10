"""Enclose the eight full-draw cluster controls, checkpointing complete lenses."""
import argparse
import hashlib
import json
import os
from pathlib import Path

import flint
from flint import arb, ctx

from . import cluster_hermite_panel, cluster_mass_enclosure
from .cluster_hermite_panel import HermiteBins, controls
from .cluster_mass_enclosure import draw_bounds, native_lenses, verified_constants
from .cluster_native_mass_tables import HOLDOUTS, native_output
from .cluster_reference_likelihood import MANIFEST, trained_background


SCALE = 10**9


def digest(data):
    return hashlib.sha256(data).hexdigest()


def lens_result(draws, observations, moments, cal, constants):
    sums = [[arb(0), arb(0)] for _ in cal]
    work = 0
    tolerance = arb('0.01')/12
    for fields in draws:
        method = HermiteBins()
        bounds, _ = draw_bounds(fields, observations, cal, moments, constants,
                                refinement=method, splits=120, stop_width=tolerance)
        work += method.evaluated
        for acc, (lo, hi) in zip(sums, bounds, strict=True):
            acc[0] += lo
            acc[1] += hi
    # Scale the outward log endpoints to integers for exact cross-lens addition.
    logs = []
    for lo, hi in sums:
        lower = None
        if lo > 0:
            lower = int(((lo/len(draws)).log().lower()*SCALE).floor().unique_fmpz())
        upper = int(((hi/len(draws)).log().upper()*SCALE).ceil().unique_fmpz())
        logs.append([lower, upper])
    return {'log_bounds_billionths': logs, 'bin_evaluations': work}


def read_or_compute(path, identity, compute):
    if path.exists():
        record = json.loads(path.read_text())
        body = record['body']
        if (record['sha256'] != digest(json.dumps(body, sort_keys=True).encode())
                or body['identity'] != identity):
            raise ValueError(f"Checkpoint identity or checksum mismatch: {path}")
        return body['result']
    result = compute()
    body = {'identity': identity, 'result': result}
    record = {'body': body, 'sha256': digest(json.dumps(body, sort_keys=True).encode())}
    # An interrupted write leaves the previous completed lens recoverable.
    temporary = path.with_suffix(f'.{os.getpid()}.tmp')
    temporary.write_text(json.dumps(record, indent=2, sort_keys=True)+'\n')
    temporary.replace(path)
    return result


def run(release, native, directory):
    constants = verified_constants(release)
    directory.mkdir(parents=True, exist_ok=True)
    common = {
        'sources': {p.name: digest(p.read_bytes()) for p in
                    map(Path, (__file__, cluster_mass_enclosure.__file__, cluster_hermite_panel.__file__))},
        'native': digest(native.read_bytes()), 'manifest': digest(MANIFEST.read_bytes()),
        'python_flint': flint.__version__, 'flint': flint.__FLINT_VERSION__,
        'precision': ctx.prec, 'series_cap': ctx.cap, 'holdouts': [list(v) for v in HOLDOUTS],
    }
    passed = True
    for endpoint in ('vacuum', 'induced'):
        rows = native_output(native, release, trained_background(endpoint), '--lens-geometry', [])
        geometry = digest(('\n'.join(rows)+'\n').encode())
        totals = [[0, 0] for _ in HOLDOUTS]
        work = 0
        for index, (name, obs, moments, cal, draws) in enumerate(
                native_lenses(release, native, endpoint, rows=rows)):
            identity = dict(common, geometry=geometry, endpoint=endpoint, lens=name,
                            index=index, draws=len(draws))
            path = directory/f'{endpoint}-{index:02d}.json'
            result = read_or_compute(path, identity,
                                     lambda: lens_result(draws, obs, moments, cal, constants))
            for acc, (lo, hi) in zip(totals, result['log_bounds_billionths'], strict=True):
                acc[0] = None if lo is None or acc[0] is None else acc[0]+lo
                acc[1] += hi
            work += result['bin_evaluations']
            print(endpoint, name, len(draws), result, flush=True)
        for holdout, (lo, hi) in zip(HOLDOUTS, totals, strict=True):
            width = None if lo is None else hi-lo
            print(endpoint, holdout, 'joint log in billionths', lo, hi, 'width', width,
                  'shared bin evaluations', work, flush=True)
            passed &= width is not None and width < SCALE//100
    return passed


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('release', type=Path)
    parser.add_argument('native', type=Path)
    parser.add_argument('directory', type=Path, help='persistent lens checkpoint directory')
    args = parser.parse_args()
    ctx.prec, ctx.cap = 112, 6
    controls()
    raise SystemExit(0 if run(args.release, args.native, args.directory) else 1)
