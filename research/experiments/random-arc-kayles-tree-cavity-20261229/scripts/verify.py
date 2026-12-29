"""Exact bivariate cavity DP vs independent legal-edge recursion."""
from fractions import Fraction as Q
from collections import defaultdict
from itertools import product
from functools import lru_cache
from heapq import heapify,heappop,heappush
import json

ONE={(0,0):Q(1)}
def add(*ps):
    r=defaultdict(Q)
    for p in ps:
        for ij,a in p.items():r[ij]+=a
    return {ij:a for ij,a in r.items() if a}
def neg(p):return {ij:-a for ij,a in p.items()}
def mul(p,q):
    r=defaultdict(Q)
    for (i,j),a in p.items():
        for (k,l),b in q.items():r[i+k,j+l]+=a*b
    return {ij:a for ij,a in r.items() if a}
def prod(ps):
    r=ONE
    for p in ps:r=mul(r,p)
    return r
def integ(p):return {(i+1,j):a/(i+1) for (i,j),a in p.items()}
def eval_t(p,t):
    r=defaultdict(Q)
    for (i,j),a in p.items():r[0,j]+=a*t**i
    return {ij:a for ij,a in r.items() if a}
def shift_z(p):return {(i,j+1):a for (i,j),a in p.items()}

def cavity(n,edges,root):
    adj=[[] for _ in range(n)]
    for u,v in edges:adj[u].append(v);adj[v].append(u)
    def dfs(v,parent):
        children=[dfs(u,v) for u in adj[v] if u!=parent]
        gs=[add(eval_t(b,Q(0)),neg(integ(b))) for f,b in children]
        f=prod(gs)
        # S_v is root first-match density weighted by final cardinality PGF.
        s=shift_z(add(*(mul(fc,prod(gs[:j]+gs[j+1:]))
                       for j,(fc,bc) in enumerate(children))))
        si=integ(s)
        b=add(eval_t(f,Q(1)),eval_t(si,Q(1)),neg(si))
        return f,b
    f,b=dfs(root,-1)
    return {j:a for (i,j),a in eval_t(b,Q(0)).items()}

@lru_cache(None)
def direct(edges):
    if not edges:return {0:Q(1)}
    r=defaultdict(Q)
    for u,v in edges:
        left=tuple(e for e in edges if u not in e and v not in e)
        for k,p in direct(left).items():r[k+1]+=p/len(edges)
    return dict(r)

def prufer(n,word):
    deg=[1]*n
    for v in word:deg[v]+=1
    heap=[i for i,x in enumerate(deg) if x==1];heapify(heap)
    edges=[]
    for v in word:
        u=heappop(heap);edges.append(tuple(sorted((u,v))))
        deg[v]-=1
        if deg[v]==1:heappush(heap,v)
    if n>1:edges.append(tuple(sorted(heap)))
    return tuple(sorted(edges))

def main():
    counts=[]; roots=0
    for n in range(1,7):
        c=0
        for w in product(range(n),repeat=max(0,n-2)):
            es=prufer(n,w); expected=direct(es)
            # all roots through six vertices
            for root in range(n):
                got=cavity(n,es,root); assert got==expected,(n,es,root,got,expected)
                assert sum(got.values())==1 and all(p>=0 for p in got.values())
                roots+=1
            c+=1
        counts.append(c)
    # Larger non-path tree and a path, all roots checked.
    examples=[]
    for es in [tuple((i,(i+1)) for i in range(17)),
               tuple(((i-1)//2,i) for i in range(1,15)),
               tuple((0,i) for i in range(1,16))]:
        n=1+max(max(e) for e in es); expected=direct(es)
        for r in range(n):assert cavity(n,es,r)==expected;roots+=1
        examples.append({'n':n,'distribution':{str(k):str(p) for k,p in sorted(expected.items())}})
    print(json.dumps({'labeled_tree_counts_n1_to_6':counts,'root_comparisons':roots,
                      'independent_edge_states':direct.cache_info().currsize,
                      'larger_examples':examples,'status':'PASS'},indent=2))
if __name__=='__main__': main()
