import json
import math
import unittest

from experiments.beam_clock import SOURCE, absorption_ratio, rows, transfer


class MovingIon(unittest.TestCase):
    def test_exact_common_cone_and_tilt_degeneracy(self):
        beta = 0.338
        for recoil in (0, 1.7e-10, 0.05):
            prod = absorption_ratio(1, beta, 1, recoil)*absorption_ratio(1, beta, -1, recoil/2)
            self.assertAlmostEqual(prod, 1)
        angle = 0.03
        axis = math.cos(angle)
        ratio = 1/axis
        self.assertAlmostEqual(absorption_ratio(ratio,beta,axis,0)*absorption_ratio(ratio,beta,-axis,0), 1)

    def test_split_derivative_and_recoil_equation(self):
        beta, r, recoil = 0.338, 1.042, 0.03
        t = (1-beta)/math.sqrt(1-(beta/r)**2)
        x = absorption_ratio(r, beta, 1, recoil)
        k = (1-r*r)*recoil
        self.assertAlmostEqual(t*x + k*x*x, 1+k)
        def mean(r):
            return math.sqrt(absorption_ratio(r,beta,1,0)*absorption_ratio(r,beta,-1,0))
        delta = 1e-5
        self.assertAlmostEqual((mean(1+delta)-mean(1-delta))/(2*delta), transfer(beta), places=8)

    def test_shared_rest_calibration(self):
        cases = rows(json.loads(SOURCE.read_text()))
        for actual, expected in zip(cases.values(), [(1.5175,2.3773),(-3.4892,2.3491),(0.7196,2.7417),(-3.3538,2.2616)], strict=True):
            for measured, target in zip(actual, expected):
                self.assertAlmostEqual(measured,target,places=4)
