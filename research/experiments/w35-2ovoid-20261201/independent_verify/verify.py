"""Independent verification of the claimed 2-ovoid of W(3,5) = GQ(5,5).

Built from scratch: points = 1D subspaces of F_5^4 (canonical rep: first nonzero
coordinate = 1, sorted lexicographically), lines = totally isotropic 2-spaces
under B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2 (mod 5).

Nothing is imported from the producing experiment.
"""
import itertools
import json
import os
import random
import time
from collections import Counter, deque

T0 = time.time()
Q = 5
N = 4
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "..", "cis-constant-intersection-20261201",
                   "output", "w35_ovoid.json")

# ---------------------------------------------------------------- bilinear form
def B(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % Q


def norm(v):
    """Projective normalisation of a nonzero vector of F_5^4."""
    for c in v:
        if c:
            inv = pow(c, Q - 2, Q)
            return tuple((d * inv) % Q for d in v)
    raise ValueError("zero vector")


# ---------------------------------------------------------------- points
pts = []
for v in itertools.product(range(Q), repeat=N):
    if any(v):
        pts.append(norm(v))
pts = sorted(set(pts))
assert len(pts) == 156, len(pts)
IDX = {p: i for i, p in enumerate(pts)}

# sanity: alternating form (B(x,x)=0 identically), perfect duality check
assert all(B(p, p) == 0 for p in pts)
assert all((B(p, q) + B(q, p)) % Q == 0 for p in pts for q in pts)

# ---------------------------------------------------------------- lines (156)
def span_of(v, w):
    """Point set (indices) of the 2-space spanned by v, w."""
    out = set()
    for a in range(Q):
        for b in range(Q):
            if a == 0 and b == 0:
                continue
            out.add(IDX[norm(tuple((a * v[k] + b * w[k]) % Q for k in range(N)))])
    return frozenset(out)


lines = set()
for i in range(156):
    for j in range(i + 1, 156):
        if B(pts[i], pts[j]) == 0:
            lines.add(span_of(pts[i], pts[j]))
lines = sorted(sorted(L) for L in lines)
lines = [tuple(L) for L in lines]
assert len(lines) == 156, len(lines)
assert all(len(L) == 6 for L in lines)
# sanity: every line has all pairs orthogonal (totally isotropic)
for L in lines:
    for a, b in itertools.combinations(L, 2):
        assert B(pts[a], pts[b]) == 0
# sanity: every pair of points lies on at most one line, collinear pairs covered
pair2line = {}
for li, L in enumerate(lines):
    for a, b in itertools.combinations(L, 2):
        pair2line[(a, b)] = li
iso_sp_set = {frozenset(L) for L in lines}
collinear = [[B(p, q) == 0 for q in pts] for p in pts]
ncoll = sum(sum(row) - 1 for row in collinear) // 2
assert ncoll == len(pair2line), (ncoll, len(pair2line))
print(f"[{time.time()-T0:5.1f}s] geometry built: 156 points, 156 lines, "
      f"{ncoll} collinear pairs (each line pair count check ok)")

# ---------------------------------------------------------------- hyperplanes (156)
funcs = []
for f in itertools.product(range(Q), repeat=N):
    if any(f):
        funcs.append(norm(f))
funcs = sorted(set(funcs))
assert len(funcs) == 156
planes = []
for f in funcs:
    H = [i for i, p in enumerate(pts)
         if sum(f[k] * p[k] for k in range(N)) % Q == 0]
    assert len(H) == 31, len(H)
    planes.append(tuple(H))
assert len({frozenset(H) for H in planes}) == 156

# ---------------------------------------------------------------- load claim
with open(SRC) as fh:
    claim = json.load(fh)
raw = claim["points"]
print(f"[{time.time()-T0:5.1f}s] claim: t={claim['t']} size={claim['size']} "
      f"hist={claim['histogram']} n_points={len(raw)} unique={len(set(raw))}")


def hist_of(S, Ls=lines):
    return Counter(sum(1 for p in L if p in S) for L in Ls)


def report(tag, S):
    h = hist_of(S)
    bad = {k: v for k, v in h.items() if k != 2}
    print(f"    {tag}: line histogram {dict(sorted(h.items()))}"
          f" -> {'PERFECT 2-OVOID' if not bad and len(S) == 52 else 'FAIL'}")
    return h


# ---------------------------------------------------------------- ordering test
orderings = {}
S_nat = set(raw)
orderings["lexicographic canonical (first nonzero = 1)"] = S_nat

h = report("natural lex ordering", S_nat)
ordering_matched = (len(S_nat) == 52 and set(h) == {2} and h[2] == 156)
print(f"[{time.time()-T0:5.1f}s] ordering_matched = {ordering_matched}")

# if it failed, try alternative indexings before falling back to own search
if not ordering_matched:
    alts = {}
    # reversed lex
    alts["reverse lex"] = set(raw)
    # ordering by first-appearance of integer tuples (i.e. mixed radix int value)
    pts_radix = sorted(pts, key=lambda v: sum(v[k] * Q ** (N - 1 - k) for k in range(N)))
    alts["radix-value order"] = {pts_radix[i] for i in raw if 0 <= i < 156}
    for name, S in alts.items():
        print(f"  alt: {name} -> size {len(S)}")
        if name != "reverse lex":
            report(name, S)
    # brute force: all 156! orderings are impossible; instead test the claim by
    # searching for ANY 52-subset whose index set equals raw under some ordering is
    # equivalent to: is raw itself a 2-ovoid under the *point* labelling induced by
    # any relabelling? (a relabelling preserves "is a 2-ovoid" only up to the
    # collineation it defines, so we test orderings that come from linear maps)

# ---------------------------------------------------------------- own search
def search_2ovoid(seed=0, tries=20000):
    """Greedy/backtracking search for a 52-set meeting every line in 2 points.

    Uses the fact that |S|=52 is forced (2*156/6).  Standard exact-cover style
    backtracking on lines with smallest remaining capacity.
    """
    rng = random.Random(seed)
    need = {li: 2 for li in range(len(lines))}
    line_pts = [set(L) for L in lines]
    pt_lines = [set() for _ in range(156)]
    for li, L in enumerate(lines):
        for p in L:
            pt_lines[p].add(li)
    chosen = set()
    node = [0]

    def rec():
        node[0] += 1
        # pick an unsatisfied line with fewest available points
        best = None
        for li in range(len(lines)):
            if need[li] > 0:
                avail = [p for p in line_pts[li] if p not in chosen
                         and all(need[x] > 0 for x in pt_lines[p])]
                if len(avail) < need[li]:
                    return False
                if best is None or len(avail) < len(best[1]):
                    best = (li, avail)
                    if len(avail) == need[li]:
                        break
        if best is None:
            return len(chosen) == 52
        li, avail = best
        # try compatible points
        for p in avail:
            if len(chosen) + sum(1 for _ in [0]) > 52:
                return False
            chosen.add(p)
            touched = []
            ok = True
            for x in pt_lines[p]:
                need[x] -= 1
                touched.append(x)
                if need[x] < 0:
                    ok = False
            if ok and all(need[x] == 0 or True for x in touched):
                if rec():
                    return True
            for x in touched:
                need[x] += 1
            chosen.discard(p)
        return False

    if rec():
        return set(chosen), node[0]
    return None, node[0]


SECONDS_BUDGET = 300.0
if not ordering_matched:
    print("natural ordering failed; running own search")
    t = time.time()
    found, nodes = search_2ovoid()
    print(" search result:", found is not None, "nodes", nodes, f"{time.time()-t:.1f}s")

# ---------------------------------------------------------------- core analysis
S = S_nat if ordering_matched else None
res = {
    "ordering_matched": bool(ordering_matched),
    "verified": False,
}
if S is not None:
    S = set(S)
    size = len(S)
    lh = hist_of(S)
    # 2. planes
    ph = Counter(sum(1 for p in H if p in S) for H in planes)
    # 3. collinearity
    cp = {}
    for p in S:
        cp[p] = sum(1 for q in S if q != p and collinear[p][q])
    cph = Counter(cp.values())
    # 4. induced graph
    edges = []
    for a, b in itertools.combinations(sorted(S), 2):
        if collinear[a][b]:
            edges.append((a, b))
    deg = Counter()
    adj = {p: set() for p in S}
    for a, b in edges:
        deg[a] += 1
        deg[b] += 1
        adj[a].add(b)
        adj[b].add(a)
    tris = 0
    for a, b, c in itertools.combinations(sorted(S), 3):
        if b in adj[a] and c in adj[a] and c in adj[b]:
            tris += 1
    # bipartite / 2-colourable check
    color = {}
    bipartite = True
    comps = []
    for s0 in sorted(S):
        if s0 in color:
            continue
        comp = [s0]
        color[s0] = 0
        dq = deque([s0])
        while dq:
            u = dq.popleft()
            for w in adj[u]:
                if w not in color:
                    color[w] = 1 - color[u]
                    comp.append(w)
                    dq.append(w)
                elif color[w] == color[u]:
                    bipartite = False
        comps.append(comp)
    # 5. complement
    C = set(range(156)) - S
    ch = hist_of(C)
    # 6. isotropic / arbitrary 2-spaces inside S
    def all_2spaces():
        seen = set()
        for i in range(156):
            for j in range(i + 1, 156):
                sp = span_of(pts[i], pts[j])
                if sp in seen:
                    continue
                seen.add(sp)
                yield sp
    allsp = list(all_2spaces())
    assert len(allsp) == 806, len(allsp)
    iso_sp = {frozenset(L) for L in lines}
    inside_lines = sum(1 for L in lines if set(L) <= S)
    inter_all = Counter(len(sp & S) for sp in allsp)
    inter_iso = Counter(len(sp & S) for sp in iso_sp)
    inter_noniso = Counter(len(sp & S) for sp in allsp
                           if frozenset(sp) not in iso_sp)
    full_noniso = sum(v for k, v in inter_noniso.items() if k == 6)
    print(f"[{time.time()-T0:5.1f}s] analysis done")

    residue = (time.time() - T0)
    print(f"    size={size} line_hist={dict(sorted(lh.items()))}")
    print(f"    plane_hist={dict(sorted(ph.items()))}")
    print(f"    collinear partners={dict(sorted(cph.items()))} "
          f"(mean {sum(cp.values())/len(cp):.3f})")
    print(f"    induced graph: v={size} e={len(edges)} triangles={tris} "
          f"bipartite={bipartite} components={len(comps)} "
          f"comp_sizes={sorted(len(c) for c in comps)}")
    print(f"    degrees={dict(sorted(Counter(deg.values()).items()))} "
          f"min={min(deg[p] for p in S)} max={max(deg[p] for p in S)}")
    print(f"    complement line_hist={dict(sorted(ch.items()))}")
    print(f"    lines inside S={inside_lines}; 2-space |S n U| all={dict(sorted(inter_all.items()))}"
          f" iso={dict(sorted(inter_iso.items()))} noniso={dict(sorted(inter_noniso.items()))}")
    print(f"    triangles per vertex check: {3*tris} == sum C(d,2) = "
          f"{sum(d*(d-1)//2 for d in deg.values())}")

    res.update({
        "size": size,
        "line_histogram": {str(k): v for k, v in sorted(lh.items())},
        "plane_histogram": {str(k): v for k, v in sorted(ph.items())},
        "plane_values": sorted(ph),
        "two_intersection_set": len(ph) == 2,
        "collinear_partners_histogram": {str(k): v for k, v in sorted(cph.items())},
        "induced_graph": {
            "vertices": size,
            "edges": len(edges),
            "degrees": {str(k): v for k, v in sorted(Counter(deg.values()).items())},
            "degree_sequence": sorted((deg[p] for p in S), reverse=True),
            "regular": len(set(deg[p] for p in S)) == 1,
            "triangles": tris,
            "bipartite": bipartite,
            "components": len(comps),
            "component_sizes": sorted((len(c) for c in comps), reverse=True),
            "colouring_classes": (sorted(Counter(color.values()).values())
                                  if bipartite else None),
        },
        "complement_size": len(C),
        "complement_line_histogram": {str(k): v for k, v in sorted(ch.items())},
        "lines_inside": inside_lines,
        "two_space_intersections": {
            "all_2spaces": {str(k): v for k, v in sorted(inter_all.items())},
            "isotropic": {str(k): v for k, v in sorted(inter_iso.items())},
            "nonisotropic": {str(k): v for k, v in sorted(inter_noniso.items())},
            "nonisotropic_full": full_noniso,
        },
    })

# ---------------------------------------------------------------- symmetry
#   Sp(4,5): |Sp| = q^4 (q^2-1)(q^4-1); PSp = Sp/{+-I}
order_sp = Q**4 * (Q**2 - 1) * (Q**4 - 1)
order_psp = order_sp // 2
print(f"[{time.time()-T0:5.1f}s] |Sp(4,5)|={order_sp}  |PSp(4,5)|={order_psp}")


def transvection(v):
    """Projective permutation of point indices induced by x -> x + B(x,v) v."""
    perm = []
    for p in pts:
        y = tuple((p[k] + B(p, v) * v[k]) % Q for k in range(N))
        perm.append(IDX[norm(y)])
    return perm


gens = [transvection(v) for v in pts]
rngv = random.Random(1)
for g in rngv.sample(gens, 20):
    assert sorted(g) == list(range(156))          # bijection on the 156 points
    for _ in range(40):                            # preserves B up to scale on pairs
        a, b = rngv.randrange(156), rngv.randrange(156)
        assert (B(pts[g[a]], pts[g[b]]) == 0) == (B(pts[a], pts[b]) == 0)
    for _ in range(40):                            # preserves lines as sets
        L = lines[rngv.randrange(156)]
        assert frozenset(g[p] for p in L) in iso_sp_set
print(f"[{time.time()-T0:5.1f}s] transvections built and validated as symplectic "
      f"permutations ({len(gens)} of them)")

orbit_info = {}
if S is not None:
    start = tuple(sorted(S))
    seen = {start}
    dq = deque([start])
    CAP = 400000
    LIMIT = time.time() + 100.0
    complete = True
    while dq:
        cur = dq.popleft()
        for g in gens:
            img = tuple(sorted(g[p] for p in cur))
            if img not in seen:
                seen.add(img)
                if len(seen) > CAP or time.time() > LIMIT:
                    complete = False
                    dq.clear()
                    break
                dq.append(img)
        if not complete:
            break
    orbit_size = len(seen)
    print(f"[{time.time()-T0:5.1f}s] orbit closure under all transvections: "
          f"{orbit_size} elements, complete={complete}")

    # independent lower bound: random elements of Sp
    rng = random.Random(7)
    rnd = set()
    for _ in range(3000):
        g = list(range(156))
        for _ in range(rng.randrange(4, 12)):
            t = gens[rng.randrange(156)]
            g = [t[x] for x in g]
        rnd.add(tuple(sorted(g[p] for p in start)))
    print(f"    random sampling lower bound: {len(rnd)} distinct images")

    if complete:
        from fractions import Fraction
        stab = Fraction(order_psp, orbit_size)
        print(f"    stabiliser order in PSp = {order_psp}/{orbit_size} = {stab} "
              f"({float(stab):.4f})")
        orbit_info = {
            "orbit_size": orbit_size,
            "stabiliser_order": int(stab) if stab.denominator == 1 else float(stab),
            "stabiliser_exact": stab.denominator == 1,
            "group": "PSp(4,5)",
            "order_psp": order_psp,
            "orbit_complete": True,
            "random_lower_bound": len(rnd),
        }
    else:
        orbit_info = {
            "orbit_size": f"at least {orbit_size}",
            "orbit_lower_bound": orbit_size,
            "stabiliser_order": f"at most {order_psp // orbit_size}",
            "group": "PSp(4,5)",
            "order_psp": order_psp,
            "orbit_complete": False,
            "random_lower_bound": len(rnd),
            "lower_bound_stabiliser": order_psp // (orbit_size),
        }

res.update(orbit_info)
res["group_order_sp"] = order_sp
res["group_order_psp"] = order_psp

# ---------------------------------------------------------------- finalise
if S is not None:
    lh = res["line_histogram"]
    res["verified"] = bool(
        len(S) == 52 and lh == {str(k): v for k, v in
                               res["line_histogram"].items()} and
        res["line_histogram"] == {"2": 156})
    res["seconds"] = round(time.time() - T0, 2)
    res["source_claim"] = {"size": claim["size"], "histogram": claim["histogram"],
                           "t": claim["t"]}
    res["indexing"] = "points = sorted canonical reps (first nonzero coord = 1) " \
                      "of 1D subspaces of F_5^4, lexicographic order"
    with open(os.path.join(HERE, "result.json"), "w") as fh:
        json.dump(res, fh, indent=1)
    print(json.dumps({k: v for k, v in res.items()
                      if k not in ("induced_graph",)}, indent=1)[:4000])
    print("WROTE result.json")
else:
    res["seconds"] = round(time.time() - T0, 2)
    with open(os.path.join(HERE, "result.json"), "w") as fh:
        json.dump(res, fh, indent=1)
    print("ordering failed and own search not needed/failed; wrote partial result")
print(f"total {time.time()-T0:.1f}s")
