"""Python 3.9+. Independent integer checks. python audit.py or python audit.py 61"""
from itertools import product
from collections import Counter
from pathlib import Path
import csv,sys
if not __debug__:raise SystemExit('Use Python without -O')
if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
# State index: 0=1,1=-1,2=i,3=-i,4=j,5=-j,6=k,7=-k
D=range(8)
U=[tuple((-1)**(x%2)*int(j==x//2) for j in range(4)) for x in D]
def mul(x,y):
 a,b,c,d=x;e,f,g,h=y
 return (a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e)
M=[[U.index(mul(a,b)) for b in U]for a in U]
def inv(x):return x if x<2 else x^1
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def snap(x):
 v=[dot(x,u)for u in U];y=max(v)
 assert v.count(y)==1
 return v.index(y)
P=(2,0,4,6,6,2,2,4)
def transforms(p):
 for i,j in product(range(2,8),repeat=2):
  if i//2==j//2:continue
  k=M[i][j];a=(0,1,i,i^1,j,j^1,k,k^1)
  for eta,delta in product(range(2),repeat=2):
   yield tuple(eta^a[p[delta^a.index(v)]] for v in D),a,eta,delta
# Certify the 15 excluded normalized tables. Digit gu denotes the strict
# comparison between the proposed winner at g and competing output u.
red=[('2*','44 02 20'),('6*','40 02 33'),('*2','70 03 22'),('*5','77 03 30'),
 ('33','06 77 10 44'),('73','77 04 40'),('34','70 05 44')]
def necessity():
 allcand=set()
 for e in range(2):
  for p0,p1 in product(D,repeat=2):
   if M[p0][p0]!=e or M[p1][p1]!=1-e:continue
   for xyz in product((4,5,6,7),(2,3,6,7),(2,3,4,5)):
    p=[p0,p1]
    for g,q in zip((2,4,6),xyz):p+=[q,M[g^e][inv(q)]]
    allcand.add(tuple(p))
 assert len(allcand)==1536
 norm=sorted(p for p in allcand if p[:4]==(0,2,4,7))
 assert len(norm)==16
 for p in norm:
  orb={v[0] for v in transforms(p)}
  assert len(orb)==96 and orb<=allcand
  allcand-=orb
  if p==(0,2,4,7,7,2,4,2):
   assert p in {x[0] for x in transforms(P)};continue
  for pat,rows in red:
   if all(x=='*' or int(x)==y for x,y in zip(pat,[p[4],p[6]])):break
  else:raise ValueError(p)
  for k in D:
   a,b=tuple(int(i==k)for i in range(4)),tuple(int(i+4==k)for i in range(4))
   total=0
   for gu in rows.split():
    g,u=map(int,gu);assert p[g]!=u
    v=add(a,mul(b,U[g]))
    total+=dot(U[p[g]],v)-dot(U[u],v)
   assert total==0,(p,rows)
 assert not allcand
def sums(poly,n):
 # Sum of mth powers of the roots of a monic polynomial.
 a=[len(poly)];k=len(poly)
 for m in range(1,n+1):
  a.append(-sum(poly[j-1]*a[m-j]for j in range(1,min(m-1,k)+1))-(m*poly[m-1] if m<=k else 0))
 return a
def counts(n,s):
 R=sums([-6,1],n);V=sums([1,1,-1],2*n);W=sums([1,3,1],n)
 return [0]+[R[j]+2*V[2*j]+4*s**j*W[j]+6+2*(-1)**j+4*s**j for j in range(1,n+1)]
def spatial(t,e,n):
 # Original spatial overlap graph for F^2 X = sign S X (no temporal graph).
 edges=[[] for _ in range(64)]
 for a,b,c in product(D,repeat=3):
  if t[8*t[8*a+b]+t[8*b+c]]==b^e:edges[8*a+b].append(8*b+c)
 out=[0]*(n+1)
 for i in range(64):
  w={i:1}
  for m in range(1,n+1):
   y={}
   for v,k in w.items():
    for u in edges[v]:y[u]=y.get(u,0)+k
   out[m]+=y.get(i,0)
   w=y
 return out
def brute(t,n):
 # Traverse the original graph of 8^n configurations without using wave identities.
 todo={x:tuple(t[8*a+b]for a,b in zip(x,x[1:]+x[:1]))for x in product(D,repeat=n)}
 total=0
 for x in list(todo):
  if x not in todo:continue
  path={}
  while x in todo:
   path[x]=len(path);x=todo.pop(x)
  if x in path:total+=len(path)-path[x]
 return total
def ratios(p,e):
 z=lambda g,h:M[p[h]][M[g][inv(p[g])]]
 ok=lambda g,h:M[p[z(g,h)]][p[g]]==g^e
 assert ok(e,e)
 for g,h in product(D,repeat=2):assert (z(g,h)==e)==(g==e==h)
 for g,h,k in product(set(D)-{e},repeat=3):assert ok(z(g,h),z(h,k))
def temporal(n):
 # Word products in reverse order, no matrix diagonalization.
 E={0:[0],2:[2,4,6],4:[2,6],6:[2,4]}
 for u,v in product(E,repeat=2):assert (P[M[v][u]^1]==u)==(v in E[u])
 totals=[Counter()for _ in range(n+1)]
 for first in E:
  w={(first,0):1}
  for j in range(1,2*n+1):
   y=Counter()
   for (a,g),k in w.items():
    for b in E[a]:y[b,M[a][g]]+=k
   w=y
   if j%2==0:
    for (a,g),k in y.items():
     if a==first:totals[j//2][g]+=8*k
 for s in (1,-1):
  assert [0]+[totals[k][int(s**k<0)]for k in range(1,n+1)]==counts(n,s)
def spectral():
 # Check the power sums (through the degree of each matrix) by enumerating
 # short closed walks directly. Newton identities then fix the polynomials.
 from fractions import Fraction as Q
 for n in range(1,7):
  walks=[w for w in product((2,4,6),repeat=n)
         if all(a!=b or a==2 for a,b in zip(w,w[1:]+w[:1]))]
  trace=0
  for w in walks:
   g=0
   for u in w:g=M[u][g]
   trace+=2*U[g][0]
  assert trace==sums([0,1,0,3,0,1],6)[n]
  for a,b,poly in [(1,1,[-1,-3,-1]),(1,-1,[-1,1,-1]),
                   (-1,1,[1,1,-1]),(-1,-1,[1,1,-1])]:
   assert sum(a**(w.count(2)+w.count(6))*b**(w.count(4)+w.count(6))
              for w in walks)==sums(poly,6)[n]
 v=lambda x:x**3+x*x+x-1
 w=lambda x:x**3+x*x+3*x+1
 assert v(Q('0.5436'))<0<v(Q('0.5437')) and 1/Q('0.5436')<Q('1.84')
 assert w(Q('-0.362'))<0<w(Q('-0.361')) and 1/Q('0.361')<Q('1.665')**2
 print('Trace identities and rational error bounds passed')
def audit():
 spectral()
 necessity()
 print('1,536 candidates, 16 disjoint classes; 15 strict contradictions verified')
 temporal(256)
 print('Time-ratio words vs formula: both signs, widths 1..256')
 family={p:(a,b,c) for p,a,b,c in transforms(P)}
 assert len(family)==96
 seen=set();cases=Counter()
 with (Path(__file__).parent/'rules96.csv').open() as f:
  for row in csv.DictReader(f):
   A,B=[tuple(map(int,row[l].split())) for l in ('A','B')]
   t=tuple(snap(add(mul(A,x),mul(B,y)))for x,y in product(U,repeat=2))
   assert ''.join(map(str,t))==row['table']
   p=t[:8]; assert p in family and p not in seen
   seen.add(p)
   a,b,c=family[p];s=int(row['sign']);e=int(s==-1)
   assert e==1-c and M[p[0]][p[0]]==e
   assert all(t[x*8+y]==M[p[M[y][inv(x)]]][x] for x,y in product(D,repeat=2))
   ratios(p,e)
   assert spatial(t,e,24)==counts(24,s)
   for n in range(1,7 if not cases[s,b] else 5):
    assert brute(t,n)==counts(n,s)[n]
   cases[s,b]+=1
 assert seen==set(family) and sorted(cases.values())==[24]*4
 print('96 tables regenerated; wave identities and 2304 spatial graph counts passed')
 print('392 exhaustive state graph tests passed; (sign,eta bit) multiplicities:',cases)
if __name__=='__main__':
 if len(sys.argv)>1:
  n=int(sys.argv[1]);assert n>=1
  for s in [1,-1]:print('width',n,'sign',s,'recurrent',counts(n,s)[n])
 else:audit()
