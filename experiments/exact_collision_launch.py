"""Evaluate the registered exact-spectrum controls at a single thermal launch."""
import argparse
import csv
from pathlib import Path
import sys
import tempfile

from experiments.native_collision_launch import build, evaluate, readouts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path)
    args = parser.parse_args()
    writer = None
    with tempfile.TemporaryDirectory(prefix="exact-weak-launch-") as scratch:
        work = Path(scratch)
        binary = build(args.checkout.resolve(), work, exact_launch=True)
        for n in (30, 40):
            for cutoff in (25, 30):
                cases = [(0, "native", None), (1, "exact_grid", None),
                         (2, "exact_positive", None), (2, "exact_positive", "both")]
                if (n, cutoff) == (40, 30):
                    cases.extend([(2, "exact_positive", "nue"), (2, "exact_positive", "nunu")])
                for spectrum, name, omit in cases:
                    collisions = omit != "both"
                    groups = readouts(work, binary, n, collisions, cutoff=cutoff,
                                      spectrum=spectrum, omit=omit)
                    for step in (.05, .1):
                        row = dict(cutoff=cutoff, spectrum=name, omit=omit or "none",
                                   y_first=groups[0][0][0], y_last=groups[0][-1][0])
                        row.update(evaluate(n, collisions, groups, step))
                        if writer is None:
                            writer = csv.DictWriter(sys.stdout, fieldnames=row, lineterminator="\n")
                            writer.writeheader()
                        writer.writerow(row)
                    sys.stdout.flush()


if __name__ == "__main__":
    main()
