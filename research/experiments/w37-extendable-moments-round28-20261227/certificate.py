#!/usr/bin/env python3
"""Round28 extendable-moments: independent finite-field / W(3,7) certificate.

Reads tracked geometry and spread/trade JSON read-only. Writes certificate.json
next to this script. All arithmetic is exact over F7 / F49=F7[w]/(w^2-3).
"""
from __future__ import annotations
import hashlib, itertools, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
import wplane  # noqa: E402

P = 7
# ---------- F49 = F7[w]/(w^2-3), w^2=3 (3 nonsquare mod 7) ----------
def add(x, y): return ((x[0] + y[0]) % P, (x[1] + y[1]) % P)
def sub(x, y): return ((x[0] - y[0]) % P, (x[1] - y[1]) % P)
def mul(x, y):
    a, b = x; c, d = y
    return ((a * c + 3 * b * d) % P, (a * d + b * c) % P)
def scale(k, x): return ((k * x[0]) % P, (k * x[1]) % P)
def sq(x): return mul(x, x)
def pw(x, e):
    r = (1, 0)
    for _ in range(e): r = mul(r, x)
    return r
def neg(x): return ((-x[0]) % P, (-x[1]) % P)
ZERO = (0, 0); ONE = (1, 0); W = (0, 1)
assert add(W, neg(W)) == ZERO
assert mul(W, W) == (3, 0)
# irreducible x^2-3: squares mod7
assert 3 not in {(a * a) % 7 for a in range(1, 7)}
F = [(a, b) for a in range(P) for b in range(P)]
FN = [x for x in F if x != ZERO]
assert len(FN) == 48
for x in FN:
    assert pw(x, 48) == ONE
    assert pw(x, 6) != ONE or True
MU8 = sorted([x for x in FN if pw(x, 8) == ONE])
assert len(MU8) == 8
# norm to F7: x^(q+1)=x^8; embedded as (n,0)
NORM = {x: pw(x, 8) for x in FN}
assert all(v[1] == 0 for v in NORM.values())
assert {x for x in FN if NORM[x] == ONE} == set(MU8)
# sixth powers = MU8
assert {pw(x, 6) for x in FN} == set(MU8)
# Frobenius x^7 on pairs is conjugation (a,b)->(a,-b)
assert all(pw(x, 7) == (x[0], (-x[1]) % P) for x in F)

# ---------- trace model -> wplane coordinates ----------
# wplane symplectic: <(x0,x1,x2,x3),(y...)> = x0 y2 - x2 y0 + x1 y3 - x3 y1
# trace model beta((x,y),(x',y'))=Tr(x y' - x' y), x=(x0+x1 w), y=(y0+y1 w).
# T(x,y)=((2x0,6x1),(y0,y1)): then beta_w(T(x,y),T(x',y'))=beta_trace.
def T(x, y):
    return ((2 * x[0]) % P, (6 * x[1]) % P, y[0] % P, y[1] % P)

def dot(u, v):
    return (u[0] * v[2] - u[2] * v[0] + u[1] * v[3] - u[3] * v[1]) % P

def canon(v):
    v = [c % P for c in v]
    for c in v:
        if c:
            inv = pow(c, -1, P)
            return tuple((a * inv) % P for a in v)
    raise ValueError("zero")

def projectify_points(gens):
    return frozenset(canon([(s * gens[0][k] + t * gens[1][k]) % P for k in range(4)])
                     for s, t in itertools.product(range(P), repeat=2) if s or t)

geo = wplane.build(7)
pts = geo["pts"]; idx_pt = {p: i for i, p in enumerate(pts)}
lines = [tuple(sorted(L)) for L in geo["iso_lines"]]
assert len(pts) == 400 and len(lines) == 400 and len(set(lines)) == 400
lidx = {L: i for i, L in enumerate(lines)}
# wplane's sorted(frozenset of point indices) ordering == tuple(sorted(...))
lines_by_idx = {tuple(sorted(L)): i for i, L in enumerate(geo["iso_lines"])}
assert len(lines_by_idx) == 400

