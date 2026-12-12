"""Standalone Woodfinden et al. Table 4 bins, without the repeated DR16 estimate."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.special import ndtri

from experiments.boss_primary_growth import inputs, run_class, spectra
from experiments.class_columns import class_columns

# z, geometry, growth, lower and upper error vectors, correlation
ROWS = np.array([
    [.15,.156,.51,.008,.23,.007,.16,-.351],
    [.26,.273,.44,.008,.16,.008,.14,-.293],
    [.35,.397,.33,.009,.11,.009,.11,-.287],
    [.47,.556,.53,.011,.10,.011,.10,-.158],
    [.54,.642,.64,.012,.077,.012,.077,-.158],
])


def predict(binary,name,fine):
    z = ROWS[:,0]
    pars = inputs(name)
    with TemporaryDirectory() as tmp:
        pars.update({'root':Path(tmp)/'void_', 'write background':'yes',
                     'output':'', 'background_Nloga':80000 if fine else 40000})
        run_class(binary,tmp,pars)
        path, = Path(tmp).glob('*background.dat')
        red,h,d = class_columns(path,('z','H [1/Mpc]','comov. dist.'))
        geometry = CubicSpline(red[::-1],(h*d)[::-1])(z)
    step = .005 if fine else .01
    zs = ((1+z[:,None])*np.exp([-step,step])-1).ravel()
    p = spectra(binary,name,fine,zs,radii=[('',8),('_cb',8)])
    rate = (p[:,::2]-p[:,1::2])/(2*step)
    return np.stack([np.broadcast_to(geometry,rate.shape),rate],axis=-1)


def scores(pred):
    diff = pred-ROWS[:,1:3]
    lo,hi = ROWS[:,3:5],ROWS[:,5:7]
    pulls = np.stack([diff/np.where(diff>0,hi,lo),diff/np.minimum(lo,hi)])
    x,y = np.moveaxis(pulls,-1,0)
    r = ROWS[:,-1]
    return pulls,(x*x+y*y-2*r*x*y)/(1-r*r)


if __name__ == '__main__':
    quantile,cut = ndtri(1-.05/(4*len(ROWS))),-2*np.log(.05/len(ROWS))
    print('limits',quantile,cut)
    for name in ('induced','vacuum'):
        a,b = [predict(Path(sys.argv[1]).resolve(),name,fine) for fine in (False,True)]
        pulls,chi = scores(b)
        movement = [abs(i-j).max() for i,j in zip(scores(a),scores(b))]
        print(name,'fine',b,'pulls',pulls,'scores',chi,'movement',movement,
              'pass',np.all(abs(pulls)<=quantile),np.all(chi<=cut),flush=True)
        assert movement[0]<.01 and movement[1]<.05
