#!/usr/bin/env python3
"""xr_k2542_2315z.py — K2542 third-vantage xcheck: maxCircle(69) < 69.

Independent re-derivation of the K2542 direction-window closure with two
algorithm families that are structurally distinct from ALL FOUR published
implementations (2000z forward DFS in Python and Node, 2000z/2105z
complementary-side enumeration):

  XR2 (enumeration counts): SEARCH-FREE combinatorial derivation. The floor
       condition depends only on the per-class counts, so for each of the 125
       direction-pinned cases
           enumerated = sum over class-count vectors (n_1..n_L) with
                        sum n_i = need, sum n_i*f_i <= effBound
                        of prod_i C(mult_i, n_i),
       where mult_i is the class multiplicity after removing the pinned
       vectors. No subset is ever walked: the count is a product of binomials.

  XR3 (closed counts): CLASS-STATE PROFILE counting. For each length class a
       table (n, sumx, sumy) -> #subsets is precomputed by brute force over
       the class (<= 2^16 subsets). The closed count is
           sum over class-state profiles with (count, flo) valid and
                total vector sum = -sum (c_j+1) w_j
                of prod_i ways_i(n_i, sx_i, sy_i).
       The enumeration unit is the class profile, not the vector subset.

  XR4 (cyclicity): every one of the closed sets is materialized from the
       class-state profiles and tested for cyclicity with an EXACT FRACTION
       circumcircle (2x2 Cramer solve through the first three non-collinear
       accumulated vertices, Fraction equality for the rest) — a different
       exact-arithmetic path from the published det4 elimination and from the
       2105z integer cross-multiplication.

Cross targets (all byte-verified against main before this run):
  - 2000z kit output/node-forward-all.json: per-case effBound / enumerated /
    closed / cyclic for all 125 cases (Node implementation).
  - 2000z kit output/log.json pins: per-k and grand totals.
  - 2105z kit output/log.json N69-CLOSURE: 22-label closed counts.
  - 2105z kit output/xcheck-cross-2000z.json: 2000z label-fold enumerated sums.

Controls: n=4 m=8 k=4 positive (the real 8-point circle must be found, closed,
cyclic, vertices = s=3 chopped square); n=7 t=4 real chord pipeline; n=70
reproduction of the published K2541 counts (28/4/0, 4740/28/0, 122288/184/0,
t2@unit 476/0/0 x4) with the same machinery; negative cyclicity tests.

Mutations (XR8) all in-process on this implementation: budget loosened by one
paid swap (must give the published mutation value 2682152 for k=4 all-t=1),
broken cyclicity (caught by the positive control), broken closure filter,
class-multiplicity corruption, state-table corruption, budget-constant
corruption.

Deterministic: no timestamps in stdout or log.json (timings go to stderr only).
stdlib only. Runtime ~1-2 minutes.

Epistemic status: this is a third-party verification of a proved universal
statement. 11x11 empty board remains UNKNOWN; verdicts are not consumed.
"""
import sys, math, json, time
from collections import defaultdict
from fractions import Fraction
from itertools import combinations

E12 = 10**12
E18 = 10**18

PASS = 0
BAD = 0
CHECKS = []

def check(name, fn):
    global PASS, BAD
    t0 = time.monotonic()
    try:
        data = fn()
        PASS += 1
        CHECKS.append({"name": name, "pass": True, "data": data})
        print(f" PASS {name}")
    except AssertionError as e:
        BAD += 1
        CHECKS.append({"name": name, "pass": False, "data": None, "error": str(e)})
        print(f" FAIL {name} — {e}")
    print(f"  [{name} {time.monotonic()-t0:.1f}s]", file=sys.stderr, flush=True)

# ---------- domain (canonical order identical to the published chain) ----------
def build_prim():
    prim = []
    for a in range(-9, 10):
        for b in range(-9, 10):
            if a == 0 and b == 0:
                continue
            if math.gcd(abs(a), abs(b)) == 1:
                prim.append((a, b, a * a + b * b))
    prim.sort(key=lambda t: (t[2], t[0], t[1]))
    return prim

PRIM = build_prim()

def flo12(v2):
    return math.isqrt(v2 * E12 * E12)

def flo18(v2):
    return math.isqrt(v2 * E18 * E18)

PLO12 = [0]
_s = 0
for v in PRIM:
    _s += flo12(v[2])
    PLO12.append(_s)
PLO18 = [0]
_s = 0
for v in PRIM:
    _s += flo18(v[2])
    PLO18.append(_s)

def bound_int(k, n_board, E):
    num = 4 * (n_board - 1) * 408 - 239 * k
    return (num * E) // 408

# ---------- exact angular order (precomputed rank over the domain) ----------
def angle_key(p):
    # exact half-plane + cross-product order; returns a sortable key via
    # (half, Fraction slope proxy) — implemented with Fraction for exactness
    x, y = p
    half = 0 if (y > 0 or (y == 0 and x > 0)) else 1
    if y == 0:
        return (half, Fraction(0), 0)  # +x axis first within half 0
    return (half, Fraction(x, y) if y > 0 else Fraction(x, y), 0)

def angle_less(p, q):
    # exact: half-plane by sign, then cross product
    def half(v):
        return 0 if (v[1] > 0 or (v[1] == 0 and v[0] > 0)) else 1
    hp, hq = half(p), half(q)
    if hp != hq:
        return hp < hq
    cr = p[0] * q[1] - p[1] * q[0]
    return cr > 0

def merge_sort_angles(vecs):
    # deterministic merge sort with the exact comparator (independent code
    # path from the published cmp_to_key(angle_cmp))
    if len(vecs) <= 1:
        return list(vecs)
    mid = len(vecs) // 2
    left = merge_sort_angles(vecs[:mid])
    right = merge_sort_angles(vecs[mid:])
    out = []
    i = j = 0
    while i < len(left) and j < len(right):
        if angle_less(right[j], left[i]):
            out.append(right[j]); j += 1
        else:
            out.append(left[i]); i += 1
    out.extend(left[i:]); out.extend(right[j:])
    return out

