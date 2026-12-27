import json, collections, os, itertools
R=r"research/experiments/w37-c4-sat-enum-round40-20261227"
m=json.load(open(R+"/cnf_meta.json"))
lines=m["lines"]; cand=m["cand"]; dem=m["dem"]
vp=[[int(p) for p in lines[cand[v]]] for v in range(372)]
var_inc=collections.defaultdict(list)
for v,pts in enumerate(vp):
    for p in pts: var_inc[p].append(v)
D1=[p for p in range(400) if dem[p]==1]; D2=[p for p in range(400) if dem[p]==2]
def ty(v):
    h=[p for p in vp[v] if dem[p]==1]
    return len(h),h
pair_by_D1={}
pairvars=[]
for v in range(372):
    k,h=ty(v)
    if k==2: pairvars.append(v); pair_by_D1[h[0]]=v; pair_by_D1[h[1]]=v
# blocks: endpoints pairs from pair vars
blocks=[]
used=set()
for v in pairvars:
    k,h=ty(v)
    blocks.append((h[0],h[1],v)); used|=set(h)
blocks.sort()
print("blocks",blocks)
b_of_D1={}
for b,(u,w,pv) in enumerate(blocks):
    b_of_D1[u]=b; b_of_D1[w]=b
# classify vars
single_for_D1=collections.defaultdict(list); neutral=[]
for v in range(372):
    k,h=ty(v)
    if k==1: single_for_D1[h[0]].append(v)
    elif k==0: neutral.append(v)
print("singles per D1", {p:len(single_for_D1[p]) for p in D1})
print("neutral",len(neutral))
# check all candidate line pairs intersect at most once and determine D2 covers
# D2 point -> blocks with any nonneutral incident
print("D2 point nonneutral block footprint histogram:")
foot=collections.Counter(); details=collections.defaultdict(list)
for p in D2:
    bs=set()
    for v in var_inc[p]:
        k,h=ty(v)
        if k>0:
            for d in h: bs.add(b_of_D1[d])
    foot[len(bs)]+=1
    details[len(bs)].append(p)
print(dict(sorted(foot.items())))
# for each D2 point list incident candidates types/block
for n in sorted(details):
    print("foot",n,"sample points",details[n][:12])
    for p in details[n][:3]:
        print("  p",p,[(v,ty(v)[0],ty(v)[1], [b_of_D1[q] for q in ty(v)[1]]) for v in var_inc[p]])
# neutral incidence per D2 point
ninc=[sum(1 for v in var_inc[p] if ty(v)[0]==0) for p in D2]
print("neutral degree hist on D2",dict(collections.Counter(ninc)))
# block-option coverage: for each block, count D2 points covered by each option (pair or singleton pair), overlap
for b,(u,w,pv) in enumerate(blocks):
    P=set(p for p in vp[pv] if dem[p]==2)
    covs=[]
    for s in single_for_D1[u]:
        for t in single_for_D1[w]:
            A=set(p for p in vp[s] if dem[p]==2); B=set(p for p in vp[t] if dem[p]==2)
            covs.append((s,t,A,B,A&B))
    print("block",b,"ends",u,w,"pairD2",sorted(P),"single-left D2", sorted(set().union(*[set(p for p in vp[s] if dem[p]==2) for s in single_for_D1[u]])), "single-right",sorted(set().union(*[set(p for p in vp[t] if dem[p]==2) for t in single_for_D1[w]])))
    print("   overlaps between endpoint singles counts hist",dict(collections.Counter(len(x[4]) for x in covs)))
    # every D2 point how many blocks include any line through it?
# For each block b, which D2 points can be covered by its options
print("D2 point block footprint sets hist:")
fset=collections.Counter()
for p in D2:
    bs=frozenset(b_of_D1[d] for v in var_inc[p] for d in ty(v)[1])
    fset[bs]+=1
for bs,c in sorted(fset.items(), key=lambda kv:(len(kv[0]),sorted(kv[0]))): print("  blocks",sorted(bs),"count",c)
