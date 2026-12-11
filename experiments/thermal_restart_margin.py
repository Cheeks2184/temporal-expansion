"""Exact rational arithmetic for a sufficient angular restart margin."""
import csv
from fractions import Fraction as Q
from math import factorial, prod
from pathlib import Path


def remainder():
    # Certify ln(3.2)<1.164 and cosh(sqrt(1.5)*1.164)<2.22 with positive series.
    d = Q(1164, 1000)
    if sum(d**j/factorial(j) for j in range(10)) <= Q(16, 5):
        raise ArithmeticError("Logarithm bound failed")
    square = Q(3, 2)*d*d
    gain = Q(222, 100)
    upper = sum(square**j/factorial(2*j) for j in range(10))
    upper += square**10/factorial(20)/(1-square/(21*22))
    if upper >= gain:
        raise ArithmeticError("Hyperbolic bound failed")
    phase, abundance = Q(91,100), Q(47,10000)
    def angular(n):
        odd = prod(range(1, 2*n+2, 2))
        return (Q((2*n+1)*factorial(2*n+1), odd**2)*(phase**2/4)**(n-1)
                *(n+phase*(2*n+2))/Q(9,5))
    ratio = angular(8)/angular(7)
    if ratio >= 1:
        raise ArithmeticError("Tail not dominated")
    tail = angular(7)/(1-ratio)
    return Q(1,5)*abundance*Q(189,100)*(1+abundance*(gain-1))*(gain-1)*tail


if __name__ == "__main__":
    error = remainder()
    if error >= Q(22,10**6):
        raise ArithmeticError("Decision margin unresolved")
    data = Path(__file__).resolve().parents[1]/"data"
    with (data/"thermal-uniform-memory.csv").open() as stream:
        for row in csv.DictReader(stream):
            if Q(row["phase_bound"]) > Q(91,100) or Q(row["seed_bound"]) > Q(189,100):
                raise ArithmeticError("Inputs outside rectangle")
    with (data/"thermal-cold-seed.csv").open() as stream:
        margins = [abs(abs(Q(r["response"]))-Q(1,4000)) for r in csv.DictReader(stream)
                   if r["panels"] == "256"]
    if len(margins) != 6 or min(margins) <= error:
        raise ArithmeticError("No common margin")
    print("restart bound", float(error), "minimum archived margin", float(min(margins)),
          "remaining allowance", float(min(margins)-error))

    # Independent arithmetic for the reviewer's L=4 improvement. Evaluate
    # the polynomial majorant at the common phase ceiling, so lower phase
    # bounds for individual modes are unnecessary.
    u = Q(91,100)
    assert Q(5,9)*Q(80,81)**4 < Q(53,100)
    assert Q(1,16*13) < Q(7,100)**2
    alpha = (Q(53,100)+Q(7,100)*2*u)/(1+2*u)
    def coefficient_ratio(n):
        return u**2/4*Q(2*n+2,2*n+1)*(1+(1+2*u)/(n+u*(2*n+2)))
    # Start with the n=1 coefficient then use the closed successive ratios.
    first = Q(10,9)*(1+4*u)
    fifth = first*prod(coefficient_ratio(n) for n in range(1,5))
    tail4 = fifth/(1-coefficient_ratio(5))
    gain, abundance = Q(222,100), Q(47,10000)
    bound4 = (Q(1,5)*abundance*Q(189,100)*(1+abundance*(gain-1))
              *Q(3,4)*Q(1164,1000)**2*gain*tail4*alpha/5)
    if bound4 >= Q(22,10**6):
        raise ArithmeticError("Review refinement did not clear the margin")
    print("L=4 refinement", float(bound4), "remaining allowance", float(min(margins)-bound4))
