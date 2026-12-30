"""Analytic centre normal form and nonresonance checks for R2 (ell_P=1)."""
from pathlib import Path
import json
import sys
import numpy as np
import sympy as s
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"r2-design-01"))
from static import centre, calc

def derive():
    x,b,z,p,eta,m2,g=s.symbols("x b z p eta m2 g",real=True)
    u,v=s.symbols("u v") # u=x db/dx; v=x dz/dx
    B=1+x*b
    F=eta*p*s.exp(-p*p/2); F2=s.diff(F,p)
    V=m2*p*p/2+g*p**4/4; V1=s.diff(V,p)
    d=1-2*(3*B-1)*F*z
    h=(-b+x*B*z*z/4-V/2)/(B*d)
    Xh=x*s.diff(h,x)+s.diff(h,b)*u+s.diff(h,z)*v+s.diff(h,p)*x*z/2
    EA=-b-x*B*z*z/4-V/2-2*d*(b+u)+4*B*b*(F2*x*z*z+F*(z+2*v))
    EP=B*(z+2*v)+(2*B+x*(b+u)+x*B*h/2)*z-V1+4*B*F*(b*(h+2*Xh+x*h*h/2)+(3*B-1)*(b+u)*h/B)
    M,R=s.linear_eq_to_matrix([EA,EP],[u,v])
    hparts=[s.diff(h,q) for q in (x,b,z,p)]
    args=(x,b,z,p,eta,m2,g)
    # Expand Fuchsian RHS to first order using implicit differentiation, not a singular finite difference.
    E0=s.Matrix([EA,EP]).subs({u:0,v:0})
    grad=s.lambdify(args,(E0.diff(x),E0.diff(b),E0.diff(z),E0.diff(p),*hparts),"numpy",cse=True)
    data=s.lambdify(args,(h,d,M,R,*hparts),"numpy",cse=True)
    return data,grad

normal,gradient=derive()

def roots(p,eta,m2,g):
    F=eta*p*np.exp(-p*p/2); V=m2*p*p/2+g*p**4/4; V1=m2*p+g*p**3
    if F==0 or V==0:
        a,b,c,t=centre(p,eta,m2,g)
        ts=[t]
    else:
        rr=np.roots([-.75,.75-F*V1,0.,V*V*F*F,-V*V*F*F/3])
        ts=sorted(float(r.real) for r in rr if abs(r.imag)<1e-8 and abs(r.real)>1e-10)
    out=[]
    for t in ts:
        b=-V/(6*t);a=V*(1-3*t)/(12*t*t);c=(V1-24*a*b*F)/6
        delta=t*t+64*a*b*F*F*t-16*b*b*F*F
        res=max(abs(-V/2+24*b*c*F-3*b),abs(V/2-16*a*c*F+2*a+b),abs(-V1+24*a*b*F+6*c),abs(1-8*F*c-t))
        out.append(dict(a=float(a),b=float(b),c=float(c),t=float(t),delta=float(delta),K=float(12*(a*a+b*b)),residual=float(res)))
    return out

def series4(p,eta,m2,g,root):
    a,b,c,t=(root[k] for k in ("a","b","c","t")); z=2*c
    arg=(0.,b,z,p,eta,m2,g)
    h,d,M,R,*_=normal(*arg)
    Ex,Eb,Ez,Ep,hx,hb,hz,hp=gradient(*arg)
    # x*y' = f(x,y); for b=b0+b1*x, z=z0+z1*x, phi=p+c*x,
    # M [b1,z1] + E_x + E_b b1 + E_z z1 + E_phi c = 0.
    J=np.column_stack((Eb.reshape(2),Ez.reshape(2)))
    b1,z1=np.linalg.solve(M+J,-(Ex+Ep*c).reshape(2))
    hp1=hx+hb*b1+hz*z1+hp*c
    # H=r h; ln A=(h0/2)*x+(h1/4)*x².
    return dict(a4=float(hp1/4+a*a/2),b4=float(b1),c4=float(z1/4))

