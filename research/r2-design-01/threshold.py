"""Static scalar onset on Schwarzschild; q=eta ell_P^2/M^2, mu=mM."""
import json
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

def eigen(n,mu=0.,z0=0.):
    # Piecewise-linear Galerkin, Dirichlet at z0, natural regular boundary at z=1.
    x=np.linspace(z0,1,n+1);h=(1-z0)/n
    gauss,weight=np.polynomial.legendre.leggauss(6)
    t=(gauss+1)/2; w=h*weight/2
    shape=np.stack([1-t,t]); deriv=np.array([-1,1])/h
    rows=[];cols=[];stiff=[];mass=[]
    for i in range(n):
        z=x[i]+h*t
        potential=4*mu*mu/z**4 if mu else np.zeros_like(z)
        A=np.outer(deriv,deriv)*np.sum(w*(1-z))+np.einsum('k,ik,jk->ij',w*potential,shape,shape)
        C=np.einsum('k,ik,jk->ij',w*3*z*z,shape,shape)
        for a in range(2):
            for b in range(2):
                if i+a and i+b:
                    rows.append(i+a-1);cols.append(i+b-1);stiff.append(A[a,b]);mass.append(C[a,b])
    A=coo_matrix((stiff,(rows,cols)),shape=(n,n)).tocsc()
    C=coo_matrix((mass,(rows,cols)),shape=(n,n)).tocsc()
    v=eigsh(A,k=1,M=C,sigma=0.,which="LM",return_eigenvectors=False)[0]
    return float(v)

def shoot(q,eps=1e-7):
    # phi(1)=1, phi_z(1)=3q. The second derivative at 1 is 3q(2+3q)/2.
    d=3*q; dd=3*q*(2+3*q)/2
    def fun(z,u):return [u[1],(u[1]-3*q*z*z*u[0])/(1-z)]
    return solve_ivp(fun,(1-eps,0),[1-d*eps+dd*eps**2/2,d-dd*eps],rtol=2e-11,atol=2e-13).y[0,-1]

if __name__=="__main__":
    rows=[dict(mu=0,n=n,z0=0,q=eigen(n)) for n in [64,128,256,512,1024,2048]]
    for mu in [.05,.1,.25,.5,1]:
        for n in [256,1024]:
            rows.append(dict(mu=mu,n=n,z0=.005,q=eigen(n,mu,.005)))
        rows.append(dict(mu=mu,n=1024,z0=.0025,q=eigen(1024,mu,.0025)))
    shot=brentq(shoot,.6,.9,xtol=1e-12)
    assert abs(rows[5]["q"]-shot)<2e-6
    for row in rows:
        assert row["q"]>=1/3+4*row["mu"]**2/3
        print(row)
    print("massless independent shooting:",shot,"endpoint residual:",shoot(shot))
    Path(__file__).with_name("threshold.json").write_text(json.dumps(dict(eigenvalues=rows,shoot_q=shot,shoot_residual=float(shoot(shot))),indent=2)+"\n")
