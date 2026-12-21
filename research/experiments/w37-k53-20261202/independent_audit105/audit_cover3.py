"""audit105, claim 6: does a 3-cover of W(3,7) exist?
(= 150 lines with every point on exactly 3 of them; dual of a 3-ovoid of Q(4,7))

routes:
  A. direct 0/1 ILP with HiGHS (scipy.optimize.milp), 400 line variables, 400 equalities =3
  B. union of 3 pairwise disjoint spreads (if such a triple exists), from spreads_all.txt
Everything is verified from scratch on the reconstructed geometry.
"""
import itertools, json, os, sys
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds

HERE = os.path.dirname(os.path.abspath(__file__))
Q = 7


def canon(v):
    for c in v:
        if c % Q:
            inv = pow(c, -1, Q)
            return tuple((x * inv) % Q for x in v)


pts = sorted({canon(v) for v in itertools.product(range(Q), repeat=4) if any(v)})
lines = [tuple(int(x) for x in ln.split()) for ln in open(os.path.join(HERE, "lines.txt"))]
lines = [tuple(sorted(L)) for L in lines]
assert len(lines) == 400 and all(len(L) == 8 for L in lines)

A = np.zeros((400, 400))          # A[p][L] = 1 if p in L
for j, L in enumerate(lines):
    for p in L:
        A[p, j] = 1
assert (A.sum(axis=0) == 8).all() and (A.sum(axis=1) == 8).all()


def verify(sel):
    sel = sorted(sel)
    cnt = np.zeros(400, dtype=int)
    for j in sel:
        for p in lines[j]:
            cnt[p] += 1
    return (len(sel) == 150 and cnt.min() == 3 and cnt.max() == 3), len(sel), int(cnt.min()), int(cnt.max())


print("== route A: MILP feasibility (HiGHS), identity objective ==", flush=True)
import time
t0 = time.time()
res = milp(c=np.zeros(400), constraints=LinearConstraint(A, 3, 3),
           integrality=np.ones(400), bounds=Bounds(0, 1),
           options={"time_limit": 300, "mip_rel_gap": 0, "disp": False})
print("status:", res.status, res.message, "wall %.1fs" % (time.time() - t0), flush=True)
if res.x is not None:
    sel = [j for j in range(400) if res.x[j] > 0.5]
    ok, n_, mn, mx = verify(sel)
    print(f"ROUTE_A sel={n_} per_point_min={mn} max={mx} VALID_3COVER={ok}")
    if ok:
        with open(os.path.join(HERE, "cover3_lines.txt"), "w") as f:
            f.write(" ".join(map(str, sorted(sel))) + "\n")
        print("wrote cover3_lines.txt")

print("== route B: union of 3 pairwise disjoint spreads ==", flush=True)
pf = os.path.join(HERE, "spreads_all.txt")
if os.path.exists(pf):
    sp = []
    for ln in open(pf):
        t = ln.split()
        if len(t) >= 50:
            sp.append(frozenset(int(x) for x in t[:50]))
    print("spreads loaded:", len(sp), flush=True)
    found = None
    for i in range(len(sp)):
        for j in range(i + 1, len(sp)):
            if sp[i] & sp[j]:
                continue
            for k in range(j + 1, len(sp)):
                if (sp[i] & sp[k]) or (sp[j] & sp[k]):
                    continue
                found = (i, j, k)
                break
            if found:
                break
        if found:
            break
    if found:
        i, j, k = found
        sel = sorted(sp[i] | sp[j] | sp[k])
        ok, n_, mn, mx = verify(sel)
        print(f"ROUTE_B disjoint triple {found} lines={n_} min={mn} max={mx} VALID_3COVER={ok}")
        if ok:
            with open(os.path.join(HERE, "cover3_lines.txt"), "w") as f:
                f.write(" ".join(map(str, sel)) + "\n")
    else:
        print("ROUTE_B no 3 pairwise disjoint spreads found")
else:
    print("ROUTE_B skipped (no spreads_all.txt)")
