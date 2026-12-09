"""Replay the Foundation parent-sample overlap using only identities and peak dates."""

import argparse
import json
from pathlib import Path

from experiments.pantheon_membership import METADATA, TRAINING, digest, name_key, projection

DATA = Path(__file__).resolve().parents[1] / 'data'


def audit(foundation_path, des_root):
    manifest = json.loads((DATA / 'ps1-single-system-overlap.json').read_text())
    training = json.loads((DATA / manifest['training_manifest']).read_text())['source_files']
    for path, record in [(foundation_path, manifest['foundation']),
                         (des_root / TRAINING, training[TRAINING]),
                         (des_root / METADATA, training[METADATA])]:
        assert path.stat().st_size == record['bytes'] and digest(path) == record['sha256']

    # Keep the published survey namespace; unrelated surveys may reuse numeric CIDs.
    parent_rows = list(projection(foundation_path, 'CID PKMJD zHEL zCMB zHD'))
    parent = {row['CID']: float(row['PKMJD']) for row in parent_rows}
    science_rows = [row for row in projection(des_root / TRAINING, 'IDSURVEY CID')
                    if row['IDSURVEY'] == '150']
    science = {row['CID'] for row in science_rows}
    assert len(parent) == len(parent_rows) and len(science) == len(science_rows)
    overlap = science.intersection(parent)
    fit_dates = {row['CID']: float(row['PKMJD'])
                 for row in projection(des_root / METADATA, 'IDSURVEY CID PKMJD')
                 if row['IDSURVEY'] == '150'}
    assert '2016afk' in overlap
    # Each published sample count excludes at most six parent events. At least
    # one of these seven independently checked international names must survive.
    witnesses = {'2016grz', '2017cii', '2017cjv', '2017ckx', '2017coa', '2017cpu', '2017hn'}
    assert witnesses <= {name_key(cid) for cid in overlap}
    print(f"DR1 parent {len(parent)}, training Foundation {len(science)}, shared {len(overlap)}")
    print(f"largest peak-date difference {max(abs(parent[c]-fit_dates[c]) for c in overlap):.4f} d")
    print(f"2016afk fitted peaks {parent['2016afk']:.4f} and {fit_dates['2016afk']:.4f} MJD")
    # The online FITRES postdates the paper. Redshift alone cannot replay its selection.
    for coordinate in ('zHEL', 'zCMB', 'zHD'):
        below = [row for row in parent_rows if float(row[coordinate]) < 0.015]
        print(f"{coordinate} below 0.015: {len(below)} in parent, "
              f"{sum(row['CID'] in overlap for row in below)} shared")
    for size in (174, 175):
        print(f"minimum intersection of a {size}-event subset: {max(0, size-len(parent)+len(overlap))}")


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('foundation_fitres', type=Path)
    parser.add_argument('dovekie_directory', type=Path)
    args = parser.parse_args()
    audit(args.foundation_fitres, args.dovekie_directory)
