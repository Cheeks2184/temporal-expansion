"""Exact endpoint arithmetic for the frozen pair boundary at z=50."""
from fractions import Fraction as Q
from math import factorial


def series(t2, odd):
    # cos(t) or sin(t)/t, depending only on the rational squared argument.
    return sum(Q((-t2)**j, factorial(2*j+odd)) for j in range(201))


def check():
    assert Q(100**401, factorial(401)) < Q(1,10**60)
    s = 50*series(2500,1)
    c = series(2500,0)
    b = -Q(5,4)-Q(7,12)*series(10000,0)+series(5000,0)/2+4*c/3
    bp = Q(7,6)*100*series(10000,1)-50*series(5000,1)-4*s/3
    for value, lower in zip((s,c,b,bp),(-263,964,-479,-948)):
        margin = Q(1,10**55)
        assert Q(lower,1000)+margin < value < Q(lower+1,1000)-margin
        print(lower,'< 1000 x <',lower+1)


if __name__ == '__main__':
    check()
