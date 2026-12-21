#!/usr/bin/env python3
"""
Exact structural census of the GQ(2,2) "doily" board.

Board
-----
points      : the 15 unordered pairs {i,j} of {1,...,6}
lines       : the 15 partitions of {1,...,6} into three pairs
              (each line = the 3 pairs of the partition)
incidence   : point p lies on line L iff p in L
collinearity: two distinct points are collinear iff they are DISJOINT,
              equivalently iff they lie together on a (unique) line.

Everything is brute forced over all 2**15 = 32768 point subsets.
Each headline count is additionally cross-checked with an independent
enumeration (see the "cross-checks" section):
  * spreads      -> exhaustive enumeration of all C(15,5) = 3003 five-sets
  * blocking sets-> separate recursive hitting-set search over the 15 lines
  * duality      -> complement bijection checked pointwise, not just in totals

Only Python stdlib is used.  Output: result.json + SUMMARY.md next to this file.
"""

from __future__ import annotations

import itertools
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent

# --------------------------------------------------------------------------
# 0. The board
# --------------------------------------------------------------------------
N = 6
ELEMENTS = tuple(range(1, N + 1))

POINTS = [frozenset(p) for p in itertools.combinations(ELEMENTS, 2)]
NPTS = len(POINTS)  # 15
assert NPTS == 15
POINT_INDEX = {p: i for i, p in enumerate(POINTS)}
POINT_NAME = ["{" + ",".join(str(v) for v in sorted(p)) + "}" for p in POINTS]
POINT_COMPACT = ["".join(str(v) for v in sorted(p)) for p in POINTS]


def pair_partitions(elems):
    """All partitions of `elems` into unordered pairs (each one yielded once)."""
    elems = tuple(elems)
    if not elems:
        yield ()
        return
    first = elems[0]
    for i in range(1, len(elems)):
        second = elems[i]
        rest = elems[1:i] + elems[i + 1:]
        for tail in pair_partitions(rest):
            yield ((first, second),) + tail


LINES = [
    tuple(sorted(POINT_INDEX[frozenset(pair)] for pair in part))
    for part in pair_partitions(ELEMENTS)
]
assert len(LINES) == 15 and len({tuple(sorted(L)) for L in LINES}) == 15
LINE_MASKS = [sum(1 << i for i in line) for line in LINES]
ALL = (1 << NPTS) - 1
LINE_NAME = ["(" + " ".join(POINT_NAME[i] for i in line) + ")" for line in LINES]

# partners[i]: point indices collinear with i  (== disjoint from POINTS[i])
PARTNERS = [0] * NPTS
for i in range(NPTS):
    for j in range(NPTS):
        if i != j and not (POINTS[i] & POINTS[j]):
            PARTNERS[i] |= 1 << j

# sanity: collinearity is a symmetric, well defined graph on 15 vertices.
# Each point sits on 3 lines of 3 points each, so it is collinear with
# 3 * (3 - 1) = 6 other points (the point graph is srg(15,6,1,3), i.e. the
# Kneser graph K(6,2) = complement of the line graph of K6).
assert all(bin(PARTNERS[i]).count("1") == 6 for i in range(NPTS))
assert all((PARTNERS[i] >> j) & 1 == (PARTNERS[j] >> i) & 1
           for i in range(NPTS) for j in range(NPTS))

# lines through each point (must be 3), and how two lines can meet
LINES_THROUGH_POINT = [sum(1 for lm in LINE_MASKS if (lm >> i) & 1)
                       for i in range(NPTS)]
assert set(LINES_THROUGH_POINT) == {3}
LINE_PAIR_MEET = Counter(
    bin(LINE_MASKS[a] & LINE_MASKS[b]).count("1")
    for a, b in itertools.combinations(range(len(LINES)), 2)
)
# two perfect matchings of K6 either are disjoint (their union is a 6-cycle)
# or share exactly one edge; in particular a line need not be blocking
assert set(LINE_PAIR_MEET) == {0, 1}
LINES_DISJOINT_FROM_GIVEN = {
    sum(1 for b in range(len(LINES))
        if b != a and (LINE_MASKS[a] & LINE_MASKS[b]) == 0)
    for a in range(len(LINES))
}
assert len(LINES_DISJOINT_FROM_GIVEN) == 1
LINES_DISJOINT_COUNT = next(iter(LINES_DISJOINT_FROM_GIVEN))


def bit_indices(mask):
    while mask:
        low = mask & -mask
        yield low.bit_length() - 1
        mask ^= low


# --------------------------------------------------------------------------
# 1. Brute force tables over all 32768 subsets
# --------------------------------------------------------------------------
# partial spread  <=>  no two points collinear
#                 <=>  |S cap L| <= 1 for every line L
# (any two collinear points are exactly two points sharing a unique line,
#  and a line's 3 points are pairwise disjoint, so "no two collinear" ==
#  "at most one point per line")
is_partial = bytearray(1 << NPTS)
is_partial[0] = 1
for mask in range(1, 1 << NPTS):
    low = mask & -mask
    i = low.bit_length() - 1
    rest = mask ^ low
    if is_partial[rest] and (rest & PARTNERS[i]) == 0:
        is_partial[mask] = 1

