#!/usr/bin/env python3
"""Explicit algebraic family of restricted a=42 trades (independent of solver).

Let F49=F7[w]/(w^2-3), w^2=3.  Define the F7-linear functional
    lam(x0 + x1*w) = x0 + x1,
H = ker(lam) = {t*(1,-1) : t in F7},  T = F49 \\ H (42 elements).
Direct computation gives lam(mu8) = {1,3,4,6}; hence for every c in {0,2,5}
and every u in mu8, c + lam(u) != 0.
For each s in F7* put A_s = {a in F49 : lam(a) = c*s} (a full coset of H, size 7).
Then for every u in mu8:
    {a + s*u : s in F7*, a in A_s}
  = union over s of {x : lam(x) = s*(c+lam(u))}
  = union over the six nonzero H-cosets = T.
Also a=s*u would imply c=lam(u), impossible since c not in lam(mu8); so every
(a,s) is nonsingular and the 42 graph lines form a partial spread disjoint from
R={L_t:t in T} with equal incidence (the multiset identity (R) for all 8 u).
Thus a=42 restricted S0-contained trades exist constructively.

This script also reconstructs the three c-witnesses in tracked W(3,7) geometry
and runs common.verify.  Writes analytic_family.json.
"""
from __future__ import annotations
import sys
sys.dont_write_bytecode = True
import itertools, json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
P = 7
sys.path.insert(0, str(HERE))
import certificate as C  # noqa: E402
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
import wplane  # noqa: E402
import common  # noqa: E402

ZERO, ONE, W = (0, 0), (1, 0), (0, 1)
F, FN, MU8, VALID = C.F, C.FN, C.MU8, C.VALID
lam = lambda a: (a[0] + a[1]) % P
H = [a for a in F if lam(a) == 0]
T = [t for t in F if lam(t) != 0]
lam_mu = sorted({lam(u) for u in MU8})
assert H == [(t, (-t) % P) for t in range(P)] and len(H) == 7
assert len(T) == 42 and all(t in FN for t in T) and ZERO not in T
assert lam_mu == [1, 3, 4, 6], lam_mu
C_VALUES = [c for c in range(P) if all((c + lam(u)) % P != 0 for u in MU8)]
assert C_VALUES == [0, 2, 5], C_VALUES

def Tmap(x, y): return ((2 * x[0]) % P, (6 * x[1]) % P, y[0] % P, y[1] % P)
def canon(v):
    v = [c % P for c in v]
    for c in v:
        if c:
            inv = pow(c, -1, P)
            return tuple((a * inv) % P for a in v)
    raise ValueError("zero")
def projectify(gens):
    return frozenset(canon([(s * gens[0][k] + t * gens[1][k]) % P for k in range(4)])
                     for s, t in itertools.product(range(P), repeat=2) if s or t)
def phi(a, s, x):
    return C.add(C.mul(a, x), C.mul((s, 0), C.pw(x, 7)))

geo = wplane.build(7)
pts = geo["pts"]; idx_pt = {p: i for i, p in enumerate(pts)}
lines = [tuple(sorted(L)) for L in geo["iso_lines"]]
by_idx = {tuple(sorted(L)): i for i, L in enumerate(geo["iso_lines"])}
_, clines, cthrough, _ = common.get_geom()
assert lines == clines
def li_from_gens(gens):
    return by_idx[tuple(sorted(idx_pt[p] for p in projectify(gens)))]
def a_line(a, s):
    return li_from_gens([Tmap(ONE, phi(a, s, ONE)), Tmap(W, phi(a, s, W))])
def s0_line(t):
    return li_from_gens([Tmap(ONE, C.mul(t, ONE)), Tmap(W, C.mul(t, W))])
t_param = {t: s0_line(t) for t in F}
L_inf = li_from_gens([(0, 0, 1, 0), (0, 0, 0, 1)])
S0 = set(t_param.values()) | {L_inf}
L0 = t_param[ZERO]
assert len(S0) == 50 and L0 not in [t_param[t] for t in T] and L_inf not in [t_param[t] for t in T]

m = {s: 1 for s in range(1, 7)}
R = sorted(t_param[t] for t in T)
family = []
for c in C_VALUES:
    A_s = {s: [a for a in F if lam(a) == (c * s) % P] for s in range(1, 7)}
    assert all(len(A_s[s]) == 7 for s in range(1, 7))
    pairs = [(s, a) for s in range(1, 7) for a in A_s[s]]
    # Direct, solver-independent checks.
    assert all(a in VALID[s] for s, a in pairs)
    # a=s*u => lam(a)=c*s=s*lam(u) => c=lam(u), contradicting c not in lam(mu8).
    assert all(lam(a) == (c * s) % P for s in range(1, 7) for a in A_s[s])
    per_u = []
    for u in MU8:
        vals = [C.add(a, C.mul((s, 0), u)) for s, a in pairs]
        assert len(vals) == 42 and len(set(vals)) == 42 and set(vals) == set(T)
        assert all(lam(v) == (s * (c + lam(u))) % P for s in range(1, 7) for v in
                   [C.add(a, C.mul((s, 0), u)) for a in A_s[s]])
        per_u.append({"u": list(u), "lam_u": lam(u), "c_plus_lam_u": (c + lam(u)) % P,
                      "all_42_distinct_equals_T": len(set(vals)) == 42 and set(vals) == set(T)})
    model_check = C.validate_multiset(m, [[s, [a[0], a[1]]] for s, a in pairs], [list(t) for t in T], MU8)
    assert model_check["ok"]
    A_lines = [a_line(a, s) for s, a in pairs]
    assert len(set(A_lines)) == 42
    cv = common.verify(sorted(A_lines), R, lines, cthrough)
    assert cv["ok"] and cv["equal_incidence"] and cv["partial_spread"] and cv["disjoint"]
    assert cv["incidence_hist"] == {"0": 64, "1": 336}
    rec = {
        "c": c,
        "A_s": {str(s): [[a[0], a[1]] for a in A_s[s]] for s in range(1, 7)},
        "A_line_indices": sorted(A_lines), "R_line_indices": R,
        "common_verify": cv, "model_validation": model_check, "per_u": per_u,
    }
    family.append(rec)
    print("c=", c, "A_lines", len(set(A_lines)), "R_lines", len(R),
          "common_verify.ok", cv["ok"], "incidence_hist", cv["incidence_hist"], flush=True)
assert len(set(tuple(r["A_line_indices"]) for r in family)) == 3
assert all(r["R_line_indices"] == R for r in family)
out = {
    "a": 42, "field": "F49=F7[w]/(w^2-3)", "lambda": "lam(x0+x1*w)=x0+x1",
    "H": [[t, (-t) % P] for t in range(P)], "T": [list(t) for t in T],
    "lam_mu8": lam_mu, "C_VALUES": C_VALUES,
    "proof_summary": "For c in {0,2,5}, A_s={a:lam(a)=c*s} are full ker(lam)-cosets. For every u in mu8, c+lam(u) != 0; as s runs F7*, s(c+lam(u)) runs over F7*, so {a+s*u} is the union of all six nonzero ker(lam)-cosets = T. Nonsingularity a not in s*mu8 follows because a=s*u would give c=lam(u) not in {1,3,4,6}. Hence each c gives an explicit restricted a=42 trade, independently of solvers.",
    "family_size": len(family), "all_three_distinct_A_line_sets": True,
    "family": family,
}
(HERE / "analytic_family.json").write_text(json.dumps(out, indent=1))
print("wrote analytic_family.json with", len(family), "explicit algebraic witnesses")
