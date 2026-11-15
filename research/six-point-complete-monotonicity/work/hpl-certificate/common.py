"""Exact published-data parser and elementary certificate operations."""
import ast
from fractions import Fraction
from pathlib import Path
import re

import sympy as sp

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent/'higher-loop/1611.08325v2/eTilde_u_HPL_expressions.dat'
Z = tuple(sp.Symbol('z'+str(s)) for s in [2,3,5,7])


def add(a,b):
    out=a.copy()
    for key,value in b.items():
        out[key]=out.get(key,sp.S.Zero)+value
    return out


def multiply(a,b):
    out={}
    for k,v in a.items():
        for l,w in b.items():
            assert not k or not l
            key=k or l
            out[key]=out.get(key,sp.S.Zero)+v*w
    return out


def evaluate(node):
    if isinstance(node,ast.Expression):
        return evaluate(node.body)
    if isinstance(node,ast.Constant):
        return {'':sp.Rational(node.value)}
    if isinstance(node,ast.Name):
        if node.id.startswith('h'):
            return {node.id[1:]:sp.S.One}
        if node.id.startswith('z'):
            assert node.id in {str(z) for z in Z}
            return {'':sp.Symbol(node.id)}
    if isinstance(node,ast.UnaryOp) and isinstance(node.op,ast.USub):
        return {k:-v for k,v in evaluate(node.operand).items()}
    if isinstance(node,ast.BinOp):
        a,b=evaluate(node.left),evaluate(node.right)
        if isinstance(node.op,ast.Add):
            return add(a,b)
        if isinstance(node.op,ast.Sub):
            return add(a,{k:-v for k,v in b.items()})
        if isinstance(node.op,ast.Mult):
            return multiply(a,b)
        if isinstance(node.op,ast.Div):
            assert set(b)=={''}
            return {k:v/b[''] for k,v in a.items()}
        if isinstance(node.op,ast.Pow):
            assert set(a)==set(b)=={''}
            return {'':a['']**b['']}
    raise ValueError(ast.dump(node))


def parse_data():
    source=SOURCE.read_text()
    matches=list(re.finditer(r'eTilde\[u\]\[(\d+), (\d+), (\d+)\] =',source))
    data={}
    for i,match in enumerate(matches):
        end=matches[i+1].start() if i+1<len(matches) else source.index('eTilde[u][L_')
        expr=re.sub(r'\s+',' ',source[match.end():end]).strip().replace('^','**')
        expr=re.sub(r'HPL\[\{([01, ]+)\}, 1 - u\]',lambda m:'h'+re.sub('[, ]','',m[1]),expr)
        expr=re.sub(r'Zeta\[(\d+)\]',r'z\1',expr)
        data[tuple(map(int,match.groups()))]={w:sp.expand(c) for w,c in evaluate(ast.parse(expr,mode='eval')).items()}
    return data


def composition(word):
    assert word and word[-1]=='1'
    return tuple(len(s)+1 for s in word[:-1].split('1'))


def dominates(a,b):
    if not a or not b or a.count('1')!=b.count('1'):
        return False
    sa=sb=0
    for aa,bb in zip(composition(a),composition(b)):
        sa+=aa;sb+=bb
        if sa>sb:
            return False
    return True


def zeta_bounds(s,N=10000,digits=30):
    scale=10**digits
    lo_sum=sum(scale//n**s for n in range(1,N+1))
    lo=Fraction(lo_sum,scale)+Fraction(1,(s-1)*(N+1)**(s-1))
    hi=Fraction(lo_sum+N,scale)+Fraction(1,(s-1)*N**(s-1))
    return lo,hi


ZBOUNDS={z:zeta_bounds(int(str(z)[1:])) for z in Z}


def interval(expr):
    expr=sp.expand(expr)
    if expr==0:
        return Fraction(0),Fraction(0)
    lo=hi=Fraction(0)
    for powers,c in sp.Poly(expr,*Z).terms():
        l=h=Fraction(c)
        for z,k in zip(Z,powers):
            zl,zh=ZBOUNDS[z]
            if l>=0:
                l,h=l*zl**k,h*zh**k
            elif h<=0:
                l,h=l*zh**k,h*zl**k
            else:
                raise AssertionError('monomial sign')
        lo+=l;hi+=h
    return lo,hi
