"""Offline PR4 calibration-grid decisions. No likelihood or solver import."""
import csv
from itertools import product
import json
from math import dist
from pathlib import Path
from statistics import NormalDist

DATA = Path(__file__).resolve().parents[1]/'data'
z = NormalDist().inv_cdf(.95)


def squared(a):
    return sum(x*x for x in a)


def check(path):
    from scipy.stats import chi2
    with path.open() as f:
        items = list(csv.reader(f))[1:]
    assert len(items)==16 and all(len(row)==16 for row in items)
    rows = {(name,float(t),int(fine)):tuple(map(float,x)) for name,t,fine,*x in items}
    with (DATA/'clock-planck-pp.csv').open() as f:
        old = {r[0]:tuple(map(float,r[2:])) for r in csv.reader(f) if r[1]=='refined'}
    fits = {}
    for file in ('primary-fits.json','induced-primary-fits.json'):
        fits.update(json.loads((DATA/file).read_text())['sets']['refined']['models'])
    accepted = {}
    failures = []
    for model in ('induced','vacuum','cpl','lapse'):
        accepted[model] = []
        for t in ((0,-.01,.01) if model in old else (0,)):
            a,b = (rows[model,t,fine] for fine in (0,1))
            mov = dist(a[4:],b[4:])
            scores = [squared(v[4:]) for v in (a,b)]
            tail = chi2.sf(scores[1],9)
            penalties = [sum(v[1:4])-sum(rows[model,0,fine][1:4]) for fine,v in enumerate((a,b))]
            delta = max(abs(x-y) for x,y in zip(b[1:4],fits[model]['blocks'][:3])) if t==0 else 0.
            valid = (max(a[0],b[0])<1e-6 and mov<.05 and abs(scores[0]-scores[1])<.2
                     and delta<.1 and abs(penalties[0]-penalties[1])<.5
                     and (penalties[0]<=6)==(penalties[1]<=6))
            if not valid:
                failures.append((model,t))
            if penalties[1]<=6:
                accepted[model].append(t)
            print(model,t,'valid',valid,'primary',delta,penalties,'PP',scores,tail,
                  'absolute',min(chi2.sf(scores,9))>=.025,'move',mov,
                  'from nominal',dist(b[4:],old[model]) if model in old else None)
    for alt in ('vacuum','cpl','lapse'):
        for a,b in product(accepted['induced'],accepted[alt]):
            if alt!='vacuum' and a!=0:
                continue
            for fine in (0,1):
                r,v = rows['induced',a,fine][4:],rows[alt,b,fine][4:]
                d = dist(r,v)
                loss = (squared(r)-squared(v))/2
                upper = loss+z*d
                power = NormalDist().cdf(.5/d-d/2-z) if d else 1.
                print('pair',alt,a,b,fine,d,loss,upper,power,upper<.5,power>=.8)
    assert not failures,failures


if __name__=='__main__':
    check(DATA/'clock-planck-calibration.csv')