# contains a full line?  |> S cap L| == 3|  <=>  line <= S
contains_line = bytearray(1 << NPTS)
for mask in range(1 << NPTS):
    for lm in LINE_MASKS:
        if mask & lm == lm:
            contains_line[mask] = 1
            break
# bounded ("safe") set: |S cap L| <= 2 for every line  <=>  S contains no line
is_bounded = bytearray(1 if not contains_line[m] else 0 for m in range(1 << NPTS))

# blocking set: meets every line
is_blocking = bytearray(1 << NPTS)
for mask in range(1 << NPTS):
    for lm in LINE_MASKS:
        if mask & lm == 0:
            break
    else:
        is_blocking[mask] = 1

SIZES = range(NPTS + 1)


def histogram(table):
    return Counter(mask.bit_count() for mask in range(1 << NPTS) if table[mask])


partial_by_size = histogram(is_partial)
bounded_by_size = histogram(is_bounded)
blocking_by_size = histogram(is_blocking)

# maximal partial spreads: partial, and not extendable by any single point
maximal_partial_set = set()
extendable_set = set()
for mask in range(1 << NPTS):
    if not is_partial[mask]:
        continue
    missing = ALL & ~mask
    if missing and any(is_partial[mask | (1 << j)] for j in bit_indices(missing)):
        extendable_set.add(mask)
    else:
        maximal_partial_set.add(mask)


def size_hist(coll):
    h = Counter()
    for m in coll:
        h[m.bit_count()] += 1
    return h


def common_element(mask):
    """Elements of {1..6} contained in every point of `mask` (empty => triangle-like)."""
    common = None
    for i in bit_indices(mask):
        common = set(POINTS[i]) if common is None else common & set(POINTS[i])
    return common


maximal_partial_by_size = size_hist(maximal_partial_set)
extendable_by_size = size_hist(extendable_set)
# classify every partial spread: "star" (all points share an element) or
# "triangle" (the points are the 3 pairs of a 3-element set).  A pairwise
# intersecting family of 2-subsets of a 6-set is always one of the two.
maximal_partial_kind = Counter()
extendable_kind = Counter()
for m in range(1 << NPTS):
    if not (is_partial[m] and m.bit_count() >= 2):
        continue
    kind = "star" if common_element(m) else "triangle"
    bucket = maximal_partial_kind if m in maximal_partial_set else extendable_kind
    bucket[f"{m.bit_count()}:{kind}"] += 1

# minimal blocking sets: blocking, but deleting any single point destroys that.
# (blocking is monotone: a superset of a blocking set is blocking, so
#  "no single deletion is blocking" == "no proper subset is blocking")
minimal_blocking_direct = set()
for mask in range(1 << NPTS):
    if not is_blocking[mask]:
        continue
    if all(not is_blocking[mask ^ (1 << j)] for j in bit_indices(mask)):
        minimal_blocking_direct.add(mask)
minimal_blocking_by_size = size_hist(minimal_blocking_direct)

# maximal bounded sets: bounded, and S + p contains a line for every p outside S
maximal_bounded_by_size = Counter()
for mask in range(1 << NPTS):
    if not is_bounded[mask]:
        continue
    missing = ALL & ~mask
    if missing and any(is_bounded[mask | (1 << j)] for j in bit_indices(missing)):
        continue
    maximal_bounded_by_size[mask.bit_count()] += 1

# --------------------------------------------------------------------------
# 2. Spreads (5 pairwise non-collinear points == a line spread's point set)
# --------------------------------------------------------------------------
SPREADS = [mask for mask in range(1 << NPTS)
           if is_partial[mask] and mask.bit_count() == 5]
assert len(SPREADS) == partial_by_size[5]
assert all(is_partial[s] for s in SPREADS)
SPREADS.sort()

# every spread must meet every line exactly once (it is a "line spread" point set)
for s in SPREADS:
    for lm in LINE_MASKS:
        assert bin(s & lm).count("1") == 1, "spread does not meet a line once"

pair_hist = Counter()
for a, b in itertools.combinations(SPREADS, 2):
    pair_hist[bin(a & b).count("1")] += 1

through_point = Counter()
for p in range(NPTS):
    through_point[sum(1 for s in SPREADS if (s >> p) & 1)] += 1

through_noncollinear_pair = Counter()
through_collinear_pair = Counter()
n_noncollinear_pairs = 0
n_collinear_pairs = 0
for a, b in itertools.combinations(range(NPTS), 2):
    cnt = sum(1 for s in SPREADS if ((s >> a) & 1) and ((s >> b) & 1))
    if (PARTNERS[a] >> b) & 1:
        n_collinear_pairs += 1
        through_collinear_pair[cnt] += 1
    else:
        n_noncollinear_pairs += 1
        through_noncollinear_pair[cnt] += 1
assert n_collinear_pairs + n_noncollinear_pairs == NPTS * (NPTS - 1) // 2

# which structure do the spreads have?  label each spread by the common element
# (a 5-set of pairwise intersecting 2-subsets either is a star or a triangle;
#  size 5 forces a star)
spread_centers = []
for s in SPREADS:
    common = set.intersection(*[set(POINTS[i]) for i in bit_indices(s)])
    assert len(common) == 1, "spread is not a star"
    spread_centers.append(next(iter(common)))
