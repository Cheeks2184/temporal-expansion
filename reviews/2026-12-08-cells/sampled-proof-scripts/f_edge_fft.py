"""Dense-in-frequency check of the edge estimate in note 84 via FFT, plus the stationary-phase constant."""
import numpy as np, mpmath as mp
from math import pi, exp, sqrt
a=1.0; L=1.0; T=0.4; b=a/2
u=exp(-pi*L/b); Kc=float(mp.ellipk(1-u)); coef=pi**2/(2*b*Kc)
Npts=2**22
t=np.linspace(-16,16,Npts,endpoint=False); dt=t[1]-t[0]
r=np.exp(pi*t/b)
speed=coef*np.sqrt(r/((r+u)*(1+r)))
phi=np.concatenate([[0],np.cumsum((speed[1:]+speed[:-1])/2)*dt])
curv=speed*(pi/(2*b))*(u-r*r)/((r+u)*(r+1))      # phi''
z=t+1j*b; x0=-L/2
chi=np.exp(-t*t/2)
kP=((z-x0)**2+b*b)*np.exp(-z*z)/((z-T)*chi)
kB=np.exp(-z*z)/((z-T)*chi)
# stationary-phase prediction for sup_xi sqrt(n)|I|: for each frequency level there are two stationary
# points (one each side of x0) -> upper envelope is the sum of the two single-point amplitudes.
amp=np.abs(kP)*np.sqrt(2*pi/np.maximum(np.abs(curv),1e-300))
mask=(np.abs(t-x0)>1e-3)&(np.abs(t)<8)
print("single-point stationary-phase constant max_t |kappa| sqrt(2pi/|phi''|) =",amp[mask].max(),"at t=",t[mask][amp[mask].argmax()])
# pair sum: match points with equal speed on both sides
left=t<x0; right=t>x0
sl=speed[left&mask]; al=amp[left&mask]; sr=speed[right&mask]; ar=amp[right&mask]
order=np.argsort(sr); pair=al+np.interp(sl,sr[order],ar[order])
print("two-point envelope max =",pair.max())
print("    n    sqrt(n) sup|I_P|   n^(1/3) sup|I_bare|   xi*/(n peak) at sup")
peak=speed.max()
for n in (16,64,256,1024,4096,16384,65536):
    if n*peak*1.3 > pi/dt: 
        print(n,"skipped (Nyquist)"); continue
    base=np.exp(1j*n*phi)
    FP=np.fft.fft(kP*base)*dt; FB=np.fft.fft(kB*base)*dt
    freqs=2*pi*np.fft.fftfreq(Npts,dt)
    i=np.abs(FP).argmax()
    print(f"{n:6d}   {sqrt(n)*np.abs(FP).max():9.5f}        {n**(1/3)*np.abs(FB).max():9.5f}        {abs(freqs[i])/(n*peak):.4f}")
