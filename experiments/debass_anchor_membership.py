"""Recover DEBASS identities from release metadata without scoring distances."""
import argparse
import gzip
import json
import tarfile
import xml.etree.ElementTree as ET
from pathlib import Path

from experiments.pantheon_membership import (
    METADATA, TRAINING, Transient, digest, identity, name_key, projection, transient_headers,
)

DATA = Path(__file__).resolve().parents[1]/'data'
MANIFEST = json.loads((DATA/'debass-anchor-membership.json').read_text())


def publication(path):
    assert digest(path) == MANIFEST['table']['sha256']
    page = path.read_text()
    start = page.index('<table id="S7.T5.2"')
    table = ET.fromstring(page[start:page.index('</table>', start)+8])
    entries = {}
    for row in table.findall('tr')[1:]:
        cells = row.findall('td')
        assert len(cells) == 10
        # Columns 8 and 9 mark the published subset. Only their presence is used.
        name, ra, dec, redshift = [''.join(c.itertext()).strip() for c in cells[:4]]
        flags = [bool(''.join(c.itertext()).strip()) for c in cells[7:9]]
        assert flags[0] == flags[1] and name not in entries
        entries[name] = (float(ra), float(dec), float(redshift), flags[0])
    return entries


def fit_metadata(raw):
    lines = raw.decode().splitlines()
    keys = next(s.split() for s in lines if s.startswith("VARNAMES:"))
    fields = [keys.index(k) for k in ('CID', 'PKMJD', 'zCMB')]
    events = {}
    for s in lines:
        if s.startswith("SN:"):
            cid, epoch, z = [s.split()[i] for i in fields]
            assert cid not in events
            events[cid] = (float(epoch), float(z))
    return events


def release(path):
    assert digest(path) == MANIFEST['release']['sha256']
    root = f"DEBASS-DR0.5-{MANIFEST['release']['commit']}/"
    events = {}
    with tarfile.open(path, "r:gz") as archive:
        for member in archive.getmembers():
            if not member.name.startswith(root+'DataFiles/') or not member.name.endswith('.dat'):
                continue
            values, times = {}, []
            for line in archive.extractfile(member).read().decode().splitlines():
                key, _, rest = line.partition(':')
                if key in ('SNID', 'RA', 'DECL'):
                    values[key] = rest.split()[0]
                if key == 'VARLIST':
                    mjd_index = rest.split().index('MJD')
                if key == 'OBS':
                    times.append(float(rest.split()[mjd_index]))
            cid = values['SNID']
            assert cid not in events
            # A released header can have a sky position and no observation epochs.
            events[cid] = (float(values['RA']), float(values['DECL']),
                           min(times, default=None), max(times, default=None))
        bbc = fit_metadata(archive.extractfile(root+'DEBASS.FITRES').read())
        prefits = fit_metadata(gzip.decompress(archive.extractfile(root+'FITOPT000.FITRES.gz').read()))
    return events, bbc, prefits


def training(root):
    manifest = json.loads((DATA/'pantheon-membership.json').read_text())
    for name in (TRAINING, METADATA, *(f'DES-SN5YR_{s}_HEAD.FITS.gz' for s in ('DES','Foundation','LOWZ'))):
        assert digest(root/name) == manifest['source_files'][name]['sha256']
    fits = {identity(row):row for row in projection(root/METADATA, 'CID IDSURVEY PKMJD')}
    heads = transient_headers(root)
    rows = {}
    for row in projection(root/TRAINING, 'CID IDSURVEY zHEL zHD'):
        cid, survey = identity(row)
        catalog = {'10':'DES','150':'Foundation'}.get(survey,'LOWZ')
        ra, dec, _, _, alias = heads[catalog][cid]
        rows[cid] = (Transient(ra,dec,float(fits[identity(row)]['PKMJD']),float(row['zHEL'])),
                     name_key(alias),float(row['zHD']))
    assert len(rows) == len(fits) == 1820
    return rows


def sky(ra, dec):
    # The existing great-circle implementation also accepts epoch and redshift.
    # This placeholder epoch only serves coordinate-only calculations.
    return Transient(ra, dec, 55000., 0.)