assert sorted(spread_centers) == list(ELEMENTS)

# the size-5 minimal blocking sets are exactly the spreads: every spread meets
# every line in exactly 1 point, and 5 is the blocking number
minimal_blocking_size5 = {m for m in minimal_blocking_direct if m.bit_count() == 5}
assert minimal_blocking_size5 == set(SPREADS)
assert min(k for k in minimal_blocking_by_size) == 5

# bonus: the other possible sense of "spread" on this board -- 5 pairwise
# disjoint lines covering all 15 points (= a 1-factorization of K6)
line_spreads = []
for combo in itertools.combinations(range(len(LINES)), 5):
    covered = 0
    for a, b in itertools.combinations(combo, 2):
        if LINE_MASKS[a] & LINE_MASKS[b]:
            break
        covered |= LINE_MASKS[a] | LINE_MASKS[b]
    else:
        if bin(covered).count("1") == NPTS:
            line_spreads.append(combo)
assert all(len(c) == 5 for c in line_spreads)

# --------------------------------------------------------------------------
# 3. Cross-checks with independent enumerations
# --------------------------------------------------------------------------
# 3a. spreads by exhaustive enumeration of all five-sets
spreads_bruteforce = 0
for combo in itertools.combinations(range(NPTS), 5):
    if all(not (PARTNERS[a] >> b) & 1 for a, b in itertools.combinations(combo, 2)):
        spreads_bruteforce += 1
assert spreads_bruteforce == len(SPREADS)

# 3b. blocking sets via a coverage-union DP: a different data structure
#     (each subset is mapped to the bitmask of LINES it hits, instead of
#      testing "S & L == 0" line by line)
point_lines = [0] * NPTS
for li, lm in enumerate(LINE_MASKS):
    for i in bit_indices(lm):
        point_lines[i] |= 1 << li
FULL_LINES = (1 << len(LINE_MASKS)) - 1
cov = [0] * (1 << NPTS)
for mask in range(1, 1 << NPTS):
    low = mask & -mask
    cov[mask] = cov[mask ^ low] | point_lines[low.bit_length() - 1]
blocking_by_cov = {m for m in range(1 << NPTS) if cov[m] == FULL_LINES}
assert Counter(m.bit_count() for m in blocking_by_cov) == blocking_by_size
assert blocking_by_cov == {m for m in range(1 << NPTS) if is_blocking[m]}

# 3c. blocking sets a third time: recursive hitting-set search on the lines,
#     closed upwards (every superset of a leaf is blocking, and every
#     blocking set contains a leaf, so this is complete)
def hitting_leaves():
    leaves = []

    def rec(chosen, uncovered):
        if not uncovered:
            leaves.append(chosen)
            return
        lm = uncovered[0]
        for i in bit_indices(lm):
            rec(chosen | (1 << i),
                tuple(m for m in uncovered if not (m >> i) & 1))

    rec(0, tuple(LINE_MASKS))
    return leaves


leaves = hitting_leaves()
blocking_enum = set()
for leaf in leaves:
    rest = ALL & ~leaf
    sub = rest
    while True:
        blocking_enum.add(leaf | sub)
        if sub == 0:
            break
        sub = (sub - 1) & rest
assert blocking_enum == blocking_by_cov

# 3d. minimal blocking sets, by the equivalent local characterisation
#     C minimal blocking  <=>  every p in C has a line L with C cap L = {p}
minimal_by_line_char = set()
for m in blocking_by_cov:
    if all(any((lm & m) == (1 << p) for lm in LINE_MASKS)
           for p in bit_indices(m)):
        minimal_by_line_char.add(m)
assert Counter(m.bit_count() for m in minimal_by_line_char) == minimal_blocking_by_size

# --------------------------------------------------------------------------
# 3e. What ARE the 91 minimal blocking sets?  Identify them with explicit
#     K6 subgraphs and check set equality (not just the counts).
# --------------------------------------------------------------------------
EDGES = list(itertools.combinations(ELEMENTS, 2))


def edge_mask(pred):
    m = 0
    for a, b in EDGES:
        if pred(a, b):
            m |= 1 << POINT_INDEX[frozenset((a, b))]
    return m


stars = {edge_mask(lambda a, b, v=v: v in (a, b)) for v in ELEMENTS}
k4_sets = {edge_mask(lambda a, b, S=set(S): a in S and b in S)
           for S in itertools.combinations(ELEMENTS, 4)}
k5_minus_k3 = set()
for v in ELEMENTS:
    rest = [x for x in ELEMENTS if x != v]
    base = edge_mask(lambda a, b, R=set(rest): a in R and b in R)
    for T in itertools.combinations(rest, 3):
        tri = edge_mask(lambda a, b, T=set(T): a in T and b in T)
        k5_minus_k3.add(base - tri)
k33_sets = set()
for S in itertools.combinations(ELEMENTS, 3):
    Ss = set(S)
    k33_sets.add(edge_mask(lambda a, b, S=Ss: (a in S) != (b in S)))

assert len(stars) == 6 and len(k4_sets) == 15
assert len(k5_minus_k3) == 60 and len(k33_sets) == 10


def minimal_blocking_of_size(k):
    return {m for m in minimal_blocking_direct if m.bit_count() == k}