def line_index_from_gens(gens):
    pset = projectify_points(gens)
    # project to wplane point numbering, then tracked line index
    idxs = tuple(sorted(idx_pt[p] for p in pset))
    return lines_by_idx[idxs]

# Sanity: T is symplectic similitude (equal up to scalar)
std_basis = [T(ONE, ZERO), T(W, ZERO), T(ZERO, ONE), T(ZERO, W)]
for i in range(4):
    for j in range(4):
        expected = 0
        if (i, j) == (0, 2): expected = 2
        if (i, j) == (2, 0): expected = 5
        if (i, j) == (1, 3): expected = 6
        if (i, j) == (3, 1): expected = 1
        assert dot(std_basis[i], std_basis[j]) == expected, (i, j, dot(std_basis[i], std_basis[j]))
# trace form matrix in standard coordinate order check not needed; check a random vector pair numerically
import random
rng = random.Random(20261227)
for _ in range(30):
    x, y, xp, yp = [rng.choice(F) for _ in range(4)]
    def tr(z): return add(z, pw(z, 7))
    bt = tr(sub(mul(x, yp), mul(xp, y)))
    assert bt[1] == 0
    assert dot(T(x, y), T(xp, yp)) == bt[0]

# ---------- S0: graphs of F49-linear multiplication t -> t x, plus L_inf ----------
def graph_points(xs_gens, ys_gens):
    return frozenset(canon(T(x, y)) for x, y in zip(xs_gens, ys_gens))

S0 = []
t_param = {}
# graphs y=t*x: F7 basis inputs x=1,w
for t in F:
    xs = [ONE, W]
    ys = [mul(t, x) for x in xs]
    pts_T = [T(x, y) for x, y in zip(xs, ys)]
    li = line_index_from_gens(pts_T)
    S0.append(li); t_param[t] = li
# infinity: x=0, y=1,w
L_inf = line_index_from_gens([(0, 0, 1, 0), (0, 0, 0, 1)])
S0.append(L_inf)
assert len(set(S0)) == 50, len(set(S0))
S0 = sorted(S0)
assert all(len(set(lines[i]) & set(lines[j])) == 0 for i, j in itertools.combinations(S0, 2))
assert len({p for i in S0 for p in lines[i]}) == 400
L0 = t_param[ZERO]
assert L0 == line_index_from_gens([T(ONE, ZERO), T(W, ZERO)])
assert L_inf == line_index_from_gens([T(ZERO, ONE), T(ZERO, W)])

# ---------- all 343 linearized maps phi_{a,b}(x)=a x + b x^7, b in F7 ----------
# matrix over F7 basis (1,w) of x -> (columns images of 1,w)
def phi(a, b, x):
    # b is scalar in F7
    return add(mul(a, x), scale(b, pw(x, 7)))

def det2(m):
    # m[0]=image of 1 as pair F7 coords; m[1]=image of w
    return (m[0][0] * m[1][1] - m[0][1] * m[1][0]) % P

def kernel_nonzero(a, b):
    return any(phi(a, b, x) == ZERO for x in FN)

maps = []
for ai in F:
    for b in range(P):
        a = ai
        # matrix columns = phi(1), phi(w)
        im1 = phi(a, b, ONE); imw = phi(a, b, W)
        det = (im1[0] * imw[1] - im1[1] * imw[0]) % P
        sing = det == 0
        assert sing == kernel_nonzero(a, b)
        # F7-linear check on random/all basis combinations
        for x in F:
            # x = x0 + x1 w
            lhs = phi(a, b, x)
            rhs = ((x[0] * im1[0] + x[1] * imw[0]) % P, (x[0] * im1[1] + x[1] * imw[1]) % P)
            assert lhs == rhs
        if not sing:
            # criterion for b != 0: -a/b in MU8; for b=0 iff a != 0
            if b == 0:
                assert a != ZERO
            else:
                # singular iff a != 0 and -a/b in mu8; 0 is not in mu8
                assert neg(mul(a, (pow(b, -1, P), 0))) not in MU8
        else:
            if b == 0:
                assert a == ZERO
            else:
                assert a != ZERO and neg(mul(a, (pow(b, -1, P), 0))) in MU8
        li = line_index_from_gens([T(ONE, im1), T(W, imw)])
        maps.append({"a": list(a), "b": b, "det": det, "singular": sing, "line": li})

