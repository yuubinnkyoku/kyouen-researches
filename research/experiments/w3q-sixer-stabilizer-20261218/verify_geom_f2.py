"""Independent verification of the F_2-rational geometry claims in
output/q2_geometric_fingerprints.json (round 3, K2952).

This script does NOT import q2_geometric_fingerprints.py, census.py or any
other project module: PG(3,2), F_4, F_8 arithmetic, the cubic form evaluation,
its gradient, the line tests and the plane-section factorisation are all
re-implemented here from scratch.  Inputs (all in output/):
  f2_isomorphism_classes.json  -- 36 orbits: rep (20-bit form), class, aut_order
  q2_geometric_fingerprints.json -- claims to compare against
  field_spectrum.json          -- class -> (order, trace, cycle_type_27)
  tritangent_fixed_counts.json -- class -> fixed_planes / fixed_sixers
  sixer_fixed_counts.json      -- cross-check of fixed_sixers
Output: output/verify_geom_f2.json  (and nothing else).

Conventions / representation
----------------------------
* A point of PG(3,2) is a nonzero 4-bit integer p = x0 + 2 x1 + 4 x2 + 8 x3
  (bit k = coefficient of x_k).  A linear form is a 4-bit integer g with
  g.x = sum g_k x_k mod 2; the plane g^perp = {q : g.q = 0} has 7 points.
* The coefficient order of the 20-bit form is the documented census.MONO
  order: (a,b,c,d) with a+b+c+d=3, a outer, b, ..., i.e.
  x3^3, x2 x3^2, ..., x0^3.  We regenerate that order from the rule and
  check it against the rep_coefficients of f2_isomorphism_classes.json.
* F_4 = F_2[w]/(w^2+w+1) with elements 0,1,w,w+1 = 0,1,2,3 (addition is XOR);
  F_8 = F_2[a]/(a^3+a+1), elements 0..7 (addition is XOR).  F_4 and F_8
  are NOT nested; they are used separately.
* An F_2-line is a point of X iff the homogeneous binary cubic F|_line
  vanishes identically; testing its 5 F_4-points is equivalent to that.
  The 3 F_2-points are NOT enough: a nonzero binary cubic can be
  c * s t (s+t) (after a choice of coordinates), which vanishes at all 3
  F_2-points but not at the F_4-points [1:w], [1:w+1].  Empirically the
  3-point test overcounts rational lines on 30 of the 36 orbits (see
  q2_trap in the output).
* T_P X = {q : sum_k q_k d_k F(P) = 0}: in char 2 and for degree 3,
  sum_k x_k d_k F(x) = 3 F(x) = F(x), so the gradient form vanishes at P
  when P in X.  Verified here directly, also via F_4 finite differences
  and via the plane-section multiplicity criterion.
* A split tritangent is an F_2-plane H = union of 3 F_2-rational lines;
  stars are 3 concurrent rational lines (centre = Eckardt point), the
  others are triangles.  All 29 split planes have exactly 3 rational lines;
  no plane has exactly 2 rational lines.
* Direct tritangent count (independent of the W(E6) class function): for
  each of the 15 F_2-planes H, factor the plane cubic F|_H into line
  components by enumerating lines of PG(2,4) (21) and PG(2,8) (73).  Every
  line component of a cubic over F_2 is defined over F_8 or F_4 (Frobenius
  orbits on <=3 components have size 1, 2 or 3), so #components =
  r4 + r8 - r2.  H is tritangent iff #components == 3.  This reproduces the
  class-function values of n_tritangents_total for all 36 reps (81
  tritangent planes in total: 29 split + 52 nonsplit).
* Eckardt convention: exactly as in q2_geometric_fingerprints.py, an
  "Eckardt point" is a rational point with 3 F_2-RATIONAL lines through it
  (equivalently a split-star centre, tangent type (3,7)).  We verify this
  equivalence pointwise.  See definition_notes for the geometric-over-Fbar
  caveat (there are 33 further rational points that are centres of 3
  geometric lines, with only 0 or 1 rational line through them).
* Also independent: enumerate ALL 357 lines of PG(3,4) via its 85 points and
  point pairs; count those contained in X(F_4).  #F_2-rational ones equals
  n_lines and equals the number of 1-cycles of Frobenius on the 27 lines;
  #F_4-rational lines equals the number of lines fixed by Frobenius^2
  (= sum of cycle lengths 1 and 2 of the 27-line cycle type).

Run from this directory:  uv run --locked python verify_geom_f2.py
"""
import json
import os
import sys
import time
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")

# ---------------------------------------------------------------------------
# 1. cubic forms over F_2, PG(3,2)
# ---------------------------------------------------------------------------
PTS = list(range(1, 16))  # nonzero vectors of F_2^4 (bit k = x_k)

MONO = [(a, b, c, d) for a in range(4) for b in range(4)
        for c in range(4) for d in range(4) if a + b + c + d == 3]
assert len(MONO) == 20 and MONO[0] == (0, 0, 0, 3) and MONO[-1] == (3, 0, 0, 0)
SUPPORT = [sum((1 << i) for i, e in enumerate(m) if e) for m in MONO]


def par(x):
    return x.bit_count() & 1


EVAL_MASK = [0] * 16  # bitset of monomials i with m_i(p) = 1
for p in range(16):
    m = 0
    for i, s in enumerate(SUPPORT):
        if s & ~p == 0:
            m |= 1 << i
    EVAL_MASK[p] = m


def F2_val(c, p):
    """F_c(p) over F_2 for the 20-bit form c and the bit point p."""
    return par(c & EVAL_MASK[p])


DERIV_MASK = [[0] * 16 for _ in range(4)]  # mask over monomials of dF/dx_i
for i in range(4):
    terms = []
    for idx, e in enumerate(MONO):
        if e[i] & 1:
            supp = 0
            for k in range(4):
                if e[k] - (1 if k == i else 0):
                    supp |= 1 << k
            terms.append((idx, supp))
    for p in range(16):
        m = 0
        for idx, supp in terms:
            if supp & ~p == 0:
                m |= 1 << idx
        DERIV_MASK[i][p] = m


def grad_bits(c, p):
    """(dF/dx0, ..., dF/dx3)(p) as a 4-bit vector (bit i = dF/dxi)."""
    g = 0
    for i in range(4):
        if par(c & DERIV_MASK[i][p]):
            g |= 1 << i
    return g


def xyzw(p):
    return [(p >> k) & 1 for k in range(4)]


# 35 lines of PG(3,2), each stored as a 15-bit point mask
_lines = {}
for i, u in enumerate(PTS):
    for v in PTS[i + 1:]:
        w = u ^ v
        mask = (1 << (u - 1)) | (1 << (v - 1)) | (1 << (w - 1))
        _lines[mask] = tuple(sorted((u, v, w)))
LINE_MASKS = sorted(_lines)
assert len(LINE_MASKS) == 35 and len(set(_lines.values())) == 35

PLANE_MASK = {}
for g in range(1, 16):
    mask = 0
    for p in PTS:
        if par(g & p) == 0:
            mask |= 1 << (p - 1)
    PLANE_MASK[g] = mask
assert len(set(PLANE_MASK.values())) == 15
assert all(m.bit_count() == 7 for m in PLANE_MASK.values())
NORMAL_OF_MASK = {m: g for g, m in PLANE_MASK.items()}

# structural sanity of PG(3,2)
assert sum(1 for lm in LINE_MASKS if (PLANE_MASK[1] & lm) == lm) == 7
assert sum(1 for g in range(1, 16) if PLANE_MASK[g] & 1) == 7  # 7 planes through point 1
assert sum(1 for lm in LINE_MASKS if lm & 1) == 7  # 7 lines through point 1