assert minimal_blocking_of_size(5) == stars          # the spreads / ovoids
assert minimal_blocking_of_size(6) == k4_sets        # E(K4) on a 4-set
assert minimal_blocking_of_size(7) == k5_minus_k3    # E(K5) minus a triangle
assert minimal_blocking_of_size(9) == k33_sets       # K_{3,3} across a 3+3 split

# and the maximal bounded (= safe) sets, complements of the above
maximal_bounded_set = set()
for mask in range(1 << NPTS):
    if not is_bounded[mask]:
        continue
    missing = ALL & ~mask
    if missing and any(is_bounded[mask | (1 << j)] for j in bit_indices(missing)):
        continue
    maximal_bounded_set.add(mask)


def maximal_bounded_of_size(k):
    return {m for m in maximal_bounded_set if m.bit_count() == k}


k5_sets = {edge_mask(lambda a, b, S=set(S): a in S and b in S)
           for S in itertools.combinations(ELEMENTS, 5)}
join_of_two = {edge_mask(lambda a, b, S=set(S): a in S or b in S)
               for S in itertools.combinations(ELEMENTS, 2)}
two_triangles = set()
for S in itertools.combinations(ELEMENTS, 3):
    Sc = set(ELEMENTS) - set(S)
    two_triangles.add(edge_mask(
        lambda a, b, S=set(S), Sc=Sc: (a in S and b in S) or (a in Sc and b in Sc)))
star_plus_triangle = set()
for v in ELEMENTS:
    star = edge_mask(lambda a, b, v=v: v in (a, b))
    rest = [x for x in ELEMENTS if x != v]
    for T in itertools.combinations(rest, 3):
        tri = edge_mask(lambda a, b, T=set(T): a in T and b in T)
        star_plus_triangle.add(star | tri)

assert len(two_triangles) == 10 and len(k5_sets) == 6
assert len(join_of_two) == 15 and len(star_plus_triangle) == 60
assert maximal_bounded_of_size(6) == two_triangles
assert maximal_bounded_of_size(8) == star_plus_triangle
assert maximal_bounded_of_size(9) == join_of_two
assert maximal_bounded_of_size(10) == k5_sets

# --------------------------------------------------------------------------
# 4. Duality: complement of a bounded set is a blocking set
# --------------------------------------------------------------------------
# |S cap L| <= 2  for all L   <=>   C = P \ S meets every L
duality = []
duality_pointwise = True
for k in SIZES:
    bounded_k = sum(1 for m in range(1 << NPTS)
                    if is_bounded[m] and m.bit_count() == k)
    blocking_15_minus_k = sum(1 for m in range(1 << NPTS)
                              if is_blocking[m] and m.bit_count() == NPTS - k)
    duality.append([k, bounded_k, blocking_15_minus_k])
    if bounded_k != blocking_15_minus_k:
        duality_pointwise = False

pointwise_bij = True
for m in range(1 << NPTS):
    if bool(is_bounded[m]) != bool(is_blocking[ALL ^ m]):
        pointwise_bij = False
        break
assert duality_pointwise and pointwise_bij

# maximal bounded <-> minimal blocking, pointwise
# (maximal_bounded_set was built in section 3e)
minimal_blocking_set = minimal_by_line_char
complement_of_max_bounded = {ALL ^ m for m in maximal_bounded_set}
maximal_iff_minimal = complement_of_max_bounded == minimal_blocking_set
max_vs_min_by_size = []
max_vs_min_ok = True
for k in SIZES:
    a = sum(1 for m in maximal_bounded_set if m.bit_count() == k)
    b = sum(1 for m in minimal_blocking_set if m.bit_count() == NPTS - k)
    max_vs_min_by_size.append([k, a, b])
    if a != b:
        max_vs_min_ok = False
assert maximal_iff_minimal and max_vs_min_ok

# --------------------------------------------------------------------------
# 5. Assemble result.json
# --------------------------------------------------------------------------
def hist_json(counter, sizes=SIZES):
    return {str(k): int(counter.get(k, 0)) for k in sizes}