# ---------- exact cyclicity: Fraction circumcircle ----------
def cyclic_frac(vertices):
    """Exact cyclicity test via a Fraction 2x2 Cramer circumcircle.
    Returns True iff all vertices lie on one common circle."""
    n = len(vertices)
    v0 = vertices[0]
    j1 = None
    for j in range(1, n):
        if vertices[j] != v0:
            j1 = j; break
    if j1 is None:
        return False  # degenerate single point
    u = (vertices[j1][0] - v0[0], vertices[j1][1] - v0[1])
    j2 = None
    for j in range(j1 + 1, n):
        w = (vertices[j][0] - v0[0], vertices[j][1] - v0[1])
        if u[0] * w[1] - u[1] * w[0] != 0:
            j2 = j; break
    if j2 is None:
        return False  # all collinear
    w = (vertices[j2][0] - v0[0], vertices[j2][1] - v0[1])
    # circumcenter relative to v0: 2 u.m = |u|^2, 2 w.m = |w|^2 (Fractions)
    uu = u[0] * u[0] + u[1] * u[1]
    ww = w[0] * w[0] + w[1] * w[1]
    det = 2 * (u[0] * w[1] - u[1] * w[0])
    mx = Fraction(uu * w[1] - ww * u[1], det)
    my = Fraction(u[0] * ww - w[0] * uu, det)
    r2 = mx * mx + my * my
    for j in range(n):
        if j in (0, j1, j2):
            continue
        p = (vertices[j][0] - v0[0], vertices[j][1] - v0[1])
        # on the circle iff |p|^2 == 2 p.m  (since the circle passes through
        # the origin v0 and has squared radius |m|^2)
        if Fraction(p[0] * p[0] + p[1] * p[1]) != 2 * (p[0] * mx + p[1] * my):
            return False
    return True

def polygon_from_chords(pairs):
    """pairs: list of (step, direction). Sort by exact angle of direction
    (merge sort on the direction component), accumulate steps."""
    dirs = [d for (_, d) in pairs]
    order = merge_sort_angles(dirs)
    # merge_sort_angles returns sorted directions; map back to pairs (dirs are
    # distinct within one polygon, so identity lookup is safe)
    by_dir = {}
    for (s, d) in pairs:
        by_dir[d] = s
    verts = [(0, 0)]
    x = y = 0
    for d in order:
        s = by_dir[d]
        x += s[0]; y += s[1]
        verts.append((x, y))
    closed = (x == 0 and y == 0)
    return verts[:-1] if closed else verts, closed

