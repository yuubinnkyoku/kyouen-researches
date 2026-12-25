"""Pilot for proposal P1: exact ranks of the Jacobian of Pi_6(y*y)=0 on E_{-8}
at points of the even partition sector V0 = span(a_1,..,a_4), a_i = 4*1_{A_i} - 1.

Self-contained runtime (imports only the tracked geometry builder read-only with
bytecode writes disabled).  All ranks are mod a large prime; rank_Fp <= rank_Q, so a
full-rank value r = 175 or 172 is an exact Q-rank certificate.  Lower ranks are
reported for several primes.
"""
import os, sys, time, itertools, random, json
sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "research", "experiments", "w37-cyclotomic-incidence-20261205"))
import numpy as np
from geom import Geometry
import singer_fourier as sf

t0 = time.time()
out = {}
geo = Geometry()
assert len(geo.points) == 400 and len(geo.lines) == 400
n = 400
A = np.zeros((n, n), dtype=np.int64)
for lid, L in enumerate(geo.lines):
    assert len(L) == 8
    for p in L:
        A[lid, p] = 1
assert np.all(A.sum(axis=0) == 8) and np.all(A.sum(axis=1) == 8)
AW = A.T @ A - 8 * np.eye(n, dtype=np.int64)
assert np.all(np.diag(AW) == 0) and set(np.unique(AW).tolist()) <= {0, 1}
assert np.all(AW.sum(axis=1) == 56)
out["geometry"] = {"points": 400, "lines": 400, "A_rows_cols_8": True, "AW_deg56_01": True,
                   "rank_A_mod_p": None}
print("geometry built", round(time.time() - t0, 2), "s", flush=True)

# ---- Singer element and orbit partition into four 2-ovoids
mat, perm, sizes = sf.find_singer(geo, tries=3000)
assert mat is not None and sorted(sizes) == [25] * 16
line_perm = [geo.image_line(perm, lid) for lid in range(400)]
assert sorted(line_perm) == list(range(400))

def orbits(pm, N):
    seen = [False] * N
    res = []
    for s in range(N):
        if seen[s]:
            continue
        cur, o = s, []
        while not seen[cur]:
            seen[cur] = True
            o.append(cur)
            cur = pm[cur]
        res.append(o)
    return res

porbs = orbits(perm, 400)
lorbs = orbits(line_perm, 400)
assert sorted(len(o) for o in porbs) == [25] * 16
assert sorted(len(o) for o in lorbs) == [25] * 16
N = np.zeros((16, 16), dtype=np.int64)
for k, lo in enumerate(lorbs):
    assert len(lo) == 25
    for j, po in enumerate(porbs):
        p = po[0]
        N[k, j] = sum(1 for l in lo if p in geo.lines[l])
assert np.all(N.sum(axis=1) == 8) and np.all(N.sum(axis=0) == 8)
sols = [c for c in itertools.combinations(range(16), 4) if np.all(N[:, c].sum(axis=1) == 2)]
assert len(sols) == 4, len(sols)
used = sorted(j for c in sols for j in c)
assert used == list(range(16))
classes = []
for c in sols:
    pts = sorted(set(p for j in c for p in porbs[j]))
    assert len(pts) == 100
    ai = np.full(n, -1, dtype=np.int64)
    ai[pts] = 3
    assert np.all(A @ ai == 0)          # every line has exactly 2 points of A_i
    classes.append(ai)
assert np.all(sum(classes) == 0)          # sum (4*1_Ai - 1) = 4*1 - 4*1 = 0
out["singer"] = {"matrix": mat, "orbit_count_matrix_rank": int(np.linalg.matrix_rank(N)),
                 "four_2ovoid_orbit_sets": [list(map(int, c)) for c in sols],
                 "partition_verified_every_line_2_points": True}
print("Singer + four 2-ovoids", round(time.time() - t0, 2), "s", flush=True)

# ---- exact integer T = (AW+8I)(AW-56I) = -700 * Pi_6 on E_{-8}, kills E_56 and E_{-8}
T = (AW + 8 * np.eye(n, dtype=np.int64)) @ (AW - 56 * np.eye(n, dtype=np.int64))
assert np.uint64(np.abs(T).max()) < 10**9
assert np.all(T @ np.ones(n, dtype=np.int64) == 0)
out["T"] = {"formula": "(AW+8I)(AW-56I) = -700*Pi_6", "max_abs_entry": int(np.abs(T).max()),
            "T1_zero": bool(np.all(T @ np.ones(n, dtype=np.int64) == 0))}
# V0 = span(a_i) is pointwise contained in ker T?  T a_j = 0 (they are in E_{-8}).
assert all(np.all(T @ aj == 0) for aj in classes)
# y*y is class-constant for y in V0, hence in span(1,a_i) = E_56 + E_{-8}, so T(y*y)=0.
print("T built", round(time.time() - t0, 2), "s", flush=True)

