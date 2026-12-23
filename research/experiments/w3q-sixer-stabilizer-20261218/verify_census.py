"""Independent verification of we6_set_census.py / output/we6_set_census.json (K3069).

Reused (allowed shared data sources):
  * e6.lines(), e6.meet_matrix(), e6.generators(), e6.enumerate_group()
    (the W(E6) group/lines/meet model)
  * the submitted sixer/tritangent helper definitions, only as a cross-check
    after re-deriving the object sets independently.

Re-derived from scratch in this file:
  * conjugacy classes of W(E6) (orbit closure under conjugation by generators)
  * trace and determinant of the action on NS from the 27x7 line-class matrix
  * sixers, tritangent planes, double sixes, pairs, flags, incidences
  * all ten actions and all cycle types, fixed counts
  * distinct counts / collision groups / pair separation
  * permutation-character multiplicities from the supplied character table
  * zeta strings and all displayed isomorphisms / equivariance

Writes census_verify_results.json and prints a human-readable log.
"""
import sys
import os
import json
import re
import time
from collections import defaultdict, Counter
from fractions import Fraction
from math import gcd

sys.dont_write_bytecode = True        # never write __pycache__ into the repo

SCRATCH = r"C:\Users\yuubi\zeta_round5"
EXP = (r"C:\Users\yuubi\ghq\github.com\yuubinnkyoku\kyouen-researches"
       r"\research\experiments\w3q-sixer-stabilizer-20261218")
E6DIR = (r"C:\Users\yuubi\ghq\github.com\yuubinnkyoku\kyouen-researches"
         r"\research\experiments\w3q-e6-trace-set-20261217")
sys.path.insert(0, E6DIR)
import e6  # noqa: E402

T0 = time.time()
LOG = []


def log(*args):
    s = " ".join(str(a) for a in args)
    print(s, flush=True)
    LOG.append(s)


def lcm(a, b):
    return a * b // gcd(a, b)


def cycle_type(p):
    """Cycle type of a permutation given as a list/tuple of images."""
    n = len(p)
    seen = [False] * n
    out = []
    for i in range(n):
        if not seen[i]:
            j = i
            ln = 0
            while not seen[j]:
                seen[j] = True
                j = p[j]
                ln += 1
            out.append(ln)
    return tuple(sorted(out, reverse=True))


def perm_inv(p):
    q = [0] * len(p)
    for i, x in enumerate(p):
        q[x] = i
    return tuple(q)


def cycle_order(ct):
    o = 1
    for x in ct:
        o = lcm(o, x)
    return o


def is_bijection(act):
    return sorted(act) == list(range(len(act)))


def det_frac(M):
    n = len(M)
    a = [[Fraction(x) for x in row] for row in M]
    det = Fraction(1)
    for col in range(n):
        piv = None
        for r in range(col, n):
            if a[r][col] != 0:
                piv = r
                break
        if piv is None:
            return Fraction(0)
        if piv != col:
            a[col], a[piv] = a[piv], a[col]
            det = -det
        det *= a[col][col]
        inv = Fraction(1) / a[col][col]
        for r in range(col + 1, n):
            f = a[r][col] * inv
            if f:
                for c in range(col, n):
                    a[r][c] -= f * a[col][c]
    return det


