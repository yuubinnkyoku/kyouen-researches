from itertools import combinations
from collections import Counter
from functools import lru_cache
from math import comb,factorial
import json

def label(m,i,j):
    return 1<<((i+j)%m) if (i<m)!=(j<m) else 0
def mask(m,ss):
    return sum(set(label(m,i,j) for i,j in combinations(ss,2)))
def local(m):
    return [(s,mask(m,s)) for k in range(4) for s in combinations(range(2*m),k)]
def terminal_count(m,n):
    l=local(m); result=Counter()
    for U in range(1<<m):
        options=Counter()
        for s,L in l:
            if L&~U:continue
            if len(s)<3 and any(not(mask(m,s+(j,))&(U^L)) for j in range(2*m) if j not in s):continue
            options[L,len(s)]+=1
        dp={(0,0):1}
        for _ in range(n):
            out=Counter()
            for (M,k),v in dp.items():
                for (L,d),w in options.items():
                    if not(M&L):out[M|L,k+d]+=v*w
            dp=out
        for (M,k),v in dp.items():
            if M==U:result[k]+=v
    return result
def closed(m,n):
    p=2*comb(m,3); R={3*n:sum(comb(n,t)*(factorial(m)//factorial(m-2*t))*m**t*p**(n-t) for t in range(min(n,m//2)+1))}
    for b in range(1,m+1):
        if (m-b)%2:continue
        t=(m-b)//2; u=n-b-t
        if u>=0:R[3*n-b]=factorial(n)//(factorial(b)*factorial(t)*factorial(u))*factorial(m)*m**(b+t)*p**u
    return R

table={};checks=0
for m in range(3,7):
    for n in range(1,7):
        r=terminal_count(m,n); assert dict(r)==closed(m,n)
        table[f'{m},{n}']={k:r[k] for k in sorted(r)}
        checks+=1
m=4;l=local(m);idx={s:i for i,(s,_) in enumerate(l)}
children=[[idx[tuple(sorted(s+(j,)))] for j in range(2*m) if j not in s] if len(s)<3 else [] for s,_ in l]
@lru_cache(None)
def G(state):
    M=0
    for i in state:assert not M&l[i][1];M|=l[i][1]
    opts=set()
    for k,i in enumerate(state):
        for j in children[i]:
            if not(l[j][1]&(M^l[i][1])):
                opts.add(G(tuple(sorted(state[:k]+(j,)+state[k+1:]))))
    g=0
    while g in opts:g+=1
    assert g==(3*len(state)-sum(len(l[i][0]) for i in state))%2
    return g
nim={}
for n in range(1,4):
    G.cache_clear(); nim[n]=[G((0,)*n),G.cache_info().currsize]
def rot(p,r):
    x,y=p
    return [(x,y),(-y,x),(-x,-y),(y,-x)][r]
def det(t):
    x,y=t[0];q=x*x+y*y
    (a,b,c),(d,e,f),(g,h,i)=[(u-x,v-y,u*u+v*v-q) for u,v in t[1:]]
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
def col(t):
    x,y=t[0];u,v=t[1]
    return all((u-x)*(b-y)==(v-y)*(a-x) for a,b in t[2:])
seed=[(89186,86776),(47020,29576),(86616,24479),(62051,24843)]
P=[rot((x,y if c==0 else -y),r) for x,y in seed for c in range(2) for r in range(4)]
assert len(set(P))==len(P)
cnt=Counter();F=set();q4=0
for ids in combinations(range(len(P)),4):
    groups=Counter(i//8 for i in ids);expected=False
    if len(groups)==1:expected=True;cnt['same_orbit']+=1
    elif sorted(groups.values())==[2,2]:
        a,b=[tuple(i%8 for i in ids if i//8==k) for k in groups]
        expected=label(4,*a)==label(4,*b)!=0
        if expected:cnt['same_reflection']+=1
    d=det([P[i] for i in ids]);assert (d==0)==expected
    assert not col([P[i] for i in ids])
    if expected:F.add(ids)
    q4+=1
assert len(F)==sum(cnt.values())
q5=0
for ids in combinations(range(len(P)),5):
    assert all(q in F for q in combinations(ids,4))==(len({i//8 for i in ids})==1)
    q5+=1
print(json.dumps({'terminal_panel_cases':checks,'D4_terminal_counts':{k:v for k,v in table.items() if k.startswith('4,')},'nimber_checks':nim,'seeds':seed,'geometry_quadruples':q4,'geometry_forbidden_counts':cnt,'geometry_five_subsets':q5},indent=2))