# ---- modulo-p linear algebra
def rref_kernel(M, p):
    """RREF of M mod p and a basis of its right kernel (columns)."""
    M = np.array(M % p, dtype=np.int64, copy=True)
    rows, cols = M.shape
    piv = []
    r = 0
    for c in range(cols):
        nz = np.nonzero(M[r:, c])[0]
        if len(nz) == 0:
            continue
        i = int(r + nz[0])
        if i != r:
            M[[r, i], :] = M[[i, r], :]
        inv = pow(int(M[r, c]), p - 2, p)
        M[r, :] = (M[r, :] * inv) % p
        factors = M[:, c].copy()
        factors[r] = 0
        rowsnz = np.nonzero(factors)[0]
        if len(rowsnz):
            M[rowsnz, :] = (M[rowsnz, :] - factors[rowsnz, None] * M[r, :][None, :]) % p
        piv.append(c)
        r += 1
        if r == rows:
            break
    free = [c for c in range(cols) if c not in set(piv)]
    V = np.zeros((cols, len(free)), dtype=np.int64)
    for j, f in enumerate(free):
        V[f, j] = 1
        for i, pc in enumerate(piv):
            V[pc, j] = (-M[i, f]) % p
    return M, piv, V

def rank_mod(M, p):
    M = np.array(M % p, dtype=np.int64, copy=True)
    rows, cols = M.shape
    r = 0
    for c in range(cols):
        nz = np.nonzero(M[r:, c])[0]
        if len(nz) == 0:
            continue
        i = int(r + nz[0])
        if i != r:
            M[[r, i], :] = M[[i, r], :]
        inv = pow(int(M[r, c]), p - 2, p)
        M[r, :] = (M[r, :] * inv) % p
        # eliminate below only
        factors = M[r + 1:, c].copy()
        if len(factors):
            nzr = np.nonzero(factors)[0]
            if len(nzr):
                M[r + 1 + nzr, :] = (M[r + 1 + nzr, :] - factors[nzr, None] * M[r, :][None, :]) % p
        r += 1
        if r == rows:
            break
    return r

PRIMES = [1000003, 1000033, 1000037]
p = PRIMES[0]
Mr, pivA, V = rref_kernel(A, p)
assert V.shape == (400, 175) and len(pivA) == 225
assert np.all((A @ V) % p == 0)
out["A_kernel"] = {"rank": len(pivA), "nullity": V.shape[1], "prime": p,
                   "AV_zero": bool(np.all((A @ V) % p == 0))}
print("kernel basis dim", V.shape[1], "pivots", len(pivA), round(time.time() - t0, 2), "s", flush=True)

def jac_rank(b):
    """rank of T*diag(b)*V mod p, i.e. of 2*Pi_6*diag(b/4)|E_{-8} up to nonzero scalars."""
    W = (b[:, None] * V) % p
    M = (T @ W) % p
    return rank_mod(M, p)

# sanity: T has rank 224; T*diag(1)*V  = T*V = 0 because V in E_{-8}
assert np.all((T @ V) % p == 0)
ranks = {}
# 16 Boolean even points y=(1/4) sum_{i in I} a_i, grouped by m=2|I|
bool_ranks = {}
for k in range(5):
    for I in itertools.combinations(range(4), k):
        b = sum((classes[i] for i in I), np.zeros(n, dtype=np.int64))
        r = jac_rank(b)
        bool_ranks["".join(map(str, I)) if I else "empty"] = r
out["jacobian_rank_at_16_boolean_even_points"] = bool_ranks
print("Boolean ranks:", bool_ranks, round(time.time() - t0, 2), "s", flush=True)

# generic rational points of V0
rng = random.Random(20261226)
generic = {}
for it in range(8):
    t = [rng.randint(-9, 9) for _ in range(4)]
    if len(set(t)) == 1:
        t[0] += 1
    b = sum((t[i] * classes[i] for i in range(4)), np.zeros(n, dtype=np.int64))
    generic["t=" + ",".join(map(str, t))] = jac_rank(b)
out["jacobian_rank_at_generic_V0"] = generic
print("generic ranks:", generic, round(time.time() - t0, 2), "s", flush=True)

# families on lines/planes through Boolean vertices to detect rank drops
fam = {}
for s in [-2, -1, 2, 3, 5]:
    b = classes[0] + s * classes[1]
    fam[f"a1+{s}*a2"] = jac_rank(b)
for s in [-2, -1, 2, 3]:
    b = classes[0] + classes[1] + s * classes[2]
    fam[f"a1+a2+{s}*a3"] = jac_rank(b)
