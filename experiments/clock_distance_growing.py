"""Luminosity-distance sky monopole at the vertex of a growing-mode light cone."""
import numpy as np

from experiments.clock_growing_acceleration import states


def response(k,fine):
    for b,f,g,q2,m,p,d,z,_ in states(k,fine):
        qdec = b+f-1
        h = 1-g
        # Ricci shift includes the proper rest mass conversion on the tilted slice.
        dark = -(3-2*b)*g*(7+9*g)*h*d*d/12
        tilt = (b-4*f)*q2*z*z/6
        shear = -2*(3+2*qdec)*p*p/15
        tide = -4*p*(b*m+f*d)/15
        yield (dark+tilt+shear+tide)/m**2, (shear-4*p*b*m/15)/m**2


if __name__ == '__main__':
    for k in (150,300,600):
        a,b = (np.array(list(response(k,f))) for f in (False,True))
        print(k,b,abs(a-b).max())
        assert abs(a-b).max() < 1e-5
