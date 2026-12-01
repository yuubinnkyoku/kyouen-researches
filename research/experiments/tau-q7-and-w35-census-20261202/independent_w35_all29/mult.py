import struct, itertools
from pathlib import Path
P=5
def canon(v):
    for x in v:
        if x%P:
            inv=pow(int(x),-1,P); return tuple((inv*y)%P for y in v)
    raise ValueError
POINTS=sorted({canon(v) for v in itertools.product(range(P),repeat=4) if any(v)})
toks=Path("../../w35-close-k1-tau-20261201/independent_tau/board.txt").read_text().split()
vals=list(map(int,toks[2:])); LINES=[vals[i*6:(i+1)*6] for i in range(156)]
used=[False]*156; spread=[]
for p in range(156):
    if used[p]: continue
    for l in range(156):
        if p not in LINES[l]: continue
        if all(not used[q] for q in LINES[l]):
            spread.append(l); [used.__setitem__(q,True) for q in LINES[l]]; break
classOf={}
for i,li in enumerate(spread):
    for q in LINES[li]: classOf[q]=i
print("spread",len(spread))
def load(p):
    raw=Path(p).read_bytes(); n=len(raw)//116
    return [list(struct.unpack_from("<29i",raw,k*116)) for k in range(n)]
for f in ["sets_018.bin","sets_0110.bin"]:
    S={tuple(sorted(C)) for C in load(f)}
    print(f,"distinct",len(S))
    for C in sorted(S):
        cnt={}
        for q in C: cnt[classOf[q]]=cnt.get(classOf[q],0)+1
        pat=sorted(cnt.values(),reverse=True)
        # mult = # valid E
        mult=0
        Cs=set(C)
        for E in itertools.combinations(sorted(C),3):
            rest=Cs-set(E); cc={}
            for q in rest: cc[classOf[q]]=cc.get(classOf[q],0)+1
            if len(cc)==26 and all(v==1 for v in cc.values()): mult+=1
        print("   classpat",pat,"mult",mult)
