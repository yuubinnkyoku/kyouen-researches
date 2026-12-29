from math import isqrt,gcd
from collections import Counter,defaultdict
from itertools import product
import json
ONE=(1,0); ZERO=(0,0); U=[ONE,(-1,0),(0,1),(0,-1)]

def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def sub(a,b):return a[0]-b[0],a[1]-b[1]
def conj(a):return a[0],-a[1]
def norm(a):return a[0]**2+a[1]**2
def power(a,e):
    b=ONE
    for _ in range(e):b=mul(b,a)
    return b
def div(a,b):
    x,y=mul(a,conj(b));n=norm(b)
    if x%n or y%n:return None
    return x//n,y//n
def rem(a,b,nearest=False):
    x,y=mul(a,conj(b));n=norm(b);c=n//2 if nearest else 0
    return sub(a,mul(((x+c)//n,(y+c)//n),b))
def gg(a,b):
    while b!=ZERO:a,b=b,rem(a,b,nearest=True)
    return a
def fac(n):
    d=2
    while d*d<=n:
        e=0
        while n%d==0:n//=d;e+=1
        if e:yield d,e
        d+=1
    if n>1:yield n,1
def split(p):
    for a in range(1,isqrt(p)+1):
        b=isqrt(p-a*a)
        if b*b==p-a*a:return a,b
    raise AssertionError(p)
def direct(N,Q):
    c=Counter()
    for x in range(-isqrt(N),isqrt(N)+1):
        y=isqrt(N-x*x)
        if y*y==N-x*x:
            for z in set([y,-y]):c[x%Q,z%Q]+=1
    return c

def model(N,Q,w):
    b=ONE;free=[]
    for p,e in fac(N):
        if p==2:
            if Q%2==0 and e>1:return 0
            b=mul(b,power((1,1),e))
        elif p%4==3:
            if e%2 or Q%p==0:return 0
            b=mul(b,(p**(e//2),0))
        else:
            pi=split(p);bar=conj(pi)
            if Q%p==0:
                opts=[u for u in (pi,bar) if div(w,u)!=None]
                if len(opts)!=1:return 0
                b=mul(b,power(opts[0],e))
            else:free.append((pi,bar,e))
    g=gg(w,(Q,0));M=div((Q,0),g);bg=div(b,g);wg=div(w,g)
    if bg is None or norm(gg(bg,M))!=1:return 0
    assert wg is not None and norm(gg(wg,M))==1
    def cos(x):return min(rem(mul(x,u),M) for u in U)
    kappa=4//len({rem(u,M) for u in U})
    dp=Counter({cos(bg):1})
    for pi,bar,e in free:
        nxt=Counter()
        for x,v in dp.items():
            for j in range(e+1):
                z=mul(x,mul(power(pi,j),power(bar,e-j)))
                nxt[cos(z)]+=v
        dp=nxt
    return kappa*dp.get(cos(wg),0)

mods=[1,2,3,4,5,6,8,10,12,15,21,25,35,65,100,105]
cases=centers=nonzero=singular=kernel_degenerate=0
for Q in mods:
    buckets=defaultdict(list)
    for a,b in product(range(Q),repeat=2):
        if gcd(gcd(a,b),Q)==1:buckets[(a*a+b*b)%Q].append((a,b))
    for N in range(1,201):
        obs=direct(N,Q);cases+=1
        for w in buckets[N%Q]:
            pred=model(N,Q,w)
            assert pred==obs.get(w,0),(N,Q,w,pred,obs.get(w,0))
            centers+=1;nonzero+=pred>0
            singular+=gcd(N,Q)>1
            g=gg(w,(Q,0));M=div((Q,0),g)
            kernel_degenerate+=len({rem(u,M) for u in U})<4
assert model(1,65,(26,40))==0
assert model(1,5,(1,0))==model(1,13,(0,1))==1
print(json.dumps(dict(moduli=mods,norm_cases=cases,center_residue_cases=centers,nonzero_cases=nonzero,singular_cases=singular,kernel_degenerate_cases=kernel_degenerate,crt_counterexample={'Q':65,'N':1,'w':[26,40],'local_counts':[1,1],'global_count':0}),indent=2))
