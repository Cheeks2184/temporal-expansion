import unittest
from fractions import Fraction as F

from experiments.burst_window import Event, allowed_union, candidates, feasible


class BurstWindowTests(unittest.TestCase):
    def test_unknown_member_can_leave_gaps(self):
        rows = [Event(i, F(t), F(t), F(x), F(x))
                for i, (t, x) in enumerate([(0, 1), (1, 2), (4, 3)])]
        self.assertEqual(allowed_union(rows, 0, 1), [(1, 1), (2, 2), (3, 3)])
        self.assertIsNone(feasible(rows, 0))

    def test_offset_and_timing_boxes(self):
        a = Event(1, F(1), F(2), F(0), F(1))
        b = Event(2, F(4), F(5), F(2), F(2))
        self.assertEqual(feasible([a, b], 0), (1, 4))
        shifted = [Event(e.label, e.earliest+39, e.latest+39, e.min_inverse_square,
                         e.max_inverse_square) for e in (a, b)]
        self.assertEqual(feasible(shifted, 0), (1, 4))

    def test_membership_and_unbounded_direction(self):
        self.assertEqual([e.label for e in candidates()], [1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12])
        self.assertEqual(allowed_union(candidates(3), 13), [(0, None)])
        self.assertAlmostEqual(float(feasible(candidates(), 13)[1]), 270.10892893)
