"""Symbolic checks for GB identity, reduced Euler equations, centre recurrence."""
import sympy as s
from static import centre,calc
import numpy as np

def main():
    r=s.symbols('r',positive=True)
    A,B,p=[s.Function(k)(r) for k in ("A","B","p")]
    f,V=s.Function('f'),s.Function('V')
    H=s.diff(A,r)/A;y=s.diff(p,r);fp=s.diff(f(p),p);fpp=s.diff(fp,p)
    Bp=s.diff(B,r);D=r-2*(3*B-1)*fp*y
    X=B*(s.diff(H,r)/2+H*H/4)+Bp*H/4
    Y=B*H/(2*r); Z=-Bp/(2*r);W=(1-B)/r**2
    # GB= -8(X W+2 Y Z) in this sectional convention.
    GB=-8*(X*W+2*Y*Z)
    total=4*s.diff(s.sqrt(B/A)*(B-1)*s.diff(A,r),r)/(s.sqrt(A/B)*r**2)
    # SymPy cannot assume positive function values; force square-root simplifications with positive symbol replacements.
    jets={A:s.Symbol('AA',positive=True),B:s.Symbol('BB',positive=True)}
    def clean(e):return s.factor(s.simplify(e.xreplace(jets)))
    assert clean(GB-total)==0
    L=s.sqrt(A/B)*(2*(1-B-r*Bp)-r*r*(B*y*y/2+V(p)))-4*fp*y*s.sqrt(B/A)*(B-1)*s.diff(A,r)
    EA=1-B-r*r*(B*y*y/4+V(p)/2)-D*Bp+4*B*(B-1)*(fpp*y*y+fp*s.diff(y,r))
    EB=B-1+r*r*(V(p)/2-B*y*y/4)+B*H*D
    EP=r*r*B*s.diff(y,r)+(2*r*B+r*r*(Bp+B*H)/2)*y-r*r*s.diff(V(p),p)+4*B*fp*((B-1)*(s.diff(H,r)+H*H/2)+(3*B-1)*Bp*H/(2*B))
    for z,E,norm in [(A,EA,A/s.sqrt(A/B)),(B,EB,B/s.sqrt(A/B)),(p,EP,1/s.sqrt(A/B))]:
        exact=(s.diff(L,z)-s.diff(s.diff(L,s.diff(z,r)),r))*norm
        assert clean(exact-E)==0, z
    print("GB divergence and all three reduced Euler equations: exact symbolic equality")
    # Exact known metrics: Schwarzschild and de Sitter.
    M,h=s.symbols('M h',real=True)
    for N,K,G in [(1-2*M/r,48*M*M/r**6,48*M*M/r**6),(1-h*r*r,24*h*h,24*h*h)]:
        sub={A:N,B:N}
        assert s.simplify((4*(X*X+2*Y*Y+2*Z*Z+W*W)).subs(sub).doit()-K)==0
        assert s.simplify(GB.subs(sub).doit()-G)==0
    print("Schwarzschild and constant-curvature invariant checks: passed")
    n,t,a,b,F=s.symbols("n t a b F")
    mat=s.Matrix([[0,-(2*n+1)*t,8*n*(2*n+1)*b*F],[2*n*t,1,-16*n*a*F],[8*n*(2*n+1)*b*F,8*(2*n+1)*a*F,2*n*(2*n+1)]])
    det=4*n*n*(2*n+1)**2*(t*t+64*a*b*F*F*t-16*b*b*F*F)
    assert s.factor(mat.det()-det)==0
    # Cross-check the general recurrence at n=2 and 3 by directly expanding the equations.
    for k in [2,3]:
        an,bn,cn=s.symbols("an bn cn")
        a0,b0,c0,F0=map(s.Rational,["1/11","-1/7","1/13","2/17"])
        pp0=s.Rational(1,3)
        AA=1+a0*r*r+an*r**(2*k)
        BB=1+b0*r*r+bn*r**(2*k)
        PP=pp0+c0*r*r+cn*r**(2*k)
        delta=PP-pp0
        FF=F0+s.Rational(1,19)*delta+s.Rational(1,23)*delta**2
        VV=s.Rational(1,29)+s.Rational(1,31)*delta+s.Rational(1,37)*delta**2
        YY=s.diff(PP,r); HH=s.series(s.diff(AA,r)/AA,r,0,2*k).removeO()
        DD=r-2*(3*BB-1)*FF*YY
        # potential derivative and f second derivative
        F2=s.Rational(1,19)+s.Rational(2,23)*delta; V1=s.Rational(1,31)+s.Rational(2,37)*delta
        expr=[1-BB-r*r*(BB*YY*YY/4+VV/2)-DD*s.diff(BB,r)+4*BB*(BB-1)*(F2*YY*YY+FF*s.diff(YY,r)),
        BB-1+r*r*(VV/2-BB*YY*YY/4)+BB*HH*DD,
        r*r*BB*s.diff(YY,r)+(2*r*BB+r*r*(s.diff(BB,r)+BB*HH)/2)*YY-r*r*V1+4*FF*(BB*(BB-1)*(s.diff(HH,r)+HH*HH/2)+(3*BB-1)*s.diff(BB,r)*HH/2)]
        actual=s.Matrix([s.expand(v).coeff(r,2*k) for v in expr]).jacobian([an,bn,cn])
        expected=mat.subs({n:k,t:1-8*c0*F0,a:a0,b:b0,F:F0})
        assert actual==expected,(k,actual-expected)
    print("All-order recurrence determinant factored; n=2 and n=3 direct checks passed")
    p0=.5;eta=1;m2=g=.1
    a,b,c,t=centre(p0,eta,m2,g);F=eta*p0*np.exp(-p0*p0/2)
    print("example centre jet determinant factor:",t*t+64*a*b*F*F*t-16*b*b*F*F)
    # Exact de Sitter branch when the constant-scalar equation is satisfied.
    dd=s.Symbol("d", positive=True); V0=6*dd; F0=s.Symbol("F0",real=True); V1=24*dd**2*F0
    subds={A:1-dd*r*r,B:1-dd*r*r,s.diff(p,r):0,s.diff(p,r,2):0,fp:F0,fpp:0,V(p):V0,s.diff(V(p),p):V1}
    for E in [EA,EB,EP]:
        assert s.simplify(E.subs(subds,simultaneous=True).doit())==0
    print("exact constant-scalar de Sitter branch verified")
    # Nonextremal horizon: series substitute into three exact normalized Euler equations.
    x,h,aa,bb,dd,yy,zz,F,F2,V0,V1=s.symbols("x h aa bb dd yy zz F F2 V0 V1",real=True)
    rr=h+x; BH=bb*x+dd*x*x; HH=1/x+aa; YH=yy+2*zz*x
    FH=F+F2*yy*x; VH=V0+V1*yy*x
    DH=rr-2*(3*BH-1)*FH*YH
    eA=1-BH-rr**2*(BH*YH**2/4+VH/2)-DH*s.diff(BH,x)+4*BH*(BH-1)*(F2*YH**2+FH*s.diff(YH,x))
    eB=BH-1+rr**2*(VH/2-BH*YH**2/4)+BH*HH*DH
    eP=rr**2*BH*s.diff(YH,x)+(2*rr*BH+rr**2*(s.diff(BH,x)+BH*HH)/2)*YH-rr**2*V1+4*FH*(BH*(BH-1)*(s.diff(HH,x)+HH**2/2)+(3*BH-1)*s.diff(BH,x)*HH/2)
    horizon0=s.expand(eB).coeff(x,0)
    assert s.expand(horizon0-(bb*(h+2*F*yy)-1+V0*h*h/2))==0
    ab=s.solve([s.expand(eA).coeff(x,1),s.expand(eB).coeff(x,1)],[aa,dd],simplify=True)
    he=s.factor(s.expand(eP).coeff(x,0).subs(ab))
    hc=16*F**2*bb**2*yy-4*F*V0*h-4*F*bb**2*h-8*F*bb+V1*h**3-bb*h**3*yy
    assert s.simplify(he+hc/(h+2*F*yy))==0
    assert s.simplify(he.subs({V0:0,V1:0,bb:1/(h+2*F*yy)})-h*(2*F*h*h*yy*yy+h**3*yy+12*F)/(h+2*F*yy)**3)==0
    print("nonextremal horizon leading conditions and zero-potential slope polynomial: verified")
    # Off-centre comparison of the constrained normal form with the unsolved Euler equations.
    rn,Bn,pn,yn=1.3,.88,.4,.07
    Hn,Dn,Q,R,Hd=calc(rn,Bn,pn,yn,eta,m2,g)
    Bpn,ypn=np.linalg.solve(Q,R.reshape(2))
    Hpn=Hd[0]+Hd[1]*Bpn+Hd[2]*yn+Hd[3]*ypn
    subs={A:1.1,B:Bn,p:pn,s.diff(A,r):1.1*Hn,s.diff(A,r,2):1.1*(Hpn+Hn*Hn),s.diff(B,r):Bpn,s.diff(p,r):yn,s.diff(p,r,2):ypn,fp:eta*pn*np.exp(-pn*pn/2),fpp:eta*np.exp(-pn*pn/2)*(1-pn*pn),V(p):m2*pn*pn/2+g*pn**4/4,s.diff(V(p),p):m2*pn+g*pn**3,r:rn}
    residuals=[float(E.xreplace(subs)) for E in [EA,EB,EP]]
    assert max(map(abs,residuals))<1e-12
    print("normal-form direct reduced Euler residuals:",residuals)
if __name__=="__main__":main()
