"""Velocity-frame and rank controls for two columns of an eccentric-clock design."""
import argparse
import hashlib
import json
import math
from pathlib import Path
from statistics import mean

DATA = Path(__file__).resolve().parents[1] / 'data'
GM = 3.986004418e14
RADIUS = 6378137.
J2 = .00108262668
OMEGA = 7.292115e-5


def gravity(position):
    x, y, z = position
    r = math.hypot(x,y,z)
    p2 = (3*(z/r)**2 - 1)/2
    return GM/r * (1 - J2*(RADIUS/r)**2*p2)


def terrestrial_velocities(positions, step, radius):
    """Centered derivative on the common epochs retained at both tested orders."""
    weights = [(-1)**(j+1)*math.comb(2*radius,radius-j)/(j*math.comb(2*radius,radius))
               for j in range(1,radius+1)]
    for i in range(5,len(positions)-5):
        yield [math.fsum(w*(positions[i+j][axis]-positions[i-j][axis])
                         for j,w in enumerate(weights,1))/step for axis in range(3)]


def columns(positions, step=900., radius=5):
    rows = []
    for (x,y,z),(vx,vy,vz) in zip(positions[5:-5],terrestrial_velocities(positions,step,radius)):
        kinetic = ((vx-OMEGA*y)**2+(vy+OMEGA*x)**2+vz*vz)/2
        rows.append((gravity((x,y,z)),kinetic,(vx*vx+vy*vy+vz*vz)/2))
    return rows


def regression(rows, column):
    potential = [r[0] for r in rows]
    kinetic = [r[column] for r in rows]
    u0,k0 = mean(potential),mean(kinetic)
    u,k = [x-u0 for x in potential],[x-k0 for x in kinetic]
    slope = math.sumprod(u,k)/math.sumprod(u,u)
    residual = [y-slope*x for x,y in zip(u,k)]
    rms = math.sqrt(math.sumprod(residual,residual)/len(u))
    ratio = rms/math.sqrt(math.sumprod(u,u)/len(u))
    return slope,rms,ratio


def extract(path):
    # Ignore all clock columns, including any ephemeris missing-clock sentinels.
    positions = {s: [] for s in ('E14','E18')}
    for line in path.read_text().splitlines():
        if line.startswith('P') and line[1:4] in positions:
            positions[line[1:4]].append([float(line[4+j:18+j])*1000 for j in (0,14,28)])
    assert all(len(p)==97 for p in positions.values())
    return {s:{str(order):columns(p,radius=order//2) for order in (8,10)}
            for s,p in positions.items()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify-sp3',type=Path)
    args = parser.parse_args()
    record = json.loads((DATA/'galileo-clock-rank.json').read_text())
    if args.verify_sp3:
        assert hashlib.sha256(args.verify_sp3.read_bytes()).hexdigest() == record['sp3_sha256']
        fresh = extract(args.verify_sp3)
        for sat,products in fresh.items():
            for order,rows in products.items():
                assert all(abs(a-b)<1e-7 for r,s in zip(rows,record['derived'][sat][order])
                           for a,b in zip(r,s))
    for sat,products in record['derived'].items():
        for order,rows in products.items():
            slope,rms,ratio = regression(rows,1)
            wrong_frame = regression(rows,2)[2]
            print(f'{sat}, order {order}: slope {slope:.10f}, RMS {rms:.6f} m²/s², '
                  f'relative residual {ratio:.9g}, terrestrial-speed control {wrong_frame:.7g}')


if __name__ == '__main__':
    main()
