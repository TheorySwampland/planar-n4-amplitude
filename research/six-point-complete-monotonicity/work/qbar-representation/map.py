import sympy as s
from functools import lru_cache
x,y,z,e,t=s.symbols('x y z e t',positive=True)
Z=[None,s.Matrix([1,0,0,0]),s.Matrix([0,1,0,0]),s.Matrix([0,0,1,0]),s.Matrix([0,0,0,1]),s.Matrix([-1,1,-1,1]),s.Matrix([-1,x,-y,z])]
@lru_cache(None)
def b(*a):return s.factor(s.Matrix.hstack(*(Z[i] for i in a)).det())
u=s.factor(b(6,1,2,3)*b(3,4,5,6)/(b(6,1,3,4)*b(2,3,5,6)))
v=s.factor(b(1,2,3,4)*b(4,5,6,1)/(b(1,2,4,5)*b(3,4,6,1)))
w=s.factor(b(2,3,4,5)*b(5,6,1,2)/(b(2,3,5,6)*b(4,5,1,2)))
C=b(5,6,2,3)/b(6,1,2,3);Cp=b(4,5,6,1)/b(4,5,2,1)
print('uv w',u,v,w,'C Cp',C,Cp)
Z.append(Z[6]-e*Z[5]+C*e*t*Z[1]+Cp*e**2*Z[2])
def cr(i,j,k,l):
 q=lambda a:1+(a-1)%7
 return s.factor(b(q(i),q(i+1),q(j),q(j+1))*b(q(k),q(k+1),q(l),q(l+1))/(b(q(i),q(i+1),q(k),q(k+1))*b(q(j),q(j+1),q(l),q(l+1))))
for i in range(1,8):
 out=s.factor(s.limit(cr(i+1,i+3,i+4,i),e,0))
 print(i,out)
print('vodd',s.factor(b(5,6,2,4)*b(6,1,2,3)/(b(5,6,2,3)*b(6,1,2,4))))
