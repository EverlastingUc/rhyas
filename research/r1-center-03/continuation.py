"""Static-domain R1 continuation from convergent centre series.

This is an IVP scan, NOT a global black-hole BVP solver. It stops before
horizon-like coordinate degeneracy, singular highest-derivative blocks,
poles or very large curvature. It does not cross horizons.
"""
import argparse
import sys
from pathlib import Path
import math
import json
import numpy as np
from scipy.integrate import solve_ivp
import sympy as s
from functools import lru_cache

here=Path(__file__).resolve().parent
for candidate in (here.parent/'r1-center-02', here.parent/'rhyas-hard'):
    if candidate.is_dir(): sys.path.insert(0,str(candidate))
from series_check import residual, matrix

class Jet:
    """Taylor jet in log x; c2 is second derivative, not second coefficient."""
    __slots__=('v','d','dd')
    def __init__(self,v,d=0.,dd=0.):
        self.v=float(v);self.d=float(d);self.dd=float(dd)
    @staticmethod
    def cv(v): return v if isinstance(v,Jet) else Jet(v)
    def __add__(self,o):
        o=self.cv(o);return Jet(self.v+o.v,self.d+o.d,self.dd+o.dd)
    __radd__=__add__
    def __neg__(self):return Jet(-self.v,-self.d,-self.dd)
    def __sub__(self,o):return self+-self.cv(o)
    def __rsub__(self,o):return self.cv(o)+-self
    def __mul__(self,o):
        o=self.cv(o);return Jet(self.v*o.v,self.d*o.v+self.v*o.d,self.dd*o.v+2*self.d*o.d+self.v*o.dd)
    __rmul__=__mul__
    def __pow__(self,p):
        v=self.v
        if p==0:return Jet(1.)
        if p==1:return self
        if p==2:return self*self
        return Jet(v**p,p*v**(p-1)*self.d,p*v**(p-1)*self.dd+p*(p-1)*v**(p-2)*self.d**2)
    def __truediv__(self,o):return self*self.cv(o)**-1
    def __rtruediv__(self,o):return self.cv(o)*self**-1

@lru_cache(None)
def grad_function():
    x,a,a1,a2,b,b1,al,be=s.symbols('x a a1 a2 b b1 al be')
    A=1+x*a; B=1+x*b; U=a+a1; V=b+b1
    X=B/A*(a+3*a1+2*a2)-x*B*U**2/A**2+x*U*V/A
    Y=B/A*U; Z=-V; W=-b
    K=4*(X**2+2*Y**2+2*Z**2+W**2)
    C=-2*(b+2*V)+al*K/(1+be*K)
    grad=[s.diff(C,j)+C*(s.diff(A,j)/A-s.diff(B,j)/B)/2 for j in (a,a1,a2,b,b1)]
    return s.lambdify((x,a,a1,a2,b,b1,al,be),grad,modules='math',cse=True)

def invariants(x,y,al,be):
    a,a1,a2,a3,b,b1,b2=map(float,y)
    A=1+x*a;B=1+x*b;U=a+a1;V=b+b1
    X=B/A*(a+3*a1+2*a2)-x*B*U*U/A**2+x*U*V/A
    Y=B/A*U;Z=-V;W=-b
    K=4*(X*X+2*Y*Y+2*Z*Z+W*W)
    R=-2*X-4*Y+4*Z+2*W
    D=1+be*K; FK=al/D**2; FKK=-2*al*be/D**3
    xa=2*B/A; xb=x*U/A
    ka=8*X*xa;kb=8*X*xb+16*V
    fac=math.sqrt(A/B)
    Haa=fac*(FK*8*xa*xa+FKK*ka*ka)
    Hab=fac*(FK*8*xa*xb+FKK*ka*kb)
    Hbb=fac*(FK*(8*xb*xb+16)+FKK*kb*kb)
    scale=max(abs(Haa),abs(Hab),abs(Hbb),1e-300)
    det_scaled=(Haa/scale)*(Hbb/scale)-(Hab/scale)**2
    return A,B,K,R,D,Haa,Hab,Hbb,det_scaled

def equations(x,y,al,be,a4=0.,b3=0.):
    a,a1,a2,a3,b,b1,b2=map(float,y)
    X=Jet(x,x,x); A=Jet(a,a1,a2); A1=Jet(a1,a2,a3); A2=Jet(a2,a3,a4)
    B=Jet(b,b1,b2);B1=Jet(b1,b2,b3)
    fac=((1+X*A)/(1+X*B))**.5
    ga,g1,g2,gb,h1=[fac*g for g in grad_function()(X,A,A1,A2,B,B1,al,be)]
    ea=ga.v-g1.d-1.5*g1.v+g2.dd+3*g2.d+2.25*g2.v
    eb=gb.v-h1.d-1.5*h1.v
    deb=gb.d-h1.dd-1.5*h1.d
    return ea,eb,deb

def rhs(t,y,al,be):
    x=math.exp(t)
    A,B,K,R,D,Haa,Hab,Hbb,det=invariants(x,y,al,be)
    ea,eb,deb=equations(x,y,al,be)
    a4,b3=np.linalg.solve([[Haa,Hab],[-Hab,-Hbb]],[-ea,-deb])
    a,a1,a2,a3,b,b1,b2=y
    return np.array([a1,a2,a3,a4,b1,b2,b3])

