"""Sufficient signal/noise angle from outward-rounded fine grid extrema of 524."""
from math import sqrt


def required(lo, hi, proxy):
    center, half = (hi**2+lo**2)/2, (hi**2-lo**2)/2
    for low, high in ((.292,.586), (proxy-.017,proxy+.017)):
        room = min(center-(low/.443)**2, (high/.443)**2-center)
        if room <= 0:
            raise ArithmeticError("no symmetric room")
        yield half/room


if __name__ == "__main__":
    for row in ((.935827,.951110,.41466569), (.932622,.968062,.41546345),
                (.932622,.968010,.41546345)):
        print(row, *required(*row))
    # Diagonal whitening by C = diag(2,3.2) in the exact example.
    s1,s2,n1,n2 = .5,2/3.2,.5,1/3.2
    sine = abs(s1*n2-s2*n1)/sqrt((s1*s1+s2*s2)*(n1*n1+n2*n2))
    print("example sine and bound", sine, .05/sine)
    assert .15 < .05/sine
