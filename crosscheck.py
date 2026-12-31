"""Optional check of Q8-CA v1.1. Python 3.9+ and SymPy. No manuscript modules imported."""
from pathlib import Path
from itertools import product
from collections import Counter
from fractions import Fraction
import csv, sympy as s
if not __debug__: raise RuntimeError("Do not disable assertions.")
x=s.Symbol('x')
states=range(8)
with Path(__file__).with_name('rules96.csv').open() as f:
    rows=list(csv.DictReader(f))
assert len({r['table'] for r in rows})==len(rows)==96
for row in rows:
    e=int(row['sign'])
    flip=int(e<0)
    v=list(map(int,row['table']))
    def F(a,b): return v[8*a+b]
    def G(a,b,c): return flip ^ F(F(a,b),F(b,c))
    def mark(a,b): return a==b^flip
    # No ratio coordinates required. Directly test marker propagation and local stabilization.
    A=s.zeros(64)
    left=Counter()
    for a,b,c in product(states,repeat=3):
        assert mark(F(a,b),F(b,c)) == (mark(a,b) and mark(b,c))
        if G(a,b,c)==b: A[8*a+b,8*b+c]=1
        if mark(a,b) and mark(b,c): assert G(a,b,c)==b
        if not (mark(a,b) or mark(b,c)): left[G(a,b,c)]+=1
    assert all(left[i]==49 for i in states)
    # Direct 64-by-64 polynomial, with 32 zero roots and 32 remaining roots.
    expect=x**32*(x*x-6*x+1)*(x**3+x*x+3*x-1)**2*(x**3+e*x*x+3*x+e)**4*(x-1)**6*(x+1)**2*(x-e)**4
    assert A.charpoly(x).as_poly()==s.Poly(expect,x)
    single=Counter()
    pair=Counter()
    for a,b,c,d in product(states,repeat=4):
        if mark(a,b) or mark(b,c) or mark(c,d): continue
        assert G(F(a,b),F(b,c),F(c,d))==F(b,c)
        u,w=G(a,b,c),G(b,c,d)
        single[u]+=1
        pair[F(u,w)]+=1
    for right in (single,pair):
        for bit in (0,1):
            bad=sum(left[i]*right[j] for i,j in product(states,repeat=2) if i!=(j^bit))
            assert Fraction(bad,8**7)==Fraction(7,8)**6
print('PASS all 96 distinct tables, SymPy',s.__version__)
print('PASS local propagation, stabilization, 64 x 64 characteristic polynomials')
print('PASS two block tests with both comparison signs, mismatch mass = 117649/262144')
print('Lower bound for N=120:',float(1-3*(1-Fraction(7,8)**6)**10))
