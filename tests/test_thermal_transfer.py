"""Offline numerical regressions for the thermal and growth error budgets."""
import csv
from math import exp, factorial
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
