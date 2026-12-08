"""Extract exact range-squared polynomials on the PTB exposure hulls from DE440s."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import gzip
import json
import sys

from jplephem.spk import SPK
from experiments.clock_exposures import load, ROUND
from experiments.ptb_clock import DATA

KERNEL_SHA = 'c1c7feeab882263fc493a9d5a5b2ddd71b54826cdf65d8d17a76126b260a49f2'


def chebyshev_on_block(coeffs, offset, scale):
    # Clenshaw recurrence in the common four-day monomial coordinate.
    last, prev = [], []
    for coeff in reversed(coeffs[1:]):
        new = [F(0)]*(len(last)+1)
        for k, v in enumerate(last):
            new[k] += 2*offset*v
            new[k+1] += 2*scale*v
        for k,v in enumerate(prev):
            new[k] -= v
        new[0] += F(float(coeff))
        prev, last = last, new
    res = [F(0)]*(len(last)+1)
    for k,v in enumerate(last):
        res[k] += offset*v
        res[k+1] += scale*v
    for k,v in enumerate(prev):
        res[k] -= v
    res[0] += F(float(coeffs[0]))
    return res


def build(path):
    assert sha256(path.read_bytes()).hexdigest() == KERNEL_SHA
    kernel = SPK.open(str(path))
    segments = [kernel[pair].load_array() for pair in ((0,3),(3,399),(0,10))]
    assert all(t == 2396752.5 for t,_,_ in segments)
    first = -3248  # kernel start as MJD (TDB): JD 2396752.5 - 2400000.5
    need = set()
    for _,a,b,_ in load():
        for j in range(int((a-ROUND-first)//4), int((b+ROUND+.001-first)//4)+1):
            need.add(first+4*j)
    output = {}
    for start in sorted(need):
        xyz = [[F(0)]*13 for _ in range(3)]
        for sign,(_,width,coeff) in zip((1,1,-1),segments):
            width = int(width)
            j = (start-first)//width
            offset = F(2*(start+2-first-j*width),width)-1
            for axis in range(3):
                values = chebyshev_on_block(coeff[axis,j], offset, F(4,width))
                for k,v in enumerate(values):
                    xyz[axis][k] += sign*v/F(1495978707,10)
        square = [F(0)]*25
        for series in xyz:
            for i,v in enumerate(series):
                for j,w in enumerate(series):
                    square[i+j] += v*w
        # Round exactly to integer multiples of 10^-30. The sum of coefficient
        # errors on |x|<=1 is <=25*0.5e-30, much smaller than binary replay error.
        output[start] = [round(v*10**30) for v in square]
    kernel.close()
    raw = json.dumps(output,separators=(',',':')).encode()
    (DATA/'e3-sr-range-blocks.json.gz').write_bytes(gzip.compress(raw,mtime=0))


if __name__ == '__main__':
    build(Path(sys.argv[1]))
