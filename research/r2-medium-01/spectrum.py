"""Conditional linear Schwarzschild scalar spectrum and critical mass relation."""
from pathlib import Path
import json,sys
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.special import lambertw
from scipy.optimize import brentq
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"r2-design-01"))
from threshold import eigen
Q0=.7256128492643509

def spectrum(q,mu,dx=.1,L=250.,R=300.,l=0):
    n=round((L+R)/dx);dx=(L+R)/n
    x=np.linspace(-L,R,n+1)[1:-1]
    # Inverse of r*/M = rho + 2 log(rho/2-1). Stable N even near horizon.
    w=lambertw(np.exp(x/2-1)).real
    rho=2*(1+w);N=w/(1+w)
    U=N*(l*(l+1)/rho**2+2/rho**3+mu**2-48*q/rho**6)
    d=2/dx**2+U; e=np.full(len(d)-1,-1/dx**2)
    eig=float(eigh_tridiagonal(d,e,select="i",select_range=(0,0),eigvals_only=True)[0])
    return dict(q=q,mu=mu,l=l,dx=dx,L=L,R=R,omega2_M2=eig,gamma_M=float(np.sqrt(-eig)) if eig<0 else None)

def onset(nu,n=768,z0=.004):
    if nu==0:return dict(nu=nu,s=1/np.sqrt(Q0),mu=0.,q=Q0,chi_eta2=.75*Q0*Q0,n=None,z0=None)
    def residual(s):return 1/s**2-eigen(n,nu*s,z0)
    ss=brentq(residual,.05,1.25,xtol=1e-10)
    q=1/ss**2
    return dict(nu=nu,s=ss,mu=nu*ss,q=q,chi_eta2=.75*q*q,n=n,z0=z0,residual=residual(ss))

def main():
    rows=[]
    for mu in [0.,.1,.25]:
        for q in [.6,.8,1.,1.25,1.5,2.]:
            coarse=spectrum(q,mu)
            fine=spectrum(q,mu,.05,350,400)
            rows.append(dict(coarse=coarse,fine=fine))
            print("mode",mu,q,coarse["omega2_M2"],fine["omega2_M2"],fine["gamma_M"])
            if fine["omega2_M2"]<-1e-5:
                assert coarse["omega2_M2"]<0
                assert abs(fine["omega2_M2"]-coarse["omega2_M2"])<max(1e-6,.02*abs(fine["omega2_M2"]))
    masses=[]
    for nu in [0,.05,.1,.25,.5,1.,2.]:
        coarse=onset(nu,512,.008);fine=onset(nu,1024,.003)
        print("critical mass",nu,coarse["s"],fine["s"],fine["q"])
        assert abs(fine["s"]-coarse["s"])<3e-5
        masses.append(dict(coarse=coarse,fine=fine))
    assert all(masses[i]["fine"]["s"]>masses[i+1]["fine"]["s"] for i in range(len(masses)-1))
    # At q=1, mu=0, growth time in units of M/c and illustrative 10 solar masses.
    gamma=next(r["fine"]["gamma_M"] for r in rows if r["fine"]["q"]==1 and r["fine"]["mu"]==0)
    obs=dict(q=1,mu=0,gamma_M=gamma,e_fold_M=1/gamma,e_fold_10_solar_ms=10*4.925490947e-3/gamma,
             Schwarzschild_photon_sphere_r_over_M=3.,Schwarzschild_critical_impact_over_M=np.sqrt(27.),
             scope="conditional classical phi=0 branch, no fitted parameters or nonlinear endpoint")
    (HERE/"spectrum.json").write_text(json.dumps(dict(modes=rows,critical_masses=masses,example=obs),indent=2)+"\n")
    print(obs)
if __name__=="__main__":main()
