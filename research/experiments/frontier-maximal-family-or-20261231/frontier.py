"""Layered DAG recognizing maximal legal subsets of a finite forbidden-set family."""
from collections import defaultdict
def bits(m):
    while m:
        v=m&-m;yield v;m^=v
def order_greedy(n,E):
    V=(1<<n)-1
    adj={v:0 for v in bits(V)}
    for e in E:
        for v in bits(e):adj[v]|=e^v
    U=V;processed=0;order=[]
    while U:
        def score(v):
            future=U^v
            return (sum(bool(adj[w]&future) for w in bits(processed|v)),(adj[v]&future).bit_count(),v)
        v=min(bits(U),key=score);U^=v;processed|=v;order.append(v)
    return order
def flip(p):return ((p&1)<<1)|((p&2)>>1)
def combine(p,q):return (q if p&1 else 0)|(flip(q) if p&2 else 0)

class Budget(Exception):pass
def build(n,E,order=None,limit=1000000):
    V=(1<<n)-1;E=tuple(sorted(set(E)))
    if n<0 or any(not isinstance(e,int) or e<=0 or e&~V for e in E):raise ValueError('invalid family')
    order=list(bits(V)) if order is None else list(order)
    if len(order)!=n or set(order)!=set(bits(V)):raise ValueError('bad order')
    layers=[{(0,0):1}];arcs=[];width=0;work=0
    P=0;F=0;last={v:-1 for v in order};finish=[[] for v in order];pos={v:i for i,v in enumerate(order)}
    for e in E:
        i=max(pos[v] for v in bits(e));finish[i].append(e)
        for v in bits(e):last[v]=max(last[v],i)
    for i,v in enumerate(order):
        P|=v
        Fnew=sum(w for w in bits(P) if last[w]>i)
        forget=(F|v)&~Fnew
        width=max(width,F.bit_count(),Fnew.bit_count())
        nxt=defaultdict(int);links=[]
        for (A,B),ways in layers[-1].items():
            for x in (0,1):
                work+=1
                if work>limit:raise Budget('transition budget')
                a=A|(v if x else 0);b=B
                ok=True
                for e in finish[i]:
                    missing=e&~a
                    if not missing:ok=False;break
                    if missing&(missing-1)==0:b|=missing
                if not ok or forget&~(a|b):continue
                q=(a&Fnew,b&Fnew)
                nxt[q]+=ways;links.append(((A,B),q,x))
        layers.append(dict(nxt));arcs.append(links);F=Fnew
    assert set(layers[-1])=={(0,0)}
    return order,layers,arcs,width,work

def markers(n,E,order=None,limit=1000000):
    order,L,arcs,w,work=build(n,E,order,limit);V=(1<<n)-1;root=(0,0)
    # Each arc is an assignment; merging states does not erase branch labels.
    before=[{root:1}]
    for links in arcs:
        d=defaultdict(int)
        for s,t,x in links:d[t]|=flip(before[-1].get(s,0)) if x else before[-1].get(s,0)
        before.append(dict(d))
    after=[None]*(n+1);after[n]={root:1}
    union=[0,0]
    for i in range(n-1,-1,-1):
        d=defaultdict(int)
        for s,t,x in arcs[i]:
            suffix=after[i+1].get(t,0)
            d[s]|=flip(suffix) if x else suffix
            if x:
                p=flip(combine(before[i].get(s,0),suffix))
                for b in (0,1):
                    if p>>b&1:union[b]|=order[i]
        after[i]=dict(d)
    targets=[]
    for b in (0,1):
        Z=V&~union[b]
        d={root:1}
        for i,links in enumerate(arcs):
            nxt=defaultdict(int)
            for s,t,x in links:
                if not d.get(s) or (x and order[i]&Z):continue
                nxt[t]|=flip(d[s]) if x else d[s]
            d=nxt
        targets.append(Z if not(d.get(root,0)>>(1-b)&1) else None)
    return {'targets':targets,'width':w,'layer_states':sum(map(len,L)),'peak_states':max(map(len,L)),'arcs':sum(map(len,arcs)),'attempts':work,'facets':L[-1][root]}
