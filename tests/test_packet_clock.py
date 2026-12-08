import unittest

from experiments.packet_clock import readout


class PacketClockTests(unittest.TestCase):
    def test_measured_intervals_and_unwrapping(self):
        low, high = [readout(m,m+1,0.6,0.1,0.01,36000,0.1) for m in (1,2)]
        self.assertGreater(low.ratio_interval[0], high.ratio_interval[1])
        self.assertGreater(low.amplitude_floor, 0.9553)
        self.assertLess(low.max_phase_increment, 0.37)
        self.assertAlmostEqual(low.ratio_interval[0], 0.79905925, places=7)

    def test_uncontrolled_window_and_alias(self):
        for width, error in ((0.1, 0), (0.01, 1.6)):
            with self.assertRaises(ValueError):
                readout(1,2,0.6,0.1,width,36000,error)
