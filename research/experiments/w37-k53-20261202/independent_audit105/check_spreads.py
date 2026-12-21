import itertools, os
HERE=os.path.dirname(os.path.abspath("audit_spread_orbit.py"))
Q=7
def canon(v):
    for c in v:
        if c%Q:
            inv=pow(c,-1,Q); return tuple((x*inv)%Q for x in v)
pts=sorted({canon(v) for v in itertools.product(range(Q),repeat=4) if any(v)})
lines=[tuple(sorted(int(x) for x in ln.split())) for ln in open("lines.txt")]
sp=[]
for ln in open("spreads_all.txt"):
    t=[int(x) for x in ln.split()]
    assert len(t)==50
    sp.append(frozenset(t))
print("spreads",len(sp))
# check each is a partition
ok=0
for s in sp:
    cov=set()
    dis=True
    for l in s:
        if cov & set(lines[l]): dis=False
        cov |= set(lines[l])
    if dis and len(cov)==400: ok+=1
print("valid spreads",ok)
# three pairwise disjoint
found=None
for i in range(len(sp)):
    for j in range(i+1,len(sp)):
        if sp[i]&sp[j]: continue
        for k in range(j+1,len(sp)):
            if (sp[i]&sp[k]) or (sp[j]&sp[k]): continue
            found=(i,j,k); break
        if found: break
    if found: break
print("three pairwise disjoint spreads:",found)
if found:
    sel=sorted(sp[found[0]]|sp[found[1]]|sp[found[2]])
    cnt=[0]*400
    for l in sel:
        for p in lines[l]: cnt[p]+=1
    print("lines",len(sel),"min",min(cnt),"max",max(cnt),"VALID 3-COVER", len(sel)==150 and set(cnt)=={3})
    open("cover3_spreads.txt","w").write(" ".join(map(str,sel))+"\n")
    # how many spreads are disjoint from a given one?
    print("disjoint partners of spread0:", sum(1 for j in range(1,len(sp)) if not (sp[0]&sp[j])))
