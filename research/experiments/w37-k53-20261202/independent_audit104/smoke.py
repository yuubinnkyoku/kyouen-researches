import sys, time, numpy as np
sys.path.insert(0,"research/experiments/w37-k53-20261202/independent_audit104")
from w3lib import Board, load_raw_board
import search

t0=time.time()
b7=Board(7); print("q7 build", round(time.time()-t0,2), b7.sanity())
npnt, lines = load_raw_board("research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt")
print("raw", npnt, len(lines), len(lines[0]))
print("raw==canonical iso?", sorted(lines)==sorted(b7.iso_lines))

for q,m in [(3,2),(5,2)]:
    t0=time.time(); b=Board(q); print(q, b.sanity(), "build", round(time.time()-t0,2))
    rng=np.random.default_rng(12345)
    t0=time.time(); S=search.find_movoid(b,m,rng,verbose=False)
    print(" q=%d m=%d ->"%(q,m), None if S is None else len(S), "movoid:", None if S is None else b.is_movoid(S,m), "%.1fs"%(time.time()-t0))