result = {
    "board": {
        "points": NPTS,
        "lines": len(LINES),
        "points_per_line": 3,
        "lines_per_point": LINES_THROUGH_POINT[0],
        "collinear_iff": "disjoint pairs",
        "universe_subsets": 1 << NPTS,
        "model": "points = edges of K6, lines = 1-factors (perfect matchings) of K6",
        "point_graph": "Kneser graph K(6,2) = srg(15,6,1,3), complement of L(K6)",
        "line_pair_meet_sizes": {str(k): v for k, v in sorted(LINE_PAIR_MEET.items())},
        "lines_disjoint_from_a_given_line": LINES_DISJOINT_COUNT,
        "note": ("two lines may be disjoint (their union is a 6-cycle), "
                 "so a single line is NOT a blocking set"),
    },
    "partial_spreads_by_size": hist_json(partial_by_size),
    "maximal_partial_spreads_by_size": hist_json(maximal_partial_by_size),
    "maximal_partial_spreads_by_kind": {
        k: int(v) for k, v in sorted(maximal_partial_kind.items())
    },
    "extendable_partial_spreads_by_kind": {
        k: int(v) for k, v in sorted(extendable_kind.items())
    },
    "every_partial_spread_extends_to_a_spread": bool(
        set(maximal_partial_by_size) == {5}
    ),
    "extendable_partial_spreads_by_size": hist_json(extendable_by_size),
    "blocking_sets_by_size": hist_json(blocking_by_size),
    "minimal_blocking_sets_by_size": hist_json(minimal_blocking_by_size),
    "blocking_number": min(k for k in blocking_by_size if blocking_by_size[k]),
    "minimal_blocking_sets_of_size_5_are_the_spreads": True,
    "minimal_blocking_structure": {
        "5": {
            "count": len(stars),
            "description": "the 6 stars E(star_v): all 5 edges at one vertex "
                           "(= the spreads / ovoids)",
        },
        "6": {
            "count": len(k4_sets),
            "description": "the 15 edge sets E(K4): all edges inside a 4-set",
        },
        "7": {
            "count": len(k5_minus_k3),
            "description": "the 60 sets E(K5) - E(K3): all edges inside a "
                           "5-set except those of a triangle "
                           "(6 isolated-vertex choices x 10 triangles)",
        },
        "9": {
            "count": len(k33_sets),
            "description": "the 10 complete bipartite graphs K_{3,3}: all "
                           "edges across a 3+3 split of the 6 elements",
        },
        "method": "explicit subgraph families compared as SETS with the "
                  "enumerated minimal blocking sets (asserted in census.py)",
    },
    "maximal_bounded_structure": {
        "6": {
            "count": len(two_triangles),
            "description": "the 10 unions of two edge-disjoint triangles "
                           "(10 = ways to split 6 elements into two 3-sets)",
        },
        "8": {
            "count": len(star_plus_triangle),
            "description": "the 60 sets star_v + triangle on 3 of the other "
                           "5 elements",
        },
        "9": {
            "count": len(join_of_two),
            "description": "the 15 sets of all edges meeting a fixed 2-set "
                           "{u,v} (K_{2,4} plus uv)",
        },
        "10": {
            "count": len(k5_sets),
            "description": "the 6 edge sets E(K5) of a 5-set (= complements "
                           "of the spreads)",
        },
    },
    "duality_check": duality,
    "duality_all_sizes_equal": bool(duality_pointwise and pointwise_bij),
    "maximal_bounded_vs_minimal_blocking": {
        "per_size": max_vs_min_by_size,
        "all_sizes_equal": bool(max_vs_min_ok),
        "pointwise_complement_bijection": bool(maximal_iff_minimal),
    },
    "spreads": len(SPREADS),
    "spreads_are_exactly_maximal_partial_spreads_of_size_5": (
        {m for m in maximal_partial_set if m.bit_count() == 5} == set(SPREADS)
    ),
    "spread_pairwise_intersections": hist_json(pair_hist, range(0, 7)),
    "spreads_through_point": hist_json(through_point),
    "spreads_through_noncollinear_pair": hist_json(through_noncollinear_pair),
    "spreads_through_collinear_pair": hist_json(through_collinear_pair),
    "design_parameters": {
        "num_spreads": len(SPREADS),
        "block_size": 5,
        "num_points": NPTS,
        "pairs_noncollinear": n_noncollinear_pairs,
        "pairs_collinear": n_collinear_pairs,
        "lambda_noncollinear": sorted(set(through_noncollinear_pair)),
        "lambda_collinear": sorted(set(through_collinear_pair)),
        "pair_intersection_sizes": sorted(set(pair_hist)),
        "uniform_replication": len(set(through_point)) == 1,
        "uniform_pair_intersection": len(set(pair_hist)) == 1,
        "is_2_design_on_all_pairs": (
            len(set(through_point)) == 1
            and len(set(through_noncollinear_pair)) == 1
            and len(set(through_collinear_pair)) == 1
            and next(iter(set(through_noncollinear_pair)))
            == next(iter(set(through_collinear_pair)))
        ),
    },
    "spread_centers": {str(i): c for i, c in enumerate(spread_centers)},
    "spread_point_sets": [
        sorted(POINT_NAME[i] for i in bit_indices(s)) for s in SPREADS
    ],
    "line_spreads": len(line_spreads),
    "line_spreads_note": (
        "the other sense of 'spread': 5 pairwise disjoint lines covering all "
        "15 points = one 1-factorization of K6. There are also 6 of these, "
        "but they are a different family from the 6 point spreads; the task's "
        "'spreads' below are always the 5-point/ovoid version."
    ),
    "reinterpretation": {
        "points": "edges of K6 (15)",
        "lines": "perfect matchings / 1-factors of K6 (15, 3 edges each)",
        "partial_spread": "clique of the line graph L(K6): pairwise "
                          "intersecting edges = star or triangle",
        "spread": "star at one vertex = maximum clique of L(K6), size 5",
        "bounded_set": "edge set containing no perfect matching "
                       "(S contains no line)",
        "blocking_set": "edge set meeting every perfect matching "
                        "(a transversal of the 15 1-factors)",
    },
    "cross_checks": {
        "spreads_by_five_set_enumeration": spreads_bruteforce,
        "blocking_sets_by_coverage_dp": len(blocking_by_cov),
        "blocking_sets_by_hitting_search": len(blocking_enum),
        "hitting_search_leaves": len(leaves),
        "blocking_histograms_agree": True,
        "blocking_sets_identical_across_methods": True,
        "minimal_blocking_two_methods_agree": True,
        "spread_meets_every_line_exactly_once": True,
        "spreads_are_stars_of_K6": True,
    },
    "totals": {
        "sum_partial_spreads": sum(partial_by_size.values()),
        "sum_maximal_partial_spreads": sum(maximal_partial_by_size.values()),
        "sum_blocking_sets": sum(blocking_by_size.values()),
        "sum_minimal_blocking_sets": sum(minimal_blocking_by_size.values()),
    },
}