# ---------- class framework ----------
class ClassFramework:
    """Length-class framework over a domain of oriented primitives.

    The enumeration count (XR2) and the closed count (XR3) are both derived
    from per-class tables; no vector-subset DFS is performed."""

    def __init__(self, maxlen2):
        self.dom = [v for v in PRIM if v[2] <= maxlen2]
        self.l2s = sorted(set(v[2] for v in self.dom))
        self.mult = {l2: sum(1 for v in self.dom if v[2] == l2) for l2 in self.l2s}
        self.f = {l2: flo12(l2) for l2 in self.l2s}
        self.vecs = {l2: [(v[0], v[1]) for v in self.dom if v[2] == l2] for l2 in self.l2s}
        self.L = len(self.l2s)
        # angular rank of every domain vector (for polygon accumulation)
        self.angle_rank = {}
        vs = [(v[0], v[1]) for v in self.dom]
        for r, d in enumerate(merge_sort_angles(vs)):
            self.angle_rank[d] = r
        self.sorted_dirs = merge_sort_angles(vs)
        # state-table cache keyed by the frozenset of removed vectors
        self._state_cache = {}

    def _state_tables(self, removed):
        """(n, sx, sy) -> (#subsets, [subset realizations]) per class."""
        key = frozenset(removed)
        if key in self._state_cache:
            return self._state_cache[key]
        tables = []
        for l2 in self.l2s:
            vs = [v for v in self.vecs[l2] if v not in key]
            cnt = defaultdict(int)
            subs = defaultdict(list)
            for n in range(0, len(vs) + 1):
                for sub in combinations(vs, n):
                    k3 = (n, sum(x for x, y in sub), sum(y for x, y in sub))
                    cnt[k3] += 1
                    subs[k3].append(sub)
            tables.append((dict(cnt), {k: v for k, v in subs.items()}))
        self._state_cache[key] = tables
        return tables

    def _sufmin(self, removed, need):
        """sufmin[i][c] = min flo of c free elements from classes i..end
        (class-level: multiple takes per class allowed)."""
        mfree = []
        for l2 in self.l2s:
            mfree.append(self.mult[l2] - sum(1 for v in self.vecs[l2] if v in removed))
        L = self.L
        INF = float("inf")
        suf = [[INF] * (need + 1) for _ in range(L + 1)]
        for i in range(L + 1):
            suf[i][0] = 0
        for i in range(L - 1, -1, -1):
            fi = self.f[self.l2s[i]]
            for c in range(1, need + 1):
                best = suf[i + 1][c]
                for kk in range(1, min(mfree[i], c) + 1):
                    v = kk * fi + suf[i + 1][c - kk]
                    if v < best:
                        best = v
                suf[i][c] = best
        return suf, mfree

    def enum_count(self, need, eff_bound, removed):
        """XR2: search-free combinatorial enumeration count."""
        suf, mfree = self._sufmin(removed, need)
        L = self.L
        total = 0

        def rec(i, rem, s, prod):
            nonlocal total
            if rem == 0:
                total += prod
                return
            if i >= L:
                return
            if s + suf[i][rem] > eff_bound:
                return
            fi = self.f[self.l2s[i]]
            for n in range(0, min(mfree[i], rem) + 1):
                ns = s + n * fi
                if ns + suf[i + 1][rem - n] > eff_bound:
                    continue
                rec(i + 1, rem - n, ns, prod * math.comb(mfree[i], n))
        rec(0, need, 0, 1)
        return total

    def closed_count(self, need, eff_bound, removed, target):
        """XR3: class-state profile counting of the closed sets."""
        suf, mfree = self._sufmin(removed, need)
        tables = self._state_tables(removed)
        L = self.L
        # group states by n for speed
        by_n = []
        for i in range(L):
            g = defaultdict(list)
            for (n, sx, sy), ways in tables[i][0].items():
                g[n].append((sx, sy, ways))
            by_n.append(g)
        tx, ty = target
        closed = 0

        def rec(i, rem, s, sx, sy, prod):
            nonlocal closed
            if rem == 0:
                if sx == tx and sy == ty:
                    closed += prod
                return
            if i >= L:
                return
            if s + suf[i][rem] > eff_bound:
                return
            fi = self.f[self.l2s[i]]
            g = by_n[i]
            for n in range(0, min(mfree[i], rem) + 1):
                ns = s + n * fi
                if ns + suf[i + 1][rem - n] > eff_bound:
                    continue
                for (ax, ay, ways) in g[n]:
                    rec(i + 1, rem - n, ns, sx + ax, sy + ay, prod * ways)
        rec(0, need, 0, 0, 0, 1)
        return closed

    def closed_sets(self, need, eff_bound, removed, target, cap=None):
        """Materialize the actual closed sets (for the cyclicity test)."""
        suf, mfree = self._sufmin(removed, need)
        tables = self._state_tables(removed)
        L = self.L
        by_n = []
        for i in range(L):
            g = defaultdict(list)
            for (n, sx, sy), subs in tables[i][1].items():
                g[n].append((sx, sy, subs))
            by_n.append(g)
        tx, ty = target
        out = []
        choice = [None] * L

        def emit(i0):
            # build one closed set from the current per-class subset choices
            dirs = []
            for i in range(L):
                if choice[i] is not None:
                    dirs.extend(choice[i])
            out.append(dirs)
            if cap is not None and len(out) > cap:
                raise RuntimeError("cap exceeded")

        def rec(i, rem, s, sx, sy):
            if rem == 0:
                if sx == tx and sy == ty:
                    emit(i)
                return
            if i >= L:
                return
            if s + suf[i][rem] > eff_bound:
                return
            fi = self.f[self.l2s[i]]
            g = by_n[i]
            for n in range(0, min(mfree[i], rem) + 1):
                ns = s + n * fi
                if ns + suf[i + 1][rem - n] > eff_bound:
                    continue
                for (ax, ay, subs) in g[n]:
                    if sx + ax != tx or sy + ay != ty:
                        # still recurse: later classes can compensate ONLY via
                        # their own sums; the profile sum must match at the
                        # leaf, so pass through (no pruning on sums)
                        pass
                    for sub in subs:
                        choice[i] = sub
                        rec(i + 1, rem - n, ns, sx + ax, sy + ay)
                    choice[i] = None
        rec(0, need, 0, 0, 0)
        return out

# ---------- t-structures (independent enumeration) ----------
def t_structures_xr(window_int, fw, E=E12):
    """All multisets of (c, l2), c >= 1, with per-l2 multiplicity <= class
    size and sum flo_E(c^2 l2) <= window_int. Independent implementation:
    canonical sorted tuples, dedup by set, iterative expansion."""
    l2s = fw.l2s
    mult = fw.mult
    found = set()

    def flo_of(c, l2):
        return math.isqrt(c * c * l2 * E * E)

    def rec(idx, remaining, items):
        if items:
            found.add(tuple(sorted(items)))
        for i in range(idx, len(l2s)):
            l2 = l2s[i]
            cap = mult[l2]
            used = sum(1 for (c, ll) in items if ll == l2)
            for c in range(1, 65):
                fv = flo_of(c, l2)
                if fv > remaining:
                    break
                if used >= cap:
                    break
                rec(i, remaining - fv, items + [(c, l2)])
    rec(0, window_int, [])
    # plus the all-t=1 case (empty structure) handled by the caller
    return sorted(found)

def expand_cases(fw, structures):
    """Expand t-structures into concrete pinned cases. Returns a list of
    extras lists [(c, (a, b)), ...]. Identical (c, l2) items expand as
    combinations (not permutations) of distinct vectors."""
    out = []
    for st in structures:
        if not st:
            out.append([])
            continue
        pools = [fw.vecs[l2] for (_, l2) in st]
        used = set()

        def rec(d, cur, prev_vi):
            if d == len(st):
                out.append([(st[j][0], cur[j]) for j in range(len(st))])
                return
            same = d > 0 and st[d] == st[d - 1]
            start = prev_vi + 1 if same else 0
            for vi in range(start, len(pools[d])):
                v = pools[d][vi]
                if v in used:
                    continue
                used.add(v)
                rec(d + 1, cur + [v], vi)
                used.remove(v)
        rec(0, [], -1)
    return out

def case_key(extras):
    return tuple(sorted((c, a, b) for (c, (a, b)) in extras))

def label_of(extras):
    if not extras:
        return "t1"
    pref = {1: "u", 2: "d", 5: "q"}
    terms = sorted((a * a + b * b, c) for (c, (a, b)) in extras)
    return "+".join(f"{pref.get(l2, f'L{l2}')}{c + 1}" for (l2, c) in terms)