# one-parameter generic line: a1 + s*a2 + s^2*a3 + 2*a4
for s in [2, 3, 5, 7]:
    b = classes[0] + s * classes[1] + (s * s) * classes[2] + 2 * classes[3]
    fam[f"a1+{s}a2+{s}^2 a3+2a4"] = jac_rank(b)
out["jacobian_rank_on_special_loci_in_V0"] = fam
print("special ranks:", fam, round(time.time() - t0, 2), "s", flush=True)

# exact kernel check at a generic point: T*diag(b)*a_j = 0 exactly in integers (V0 in kernel)
bgen = classes[0] + 2 * classes[1] + 3 * classes[2] + 4 * classes[3]
ker_exact = [int(np.abs(T @ (bgen * aj)).max()) for aj in classes]
out["T_diag(y)_a_j_max_abs"] = ker_exact
print("T diag(y) a_j maxabs:", ker_exact, flush=True)

# scan small t to determine the rank-drop locus inside V0
scan = {}
for t in itertools.product(range(-1, 2), repeat=4):
    if t == (0, 0, 0, 0) or len(set(t)) == 1:
        continue
    b = sum((t[i] * classes[i] for i in range(4)), np.zeros(n, dtype=np.int64))
    r = jac_rank(b)
    scan[",".join(map(str, t))] = r
out["scan_rank_by_t"] = scan
from collections import defaultdict
by_rank = defaultdict(list)
for ts, r in scan.items():
    by_rank[r].append(ts)
out["scan_groups"] = {str(k): {"count": len(v), "examples": v[:12]} for k, v in sorted(by_rank.items())}
print("scan groups:", {k: v["count"] for k, v in out["scan_groups"].items()}, flush=True)
# test hyperplanes t_i = t_j separately
hyp = {}
for i, j in itertools.combinations(range(4), 2):
    hypr = {}
    for base in ([1, 2, 3, 4], [2, -3, 5, 7]):
        t = list(base)
        # force t_i=t_j while keeping others generic; choose common value 11
        t[i] = 11
        t[j] = 11
        b = sum((t[k] * classes[k] for k in range(4)), np.zeros(n, dtype=np.int64))
        hypr[str(t)] = jac_rank(b)
    hyp[f"t{i}=t{j}?"] = hypr
out["hyperplane_tests_ti_eq_tj"] = hyp
print("hyperplane tests:", hyp, flush=True)

# independent primes for any rank below 172 (and a few generic ones)
low = sorted(set([v for v in bool_ranks.values() if v < 172] + [v for v in fam.values() if v < 172]))
out["ranks_below_172_found"] = low
cross = {}
for pp in PRIMES[1:]:
    _, pivpp, Vpp = rref_kernel(A, pp)
    assert len(pivpp) == 225 and Vpp.shape == (400, 175)
    assert np.all((A @ Vpp) % pp == 0)
    for s in bool_ranks:
        if s == "empty":
            name, I = "empty", ()
        else:
            name, I = "I=" + s, tuple(int(ch) for ch in s)
        b = sum((classes[i] for i in I), np.zeros(n, dtype=np.int64))
        r = rank_mod((T @ ((b[:, None] * Vpp) % pp)) % pp, pp)
        cross.setdefault(name, [bool_ranks[s]]).append(r)
    for nm, t in [("generic(1,2,4,6)", (1, 2, 4, 6)), ("t=(1,2,4,2)", (1, 2, 4, 2)),
                  ("t=(11,11,3,4)[t0=t1]", (11, 11, 3, 4)), ("t=(11,2,11,4)[t0=t2]", (11, 2, 11, 4)),
                  ("t=(11,2,3,11)[t0=t3]", (11, 2, 3, 11)), ("t=(1,11,3,11)[t1=t3]", (1, 11, 3, 11))]:
        b = sum((t[i] * classes[i] for i in range(4)), np.zeros(n, dtype=np.int64))
        r = rank_mod((T @ ((b[:, None] * Vpp) % pp)) % pp, pp)
        base = jac_rank(b) if nm.startswith("generic") or "t=(" in nm else None
        lst = cross.setdefault(nm, [])
        if pp == PRIMES[1]:
            lst.append(rank_mod((T @ ((b[:, None] * V) % pp)) % pp, pp) if False else jac_rank(b))
        lst.append(r)
out["cross_prime_ranks"] = cross
print("cross-prime ranks:", cross, flush=True)

out["elapsed_sec"] = round(time.time() - t0, 2)
with open(os.path.join(os.path.dirname(__file__), "pilot_p1_result.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, indent=1, ensure_ascii=False)
print("TOTAL", out["elapsed_sec"], "s")
print(json.dumps(out, indent=1, ensure_ascii=False))