def audit(paper, archive, root, members=False):
    pub = publication(paper)
    events, bbc, prefits = release(archive)
    train = training(root)
    selected = {name for name, row in pub.items() if row[3]}
    mapping, offsets = {}, []
    for cid, (ra, dec, _, _) in events.items():
        point = sky(ra,dec)
        matches = [(name, sky(*entry[:2]).difference(point)[0]) for name, entry in pub.items()]
        close = [(name,d) for name,d in matches if d <= 10.]
        if len(close) != 1:
            print("unresolved release-to-publication match", cid, sorted(matches,key=lambda pair:pair[1])[:2])
            continue
        name, offset = close[0]
        assert name not in mapping.values()
        offsets.append(offset)
        mapping[cid] = name

    print("publication", len(pub), "selected", len(selected), "release", len(events),
          "crosswalk", len(mapping), "max separation arcsec", max(offsets))
    if members:
        inverse = {name: cid for cid, name in mapping.items()}
        print("IAU name, CID, in Sherman subset, in prefit, in BBC")
        for name in sorted(pub):
            cid = inverse.get(name)
            print(name, cid, name in selected, cid in prefits, cid in bbc)
    for label, fit in (("prefit",prefits), ("BBC",bbc)):
        names = {mapping[cid] for cid in fit if cid in mapping}
        print(label, len(fit), "inside published", len(names & selected),
              "publication only", sorted(selected-names), "release only", sorted(names-selected),
              "unresolved release rows", sorted(set(fit)-mapping.keys()))
        differences = [(abs(z-pub[mapping[cid]][2]), cid, mapping[cid])
                       for cid, (_, z) in fit.items() if cid in mapping]
        print(label, "largest absolute zCMB difference to Table 5", max(differences))
    inverse = {name: cid for cid, name in mapping.items()}
    nearest, candidates, aliases = {}, [], []
    nearest_peak = None
    missing_peak = []
    for name, entry in pub.items():
        obj = sky(*entry[:2])
        distances = []
        peak = prefits[inverse[name]][0] if inverse.get(name) in prefits else None
        if name in selected and peak is None:
            missing_peak.append(name)
        for cid,(other,alias,_) in train.items():
            arcsec = obj.difference(other)[0]
            distances.append((arcsec,cid))
            dt = None if peak is None else abs(peak - other.peak)
            if name in selected and dt is not None:
                pair = (dt, name, cid, arcsec)
                if nearest_peak is None or pair < nearest_peak:
                    nearest_peak = pair
            if arcsec <= 10:
                candidates.append((name,cid,arcsec,dt))
            if name_key(name) in (name_key(cid), alias):
                aliases.append((name,cid))
        nearest[name] = min(distances)
    print("nearest training sky arcsec, all and selected", min(nearest.values()),
          min(nearest[name] for name in selected))
    print("angular candidates", candidates, "IAU links to training CID/IAUC", aliases)
    print("selected nearest peak difference days, name, training CID, arcsec", nearest_peak,
          "selected missing fit epoch", sorted(missing_peak))
    print("latest training peak", max(row[0].peak for row in train.values()),
          "earliest DEBASS observation", min(row[2] for row in events.values() if row[2] is not None),
          "DEBASS headers without observation epochs", sorted(cid for cid, row in events.items() if row[2] is None),
          "earliest DEBASS prefit peak", min(row[0] for row in prefits.values()))
    for cid in sorted(set(events) & set(train)):
        obj, _, train_z = train[cid]
        print("shared numeric CID", cid, "sky arcsec", sky(*events[cid][:2]).difference(obj)[0],
              "training zHD", train_z, "DEBASS zCMB", prefits.get(cid, (None,None))[1])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for argument in ('paper', 'archive', 'dovekie_directory'):
        parser.add_argument(argument, type=Path)
    parser.add_argument("--members", action="store_true", help="print the event crosswalk")
    args = parser.parse_args()
    audit(args.paper, args.archive, args.dovekie_directory, args.members)
