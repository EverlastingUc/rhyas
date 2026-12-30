import sympy as s
n,u,v,alpha,beta=s.symbols('n u v alpha beta', real=True)
D=1+12*beta*(u*u+v*v)
a,a1,a2,b,b1=s.symbols('a a1 a2 b b1')
jets=[a,a1,a2,b,b1]
X=a+3*a1+2*a2
Y=a+a1
Z=-b-b1
W=-b
K=4*(X**2+2*Y**2+2*Z**2+W**2)
at={a:u,b:v,a1:0,a2:0,b1:0}
kg=s.Matrix([s.diff(K,j).subs(at) for j in jets])
kh=s.hessian(K,jets)
H=alpha/D**2*kh-2*alpha*beta/D**3*(kg*kg.T)
P=lambda m:s.Matrix([[1,0],[m,0],[m*m,0],[0,1],[0,m]])
M=(P(-n-s.Rational(3,2)).T*H*P(n)).applyfunc(s.factor)
print("M general:")
print(M)
expected=64*alpha**2*n**2*(n+1)*(2*n+1)*(2*n+3)**2*(4*beta*u*u+20*beta*v*v-1)/D**5
assert s.factor(M.det()-expected)==0
print("det:",s.factor(M.det()))
for k in (1,2,3):
 print("n =",k,"M:",M.subs(n,k).applyfunc(s.factor),"det:",s.factor(M.det().subs(n,k)))
print("highest derivative matrix",s.factor(H.extract([2,4],[2,4]).det()))