(HERE / "result.json").write_text(
    json.dumps(result, indent=2, sort_keys=False) + "\n", encoding="utf-8"
)

# --------------------------------------------------------------------------
# 6. Human readable summary
# --------------------------------------------------------------------------
lines_out = []
A = lines_out.append
A("# GQ(2,2) doily: spreads, maximal partial spreads, blocking sets")
A("")
A("Exact census by brute force over all $2^{15}=32768$ point subsets.")
A("Generated by [`census.py`](census.py); machine readable data in "
  "[`result.json`](result.json).")
A("")
A("## Board")
A("")
A("- **points**: the 15 pairs $\\{i,j\\}\\subset\\{1,\\dots,6\\}$")
A("- **lines**: the 15 partitions of $\\{1,\\dots,6\\}$ into three pairs "
  f"({LINES_THROUGH_POINT[0]} points per line, "
  f"{LINES_THROUGH_POINT[0]} lines per point)")
A("- **collinear** $\\iff$ the two pairs are **disjoint**")
A("- equivalently: points = edges of $K_6$, lines = 1-factors (perfect "
  "matchings) of $K_6$; the point graph is the Kneser graph $K(6,2)$, i.e. "
  "$\\mathrm{srg}(15,6,1,3)$")
A(f"- two lines are either disjoint ({LINE_PAIR_MEET.get(0, 0)} unordered "
  f"pairs, union a 6-cycle) or meet in one point "
  f"({LINE_PAIR_MEET.get(1, 0)} unordered pairs)")
A("")
A("### Headline numbers")
A("")
A(f"- **spreads (5-point ovoids): {len(SPREADS)}**")
A("- partial spreads by size: "
  + ", ".join(f"{k} -> {partial_by_size[k]}"
              for k in sorted(partial_by_size)))
A("- maximal partial spreads: "
  + ", ".join(f"size {k} -> {maximal_partial_by_size[k]}"
              for k in sorted(maximal_partial_by_size))
  + " -- **not** all of size 5")
A(f"- blocking sets: {sum(blocking_by_size.values())} in total, blocking "
  f"number {min(k for k in blocking_by_size if blocking_by_size[k])}; the "
  f"{blocking_by_size.get(5, 0)} of size 5 are exactly the spreads")
A("- minimal blocking sets: "
  + ", ".join(f"size {k} -> {minimal_blocking_by_size[k]}"
              for k in sorted(minimal_blocking_by_size))
  + f" (total {sum(minimal_blocking_by_size.values())})")
A("- duality: per-size complement bijection between bounded ($|S\\cap L|\\le 2$) "
  "sets and blocking sets, exact at every size")
A(f"- spread intersections: every one of the "
  f"{sum(pair_hist.values())} unordered spread pairs meets in exactly 1 point; "
  f"every point lies on exactly {next(iter(set(through_point)))} spreads")
A("")
A("## 1. Partial spreads (pairwise non-collinear point sets)")
A("")
A("A partial spread is a set $S$ with $|S\\cap L|\\le 1$ for every line $L$ "
  "(at most one point per line); this is the same as 'no two points collinear'.")
A("")
A("| size | count |")
A("| ---: | ----: |")
for k in SIZES:
    A(f"| {k} | {partial_by_size.get(k, 0)} |")
A("")
A(f"Spread (size 5) count: **{len(SPREADS)}**, one for each element of "
  "$\\{1,\\dots,6\\}$ (each spread is a *star*: the 5 pairs through that "
  "element):")
A("")
for s, c in zip(SPREADS, spread_centers):
    A(f"- $S_{{{c}}}$ = `{{{','.join(POINT_COMPACT[i] for i in sorted(bit_indices(s)))}}}`")
A("")
A("## 2. Maximal partial spreads")
A("")
A("| size | maximal | extendable |")
A("| ---: | ------: | ---------: |")
for k in SIZES:
    A(f"| {k} | {maximal_partial_by_size.get(k, 0)} | "
      f"{extendable_by_size.get(k, 0)} |")
A("")
A("**Answer: no.** Not every maximal partial spread has size 5, so "
  "**not every partial spread extends to a spread**. Maximal sizes present: "
  + ", ".join(f"**{k}** ({maximal_partial_by_size[k]} sets)"
              for k in sorted(maximal_partial_by_size)) + ".")
A("")
A(f"- The {maximal_partial_by_size.get(3, 0)} maximal partial spreads of size "
  "3 are exactly the *triangles* $\\{ij,ik,jk\\}$ "
  f"($\\binom{{6}}{{3}}={maximal_partial_by_size.get(3, 0)}$ of them). Such a "
  "triple cannot be extended: no 2-element set meets all three edges of a "
  "triangle, so every one of the other 12 points is collinear with one of the "
  "three and would break the partial spread.")