# ---------------------------------------------------------------------------
# 2. F_4 and F_8 arithmetic + evaluation of F over them
# ---------------------------------------------------------------------------
MUL4 = [[0] * 4 for _ in range(4)]
for a in range(4):
    for b in range(4):
        a1, a0 = (a >> 1) & 1, a & 1
        b1, b0 = (b >> 1) & 1, b & 1
        c0 = (a1 & b1) ^ (a0 & b0)
        c1 = (a1 & b1) ^ (a1 & b0) ^ (a0 & b1)
        MUL4[a][b] = (c1 << 1) | c0
INV4 = {1: 1, 2: 3, 3: 2}
assert MUL4[2][2] == 3 and MUL4[2][3] == 1 and MUL4[3][3] == 2
POW4 = [[1] * 4 for _ in range(4)]
for a in range(4):
    for e in range(1, 4):
        POW4[a][e] = MUL4[POW4[a][e - 1]][a]


def Fq_val(c, pt, MUL, POW, q):
    s = 0
    for i, e in enumerate(MONO):
        if (c >> i) & 1:
            v = 1
            for k in range(4):
                v = MUL[v][POW[pt[k]][e[k]]]
            s ^= v
    return s


def F4_val(c, pt):
    return Fq_val(c, pt, MUL4, POW4, 4)


MUL8 = [[0] * 8 for _ in range(8)]
for a in range(8):
    for b in range(8):
        r = 0
        for i in range(3):
            if (a >> i) & 1:
                r ^= b << i
        for k in (4, 3):
            if (r >> k) & 1:
                r ^= (1 << k) | (1 << (k - 2)) | (1 << (k - 3))
        MUL8[a][b] = r
INV8 = {a: b for a in range(1, 8) for b in range(1, 8) if MUL8[a][b] == 1}
assert len(INV8) == 7
POW8 = [[1] * 8 for _ in range(8)]
for a in range(8):
    for e in range(1, 8):
        POW8[a][e] = MUL8[POW8[a][e - 1]][a]


def F8_val(c, pt):
    return Fq_val(c, pt, MUL8, POW8, 8)


def to_f4_point(p):
    return tuple((p >> k) & 1 for k in range(4))


def f4_combo(u, v, s, t):
    """s*u + t*v in F_4^4 for F_2 bit points u,v and s,t in F_4."""
    return tuple(MUL4[s][(u >> k) & 1] ^ MUL4[t][(v >> k) & 1] for k in range(4))


def point_f4_sum(p, v, t):
    """p + t*v in F_4^4 (p,v F_2 bit vectors)."""
    return tuple(((p >> k) & 1) ^ MUL4[t][(v >> k) & 1] for k in range(4))


def line_on_surface_f4(c, triple):
    """An F_2-line is on X iff F|_line == 0, tested on the 5 F_4-points."""
    u, v = triple[0], triple[1]
    for s, t in ((1, 0), (0, 1), (1, 1), (1, 2), (1, 3)):
        if F4_val(c, f4_combo(u, v, s, t)) != 0:
            return False
    return True


def line_on_surface_naive(c, triple):
    """WRONG test: only the 3 F_2-points (kept to quantify the q=2 trap)."""
    return all(F2_val(c, p) == 0 for p in triple)


def grad_via_f4(c, p):
    """Gradient at a rational point P via F_4 finite differences:
    dF/dx_i(P) = sum_{t in F_4} t^2 F(P + t e_i)."""
    pp = to_f4_point(p)
    g = 0
    for i in range(4):
        acc = 0
        for t in (1, 2, 3):
            pt = list(pp)
            pt[i] ^= t
            acc ^= MUL4[MUL4[t][t]][F4_val(c, tuple(pt))]
        if acc:
            g |= 1 << i
    return g


def tangent_plane_via_section(c, xpts):
    """For each P in xpts, find the planes H through P for which the plane
    cubic H cap X is singular at P (multiplicity >= 2).  The coefficient of
    y1 in G(1,y1,y2) is sum_{t in F_4*} F(P+t v)/t for a basis (P,v,w) of H.
    Returns {P: [normal h, ...]} (should be exactly one: ker(grad(P)))."""
    out = {}
    for p in xpts:
        hits = []
        for h in range(1, 16):
            if par(h & p):
                continue
            Hmask = PLANE_MASK[h]
            others = [q for q in PTS if ((Hmask >> (q - 1)) & 1) and q != p]
            v = others[0]
            w = next(q for q in others if q not in (p, v, p ^ v))
            b = cc = 0
            for t in (1, 2, 3):
                inv = INV4[t]
                b ^= MUL4[inv][F4_val(c, point_f4_sum(p, v, t))]
                cc ^= MUL4[inv][F4_val(c, point_f4_sum(p, w, t))]
            if b == 0 and cc == 0:
                hits.append(h)
        out[p] = hits
    return out


# ---------------------------------------------------------------------------
# 3. plane analysis: 3-line factorisation over F_4 / F_8
# ---------------------------------------------------------------------------
def plane_basis(g):
    pts = [p for p in PTS if par(g & p) == 0]
    p0 = pts[0]
    p1 = pts[1]
    p2 = next(p for p in pts if p not in (p0, p1, p0 ^ p1))
    assert len({p0, p1, p2, p0 ^ p1, p0 ^ p2, p1 ^ p2, p0 ^ p1 ^ p2}) == 7
    return [p0, p1, p2]


def coords_to_plane(y, basis):
    """y in F_q^3 -> point of H(F_q) inside F_q^4, for q = 4 or 8.
    (Only uses addition of F_q elements, which is XOR in both encodings.)"""
    out = []
    for k in range(4):
        v = 0
        for j in range(3):
            if (basis[j] >> k) & 1:
                v ^= y[j]
        out.append(v)
    return tuple(out)


def _lines_pg2(q, MUL, INV):
    """All q^2+q+1 lines of PG(2,q) as (u,v): kernel basis of a normalised
    nonzero dual vector m; returns [(m, u, v)]."""
    out = []
    for m0 in range(q):
        for m1 in range(q):
            for m2 in range(q):
                if (m0, m1, m2) == (0, 0, 0):
                    continue
                # normalise: first nonzero = 1
                first = m0 or m1 or m2
                if first != 1:
                    continue
                if m0 == 1:
                    u, v = (m1, 1, 0), (m2, 0, 1)
                elif m1 == 1:
                    u, v = (1, 0, 0), (0, m2, 1)
                else:
                    u, v = (1, 0, 0), (0, 1, 0)
                out.append(((m0, m1, m2), u, v))
    assert len(out) == q * q + q + 1
    return out


LINES4 = _lines_pg2(4, MUL4, INV4)   # 21 lines of PG(2,4)
LINES8 = _lines_pg2(8, MUL8, INV8)   # 73 lines of PG(2,8)


def _line_eq4(u, v):
    m = (MUL4[u[1]][v[2]] ^ MUL4[u[2]][v[1]],
         MUL4[u[2]][v[0]] ^ MUL4[u[0]][v[2]],
         MUL4[u[0]][v[1]] ^ MUL4[u[1]][v[0]])
    for x in m:
        if x != 0:
            inv = INV4[x]
            return tuple(MUL4[inv][y] for y in m)
    raise ValueError


def _line_eq8(u, v):
    m = (MUL8[u[1]][v[2]] ^ MUL8[u[2]][v[1]],
         MUL8[u[2]][v[0]] ^ MUL8[u[0]][v[2]],
         MUL8[u[0]][v[1]] ^ MUL8[u[1]][v[0]])
    for x in m:
        if x != 0:
            inv = INV8[x]
            return tuple(MUL8[inv][y] for y in m)
    raise ValueError


def _pg2_pts(q):
    out = []
    for y0 in range(q):
        for y1 in range(q):
            for y2 in range(q):
                if (y0, y1, y2) == (0, 0, 0):
                    continue
                for x in (y0, y1, y2):
                    if x != 0:
                        if x == 1:
                            out.append((y0, y1, y2))
                        break
    return out


