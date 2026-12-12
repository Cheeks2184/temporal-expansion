"""Check forecast identities using archived theory columns only."""
import csv
import math
from pathlib import Path
import unittest


class RestrictedResolution(unittest.TestCase):
    def test_prefixes(self):
        path = Path(__file__).resolve().parents[1]/"data"/"act-restricted-resolution.csv"
        with path.open() as stream:
            archive = [{k: float(v) for k, v in row.items()} for row in csv.DictReader(stream)]
        self.assertEqual(len(archive), 20)
        for fine in (0, 1):
            rows = [row for row in archive if row["fine"] == fine]
            self.assertEqual([row["n"] for row in rows], list(range(1, 11)))
            for row in rows:
                for kind in ("linear", "hm"):
                    self.assertLessEqual(row["profile_"+kind], row["sep_"+kind])
                    self.assertLess(row["sep_"+kind], .5)
                for model in ("vac", "rolling"):
                    self.assertEqual(row["move_"+model] <= .25, row["n"] <= 4)
            # Prefix Cholesky coordinates add nonnegative squared components.
            for name in ("sep_linear", "sep_hm", "move_vac", "move_rolling"):
                raw = [r[name]**2/(790-r["n"]) for r in rows]
                self.assertTrue(all(math.isfinite(x) for x in raw))
                self.assertEqual(raw, sorted(raw))
        for nominal, fine in zip(archive[:10], archive[10:]):
            for key in nominal:
                if key.startswith(("move_", "sep_", "profile_")):
                    self.assertLess(abs(nominal[key]-fine[key]), .05)