# ---------- published cross targets (pinned; provenance in README) ----------
# 2105z kit output/log.json N69-CLOSURE (22 labels, closed counts)
LABEL_CLOSED_2105Z = {
    "k4|t1": 3496, "k4|u2": 240, "k4|d2": 8,
    "k3|t1": 25488, "k3|u2": 2248, "k3|u2+u2": 24, "k3|u3": 40,
    "k3|d2": 264, "k3|q2": 24, "k3|u2+d2": 0,
    "k2|t1": 159424, "k2|u2": 22760, "k2|u2+u2": 408, "k2|u2+u2+u2": 0,
    "k2|u2+u3": 0, "k2|u3": 256, "k2|u4": 0, "k2|d2": 3880,
    "k2|d2+d2": 0, "k2|d3": 0, "k2|q2": 104, "k2|u2+d2": 72,
}
# 2105z kit output/xcheck-cross-2000z.json (2000z per-case label-fold sums)
LABEL_ENUM_2000Z = {
    "k4|t1": 1920600, "k4|u2": 112224, "k4|d2": 9632,
    "k3|t1": 19062520, "k3|u2": 1555296, "k3|u2+u2": 14448, "k3|u3": 9632,
    "k3|d2": 182560, "k3|q2": 4928, "k3|u2+d2": 896,
    "k2|t1": 130842848, "k2|u2": 16021728, "k2|u2+u2": 273840,
    "k2|u2+u2+u2": 224, "k2|u2+u3": 672, "k2|u3": 182560, "k2|u4": 224,
    "k2|d2": 2934944, "k2|d2+d2": 3696, "k2|d3": 2464, "k2|q2": 97216,
    "k2|u2+d2": 104832,
}
LABEL_CASES_2000Z = {
    "k4|t1": 1, "k4|u2": 4, "k4|d2": 4,
    "k3|t1": 1, "k3|u2": 4, "k3|u2+u2": 6, "k3|u3": 4,
    "k3|d2": 4, "k3|q2": 8, "k3|u2+d2": 16,
    "k2|t1": 1, "k2|u2": 4, "k2|u2+u2": 6, "k2|u2+u2+u2": 4,
    "k2|u2+u3": 12, "k2|u3": 4, "k2|u4": 4, "k2|d2": 4,
    "k2|d2+d2": 6, "k2|d3": 4, "k2|q2": 8, "k2|u2+d2": 16,
}
# published t-structure item lists (2000z kit chk_tstruct pins)
PUBLISHED_STRUCTS = {
    4: [(1000000000000, ((1, 1),)), (1414213562373, ((1, 2),))],
    3: [(1000000000000, ((1, 1),)), (1414213562373, ((1, 2),)),
        (2000000000000, ((1, 1), (1, 1))), (2000000000000, ((2, 1),)),
        (2236067977499, ((1, 5),)), (2414213562373, ((1, 1), (1, 2)))],
    2: [(1000000000000, ((1, 1),)), (1414213562373, ((1, 2),)),
        (2000000000000, ((1, 1), (1, 1))), (2000000000000, ((2, 1),)),
        (2236067977499, ((1, 5),)), (2414213562373, ((1, 1), (1, 2))),
        (2828427124746, ((1, 2), (1, 2))), (2828427124746, ((2, 2),)),
        (3000000000000, ((1, 1), (1, 1), (1, 1))),
        (3000000000000, ((1, 1), (2, 1))), (3000000000000, ((3, 1),))],
}

FW69 = ClassFramework(80)
BOUNDS69 = {k: bound_int(k, 69, E12) for k in (2, 3, 4)}

def case_eff_bound(k, extras):
    eb = BOUNDS69[k]
    for (c, (a, b)) in extras:
        l2 = a * a + b * b
        eb -= flo12(l2) + flo12(c * c * l2)
    return eb

def run_case_xr(k, extras):
    """Full per-case third-vantage derivation: enumeration count (XR2),
    closed count (XR3), cyclicity (XR4)."""
    removed = frozenset((a, b) for (_, (a, b)) in extras)
    need = 69 - len(extras)
    eb = case_eff_bound(k, extras)
    tx = -sum((c + 1) * a for (c, (a, b)) in extras)
    ty = -sum((c + 1) * b for (c, (a, b)) in extras)
    enumerated = FW69.enum_count(need, eb, removed)
    closed = FW69.closed_count(need, eb, removed, (tx, ty))
    cyc = 0
    if closed:
        sets = FW69.closed_sets(need, eb, removed, (tx, ty))
        assert len(sets) == closed, (len(sets), closed)
        for dirs in sets:
            pairs = []
            for (c, (a, b)) in extras:
                pairs.append(((c + 1) * a, (c + 1) * b))
            pairs.extend(dirs)
            dirlist = []
            for (c, (a, b)) in extras:
                dirlist.append((a, b))
            dirlist.extend(dirs)
            verts, closed_flag = polygon_from_chords(list(zip(pairs, dirlist)))
            assert closed_flag, "accumulated polygon does not close"
            if cyclic_frac(verts):
                cyc += 1
    return {"k": k, "extras": [[c, a, b] for (c, (a, b)) in extras],
            "effBound": eb, "enumerated": enumerated,
            "closed": closed, "cyclic": cyc}

