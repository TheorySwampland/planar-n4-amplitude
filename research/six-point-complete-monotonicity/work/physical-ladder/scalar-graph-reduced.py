import numpy as np
from scipy.special import spence
from scipy.stats import qmc
import sys
u,v,w=map(float,sys.argv[1:4]) if len(sys.argv)>1 else (1.,1.,1.)
m=int(sys.argv[4]) if len(sys.argv)>4 else 18
for seed in range(4):
 s,t,r=qmc.Sobol(3,scramble=True,seed=seed).random_base2(m).T
 z=s*v/(1-s+s*v)
 W=np.log(z)*np.log1p(-t)+np.pi**2/6-spence(t)-spence(1-z)+spence(1-z*(1-t))
 D1=1-s+s*t*v;D2=1-r+r*s*w;D3=1-t+t*r*u
 I=W/(D1*D2*D3)
 print(seed,np.mean(I),np.std(I)/np.sqrt(len(I)),np.max(I),flush=True)