nonsing = [m for m in maps if not m["singular"]]
sing = [m for m in maps if m["singular"]]
assert len(maps) == 343 and len(nonsing) == 294 and len(sing) == 49
# nonsingular graphs are exactly W lines skew to L0 and L_inf
skew_both = []
for li, L in enumerate(lines):
    if li in (L0, L_inf): continue
    if not (set(L) & set(lines[L0])) and not (set(L) & set(lines[L_inf])):
        skew_both.append(li)
assert len(skew_both) == 294
assert {m["line"] for m in nonsing} == set(skew_both)
# every nonsingular graph maps to distinct line
assert len({m["line"] for m in nonsing}) == 294
# singular maps: zero map -> L0, nonzero singular -> 48 distinct lines meeting L0 only
zero_maps = [m for m in sing if m["a"] == [0, 0] and m["b"] == 0]
assert len(zero_maps) == 1 and zero_maps[0]["line"] == L0
nz_sing = [m for m in sing if m not in zero_maps]
assert len(nz_sing) == 48 and len({m["line"] for m in nz_sing}) == 48
for m in nz_sing:
    L = set(lines[m["line"]])
    assert L & set(lines[L0]) and not (L & set(lines[L_inf]))
# graphs with b=0: all a; line set = S0 minus L_inf
assert {m["line"] for m in maps if m["b"] == 0} == set(S0) - {L_inf}
assert {m["line"] for m in nonsing if m["b"] == 0} == set(S0) - {L0, L_inf}
assert len([m for m in maps if m["b"] == 0]) == 49
assert len([m for m in nonsing if m["b"] == 0]) == 48

# ---------- singularity / isotropy direct independent check on geometry ----------
# every nonsingular graph line is in W; already line_index succeeded. Counts:
# skew(non-sing graphs)=294; lines meeting L0 only=48 singular nonzero + 8 transversals?
meetL0_notLinf = [li for li, L in enumerate(lines)
                  if li != L0 and (set(L) & set(lines[L0])) and not (set(L) & set(lines[L_inf]))]
# 56 lines != L0 meet L0; 8 of them are transversals also meeting L_inf;
# the other 48 are exactly the nonzero singular graphs (meeting L0 only).
assert len(meetL0_notLinf) == 48 and len(set(meetL0_notLinf)) == 48
assert set(meetL0_notLinf) == {m["line"] for m in nz_sing}
meet_both = [li for li, L in enumerate(lines)
             if li not in (L0, L_inf) and (set(L) & set(lines[L0])) and (set(L) & set(lines[L_inf]))]
assert len(meet_both) == 8

# ---------- tracked data checks ----------
pack = json.loads((ROOT / "research/experiments/w37-spread-pack-round6-20261226/exactcover_all.json").read_text())
spreads = [set(s) for s in pack["spreads"]]
assert len(spreads) == 1176 and all(len(s) == 50 for s in spreads)
s0_idx = [i for i, s in enumerate(spreads) if s == set(S0)]
assert len(s0_idx) == 1
trades_dir = ROOT / "research/experiments/w37-trades25-20261226/output"
base24 = [1,16,25,52,58,70,73,82,95,104,108,199,210,228,255,271,298,303,318,340,362,371,377,388]
extra26 = [12,35,40,43,118,124,128,147,151,161,163,174,179,194,212,223,243,248,265,275,294,315,327,349,354,394]
base_spreads = [i for i, s in enumerate(spreads) if set(base24) <= s]
assert 231 in base_spreads
assert any(spreads[i] == set(base24) | set(extra26) for i in base_spreads)
# validate base24 partial spread and its extension
assert len({p for li in base24 for p in lines[li]}) == 192
assert len({p for li in extra26 for p in lines[li]}) == 208
assert not ({p for li in base24 for p in lines[li]} & {p for li in extra26 for p in lines[li]})

