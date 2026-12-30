"""Exact general necessary compatibility through n=2 on the exceptional locus.
Calculations in Q(t), normalized by v != 0. Also isolates alpha=beta=1 real
ratios and checks the second-order discriminant signs by exact intervals.
"""
import sympy as s
from sympy.polys.fields import field
from series_check import gradients

F,t=field("t",s.QQ)
class P:
    N=2
    def __init__(self,data):
        if isinstance(data,P):self.c=data.c[:];return
        if not isinstance(data,(list,tuple)):data=[data]
        self.c=[F(a) for a in data[:self.N+1]]+[F.zero]*max(0,self.N+1-len(data))
    def __add__(self,o):
        o=P(o);return P([a+b for a,b in zip(self.c,o.c)])
    __radd__=__add__
    def __neg__(self):return P([-a for a in self.c])
    def __sub__(self,o):return self+-P(o)
    def __rsub__(self,o):return P(o)+-self
    def __mul__(self,o):
        o=P(o);return P([sum((self.c[j]*o.c[i-j] for j in range(i+1)),F.zero) for i in range(self.N+1)])
    __rmul__=__mul__
    def inv(self):
        c=[1/self.c[0]]
        for i in range(1,self.N+1):c.append(-sum((self.c[j]*c[i-j] for j in range(1,i+1)),F.zero)/self.c[0])
        return P(c)
    def __truediv__(self,o):return self*P(o).inv()
    def __rtruediv__(self,o):return P(o)*self.inv()
    def __pow__(self,n):
        if n<0:return self.inv()**(-n)
        o=P(1)
        for _ in range(n):o=o*self
        return o
    def sqrt(self):
        assert self.c[0]==1
        c=[F.one]
        for i in range(1,self.N+1):c.append((self.c[i]-sum((c[j]*c[i-j] for j in range(1,i)),F.zero))/2)
        return P(c)
    def delta(self):return P([i*a for i,a in enumerate(self.c)])
    def adj(self):return -self.delta()-self*F(3)/2

A7=3*t**7+t**6+28*t**5-4*t**4+79*t**3-43*t**2+70*t+10
B6=12*t**5+4*t**4+48*t**3+16*t**2+48*t+16
al=B6/A7;be=1/(4*(t*t+5));u=t;v=F.one
D=1+12*be*(u*u+v*v)
def M(n):
    return [[-8*al*n*(n+1)*(2*n+1)*(2*n+3)*(4*be*u*u-12*be*v*v-1)/D**3,
             -128*al*be*n*u*v*(2*n+1)*(2*n+3)/D**3],
            [256*al*be*n*u*v*(n+1)*(2*n+3)/D**3,
             -8*al*n*(2*n+3)*(12*be*u*u-20*be*v*v+1)/D**3]]

def residual(ac,bc,n):
    P.N=n; x=P([0,1]);a=P(ac);b=P(bc)
    vals=gradients()(x,a,a.delta(),a.delta().delta(),b,b.delta(),P(al),P(be))
    fac=((1+x*a)/(1+x*b)).sqrt()
    da,da1,da2,db,db1=[fac*z for z in vals]
    return [(da+da1.adj()+da2.adj().adj()).c[n],(db+db1.adj()).c[n]]
def main():
    c=residual([u],[v],1);m1=M(1)
    assert m1[0][0]*c[1]-m1[1][0]*c[0]==0
    p0=-c[0]/m1[0][0];p1=-m1[0][1]/m1[0][0]
    print("p(q) =",s.factor(p0.as_expr()),"+ q *",s.factor(p1.as_expr()),flush=True)
    m2=M(2)
    def g(q):
        c=residual([u,p0+p1*q],[v,q],2)
        # left null test normalized to coefficient -m21/m11 on first residual.
        return c[1]-m2[1][0]/m2[0][0]*c[0]
    C=g(0); plus=g(1);minus=g(-1);B=(plus-minus)/2;A=(plus+minus)/2-C
    assert g(2)==4*A+2*B+C
    disc=B*B-4*A*C
    for name,value in [('A',A),('B',B),('C',C),('discriminant',disc)]:
        print(name,s.factor(value.as_expr()),flush=True)
    T=s.Symbol("t"); poly=s.Poly((A7*A7-4*(t*t+5)*B6*B6).as_expr(),T)
    roots=poly.intervals(eps=s.Rational(1,10**30))
    assert len(roots)==4
    for ((lo,hi),mult) in roots:
        rt=(lo+hi)/2
        # Rational interval certificate: no zero or pole of discriminant in interval.
        numerator,denom=s.fraction(s.factor(disc.as_expr()))
        assert s.Poly(numerator,T).count_roots(lo,hi)==0
        assert s.Poly(denom,T).count_roots(lo,hi)==0
        sign=s.sign(disc.as_expr().subs(T,rt))
        print("alpha=beta=1 ratio",s.N(rt,15),"discriminant sign",sign,flush=True)
if __name__=="__main__":main()