def direct_verify(p,eta,m2,g,root):
    b,z=root["b"],2*root["c"]; F=eta*p*np.exp(-p*p/2)
    arg=(0.,b,z,p,eta,m2,g)
    h,d,M,R,*_=normal(*arg)
    Ex,Eb,Ez,Ep,*_=gradient(*arg)
    J=np.column_stack((Eb.reshape(2),Ez.reshape(2)))
    assert np.allclose(J,1.5*M,rtol=1e-9,atol=1e-10)
    assert np.isclose(np.linalg.det(M),-4*root["delta"]/root["t"],rtol=1e-9,atol=1e-10)
    assert np.max(np.abs(R))<1e-8
    # Cross-check at ordinary off-centre point against independent direct r normal form.
    x=.17; b-=.003; z+=.02; q=p+.01; r=np.sqrt(x); B=1+x*b;y=r*z
    h,d,M,R,hx,hb,hz,hp=normal(x,b,z,q,eta,m2,g)
    u,v=np.linalg.solve(M,R.reshape(2))
    HH,D,MM,RR,_=calc(r,B,q,y,eta,m2,g)
    assert np.allclose([r*h,r*d], [HH,D],rtol=1e-10,atol=1e-11)
    assert np.allclose([2*r*(b+u),z+2*v],np.linalg.solve(MM,RR.reshape(2)),rtol=1e-9,atol=1e-10)
    return series4(p,eta,m2,g,root)

def symbolic():
    t,b,a,F,V,U=s.symbols("t b a F V U", nonzero=True)
    h=2*a;hb=-1/t;hz=4*F*h/t
    M=s.Matrix([[-2*t,8*b*F],[8*F*(h+b*hb),2+8*b*F*hz]])
    Delta=t*t+64*a*b*F*F*t-16*b*b*F*F
    assert s.factor(M.det()+4*Delta/t)==0
    W=s.symbols("W")
    P=-s.Rational(3,4)*t**4+(s.Rational(3,4)-U)*t**3+W*t-W/3
    DeltaR=t*t+4*W*(2*t-1)/(3*t*t)
    assert s.factor(s.diff(P,t)+3*t*DeltaR/4-3*P/t)==0
    # The fixed-phi Jacobian of the centre forcing is exactly 3M/2.
    zz,bb,FF,V0,V1=s.symbols("zz bb FF V0 V1")
    tt=1-4*FF*zz
    hh=(-bb-V0/2)/tt
    E=s.Matrix([-3*tt*bb-V0/2,3*zz-V1+12*FF*bb*hh])
    K=s.Matrix([[-2*tt,8*bb*FF],[8*FF*(hh+bb*s.diff(hh,bb)),2+8*bb*FF*s.diff(hh,zz)]])
    assert all(s.simplify(k)==0 for k in E.jacobian([bb,zz])-s.Rational(3,2)*K)
    print("symbolic x=0 derivative block, nonresonance, multiple-root identity: verified")

if __name__=="__main__":
    symbolic()
    data=[]
    for p,eta,m2,g in [(0,1,.1,.1),(.5,1,.1,.1),(.1,1,.1,.1),(.5,0,.1,.1),(.5,1,0,.1),(.5,1,0,0),(1.,8.793180110400684,1.,1.)]:
        rr=roots(p,eta,m2,g)
        root=min(rr,key=lambda v:abs(v["t"]-1))
        coefficients=direct_verify(p,eta,m2,g,root)
        if p==1. and m2==1.: assert max(map(abs,coefficients.values()))<1e-12
        row=dict(p0=p,eta=eta,m2=m2,g=g,root=root,quartic=coefficients)
        data.append(row);print(row)
    (HERE/"centre_examples.json").write_text(json.dumps(data,indent=2)+"\n")
