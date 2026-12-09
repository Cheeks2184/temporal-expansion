"""Audit Pantheon+ row membership for D40 without reading magnitude values.

Supply the files named by sources.json in the input directory. The FITS
coordinates are transient positions. The Dovekie fit metadata supplies the
peak epoch. Neither a host match nor redshift alone identifies a transient.
"""

import argparse
from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict
import csv
from dataclasses import dataclass
import hashlib
import json
from math import asin, cos, isfinite, pi, radians, sin, sqrt
from pathlib import Path
import re


PANTHEON = 'Pantheon+SH0ES.dat'
HOYT = 'Pantheon+SH0ES_HoytFixLowZbiasCorr.dat'
COVARIANCE = 'Pantheon+SH0ES_STAT+SYS.cov'
TRAINING = 'DES-Dovekie_HD.csv'
METADATA = 'DES-Dovekie_Metadata.csv'
LEGACY = 'DES-SN5YR-v1.3-HD.csv'
PANTHEON_FIELDS = (
    'CID IDSURVEY zHD zHEL RA DEC PKMJD IS_CALIBRATOR CEPH_DIST '
    'm_b_corr_err_DIAG'
)
WIDE_ARCSEC = 60
WIDE_DAYS = 120
HOYT_NAME_CHANGES = {
    '1994DRichmond': '1994D',
    '2005df_ANU': '2005df',
    '2008fv_comb': '2008fv',
}


@dataclass(frozen=True)
class Transient:
    ra: float
    dec: float
    peak: float
    zhel: float

    def __post_init__(self):
        assert 0 <= self.ra < 360 and -90 <= self.dec <= 90
        assert 40000 < self.peak < 61000 and isfinite(self.zhel) and self.zhel >= 0

    def difference(self, other):
        ra1, dec1, ra2, dec2 = map(radians, (self.ra, self.dec, other.ra, other.dec))
        h = sin((dec2-dec1)/2)**2 + cos(dec1)*cos(dec2)*sin((ra2-ra1)/2)**2
        return (
            2 * asin(sqrt(min(h, 1))) * 180/pi * 3600,
            abs(self.peak - other.peak),
            abs(self.zhel - other.zhel),
        )


def projection(path, names):
    """Read only the requested fields of a whitespace or SNANA table."""
    with path.open() as stream:
        header = next(line.split() for line in stream if line.strip() and not line.startswith('#'))
        snana = header[0] == 'VARNAMES:'
        columns = [(name, header.index(name)) for name in names.split()]
        for line in stream:
            if not line.strip() or line.startswith('#'):
                continue
            row = line.split()
            assert len(row) == len(header) and (not snana or row[0] == 'SN:')
            yield {name: row[i] for name, i in columns}


def identity(row):
    return row['CID'], row['IDSURVEY']


def name_key(cid):
    """Strip a designation prefix only for a year-style SN or TNS name."""
    return re.sub(r'^(?:sn|at)(?=(?:19|20)\d{2}[a-z]+$)', '', cid.strip().casefold())


def transient_headers(root):
    from astropy.io import fits

    outputs = {}
    for collection in ('DES', 'Foundation', 'LOWZ'):
        path = root / f'DES-SN5YR_{collection}_HEAD.FITS.gz'
        with fits.open(path) as hdus:
            data = hdus[1].data
            by_id = {}
            for row in data:
                cid = row['SNID'].strip()
                assert cid not in by_id and row['FAKE'] == 0
                iauc = row['IAUC'].strip() if 'IAUC' in data.names else ''
                by_id[cid] = (
                    float(row['RA']), float(row['DEC']), float(row['PEAKMJD']),
                    float(row['MJD_DETECT_FIRST']), iauc,
                )
        outputs[collection] = by_id
    return outputs