A(f"- The {maximal_partial_by_size.get(5, 0)} maximal partial spreads of size "
  "5 are exactly the spreads (stars).")
A(f"- Nothing of size "
  + ", ".join(str(k) for k in (0, 1, 2, 4)
              if maximal_partial_by_size.get(k, 0) == 0)
  + f" is maximal, so the {extendable_by_size.get(4, 0)} size-4 partial "
  "spreads all extend to a spread (they are stars with one point removed), as "
  f"do the {extendable_by_size.get(3, 0)} star-type triples.")
A("")
A("Every partial spread of size $\\ge 2$ is a **star** (all its points share "
  "one element of $\\{1,\\dots,6\\}$) or a **triangle** (the 3 pairs of a "
  "3-element set); this is the standard classification of pairwise "
  "intersecting families of 2-subsets:")
A("")
A("| size | kind | maximal | extendable |")
A("| ---: | :--- | ------: | ---------: |")
for size in sorted({k.split(":")[0] for k in maximal_partial_kind} |
                   {k.split(":")[0] for k in extendable_kind}):
    for kind in ("star", "triangle"):
        key = f"{size}:{kind}"
        if key in maximal_partial_kind or key in extendable_kind:
            A(f"| {size} | {kind} | {maximal_partial_kind.get(key, 0)} | "
              f"{extendable_kind.get(key, 0)} |")
A("")
A("## 3. Blocking sets")
A("")
A(f"A blocking set meets every line. The blocking number is "
  f"**{min(k for k in blocking_by_size if blocking_by_size[k])}**: no set of "
  "size $\\le 4$ blocks, and the 6 blocking sets of size 5 are exactly the "
  "spreads (each spread meets every line in exactly one point).")
A("")
A("Note that in this model **a line is not a blocking set**: two 1-factors of "
  "$K_6$ can be edge disjoint (their union is a 6-cycle), e.g. "
  "$(12\\,34\\,56)$ and $(13\\,25\\,46)$; each line has exactly "
  f"{LINES_DISJOINT_COUNT} disjoint partners among the other 14 lines.")
A("")
A("| size | blocking sets | minimal blocking sets |")
A("| ---: | ------------: | --------------------: |")
for k in SIZES:
    A(f"| {k} | {blocking_by_size.get(k, 0)} | "
      f"{minimal_blocking_by_size.get(k, 0)} |")
A("")
A(f"Totals: {sum(blocking_by_size.values())} blocking sets, "
  f"{sum(minimal_blocking_by_size.values())} minimal blocking sets. Minimal "
  "blocking sets occur only at sizes "
  + ", ".join(str(k) for k in SIZES if minimal_blocking_by_size.get(k)) + ".")
A("")
A("### 3.1 What the minimal blocking sets are")
A("")
A("Read on $K_6$ (points = edges, lines = perfect matchings), each minimal "
  "blocking set is a distinguished subgraph; the families below were compared "
  "as *sets* with the enumerated ones, not just by cardinality:")
A("")
A("| size | count | as a subgraph of $K_6$ |")
A("| ---: | ----: | :---------------------- |")
A(f"| 5 | {len(stars)} | all edges at one vertex (a star) -- the spreads/ovoids |")
A(f"| 6 | {len(k4_sets)} | all edges inside a 4-set ($E(K_4)$) |")
A(f"| 7 | {len(k5_minus_k3)} | all edges inside a 5-set except a triangle "
  "($E(K_5)-E(K_3)$); 6 isolated-vertex choices $\\times$ 10 triangles |")
A(f"| 9 | {len(k33_sets)} | all edges across a $3+3$ split ($K_{{3,3}}$) |")
A("")
A("Dually, the maximal bounded (safe) sets are, by complement:")
A("")
A("| size | count | as a subgraph of $K_6$ |")
A("| ---: | ----: | :---------------------- |")
A(f"| 6 | {len(two_triangles)} | two edge-disjoint triangles |")
A(f"| 8 | {len(star_plus_triangle)} | a star plus a triangle on 3 of the "
  "other 5 elements |")
A(f"| 9 | {len(join_of_two)} | all edges meeting a fixed 2-set "
  "($K_{2,4}$ plus the edge $uv$) |")
A(f"| 10 | {len(k5_sets)} | all edges inside a 5-set ($E(K_5)$) |")
A("")
A("## 4. Duality check")
A("")
A("Because every line has exactly 3 points, "
  "$|S\\cap L|\\le 2\\ \\forall L$ is equivalent to "
  "$C=\\overline{S}$ meeting every line, i.e. $C$ blocking.")
A("")
A("| $k=|S|$ | # bounded $S$ | # blocking $C$ with $|C|=15-k$ |")
A("| ------: | ------------: | ---------------------------: |")
for k, a, b in duality:
    A(f"| {k} | {a} | {b} |")
