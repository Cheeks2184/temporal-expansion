"""Exact checks for the kinetic cubic bound and constrained shell translations."""
import sympy as sp


def check():
    x, l, t = sp.symbols('x l t')
    residual = (x-l)*(x-t)**2*(x+l+2*t)
    assert sp.degree(sp.expand(x**4-residual), x) == 2
    # Angular averages of the Taylor coefficients in three dimensions.
    e = sp.Symbol('E', positive=True)
    def lap(f):
        return (1-e**-2)*f.diff(e,2)+(2/e+e**-3)*f.diff(e)

    a = lap(e)/6
    b = lap(e-1/e)/6
    c = sp.Rational(6,35)*lap(lap(4*e-1/e))/120
    f = lap(e-2/e+e**-3)/6
    formulas = (a,b,c,f)
    targets = ((2/e+e**-3)/6,a+e**-5/2,-sp.Rational(3,20)*e**-9,a+2/e**5-sp.Rational(5,2)/e**7)
    assert all(sp.simplify(u-v)==0 for u,v in zip(formulas,targets,strict=True))
    # One exact nonsingular witness. Common scale is free for the plateau.
    mat = sp.Matrix([[sp.simplify(y.subs(e,k)) for k in (2,3,4,5)] for y in formulas])
    weights = mat.inv()*sp.Matrix([0,0,0,1])
    assert all(w!=0 for w in weights)
    cols = [weights[i]*sp.Matrix([1,2*aa,2*sign*aa,2*sign*bb,4*sign*cc])
            for i,(aa,bb,cc,_) in enumerate(mat.T.tolist()) for sign in (1,-1)]
    assert sp.Matrix.hstack(*cols).rank()==5
    assert mat*weights==sp.Matrix([0,0,0,1])
    print('shell energy labels 2,3,4,5; weights',list(weights),'constraint rank 5')


if __name__ == '__main__':
    check()