# ================= checks =================
def xr0_consts():
    assert PLO12[69] == 267701108599501, PLO12[69]
    assert PLO18[69] == 267701108599535744382, PLO18[69]
    assert PLO12[68] == 261870156704656, PLO12[68]
    assert PLO12[70] == 273532060494346, PLO12[70]
    assert PLO18[70] == 273532060494381044852, PLO18[70]
    assert PLO12[71] == 279363012389191, PLO12[71]
    b = BOUNDS69
    assert b[2] == 270828431372549 and b[3] == 270242647058823 and b[4] == 269656862745098, b
    w = {k: b[k] - PLO12[69] for k in (2, 3, 4)}
    assert w[4] == 1955754145597 and w[3] == 2541538459322 and w[2] == 3127322773048, w
    b18 = {k: bound_int(k, 69, E18) for k in (2, 3, 4)}
    # Well-posed precision monotonicity: finer-scale floors are >= coarser
    # floors scaled up. (The real-valued window comparison between E12 and
    # E18 is NOT well-posed at the 1e-18 level for k=2,3; the meaningful
    # cross-precision check is the t-structure-list subset relation, done
    # in xr1_tstructs.)
    assert all(b18[k] >= b[k] * 10**6 for k in (2, 3, 4)), "bound floor monotonicity"
    assert PLO18[69] >= PLO12[69] * 10**6, "PLO floor monotonicity"
    # m >= 70 exclusion, both precisions
    assert PLO12[70] > b[2] and PLO18[70] > b18[2]
    # forcing: length >= 9 element forces sum >= P(68) + 9 > budget_2
    f12 = PLO12[68] + flo12(81)
    f18 = PLO18[68] + flo18(81)
    assert f12 > b[2] and f18 > b18[2]
    dom = FW69.dom
    assert len(dom) == 152, len(dom)
    assert all(v[2] <= 80 for v in dom)
    assert all(v[2] >= 81 for v in PRIM[152:])
    dset = set((v[0], v[1]) for v in dom)
    assert all((-a, -b) in dset for (a, b) in dset), "domain not negation-closed"
    TOT = sum(flo12(v[2]) for v in dom)
    assert TOT == 889465418360828, TOT
    return {"P69_12": PLO12[69], "P69_18": PLO18[69],
            "budgets": b, "windows": w, "TOT": TOT,
            "domain": 152, "m70_margin_12": PLO12[70] - b[2],
            "forcing_margin_12": f12 - b[2],
            "classes": FW69.L, "class_mults": {str(l2): FW69.mult[l2] for l2 in FW69.l2s}}

def xr1_tstruct():
    res = {}
    for k in (4, 3, 2):
        w = BOUNDS69[k] - PLO12[69]
        got = t_structures_xr(w, FW69)
        exp_items = sorted(items for (_, items) in PUBLISHED_STRUCTS[k])
        got_items = sorted(tuple(sorted(x)) for x in got)
        assert got_items == exp_items, (k, got_items)
        # 1e18 necessity: the 1e18 subcase list is a subset (window18 <= window12)
        w18 = bound_int(k, 69, E18) - PLO18[69]
        got18 = t_structures_xr(w18, FW69, E=E18)
        assert set(tuple(sorted(x)) for x in got18).issubset(set(got_items)), (k, "L18 not subset")
        res[k] = len(got)
    assert res == {4: 2, 3: 6, 2: 11}, res
    # case expansion
    structs = {k: [list(items) for (_, items) in PUBLISHED_STRUCTS[k]] for k in (4, 3, 2)}
    counts = {}
    keys = {}
    for k in (4, 3, 2):
        cases = expand_cases(FW69, [[]] + structs[k])
        counts[k] = len(cases)
        keys[k] = set(case_key(e) for e in cases)
        for e in cases:
            vs = [v for (_, v) in e]
            assert len(vs) == len(set(vs)), "pinned vectors not distinct"
    assert counts == {4: 9, 3: 43, 2: 73}, counts
    # cross with the published per-case list
    pub = json.load(open(PUBLISHED_CASES_PATH))
    assert len(pub) == 125, len(pub)
    pub_keys = set()
    for r in pub:
        ex = [(e[0], (e[1], e[2])) for e in r["extras"]]
        pub_keys.add(case_key(ex))
    mine = keys[4] | keys[3] | keys[2]
    assert mine == pub_keys, ("case-key sets differ",
                              sorted(mine - pub_keys)[:3], sorted(pub_keys - mine)[:3])
    return {"subcases": {str(k): res[k] for k in res},
            "cases": {str(k): counts[k] for k in counts},
            "case_keys_match_published": True, "L18_subset": True}

def xr2_enum_comb():
    pub = json.load(open(PUBLISHED_CASES_PATH))
    by_key = {}
    for r in pub:
        ex = [(e[0], (e[1], e[2])) for e in r["extras"]]
        by_key[(r["k"], case_key(ex))] = r
    rows = []
    mismatch = []
    for k in (4, 3, 2):
        structs = [[]] + [list(items) for (_, items) in PUBLISHED_STRUCTS[k]]
        for extras in expand_cases(FW69, structs):
            eb = case_eff_bound(k, extras)
            removed = frozenset((a, b) for (_, (a, b)) in extras)
            need = 69 - len(extras)
            enum = FW69.enum_count(need, eb, removed)
            r = by_key[(k, case_key(extras))]
            if r["effBound"] != eb:
                mismatch.append(("effBound", case_key(extras), r["effBound"], eb))
            if r["enumerated"] != enum:
                mismatch.append(("enumerated", case_key(extras), r["enumerated"], enum))
            rows.append({"k": k, "key": str(case_key(extras)),
                         "published_enum": r["enumerated"], "xr_enum": enum})
    assert not mismatch, mismatch[:5]
    tot = {}
    for k in (4, 3, 2):
        rs = [r for r in rows if r["k"] == k]
        tot[k] = sum(r["xr_enum"] for r in rs)
    assert tot[4] == 2042456 and tot[3] == 20830280 and tot[2] == 150465248, tot
    grand = sum(tot.values())
    assert grand == 173337984, grand
    return {"per_case_match": 125, "per_k": {str(k): tot[k] for k in tot},
            "grand": grand,
            "method": "search-free class-count-vector binomial products"}

