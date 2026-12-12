"""Retrospective CMASS summary stress. All residuals have negative sign."""
from itertools import product

MODELS = ((.634888,.45473970),(.634888,.45667737),
          (.63196967,.46497505),(.63196967,.46695154))


def check(geom,growth,total,dilute,rounded):
    # All products of positive inputs are monotone. Independent rounding
    # endpoints intentionally overcover shared error components.
    results = []
    for signs in product((-1,1) if rounded else (0,),repeat=8):
        a,b,c,d,e,f,g,h = signs
        x = (.642+.0005*a-geom)/(.012+.0005*b)
        y = (.64+.005*c-growth)/(total+.0005*d)
        r = .158+.0005*e
        if dilute:
            r *= (.084+.0005*f)*(.019+.0005*g)/((total+.0005*d)*(.020+.0005*h))
        assert min(x,y,r)>0 and r<1
        results.append((x,y,(x*x+2*r*x*y+y*y)/(1-r*r)))
    return [(min(col),max(col)) for col in zip(*results)]


if __name__ == '__main__':
    for model in MODELS:
        for total,dilute in ((.077,False),(.086,False),(.086,True)):
            center = check(*model,total,dilute,False)
            bounds = check(*model,total,dilute,True)
            print(model,total,dilute,'pull',center[1][0],'score',center[2][0],
                  'bounds',bounds[1:])
            assert bounds[0][1]<1.96 and bounds[1][1]<2.80703
            assert bounds[2][1]<9.21034
