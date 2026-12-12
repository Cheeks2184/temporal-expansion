"""Retrospective fixed-prediction comparison from derived whitened residuals."""
from math import dist
from pathlib import Path
from statistics import NormalDist
import csv

normal = NormalDist()
z = normal.inv_cdf(.95)


def paired(rolling, vacuum):
    # The observed difference is a single linear contrast of the common sky.
    d = dist(rolling,vacuum)
    loss = sum((r-v)*(r+v) for r,v in zip(rolling,vacuum))/2
    upper = loss+z*d
    margins = (.5,.125,.03125)
    power = tuple(normal.cdf(m/d-d/2-z) if d else 1. for m in margins)
    print('d loss upper powers',d,loss,upper,power)
    if d:
        print('signed shift tolerance',[(m-upper)/d for m in margins])
    return (d,upper,*power), tuple((upper<m,p>=.8) for m,p in zip(margins,power))


if __name__ == '__main__':
    path = Path(__file__).resolve().parents[1]/'data/clock-planck-pp.csv'
    with path.open() as f:
        rows = {(r[0],r[1]):tuple(map(float,r[2:])) for r in list(csv.reader(f))[1:]}
    assert len(rows)==4 and all(len(x)==9 for x in rows.values())
    a,b = [paired(rows['induced',p],rows['vacuum',p]) for p in ('base','refined')]
    print('movement',[abs(x-y) for x,y in zip(a[0],b[0])],a[1],b[1])