def mat_inv(A):
    n = len(A)
    a = [[Fraction(A[i][j]) for j in range(n)] +
         [Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if a[r][col] != 0:
                piv = r
                break
        if piv is None:
            raise ValueError("singular matrix")
        a[col], a[piv] = a[piv], a[col]
        pv = a[col][col]
        a[col] = [x / pv for x in a[col]]
        for r in range(n):
            if r != col and a[r][col] != 0:
                f = a[r][col]
                a[r] = [a[r][c] - f * a[col][c] for c in range(2 * n)]
    return [row[n:] for row in a]


# =====================================================================
# 1. Group, classes, class invariants
# =====================================================================
lines = e6.lines()
meet = e6.meet_matrix()
nl = len(lines)
assert nl == 27

meet_ok = (
    all(meet[i][i] == -1 for i in range(nl))
    and all(meet[i][j] == meet[j][i] for i in range(nl) for j in range(nl))
    and all(meet[i][j] in (-1, 0, 1) for i in range(nl) for j in range(nl))
    and all(sum(1 for j in range(nl) if meet[i][j] == 1) == 10 for i in range(nl))
)
adj = [[1 if (i != j and meet[i][j] == 1) else 0 for j in range(nl)]
       for i in range(nl)]
lamset, muset = set(), set()
for i in range(nl):
    for j in range(i + 1, nl):
        common = sum(adj[i][x] * adj[j][x] for x in range(nl))
        (lamset if adj[i][j] else muset).add(common)
log("lines:", nl, "meet symmetric/diag/degree ok:", meet_ok,
    "srg lambda/mu:", sorted(lamset), sorted(muset))
assert meet_ok and sorted(lamset) == [1] and sorted(muset) == [5]

gens = e6.generators()
ginv = [perm_inv(g) for g in gens]
gen_ok = all(
    is_bijection(g) and
    all(meet[g[i]][g[j]] == meet[i][j] for i in range(nl) for j in range(nl))
    for g in gens)
gen_orders = [cycle_order(cycle_type(g)) for g in gens]
log("generators:", len(gens), "all permute lines preserving meet:", gen_ok,
    "orders:", gen_orders)
assert gen_ok

group = e6.enumerate_group(gens)
group_list = list(group)
group_set = set(group_list)
order_W = len(group_list)
log("|W(E6)| enumerated:", order_W, "(%.1fs)" % (time.time() - T0))
assert order_W == 51840
assert all(perm_inv(g) in group_set for g in gens)


def conj(g, gi, p):
    """g p g^{-1}, acting on points: i -> g[p[gi[i]]]."""
    return tuple(g[p[gi[i]]] for i in range(nl))


# Conjugacy classes: orbit closure under conjugation by the generators.
unassigned = set(group_list)
classes = []
while unassigned:
    start = next(iter(unassigned))
    orb = {start}
    front = [start]
    while front:
        nxt = []
        for x in front:
            for g, gi in zip(gens, ginv):
                y = conj(g, gi, x)
                if y not in orb:
                    orb.add(y)
                    nxt.append(y)
        front = nxt
    unassigned -= orb
    classes.append(orb)

class_sizes = sorted(len(o) for o in classes)
log("conjugacy classes:", len(classes), "sizes sum:", sum(class_sizes),
    "sizes:", class_sizes, "(%.1fs)" % (time.time() - T0))
assert len(classes) == 25 and sum(class_sizes) == 51840

# ---- independent NS representation: U = (C^T C)^{-1} C^T P C
C = [list(v) for v in lines]
Gram = [[sum(C[r][i] * C[r][j] for r in range(nl)) for j in range(7)]
        for i in range(7)]
invGram = mat_inv(Gram)


def ns_matrix(p):
    """7x7 matrix of (U^T) where U is the action on NS = Z^7.

    U^T = (C^T C)^{-1} C^T P C, so C U^T = P C.  Trace and determinant
    are unchanged by the transpose.
    """
    # B[k][i] = (C^T P C)_{k,i} = sum_j C[j,k] C[p[j],i]
    B = [[sum(C[j][k] * C[p[j]][i] for j in range(nl)) for i in range(7)]
         for k in range(7)]
    U = [[sum(invGram[i][k] * B[k][j] for k in range(7)) for j in range(7)]
         for i in range(7)]
    for row in U:
        for x in row:
            assert x.denominator == 1, x
    return [[int(x) for x in row] for row in U]


def trace_of(p):
    U = ns_matrix(p)
    return sum(U[i][i] for i in range(7))


def verify_ns(p):
    """Check C U^T = P C and det(U) in {+1,-1}; return (trace, det)."""
    UT = ns_matrix(p)
    for i in range(nl):
        for m in range(7):
            lhs = sum(C[i][k] * UT[k][m] for k in range(7))
            assert lhs == C[p[i]][m], (i, m, lhs, C[p[i]][m])
    det = det_frac(UT)
    assert det in (1, -1), det
    return sum(UT[i][i] for i in range(7)), int(det)


fs = json.load(open(os.path.join(EXP, "output", "field_spectrum.json"),
                    encoding="utf-8"))
pc = {e["short_label"]: e for e in fs["per_class"]}
labels = sorted(pc, key=lambda c: int(c[1:]))
lab_by_tri = {}
for lab in labels:
    e = pc[lab]
    tri = (int(e["order"]), int(e["trace"]), tuple(e["cycle_type_27"]))
    assert tri not in lab_by_tri
    lab_by_tri[tri] = lab
assert len(lab_by_tri) == 25

class_rows = []
tri_seen = {}
for orb in classes:
    rep = min(orb)
    ct = cycle_type(rep)
    order = cycle_order(ct)
    tr, det = verify_ns(rep)
    tri = (order, tr, ct)
    assert tri in lab_by_tri
    lab = lab_by_tri[tri]
    # invariants must be constant on the class: check a few other members
    others = sorted(orb)[:4] + sorted(orb)[-2:]
    for x in others:
        assert cycle_type(x) == ct
        assert trace_of(x) == tr
        assert int(det_frac(ns_matrix(x))) == det
        # parity of the 27-line permutation
        assert (1 if (nl - len(cycle_type(x))) % 2 == 0 else -1) == \
               (1 if (nl - len(ct)) % 2 == 0 else -1)
    par = 1 if (nl - len(ct)) % 2 == 0 else -1
    class_rows.append({
        "label": lab, "size": len(orb), "order": order, "trace": tr,
        "cycle_type_27": list(ct), "parity_on_27_lines": par,
        "det_reflection_rep": det, "representative": list(rep),
    })
    assert tri not in tri_seen
    tri_seen[tri] = lab

# match all labels, class sizes and field_spectrum triples
assert {r["label"] for r in class_rows} == set(labels)
for r in class_rows:
    assert r["size"] == int(pc[r["label"]]["size"]), r["label"]
labels_from_classes = {r["label"]: r for r in class_rows}
log("class invariants matched field_spectrum labels:",
    sum(1 for r in class_rows if r["label"] in pc), "/ 25")
log("class sizes match field_spectrum:",
    all(r["size"] == int(pc[r["label"]]["size"]) for r in class_rows))

# =====================================================================
# 2. Character table validation (supplied table, tested independently)
# =====================================================================
ctj = json.load(open(os.path.join(EXP, "output", "w_e6_character_table.json"),
                     encoding="utf-8"))
chi = ctj["character_values"]
degrees = ctj["degrees"]
assert ctj["labels"] == labels
assert len(chi) == 25 and all(len(r) == 25 for r in chi)
sizes = [labels_from_classes[l]["size"] for l in labels]
assert sum(sizes) == 51840

orthonormal = all(
    sum(sizes[k] * chi[i][k] * chi[j][k] for k in range(25)) ==
    (51840 if i == j else 0)
    for i in range(25) for j in range(25))
column_orth = all(
    sum(chi[i][a] * chi[i][b] for i in range(25)) ==
    (51840 // sizes[a] if a == b else 0)
    for a in range(25) for b in range(25))
sum_sq_deg = sum(d * d for d in degrees)
log("character table: orthonormal:", orthonormal,
    "column orthogonality:", column_orth,
    "sum deg^2:", sum_sq_deg, "sum|C|:", sum(sizes))
assert orthonormal and column_orth and sum_sq_deg == 51840

# Row 1 is trivial; row 0 should be the sign (det of reflection rep).
trivial_ok = all(chi[1][k] == 1 for k in range(25))
sign_ok = all(chi[0][k] == labels_from_classes[labels[k]]["det_reflection_rep"]
              for k in range(25))
sign_by_deg1 = [i for i, d in enumerate(degrees) if d == 1]
log("row 1 trivial:", trivial_ok, "; row 0 == det(reflection rep):", sign_ok,
    "; degree-1 rows:", sign_by_deg1)
assert trivial_ok and sign_ok and sign_by_deg1 == [0, 1]

# parity on 27 lines is trivial (all even) -- record it
log("27-line parity trivial on all classes:",
    all(r["parity_on_27_lines"] == 1 for r in class_rows))

# =====================================================================
# 3. Natural W(E6)-sets: independently enumerate / verify
# =====================================================================
log("\n--- object sets (%.1fs) ---" % (time.time() - T0))

# --- sixers: 6 pairwise skew lines
skew_adj = [set(j for j in range(nl) if j != i and meet[i][j] == 0)
            for i in range(nl)]
six_set = set()


def rec_six(chosen, cand):
    if len(chosen) == 6:
        six_set.add(frozenset(chosen))
        return
    for idx, v in enumerate(cand):
        nxt = [w for w in cand[idx + 1:] if w in skew_adj[v]]
        if len(chosen) + 1 + len(nxt) >= 6:
            rec_six(chosen + [v], nxt)


rec_six([], list(range(nl)))
six = sorted(six_set, key=lambda s: tuple(sorted(s)))
log("sixers (6 pairwise skew lines):", len(six))
assert len(six) == 72
assert all(len(s) == 6 and
           all(meet[a][b] == 0 for a in s for b in s if a != b) for s in six)

# --- tritangent planes: 3 pairwise intersecting lines
tri_set = set()
for i in range(nl):
    for j in range(i + 1, nl):
        if meet[i][j] != 1:
            continue
        for k in range(j + 1, nl):
            if meet[i][k] == 1 and meet[j][k] == 1:
                tri_set.add(frozenset((i, j, k)))
planes = sorted(tri_set, key=lambda s: tuple(sorted(s)))
log("tritangent planes (3 pairwise intersecting lines):", len(planes))
assert len(planes) == 45

# every intersecting pair in exactly one plane; every plane has 3 pairs
pair_plane_count = defaultdict(int)
for P in planes:
    ps = sorted(P)
    for a in range(3):
        for b in range(a + 1, 3):
            pair_plane_count[(ps[a], ps[b])] += 1
int_pairs_all = [(i, j) for i in range(nl) for j in range(i + 1, nl)
                 if meet[i][j] == 1]
assert set(pair_plane_count) == set(int_pairs_all)
assert all(v == 1 for v in pair_plane_count.values())
# the NS formula h - l_i - l_j is the third line
h = e6.h_class()
idx_line = {v: i for i, v in enumerate(lines)}
for (i, j) in int_pairs_all:
    k = idx_line.get(tuple(h[t] - lines[i][t] - lines[j][t] for t in range(7)))
    assert k is not None and frozenset((i, j, k)) in tri_set
log("  each intersecting pair lies in a unique plane:",
    len(pair_plane_count), "pairs; NS third-line formula ok")

# cross-check against the submitted helper definitions (allowed shared data)
try:
    sys.path.insert(0, EXP)
    from sixer_fixed_counts import sixers as helper_sixers
    from tritangent_fixed_counts import tritangent_planes as helper_planes
    hs = set(helper_sixers())
    hp = set(helper_planes())
    log("  matches submitted sixer helper:", hs == six_set,
        "; matches submitted tritangent helper:", hp == tri_set)
    helper_match = (hs == six_set and hp == tri_set)
except Exception as exc:  # pragma: no cover
    helper_match = "import failed: %r" % (exc,)
    log("  helper comparison:", helper_match)

# --- double sixes: partner sixers where each line of S meets exactly 5 of T
partner = {}
partner_candidates = {}
for i, S in enumerate(six):
    cands = []
    for j, T in enumerate(six):
        if i == j:
            continue
        if all(sum(1 for t in T if meet[e][t] == 1) == 5 for e in S):
            cands.append(j)
    partner_candidates[i] = cands
    assert len(cands) == 1, (i, cands)
    partner[i] = cands[0]
assert all(partner[partner[i]] == i for i in range(72))
ds_pairs = sorted({tuple(sorted((i, partner[i]))) for i in range(72)
                   if i < partner[i]})
log("double sixes (partner pairs):", len(ds_pairs),
    "; each sixer has exactly one partner:",
    all(len(v) == 1 for v in partner_candidates.values()))
assert len(ds_pairs) == 36

ds_union_ok = True
ds_profile_ok = True
for d, (a, b) in enumerate(ds_pairs):
    S, T = six[a], six[b]
    if S & T:
        ds_union_ok = False
    if len(S | T) != 12:
        ds_union_ok = False
    for e in S:
        if sum(1 for t in T if meet[e][t] == 1) != 5:
            ds_profile_ok = False
    for t in T:
        if sum(1 for e in S if meet[t][e] == 1) != 5:
            ds_profile_ok = False
log("  DS union disjoint with 12 lines:", ds_union_ok,
    "; cross-meet profile 5^6 both ways:", ds_profile_ok)
assert ds_union_ok and ds_profile_ok

# --- pairs
int_pairs = int_pairs_all
skew_pairs = [(i, j) for i in range(nl) for j in range(i + 1, nl)
              if meet[i][j] == 0]
all_pairs = [(i, j) for i in range(nl) for j in range(i + 1, nl)]
log("pairs: intersect", len(int_pairs), "skew", len(skew_pairs),
    "all", len(all_pairs))
assert (len(int_pairs), len(skew_pairs), len(all_pairs)) == (135, 216, 351)
assert len(set(int_pairs) | set(skew_pairs)) == 351

# --- flags and incidences
planes_index = {P: k for k, P in enumerate(planes)}
flags = [(l, k) for k, P in enumerate(planes) for l in sorted(P)]
six_index = {S: s for s, S in enumerate(six)}
sixer_flags = [(s, l) for s, S in enumerate(six) for l in sorted(S)]
ds_flags = [(d, l) for d, (a, b) in enumerate(ds_pairs)
            for l in sorted(six[a] | six[b])]
log("flags135:", len(flags), "; sixerline432:", len(sixer_flags),
    "; dsline432:", len(ds_flags))
assert (len(flags), len(sixer_flags), len(ds_flags)) == (135, 432, 432)
assert all(len(six[a] | six[b]) == 12 for a, b in ds_pairs)

# incidence counts by line (extra structure)
line_plane = Counter(l for l, k in flags)
line_sixer = Counter(l for s, l in sixer_flags)
line_ds = Counter(l for d, l in ds_flags)
log("  per-line counts: planes", sorted(set(line_plane.values())),
    "sixers", sorted(set(line_sixer.values())),
    "DS", sorted(set(line_ds.values())))

# =====================================================================
# 4. Actions and cycle types for the 25 class representatives
# =====================================================================
log("\n--- actions (%.1fs) ---" % (time.time() - T0))
schemes = ["lines27", "ds36", "tri45", "sixers72", "int135", "skew216",
           "pairs351", "flags135", "sixerline432", "dsline432"]
size_map = {"lines27": 27, "ds36": 36, "tri45": 45, "sixers72": 72,
            "int135": 135, "skew216": 216, "pairs351": 351,
            "flags135": 135, "sixerline432": 432, "dsline432": 432}

pair_index = {p: k for k, p in enumerate(all_pairs)}
int_index = {p: k for k, p in enumerate(int_pairs)}
skew_index = {p: k for k, p in enumerate(skew_pairs)}
ds_index = {p: k for k, p in enumerate(ds_pairs)}
six_index = {S: s for s, S in enumerate(six)}
plane_index = {P: k for k, P in enumerate(planes)}
flag_index = {f: k for k, f in enumerate(flags)}
sline_index = {f: k for k, f in enumerate(sixer_flags)}
dline_index = {f: k for k, f in enumerate(ds_flags)}


def build_actions(p):
    """All ten induced actions of p (a permutation of the 27 lines)."""
    p = tuple(p)
    line_act = list(p)
    plane_act = [plane_index[frozenset(p[x] for x in P)] for P in planes]
    six_act = [six_index[frozenset(p[x] for x in S)] for S in six]
    ds_act = [ds_index[tuple(sorted((six_act[a], six_act[b])))]
              for (a, b) in ds_pairs]
    pair_map = {}
    for (i, j) in all_pairs:
        pair_map[(i, j)] = tuple(sorted((p[i], p[j])))
    pair_act = [pair_index[pair_map[pair]] for pair in all_pairs]
    int_act = [int_index[pair_map[pair]] for pair in int_pairs]
    skew_act = [skew_index[pair_map[pair]] for pair in skew_pairs]
    flag_act = [flag_index[(p[l], plane_act[k])] for (l, k) in flags]
    sline_act = [sline_index[(six_act[s], p[l])] for (s, l) in sixer_flags]
    dline_act = [dline_index[(ds_act[d], p[l])] for (d, l) in ds_flags]
    return {
        "lines27": line_act, "ds36": ds_act, "tri45": plane_act,
        "sixers72": six_act, "int135": int_act, "skew216": skew_act,
        "pairs351": pair_act, "flags135": flag_act,
        "sixerline432": sline_act, "dsline432": dline_act,
    }


my_ct = {name: {} for name in schemes}
my_fixed = {name: {} for name in schemes}
all_bijective = True
for orb in classes:
    rep = min(orb)
    ct27 = cycle_type(rep)
    tr = trace_of(rep)
    lab = lab_by_tri[(cycle_order(ct27), tr, ct27)]
    acts = build_actions(rep)
    for name in schemes:
        act = acts[name]
        assert len(act) == size_map[name]
        if not is_bijection(act):
            all_bijective = False
            raise AssertionError(("action not bijective", name, lab))
        my_ct[name][lab] = cycle_type(act)
        my_fixed[name][lab] = sum(1 for i, x in enumerate(act) if i == x)
        assert my_fixed[name][lab] == my_ct[name][lab].count(1)
log("all ten actions bijective for all 25 class reps:", all_bijective)

# class-function check on a deterministic sample of extra group elements
sample = []
for idx, orb in enumerate(sorted(classes, key=lambda o: len(o))):
    elems = sorted(orb)
    sample += elems[::max(1, len(elems) // 3)][:3]
sample = sample[:60]
for p in sample:
    ct = cycle_type(p)
    tr = trace_of(p)
    lab = lab_by_tri[(cycle_order(ct), tr, ct)]
    acts = build_actions(p)
    for name in schemes:
        assert cycle_type(acts[name]) == my_ct[name][lab], (name, lab)
log("cycle types constant on class sample:", len(sample), "extra elements")

# =====================================================================
# 5. Compare with submitted JSON and recompute all summaries
# =====================================================================
log("\n--- comparisons (%.1fs) ---" % (time.time() - T0))
census = json.load(open(os.path.join(EXP, "output", "we6_set_census.json"),
                        encoding="utf-8"))
jct = census["cycle_types"]

mismatches = []
shape_bad = []
for name in schemes:
    for lab in labels:
        if tuple(jct[name][lab]) != my_ct[name][lab]:
            mismatches.append((name, lab, jct[name][lab], list(my_ct[name][lab])))
        if sum(jct[name][lab]) != size_map[name]:
            shape_bad.append((name, lab, "sum", sum(jct[name][lab])))
        if list(jct[name][lab]) != sorted(jct[name][lab], reverse=True):
            shape_bad.append((name, lab, "not descending"))
        if len(jct[name][lab]) != len(my_ct[name][lab]):
            shape_bad.append((name, lab, "n_cycles",
                              len(jct[name][lab]), len(my_ct[name][lab])))
log("cycle_type cells compared:", 10 * 25,
    "; value mismatches:", len(mismatches),
    "; shape problems (sum |C|, descending, n_cycles):", len(shape_bad))
assert not shape_bad

distinct = {}
collisions = {}
for name in schemes:
    grp = defaultdict(list)
    for lab in labels:
        grp[my_ct[name][lab]].append(lab)
    distinct[name] = len(grp)
    collisions[name] = sorted([sorted(v) for v in grp.values() if len(v) > 1])

single = [name for name in schemes if distinct[name] == 25]
pair_sep = []
pair_nonsep = []
for i in range(len(schemes)):
    for j in range(i + 1, len(schemes)):
        a, b = schemes[i], schemes[j]
        grp = defaultdict(list)
        for lab in labels:
            grp[(my_ct[a][lab], my_ct[b][lab])].append(lab)
        (pair_sep if len(grp) == 25 else pair_nonsep).append([a, b])

log("distinct counts:", distinct)
log("collisions:", collisions)
log("single separating:", single)
log("pair separating count:", len(pair_sep),
    "; non-separating:", len(pair_nonsep))
log("  vs JSON distinct match:", distinct == census["distinct_counts"])
log("  vs JSON collisions match:", collisions == census["collisions"])
log("  vs JSON single match:", single == census["single_separating_sets"])
log("  vs JSON pair_sep match:", pair_sep == census["pair_separating"])
assert distinct == census["distinct_counts"]
assert collisions == census["collisions"]
assert single == census["single_separating_sets"]
assert pair_sep == census["pair_separating"]
assert len(pair_sep) == 24
log("  separating pairs containing sixers72:",
    sum(1 for a, b in pair_sep if "sixers72" in (a, b)),
    "; pairs without sixers72:", sum(1 for a, b in pair_sep
                                    if "sixers72" not in (a, b)))

# =====================================================================
# 6. Permutation character decompositions
# =====================================================================
decomps = {}
recon_ok = True
integral_ok = True
for name in schemes:
    entries = []
    for i in range(25):
        s = sum(sizes[k] * my_fixed[name][labels[k]] * chi[i][k]
                for k in range(25))
        if s % 51840 != 0:
            integral_ok = False
        m = s // 51840
        if m:
            entries.append({"row": i, "degree": degrees[i], "multiplicity": m})
    for k, lab in enumerate(labels):
        val = sum(x["multiplicity"] * chi[x["row"]][k] for x in entries)
        if val != my_fixed[name][lab]:
            recon_ok = False
    if sum(x["degree"] * x["multiplicity"] for x in entries) != size_map[name]:
        recon_ok = False
    decomps[name] = entries

log("character decompositions integral:", integral_ok,
    "; reconstruct fixed points and total size:", recon_ok)
dec_match = all(decomps[name] == census["character_decompositions"][name]
                for name in schemes)
log("decompositions match JSON exactly:", dec_match)
for name in schemes:
    log("  pi_%s =" % name,
        [(x["row"], x["degree"], x["multiplicity"]) for x in decomps[name]])

# fixed-point table and Burnside orbit counts
orbit_sizes = {}
for name in schemes:
    # transitive orbit structure via BFS on the object set with the generators
    reps_of_orbits = []
    seen = set()
    acts_gens = [build_actions(g)[name] for g in gens]
    for s0 in range(size_map[name]):
        if s0 in seen:
            continue
        orb = {s0}
        fr = [s0]
        while fr:
            nf = []
            for x in fr:
                for a in acts_gens:
                    y = a[x]
                    if y not in orb:
                        orb.add(y)
                        nf.append(y)
            fr = nf
        seen |= orb
        reps_of_orbits.append(len(orb))
    orbit_sizes[name] = sorted(reps_of_orbits)
    burnside = sum(sizes[k] * my_fixed[name][labels[k]] for k in range(25))
    assert burnside == order_W * len(reps_of_orbits), name
log("orbit sizes under W:", orbit_sizes)

# =====================================================================
# 7. Zeta strings
# =====================================================================
def zeta_expr(ct):
    cnt = Counter(ct)
    return "1 / (" + "*".join(
        "(1-T^%s)%s" % (m, "" if c == 1 else "^%d" % c)
        for m, c in sorted(cnt.items())) + ")"


def parse_zeta(s):
    assert s.startswith("1 / (") and s.endswith(")")
    body = s[len("1 / ("):-1]
    pairs = re.findall(r"\(1-T\^(\d+)\)(?:\^(\d+))?", body)
    out = {}
    for m, c in pairs:
        out[int(m)] = int(c) if c else 1
    return out


zeta_expected = {name: {lab: zeta_expr(my_ct[name][lab]) for lab in labels}
                 for name in schemes}
stored = census.get("zeta_functions_of_incidence_schemes", {})
stored_keys = sorted(stored)
log("\nzeta sets stored in JSON:", stored_keys)
zeta_ok = True
for name, d in stored.items():
    for lab in labels:
        if d[lab] != zeta_expected[name][lab]:
            zeta_ok = False
        if parse_zeta(d[lab]) != dict(Counter(my_ct[name][lab])):
            zeta_ok = False
log("stored zeta strings match independent cycle types (6 sets x 25):",
    zeta_ok)
missing_zeta = [name for name in schemes if name not in stored]
log("sets WITHOUT a stored zeta string:", missing_zeta)

# =====================================================================
# 8. W-equivariant isomorphisms / union identity
# =====================================================================
log("\n--- isomorphisms (%.1fs) ---" % (time.time() - T0))
# (a) line-in-plane flags -> intersecting pairs: (l in P={l,m,n}) -> {m,n}
f2p = []
for k, P in enumerate(planes):
    pass
for (l, k) in flags:
    others = sorted(set(planes[k]) - {l})
    assert len(others) == 2
    f2p.append(int_index[tuple(others)])
f2p_bij = sorted(f2p) == list(range(135))
assert f2p_bij


def flags_equiv_generator(g):
    act = build_actions(g)
    fa, pa = act["flags135"], act["int135"]
    return all(pa[f2p[i]] == f2p[fa[i]] for i in range(135))


gen_flags = all(flags_equiv_generator(g) for g in gens)
log("flags135 -> int135: bijective:", f2p_bij,
    "; equivariant for all generators:", gen_flags)
assert gen_flags

# all-group check for flags map (reduced computation)
t = time.time()
all_flags = True
int_pair_list = int_pairs
flag_list = flags
flag_index_local = flag_index
int_index_local = int_index
for g in group_list:
    plane_act = [plane_index[frozenset(g[x] for x in P)] for P in planes]
    int_act = [int_index_local[tuple(sorted((g[i], g[j])))]
               for (i, j) in int_pair_list]
    for fi in range(135):
        l, k = flag_list[fi]
        gi = flag_index_local[(g[l], plane_act[k])]
        if int_act[f2p[fi]] != f2p[gi]:
            all_flags = False
            break
    if not all_flags:
        break
log("flags135 -> int135 equivariant for ALL 51840 group elements:",
    all_flags, "(%.1fs)" % (time.time() - t))
assert all_flags

# (b) sixer-line incidences -> DS-line incidences: (S,l) -> (DS(S), l)
ds_of_sixer = {}
for d, (a, b) in enumerate(ds_pairs):
    assert a not in ds_of_sixer and b not in ds_of_sixer
    ds_of_sixer[a] = d
    ds_of_sixer[b] = d
assert len(ds_of_sixer) == 72
s2d = [ds_of_sixer[s] for (s, l) in sixer_flags]
s2d_bij = len(set(s2d)) == 432 and \
    len({(ds_of_sixer[s], l) for (s, l) in sixer_flags}) == 432
# more explicitly: the target map is a bijection
targets = {(ds_of_sixer[s], l) for (s, l) in sixer_flags}
assert targets == set(ds_flags)
targets_bij = len(targets) == 432
log("sixerline432 -> dsline432: image bijective onto ds_flags:", targets_bij)


def sixerline_equiv_generator(g):
    act = build_actions(g)
    sa, da = act["sixers72"], act["ds36"]
    return all(ds_of_sixer[sa[s]] == da[ds_of_sixer[s]] for s in range(72))


gen_sl = all(sixerline_equiv_generator(g) for g in gens)
log("sixerline432 -> dsline432 equivariant for all generators:", gen_sl)
assert gen_sl

# all-group check reduces to the sixers -> DS map (the line coordinate is identity)
t = time.time()
all_sixers_ds = True
for g in group_list:
    six_act = [six_index[frozenset(g[x] for x in S)] for S in six]
    ds_act = [ds_index[tuple(sorted((six_act[a], six_act[b])))]
              for (a, b) in ds_pairs]
    for s in range(72):
        if ds_of_sixer[six_act[s]] != ds_act[ds_of_sixer[s]]:
            all_sixers_ds = False
            break
    if not all_sixers_ds:
        break
log("sixer -> DS map equivariant for ALL 51840 group elements:",
    all_sixers_ds, "; hence sixerline -> dsline too (%.1fs)" % (time.time() - t))
assert all_sixers_ds

# (c) pairs351 = int135 disjoint-union skew216
union_ok = True
for lab in labels:
    lhs = sorted(list(my_ct["int135"][lab]) + list(my_ct["skew216"][lab]),
                 reverse=True)
    if lhs != list(my_ct["pairs351"][lab]):
        union_ok = False
pi_union_ok = all(my_fixed["pairs351"][l] ==
                  my_fixed["int135"][l] + my_fixed["skew216"][l]
                  for l in labels)
log("pairs351 cycle type multiset = int135 + skew216 per class:", union_ok,
    "; fixed counts add:", pi_union_ok)
assert union_ok and pi_union_ok

# =====================================================================
# 9. Submitted JSON internal checks
# =====================================================================
log("\n--- JSON self-consistency (%.1fs) ---" % (time.time() - T0))
checks = census["checks"]
expected_true_checks = [
    "all_actions_bijective", "all_decompositions_integral_and_reconstruct",
    "expected_single_72_only", "flags135_isomorphic_to_int135_equivariant",
    "sixerline432_isomorphic_to_dsline432_equivariant",
    "pairs351_is_disjoint_union_int135_skew216",
] + ["distinct_" + n for n in schemes]
checks_false = [k for k in expected_true_checks if checks.get(k) is not True]
log("submitted checks: n =", len(checks), "; all expected True are True:",
    not checks_false, "; expected_distinct match:",
    checks["expected_distinct"] == distinct,
    "; sizes match:", census["sizes"] == size_map,
    "; pair count field:", checks["pair_separating_count"] == 24)
assert not checks_false
assert all(checks.values())
assert checks["expected_distinct"] == distinct
assert census["sizes"] == size_map
assert census["schemes"] == schemes

# fixed-count table (used in the report)
fixed_table = {name: {lab: my_fixed[name][lab] for lab in labels}
               for name in schemes}

out = {
    "meta": {
        "target": os.path.join(EXP, "we6_set_census.py"),
        "census_json": os.path.join(EXP, "output", "we6_set_census.json"),
        "elapsed_seconds": round(time.time() - T0, 1),
        "reused": [
            "e6.lines(), e6.meet_matrix(), e6.generators(), e6.enumerate_group()",
            "field_spectrum.json labels/sizes/order/trace/cycle_type_27 (verified)",
            "w_e6_character_table.json values (table independently validated)",
            "helper sixer/tritangent definitions imported only for equality checks",
        ],
        "reimplemented": [
            "conjugacy classes by conjugation-orbit closure",
            "trace and determinant of the NS action from the 27x7 line matrix",
            "sixer/tritangent enumeration, double sixes, all pairs, flags, incidences",
            "all ten actions, cycle types, fixed counts",
            "distinct counts/collisions/pair separation",
            "character multiplicities by inner product and reconstruction",
            "zeta strings and all isomorphism/equivariance checks",
        ],
    },
    "class_rows": sorted(class_rows, key=lambda r: int(r["label"][1:])),
    "character_table_checks": {
        "orthonormal": orthonormal,
        "column_orthogonality": column_orth,
        "sum_degrees_squared": sum_sq_deg,
        "sum_class_sizes": sum(sizes),
        "row_1_trivial": trivial_ok,
        "row_0_equals_determinant_of_reflection_rep": sign_ok,
        "degree1_rows": sign_by_deg1,
    },
    "set_checks": {
        "sixers": len(six),
        "planes": len(planes),
        "double_sixes": len(ds_pairs),
        "int_pairs": len(int_pairs),
        "skew_pairs": len(skew_pairs),
        "all_pairs": len(all_pairs),
        "flags135": len(flags),
        "sixerline432": len(sixer_flags),
        "dsline432": len(ds_flags),
        "helper_definitions_match": helper_match,
        "ds_union_ok": ds_union_ok,
        "ds_profile_ok": ds_profile_ok,
        "each_intersecting_pair_unique_plane": True,
        "per_line_planes": sorted(set(line_plane.values())),
        "per_line_sixers": sorted(set(line_sixer.values())),
        "per_line_ds": sorted(set(line_ds.values())),
    },
    "cycle_types": {name: {lab: list(my_ct[name][lab]) for lab in labels}
                    for name in schemes},
    "fixed_counts": fixed_table,
    "distinct_counts": distinct,
    "collisions": collisions,
    "single_separating_sets": single,
    "pair_separating": pair_sep,
    "pair_nonseparating": pair_nonsep,
    "character_decompositions": decomps,
    "orbit_sizes_under_W": orbit_sizes,
    "zeta": {
        "stored_sets": stored_keys,
        "missing_sets": missing_zeta,
        "stored_strings_match_independent": zeta_ok,
    },
    "isomorphisms": {
        "flags135_to_int135_bijective": f2p_bij,
        "flags135_to_int135_equivariant_generators": gen_flags,
        "flags135_to_int135_equivariant_all_group": all_flags,
        "sixerline432_to_dsline432_bijective": targets_bij,
        "sixerline432_to_dsline432_equivariant_generators": gen_sl,
        "sixers_to_ds_equivariant_all_group": all_sixers_ds,
        "pairs351_union_cycle_types": union_ok,
        "pairs351_fixed_counts_add": pi_union_ok,
    },
    "comparison": {
        "cycle_type_mismatches": [list(m) for m in mismatches],
        "cycle_type_shape_problems": shape_bad,
        "cycle_type_cells_compared": 250,
        "distinct_match": distinct == census["distinct_counts"],
        "collisions_match": collisions == census["collisions"],
        "single_match": single == census["single_separating_sets"],
        "pair_separating_match": pair_sep == census["pair_separating"],
        "decompositions_match": dec_match,
        "zeta_strings_match": zeta_ok,
        "submitted_checks_all_true": all(checks.values()),
    },
}
with open(os.path.join(SCRATCH, "census_verify_results.json"), "w",
          encoding="utf-8", newline="\n") as fh:
    json.dump(out, fh, indent=1, sort_keys=True)
    fh.write("\n")
with open(os.path.join(SCRATCH, "census_verify_run.log"), "w",
          encoding="utf-8", newline="\n") as fh:
    fh.write("\n".join(LOG) + "\n")
log("\nDONE in %.1fs; results -> census_verify_results.json" %
    (time.time() - T0))
