"""Second-order coefficients from the normalized lapse-weighted mean."""
from sympy import symbols, simplify, Rational as Q

g, t, l, theta, shear, R, grad = symbols("g t l theta shear R grad")
# Sensitivity of the normalized weight α dV / V, up to a spatial constant.
rate = (1+g)*(t-theta*l)
# In the weighted mean derivative, eliminate normal Ricci with the
# Hamiltonian constraint. Leave mean sources and stress for the end.
# 3 A = b²/3 - <α² θ²>/2 - <α² R>/4 - 3<α² shear>/4
#         + Cov_weighted(θ,rate log weight) - gradient - stress.
# The mean θ² is determined by the integrated Hamiltonian constraint.
b2 = -t**2 + 2*theta*l*t + 3*shear/2  # omit mean R and energy here
weighted_theta2 = 3*shear/2 + 4*theta*l*t + theta**2*l**2
direct = b2/3 - weighted_theta2/2 - l*R/2 - 3*shear/4 + t*rate - grad
target = ((2+3*g)*t**2/3-(7+3*g)*theta*l*t/3-theta**2*l**2/2
          -shear-l*R/2-grad)
assert simplify(direct-target) == 0
# The dropped curvature mean cancels with the unweighted curvature term.
assert simplify(-3*R/2*(Q(1,3)-Q(1,2))-R/4) == 0
h = 1-g
material = -h/(12*g)+(g-h-g*h/2)/(2*g)
assert simplify(material-(Q(1,2)-h*(7/(12*g)+Q(1,4)))) == 0
print("weighted expansion, mean curvature and dark stress verified")
