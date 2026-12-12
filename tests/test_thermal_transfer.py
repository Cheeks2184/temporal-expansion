"""Offline numerical regressions for the thermal and growth error budgets."""
import csv
from math import exp, factorial, log, sqrt
from pathlib import Path
import unittest


class ThermalTransferTest(unittest.TestCase):
    def test_finite_gravity_and_angular_budgets(self):
        # The perturbing density rises as a^4. Integrate before taking the
        # maximum, keeping both the propagated and the direct slip errors.
        beta = 5e-20
        gravity = 100*1e6*beta/4
        self.assertLess(2.5*gravity+1.5*beta*2e6, 3.4e-12)
        for cutoff, ceiling in ((6,2.23e-11),(10,2.21e-27)):
            count = 2*(cutoff-1)
            cost = 2*3.7*5.1*exp(6.25+.143)*.143**count/factorial(count)
            self.assertLess(cost,ceiling)

    def test_primary_penalty_changes(self):
        root = Path(__file__).resolve().parents[1]/'data'
        def scores(name):
            with (root/name).open() as stream:
                return {(r['model'],float(r['delta_tau'])):
                        sum(float(r[key]) for key in ('plik','lowT','lowE'))
                        for r in csv.DictReader(stream) if r.get('fine','1')=='1'}
        fine = scores('clock-planck-calibration.csv')
        more = scores('growth-primary-refinement.csv')
        self.assertEqual(len(more),6)
        for model, shifts in [('induced',(.00121854,-.00485736)),
                              ('vacuum',(-.00387861,-.00971567))]:
            center = more[model,0]-fine[model,0]
            for t,expected in zip((-.01,.01),shifts,strict=True):
                self.assertAlmostEqual(more[model,t]-fine[model,t]-center,expected,places=7)

    def test_dark_restart_and_incident_tilt(self):
        # Scaled fast and slow coordinates in 749, including residual mixing.
        cost = 1.4*(2*.006+.07**2/2)+14e-36
        self.assertLess(cost,.021)
        response = 1.4*exp(.021*log(100))
        self.assertLess(response,1.55)
        self.assertGreater(1-.021*1.55*log(10),.92)
        x = .07/100**.994
        self.assertLess(32*x**2,1.71e-5)
        self.assertLess(3.4*1.55*1e-6*1.71e-5+5e-15,9.03e-11)
        self.assertGreater((1-92*x*x)/3,4/13)

    def test_thermal_corner_brackets(self):
        # Use a deliberately appreciable enthalpy ratio so omitted recoil
        # is detectable. Rows give outgoing w_g,D_g,w_d,D_d in 755's basis.
        from fractions import Fraction as F
        eta = F(2,7)
        rows = [(1,0,0,-eta/3),(0,1,0,0),(0,F(-1,3),1,0),(0,1,-3,1)]
        def bracket(a,b):
            return eta*(a[0]*b[1]-a[1]*b[0])+a[2]*b[3]-a[3]*b[2]
        for i in range(4):
            for j in range(i+1,4):
                self.assertEqual(bracket(rows[i],rows[j]),{(0,1):eta,(2,3):1}.get((i,j),0))
        self.assertLess(sqrt(1.501103e-5*1.01e-22/10),1.24e-14)

    def test_stress_exchange_preserves_brackets_and_total_flux(self):
        from fractions import Fraction as F
        # Basis w0, D0, y, j. An appreciable ratio probes the recoil terms.
        eta = F(2,7)
        a = 1/(1+eta)
        w = (a,-eta*a/3,-eta*a,0)
        d = (0,1,0,-eta*a)
        v = (a,-eta*a/3,a,0)
        i = (0,1,0,a)
        def total(x,y):
            return tuple(u+eta*z for u,z in zip(x,y,strict=True))
        self.assertEqual(total(w,v),(1,-eta/3,0,0))
        self.assertEqual(total(d,i),(0,1+eta,0,0))
        def bracket(x,y):
            return (eta*(x[0]*y[1]-x[1]*y[0])+
                    (1+eta)*(x[2]*y[3]-x[3]*y[2]))
        self.assertEqual(bracket(w,d),eta)
        self.assertEqual(bracket(v,i),1)
        for left in (w,d):
            for right in (v,i):
                self.assertEqual(bracket(left,right),0)

    def test_constant_tension_crossing(self):
        from fractions import Fraction as F
        # Charge subtraction at the calibrated release loses the entire
        # kinetic part in double precision. Use exact rational arithmetic.
        r = F(178,1000)
        xm = r*F(1,10**8)**6
        tension_ratio = 1/(1+xm)
        kinetic = 1-tension_ratio
        self.assertEqual(kinetic/tension_ratio,xm)
        for u in (F(1,10**12),F(1,2),F(1),F(2)):
            free = tension_ratio**2*(1+xm/u)
            rolling = 1/(1+xm*u)
            self.assertEqual(free/rolling-1, xm*(1-u)**2/u/(1+xm)**2)
        # Error margins at the switch and after rolling propagation.
        q_min = 2-(.38/(.65+.38)+.011+1e-26)/2
        self.assertGreater(q_min,1.80)
        self.assertLess((3-q_min)*30+10,2*(q_min-1)*30)
        self.assertLess(125*.00073**2,6.67e-5)
        self.assertLess(5.27e-9*.0667+5e-15,3.52e-10)
