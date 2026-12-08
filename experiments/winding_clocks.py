"""Exact winding degeneracy example; units c=t0=1."""
from math import cos, exp, log, pi, sin


def perturbed(t, amplitude=0.1):
    if t <= 0 or abs(amplitude) >= 1:
        raise ValueError("Require positive proper time and a regular conformal clock")
    y = log(t)
    g = 1+amplitude*cos(y)
    j = 1+amplitude*sin(y)/g
    jprime = amplitude*(cos(y)+amplitude)/g**2
    return {"scale": t/g, "conformal_distance": y+amplitude*sin(y),
            "tH": j, "t2_Hdot": jprime-j, "t2_acceleration": jprime-j+j*j}


if __name__ == "__main__":
    for y in (0, pi):
        t = exp(y)
        emit, receive = perturbed(t), perturbed(exp(y+2*pi))
        print(f"log(t/t0)={y:.4f}: conformal distance "
              f"{receive['conformal_distance']-emit['conformal_distance']:.8f}, "
              f"1+z={receive['scale']/emit['scale']:.7f}, "
              f"t² a''/a={emit['t2_acceleration']:+.7f}")
