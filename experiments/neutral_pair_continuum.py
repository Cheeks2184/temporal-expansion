"""Linear neutral-current launch projection on energy-conserving subdomains."""
import argparse
import csv
import ctypes
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import numpy as np
from scipy.integrate import quad
from scipy.special import expit, roots_legendre

from experiments.native_collision_launch import REVISION


def angular_library(checkout, work, electron=False):
    # Reuse only the pinned angular polynomials. No upstream files are changed.
    src = subprocess.check_output(["git", "-C", checkout, "show",
                                   REVISION+":sources/interactions.f90"], text=True)
    start = src.index("elemental function D1_full")
    end = src.index("end function PI2_ne_f")+len("end function PI2_ne_f")
    source = work/"angular.f90"
    source.write_text("""module angular
implicit none
integer,parameter :: dl=kind(1.d0)
contains
""" + src[start:end] + """
subroutine angular_vec(n,y,values) bind(C)
use iso_c_binding
integer(c_int),value :: n
real(c_double) :: y(4,n), values(2,n)
integer :: j
do j=1,n
 values(:,j)=PI2_ne_f(y(1,j),y(2,j),y(3,j),y(4,j),y(2,j),y(4,j))
end do
end subroutine
subroutine charged_vec(n,y,values) bind(C)
use iso_c_binding
integer(c_int),value :: n
real(c_double) :: y(7,n), values(3,n), a,b,c,d
integer :: j
do j=1,n
 a=y(1,j)
 b=y(2,j)
 c=y(3,j)
 d=y(4,j)
 if (y(7,j)>0) then
   values(1:2,j)=PI2_nn_f(a,b,c,d,y(5,j),y(6,j))
   values(3,j)=PI1_12_full(a,b,c,d)
 else
   values(1:2,j)=PI2_ne_f(a,b,c,d,y(5,j),y(6,j))
   values(3,j)=PI1_13_full(a,b,c,d)
 end if
end do
end subroutine
end module
""")
    binary = work/"angular.so"
    subprocess.run(["gfortran","-O2","-ffree-line-length-none","-shared","-fPIC",
                    source,"-o",binary], cwd=work, check=True)
    lib = ctypes.CDLL(str(binary))
    function = lib.charged_vec if electron else lib.angular_vec
    pointer = np.ctypeslib.ndpointer(dtype=np.float64, flags="C_CONTIGUOUS")
    function.argtypes = [ctypes.c_int, pointer, pointer]
    function.restype = None
    def kernels(y):
        size = 3 if electron else 2
        inputs = np.ascontiguousarray(y.reshape(7 if electron else 4,-1).T)
        values = np.empty((len(inputs),size))
        function(len(inputs),inputs,values)
        return values.T.reshape((size,)+y.shape[1:])
    return kernels


def shape(y):
    xi = .1
    scale = (1+30*xi**2/(7*np.pi**2)+15*xi**4/(7*np.pi**4))**(-.25)
    return .5*(expit(xi-y/scale)+expit(-xi-y/scale))-expit(-y)


def integrate(kernel, order, norm=None, collect=None):
    nodes, weights = roots_legendre(order)
    u, w = (1+nodes)/2, weights/2
    number = quad(lambda y:y*y*shape(y),0,np.inf,epsabs=1e-15)[0]
    if abs(number/.0010581164-1) > 1e-6:
        raise ArithmeticError("Launch normalization changed")
    total = np.zeros(3)
    edges = [0,2,5,10,20,35,50,65]
    for lo, hi in zip(edges,edges[1:]):
        e = (lo+(hi-lo)*u)[:,None,None]
        for side in (0,1):
            x = ((side+u)/2)[None,:,None]
            small = np.minimum(x,1-x)
            for left, width in ((0,small),(small,1-2*small),(1-small,small)):
                z = left+width*u
                y = np.stack(np.broadcast_arrays(e*x,e*(1-x),e*z,e*(1-z)))
                pa, sc = kernel(y)
                f = expit(-y)
                block = expit(y)
                h1,h2,h3,h4 = shape(y)/(f*block)
                measure = ((hi-lo)*.5*width*e**2*w[:,None,None]*w[None,:,None]*w
                           *f[0]*f[1]*block[2]*block[3])
                if collect is not None:
                    collect(y, measure, pa, sc)
                elastic = 4*(h3-h1)+h4-h2
                pair = h3+h4-4*(h1+h2)
                # The neutral factor 1/4 and the Hermitian doubling give 1/2.
                terms = ((pa+sc)*elastic, pa*pair, -3*pa*(h1+h2))
                if norm is not None:
                    # Pair each kick with its reverse and the partner permutation.
                    incoming, outgoing = h1+h2, h3+h4
                    symmetric = (2*incoming*outgoing-4*(incoming**2+outgoing**2))/4
                    terms = ((pa+sc)*elastic*h1, pa*pair*h1,
                             .5*(pa+sc)*elastic*(h1-h3)+pa*symmetric)
                total += np.array([np.sum(measure*t) for t in terms])/(2*(number if norm is None else norm))
        if hi >= 35:
            elastic, pair, reduced = total
            yield dict(order=order, cutoff=hi, number=number, elastic=elastic, pair=pair,
                       reduced=reduced, relative_difference=abs((elastic+pair)/reduced-1))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    with TemporaryDirectory() as scratch:
        kernel = angular_library(args.checkout.resolve(), Path(scratch))
        rows = [r for n in (10,16,24) for r in integrate(kernel,n)]
    with args.output.open("w",newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0],lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