A("")
A("All rows agree, and the complement map is a pointwise bijection between "
  "bounded sets and blocking sets. Likewise "
  "$S$ maximal with $|S\\cap L|\\le 2$ $\\iff$ $\\overline{S}$ minimal "
  "blocking (verified pointwise for all 32768 subsets, and per size in "
  "[`result.json`](result.json) under "
  "`maximal_bounded_vs_minimal_blocking`).")
A("")
A("## 5. Spread structure")
A("")
A(f"- {len(SPREADS)} spreads, labelled by their common element "
  "(vertex of $K_6$); spread $S_i$ = the 5 edges at vertex $i$.")
A("- Each point (edge $\\{i,j\\}$) lies in exactly 2 spreads: $S_i$ and $S_j$.")
A("- Two distinct spreads intersect in exactly 1 point, "
  "$S_i\\cap S_j=\\{\\{i,j\\}\\}$: intersection histogram "
  f"{dict(sorted(pair_hist.items()))}, {sum(pair_hist.values())} unordered pairs.")
A("- Every non-collinear (i.e. intersecting) pair of points lies in exactly "
  f"1 spread: {sum(through_noncollinear_pair.values())} such pairs; every "
  f"collinear (disjoint) pair lies in 0 spreads: "
  f"{sum(through_collinear_pair.values())} such pairs.")
A("")
A("So the spreads are **not** the blocks of a 2-design on all pairs "
  "(the two pair classes get different $\\lambda$), but they form a clean "
  "*pairwise balanced / dual grid* structure: the 6 spreads have the "
  "incidence of the 6 vertices of $K_6$, the 15 points are its edges, each "
  "pair of spreads meets in exactly one point and every point is on exactly "
  "two spreads. Equivalently a symmetric $6\\times 6$ off-diagonal grid: "
  "row $i$/column $j$ meet in the single point $\\{i,j\\}$, and each point "
  "appears once in each of its two spreads.")
A("")
A("**Bonus (other meaning of 'spread').** Five pairwise disjoint lines "
  "covering all 15 points = one 1-factorization of $K_6$: there are "
  f"**{len(line_spreads)}** line spreads, a family distinct from the 6 point "
  "spreads above (both counts happen to be 6).")
A("")
A("## Cross-checks")
A("")
A("- spreads recounted by enumerating all $\\binom{15}{5}=3003$ five-sets: "
  f"{spreads_bruteforce}")
A("- blocking sets recounted by two independent algorithms: a coverage-union "
  f"DP ({len(blocking_by_cov)} sets) and a recursive line hitting-set search "
  f"closed upwards ({len(blocking_enum)} sets); both agree with the direct "
  "scan as *sets*, not merely in totals")
A("- minimal blocking sets recomputed via the local line characterisation "
  "$\\forall p\\in C\\ \\exists L: C\\cap L=\\{p\\}$: agree")
A("- every spread meets every line in exactly one point (checked)")
A("- complement bijection checked pointwise on all 32768 subsets")
A("")

(HERE / "SUMMARY.md").write_text("\n".join(lines_out) + "\n", encoding="utf-8")

# --------------------------------------------------------------------------
# 7. Console report
# --------------------------------------------------------------------------
print("board: 15 points, 15 lines, 3 points/line, 3 lines/point")
print("line pairs: meet in a point =", LINE_PAIR_MEET.get(1, 0),
      "| disjoint =", LINE_PAIR_MEET.get(0, 0),
      "| lines disjoint from a given line =", LINES_DISJOINT_COUNT)
print()
print("partial spreads by size :", hist_json(partial_by_size))
print("maximal partial spreads :", hist_json(maximal_partial_by_size))
print("  maximal by kind       :", dict(sorted(maximal_partial_kind.items())))
print("extendable partial      :", hist_json(extendable_by_size))
print("  extendable by kind    :", dict(sorted(extendable_kind.items())))
print()
print("blocking sets by size   :", hist_json(blocking_by_size))
print("minimal blocking by size:", hist_json(minimal_blocking_by_size))
print("blocking number         :", min(k for k in blocking_by_size if blocking_by_size[k]))
print()
print("spreads                 :", len(SPREADS))
print("spread pairwise isect   :", hist_json(pair_hist, range(0, 7)))
print("spreads through point   :", hist_json(through_point))
print("through noncollinear pr :", hist_json(through_noncollinear_pair))
print("through collinear pair  :", hist_json(through_collinear_pair))
print()
print("duality check (k, bounded, blocking of 15-k):")
for k, a, b in duality:
    flag = "OK " if a == b else "BAD"
    print(f"  {flag} k={k:2d}  bounded={a:6d}  blocking(15-k)={b:6d}")
print()
print("maximal bounded vs minimal blocking (k, max bounded, min blocking 15-k):")
for k, a, b in max_vs_min_by_size:
    flag = "OK " if a == b else "BAD"
    print(f"  {flag} k={k:2d}  max_bounded={a:6d}  min_blocking(15-k)={b:6d}")
print()
print("spread centers (element of {1..6}):", spread_centers)
print("line spreads (= 1-factorizations of K6):", len(line_spreads))
print("cross-checks: spreads_bruteforce =", spreads_bruteforce,
      "| blocking_by_cov =", len(blocking_by_cov),
      "| blocking_enum =", len(blocking_enum))
print("wrote", HERE / "result.json")
print("wrote", HERE / "SUMMARY.md")
