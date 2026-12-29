from collections import Counter,defaultdict
from itertools import combinations
from math import comb
import random,json

def bits(mask):
    while mask:
        b=mask&-mask;yield b;mask^=b
def subs(mask):
    q=mask
    while True:
        yield q
        if not q:break
        q=(q-1)&mask
def mul(a,b):
    c=Counter()
    for i,x in a.items():
        for j,y in b.items():c[i+j]+=x*y
    return c
def addto(a,b,shift=0):
    for k,v in b.items():a[k+shift]+=v
def terminal_dp(bags,parents,edges):
    child=[[] for _ in bags]
    for i,p in enumerate(parents):
        if p>=0:child[p].append(i)
    dp=[None]*len(bags)
    for v in reversed(range(len(bags))):
        B=bags[v];S=B&bags[parents[v]] if parents[v]>=0 else 0
        out=defaultdict(Counter)
        for U in subs(B):
            if any(U&e==e for e in edges[v]):continue
            block=0
            for e in edges[v]:
                d=e&~U
                if d.bit_count()==1:block|=d
            cur={block:Counter({0:1})}
            for c in child[v]:
                T=U&bags[c]
                opts=[(D,p) for (T2,D),p in dp[c].items() if T2==T]
                nxt=defaultdict(Counter)
                for b,a in cur.items():
                    for d,p in opts:addto(nxt[b|d],mul(a,p))
                cur=nxt
            for b,p in cur.items():
                if (B&~(U|S))&~b:continue
                addto(out[U&S,b&S],p,(U&~S).bit_count())
        dp[v]=out
    return dp[0].get((0,0),Counter())
def brute(bags,edges):
    V=0
    for b in bags:V|=b
    E=[e for es in edges for e in es]
    ans=Counter();safe=0
    for U in subs(V):
        if any(U&e==e for e in E):continue
        safe+=1;block=0
        for e in E:
            d=e&~U
            if d.bit_count()==1:block|=d
        if (V&~U)&~block==0:ans[U.bit_count()]+=1
    return ans,safe
def make_tree(rng,count):
    bags=[];parents=[];edges=[];n=0
    for i in range(count):
        p=rng.randrange(i) if i else -1
        S=0
        if p>=0:
            for b in rng.sample(list(bits(bags[p])),rng.randrange(3)):S|=b
        new=rng.randint(2,4) if i else rng.randint(3,5)
        B=S|sum(1<<j for j in range(n,n+new));n+=new
        candidates=[sum(c) for k in (4,5) for c in combinations(bits(B),k)]
        E=[e for e in candidates if rng.random()<.3]
        bags.append(B);parents.append(p);edges.append(E)
    return bags,parents,edges
rng=random.Random(20261229)
cases=safe=states=0
for count in range(1,5):
    for _ in range(24):
        B,P,E=make_tree(rng,count)
        a=terminal_dp(B,P,E);b,c=brute(B,E)
        assert a==b
        cases+=1;safe+=c;states+=1<<(max(B).bit_length())
# Independent closed formula for a common boundary S, circle-capacity blocks.
stars=0
for s in (0,1,2):
    for k in (3,4,5):
        for sizes in [(1,2),(2,3,4),(1,1,1),(4,5,6),(3,)*8,(6,)*12]:
            S=(1<<s)-1;N=s;B=[];E=[];P=[]
            # root bag = S, no local edge
            B=[S];E=[[]];P=[-1]
            for r in sizes:
                V=S|sum(1<<i for i in range(N,N+r));N+=r
                B.append(V);P.append(0)
                E.append([sum(c) for c in combinations(bits(V),k+1)])
            ans=Counter()
            for t in range(s+1):
                if t>k:continue
                xs=[min(r,k-t) for r in sizes]
                if t<s and not any(t+x==k for x in xs):continue
                a=comb(s,t)
                for r,x in zip(sizes,xs):a*=comb(r,x)
                ans[t+sum(xs)]+=a
            assert terminal_dp(B,P,E)==ans
            if N<=16:
                b,c=brute(B,E);assert b==ans
            stars+=1
# Many blocks, small adhesion; count via independent formula above, not global brute force.
print(json.dumps(dict(random_tree_cases=cases,all_safe_states_checked=safe,all_subsets_checked=states,star_cases=stars,largest_star_vertices=74),indent=2))