def xr3_closed_classstate():
    pub = json.load(open(PUBLISHED_CASES_PATH))
    by_key = {}
    for r in pub:
        ex = [(e[0], (e[1], e[2])) for e in r["extras"]]
        by_key[(r["k"], case_key(ex))] = r
    rows = []
    for k in (4, 3, 2):
        structs = [[]] + [list(items) for (_, items) in PUBLISHED_STRUCTS[k]]
        for extras in expand_cases(FW69, structs):
            eb = case_eff_bound(k, extras)
            removed = frozenset((a, b) for (_, (a, b)) in extras)
            need = 69 - len(extras)
            tx = -sum((c + 1) * a for (c, (a, b)) in extras)
            ty = -sum((c + 1) * b for (c, (a, b)) in extras)
            closed = FW69.closed_count(need, eb, removed, (tx, ty))
            r = by_key[(k, case_key(extras))]
            assert r["closed"] == closed, (case_key(extras), r["closed"], closed)
            rows.append({"k": k, "key": str(case_key(extras)),
                         "published_closed": r["closed"], "xr_closed": closed})
    tot = {}
    for k in (4, 3, 2):
        rs = [r for r in rows if r["k"] == k]
        tot[k] = sum(r["xr_closed"] for r in rs)
    assert tot[4] == 3744 and tot[3] == 28088 and tot[2] == 186904, tot
    grand = sum(tot.values())
    assert grand == 218736, grand
    return {"per_case_match": 125, "per_k": {str(k): tot[k] for k in tot},
            "grand": grand,
            "method": "class-state profile counting (no subset DFS)"}

def xr4_cyclic_fraction():
    pub = json.load(open(PUBLISHED_CASES_PATH))
    by_key = {}
    for r in pub:
        ex = [(e[0], (e[1], e[2])) for e in r["extras"]]
        by_key[case_key(ex)] = r
    total_closed = 0
    total_cyc = 0
    per_k = {}
    for k in (4, 3, 2):
        structs = [[]] + [list(items) for (_, items) in PUBLISHED_STRUCTS[k]]
        kc = 0
        kclosed = 0
        for extras in expand_cases(FW69, structs):
            r = run_case_xr(k, extras)
            assert r["cyclic"] == 0, ("CYCLIC CANDIDATE", r)
            kc += r["cyclic"]
            kclosed += r["closed"]
        per_k[k] = {"closed": kclosed, "cyclic": kc}
        total_closed += kclosed
        total_cyc += kc
    assert total_closed == 218736, total_closed
    assert total_cyc == 0, total_cyc
    return {"closed_tested": total_closed, "cyclic": 0,
            "per_k": {str(k): per_k[k] for k in per_k},
            "method": "exact Fraction circumcircle (2x2 Cramer)"}

def xr5_n70_repro():
    fw = ClassFramework(50)
    assert len(fw.dom) == 96, len(fw.dom)
    def run70(k, extras):
        eb = bound_int(k, 70, E12)
        for (c, (a, b)) in extras:
            l2 = a * a + b * b
            eb -= flo12(l2) + flo12(c * c * l2)
        removed = frozenset((a, b) for (_, (a, b)) in extras)
        need = 70 - len(extras)
        tx = -sum((c + 1) * a for (c, (a, b)) in extras)
        ty = -sum((c + 1) * b for (c, (a, b)) in extras)
        enum = fw.enum_count(need, eb, removed)
        closed = fw.closed_count(need, eb, removed, (tx, ty))
        cyc = 0
        if closed:
            sets = fw.closed_sets(need, eb, removed, (tx, ty))
            assert len(sets) == closed
            for dirs in sets:
                pairs = []
                dirlist = []
                for (c, (a, b)) in extras:
                    pairs.append(((c + 1) * a, (c + 1) * b))
                    dirlist.append((a, b))
                pairs.extend(dirs)
                dirlist.extend(dirs)
                verts, cf = polygon_from_chords(list(zip(pairs, dirlist)))
                assert cf
                if cyclic_frac(verts):
                    cyc += 1
        return enum, closed, cyc
    assert run70(4, []) == (28, 4, 0), run70(4, [])
    assert run70(3, []) == (4740, 28, 0), run70(3, [])
    assert run70(2, []) == (122288, 184, 0), run70(2, [])
    for u in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
        assert run70(2, [(1, u)]) == (476, 0, 0), (u, run70(2, [(1, u)]))
    return {"k4": "28/4/0", "k3": "4740/28/0", "k2": "122288/184/0",
            "t2": "476/0/0 x4 units",
            "note": "published K2541 counts reproduced by the class framework"}

