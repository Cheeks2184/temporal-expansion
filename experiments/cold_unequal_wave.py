"""Use the Gram matrix of the 1:5 pair. Mode indices are integer coordinates."""
from fractions import Fraction as Q

from experiments.cold_sum_wave import Band, rows


def assess(table, cosine, amp, n):
    def length(k):
        i, j = k
        return Band(i*i+25*j*j+10*cosine*i*j).root()
    a = amp*Q(10001,10000)
    shells = [sum(max(x.mag(), u.mag())*5/length(k).lo for k,(x,u) in row.items())*a**i
              for i,row in enumerate(table[1:n+1],1)]
    total = sum(shells)
    high = sum(x*y for i,x in enumerate(shells,1) for j,y in enumerate(shells,1) if i+j>n)
    gamma = Q(n+1,2*n)
    m = 1-2*gamma*total
    disc = m*m-4*gamma**2*high
    tail = None
    if m>0 and disc>0:
        tail = (m-Band(disc).root().lo)/(2*gamma)
        assert gamma*(high+2*total*tail+tail**2)<=tail
    print('order', n, 'mu', cosine, 'A', float(amp), 'sum', float(total),
          'tail', float(tail) if tail is not None else None, flush=True)
    if tail is None:
        print("Finite polynomial only. No remainder decision.")
    for k in ((1,1), (3,0)):
        for idx in (0,1):
            result = sum((row[k][idx]*2*amp**(i-1) for i,row in enumerate(table[:n+1])
                          if i>2 and k in row), Band(0))
            error = length(k).hi*tail/(5*amp) if tail is not None else 0
            if tail is not None and amp == Q(1,10):
                if k == (3,0):
                    assert result.lo-error > Q(1,400)
                elif cosine > 0:
                    assert result.hi+error < -Q(1,400)
                else:
                    assert result.mag()+error < Q(1,400)
            print(k, idx, float(result.lo-error), float(result.hi+error), flush=True)


if __name__ == "__main__":
    for cosine in (-Q(1,2), 0, Q(1,2)):
        table = rows(12,5,cosine)
        for amp in (Q(1,10),Q(1,5)):
            assess(table, cosine, amp, 12)
