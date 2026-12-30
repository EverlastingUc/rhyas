"""Exact checks of radial degeneracy, Schwarzschild trace, horizon limit,
weak-field poles, and leading inverse-power exterior correction."""
import sympy as s
def main():
    al,be,l,K=s.symbols('alpha beta ell K', real=True, nonzero=True)
    X,Y,Z,W=s.symbols("X Y Z W",real=True)
    k=4*(X**2+2*Y**2+2*Z**2+W**2)
    F=al*l**2*K/(1+be*l**4*K)
    fk=s.diff(F,K); fkk=s.diff(fk,K)
    trace=s.factor(2*K*fk-2*F)
    assert trace==-2*al*be*l**6*K**2/(1+be*l**4*K)**2
    print("Ricci-flat trace:", trace)
    # Hessian wrt X, V=-Z; metric-dependent change of variables has nonzero
    # Jacobian in an ordinary static patch.
    g=s.Matrix([8*X,16*Z]); H0=s.diag(8,16)
    H=fk.subs(l,1)*H0+fkk.subs(l,1)*g*g.T
    determinant=s.factor(H.det()).subs(K,k)
    expected=128*al**2*(1-12*be*X**2+8*be*Y**2-24*be*Z**2+4*be*W**2)/(1+be*k)**5
    assert s.simplify((determinant-expected)*(1+be*k)**5)==0
    print("Hessian det in sectional variables:",determinant)
    u,v=s.symbols("u v")
    assert s.factor((1-12*be*X**2+8*be*Y**2-24*be*Z**2+4*be*W**2).subs({X:u,Y:u,Z:-v,W:-v})-(1-4*be*u**2-20*be*v**2))==0
    # Quadratic curvature expansion with Gauss-Bonnet identity
    a=-al*l**2;b=4*al*l**2
    m0=s.factor(1/(6*a+2*b));m2=s.factor(-1/b)
    z=s.symbols("z")
    assert s.simplify(1/(z*(1+b*z))-(1/z-1/(z+1/b)))==0
    print("mass squared spin0:",m0,"spin2:",m2)
    # Horizon expansions
    r,h,ah,bh,a2,b2=s.symbols("r h ah bh a2 b2",positive=True)
    q=s.symbols("q",real=True)
    A=ah*q+a2*q*q;B=bh*q+b2*q*q
    Xh=B*s.diff(A,q,2)/(2*A)-B*s.diff(A,q)**2/(4*A*A)+s.diff(A,q)*s.diff(B,q)/(4*A)
    lim=s.factor(s.limit(Xh,q,0))
    assert s.simplify(lim-(3*bh*a2/ah+b2)/4)==0
    print("X at simple horizon:",lim)
    # Far-field particular source from -alpha*beta*K^2 in Planck units
    # Use exact Schwarzschild f(r) and independently vary the curvature term.
    m=s.symbols('M',real=True,nonzero=True)
    A,Ap,App,B,Bp=s.symbols('A Ap App B Bp', positive=True)
    X0=B*App/(2*A)-B*Ap**2/(4*A*A)+Ap*Bp/(4*A)
    Y0=B*Ap/(2*r*A); Z0=-Bp/(2*r); W0=(1-B)/r**2
    K0=4*(X0**2+2*Y0**2+2*Z0**2+W0**2)
    L=-al*be*r**2*s.sqrt(A/B)*K0**2
    f=1-2*m/r
    sub={A:f,Ap:s.diff(f,r),App:s.diff(f,r,2),B:f,Bp:s.diff(f,r)}
    parts=[s.factor(s.diff(L,j).subs(sub,simultaneous=True)) for j in (A,Ap,App,B,Bp)]
    EA=s.factor(parts[0]-s.diff(parts[1],r)+s.diff(parts[2],r,2))
    EB=s.factor(parts[3]-s.diff(parts[4],r))
    print("exact K^2 source E_A on Schwarzschild:",EA)
    print("exact K^2 source E_B on Schwarzschild:",EB)
    cA=s.simplify(s.limit(r**9*EA,r,s.oo));cB=s.simplify(s.limit(r**9*EB,r,s.oo))
    da,db=s.symbols("da db")
    coeff=s.solve([8*db+cA,db-9*da+cB],[da,db])
    print("leading residuals:",cA,cB)
    print("metric particular coefficients at r^-9:",coeff)
    # The leading r^-11 scalar curvature must cancel, since trace source is r^-12.
    # Linear Ricci scalar R=-A''-2A'/r-2B'/r-2(B-1)/r²
    A9=coeff[da]/r**9;B9=coeff[db]/r**9
    R9=-s.diff(A9,r,2)-2*s.diff(A9,r)/r-2*s.diff(B9,r)/r-2*B9/r**2
    assert s.simplify(R9)==0
    print("leading r^-11 trace cancellation verified")
    # Order reduction: leading ell^6 particular exterior in the GR branch.
    # Ignore quadratic-curvature variation on the correction (order ell^8)
    # and higher powers in F(K). Keep the full r/M dependence.
    lam=al*be
    aext=-1024*lam*m**3/r**9+1408*lam*m**4/r**10
    bext=-4608*lam*m**3/r**9+8576*lam*m**4/r**10
    assert s.factor(-(bext+r*s.diff(bext,r))/f+EA)==0
    assert s.factor((bext+r*f*s.diff(aext,r)-r*s.diff(f,r)*aext)/f**2+EB)==0
    print("order-reduced A correction:",s.factor(aext))
    print("order-reduced B correction:",s.factor(bext))
    # Formal observables of the exterior branch. Not results for a regular core.
    ph=s.factor(-(r*s.diff(aext,r)-2*aext).subs(r,3*m)/s.diff(r*s.diff(f,r)-2*f,r).subs(r,3*m))
    sh=s.factor(-aext.subs(r,3*m)/(2*f.subs(r,3*m)))
    hor=s.factor(-aext.subs(r,2*m)/s.diff(f,r).subs(r,2*m))
    assert s.factor(aext.subs(r,2*m)-bext.subs(r,2*m))==0
    print("formal photon-sphere shift:",ph,"shadow fractional shift:",sh,"simple root shift:",hor)
if __name__=='__main__': main()
