"""Numerical constants in the analytic finite-launch comparison in note 580."""
from math import exp
import unittest


class LocalLaunch(unittest.TestCase):
    def test_early_box(self):
        # Most positive exponent on each contracting face.
        prior = .1*exp(.04)
        self.assertLess(.4*prior**6,1e-6)
        self.assertGreater(.1/prior**3,88)
        self.assertGreater(1.5*88/89,1.48)
        self.assertLess(-1.48-3+12e-6,-4.47)
        self.assertLess(3-1.48+3e-6,1.53)
        self.assertGreater((1-exp(-1.97*.04))/.04,1.8)
        self.assertGreater(6*.999999*(1-exp(-.97*.04))/.10,2.2)
        self.assertLess(exp(.24),1.28)
        self.assertLess(exp(.20)/(.999999**2),1.23)

    def test_late_box(self):
        ratio = .4*exp(.006)
        self.assertLess(ratio/(1+ratio),.29)
        self.assertLess(2.98*exp(.00298),4)
        self.assertLess(6*.85*exp(.00085)/2.5,4)
        early = .04*(.1/1e-6)**(-1.8)
        self.assertLess(early*10**4,.001)
        self.assertLess((6*.29+2.5)*early*10**4/2,1e-6)
        self.assertLess(11*.4*.1**6*.04/2,1e-6)
