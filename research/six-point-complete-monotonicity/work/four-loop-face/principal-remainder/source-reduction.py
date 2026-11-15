"""Four-atom and two-seed reduction of the twelve depth-three source functions."""
import hashlib,json
from pathlib import Path
import sympy as sp
HERE=Path(__file__).resolve().parent
SOURCE=HERE.parent/'remainder-uniform.json'
graph=json.loads(SOURCE.read_text())['state'];q=sp.Symbol('z2')
A={('',1,(1,)):2*q,('',1,(1,2)):-1,('',1,(2,1)):-1,('',1,(3,)):-1,('01',1,(1,)):-1}
B={('',2,()):2*q,('',2,(2,)):-1,('01',2,()):-1}
C={('001',1,()):1,('011',1,()):1}
D={('1',1,()):2*q,('1',1,(2,)):-1,('101',1,()):-1}
atoms=[A,B,C,D];variables=sp.symbols('alpha beta gamma delta');rows={}
for prefix,record in graph.items():
 if len(prefix)!=3:continue
 actual={(r['word'],r['power'],tuple(r['harmonic'])):sp.sympify(r['coefficient'])for r in record['source']}
 keys=set(actual)|set().union(*(set(a)for a in atoms))
 equations=[sp.expand(sum(v*a.get(key,0)for v,a in zip(variables,atoms))-actual.get(key,0))for key in keys]
 solved=sp.solve(equations,variables,dict=True)
 assert len(solved)==1
 values=[solved[0][variable]for variable in variables]
 assert all(v.is_Rational for v in values)
 assert all(sp.expand(eq.subs(solved[0]))==0 for eq in equations)
 rows[prefix]={name:str(value)for name,value in zip(['A','B','C','D'],values)}
assert rows['111']=={'A':'-5/16','B':'-1/16','C':'-1/16','D':'1/16'}
assert rows['222']=={'A':'-1/16','B':'3/16','C':'-5/16','D':'5/16'}
assert graph['111']['child']==graph['222']['child']=={}
report={'source_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),'atom':{'A':'H_(j-1)*delta_j(x)/j','B':'delta_j(x)/j^2','C':'(H001(x)+H011(x))/j','D':'((2*zeta2-H_(j-1)^(2))*H1(x)-H101(x))/j'},'delta':'delta_j(x)=2*zeta2-H_(j-1)^(2)-Li2(x)','row':rows,'post_V':'[(alpha*H_(j-1)+beta/j+delta*H_n)*Delta_nj+(gamma+delta)*Z_n]/[j*(n+j)]','Delta_nj':'2*zeta2-H_(j-1)^(2)-H_n^(2)','Z_n':'H_n^(3)+H_n(2,1)','leaf':{'111':'(H_n-5*H_(j-1)-1/j)*Delta_nj/[16*j*(n+j)]','222':'(5*H_n-H_(j-1)+3/j)*Delta_nj/[16*j*(n+j)]'},'mixed_intermediate_counterexample':{'prefix':'111','x_power':1,'normal_order':2,'exact':'-3*(zeta2-1)/32','scope':'Intermediate graph state only; not the root remainder or amplitude.'}}
(HERE/'source-reduction.json').write_text(json.dumps(report,indent=2)+'\n')
print('Exactly reduced',len(rows),'sources; negative intermediate leaf coefficient -3*(zeta2-1)/32.')
