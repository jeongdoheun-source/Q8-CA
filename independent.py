"""Independent spatial trace and finite-period checks, no imports from audit.py."""
import csv
from pathlib import Path
from itertools import product
from collections import Counter

# Direct spatial matrix on ordered pairs. Equality of traces through 64
# powers identifies its degree-64 characteristic polynomial (Newton).
def traces(table, flip):
    edges = [[] for _ in range(64)]
    for a,b,c in product(range(8),repeat=3):
        u,v=8*a+b,8*b+c
        if table[8*table[u]+table[v]] == b^flip:
            edges[u].append(v)
    out=[0]*64
    for root in range(64):
        weights=[0]*64
        weights[root]=1
        for n in range(64):
            nxt=[0]*64
            for i,x in enumerate(weights):
                if x:
                    for j in edges[i]:nxt[j]+=x
            out[n]+=nxt[root]
            weights=nxt
    return out

def prediction(sign):
    # squared roots of x^3+x^2+x-1 satisfy y^3+y^2+3y-1
    r=[2,6]; v=[3,-1,-5]; w=[3,-1,-5]
    while len(r)<=64:r.append(6*r[-1]-r[-2])
    while len(v)<=64:
        v.append(-v[-1]-3*v[-2]+v[-3])
        w.append(-w[-1]-3*w[-2]-w[-3])
    return [r[n]+2*v[n]+4*sign**n*(w[n]+1)+6+2*(-1)**n for n in range(1,65)]

def periods(t,n):
    # Functional graph traversal, counting initial rows by eventual period.
    cache={}
    for x in product(range(8),repeat=n):
        y=x
        path={}
        while y not in cache and y not in path:
            path[y]=len(path)
            y=tuple(t[8*a+b] for a,b in zip(y,y[1:]+y[:1]))
        d=cache[y] if y in cache else len(path)-path[y]
        for z in path:cache[z]=d
    return Counter(cache.values())

if __name__=='__main__':
    if not __debug__:raise RuntimeError("Run without optimization")
    seen=set()
    distinct=set()
    cache={}
    with Path(__file__).with_name('rules96.csv').open() as f:
        for row in csv.DictReader(f):
            t=tuple(map(int,row['table']))
            sign=int(row['sign'])
            assert t not in seen
            seen.add(t)
            assert traces(t,int(sign<0))==prediction(sign)
            key=sign,t[int(sign<0)]==0
            if key not in distinct:
                distinct.add(key)
                for n in range(1,7):
                    h=periods(t,n)
                    bound=2*n if sign**n==1 else 4*n
                    assert sum(h.values())==8**n and all(bound%d==0 for d in h)
                    print(key,n, h[bound],8**n)
    assert len(seen)==96 and len(distinct)==4
    print('PASS 96 x 64 spatial traces; 4 x 6 full initial-row graphs')