def xr6_controls():
    # POS: n=4, m=8, k=4 — the real 8-point circle must be found
    fw = ClassFramework(50)
    eb = bound_int(4, 4, E12)
    enum = fw.enum_count(8, eb, frozenset())
    closed = fw.closed_count(8, eb, frozenset(), (0, 0))
    assert enum == 1, enum
    assert closed == 1, closed
    sets = fw.closed_sets(8, eb, frozenset(), (0, 0))
    assert len(sets) == 1
    verts, cf = polygon_from_chords([((a, b), (a, b)) for (a, b) in sets[0]])
    assert cf
    assert cyclic_frac(verts), "8-point circle NOT detected — false negative!"
    s = 3
    oct_pts = [(1, 0), (s - 1, 0), (s, 1), (s, s - 1), (s - 1, s), (1, s), (0, s - 1), (0, 1)]
    # translation-invariant comparison
    def norm(vs):
        mx = min(x for x, y in vs); my = min(y for x, y in vs)
        return sorted((x - mx, y - my) for x, y in vs)
    assert norm(verts) == norm(oct_pts), "vertices mismatch"
    # T-REAL: n=7 real circle with a t=4 chord
    pts = [(0, 5), (1, 5), (3, 4), (4, 1), (4, 2)]
    for (x, y) in pts:
        assert (2 * x - 1) ** 2 + (2 * y - 3) ** 2 == 50, (x, y)
    assert all(0 <= x <= 6 and 0 <= y <= 6 for (x, y) in pts)
    corners = [(0, 0), (6, 0), (0, 6), (6, 6)]
    assert not any((2 * x - 1) ** 2 + (2 * y - 3) ** 2 == 50 for (x, y) in corners)
    order = sorted(pts, key=lambda p: math.atan2(p[1] - 1.5, p[0] - 0.5))
    chords = []
    for i in range(5):
        dx = order[(i + 1) % 5][0] - order[i][0]
        dy = order[(i + 1) % 5][1] - order[i][1]
        chords.append((dx, dy))
    assert sum(c[0] for c in chords) == 0 and sum(c[1] for c in chords) == 0
    tstruct = []
    for (dx, dy) in chords:
        g = math.gcd(abs(dx), abs(dy))
        tstruct.append((g, (dx // g, dy // g)))
    big = [(t, w) for (t, w) in tstruct if t >= 2]
    assert big == [(4, (1, -1))], big
    dirs = [w for (_, w) in tstruct]
    assert len(set(dirs)) == 5
    pairs = list(zip(chords, dirs))
    verts, cf = polygon_from_chords(pairs)
    assert cf
    assert cyclic_frac(verts), "real t>=2 circle rejected — false negative!"
    assert norm(verts) == norm(pts), "vertex mismatch (t-real)"
    # perturbation must fail
    pbad = pts[:]
    pbad[2] = (3, 5)
    assert (2 * 3 - 1) ** 2 + (2 * 5 - 3) ** 2 != 50
    order2 = sorted(pbad, key=lambda p: math.atan2(p[1] - 1.5, p[0] - 0.5))
    chords2 = []
    for i in range(5):
        chords2.append((order2[(i + 1) % 5][0] - order2[i][0],
                        order2[(i + 1) % 5][1] - order2[i][1]))
    if sum(c[0] for c in chords2) == 0 and sum(c[1] for c in chords2) == 0:
        g2 = [math.gcd(abs(dx), abs(dy)) for (dx, dy) in chords2]
        d2 = [(dx // gg, dy // gg) for (dx, dy), gg in zip(chords2, g2)]
        v2, cf2 = polygon_from_chords(list(zip(chords2, d2)))
        if cf2:
            assert not cyclic_frac(v2), "perturbed circle accepted"
    # NEG: unit square cyclic; perturbed not
    assert cyclic_frac([(0, 0), (1, 0), (1, 1), (0, 1)])
    assert not cyclic_frac([(0, 0), (1, 0), (1, 1), (2, 3)])
    s5 = 5
    oct2 = [(1, 0), (s5 - 1, 0), (s5, 1), (s5, s5 - 1), (s5 - 1, s5), (1, s5), (0, s5 - 1), (0, 1)]
    assert cyclic_frac(oct2)
    bad = oct2[:]
    bad[2] = (s5, 2)
    assert not cyclic_frac(bad)
    return {"pos_n4m8": "detected (enum=1 closed=1 cyclic=1, vertices match)",
            "t_real_n7": "accepted, vertices match, perturbation rejected",
            "neg": "unit square + s=5 octagon cyclic, perturbations rejected"}

def xr7_label_cross():
    pub = json.load(open(PUBLISHED_CASES_PATH))
    by_key = {}
    for r in pub:
        ex = [(e[0], (e[1], e[2])) for e in r["extras"]]
        by_key[case_key(ex)] = r
    my_closed = defaultdict(int)
    my_enum = defaultdict(int)
    my_cases = defaultdict(int)
    for k in (4, 3, 2):
        structs = [[]] + [list(items) for (_, items) in PUBLISHED_STRUCTS[k]]
        for extras in expand_cases(FW69, structs):
            lab = f"k{k}|{label_of(extras)}"
            eb = case_eff_bound(k, extras)
            removed = frozenset((a, b) for (_, (a, b)) in extras)
            need = 69 - len(extras)
            tx = -sum((c + 1) * a for (c, (a, b)) in extras)
            ty = -sum((c + 1) * b for (c, (a, b)) in extras)
            enum = FW69.enum_count(need, eb, removed)
            closed = FW69.closed_count(need, eb, removed, (tx, ty))
            my_enum[lab] += enum
            my_closed[lab] += closed
            my_cases[lab] += 1
    assert len(my_closed) == 22, sorted(my_closed)
    for lab in my_closed:
        assert my_closed[lab] == LABEL_CLOSED_2105Z[lab], (lab, my_closed[lab], LABEL_CLOSED_2105Z[lab])
        assert my_enum[lab] == LABEL_ENUM_2000Z[lab], (lab, my_enum[lab], LABEL_ENUM_2000Z[lab])
        assert my_cases[lab] == LABEL_CASES_2000Z[lab], (lab, my_cases[lab])
    assert sum(my_closed.values()) == 218736
    assert sum(my_enum.values()) == 173337984
    return {"labels": 22, "closed_match_2105z": True,
            "enum_match_2000z_fold": True, "case_counts_match": True,
            "rows": {lab: {"cases": my_cases[lab], "enum": my_enum[lab],
                           "closed": my_closed[lab]} for lab in sorted(my_closed)}}

def xr8_mutations():
    # MUT-A: budget loosened by one paid swap flo12(74)-flo12(73)
    base = FW69.enum_count(69, BOUNDS69[4], frozenset())
    assert base == 1920600, base
    widen = flo12(74) - flo12(73)
    mut_a = FW69.enum_count(69, BOUNDS69[4] + widen, frozenset())
    assert mut_a == 2682152, (mut_a, "published mutation anchor is 2682152")
    # MUT-B: broken cyclicity must be caught by the positive control
    global cyclic_frac
    orig = cyclic_frac
    def broken(v):
        return False
    cyclic_frac = broken
    try:
        xr6_controls()
        raise AssertionError("broken cyclicity not caught")
    except AssertionError as e:
        if "not caught" in str(e):
            raise
    finally:
        cyclic_frac = orig
    assert xr6_controls()["neg"]  # restored
    # MUT-C: broken closure filter (target check dropped) -> closed == enumerated
    eb = BOUNDS69[4]
    # emulate: target (0,0) vs counting all leaves: count all profiles at need
    suf, mfree = FW69._sufmin(frozenset(), 69)
    total_all = 0
    def rec_all(i, rem, s, prod):
        nonlocal total_all
        if rem == 0:
            total_all += prod; return
        if i >= FW69.L: return
        if s + suf[i][rem] > eb: return
        fi = FW69.f[FW69.l2s[i]]
        for n in range(0, min(mfree[i], rem) + 1):
            ns = s + n * fi
            if ns + suf[i + 1][rem - n] > eb: continue
            rec_all(i + 1, rem - n, ns, prod * math.comb(mfree[i], n))
    rec_all(0, 69, 0, 1)
    assert total_all == 1920600 == base
    # with a broken closure filter the "closed" count would equal this;
    # the real closed count differs (data-level pin)
    real_closed = FW69.closed_count(69, eb, frozenset(), (0, 0))
    assert real_closed == 3496 != total_all, "closure pin degenerate"
    # MUT-D: class multiplicity corruption (unit class 4 -> 3)
    fw_save = FW69.mult[1]
    FW69.mult[1] = 3
    try:
        mut_d = FW69.enum_count(69, eb, frozenset())
    finally:
        FW69.mult[1] = fw_save
    assert mut_d != base, (mut_d, base)
    # MUT-E: state-table corruption (drop one subset realization of a state)
    tables = FW69._state_tables(frozenset())
    # pinned victim: class 8, state (n=6, sx=0, sy=0) has 4 realizations and
    # is on the counting path; decrementing it changes closed 3496 -> 3456
    cls8 = tables[8][0]
    victim = (6, 0, 0)
    assert cls8.get(victim) == 4, ("victim state missing", cls8.get(victim))
    cls8[victim] -= 1
    try:
        mut_e = FW69.closed_count(69, eb, frozenset(), (0, 0))
    finally:
        cls8[victim] += 1
    assert mut_e == 3456, (mut_e, "expected 3456 (base 3496)")
    assert mut_e != real_closed, (mut_e, real_closed)
    # MUT-F: budget constant corruption (-239k -> -238k)
    def bound_corrupt(k):
        num = 4 * 68 * 408 - 238 * k
        return (num * E12) // 408
    mut_f = FW69.enum_count(69, bound_corrupt(4), frozenset())
    assert mut_f != base, (mut_f, base)
    return {"mut_a_budget_widen": {"base": base, "widened": mut_a,
                                    "published_anchor": 2682152},
            "mut_b_broken_cyclic": "caught by positive control",
            "mut_c_closure_pin": {"all_profiles": total_all, "real_closed": real_closed},
            "mut_d_mult_corrupt": {"mutated": mut_d, "base": base},
            "mut_e_state_corrupt": {"victim": "class8/(6,0,0)", "ways": 4,
                                    "mutated": mut_e, "base": real_closed},
            "mut_f_bound_corrupt": {"mutated": mut_f, "base": base}}

def main():
    t0 = time.monotonic()
    print(" XR0-CONSTS", file=sys.stderr)
    check("XR0-CONSTS", xr0_consts)
    print(" XR1-TSTRUCT", file=sys.stderr)
    check("XR1-TSTRUCT", xr1_tstruct)
    print(" XR2-ENUM-COMB (search-free)", file=sys.stderr)
    check("XR2-ENUM-COMB", xr2_enum_comb)
    print(" XR3-CLOSED-CLASSSTATE", file=sys.stderr)
    check("XR3-CLOSED-CLASSSTATE", xr3_closed_classstate)
    print(" XR4-CYCLIC-FRACTION (materializing all closed sets)", file=sys.stderr)
    check("XR4-CYCLIC-FRACTION", xr4_cyclic_fraction)
    check("XR5-N70-REPRO", xr5_n70_repro)
    check("XR6-CONTROLS", xr6_controls)
    check("XR7-LABEL-CROSS", xr7_label_cross)
    check("XR8-MUTATIONS", xr8_mutations)
    allpass = BAD == 0
    log = {"meta": {"kit": "circle-69-closure-xcheck-2315z-20261216",
                    "allPass": allpass, "checks": len(CHECKS)},
           "allPass": allpass,
           "conclusion": ("third-vantage verification of maxCircle(69) < 69: "
                          "all layers agree" if allpass else "INCONCLUSIVE"),
           "checks": CHECKS}
    out_path = sys.argv[1] if len(sys.argv) > 1 else "output/xr-log.json"
    with open(out_path, "w") as f:
        json.dump(log, f, indent=1, sort_keys=True)
        f.write("\n")
    print(f"allPass={allpass} checks={len(CHECKS)}")
    print("CONCLUSION: " + ("K2542 third vantage — all layers agree, cyclic 0"
                            if allpass else "INCONCLUSIVE"))
    print(f"[total {time.monotonic()-t0:.1f}s]", file=sys.stderr)
    sys.exit(0 if allpass else 1)

PUBLISHED_CASES_PATH = "evidence/node-forward-all.json"
if __name__ == "__main__":
    # argv[1] = output log path (default output/xr-log.json)
    # argv[2] = published per-case file (default evidence/node-forward-all.json)
    if len(sys.argv) > 2:
        PUBLISHED_CASES_PATH = sys.argv[2]
    main()