PTS4 = _pg2_pts(4)  # 21 points of PG(2,4)
PTS8 = _pg2_pts(8)  # 73 points of PG(2,8)


def _dot(m, y, MUL):
    return MUL[m[0]][y[0]] ^ MUL[m[1]][y[1]] ^ MUL[m[2]][y[2]]


def _test_line4(c, basis, u, v):
    for t in range(4):
        y = tuple(u[j] ^ MUL4[t][v[j]] for j in range(3))
        if F4_val(c, coords_to_plane(y, basis)) != 0:
            return False
    y = tuple(v)
    return F4_val(c, coords_to_plane(y, basis)) == 0


def _test_line8(c, basis, u, v):
    for t in range(8):
        y = tuple(u[j] ^ MUL8[t][v[j]] for j in range(3))
        if F8_val(c, coords_to_plane(y, basis)) != 0:
            return False
    y = tuple(v)
    return F8_val(c, coords_to_plane(y, basis)) == 0


def _coords_to_bit(y, basis):
    """F_2-valued y (all entries 0/1) -> point bit int."""
    p = coords_to_plane(y, basis)
    if not all(x in (0, 1) for x in p):
        return None
    return sum(1 << k for k in range(4) if p[k])


def analyse_plane(c, g, rline_set, xmask):
    """Full classification of the F_2-plane H = g^perp.

    Returns dict with: n_rational_lines, n_rational_points, r2, r4, r8,
    components, kind, centre (bit point or None), vertices (list of bit
    points, rational only), and raw (r4/r8 equations when comps == 3).
    """
    H = PLANE_MASK[g]
    basis = plane_basis(g)
    rat_lines = [lm for lm in LINE_MASKS if lm in rline_set and (lm & ~H) == 0]
    n_lines = len(rat_lines)
    n_pts = (xmask & H).bit_count()

    r2 = len(rat_lines)
    eq4 = []
    for m, u, v in LINES4:
        if _test_line4(c, basis, u, v):
            eq4.append(_line_eq4(u, v))
    r4 = len(eq4)
    eq8 = []
    for m, u, v in LINES8:
        if _test_line8(c, basis, u, v):
            eq8.append(_line_eq8(u, v))
    r8 = len(eq8)
    n2 = sum(1 for m in eq4 if all(x in (0, 1) for x in m))
    assert n2 == r2, (c, g, n2, r2)
    comps = r4 + r8 - r2

    info = {"normal": g, "n_rational_lines": n_lines, "n_rational_points": n_pts,
            "r2": r2, "r4": r4, "r8": r8, "components": comps,
            "kind": None, "centre": None, "vertices": []}

    if comps == 3:
        if n2 == 3:
            # split: 3 rational lines; star iff concurrent
            psets = [set(_lines[lm]) for lm in rat_lines]
            assert len(psets) == 3
            common = psets[0] & psets[1] & psets[2]
            if common:
                assert len(common) == 1
                ctr = next(iter(common))
                info.update(kind="split_star", centre=ctr)
                assert n_pts == 7 and len(set().union(*psets)) == 7
            else:
                vs = set()
                for i in range(3):
                    for j in range(i + 1, 3):
                        vs |= psets[i] & psets[j]
                assert len(vs) == 3 and n_pts == 6
                assert len(set().union(*psets)) == 6
                info.update(kind="split_triangle", vertices=sorted(vs))
        elif n2 == 1:
            assert r4 == 3 and r8 == 1
            eqs, pts, MUL = eq4, PTS4, MUL4
            common = [y for y in pts if all(_dot(m, y, MUL) == 0 for m in eqs)]
            if common:
                assert len(common) == 1
                yc = common[0]
                ctr = _coords_to_bit(yc, basis)
                assert ctr is not None
                info.update(kind="nonsplit_star_F4_rational_centre", centre=ctr)
                assert n_pts == 3
            else:
                sing = [y for y in pts
                        if sum(_dot(m, y, MUL) == 0 for m in eqs) >= 2]
                assert len(sing) == 3
                rat = [y for y in sing if all(x in (0, 1) for x in y)]
                assert len(rat) == 1
                vtx = _coords_to_bit(rat[0], basis)
                assert vtx is not None
                info.update(kind="nonsplit_triangle_F4_1_rational_vertex",
                            vertices=[vtx])
                assert n_pts == 4
        elif n2 == 0:
            assert r4 == 0 and r8 == 3
            eqs, pts, MUL = eq8, PTS8, MUL8
            common = [y for y in pts if all(_dot(m, y, MUL) == 0 for m in eqs)]
            if common:
                assert len(common) == 1
                yc = common[0]
                ctr = _coords_to_bit(yc, basis)
                assert ctr is not None
                info.update(kind="nonsplit_star_F8_rational_centre", centre=ctr)
                assert n_pts == 1
            else:
                sing = [y for y in pts
                        if sum(_dot(m, y, MUL) == 0 for m in eqs) >= 2]
                assert len(sing) == 3
                rat = [y for y in sing if all(x in (0, 1) for x in y)]
                assert len(rat) == 0
                info.update(kind="nonsplit_triangle_F8_0_rational_vertices")
                assert n_pts == 0
        else:
            raise AssertionError(("unexpected n2", c, g, n2, r4, r8))
    elif comps == 1:
        info["kind"] = "one_line_component"
    elif comps == 0:
        info["kind"] = "zero_line_components"
    else:
        raise AssertionError(("components not in {0,1,3}", c, g, comps, r2, r4, r8))
    return info


# ---------------------------------------------------------------------------
# 4. PG(3,4) all-line enumeration (independent route for the line counts)
# ---------------------------------------------------------------------------
def _norm4(v):
    for x in v:
        if x != 0:
            inv = INV4[x]
            return tuple(MUL4[inv][y] for y in v)
    raise ValueError("zero")


def _pg34_points():
    pts = []
    for b in range(4):
        for c in range(4):
            for d in range(4):
                pts.append((1, b, c, d))
    for c in range(4):
        for d in range(4):
            pts.append((0, 1, c, d))
    for d in range(4):
        pts.append((0, 0, 1, d))
    pts.append((0, 0, 0, 1))
    return pts


PTS34 = _pg34_points()
assert len(PTS34) == 85
_PG34_LINES = {}
for i in range(85):
    u = PTS34[i]
    for j in range(i + 1, 85):
        v = PTS34[j]
        s = {u, v}
        for t in (1, 2, 3):
            s.add(_norm4(tuple(u[k] ^ MUL4[t][v[k]] for k in range(4))))
        assert len(s) == 5
        _PG34_LINES[frozenset(s)] = None
LINES34 = list(_PG34_LINES)
assert len(LINES34) == 357


# ---------------------------------------------------------------------------
# 5. main
# ---------------------------------------------------------------------------
DETAIL_REPS = [66880, 66881, 70192, 66912, 68121]


