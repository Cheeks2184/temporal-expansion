"""Replay the 16 published slope estimates, separate from the ratio means."""
import json
from math import sqrt
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1] / "data" / "wuhan-tide.json"


def response(rows):
    weights = [1/error**2 for _, _, error in rows]
    total = sum(weights)
    estimate = sum(w*slope for w, (_, slope, _) in zip(weights, rows))/total
    # Alignment of standardized errors saturates the fixed-weight upper bound.
    max_sd = sum(w*error for w, (_, _, error) in zip(weights, rows))/total
    q = sum(w*(slope-estimate)**2 for w, (_, slope, _) in zip(weights, rows))
    return estimate, 1/sqrt(total), max_sd, q


if __name__ == "__main__":
    rows = json.loads(SOURCE.read_text())["rows"]
    estimate, diagonal, largest, q = response(rows)
    print(f"A = {estimate:.6f}, independent SD {diagonal:.6f}, maximum SD {largest:.6f}")
    print(f"Q = {q:.5f} on {len(rows)-1} degrees of freedom in the diagonal model")
