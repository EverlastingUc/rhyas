"""Direct coordinate-tensor evaluation, independent of centre-action series.
Convention R^i_{jkl}=d_k Gamma^i_{lj}-d_l Gamma^i_{kj}+... .
Uses sectional components computed from metric jets; all covariant derivatives
are evaluated explicitly, including connection terms on every covariant index.
"""
import mpmath as m
from functools import lru_cache
from itertools import product
m.mp.dps=45
I=range(4)
alpha=m.mpf('1.2'); beta=m.mpf('.8')
def A(r): return 1-m.mpf('.12')*r*r+m.mpf('.04')*r**4-m.mpf('.006')*r**6
def B(r): return 1-m.mpf('.21')*r*r+m.mpf('.05')*r**4+m.mpf('.002')*r**6

@lru_cache(None)
def params(r,t,prec):
    a,b=A(r),B(r); ap,bp=m.diff(A,r),m.diff(B,r); app=m.diff(A,r,2)
    g=(-a,1/b,r*r,r*r*m.sin(t)**2)
    X=b*app/(2*a)-b*ap**2/(4*a*a)+ap*bp/(4*a)
    Y=b*ap/(2*r*a); Z=-bp/(2*r); W=(1-b)/r**2
    sect={(0,1):X,(0,2):Y,(0,3):Y,(1,2):Z,(1,3):Z,(2,3):W}
    K=4*(X*X+2*Y*Y+2*Z*Z+W*W)
    F=alpha*K/(1+beta*K); FK=alpha/(1+beta*K)**2
    G={}
    def gamma(a,b,c,v):G[a,b,c]=G[a,c,b]=v
    gamma(0,0,1,ap/(2*a)); gamma(1,0,0,b*ap/2)
    gamma(1,1,1,-bp/(2*b))
    gamma(1,2,2,-r*b);gamma(1,3,3,-r*b*m.sin(t)**2)
    gamma(2,1,2,1/r);gamma(3,1,3,1/r)
    gamma(2,3,3,-m.sin(t)*m.cos(t));gamma(3,2,3,m.cot(t))
    R={}
    for (i,j),k in sect.items():
        z=abs(g[i]*g[j])*k
        R[i,j,i,j]=R[j,i,j,i]=z
        R[i,j,j,i]=R[j,i,i,j]=-z
    return g,G,R,F,FK

def par(r,t): return params(r,t,m.mp.prec)
def d(f,r,t,i):
    if i==1:return m.diff(lambda rr:f(rr,t),r)
    if i==2:return m.diff(lambda tt:f(r,tt),t)
    return m.mpf(0)
def H(idx,r,t):
    g,G,R,F,FK=par(r,t)
    return FK*R.get(idx,0)
@lru_cache(None)
def J(a,c,b,r,t,prec):
    g,G,R,F,FK=par(r,t)
    z=0
    for k in I:
        idx=[a,c,k,b]
        val=d(lambda rr,tt:H(tuple(idx),rr,tt),r,t,k)
        for j in I:
            for l in I:
                gam=G.get((l,k,idx[j]),0)
                if gam:
                    repl=idx.copy();repl[j]=l
                    val-=gam*FK*R.get(tuple(repl),0)
        z+=val/g[k]
    return z

def j(idx,r,t):return J(*idx,r,t,m.mp.prec)
def field(a,b,r,t):
    g,G,R,F,FK=par(r,t)
    Ric=lambda a,b:sum(R.get((k,a,k,b),0)/g[k] for k in I)
    Rscalar=sum(Ric(k,k)/g[k] for k in I)
    alg=sum(R.get((a,c,d,e),0)*R.get((b,c,d,e),0)/(g[c]*g[d]*g[e]) for c,d,e in product(I,repeat=3))
    div=0
    for k in I:
        idx=[a,k,b]
        val=d(lambda rr,tt:j(tuple(idx),rr,tt),r,t,k)
        for i in range(3):
            for l in I:
                gam=G.get((l,k,idx[i]),0)
                if gam:
                    repl=idx.copy();repl[i]=l
                    val-=gam*j(tuple(repl),r,t)
        div+=val/g[k]
    return Ric(a,b)-(g[a] if a==b else 0)*Rscalar/2+2*FK*alg-4*div-(g[a] if a==b else 0)*F/2

def Q(r,a,ap,app,b,bp):
    X=b*app/(2*a)-b*ap**2/(4*a*a)+ap*bp/(4*a)
    Y=b*ap/(2*r*a); Z=-bp/(2*r); W=(1-b)/r**2
    K=4*(X*X+2*Y*Y+2*Z*Z+W*W)
    return r*r*m.sqrt(a/b)*alpha*K/(1+beta*K)
def jet(r):return [A(r),m.diff(A,r),m.diff(A,r,2),B(r),m.diff(B,r)]
def qpartial(r,j):
    vals=jet(r); v=vals[j]
    def f(w):
        vs=vals.copy();vs[j]=w
        return Q(r,*vs)
    return m.diff(f,v)
def reduced(r):
    a,ap,app,b,bp=jet(r)
    EA=(1-b-r*bp)/m.sqrt(a*b)+qpartial(r,0)-m.diff(lambda r:qpartial(r,1),r)+m.diff(lambda r:qpartial(r,2),r,2)
    EB=m.sqrt(a/b)*(1-1/b+r*ap/a)+qpartial(r,3)-m.diff(lambda r:qpartial(r,4),r)
    return EA,EB

if __name__=='__main__':
    for r,t in [(m.mpf('.71'),m.mpf('1.1')),(m.mpf('1.03'),m.mpf('.8'))]:
        g,*_=par(r,t)
        vals=[field(k,k,r,t)/g[k] for k in I]
        EA,EB=reduced(r)
        # Functional variations: delta g^tt=delta A/A^2, delta g^rr=delta B.
        vol=r*r*m.sqrt(A(r)/B(r))
        errA=EA+vol*vals[0]/A(r)
        errB=EB-vol*vals[1]/B(r)
        # Noether identity for diagonal mixed tensor; derivative at fixed theta.
        rrprime=m.diff(lambda rr:field(1,1,rr,t)/par(rr,t)[0][1],r)
        iderr=rrprime+m.diff(A,r)/(2*A(r))*(vals[1]-vals[0])+2/r*(vals[1]-vals[2])
        print("r",r,"mixed",*[m.nstr(v,12) for v in vals],flush=True)
        print("EA, EB comparison errors",m.nstr(errA,8),m.nstr(errB,8),"angular symmetry",m.nstr(vals[2]-vals[3],8),"conservation",m.nstr(iderr,8),flush=True)
        assert max(abs(errA),abs(errB),abs(vals[2]-vals[3]),abs(iderr))<m.mpf('1e-35')