def coefficients(u,v,al,be,N=5):
    u,v,al,be=[s.Rational(str(z)) for z in (u,v,al,be)]
    a=[u];b=[v]
    for n in range(1,N+1):
        m=matrix(n,u,v,al,be)
        if m.det()==0:raise ValueError('centre is on exceptional locus')
        pq=-m.inv()*residual(a,b,al,be,n)
        a.append(s.factor(pq[0]));b.append(s.factor(pq[1]))
        assert residual(a,b,al,be,n)==s.zeros(2,1)
    return np.array([float(z) for z in a]),np.array([float(z) for z in b])

def initial(ac,bc,r):
    x=r*r; n=np.arange(len(ac)); terms=x**n
    return np.array([sum(ac*terms*n**i) for i in range(4)]+[sum(bc*terms*n**i) for i in range(3)])

def run(u,v,al,be,ac,bc,r0=.12,rmax=12.,rtol=1e-8,det_cut=2e-5,static_cut=2e-4,max_step=.12):
    y0=initial(ac,bc,r0)
    def stop(t,y):
        x=math.exp(t)
        try:
            A,B,K,R,D,*_,det=invariants(x,y,al,be)
            return min(A-static_cut,B-static_cut,abs(D)-1e-5,abs(det)-det_cut,1e3-K,1e4-abs(R))
        except (ValueError,OverflowError,ZeroDivisionError):return -1.
    stop.terminal=True;stop.direction=-1
    if stop(math.log(r0*r0),y0)<=0:raise ValueError('invalid initial data')
    sol=solve_ivp(lambda t,y:rhs(t,y,al,be),(math.log(r0*r0),math.log(rmax*rmax)),y0,
                  method='DOP853',rtol=rtol,atol=rtol*.02,max_step=max_step,events=stop)
    stats=[]
    for t,y in zip(sol.t,sol.y.T):
        x=math.exp(t);r=math.sqrt(x)
        A,B,K,R,D,*_,det=invariants(x,y,al,be)
        ea,eb,deb=equations(x,y,al,be)
        mass=r*(1-B)/2
        stats.append([r,A,B,K,R,D,det,mass,eb])
    end=stats[-1]
    r,A,B,K,R,D,det,mass,eb=end
    out=dict(u=u,v=v,alpha=al,beta=be,N=len(ac)-1,r0=r0,rtol=rtol,det_cut=det_cut,static_cut=static_cut,max_step=max_step,status=int(sol.status),
             message=sol.message,steps=len(stats),r_end=r,A_end=A,B_end=B,K_end=K,R_end=R,
             det_scaled_end=det,mass_end=mass,K_max_sample=max(z[3] for z in stats),
             eb_initial=stats[0][-1],eb_max_abs=max(abs(z[-1]) for z in stats),
             mass_at_half=next((z[7] for z in stats if z[0]>=r/2),mass))
    # Check both differentiated equations after inserting returned highest jets,
    # and quantify the nearly-null channel at the endpoint.
    x=r*r; y=sol.y[:,-1]
    _,_,_,_,_,haa,hab,hbb,_=invariants(x,y,al,be)
    mat=np.array([[haa,hab],[hab,hbb]])
    ea0,eb0,deb0=equations(x,y,al,be)
    target=np.array([-ea0,deb0]); eig,vec=np.linalg.eigh(mat)
    iv=int(np.argmin(abs(eig)))
    a4,b3=np.linalg.solve(mat,target)
    ea2,_,deb2=equations(x,y,al,be,a4,b3)
    a,a1,a2,a3,b,b1,b2=map(float,y)
    U=a+a1; V=b+b1
    X=B/A*(a+3*a1+2*a2)-x*B*U*U/A**2+x*U*V/A
    Y=B/A*U;Z=-V;W=-b
    factor=1-12*be*X**2+8*be*Y**2-24*be*Z**2+4*be*W**2
    out.update(rank_loss_factor_end=factor,null_source_projection=float(vec[:,iv]@target),
               smallest_hessian_eigenvalue=float(eig[iv]),
               a4_end=float(a4),b3_end=float(b3),
               normal_form_residual_max=float(max(abs(ea2),abs(deb2))))
    return out

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--rmax',type=float,default=12)
    parser.add_argument('--output',default='continuation.json')
    parser.add_argument('--grid',choices=['smoke','full'],default='full')
    args=parser.parse_args();rows=[]
    cases=[(0,0),(-.1,-.1)] if args.grid=='smoke' else [(0,0),(-.1,-.1),(-.1,0),(-.1,.1),(0,-.1),(0,.1),(.1,-.1),(.1,0),(.1,.1),(-.02,-.02),(.02,.02)]
    for u,v in cases:
        al=be=1.
        ac,bc=coefficients(u,v,al,be,5)
        for r0,rtol in ((.12,1e-8),(.08,2e-10)) if (u,v) in [(0,0),(-.1,-.1),(.1,.1)] else ((.12,1e-8),):
            try:
                result=run(u,v,al,be,ac,bc,r0,args.rmax,rtol)
            except Exception as exc:
                result=dict(u=u,v=v,r0=r0,rtol=rtol,error=repr(exc))
            rows.append(result); print(json.dumps(result),flush=True)
            Path(args.output).write_text(json.dumps(rows,indent=2)+'\n')
    return rows
if __name__=='__main__':main()
