import struct, itertools
from pathlib import Path
P=5
def canon(v):
    for x in v:
        if x%P:
            inv=pow(int(x),-1,P); return tuple((inv*y)%P for y in v)
    raise ValueError
POINTS=sorted({canon(v) for v in itertools.product(range(P),repeat=4) if any(v)})
def bform(x,y): return (x[0]*y[1]-x[1]*y[0]+x[2]*y[3]-x[3]*y[2])%P
toks=Path("../../w35-close-k1-tau-20261201/independent_tau/board.txt").read_text().split()
vals=list(map(int,toks[2:])); LINES=[vals[i*6:(i+1)*6] for i in range(156)]
used=[False]*156; SPREAD=[]
for p in range(156):
    if used[p]: continue
    for l in range(156):
        if p not in LINES[l]: continue
        if all(not used[q] for q in LINES[l]):
            SPREAD.append(l); [used.__setitem__(q,True) for q in LINES[l]]; break
classOf={}
for i,li in enumerate(SPREAD):
    for q in LINES[li]: classOf[q]=i
def load(p):
    raw=Path(p).read_bytes(); n=len(raw)//116
    return [tuple(struct.unpack_from("<29i",raw,k*116)) for k in range(n)]
Cs=sorted(set(load("enum_0_6_9.dat")))
def hist(C):
    S=set(C); h={}
    for L in LINES:
        m=len(set(L)&S)
        if m: h[m]=h.get(m,0)+1
    return h
B=[C for C in Cs if hist(C).get(4)==6]
print("class-B (hist has a 4-fold count of 6) among the 90:",len(B))
C=B[0]; print("example class-B set:",C)
pat={}
for q in C: pat[classOf[q]]=pat.get(classOf[q],0)+1
print("class pattern:",sorted(pat.values(),reverse=True))
Cs_=set(C); decs=[]
for E in itertools.combinations(sorted(C),3):
    rest=Cs_-set(E); cc={}
    for q in rest: cc[classOf[q]]=cc.get(classOf[q],0)+1
    if len(cc)==26 and all(v==1 for v in cc.values()): decs.append(E)
print("decompositions:",decs)
Path("decs.txt").write_text("\n".join(" ".join(map(str,d)) for d in decs))