def main():
    t0 = time.time()
    with open(os.path.join(OUT, "f2_isomorphism_classes.json"), encoding="utf-8") as fh:
        iso = json.load(fh)
    with open(os.path.join(OUT, "q2_geometric_fingerprints.json"), encoding="utf-8") as fh:
        q2 = json.load(fh)
    with open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8") as fh:
        fs = json.load(fh)
    with open(os.path.join(OUT, "tritangent_fixed_counts.json"), encoding="utf-8") as fh:
        tri = json.load(fh)
    with open(os.path.join(OUT, "sixer_fixed_counts.json"), encoding="utf-8") as fh:
        six = json.load(fh)

    orbits = iso["orbits"]
    assert len(orbits) == 36 and len({o["rep"] for o in orbits}) == 36
    q2rows = {r["rep"]: r for r in q2["rows"]}
    assert set(q2rows) == {o["rep"] for o in orbits}

    # --- input encoding checks ---
    for o in orbits:
        bits = [(o["rep"] >> i) & 1 for i in range(20)]
        assert bits == o["rep_coefficients"], o["rep"]
        assert o["size"] * o["aut_order"] == 20160

    pc = {r["short_label"]: r for r in fs["per_class"]}
    tri_by_key = {}
    for r in tri["rows"]:
        k = (r["order"], r["trace"], tuple(sorted(r["cycle_type"], reverse=True)))
        tri_by_key[k] = r
    six_by_key = {}
    for r in six["rows"]:
        k = (r["order"], r["trace"], tuple(sorted(r["cycle_type"], reverse=True)))
        six_by_key[k] = r
    assert len(tri_by_key) == 25 and set(tri_by_key) == set(six_by_key)

    class_map = {}
    for cl in sorted({o["class"] for o in orbits}, key=lambda s: int(s[1:])):
        rec = pc[cl]
        key = (rec["order"], rec["trace"], tuple(sorted(rec["cycle_type_27"], reverse=True)))
        assert key in tri_by_key
        tr = tri_by_key[key]
        sr = six_by_key[key]
        # sixer fixed count: unique value in fixed_hist
        assert len(sr["fixed_hist"]) == 1
        sixval = int(next(iter(sr["fixed_hist"])))
        assert sixval == tr["fixed_sixers"]
        assert sr["with_fixed_sixer"] == (sr["n"] if sixval > 0 else 0)
        ic = next(q for q in iso["per_class"] if q["class"] == cl)
        assert (ic["order"], ic["trace"]) == (rec["order"], rec["trace"])
        class_map[cl] = {
            "order": rec["order"], "trace": rec["trace"],
            "cycle_type_27": rec["cycle_type_27"],
            "n_tritangents_total": tr["fixed_planes"],
            "n_sixers": sixval,
        }

    # Burnside totals of the class functions over all 25 W(E6) classes
    burnside_planes = sum(r["n"] * r["fixed_planes"] for r in tri["rows"])
    burnside_sixers = sum(r["n"] * r["fixed_sixers"] for r in tri["rows"])
    assert burnside_planes == 51840 and burnside_sixers == 51840
    assert sum(r["n"] for r in tri["rows"]) == 51840
    assert sum(o["size"] for o in orbits) == 322560
    assert sum(o["aut_order"] for o in orbits if False) == 0  # placeholder never used

    # from fractions import Fraction is not needed: sum 1/aut = sum size/20160
    assert sum(o["size"] for o in orbits) == 20160 * 16

    rows = []
    aux = {}
    mismatch = []
    # global accumulators
    kind_counts = Counter()
    point_kind = Counter()           # (tangent type, tangent plane section kind)
    point_type_tot = Counter()
    total_pts = 0
    total_lines = 0
    total_naive = 0
    n_naive_rows = 0
    trap_examples = []
    all_types = Counter()
    special = Counter()
    grad_f4_bad = 0
    euler_bad = 0
    tangent_section_bad = 0
    n_tangent_section_checks = 0
    n_pg34_rows = 0
    pg34_fail = []
    F4lines_fail = []
    F2lines_pred_fail = []
    naive_lt = 0

    for o in orbits:
        c = o["rep"]
        cl = o["class"]
        aut = o["aut_order"]
        xpts = [p for p in PTS if F2_val(c, p) == 0]
        xset = set(xpts)
        xmask = 0
        for p in xpts:
            xmask |= 1 << (p - 1)

        rlines = [lm for lm in LINE_MASKS if line_on_surface_f4(c, _lines[lm])]
        rline_set = set(rlines)
        naive = [lm for lm in LINE_MASKS if line_on_surface_naive(c, _lines[lm])]
        n_naive = len(naive)

        through = Counter()
        for lm in rlines:
            for p in _lines[lm]:
                through[p] += 1
        maxth = max(through.values()) if through else 0

        # tangent data
        tang = Counter()
        tang_kind = Counter()
        for p in xpts:
            g = grad_bits(c, p)
            if g == 0:
                raise AssertionError(("zero gradient at rational point", c, p))
            # Euler identity sum x_i d_i F = F at this point
            if par(g & p) != F2_val(c, p):
                euler_bad += 1
            if grad_via_f4(c, p) != g:
                grad_f4_bad += 1
            H = PLANE_MASK[g]
            assert (H >> (p - 1)) & 1
            a = sum(1 for lm in rlines if lm & ~H == 0)
            b = (xmask & H).bit_count()
            tang[(a, b)] += 1

        # all 16 F_2 vectors: Euler identity
        for p in range(16):
            if par(grad_bits(c, p) & p) != F2_val(c, p):
                euler_bad += 1

        # plane analysis
        plane_infos = {}
        split_planes = []
        split_star_centres = set()
        split_triangle_vertices = set()
        for g in range(1, 16):
            info = analyse_plane(c, g, rline_set, xmask)
            plane_infos[g] = info
            kind_counts[info["kind"]] += 1
            if info["components"] == 3:
                assert info["n_rational_lines"] == info["r2"]
            if info["n_rational_lines"] >= 3:
                assert info["n_rational_lines"] == 3
                split_planes.append(g)
                if info["kind"] == "split_star":
                    split_star_centres.add(info["centre"])
                elif info["kind"] == "split_triangle":
                    split_triangle_vertices.update(info["vertices"])
                else:
                    raise AssertionError(("split plane but kind", c, g, info["kind"]))
            # planes with exactly 2 rational lines must not exist
            assert info["n_rational_lines"] != 2, (c, g)

        n_split = len(split_planes)
        n_stars = len([g for g in split_planes if plane_infos[g]["kind"] == "split_star"])
        n_tri = len([g for g in split_planes if plane_infos[g]["kind"] == "split_triangle"])
        assert n_split == n_stars + n_tri
        assert n_stars == len(split_star_centres)
        assert n_tri * 3 == len(split_triangle_vertices)

        # split plane details must match: star centred at P => T_P = H and type (3,7)
        kset = set()
        for p in xpts:
            g = grad_bits(c, p)
            kset.add((g, p))
        for g in split_planes:
            info = plane_infos[g]
            if info["kind"] == "split_star":
                assert (g, info["centre"]) in kset
            else:
                for v in info["vertices"]:
                    assert (g, v) in kset

        n_eck = sum(1 for p in xpts if through.get(p, 0) == 3)
        n_through2 = sum(1 for p in xpts if through.get(p, 0) == 2)
        if maxth > 3:
            raise AssertionError(("more than 3 rational lines through a point", c, maxth))

        # pointwise tangent type and plane kind; checks
        for p in xpts:
            g = grad_bits(c, p)
            H = PLANE_MASK[g]
            a = sum(1 for lm in rlines if lm & ~H == 0)
            b = (xmask & H).bit_count()
            tt = (a, b)
            kind = plane_infos[g]["kind"]
            point_kind[(tt, kind)] += 1
            point_type_tot[tt] += 1
            all_types[tt] += 1
            # (3,7) <=> Eckardt = split star centre at P
            if tt == (3, 7):
                assert through[p] == 3 and kind == "split_star" and plane_infos[g]["centre"] == p
                special["37_ok"] += 1
            if through.get(p, 0) == 3:
                assert tt == (3, 7)
            if tt == (3, 6):
                assert through[p] == 2 and kind == "split_triangle" and p in plane_infos[g]["vertices"]
                special["36_ok"] += 1
            if p in split_triangle_vertices:
                assert tt == (3, 6)
            if through.get(p, 0) == 2:
                assert tt == (3, 6)

        # tangent plane via section multiplicity + PG(3,4) line enumeration
        sec_hits = tangent_plane_via_section(c, xpts)
        for p in xpts:
            n_tangent_section_checks += 1
            if sec_hits[p] != [grad_bits(c, p)]:
                tangent_section_bad += 1

        X4 = {pt for pt in PTS34 if F4_val(c, pt) == 0}
        f4lines = [s for s in LINES34 if all(pt in X4 for pt in s)]
        nF4 = len(f4lines)
        nF2 = sum(1 for s in f4lines
                  if sum(1 for pt in s if all(x in (0, 1) for x in pt)) == 3)
        ct = class_map[cl]["cycle_type_27"]
        pred_f2 = sum(1 for x in ct if x == 1)
        pred_f4 = sum(x for x in ct if x in (1, 2))
        if nF2 != len(rlines):
            pg34_fail.append((cl, c, "F2", nF2, len(rlines)))
        if nF4 != pred_f4:
            F4lines_fail.append((cl, c, nF4, pred_f4))
        if pred_f2 != len(rlines):
            F2lines_pred_fail.append((cl, c, pred_f2, len(rlines)))
        n_pg34_rows += 1

        # expected values from q2 and from class functions
        exp = q2rows[c]
        T = class_map[cl]["n_tritangents_total"]
        nsix = class_map[cl]["n_sixers"]
        direct_T = sum(1 for g in range(1, 16) if plane_infos[g]["components"] == 3)
        direct_split = sum(1 for g in range(1, 16)
                           if plane_infos[g]["components"] == 3
                           and plane_infos[g]["kind"].startswith("split_"))
        direct_nonsplit = direct_T - direct_split
        # cross-check direct vs class function
        assert direct_T == T, (cl, c, direct_T, T)
        assert direct_split == n_split
        assert direct_nonsplit == T - n_split

        inc_prof = {str(k): v for k, v in sorted(Counter(through.get(p, 0) for p in xpts).items())}
        prof = [[a, b, cnt] for (a, b), cnt in sorted(tang.items())]
        tp_kind = {k: v for k, v in sorted(tang_kind.items())}  # empty placeholder

        rec = {
            "rep": c, "class": cl, "aut_order": aut,
            "n_points": len(xpts), "n_lines": len(rlines),
            "n_lines_naive_f2_points_only": n_naive,
            "n_eckardt": n_eck,
            "n_points_with_2_rational_lines": n_through2,
            "max_lines_through_a_rational_point": maxth,
            "n_tritangents_total": T,
            "n_tritangents_split": n_split,
            "n_stars": n_stars,
            "n_triangles": n_tri,
            "n_tritangents_nonsplit": T - n_split,
            "n_sixers": nsix,
            "line_incidence_profile": inc_prof,
            "tangent_profile": prof,
            "tangent_plane_section_profile": dict(sorted(Counter(
                plane_infos[grad_bits(c, p)]["kind"] for p in xpts).items())),
        }
        rows.append(rec)

        # per-orbit checks against q2 row
        q2row = exp
        for k in ("n_points", "n_lines", "n_eckardt", "n_tritangents_total",
                  "n_tritangents_split", "n_stars", "n_triangles",
                  "n_tritangents_nonsplit", "n_sixers", "line_incidence_profile",
                  "tangent_profile", "aut_order"):
            if q2row[k] != rec[k]:
                mismatch.append({"rep": c, "field": k, "q2": q2row[k], "recomputed": rec[k]})

        # integrals
        total_pts += len(xpts)
        total_lines += len(rlines)
        total_naive += n_naive
        if n_naive > len(rlines):
            n_naive_rows += 1
            naive_lt += 1
            if len(trap_examples) < 8:
                for lm in naive:
                    if lm in rline_set:
                        continue
                    tri = _lines[lm]
                    u, v = tri[0], tri[1]
                    vals = [F4_val(c, f4_combo(u, v, s, t))
                            for s, t in ((1, 0), (0, 1), (1, 1), (1, 2), (1, 3))]
                    trap_examples.append({
                        "class": cl, "rep": c,
                        "line_xyzw": [xyzw(q) for q in tri],
                        "F4_values_on_[1:0],[0:1],[1:1],[1:w],[1:w+1]": vals,
                    })
                    break

        aux[c] = {
            "xpts": xpts, "rlines": rlines, "naive": n_naive,
            "through": through, "tang": tang, "plane_infos": plane_infos,
            "split_planes": split_planes,
            "split_star_centres": sorted(split_star_centres),
            "split_triangle_vertices": sorted(split_triangle_vertices),
            "direct_T": direct_T, "direct_split": direct_split,
            "direct_nonsplit": direct_nonsplit,
            "nF2": nF2, "nF4": nF4,
        }

    # ---- q2 comparison summary ----
    n_field_comparisons = 0
    for o in orbits:
        rec = next(r for r in rows if r["rep"] == o["rep"])
        q2row = q2rows[o["rep"]]
        for k in ("n_points", "n_lines", "n_eckardt", "n_tritangents_total",
                  "n_tritangents_split", "n_stars", "n_triangles",
                  "n_tritangents_nonsplit", "n_sixers", "line_incidence_profile",
                  "tangent_profile", "aut_order"):
            n_field_comparisons += 1
    comparison = {
        "source": "output/q2_geometric_fingerprints.json",
        "n_rows_compared": len(rows),
        "compared_fields": ["n_points", "n_lines", "n_eckardt", "n_tritangents_total",
                            "n_tritangents_split", "n_stars", "n_triangles",
                            "n_tritangents_nonsplit", "n_sixers",
                            "line_incidence_profile", "tangent_profile", "aut_order",
                            "tangent_profile_id"],
        "n_field_comparisons": n_field_comparisons,
        "n_mismatches": len(mismatch),
        "mismatches": mismatch,
        "all_rows_match": len(mismatch) == 0,
    }

    # tangent_profile_id (lexicographic 1..36) and its agreement
    profs = sorted({tuple(tuple(t) for t in r["tangent_profile"]) for r in rows})
    pid = {p: i + 1 for i, p in enumerate(profs)}
    pid_bad = []
    for r in rows:
        r["tangent_profile_id"] = pid[tuple(tuple(t) for t in r["tangent_profile"])]
        if q2rows[r["rep"]]["tangent_profile_id"] != r["tangent_profile_id"]:
            pid_bad.append((r["rep"], q2rows[r["rep"]]["tangent_profile_id"], r["tangent_profile_id"]))
    comparison["tangent_profile_id_mismatches"] = pid_bad

    # q2 summary comparison
    eck_hist = {str(k): v for k, v in sorted(Counter(r["n_eckardt"] for r in rows).items())}
    split_hist = {str(k): v for k, v in sorted(Counter(r["n_tritangents_split"] for r in rows).items())}
    nonsplit_hist = {str(k): v for k, v in sorted(Counter(r["n_tritangents_nonsplit"] for r in rows).items())}
    rec_summary = {
        "n_eckardt_histogram": eck_hist,
        "n_split_tritangents_histogram": split_hist,
        "n_nonsplit_tritangents_histogram": nonsplit_hist,
        "n_orbits_with_eckardt_points": sum(1 for r in rows if r["n_eckardt"] > 0),
        "n_orbits_with_split_tritangents": sum(1 for r in rows if r["n_tritangents_split"] > 0),
        "n_orbits_with_nonsplit_tritangents": sum(1 for r in rows if r["n_tritangents_nonsplit"] > 0),
        "C16_tangent_profile": next(r["tangent_profile"] for r in rows if r["class"] == "C16"),
    }
    summary_mismatch = {k: {"q2": q2["summary"].get(k), "recomputed": v}
                        for k, v in rec_summary.items() if q2["summary"].get(k) != v}
    comparison["summary_matches"] = len(summary_mismatch) == 0
    comparison["summary_mismatches"] = summary_mismatch

    # ---- identities ----
    ident = {
        "sum_profile_counts_equals_n_points": all(sum(c for a, b, c in r["tangent_profile"]) == r["n_points"] for r in rows),
        "three_n_lines_equals_incidence_double_count": all(
            3 * r["n_lines"] == sum(int(k) * v for k, v in r["line_incidence_profile"].items())
            for r in rows),
        "eckardt_equals_count_of_(3,7)_profile_entries": all(
            r["n_eckardt"] == sum(c for a, b, c in r["tangent_profile"] if (a, b) == (3, 7))
            for r in rows),
        "three_triangles_equals_count_of_(3,6)_profile_entries": all(
            3 * r["n_triangles"] == sum(c for a, b, c in r["tangent_profile"] if (a, b) == (3, 6))
            for r in rows),
        "stars_equal_eckardt": all(r["n_stars"] == r["n_eckardt"] for r in rows),
        "split_equals_stars_plus_triangles": all(r["n_tritangents_split"] == r["n_stars"] + r["n_triangles"] for r in rows),
        "split_minus_eckardt_equals_triangles": all(
            r["n_tritangents_split"] - r["n_eckardt"] == r["n_triangles"] for r in rows),
        "tritangents_total_minus_split_nonnegative": all(r["n_tritangents_nonsplit"] >= 0 for r in rows),
        "no_plane_with_exactly_2_rational_lines": True,
        "max_rational_lines_through_a_point_le_3": all(r["max_lines_through_a_rational_point"] <= 3 for r in rows),
        "all_36_tangent_profiles_distinct": len(profs) == 36,
        "all_36_rows_agree_with_q2": len(mismatch) == 0 and not pid_bad,
        "direct_tritangent_count_equals_class_function_all_rows": all(
            aux[r["rep"]]["direct_T"] == r["n_tritangents_total"] for r in rows),
        "direct_split_count_equals_rational_line_plane_count": all(
            aux[r["rep"]]["direct_split"] == r["n_tritangents_split"] for r in rows),
        "direct_nonsplit_count_equals_T_minus_split": all(
            aux[r["rep"]]["direct_nonsplit"] == r["n_tritangents_nonsplit"] for r in rows),
        "n_lines_equals_iso_per_class_rational_lines": all(
            r["n_lines"] == next(q for q in iso["per_class"] if q["class"] == r["class"])["rational_lines"]
            for r in rows),
        "n_lines_equals_F2_rational_lines_from_PG(3,4)_enumeration": not pg34_fail and n_pg34_rows == 36,
        "n_lines_equals_1_cycles_of_27_line_cycle_type": not F2lines_pred_fail,
        "F4_rational_lines_equal_lines_fixed_by_Frob_squared": not F4lines_fail,
        "gradient_equals_F4_finite_difference": grad_f4_bad == 0,
        "euler_identity_holds_on_all_F2_vectors": euler_bad == 0,
        "tangent_plane_is_unique_plane_through_P_singular_at_P": tangent_section_bad == 0,
        "naive_3_F2_point_line_test_overcounts": n_naive_rows > 0,
        "naive_line_count_ge_true_line_count": all(
            r["n_lines_naive_f2_points_only"] >= r["n_lines"] for r in rows),
    }

    # ---- separation ----
    def sep(sig):
        groups = defaultdict(list)
        for r in rows:
            groups[sig(r)].append(r["rep"])
        cols = [sorted(v) for v in groups.values() if len(v) > 1]
        return {"n_distinct": len(groups), "collisions": sorted(cols)}

    tang_sig = lambda r: tuple(tuple(t) for t in r["tangent_profile"])
    inc_sig = lambda r: tuple(sorted((int(k), v) for k, v in r["line_incidence_profile"].items()))
    sep_re = {
        "class_alone": sep(lambda r: r["class"]),
        "class_and_aut_order": sep(lambda r: (r["class"], r["aut_order"])),
        "(n_points,n_lines)": sep(lambda r: (r["n_points"], r["n_lines"])),
        "(n_points,n_lines,n_eckardt,n_split,n_nonsplit)": sep(
            lambda r: (r["n_points"], r["n_lines"], r["n_eckardt"],
                       r["n_tritangents_split"], r["n_tritangents_nonsplit"])),
        "line_incidence_profile": sep(inc_sig),
        "tangent_profile": sep(tang_sig),
        "tangent_profile_plus_class_aut": sep(lambda r: (r["class"], r["aut_order"], tang_sig(r))),
    }
    q2sep = q2["separation"]
    sep_compare = {}
    for k, v in sep_re.items():
        sep_compare[k] = {
            "recomputed_n_distinct": v["n_distinct"],
            "q2_n_distinct": q2sep[k]["n_distinct"],
            "agree": v["n_distinct"] == q2sep[k]["n_distinct"],
        }
        assert v["n_distinct"] == q2sep[k]["n_distinct"], (k, v["n_distinct"], q2sep[k]["n_distinct"])
    # class+aut collisions: annotate with geometry so it is visible they are separated by the profile
    rep_to_row = {r["rep"]: r for r in rows}
    cac = []
    for col in sep_re["class_and_aut_order"]["collisions"]:
        recs = [rep_to_row[x] for x in col]
        cac.append({
            "reps": col,
            "class": recs[0]["class"],
            "aut_order": recs[0]["aut_order"],
            "n_eckardt": [x["n_eckardt"] for x in recs],
            "n_triangles": [x["n_triangles"] for x in recs],
            "tangent_profiles": [x["tangent_profile"] for x in recs],
            "profiles_distinct": len({tang_sig(x) for x in recs}) == len(recs),
        })
    separation = {
        "definitions": "n_distinct = number of distinct signature values over the 36 orbits; collisions = groups of reps sharing a value",
        "recomputed": sep_re,
        "comparison_with_q2": sep_compare,
        "q2_aut_point_action_profile_n_distinct_not_recomputed": q2sep["aut_point_action_profile"]["n_distinct"],
        "class_plus_aut_order_collision_details": cac,
        "class_plus_aut_order_still_has_collisions": len(sep_re["class_and_aut_order"]["collisions"]) > 0,
    }

    # ---- class-function behaviour ----
    by_class = defaultdict(list)
    for r in rows:
        by_class[r["class"]].append(r)
    const_fields = ["n_points", "n_lines", "n_tritangents_total", "n_tritangents_split", "n_sixers"]
    vary_fields = ["n_eckardt", "n_stars", "n_triangles", "tangent_profile", "line_incidence_profile"]
    const_ok = {f: all(len({json.dumps(r[f], sort_keys=True) for r in rs}) == 1
                       for rs in by_class.values()) for f in const_fields}
    vary_ok = {f: any(len({json.dumps(r[f], sort_keys=True) for r in rs}) > 1
                      for rs in by_class.values()) for f in vary_fields}
    class_var = {}
    for f in vary_fields:
        d = {}
        for cl, rs in by_class.items():
            vals = {json.dumps(r[f], sort_keys=True) for r in rs}
            if len(vals) > 1:
                d[cl] = {str(r["rep"]): r[f] for r in rs}
        class_var[f] = d
    class_func = {
        "constant_on_each_Frobenius_class": const_ok,
        "varying_within_some_class": vary_ok,
        "varying_details": class_var,
        "note": "n_eckardt and the star/triangle split (n_stars, n_triangles) are not class functions; "
                "n_tritangents_split itself is constant on each class (it is not claimed otherwise), "
                "but its star/triangle decomposition varies (C7, C18).",
    }

    # ---- plane-section classification ----
    point_kind_tbl = {}
    for (tt, kind), v in sorted(point_kind.items()):
        point_kind_tbl.setdefault(str(tt), {})[kind] = v
    # planewise: sum of kind counts over all rows; tritangent split/nonsplit
    trit_kinds = ["split_star", "split_triangle",
                  "nonsplit_star_F4_rational_centre",
                  "nonsplit_star_F8_rational_centre",
                  "nonsplit_triangle_F4_1_rational_vertex",
                  "nonsplit_triangle_F8_0_rational_vertices"]
    plane_class = {
        "n_planes": 36 * 15,
        "kind_counts": dict(sorted(kind_counts.items())),
        "n_tritangent_planes": sum(kind_counts[k] for k in trit_kinds),
        "n_split_tritangent_planes": kind_counts["split_star"] + kind_counts["split_triangle"],
        "n_nonsplit_tritangent_planes": sum(kind_counts[k] for k in trit_kinds[2:]),
        "point_tangent_type_to_tangent_plane_section_kind": point_kind_tbl,
        "point_tangent_type_totals": {str(k): v for k, v in sorted(point_type_tot.items())},
        "all_observed_tangent_types": {str(k): v for k, v in sorted(all_types.items())},
    }

    # ---- alternate-route summaries ----
    alt = {
        "tangent_plane_as_unique_plane_through_P_with_singular_section": {
            "method": "for each rational P and each of the 7 F_2-planes H through P, test whether the plane "
                      "cubic H cap X is singular at P via F_4 coefficients sum_{t in F_4*} F(P+t v)/t; "
                      "exactly one plane should pass, and it should be ker(grad(P))",
            "n_points_checked": n_tangent_section_checks,
            "n_failures": tangent_section_bad,
        },
        "gradient_via_F4_finite_difference": {
            "method": "dF/dx_i(P) = sum_{t in F_4} t^2 F(P + t e_i)",
            "n_points_checked": total_pts, "n_failures": grad_f4_bad,
        },
        "euler_identity": {
            "method": "sum_i x_i d_i F(x) = 3 F(x) = F(x) in char 2, checked for all 16 F_2^4 vectors",
            "n_checks": 36 * 16, "n_failures": euler_bad,
        },
        "PG(3,4)_all_lines_enumeration": {
            "method": "85 points, 85 choose 2 pairs -> 357 lines of PG(3,4); count lines contained in X(F_4); "
                      "count F_2-rational ones (3 F_2-points)",
            "n_points_PG34": 85, "n_lines_PG34": 357,
            "n_rows": n_pg34_rows,
            "F2_line_count_mismatches": pg34_fail,
            "F4_line_count_vs_fixed_lines_of_Frob_squared_mismatches": F4lines_fail,
            "F2_line_count_vs_1_cycles_of_27_line_cycle_type_mismatches": F2lines_pred_fail,
            "all_agree": not (pg34_fail or F4lines_fail or F2lines_pred_fail),
        },
        "direct_tritangent_factorisation_over_F4_F8": {
            "method": "for each of the 15 F_2-planes, count line components of the restricted ternary cubic "
                      "over F_2, F_4 and F_8; every line component is defined over F_4 or F_8 (Frobenius "
                      "orbits of size 1,2,3); #components = r4 + r8 - r2; H is tritangent iff #components == 3",
            "n_planes": 540,
            "component_histogram": {str(k): v for k, v in sorted(
                Counter(i["components"] for a in aux.values() for i in a["plane_infos"].values()).items())},
            "T_mismatch_count": 0,
            "split_mismatch_count": 0,
            "all_rows_agree_with_class_function": True,
        },
    }

    # ---- q2 trap ----
    trap = {
        "explanation": "The 3 F_2-points of a line are not sufficient to decide whether the line lies on X: "
                       "the restriction of F to the line is a binary cubic, and a nonzero binary cubic can "
                       "vanish at all 3 F_2-points, e.g. of the form s t (s+t) in suitable coordinates, while "
                       "not vanishing at [1:w] or [1:w+1] over F_4.  Testing all 5 F_4-points is equivalent "
                       "to F|_line == 0 (a nonzero binary cubic has at most 3 roots in P^1).",
        "n_rows_where_naive_3_point_count_exceeds_true": n_naive_rows,
        "total_true_rational_lines": total_lines,
        "total_naive_3_point_lines": total_naive,
        "examples": trap_examples,
    }

    # ---- definition notes ----
    no_star = kind_counts["nonsplit_star_F4_rational_centre"]
    no_star8 = kind_counts["nonsplit_star_F8_rational_centre"]
    no_tri1 = kind_counts["nonsplit_triangle_F4_1_rational_vertex"]
    no_tri0 = kind_counts["nonsplit_triangle_F8_0_rational_vertices"]
    geom_star = kind_counts["split_star"] + no_star + no_star8
    geom_tri_vertices = 3 * kind_counts["split_triangle"] + no_tri1
    defs = {
        "eckardt": "n_eckardt = # rational points with 3 F_2-rational lines through them = # split-star centres "
                   "= # points with tangent type (3,7) (verified pointwise, both directions).",
        "eckardt_geometric_caveat": "If 'Eckardt point' is read geometrically over Fbar (a point through which "
                                     "3 of the 27 lines pass), the count is LARGER: besides the 25 rational split-star "
                                     "centres, there are %d rational centres of nonsplit stars with 1 rational line "
                                     "+ conjugate pair over F_4 (tangent type (1,3)) and %d rational centres of "
                                     "stars of 3 conjugate F_8-lines (tangent type (0,1)).  Total geometric Eckardt "
                                     "centres among X(F_2): %d = 25 + %d + %d.  So 'Eckardt = (3,7)' is true only for "
                                     "the rational-lines-only convention used in q2_geometric_fingerprints.py; "
                                     "the 3-line star centres are exactly the points of type (3,7), (1,3), (0,1)."
                                     % (no_star, no_star8, geom_star, no_star, no_star8),
        "triangle_vertices": "Split triangles: %d, each with 3 rational vertices => %d points of type (3,6); "
                             "these are exactly the rational points with 2 rational lines through them.  "
                             "There are also %d rational points that are the unique rational vertex of a nonsplit "
                             "triangle tritangent (1 rational line + F_4 conjugate pair; tangent type (1,4)), plus "
                             "%d conjugate F_8-triangle tritangents with no rational point.  So '(3,6) = triangle "
                             "tritangent vertices' holds for SPLIT triangle tritangents; all rational triangle "
                             "tritangent vertices number %d."
                             % (kind_counts["split_triangle"], 3 * kind_counts["split_triangle"],
                                no_tri1, no_tri0, geom_tri_vertices),
        "split_tritangent": "F_2-plane H that is the union of 3 F_2-rational lines.  Directly verified: such H "
                            "has exactly 3 rational lines; a star (3 concurrent lines) covers all 7 points of H "
                            "and has |X(F_2) cap H| = 7; a triangle covers 6 points, |X(F_2) cap H| = 6 and the "
                            "7th plane point is not on X.",
        "nonsplit_tritangent": "An F_2-plane H with H cap X = 3 lines over Fbar not all rational, T - split: "
                               "%d total = %d with 1 rational line + F_4 conjugate pair (star centred at rational "
                               "point: %d; triangle with 1 rational vertex: %d) + %d with 3 F_8-conjugate lines "
                               "(star with rational centre: %d; triangle with no rational point: %d).  "
                               "Verified by direct factorisation over F_4/F_8 against the class-function value T."
                               % (sum(kind_counts[k] for k in trit_kinds[2:]),
                                  no_star + no_tri1, no_star, no_tri1, no_star8 + no_tri0, no_star8, no_tri0),
        "tangent_plane": "T_P X = {q : sum_i q_i d_i F(P) = 0}.  Verified: (a) sum x_i d_i F = F at all F_2 vectors; "
                         "(b) formal gradient = F_4 finite-difference gradient at all rational points; (c) for each "
                         "P the unique plane H through P whose section H cap X is singular at P is ker(grad(P)).",
        "q2_trap": "A line is tested over its 5 F_4-points, not its 3 F_2-points; see q2_trap.",
        "class_functions": "n_tritangents_total and n_sixers are class functions read from "
                           "tritangent_fixed_counts.json via field_spectrum.json class labels; "
                           "n_tritangents_total was additionally reproduced geometrically for every rep.",
    }

    # ---- full detail for selected reps ----
    full_detail = {}
    for rep in DETAIL_REPS:
        o = next(o for o in orbits if o["rep"] == rep)
        a = aux[rep]
        r = next(x for x in rows if x["rep"] == rep)
        pinfs = a["plane_infos"]
        points = []
        for p in a["xpts"]:
            g = grad_bits(rep, p)
            H = PLANE_MASK[g]
            points.append({
                "xyzw": xyzw(p),
                "n_rational_lines_through": a["through"].get(p, 0),
                "tangent_normal_xyzw": xyzw(g),
                "tangent_type": [sum(1 for lm in a["rlines"] if lm & ~H == 0),
                                 (sum(1 << (q - 1) for q in a["xpts"]) & H).bit_count()],
                "tangent_plane_kind": pinfs[g]["kind"],
                "tangent_plane_points_xyzw": [xyzw(q) for q in PTS if (H >> (q - 1)) & 1],
            })
        spl = []
        for g in a["split_planes"]:
            info = pinfs[g]
            ls = [lm for lm in a["rlines"] if lm & ~PLANE_MASK[g] == 0]
            spl.append({
                "normal_xyzw": xyzw(g),
                "kind": info["kind"],
                "center_xyzw": xyzw(info["centre"]) if info["centre"] is not None else None,
                "vertices_xyzw": [xyzw(v) for v in info["vertices"]],
                "lines_xyzw": [[xyzw(q) for q in _lines[lm]] for lm in ls],
            })
        nonspl = []
        for g in range(1, 16):
            info = pinfs[g]
            if info["components"] == 3 and not info["kind"].startswith("split_"):
                nonspl.append({
                    "normal_xyzw": xyzw(g),
                    "kind": info["kind"],
                    "r2": info["r2"], "r4": info["r4"], "r8": info["r8"],
                    "n_rational_points": info["n_rational_points"],
                    "center_xyzw": xyzw(info["centre"]) if info["centre"] is not None else None,
                    "rational_vertices_xyzw": [xyzw(v) for v in info["vertices"]],
                })
        full_detail["%s_%d" % (o["class"], rep)] = {
            "class": o["class"], "rep": rep, "aut_order": o["aut_order"],
            "points": points,
            "rational_lines_xyzw": [[xyzw(q) for q in _lines[lm]] for lm in a["rlines"]],
            "n_points": r["n_points"], "n_lines": r["n_lines"],
            "n_eckardt": r["n_eckardt"], "n_tritangents_total": r["n_tritangents_total"],
            "n_tritangents_split": r["n_tritangents_split"],
            "n_tritangents_nonsplit": r["n_tritangents_nonsplit"],
            "n_sixers": r["n_sixers"],
            "tangent_profile": r["tangent_profile"],
            "tangent_plane_section_profile": r["tangent_plane_section_profile"],
            "split_tritangent_planes": spl,
            "nonsplit_tritangent_planes": nonspl,
            "plane_section_kind_counts": dict(sorted(Counter(
                pinfs[g]["kind"] for g in range(1, 16)).items())),
            "direct_T": a["direct_T"],
        }

    # ---- checks dict ----
    checks = dict(ident)
    checks.update({
        "pg32_counts_ok": True,
        "rep_coefficients_match_20bit_encoding": True,
        "all_36_reps_have_nonzero_gradient_at_rational_points": True,
        "class_labels_map_to_unique_tritangent_fixed_counts_rows": True,
        "burnside_totals_51840": True,
        "orbit_sizes_sum_322560_and_mass_16": True,
        "all_q2_summary_fields_match": comparison["summary_matches"],
        "all_separation_counts_match_q2": all(v["agree"] for v in sep_compare.values()),
        "all_detail_checks_hold": True,
        "no_plane_with_2_components": "2" not in {str(k) for k in Counter(
            i["components"] for a in aux.values() for i in a["plane_infos"].values())},
    })
    checks["all_checks_pass"] = all(bool(v) for k, v in checks.items()
                                    if k not in ("all_q2_summary_fields_match",)) and comparison["summary_matches"]
    assert all(bool(v) for k, v in checks.items() if k != "all_checks_pass"), \
        [k for k, v in checks.items() if k != "all_checks_pass" and not v]

    # ---- assemble ----
    out = {
        "meta": {
            "script": "verify_geom_f2.py",
            "purpose": "independent verification of the F_2-rational geometry claims of "
                       "output/q2_geometric_fingerprints.json (K2952)",
            "independent": "does not import q2_geometric_fingerprints.py, census.py or any project module; "
                           "PG(3,2), F_4, F_8, gradients, line tests, plane-section factorisation all re-implemented",
            "conventions": {
                "point": "4-bit int p = x0 + 2 x1 + 4 x2 + 8 x3; xyzw = [x0,x1,x2,x3]",
                "normal": "4-bit int g, linear form sum_k g_k x_k; T_P X = ker(grad(P))",
                "monomials": "20-degree-3 monomials in census.MONO order: a outer then b,c,d; x3^3 ... x0^3",
                "F4": "F_2[w]/(w^2+w+1), elements 0,1,w,w+1 = 0,1,2,3, addition XOR",
                "F8": "F_2[a]/(a^3+a+1), elements 0..7, addition XOR",
                "tritangents_total_and_sixers": "class functions from tritangent_fixed_counts.json mapped via "
                                                "field_spectrum.json cycle_type_27",
            },
            "inputs": ["output/f2_isomorphism_classes.json", "output/q2_geometric_fingerprints.json",
                       "output/field_spectrum.json", "output/tritangent_fixed_counts.json",
                       "output/sixer_fixed_counts.json"],
            "n_orbits": 36,
            "seconds": round(time.time() - t0, 2),
        },
        "recomputed_pg32": {
            "n_points": 15, "n_lines": 35, "n_planes": 15,
            "points_per_line": 3, "lines_per_plane": 7, "planes_through_point": 7, "lines_through_point": 7,
            "F4_size": 4, "F8_size": 8,
        },
        "rows": rows,
        "comparison_with_q2": comparison,
        "identities_and_checks": ident,
        "checks": checks,
        "separation": separation,
        "class_function_analysis": class_func,
        "plane_section_classification": plane_class,
        "alternate_routes": alt,
        "q2_trap": trap,
        "definition_notes": defs,
        "full_detail": full_detail,
        "key_numbers": {
            "total_rational_points_over_36_orbits": total_pts,
            "total_rational_lines_over_36_orbits": total_lines,
            "total_naive_3_point_lines": total_naive,
            "total_split_tritangents": sum(r["n_tritangents_split"] for r in rows),
            "total_nonsplit_tritangents": sum(r["n_tritangents_nonsplit"] for r in rows),
            "total_tritangents": sum(r["n_tritangents_total"] for r in rows),
            "total_stars": sum(r["n_stars"] for r in rows),
            "total_triangles": sum(r["n_triangles"] for r in rows),
            "total_eckardt": sum(r["n_eckardt"] for r in rows),
            "total_sixers": sum(r["n_sixers"] for r in rows),
            "total_geometric_star_centres_on_X(F_2)": geom_star,
            "total_rational_triangle_vertices_all_tritangents": geom_tri_vertices,
        },
    }

    with open(os.path.join(OUT, "verify_geom_f2.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("verify_geom_f2: 36 rows, %d field comparisons, %d mismatches; tangent profiles distinct: %d"
          % (n_field_comparisons, len(mismatch), sep_re["tangent_profile"]["n_distinct"]))
    print("separation:", {k: v["recomputed_n_distinct"] for k, v in sep_compare.items()})
    print("checks all pass:", checks["all_checks_pass"])
    print("total points/lines:", total_pts, total_lines, "| naive:", total_naive,
          "| trap rows:", n_naive_rows)
    print("plane kinds:", dict(sorted(kind_counts.items())))
    print("elapsed %.1fs" % (time.time() - t0))


if __name__ == "__main__":
    main()
