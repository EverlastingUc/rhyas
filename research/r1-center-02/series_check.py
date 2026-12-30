"""Independent centre calculation in x = r^2, using truncated formal algebra."""
import sympy as s
from functools import lru_cache
from sympy.printing.pycode import PythonCodePrinter

class ExactPrinter(PythonCodePrinter):
    def _print_Rational(self, e):
        return f"Rational({e.p}, {e.q})"

class P:
    N=3
    def __init__(self, data):
        if isinstance(data,P): self.c=data.c[:]; return
        if not isinstance(data,(tuple,list)): data=[data]
        self.c=[s.sympify(y) for y in data[:self.N+1]]+[s.S.Zero]*max(0,self.N+1-len(data))
    def __add__(self,o):
        o=P(o); return P([s.expand(a+b) for a,b in zip(self.c,o.c)])
    __radd__=__add__
    def __neg__(self): return P([-a for a in self.c])
    def __sub__(self,o): return self+-P(o)
    def __rsub__(self,o): return P(o)+-self
    def __mul__(self,o):
        o=P(o); return P([s.expand(sum(self.c[j]*o.c[i-j] for j in range(i+1))) for i in range(self.N+1)])
    __rmul__=__mul__
    def inv(self):
        c=[1/self.c[0]]
        for i in range(1,self.N+1): c.append(s.cancel(-sum(self.c[j]*c[i-j] for j in range(1,i+1))/self.c[0]))
        return P(c)
    def __truediv__(self,o): return self*P(o).inv()
    def __rtruediv__(self,o): return P(o)*self.inv()
    def __pow__(self,n):
        if n<0: return self.inv()**(-n)
        o=P(1)
        for _ in range(n): o=o*self
        return o
    def sqrt(self):
        c=[s.sqrt(self.c[0])]
        for i in range(1,self.N+1):
            c.append(s.cancel((self.c[i]-sum(c[j]*c[i-j] for j in range(1,i)))/(2*c[0])))
        return P(c)
    def delta(self): return P([i*a for i,a in enumerate(self.c)])
    def adj(self): return -self.delta()-s.Rational(3,2)*self

@lru_cache(None)
def gradients():
    x,a,a1,a2,b,b1,al,be=s.symbols("x a a1 a2 b b1 al be")
    A=1+x*a; B=1+x*b; U=a+a1; V=b+b1
    X=B/A*(a+3*a1+2*a2)-x*B*U**2/A**2+x*U*V/A
    Y=B/A*U; Z=-V; W=-b
    K=4*(X**2+2*Y**2+2*Z**2+W**2)
    # h = sqrt(A/B) C. Differentiate C and determinant factor separately.
    C=-2*(b+2*V)+al*K/(1+be*K)
    jets=(a,a1,a2,b,b1)
    grad=[s.diff(C,j)+ C*(s.diff(A,j)/A-s.diff(B,j)/B)/2 for j in jets]
    return s.lambdify((x,*jets,al,be),grad,modules=[{"Rational":s.Rational},"sympy"],printer=ExactPrinter(),cse=True)

def residual(ac,bc,al,be,N):
    P.N=N
    x=P([0,1]); a=P(ac); b=P(bc)
    vals=gradients()(x,a,a.delta(),a.delta().delta(),b,b.delta(),P(al),P(be))
    fac=((1+x*a)/(1+x*b)).sqrt()
    da,da1,da2,db,db1=[fac*z for z in vals]
    ea=da+da1.adj()+da2.adj().adj()
    eb=db+db1.adj()
    return s.Matrix([s.factor(ea.c[N]),s.factor(eb.c[N])])

def matrix(n,u,v,al,be):
    D=1+12*be*(u*u+v*v)
    return al/D**3*s.Matrix([
        [-8*n*(n+1)*(2*n+1)*(2*n+3)*(4*be*u*u-12*be*v*v-1),
         -128*be*n*u*v*(2*n+1)*(2*n+3)],
        [256*be*n*u*v*(n+1)*(2*n+3),
         -8*n*(2*n+3)*(12*be*u*u-20*be*v*v+1)]])

def generic():
    u=v=s.Rational(-1,10); al=be=s.S.One
    a=[u]; b=[v]
    for n in range(1,5):
        c=residual(a,b,al,be,n)
        pq=-matrix(n,u,v,al,be).inv()*c
        a.append(s.factor(pq[0])); b.append(s.factor(pq[1]))
        assert residual(a,b,al,be,n)==s.zeros(2,1)
        print('n',n,'a',a[-1],float(a[-1]),'b',b[-1],float(b[-1]),flush=True)
    return a,b

def exceptional(t):
    # Choose v=+1 if alpha*v positive, otherwise v=-1; v^2=1.
    t=s.Rational(t)
    A7=3*t**7+t**6+28*t**5-4*t**4+79*t**3-43*t**2+70*t+10
    B6=12*t**5+4*t**4+48*t**3+16*t**2+48*t+16
    if A7==0 or B6==0:return
    v=s.sign(B6/A7);u=t*v;al=s.factor(B6/(A7*v));be=1/(4*(u*u+5*v*v))
    M=matrix(1,u,v,al,be)
    c=residual([u],[v],al,be,1)
    lhs=M.row_join(-c)
    if lhs.rank()!=M.rank():
        print('incompatible',t,al,be,c); return
    p,q=s.symbols("p q")
    sol=list(s.linsolve((M,-c),(p,q)))[0]
    free=list(set.union(set(),*(a.free_symbols for a in sol)))[0]
    a=[u,sol[0]];b=[v,sol[1]]
    left=matrix(2,u,v,al,be).T.nullspace()[0]
    eq=s.factor((left.T*residual(a,b,al,be,2))[0])
    disc=s.factor(s.discriminant(eq,free))
    print('t',t,'u',u,'v',v,'alpha',al,'beta',be,'p,q',sol,'compat',eq,'disc',disc,'sign',s.sign(disc),flush=True)

if __name__=='__main__':
    generic()
    for t in [0,1,-1,2,-2,s.Rational(1,4),s.Rational(-1,4),s.Rational(1,2),s.Rational(-1,2),8,-8]:
        exceptional(t)
