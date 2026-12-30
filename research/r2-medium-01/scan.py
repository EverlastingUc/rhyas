"""Broader R2 centre-root scan, fourth-order starts; no global boundary claims."""
import itertools,json,signal,warnings
from collections import Counter
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from centre_analytic import roots,normal,series4
HERE=Path(__file__).resolve().parent
class BudgetExceeded(Exception):pass
def alarm(*_):raise BudgetExceeded("per-IVP 6-second budget")
signal.signal(signal.SIGALRM,alarm)

def run(p0,eta,m2,g,root,r0=.005,rmax=20.,rtol=1e-8,order=4,max_step=.05):
    a,b,c=(root[k] for k in ("a","b","c"))
    q=series4(p0,eta,m2,g,root)
    a4,b4,c4=(q[k] for k in ("a4","b4","c4")) if order==4 else (0.,0.,0.)
    x0=r0*r0
    start=[b+b4*x0,2*c+4*c4*x0,p0+c*x0+c4*x0*x0,np.log1p(a*x0+a4*x0*x0)]
    def quantities(r,state):
        b,z,p,_=state;x=r*r;B=1+x*b
        h,d,M,R,hx,hb,hz,hp=normal(x,b,z,p,eta,m2,g)
        scale=np.maximum(np.max(np.abs(M),axis=1),1e-300)
        MQ=M/scale[:,None];RQ=R.reshape(2)/scale
        cond=np.linalg.cond(MQ);u,v=np.linalg.solve(MQ,RQ)
        Bp=2*r*(b+u); H=r*h
        Hp=h+2*(x*hx+hb*u+hz*v+hp*x*z/2)
        X=B*(Hp/2+H*H/4)+Bp*H/4;Y=B*h/2;Z=-(b+u);W=-b
        K=4*(X*X+2*Y*Y+2*Z*Z+W*W)
        return np.array([2*u/r,2*v/r,r*z,H]),float(B),float(d),float(cond),float(K)
    def fun(r,state):return quantities(r,state)[0]
    def eB(r,s):return quantities(r,s)[1]-1e-5
    def eD(r,s):return abs(quantities(r,s)[2])-1e-5
    def eC(r,s):return 1e6-quantities(r,s)[3]
    def eK(r,s):return 1e4-quantities(r,s)[4]
    for event in [eB,eD,eC,eK]:event.terminal=True;event.direction=-1
    initial=quantities(r0,start)
    if initial[1]<1e-5 or abs(initial[2])<1e-5 or initial[3]>1e6 or initial[4]>1e4:
        raise ValueError("initial state outside declared numerical domain")
    sol=solve_ivp(fun,(r0,rmax),start,rtol=rtol,atol=rtol*.01,max_step=max_step,events=[eB,eD,eC,eK])
    vs=[quantities(r,s) for r,s in zip(sol.t,sol.y.T)]
    rr=float(sol.t[-1]);last=vs[-1];end=sol.y[:,-1]
    ev=next((name for name,r in zip(["B cutoff","D cutoff","condition cutoff","curvature cutoff"],sol.t_events) if len(r)),None)
    return dict(status=ev or ("target" if sol.success else "solver failure"),r_end=rr,A_end=float(np.exp(end[3])),B_end=last[1],phi_end=float(end[2]),phi_prime_end=float(rr*end[1]),K_end=last[4],K_max=max(v[4] for v in vs),D_end=last[2],condition_end=last[3],mass_end=rr*(1-last[1])/2,steps=len(vs))

def case(p,eta,m2,g,root,tag,r0=.005,rtol=1e-8,order=4,rmax=20.,max_step=.05):
    row=dict(p0=p,eta=eta,m2=m2,g=g,root=root,tag=tag,r0=r0,rtol=rtol,order=order,rmax=rmax,max_step=max_step)
    if root["K"]>=100 or abs(root["t"])<1e-6 or abs(root["delta"])<1e-8 or root["residual"]>1e-7:
        return dict(**row,status="root screened")
    try:
        signal.alarm(6)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore",RuntimeWarning)
            row.update(run(p,eta,m2,g,root,r0,rmax,rtol,order,max_step))
    except Exception as exc:row.update(status="numerical error",error=repr(exc))
    finally:signal.alarm(0)
    return row

def main():
    rows=[];grid=[]
    for p,eta,(m,g) in itertools.product([.02,.1,.5,1.,2.],[.1,1.,10.,50.],[(.01,.01),(.1,0.),(0.,.1)]):
        rr=roots(p,eta,m,g)
        grid.append(dict(p0=p,eta=eta,m2=m,g=g,roots=rr))
        if rr:
            selected=min(rr,key=lambda r:abs(1-r["t"]))
            rows.append(case(p,eta,m,g,selected,"primary"))
            # Track additional roots and integrate up to one alternate separately if within selection gates.
            alt=[r for r in rr if r is not selected and r["K"]<100 and abs(r["delta"])>=1e-8 and abs(r["t"])>=1e-6]
            if alt: rows.append(case(p,eta,m,g,min(alt,key=lambda r:r["K"]),"alternate"))
        else:rows.append(dict(p0=p,eta=eta,m2=m,g=g,tag="primary",status="no real ordinary root"))
        print(len(grid),p,eta,m,g,rows[-1]["status"],rows[-1].get("r_end"),flush=True)
        (HERE/"scan.json").write_text(json.dumps(dict(root_grid=grid,runs=rows),indent=2,allow_nan=False)+"\n")
    # Controls and a start/tolerance refinement of the old p0=.5 trial.
    for p,e,m,g in [(0,1,.1,.1),(.5,1,0,0),(1,8.793180110400684,1,1),(.5,1,.1,.1)]:
        root=min(roots(p,e,m,g),key=lambda r:abs(1-r["t"]))
        rows.append(case(p,e,m,g,root,"control" if (p,e,m,g)!=(.5,1,.1,.1) else "legacy repeat"))
    root=min(roots(.5,1,.1,.1),key=lambda r:abs(1-r["t"]))
    rows.append(case(.5,1,.1,.1,root,"refined",r0=.0025,rtol=2e-10))
    rows.append(case(.5,1,.1,.1,root,"quadratic start comparison",r0=.005,rtol=1e-8,order=2))
    (HERE/"scan.json").write_text(json.dumps(dict(root_grid=grid,runs=rows),indent=2,allow_nan=False)+"\n")
    print("grid",len(grid),"runs",len(rows),Counter(r["status"] for r in rows))
if __name__=="__main__":main()
