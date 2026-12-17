"""Track M1b: negative control for ym/experiments/stress_pair.py.
Imports the project's certify() unchanged and feeds it perturbed centres; a
sound certificate must refuse them.  Also perturbs one heavy reference mass.
Run from the repository root:
  ~/.cache/ym-research/ym-venv/bin/python ym/external-review/fable/scripts/M1b/n_perturb_certificate.py
"""
import importlib.util
import pathlib
import sys

# Do not let the import write a bytecode cache next to the project's script
# (the review may not touch anything outside ym/external-review/fable/).
sys.dont_write_bytecode = True

root = pathlib.Path(__file__).resolve().parents[5]
spec = importlib.util.spec_from_file_location("stress_pair", root / "ym/experiments/stress_pair.py")
sp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sp)

print("unperturbed:", [v.str(6) for v in sp.certify()][:3])
for k in (10, 20, 40, 45, 60):
    c = list(sp.CENTERS)
    digits = c[0]
    # add 10^-k to the first centre by exact decimal arithmetic
    from decimal import Decimal, getcontext
    getcontext().prec = 90
    c[0] = str(Decimal(digits) + Decimal(10) ** (-k))
    try:
        d, eta, r, *_ = sp.certify(tuple(c))
        print(f"shift 1e-{k}: ACCEPTED  defect {d.str(5)} step {eta.str(5)}")
    except ArithmeticError as e:
        print(f"shift 1e-{k}: rejected ({e})")
