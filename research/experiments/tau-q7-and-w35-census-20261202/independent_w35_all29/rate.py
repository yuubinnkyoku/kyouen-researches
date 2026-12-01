import itertools
P=5
def canon(v):
    for x in v:
        if x%P:
            inv=pow(int(x),-1,P); return tuple((inv*y)%P for y in v)
    raise ValueError
POINTS=sorted({canon(v) for v in itertools.product(range(P),repeat=4) if any(v)})
IDX={q:i for i,q in enumerate(POINTS)}
def bform(x,y): return (x[0]*y[1]-x[1]*y[0]+x[2]*y[3]-x[3]*y[2])%P
def transvection(v):
    M=[]
    for i in range(4):
        e=tuple(1 if j==i else 0 for j in range(4))
        b=bform(e,v); M.append([(e[j]+b*v[j])%P for j in range(4)])
    return M
def apply_mat(M,x):
    y=[sum(M[i][j]*x[i] for i in range(4))%P for j in range(4)]
    return canon(tuple(y))
def perm_of(M): return tuple(IDX[apply_mat(M,POINTS[i])] for i in range(156))
GENS=[transvection(v) for v in POINTS]
print("pts[0..3] =",POINTS[:4])
print("T0[0] matrix =",GENS[0])
p0=perm_of(GENS[0]); print("perm(T0[0])[0:8] =",p0[:8])
# hit rate over random words
import random
rng=random.Random(7)
from pathlib import Path
toks=Path("../../w35-close-k1-tau-20261201/independent_tau/board.txt").read_text().split()
vals=list(map(int,toks[2:])); LINES=[vals[i*6:(i+1)*6] for i in range(156)]
ls={frozenset(L) for L in LINES}
SPREAD=[0, 7, 14, 21, 28, 35, 58, 62, 66, 75, 79, 83, 87, 91, 100, 104, 108, 112, 116, 125, 129, 133, 137, 141, 150, 154]
h=0; N=1500
for _ in range(N):
    M=[[1 if i==j else 0 for j in range(4)] for i in range(4)]
    for _ in range(14):
        t=GENS[rng.randrange(156)]
        M=[[sum(t[i][k]*M[k][j] for k in range(4))%P for j in range(4)] for i in range(4)]
    pm=perm_of(M)
    if all(frozenset(pm[x] for x in LINES[li]) in ls for li in SPREAD): h+=1
print("python hit rate:",h,"/",N)
