"""Exact interval supersolutions for two orthogonal growing waves."""
from fractions import Fraction as Q

from experiments.acoustic_retimed_phase import Band


def rounded(x):
    # Outward rounding limits the cost of rational convolution.
    scale = 10**16
    return Band(Q((x.lo*scale)//1, scale), -Q((-x.hi*scale)//1, scale))


def barrier(n, s, t):
    def solve(a, b):
        return [(lam*a+n*b)/((n-1)*(n+lam)) for lam in (Q(3,2), Q(11,6))]
    u = Band(min(solve(s.lo, t.lo)), max(solve(s.hi, t.hi)))
    return rounded((s+u)/n), rounded(u)


def square(k):
    return k[0]**2+k[1]**2


def rows(limit, ratio=1, cosine=0):
    seeds = [(1,0), (-1,0), (0,1), (0,-1)]
    table = [{}, {k: (Band(Q(1,2)), Band(Q(1,2))) for k in seeds}]
    for n in range(2, limit+1):
        sources = {}
        for i in range(1,n):
            for p, (_, u) in table[i].items():
                for q, (density, v) in table[n-i].items():
                    k = p[0]+q[0], p[1]+q[1]
                    if k == (0,0):
                        continue
                    dot = (p[0]*q[0]+ratio**2*p[1]*q[1]
                           + ratio*cosine*(p[0]*q[1]+p[1]*q[0]))
                    def norm(v):
                        return v[0]**2+ratio**2*v[1]**2+2*ratio*cosine*v[0]*v[1]
                    alpha = 1+Q(dot, norm(p))
                    beta = Q(norm(k)*dot, 2*norm(p)*norm(q))
                    s, t = sources.get(k, (Band(0), Band(0)))
                    sources[k] = s+alpha*u*density, t+beta*u*v
        table.append({k: barrier(n, *pair) for k,pair in sources.items()})
    return table


def check(table, amplitude, limit):
    # Uniform shell bound at the final amplitude. Inflate by 1.0001 per
    # order to certify absolute convergence with spatial derivatives.
    a = amplitude*Q(10001,10000)
    shell = [sum(max(d.mag(), u.mag())/Band(square(k)).root().lo
                 for k,(d,u) in table[i].items())*a**i for i in range(1,limit+1)]
    total = sum(shell)
    high = sum(x*y for i,x in enumerate(shell,1) for j,y in enumerate(shell,1) if i+j>limit)
    gamma = Q(limit+1, 2*limit)
    # A finite positive supersolution closes the tail inductively.
    margin = 1-2*gamma*total
    disc = margin**2-4*gamma**2*high
    if margin <= 0 or disc <= 0:
        raise ArithmeticError("no real positive tail barrier")
    tail = (margin-Band(disc).root().lo)/(2*gamma)
    assert gamma*(high+2*total*tail+tail*tail) <= tail
    # Reality pairs +/-k already occur in the sum over all k.
    cost = Band(2).root().hi*tail/amplitude
    for component in (0,1):
        result = sum((table[i][1,1][component]*2*amplitude**(i-1)
                      for i in range(4,limit+1,2)), Band(0))
        if limit >= 10:
            assert -Q(1,400) < result.lo-cost and result.hi+cost < 0
        elif amplitude == Q(1,5):
            assert result.lo-cost < -Q(1,400)
        print(limit, float(amplitude), component, float(total), float(cost),
              float(result.lo-cost), float(result.hi+cost), flush=True)


if __name__ == "__main__":
    table = rows(12)
    for order in (8,10,12):
        for amplitude in (Q(1,10), Q(1,5)):
            check(table, amplitude, order)