def nearby(left, right, radius=WIDE_ARCSEC, days=WIDE_DAYS):
    """Screen all surveys using declination as an angular lower bound."""
    order = sorted(range(len(right)), key=lambda j: right[j].dec)
    dec = [right[j].dec for j in order]
    width = radius / 3600
    for i, obj in enumerate(left):
        lo = bisect_left(dec, obj.dec - width)
        hi = bisect_right(dec, obj.dec + width)
        for j in order[lo:hi]:
            if abs(obj.peak - right[j].peak) <= days:
                diff = obj.difference(right[j])
                if diff[0] <= radius:
                    yield i, j, diff


def strong(diff):
    arcsec, days, zhel = diff
    return arcsec <= 3 and days <= 10 and zhel <= 0.005


def possible(diff):
    arcsec, days, zhel = diff
    return (arcsec <= 10 and days <= 30) or (days <= 30 and zhel <= 0.005)


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def line_digest(lines):
    return hashlib.sha256(''.join(f'{line}\n' for line in lines).encode()).hexdigest()


def covariance_checks(path, target, groups):
    import numpy as np

    with path.open() as stream:
        n = int(stream.readline())
        flat = np.fromiter(map(float, stream), dtype=float)
    assert n == len(target) and len(flat) == n*n and np.isfinite(flat).all()
    matrix = flat.reshape(n, n)
    error = np.sqrt(matrix.diagonal())
    asymmetry = float(np.max(np.abs(matrix - matrix.T)))
    assert (error > 0).all() and asymmetry < 1e-7

    # Cross-check ordering with the deliberately correlated repeat measurements.
    pairs = [(i, j) for indices in groups.values() for i in indices for j in indices if i < j]
    repeat = np.array([matrix[i, j]/(error[i]*error[j]) for i, j in pairs])
    shuffled = np.array([
        matrix[(i+97) % n, (j+97) % n]/(error[(i+97) % n]*error[(j+97) % n])
        for i, j in pairs
    ])
    published = np.array([float(row['m_b_corr_err_DIAG']) for row in target])
    return {
        'shape': [n, n],
        'sequential_row_major_entries': len(flat),
        'max_abs_asymmetry_mag2': asymmetry,
        'off_diagonal_pair_count_for_same_event': len(pairs),
        'median_same_event_correlation': float(np.median(repeat)),
        'median_shifted_same_event_correlation': float(np.median(shuffled)),
        'diag_uncertainty_correlation_with_table': float(np.corrcoef(published, error)[0, 1]),
        'max_diagonal_uncertainty_abs_difference_mag': float(np.max(np.abs(published-error))),
    }


def csv_rows(path):
    with path.open() as stream:
        return list(csv.DictReader(stream))


def snana_header(path, fields):
    values = {}
    with path.open() as stream:
        for line in stream:
            field, _, value = line.partition(':')
            if field == 'OBS':
                break
            if field in fields:
                values[field] = value.split()[0]
    assert values.keys() == fields
    return values


def check_hosts(target, carr):
    """Look for unflagged events with an exact, normalized calibrator host name."""
    hosts = defaultdict(set)
    for row in carr:
        name = re.sub(r'[ _-]', '', row['host'].strip().upper())
        if name:
            for label in (row['SNID'], row['IAUC']):
                if label.strip():
                    hosts[name_key(label)].add(name)
    def corrected_key(row):
        cid = row['CID']
        return name_key(HOYT_NAME_CHANGES.get(cid, cid))

    calibrators = {corrected_key(r) for r in target if r['IS_CALIBRATOR'] == '1'}
    associated = set().union(*(hosts[k] for k in calibrators))
    unflagged = {
        r['CID'] for r in target
        if corrected_key(r) not in calibrators and hosts[corrected_key(r)] & associated
    }
    return {
        'flagged_names_with_named_carr_host': sum(bool(hosts[k]) for k in calibrators),
        'distinct_normalized_calibrator_host_names': len(associated),
        'same_named_host_with_unflagged_event': sorted(unflagged),
    }


