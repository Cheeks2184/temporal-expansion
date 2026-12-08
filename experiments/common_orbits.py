"""Replay common-epoch satellite clock design columns from two orbit solutions."""
import argparse
import hashlib
import json
import math
from pathlib import Path
from statistics import mean

from .orbital_clock_rank import DATA, OMEGA, RADIUS, gravity, terrestrial_velocities

FILENAME = DATA / 'galileo-common-orbits.json'
C = 299792458.


def remove_line(signal, predictor):
    center, average = mean(signal), mean(predictor)
    x = [value-average for value in predictor]
    y = [value-center for value in signal]
    slope = math.sumprod(x,y)/math.sumprod(x,x)
    return [v-slope*u for u,v in zip(x,y)]


def rms(values):
    return math.sqrt(math.sumprod(values,values)/len(values))


def residual(rows, model, phase=False):
    u, k0, k, sun, moon, ground = zip(*rows)
    potential = list(u)
    if model.startswith('tides'):
        potential = [v+s+m for v,s,m in zip(u,sun,moon)]
        if model == 'tides-site':
            potential = [v-g for v,g in zip(potential,ground)]
    kinetic = k0 if model == 'rigid' else k
    if not phase:
        return remove_line(kinetic,potential)
    def projected_phase(rate):
        # Remove the phase offset and linear clock drift before projecting out ∫U.
        increments = [0.]
        for a,b in zip(rate,rate[1:]):
            increments.append(increments[-1]+450*(a+b)*1e12/C**2)
        return remove_line(increments,range(len(increments)))
    return remove_line(projected_phase(kinetic),projected_phase(potential))


def summarize(record):
    for sat, data in record['derived'].items():
        for model in ('rigid','celestial','tides','tides-site'):
            a,b = [residual(data[label],model) for label in ('ESOC','CODE')]
            pa,pb = [residual(data[label],model,True) for label in ('ESOC','CODE')]
            diff = [x-y for x,y in zip(a,b)]
            corr = math.sumprod(a,b)/(len(a)*rms(a)*rms(b))
            print(f'{sat} {model}: rate RMS {rms(a):.4f}/{rms(b):.4f} m²/s², '
                  f'difference {rms(diff):.5f}, correlation {corr:.8f}, '
                  f'phase RMS {rms(pa):.4f}/{rms(pb):.4f} ps')


def rebuild(paths, delta=1.):
    """Optional raw-product check using NumPy and pyerfa 2.0.1.5."""
    import numpy as np
    import erfa
    esoc,code,erp = paths
    # Noon EOP, along with measured rates on this day; rates continue across noon.
    eop = next(l.split() for l in erp.read_text().splitlines() if l.startswith('57537.50'))
    xp,yp,dut,lod = map(float,eop[1:5])
    dx,dy = map(float,eop[-4:-2])
    jd0 = 2457537.5
    def orientation(seconds):
        days = (seconds-17.)/86400  # UTC−GPS was −17 s at this epoch.
        offset = days-.5
        ut1 = days+(dut-lod*offset)*1e-7/86400
        tt = (seconds+51.184)/86400
        poles = [(p+rate*offset)*1e-6*erfa.DAS2R for p,rate in ((xp,dx),(yp,dy))]
        return erfa.c2t06a(jd0,tt,jd0,ut1,*poles).T

    def orbit_rows(path, tag, sat, scale):
        return np.array([[float(l[4+j:18+j])*scale for j in (0,14,28)]
                         for l in path.read_text().splitlines() if l.startswith(tag+sat)])
    def tide(r,body,mu):
        # Rationalize 1/|body−r|−1/|body| before removing uniform acceleration.
        d = np.linalg.norm(body)
        d1 = np.linalg.norm(body-r)
        return mu*((2*body.dot(r)-r.dot(r))/(d*d1*(d+d1))-body.dot(r)/d**3)

    models = {}
    for sat in ('E14','E18'):
        pos = orbit_rows(code,'P',sat,1000.)
        esa_pos = orbit_rows(esoc,'P',sat,1000.)
        esa_vel = orbit_rows(esoc,'V',sat,.1)
        assert len(pos)==97 and len(esa_pos)==len(esa_vel)==289
        products = {'CODE':(pos[5:92],list(terrestrial_velocities(pos,900.,5))),
                    'ESOC':(esa_pos[15:274:3],esa_vel[15:274:3])}
        models[sat] = {}
        for label,(positions,velocities) in products.items():
            out = []
            for i,(p,v) in enumerate(zip(positions,velocities),5):
                t = i*900.
                rot = orientation(t)
                r = rot@p
                dr = (orientation(t+delta)-orientation(t-delta))/(2*delta)
                inertial = rot@v+dr@p
                rigid = np.asarray(v)+np.cross([0,0,OMEGA],p)
                tt = (t+51.184)/86400
                sun = -erfa.epv00(jd0,tt)[0]['p']*erfa.DAU
                moon = erfa.moon98(jd0,tt)['p']*erfa.DAU
                site = rot@np.array([RADIUS,0.,0.])
                mu_s,mu_m = 1.32712440018e20,4.902800066e12
                out.append([gravity(p),rigid.dot(rigid)/2,inertial.dot(inertial)/2,
                            tide(r,sun,mu_s),tide(r,moon,mu_m),
                            tide(site,sun,mu_s)+tide(site,moon,mu_m)])
            models[sat][label] = out
    return models


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify-sources',type=Path,nargs=3,metavar=('ESOC_SP3','CODE_SP3','ESA_ERP'))
    args = parser.parse_args()
    record = json.loads(FILENAME.read_text())
    if args.verify_sources:
        for path,source in zip(args.verify_sources,record['inputs']):
            assert hashlib.sha256(path.read_bytes()).hexdigest() == source['uncompressed_sha256']
        fresh = rebuild(args.verify_sources)
        for sat,products in fresh.items():
            for label,rows in products.items():
                assert len(rows)==len(record['derived'][sat][label])==87
                assert max(abs(x-y) for row,ref in zip(rows,record['derived'][sat][label])
                           for x,y in zip(row,ref)) < 1e-4
    summarize(record)


if __name__ == '__main__':
    main()
