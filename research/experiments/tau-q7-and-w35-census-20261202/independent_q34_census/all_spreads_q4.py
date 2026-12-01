"""Independent check: enumerate ALL spreads of W(3,4) by exact cover (o=ovoid count
by self-duality q even). Prints progress by node count."""
import sys, time; sys.path.insert(0,'.')
from wq import W3
G = W3(4)
t0=time.perf_counter()
nodes=0
n=len(G.points)
lmask=[sum(1<<p for p in L) for L in G.lines]
plines=G.lines_of_point
allpts=(1<<n)-1
out=[]
chosen=[]
def rec(cov):
    global nodes
    nodes+=1
    if nodes % 20000 == 0:
        print("nodes", nodes, "partial", len(chosen), "found", len(out), f"{time.perf_counter()-t0:.1f}s", flush=True)
    if cov==allpts:
        out.append(tuple(chosen)); return
    bestc=None; bestcand=None
    r=allpts & ~cov
    while r:
        low=r & -r; p=low.bit_length()-1; r^=low
        cand=[li for li in plines[p] if not (lmask[li] & cov)]
        if bestc is None or len(cand)<bestc:
            bestc, bestcand = len(cand), cand
            if bestc<=1: break
    if bestc==0: return
    for li in bestcand:
        chosen.append(li); rec(cov | lmask[li]); chosen.pop()
rec(0)
print("SPREADS", len(out), "nodes", nodes, f"{time.perf_counter()-t0:.1f}s", flush=True)