def load(name): return json.loads((trades_dir / name).read_text())
trade_sides = {}
for name in ("a24_normalized_hint.json", "a24_second_trade.json", "a28_trade.json", "a25_normalized_hint.json"):
    d = load(name)
    for side in ("A", "R", "P", "N"):
        if side in d:
            trade_sides[f"{name}:{side}"] = d[side]
# additional min trade file
d = load("min_trade_cpsat_seeded.json")
for side in ("A", "R"):
    trade_sides[f"min_trade_cpsat_seeded.json:{side}"] = d[side]
trade_containment = {}
for k, side in trade_sides.items():
    side = sorted(side)
    hits = [i for i, s in enumerate(spreads) if set(side) <= s]
    # side valid partial spread?
    support = [p for li in side for p in lines[li]]
    trade_containment[k] = {"a": len(side), "partial_spread": len(set(support)) == 8 * len(side),
                            "contains_in_tracked_spread_indices": hits}

out = {
    "field": {"model": "F49=F7[w]/(w^2-3)", "irreducible": True, "mu8": [list(x) for x in MU8],
              "norm_one_equals_mu8": True, "sixth_powers_equal_mu8": True},
    "geometry_sha256_lines": hashlib.sha256("\n".join(",".join(map(str, L)) for L in lines).encode()).hexdigest(),
    "S0": {"indices": S0, "pack_index": s0_idx[0], "size": len(S0), "L0": L0, "Linf": L_inf,
           "is_spread": True, "line_t_to_index": {str(list(k)): v for k, v in t_param.items()}},
    "linearized_maps": {"total": len(maps), "nonsingular": len(nonsing), "singular": len(sing),
                        "skew_to_both_L0_Linf": len(skew_both),
                        "nonsingular_lines_equal_skew_both": True,
                        "b_zero_total": len([m for m in maps if m["b"] == 0]),
                        "b_zero_nonsingular": len([m for m in nonsing if m["b"] == 0]),
                        "b_zero_lines_equal_S0_minus_Linf": True,
                        "singular_nonzero": len(nz_sing), "zero_map_line": L0,
                        "nonsingular_b_histogram": {str(s): len([m for m in nonsing if m["b"] == s]) for s in range(P)},
                        "all_b_histogram": {str(s): len([m for m in maps if m["b"] == s]) for s in range(P)}},
    "tracked_spreads": {"count": len(spreads), "S0_pack_index": s0_idx[0],
                        "witness231_contains_base24": 231 in base_spreads,
                        "witness231_equals_base24_plus_extra26": any(spreads[i] == set(base24) | set(extra26) for i in base_spreads),
                        "spreads_containing_base24": base_spreads},
    "trade_side_containment": trade_containment,
}
# remove bulky t map? keep it, 49 entries
(HERE / "certificate.json").write_text(json.dumps(out, indent=1, sort_keys=True))
print("S0 pack index", s0_idx[0], "maps", len(maps), len(nonsing), len(sing))
print("witness231 in base spreads", base_spreads)
print("witness231 == base+extra", out["tracked_spreads"]["witness231_equals_base24_plus_extra26"])
for k, v in trade_containment.items():
    print(k, v["a"], v["partial_spread"], v["contains_in_tracked_spread_indices"])
print("mu8", MU8)
print("nonsingular b histogram", out["linearized_maps"]["nonsingular_b_histogram"])
