"""Necessary local regular nonextremal horizon tests; not a global shooting solver."""
import json
from pathlib import Path
import sympy as s
import numpy as np
HERE=Path(__file__).resolve().parent

def derive():
    h,F,V,V1,y,b=s.symbols("h F V V1 y b",real=True)
    D=h+2*F*y;N=1-h*h*V/2
    old=16*F*F*b*b*y-4*F*V*h-4*F*b*b*h-8*F*b+V1*h**3-b*h**3*y
    P=s.expand(N*N*(16*F*F*y-4*F*h)+(V1*h**3-4*F*V*h)*D*D-8*F*N*D-N*h**3*y*D)
    assert s.simplify(old.subs(b,N/D)*D**2-P)==0
    zero=s.factor(P.subs({V:0,V1:0}))
    assert s.simplify(zero+ h*(2*F*h*h*y*y+h**3*y+12*F))==0
    assert s.factor(P.subs(F,0)-h**4*(V1*h-N*y))==0
    co=s.Poly(P,y).all_coeffs()
    disc=s.factor(s.discriminant(P,y))
    print("quadratic coefficients:",[s.factor(c) for c in co])
    print("discriminant:",disc)
    return s.lambdify((h,F,V,V1),co,"numpy"),s.lambdify((h,F,V,V1),disc,"numpy")
coeff,discr=derive()

def slopes(h,p,eta,m2,g):
    F=eta*p*np.exp(-p*p/2);V=m2*p*p/2+g*p**4/4;V1=m2*p+g*p**3
    N=1-h*h*V/2
    co=np.trim_zeros(np.asarray(coeff(h,F,V,V1),dtype=float),"f")
    if len(co)<2:return [],float(discr(h,F,V,V1))
    ans=[]
    for r in np.roots(co):
        if abs(r.imag)>1e-9:continue
        y=float(r.real);D=h+2*F*y
        if abs(D)<1e-9:continue
        b=N/D
        old=16*F*F*b*b*y-4*F*V*h-4*F*b*b*h-8*F*b+V1*h**3-b*h**3*y
        assert abs(old)<1e-7*max(1.,abs(b*h**3*y),abs(V1*h**3))
        ans.append(dict(y_h=y,b1=b,D_h=D,ordinary_exterior=bool(b>0),residual=float(old)))
    return sorted(ans,key=lambda a:a["y_h"]),float(discr(h,F,V,V1))

def main():
    records=[]
    for h,p,eta,m,g in [(2,0,1,.1,.1),(2,.1,0,.1,.1),(2,.1,1,0,0),(1,.5,1,0,0),(2,.5,1,.1,.1),(3,.5,1,.1,.1),(.5,.1,1,.01,.01),(3,1,2,.1,.1),(2,1,10,.1,.1),(4,1,8.793180110400684,1,1)]:
        rr,disc=slopes(h,p,eta,m,g)
        row=dict(h=h,phi_h=p,eta=eta,m2=m,g=g,discriminant=disc,roots=rr)
        records.append(row);print(row)
    assert len(records[0]["roots"])==1 and abs(records[0]["roots"][0]["y_h"])<1e-12 and abs(records[0]["roots"][0]["b1"]-.5)<1e-12
    assert not records[3]["roots"]
    (HERE/"horizon_examples.json").write_text(json.dumps(records,indent=2)+"\n")
if __name__=="__main__":main()
