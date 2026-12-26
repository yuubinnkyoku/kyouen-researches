#!/usr/bin/env python3
"""Split E_{-8}=ker(N^TN) under the B_pseudo involution; rank of known-orbit span."""
from pathlib import Path
import json, sys, time
import numpy as np
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = HERE / "out"
sys.path.insert(0, str(ROOT / "research/experiments/w37-quotient-exact-20261206"))
import quotient as Q
H = np.load(OUT / "H.npy")
N = np.load(OUT / "N.npy")
S = np.load(OUT / "S_known.npy").astype(np.int64)
pts, raw = Q.geometry(7)
lines = [tuple(sorted(L)) for L in raw]
pos = {p: i for i, p in enumerate(pts)}
lindex = {frozenset(L): i for i, L in enumerate(lines)}
B = [0, 0, 6, 0, 0, 0, 0, 6, 1, 0, 0, 0, 0, 1, 0, 0]
pp, lp = Q.action(B, pts, raw, pos, lindex, 7)
print("B point/lines perms computed. fixed pts", sum(1 for i,x in enumerate(pp) if i==x), "fixed lines", sum(1 for i,x in enumerate(lp) if i==x), flush=True)
print("line cycle type", dict(zip(*np.unique([min((i-lp[lp[i]])%400,1) for i in range(400)], return_counts=True))) if False else "", flush=True)
# cycles
seen=set(); cyc=[]
for i in range(400):
    if i not in seen:
        c=[]; j=i
        while j not in seen:
            seen.add(j); c.append(j); j=lp[j]
        cyc.append(c)
from collections import Counter
print("B line cycle lengths:", dict(Counter(map(len,cyc))), flush=True)
# B action on point columns: (Bx)_{lp[i]}? Vector x on lines transforms to x'_i = x_{lp^{-1}(i)}; lp involution?
assert all(lp[lp[i]]==i for i in range(400)), "line perm not involution"
assert all(pp[pp[i]]==i for i in range(400)), "point perm not involution"
# permutation matrix on line coordinates: PB[i,j]=1 if i=lp[j], so (PB x)_i = x_{lp[i]} = x_{lp^{-1}(i)}.
PB = np.zeros((400,400), dtype=np.int64)
for i in range(400): PB[i,lp[i]] = 1
assert np.array_equal(PB@PB, np.eye(400,dtype=np.int64))
# B commutes with H and preserves N: H PB = PB H
assert np.array_equal(H@PB, PB@H)
# point perm matrix
PP = np.zeros((400,400), dtype=np.int64)
for i in range(400): PP[i,pp[i]] = 1
assert np.array_equal(PP@N, N@PB)
print("PB sym involution; PB commutes with H; PP N = N PB", flush=True)
W = 4*S - 1
assert np.array_equal(W@PB.T, W), "all known W not B-fixed"
print("all known 10080 W are B-invariant (W PB = W)", flush=True)
# Check Y0: all known covers are B-invariant includes whichever S0 used (S[0]).
# numerical eigenspace basis of H
evals, evecs = np.linalg.eigh(H.astype(float))
idx = np.where(np.abs(evals + 8) < 1e-6)[0]
assert len(idx) == 175
Qe = evecs[:, idx]  # 400x175 orthonormal
assert np.max(np.abs((H+8*np.eye(400))@Qe)) < 1e-9
# compressed B on E
M = Qe.T @ PB.astype(float) @ Qe
# M symmetric orthogonal involution
assert np.max(np.abs(M@M - np.eye(175))) < 1e-9
evB = np.linalg.eigvalsh((M+M.T)/2)
p = int((evB > 0).sum()); m = int((evB < 0).sum())
print("B eigenvalues on E_-8: +1 dim", p, "-1 dim", m, "other", 175-p-m, flush=True)
assert p+m == 175 and np.max(np.abs(np.abs(evB)-1)) < 1e-8
# ranks of known W and R
svW = np.linalg.svd(W.astype(float), compute_uv=False)
svR = np.linalg.svd((S - S[0]).astype(float), compute_uv=False)
rankW = int((svW > 1e-6*svW[0]).sum()); rankR = int((svR > 1e-6*svR[0]).sum())
print("rank(W) real =", rankW, "rank(R) real =", rankR, "singular gap W:", svW[rankW-1], svW[rankW], flush=True)
# coefficients of known W in E eigenbasis and B + eigenspace dims
C = W.astype(float) @ Qe  # 10080 x175 coefficients in E basis
svC = np.linalg.svd(C, compute_uv=False)
rankC = int((svC > 1e-6*svC[0]).sum())
print("rank(coefficients of known W in E) =", rankC, "range rank", rankC, flush=True)
# projected onto B- eigenspace: - component norm max
ep = np.linalg.eigh((M+M.T)/2)
Qplus = Qe @ ep[1][:, ep[0] > 0]
Qminus = Qe @ ep[1][:, ep[0] < 0]
projminus = W.astype(float) @ Qminus
print("known W projection on B -1 eigenspace: max abs entry", np.max(np.abs(projminus)), "Frob norm", np.linalg.norm(projminus), flush=True)
projplus = W.astype(float) @ Qplus
svP = np.linalg.svd(projplus, compute_uv=False)
print("known W projection on B +1 eigenspace rank", int((svP>1e-6*svP[0]).sum()), "singular value ratios around gap:", [float(x/svP[0]) for x in svP[88:91]], "size", len(svP), flush=True)
# also R projected
R = S - S[0]
Cp = R.astype(float) @ Qplus
svRp = np.linalg.svd(Cp, compute_uv=False)
print("R projection on B+ rank", int((svRp>1e-6*svRp[0]).sum()), "singular values around:", svRp[88:94], flush=True)
# check R projections on minus zero
print("R projection on B- max abs", np.max(np.abs(R.astype(float) @ Qminus)), flush=True)

# Recheck rank R with a large prime using scipy null? rank over F_1009 via p=1009 maybe skip heavy.
# Sympy exact rank of R? too large. Use modular rank p=101 with our routine maybe ~? later.

json.dump({
 "B_vector": B,
 "B_point_fixed": int(sum(1 for i,x in enumerate(pp) if i==x)),
 "B_line_fixed": int(sum(1 for i,x in enumerate(lp) if i==x)),
 "B_line_cycles": {str(k): int(v) for k,v in Counter(map(len,cyc)).items()},
 "all_known_W_Bfixed": True,
 "E_minus8_dim":175,
 "B_on_E_plus_dim":p,
 "B_on_E_minus_dim":m,
 "rank_W_real":rankW,
 "rank_R_real":rankR,
 "rank_known_coeff_in_E":rankC,
 "max_proj_on_Bminus":float(np.max(np.abs(projminus))),
 "rank_projplus":int((svP>1e-6*svP[0]).sum()),
 "rank_R_projplus":int((svRp>1e-6*svRp[0]).sum()),
 "rank_R_projminus_zero":bool(np.max(np.abs(R.astype(float) @ Qminus))<1e-9),
}, open(OUT/"03_B_eigenspace.json","w"), indent=1)
np.save(OUT/"Qplus.npy", Qplus)
np.save(OUT/"Qminus.npy", Qminus)
np.save(OUT/"line_perm_B.npy", np.array(lp))
print("saved 03", flush=True)