def audit(root):
    sources = json.loads((root / 'sources.json').read_text())
    for name, source in sources.items():
        path = root / name
        assert path.stat().st_size == source['bytes'] and digest(path) == source['sha256'], name

    target = list(projection(root / PANTHEON, PANTHEON_FIELDS))
    corrected = list(projection(root / HOYT, PANTHEON_FIELDS))
    assert len(target) == 1701 and len({identity(row) for row in target}) == len(target)
    assert len(corrected) == len(target)
    assert digest(root / PANTHEON) == digest(root / 'hoyt-original.dat')
    corrected_name_changes = []
    for i, (original, updated) in enumerate(zip(target, corrected, strict=True)):
        cid = original['CID']
        assert HOYT_NAME_CHANGES.get(cid, cid) == updated['CID'], i
        assert all(float(original[k]) == float(updated[k]) for k in original if k != 'CID'), i
        if cid != updated['CID']:
            corrected_name_changes.append([i, cid, updated['CID'], original['IDSURVEY']])
    assert all((row['IS_CALIBRATOR'] == '1') == (float(row['CEPH_DIST']) > 0) for row in target)
    p = [Transient(*(float(r[k]) for k in ('RA', 'DEC', 'PKMJD', 'zHEL'))) for r in target]

    train = list(projection(root / TRAINING, 'CID IDSURVEY zHD zHEL'))
    meta = list(projection(root / METADATA, 'CID IDSURVEY zHD zHEL PKMJD PKMJDINI HOST_ZSPEC'))
    by_meta = {identity(r): r for r in meta}
    assert len(train) == len(meta) == len(by_meta) == len({r['CID'] for r in train}) == 1820
    assert set(map(identity, train)) == by_meta.keys()
    heads = transient_headers(root)
    d, discoveries, header_aliases, initial_peaks = [], [], [], []
    for row in train:
        fit = by_meta[identity(row)]
        assert all(row[k] == fit[k] for k in ('zHD', 'zHEL'))
        survey = row['IDSURVEY']
        collection = {'10': 'DES', '150': 'Foundation'}.get(survey, 'LOWZ')
        ra, dec, initial, discovery, iauc = heads[collection][row['CID']]
        initial_peaks.append(abs(initial-float(fit['PKMJDINI'])))
        d.append(Transient(ra, dec, float(fit['PKMJD']), float(row['zHEL'])))
        discoveries.append(discovery if discovery > 40000 else None)
        header_aliases.append(name_key(iauc))
    classified = {row['SNID'] for row in csv_rows(root / 'DES_classification.csv')}
    assert all(row['CID'] in classified for row in train if row['IDSURVEY'] == '10')

    carr = csv_rows(root / 'all_redshifts_PVs.csv')
    carr_alias = defaultdict(set)
    for row in carr:
        a, b = name_key(row['SNID']), name_key(row['IAUC'])
        if a and b:
            carr_alias[a].add(b)
            carr_alias[b].add(a)
    p_names = defaultdict(list)
    for i, row in enumerate(target):
        p_names[name_key(row['CID'])].append(i)

    # Use complete identity components so a match on any alias removes every light curve.
    parent = list(range(len(target)))

    def component(i):
        while parent[i] != i:
            i = parent[i]
        return i

    within = list(nearby(p, p))
    for i, j, diff in within:
        if i < j and strong(diff):
            a, b = sorted((component(i), component(j)))
            parent[b] = a
    for ids in p_names.values():
        assert len({component(i) for i in ids}) == 1, [target[i]['CID'] for i in ids]
    groups = defaultdict(list)
    for i in range(len(target)):
        groups[component(i)].append(i)

    name_pairs = set()
    for j, row in enumerate(train):
        name = name_key(row['CID'])
        labels = {name, header_aliases[j]} | carr_alias[name] | carr_alias[header_aliases[j]]
        name_pairs.update((i, j) for label in labels if label for i in p_names[label])

    # The DES3YR photometry header gives both redshifts for this same transient.
    # Pantheon+ adopts the SN redshift. Dovekie adopts the host redshift.
    discrepant_cid = '1304442'
    header = snana_header(root / 'des_real_01304442.dat', {
        'SNID', 'RA', 'DECL', 'REDSHIFT_HELIO', 'HOSTGAL_SPECZ',
    })
    i, = p_names[discrepant_cid]
    j, = (j for j, r in enumerate(train) if r['CID'] == discrepant_cid)
    arcsec, days, _ = p[i].difference(d[j])
    assert header['SNID'] == discrepant_cid and identity(target[i]) == identity(train[j])
    assert d[j].ra == float(header['RA']) and d[j].dec == float(header['DECL'])
    assert p[i].zhel == float(header['REDSHIFT_HELIO'])
    assert d[j].zhel == float(header['HOSTGAL_SPECZ']) == float(by_meta[identity(train[j])]['HOST_ZSPEC'])
    assert arcsec < 0.2 and days < 0.2
    documented_redshift_exception = (i, j)

    wide = {(i, j): diff for i, j, diff in nearby(p, d)}
    for i, j in name_pairs:
        wide.setdefault((i, j), p[i].difference(d[j]))
    links = defaultdict(set)
    possible_links = defaultdict(set)
    cross_rows = []
    for (i, j), diff in sorted(wide.items()):
        if (i, j) == documented_redshift_exception:
            links[component(i)].add(j)
            kind = 'same_event_sn_vs_host_redshift'
        elif strong(diff):
            links[component(i)].add(j)
            kind = 'same_name' if target[i]['CID'] == train[j]['CID'] else 'alias'
        elif possible(diff) or (i, j) in name_pairs:
            possible_links[component(i)].add(j)
            kind = 'ambiguous'
        else:
            kind = 'different_event'
        cross_rows.append((i, j, kind, *diff))
    assert all(len(indices) == 1 for indices in links.values())
    assert len({j for indices in links.values() for j in indices}) == len(links)

    # A calibrator flag applies to the physical target event across surveys.
    host_audit = check_hosts(target, carr)
    extra_host_events = set(host_audit['same_named_host_with_unflagged_event'])
    calibrator_events = {
        component(i) for i, row in enumerate(target)
        if row['IS_CALIBRATOR'] == '1' or row['CID'] in extra_host_events
    }
    shared = [i for i in range(len(target)) if component(i) in links]
    ambiguous = [i for i in range(len(target)) if component(i) in possible_links]
    low_z = [i for i, row in enumerate(target) if float(row['zHD']) <= 0.01]
    calibrator = [i for i in range(len(target)) if component(i) in calibrator_events]
    excluded = set(shared) | set(ambiguous) | set(low_z) | set(calibrator)
    keep = [i for i in range(len(target)) if i not in excluded]

    names = {row['CID'] for row in target}
    training_names = {row['CID'] for row in train}
    legacy = csv_rows(root / LEGACY)
    assert len(legacy) == len({r['CID'] for r in legacy}) == 1829
    legacy_names = {row['CID'] for row in legacy}
    legacy_keys = set(map(identity, legacy))
    legacy_recovered_ids = {train[j]['CID'] for ids in links.values() for j in ids} & legacy_names
    matched_training = {j for ids in links.values() for j in ids}
    restricted = {j for j, r in enumerate(train) if 0.0232 <= float(r['zHD']) <= 0.151}
    old_same_survey = Counter(
        survey for _, survey in legacy_keys & set(map(identity, target))
    )
    target_only_internal_aliases = {
        min(ids): sorted({target[i]['CID'] for i in ids})
        for ids in groups.values() if len({target[i]['CID'] for i in ids}) > 1
    }
    repeats_kept = Counter(sum(i not in excluded for i in ids) for ids in groups.values())
    repeats_kept.pop(0)
    covariance = covariance_checks(root / COVARIANCE, target, groups)

    summary = {
        'target_rows': len(target),
        'target_distinct_cids': len(names),
        'target_physical_components': len(groups),
        'target_repeat_multiplicities': dict(sorted(Counter(map(len, groups.values())).items())),
        'target_internal_alias_groups': target_only_internal_aliases,
        'hoyt_renamed_rows': corrected_name_changes,
        'hoyt_distinct_row_keys': len({identity(row) for row in corrected}),
        'training_rows': len(train),
        'training_by_survey': dict(sorted(Counter(row['IDSURVEY'] for row in train).items())),
        'training_rows_with_first_detection_mjd': sum(t is not None for t in discoveries),
        'training_header_peak_seed_diff_ge_0.001_days': sum(diff >= 0.001 for diff in initial_peaks),
        'training_max_header_peak_to_fit_seed_days': max(initial_peaks),
        'target_rows_per_survey': dict(sorted(Counter(row['IDSURVEY'] for row in target).items())),
        'shared_target_rows': len(shared),
        'shared_physical_events': len(links),
        'shared_training_by_survey': dict(sorted(Counter(train[j]['IDSURVEY'] for j in matched_training).items())),
        'same_name_only_training_events': sum(row['CID'] in names for row in train),
        'same_name_only_target_rows': sum(row['CID'] in training_names for row in target),
        'rows_excluded_as_ambiguous': len(ambiguous),
        'rows_at_or_below_redshift_cut': len(low_z),
        'rows_in_calibrator_hosts': len(calibrator),
        'physical_calibrator_events': len(calibrator_events),
        'rows_passing_only_redshift_and_calibrator_cuts': len(target) - len(set(low_z) | set(calibrator)),
        'retained_target_rows': len(keep),
        'retained_physical_events': sum(repeats_kept.values()),
        'retained_repeat_multiplicities': dict(sorted(repeats_kept.items())),
        'by_target_survey': {
            survey: {
                'all': sum(r['IDSURVEY'] == survey for r in target),
                'shared_with_training': sum(target[i]['IDSURVEY'] == survey for i in shared),
                'retained': sum(target[i]['IDSURVEY'] == survey for i in keep),
            } for survey in sorted({r['IDSURVEY'] for r in target}, key=int)
        },
        'calibrator_host_audit': host_audit,
        'published_overlap_domains': {
            'roy_choudhury_dovekie_redshift_0.0232_to_0.151': {
                'training': len(restricted),
                'shared': len(matched_training & restricted),
                'shared_des': sum(train[j]['IDSURVEY'] == '10' for j in matched_training & restricted),
            },
            'original_des_sn5yr': {
                'same_cid_events': len(names & legacy_names),
                'same_cid_target_rows': sum(row['CID'] in legacy_names for row in target),
                'same_cid_same_survey_events': len(legacy_keys & set(map(identity, target))),
                'same_cid_same_survey_by_survey': dict(sorted(old_same_survey.items())),
                'extra_legacy_events_from_confirmed_current_aliases': sorted(legacy_recovered_ids - names),
                'training_release_intersection': len(legacy_keys & set(map(identity, train))),
            },
        },
        'covariance_checks': covariance,
    }

    # This TSV records positive matches, ambiguous pairs, and the broad-screen rejects.
    with (root / 'cross-candidates.tsv').open('w', newline='') as stream:
        writer = csv.writer(stream, delimiter='\t', lineterminator='\n')
        writer.writerow((
            'pantheon_row', 'pantheon_cid', 'pantheon_survey', 'dovekie_row',
            'dovekie_cid', 'dovekie_survey', 'pair_verdict', 'arcsec', 'peak_days',
            'abs_delta_zhel', 'dovekie_first_detection_mjd',
        ))
        for i, j, kind, arcsec, days, zhel in cross_rows:
            writer.writerow((
                i, *identity(target[i]), j, *identity(train[j]), kind,
                f'{arcsec:.6f}', f'{days:.6f}', f'{zhel:.6f}', discoveries[j],
            ))
    with (root / 'shared-events.tsv').open('w', newline='') as stream:
        writer = csv.writer(stream, delimiter='\t', lineterminator='\n')
        writer.writerow(('dovekie_row', 'dovekie_cid', 'dovekie_survey', 'pantheon_rows', 'pantheon_cids'))
        for group, (j,) in sorted(links.items(), key=lambda hit: next(iter(hit[1]))):
            ids = groups[group]
            writer.writerow((j, *identity(train[j]), ','.join(map(str, ids)), ','.join(target[i]['CID'] for i in ids)))
    summary['candidate_table_sha256'] = digest(root / 'cross-candidates.tsv')
    summary['shared_event_table_sha256'] = digest(root / 'shared-events.tsv')
    summary['training_close_distinct_id_pairs'] = [
        [train[i]['CID'], train[j]['CID'], *[round(v, 6) for v in diff]]
        for i, j, diff in nearby(d, d, radius=10, days=30) if i < j
    ]
    summary['target_internal_ambiguous_different_groups'] = [
        [i, j, *[round(v, 6) for v in diff]] for i, j, diff in within
        if i < j and component(i) != component(j) and possible(diff)
    ]
    return {
        'prediction_revision': 'cc7065779001fa17880c390519cce5d8cf1ae25f',
        'status': 'proposed_pre_score_for_independent_review',
        'index_definition': 'Zero-based in original Pantheon+ data order, excluding the header. Apply to both covariance axes.',
        'rule': {
            'target_zHD': 'strictly greater than 0.01',
            'core_matching': 'great-circle separation <= 3 arcsec and fit peak difference <= 10 days and absolute heliocentric redshift difference <= 0.005',
            'redshift_exception': 'DES 1304442. The DES3YR header gives the same sky position as the DES FITS, as well as the SN and host redshifts adopted separately by the two catalogs.',
            'review_candidates': 'all catalog name/IAUC links plus separation <= 60 arcsec and peak difference <= 120 days across every input survey',
            'ambiguous_exclusion': 'exclude unreconciled name/IAUC links or a reviewed pair with peak difference <= 30 days and either separation <= 10 arcsec or absolute heliocentric redshift difference <= 0.005',
            'event_propagation': 'expand overlap, potential overlap and Cepheid host exclusion to every target row in the same physical identity component. Use native covariance marginal, retaining every surviving repeat row.',
        },
        'source_files': sources,
        'target_row_key_sha256': line_digest('\t'.join(identity(row)) for row in target),
        'hoyt_row_key_sha256': line_digest('\t'.join(identity(row)) for row in corrected),
        'retained_row_key_sha256': line_digest('\t'.join(identity(target[i])) for i in keep),
        'retained_row_indices_sha256': line_digest(keep),
        'training_row_key_sha256': line_digest('\t'.join(identity(row)) for row in train),
        'sha256_canonical_row_format': 'UTF-8 CID TAB IDSURVEY LF per key in original release order. Index checksum uses one zero-based decimal index followed by LF per line.',
        'summary': summary,
        'exclude_rows_by_reason': {
            'shared_training_event': shared,
            'ambiguous_training_event': ambiguous,
            'cepheid_calibrator_host': calibrator,
            'zHD_at_or_below_0.01': low_z,
        },
        'retain_rows': keep,
    }


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('input_directory', type=Path)
    cli.add_argument('output_json', type=Path)
    args = cli.parse_args()
    manifest = audit(args.input_directory)
    # Keep long index arrays compact while retaining readable manifest metadata.
    ndx = manifest.pop('retain_rows')
    excluded = manifest.pop('exclude_rows_by_reason')
    document = json.dumps(manifest, indent=2)[:-2]
    document += ',\n  "exclude_rows_by_reason": {\n'
    document += ',\n'.join(f'    {json.dumps(key)}: {json.dumps(value)}' for key, value in excluded.items())
    document += f'\n  }},\n  "retain_rows": {json.dumps(ndx)}\n}}\n'
    args.output_json.write_text(document)
