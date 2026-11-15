import numpy as np
from scipy.stats import qmc
import sys
u,v,w=map(float,sys.argv[1:4]) if len(sys.argv)>1 else (1.,1.,1.)
m=int(sys.argv[4]) if len(sys.argv)>4 else 18
for seed in range(4):
 r=qmc.Sobol(8,scramble=True,seed=seed).random_base2(m)
 a=-np.log(r);a/=a.sum(axis=1)[:,None]
 a1,a2,a3,a4,b1,b4,b5,b6=a.T
 A=a1+a2+a3+a4;B=b1+b4+b5+b6
 FL=a1*a3+a1*a4+v*a2*a4
 FR=b1*b4+b1*b5+u*b4*b6
 cross=a1*(b4+b5)+a2*(v*b4+b5+w*b6)+a3*(b1+b5+b6)+a4*(b1+u*b6)
 P=B*FL+A*FR;Q=FL+FR+cross
 I=(A*B/(P*P*Q*Q)+2*(A+B)/(P*Q**3))/5040
 print(seed,np.mean(I),np.std(I)/np.sqrt(len(I)),np.max(I),flush=True)
