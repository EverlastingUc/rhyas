"""R2 static spherical vacuum equations, regular-centre IVP (Planck units)."""
import numpy as np
import sympy as s
from scipy.integrate import solve_ivp
import json
from pathlib import Path

def derive():
    r,B,p,y,eta,m2,g = s.symbols("r B p y eta m2 g", real=True)
    fp=eta*p*s.exp(-p*p/2)
    fpp=s.diff(fp,p)
    V=m2*p*p/2+g*p**4/4
    Vp=s.diff(V,p)
    D=r-2*(3*B-1)*fp*y
    H=(1-B+r*r*(B*y*y/4-V/2))/(B*D)
    Bp,yp=s.symbols("Bp yp")
    Hp=s.diff(H,r)+s.diff(H,B)*Bp+s.diff(H,p)*y+s.diff(H,y)*yp
    EA=1-B-r*r*(B*y*y/4+V/2)-D*Bp+4*B*(B-1)*(fpp*y*y+fp*yp)
    EP=r*r*B*yp+(2*r*B+r*r*(Bp+B*H)/2)*y-r*r*Vp+4*B*fp*((B-1)*(Hp+H*H/2)+(3*B-1)*Bp*H/(2*B))
    mat,rhs=s.linear_eq_to_matrix([EA,EP],[Bp,yp])
    return s.lambdify((r,B,p,y,eta,m2,g),(H,D,mat,rhs, (s.diff(H,r),s.diff(H,B),s.diff(H,p),s.diff(H,y))),"numpy",cse=True)

calc=derive()

def centre(p,eta,m2,g):
    fp=eta*p*np.exp(-p*p/2)
    V=m2*p*p/2+g*p**4/4
    Vp=m2*p+g*p**3
    if fp==0:
        c=Vp/6
        return -V/6,-V/6,c,1.
    # Quartic t=1-8 f_phi c, keep the root closest to the GR value 1.
    coeff=[-3/4,3/4-Vp*fp,0,V*V*fp*fp,-V*V*fp*fp/3]
    roots=np.roots(coeff)
    real=[x.real for x in roots if abs(x.imag)<1e-8 and abs(x.real)>1e-8]
    if not real: raise ValueError("no ordinary real centre root")
    t=min(real,key=lambda x:abs(x-1))
    b=-V/(6*t)
    a=V*(1-3*t)/(12*t*t)
    c=(Vp-24*a*b*fp)/6
    assert abs(1-8*fp*c-t)<1e-8
    assert max(abs(-V/2+24*b*c*fp-3*b),abs(V/2-16*a*c*fp+2*a+b),abs(-Vp+24*a*b*fp+6*c))<1e-8
    return a,b,c,t

def invariant(r,B,H,Hp,Bp):
    # Orthonormal sectionals for ds2=-A dt2+dr2/B+r2 dOmega2.
    X=B*(Hp/2+H*H/4)+Bp*H/4
    Y=B*H/(2*r)
    Z=-Bp/(2*r)
    W=(1-B)/r**2
    return 4*(X*X+2*Y*Y+2*Z*Z+W*W)

def run(p0,eta,m2,g,r0=0.005,rmax=20.,rtol=1e-9,*,profile=None):
    a,b,c,t=centre(p0,eta,m2,g)
    def quantities(r,state):
        B,p,y,_=state
        H,D,M,R,partials=calc(r,B,p,y,eta,m2,g)
        # Normalize rows to track cancellation and conditioning, not a physical hyperbolicity diagnostic.
        scale=np.maximum(np.max(np.abs(M),axis=1),1e-300)
        M1=M/scale[:,None]; R1=R.reshape(2)/scale
        cond=np.linalg.cond(M1)
        dy=np.linalg.solve(M1,R1)
        Bp,yp=dy
        Hp=partials[0]+partials[1]*Bp+partials[2]*y+partials[3]*yp
        K=invariant(r,B,H,Hp,Bp)
        return np.array([Bp,y,yp,H]),D,cond,K
    def fun(r,state):return quantities(r,state)[0]
    def B_event(r,state):return state[0]-1e-5
    def D_event(r,state):return abs(quantities(r,state)[1])/r-1e-5
    def cond_event(r,state):return 1e6-quantities(r,state)[2]
    for e in [B_event,D_event,cond_event]:e.terminal=True;e.direction=-1
    start=[1+b*r0*r0,p0+c*r0*r0,2*c*r0,np.log1p(a*r0*r0)]
    sol=solve_ivp(fun,(r0,rmax),start,rtol=rtol,atol=rtol*.01,max_step=.025,events=[B_event,D_event,cond_event])
    if len(sol.t)<1: raise RuntimeError("empty trajectory")
    vals=[quantities(r,z) for r,z in zip(sol.t,sol.y.T)]
    if profile is not None:
        # Record only accepted solver samples, without extrapolating past termination.
        profile.extend(dict(r=float(r),B=float(z[0]),phi=float(z[1]),phi_prime=float(z[2]),A=float(np.exp(z[3])),K=float(v[3]),D_over_r=float(v[1]/r),scaled_cond=float(v[2])) for r,z,v in zip(sol.t,sol.y.T,vals))
    end=sol.y[:,-1]; last=vals[-1]; ev=next((n for n,e in zip(["B cutoff","constraint denominator cutoff","condition cutoff"],sol.t_events) if len(e)),None)
    return dict(p0=p0,eta=eta,m2=m2,g=g,r0=r0,rtol=rtol,centre=dict(a=a,b=b,c=c,t=t,K=12*(a*a+b*b)),end=ev or ("target" if sol.success else sol.message),r_end=float(sol.t[-1]),B_end=float(end[0]),phi_end=float(end[1]),A_end=float(np.exp(end[3])),phi_prime_end=float(end[2]),K_end=float(last[3]),K_sampled_max=float(max(v[3] for v in vals)),D_over_r=float(last[1]/sol.t[-1]),scaled_cond=float(last[2]),steps=len(sol.t))
if __name__=="__main__":
    rows=[]
    # One exact flat control and positive-potential stress tests; no global shooting claim.
    for p0,eta,m2,g,r0,rtol in [(0,1,.1,.1,.005,1e-9),(.5,1,.1,.1,.005,1e-9),(.5,1,.1,.1,.0025,2e-10),(.5,0,.1,.1,.005,1e-9),(.1,1,.1,.1,.005,1e-9),(.5,1,0,.1,.005,1e-9),(.5,1,0,0,.005,1e-9)]:
        try: out=run(p0,eta,m2,g,r0,rtol=rtol)
        except Exception as e: out=dict(p0=p0,eta=eta,m2=m2,g=g,r0=r0,error=repr(e))
        rows.append(out);print(json.dumps(out),flush=True)
    Path(__file__).with_name("static.json").write_text(json.dumps(rows,indent=2)+"\n")
