"""Compare registered cryogenic coincidence combs and audit the two scope files."""
import argparse
import gzip
import hashlib
import json
import math
from pathlib import Path
from statistics import median

DATA = Path(__file__).resolve().parents[1] / 'data'
MANIFEST = DATA / 'thiele-gate.json'
SUBSET = DATA / 'thiele-gate-subset.json.gz'


def extract(folder, manifest):
    """Rebuild sufficient statistics from the versioned raw files, one trace at a time."""
    for name, meta in manifest['files'].items():
        with (folder / name).open('rb') as stream:
            if hashlib.file_digest(stream, 'sha256').hexdigest() != meta['sha256']:
                raise ValueError(f'Unrecognized input {name}')
    result = {}
    for label in ('with', 'no'):
        path = folder / f'unprocessed_coincidences_{label}_modulator.csv'
        counts = []
        maximum = (-1, None)
        with path.open() as stream:
            for i, row in enumerate(stream):
                time, count = map(float, row.split())
                assert time == -12500 + .25*i and count.is_integer() and count >= 0
                if count > maximum[0]:
                    maximum = (int(count), time)
                if abs(time) <= 275:
                    counts.append(int(count))
        assert i == 99999 and -1 <= maximum[1] <= 1
        result[label] = {'center': maximum[1], 'counts': counts}
    time = (folder / 'Time_ModulationTrace.csv').read_text().splitlines()[1:]
    assert len(time) == 5002 and all(abs(float(t) - (-168.05+.1*j)) < 1e-10 for j,t in enumerate(time))
    paths = [folder / f'{label}Signal_ModulationTrace.csv' for label in ('Respons','Driving')]
    sums = [[0]*len(time) for _ in range(2)]
    digest = hashlib.sha256()
    with paths[0].open('rb') as optical, paths[1].open('rb') as electrical:
        for handle in (optical, electrical):
            for _ in range(3):
                assert handle.readline().startswith(b'#')
        for i, row in enumerate(optical):
            assert row == electrical.readline(), f'different trace at {i}'
            digest.update(row)
            values = row.split()
            assert len(values) == len(time)
            block = sums[i//500]
            for j, value in enumerate(values):
                # The release stores mV readings to three decimals.
                block[j] += round(float(value)*1000)
        assert i == 999 and not electrical.read()
    assert digest.hexdigest() == manifest['common_numeric_body_sha256']
    result['scope_half_sums_microvolts'] = sums
    return result


def cell(run, order, *, width=6.25, offset=0.):
    center = run['center'] + 12.5*order + offset
    start = math.ceil((center - width + 275)*4)
    end = math.ceil((center + width + 275)*4)
    assert 0 <= start < end <= len(run['counts'])
    return sum(run['counts'][start:end])


def contrast(data, near, far, **kwargs):
    stats = []
    for label in ('with','no'):
        run = data[label]
        stats.append([sum(cell(run,k,**kwargs) for k in orders) for orders in (near,far)])
    (a,b),(c,d) = stats
    return (a*d)/(b*c), stats


def crossings(sums):
    # Retrospective robust levels on the displayed low and high plateaus.
    t = [-168.05+.1*j for j in range(len(sums))]
    low = median(y for x,y in zip(t,sums) if -100 <= x <= 50)
    high = median(y for x,y in zip(t,sums) if 100 <= x <= 140)
    level = (low+high)/2
    cross = [t[i] + .1*(level-y)/(z-y) for i,(y,z) in enumerate(zip(sums,sums[1:]))
             if (y <= level < z or z <= level < y)]
    assert len(cross) == 2
    return cross


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify-source', type=Path)
    args = parser.parse_args()
    manifest = json.loads(MANIFEST.read_text())
    payload = SUBSET.read_bytes()
    assert hashlib.sha256(payload).hexdigest() == manifest['subset_sha256']
    data = json.loads(gzip.decompress(payload))
    if args.verify_source:
        assert extract(args.verify_source, manifest) == data
    wings = [k for k in range(-20,21) if 12 <= abs(k) <= 20]
    for near,far in [([-1,1],wings),([-1],wings[:9]),([1],wings[9:]),
                     (range(1,6),range(-5,0))]:
        ratio,counts = contrast(data,near,far)
        print(f'{list(near)} vs {list(far)}: {counts}, double ratio {ratio:.6f}')
    for width,offset in [(4.,0.),(2.,0.),(6.25,-.5),(6.25,.5),(1.,6.25)]:
        ratio,_ = contrast(data,[-1,1],wings,width=width,offset=offset)
        print(f'half-width {width}, offset {offset}: double ratio {ratio:.6f}')
    a,b = data['scope_half_sums_microvolts']
    for sums in (a,b,[v+w for v,w in zip(a,b)]):
        left,right = crossings(sums)
        print(f'scope half-level edges {left:.3f}, {right:.3f} ns, width {right-left:.3f} ns')
    for k in range(-1,10):
        print(f'order {k:+d}: {cell(data["with"],k)} through, {cell(data["no"],k)} bypass')


if __name__ == '__main__':
    main()
