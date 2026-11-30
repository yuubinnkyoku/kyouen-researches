#!/usr/bin/env python3
"""Independent exact computation of the K ladder on the doily GQ(2,2) = W(3,2).

K(s) = max |S| over point sets S with |S cap L| <= s for every line L,
for s = 0, 1, 2, 3.

Search space: all 2^15 = 32768 subsets; exact integer arithmetic; no solver.

Outputs (written next to this script):
    result.json
    SUMMARY.md
"""

from __future__ import annotations

import hashlib
import json
import platform
import time
from collections import Counter, defaultdict
from datetime import datetime, timezone
from itertools import combinations, permutations
from pathlib import Path

HERE = Path(__file__).resolve().parent
ELEMS = (1, 2, 3, 4, 5, 6)
N = 15
FULL = (1 << N) - 1
T0 = time.perf_counter()


# ---------------------------------------------------------------------------
# 1. Board construction: points = pairs, lines = partitions into three pairs
# ---------------------------------------------------------------------------
point_pairs = list(combinations(ELEMS, 2))
assert len(point_pairs) == 15
pair_index = {pair: i for i, pair in enumerate(point_pairs)}
point_labels = ["{" + str(a) + "," + str(b) + "}" for a, b in point_pairs]


def partitions_into_pairs(elems):
    """Yield every partition of a tuple of distinct elements into unordered pairs."""
    if not elems:
        yield []
        return
    a = elems[0]
    for i in range(1, len(elems)):
        b = elems[i]
        rest = elems[1:i] + elems[i + 1:]
        for tail in partitions_into_pairs(rest):
            yield [(a, b)] + tail


raw_partitions = list(partitions_into_pairs(ELEMS))
assert len(raw_partitions) == 15

lines = sorted(
    {
        tuple(sorted(pair_index[tuple(sorted(part))] for part in partition))
        for partition in raw_partitions
    }
)
assert len(lines) == 15


def line_elements(line):
    return sorted(x for p in line for x in point_pairs[p])


# Independent construction of the lines: scan all 720 permutations of {1..6},
# read off the three consecutive pairs, and canonicalise.  Must give the same
# 15 perfect matchings as the recursive partition generator above.
perm_line_set = {
    tuple(
        sorted(tuple(sorted(perm[2 * k:2 * k + 2])) for k in range(3))
    )
    for perm in permutations(ELEMS)
}
assert len(perm_line_set) == 15
perm_lines = sorted(
    tuple(sorted(pair_index[part] for part in partition))
    for partition in perm_line_set
)
assert perm_lines == lines


point_lines = [[] for _ in range(N)]
for li, line in enumerate(lines):
    for p in line:
        point_lines[p].append(li)

collinear = [[False] * N for _ in range(N)]
pair_line_count = Counter()
for line in lines:
    for a, b in combinations(line, 2):
        collinear[a][b] = collinear[b][a] = True
        pair_line_count[(a, b)] += 1

line_masks = [sum(1 << p for p in line) for line in lines]


def line_hits(mask):
    return tuple((mask & lm).bit_count() for lm in line_masks)


# ---------------------------------------------------------------------------
# 2. Board verification
# ---------------------------------------------------------------------------
collinear_pairs = sum(1 for a, b in combinations(range(N), 2) if collinear[a][b])
noncollinear_pairs = 105 - collinear_pairs

# The six star ovoids: for vertex i of K6, the five pairs incident with i.
stars = []
for i in ELEMS:
    mask = 0
    for j in ELEMS:
        if i != j:
            mask |= 1 << pair_index[(min(i, j), max(i, j))]
    stars.append(mask)

board_checks = {
    "point_count_15": len(point_pairs) == 15,
    "line_count_15": len(lines) == 15,
    "every_line_has_3_points": all(len(line) == 3 for line in lines),
    "every_line_partitions_1_to_6": all(
        line_elements(line) == list(ELEMS) for line in lines
    ),
    "permutation_construction_agrees": perm_lines == lines,
    "every_point_lies_on_3_lines": all(len(v) == 3 for v in point_lines),
    "two_points_collinear_iff_pairs_disjoint": all(
        collinear[a][b] == set(point_pairs[a]).isdisjoint(set(point_pairs[b]))
        for a, b in combinations(range(N), 2)
    ),
    "collinear_pairs_45": collinear_pairs == 45,
    "noncollinear_pairs_60": noncollinear_pairs == 60,
    "two_points_on_at_most_one_line": all(
        v == 1 for v in pair_line_count.values()
    )
    and len(pair_line_count) == 45,
    "two_lines_meet_in_at_most_one_point": all(
        len(set(x) & set(y)) <= 1 for x, y in combinations(lines, 2)
    ),
    "perp_of_point_meets_nonincident_line_once": all(
        sum(1 for q in line if collinear[p][q]) == 1
        for p in range(N)
        for line in lines
        if p not in line
    ),
    "six_star_ovoids_exist": len(stars) == 6
    and all(mask.bit_count() == 5 for mask in stars),
    "stars_meet_every_line_once": all(line_hits(m) == (1,) * 15 for m in stars),
    "stars_pairwise_meet_in_one_point": all(
        (a & b).bit_count() == 1 for a, b in combinations(stars, 2)
    ),
    "each_point_on_two_stars": all(
        sum(1 for m in stars if (m >> p) & 1) == 2 for p in range(N)
    ),
}
failed_checks = [name for name, ok in board_checks.items() if not ok]
assert not failed_checks, failed_checks


# ---------------------------------------------------------------------------
# 3. Exhaustive enumeration of all 2^15 subsets
# ---------------------------------------------------------------------------
t_enum = time.perf_counter()
popcount = [m.bit_count() for m in range(1 << N)]
all_hits = [line_hits(m) for m in range(1 << N)]
enum_seconds = time.perf_counter() - t_enum

ladder = []
extremal_sets = {}
for s in range(4):
    satisfying = [m for m in range(1 << N) if max(all_hits[m]) <= s]
    K = max(popcount[m] for m in satisfying)
    extremal = [m for m in satisfying if popcount[m] == K]
    every_line_exactly_s = all(all(h == s for h in all_hits[m]) for m in extremal)
    ceiling = (15 * s) // 3
    extremal_sets[s] = extremal
    ladder.append(
        {
            "s": s,
            "ceiling": ceiling,
            "K": K,
            "attained": K == ceiling,
            "count": len(extremal),
            "every_line_exactly_s": every_line_exactly_s,
            "num_sets_satisfying_constraint": len(satisfying),
        }
    )

assert [row["K"] for row in ladder] == [0, 5, 10, 15], ladder
assert [row["count"] for row in ladder] == [1, 6, 6, 1], ladder
assert all(row["attained"] for row in ladder), ladder
assert all(row["every_line_exactly_s"] for row in ladder), ladder


# ---------------------------------------------------------------------------
# 4. Uniform sets, ovoids and complements
# ---------------------------------------------------------------------------
uniform = defaultdict(list)
for m in range(1 << N):
    hits = set(all_hits[m])
    if len(hits) == 1:
        uniform[hits.pop()].append(m)

ovoids = uniform[1]
complements = [FULL ^ m for m in ovoids]

# Independent cross-check: enumerate 5-subsets and 10-subsets directly.
ovoids_by_size = []
for comb in combinations(range(N), 5):
    mask = sum(1 << p for p in comb)
    if all(h == 1 for h in line_hits(mask)):
        ovoids_by_size.append(mask)

complements_by_size = []
for comb in combinations(range(N), 10):
    mask = sum(1 << p for p in comb)
    if all(h == 2 for h in line_hits(mask)):
        complements_by_size.append(mask)

assert set(ovoids) == set(stars), "ovoids are not exactly the six stars"
assert set(ovoids) == set(extremal_sets[1])
assert set(complements) == set(extremal_sets[2])
assert set(ovoids_by_size) == set(ovoids)
assert set(complements_by_size) == set(complements)
assert len(complements) == 6
assert all(popcount[m] == 10 for m in complements)
assert all(line_hits(m) == (2,) * 15 for m in complements)
assert {h: len(v) for h, v in uniform.items()} == {0: 1, 1: 6, 2: 6, 3: 1}
assert all(line_hits(m) == (1,) * 15 for m in ovoids)

ovoid_pair_intersections = Counter(
    popcount[a & b] for a, b in combinations(ovoids, 2)
)
complement_pair_intersections = Counter(
    popcount[a & b] for a, b in combinations(complements, 2)
)
point_ovoid_multiplicity = Counter(
    sum(1 for m in ovoids if (m >> p) & 1) for p in range(N)
)
assert ovoid_pair_intersections == Counter({1: 15})
assert complement_pair_intersections == Counter({6: 15})
assert point_ovoid_multiplicity == Counter({2: 15})


def star_vertex(mask):
    for i, star in enumerate(stars):
        if mask == star:
            return i + 1
    return None


def mask_points(mask):
    return [point_labels[p] for p in range(N) if (mask >> p) & 1]


ovoid_records = []
for m in sorted(ovoids, key=star_vertex):
    ovoid_records.append(
        {
            "star_at_vertex": star_vertex(m),
            "points": mask_points(m),
            "line_hits": list(all_hits[m]),
            "all_15_lines_exactly_1": all(h == 1 for h in all_hits[m]),
        }
    )

complement_records = []
for m in sorted(ovoids, key=star_vertex):
    c = FULL ^ m
    complement_records.append(
        {
            "complement_of_star_at_vertex": star_vertex(m),
            "points": mask_points(c),
            "line_hits": list(all_hits[c]),
            "all_15_lines_exactly_2": all(h == 2 for h in all_hits[c]),
        }
    )

uniform_summary = {
    str(h): {
        "count": len(masks),
        "set_sizes": sorted({popcount[m] for m in masks}),
        "line_hit_value": h,
    }
    for h, masks in sorted(uniform.items())
}


# ---------------------------------------------------------------------------
# 5. Hemisystem parity obstruction and counting ceiling
# ---------------------------------------------------------------------------
hemisystem_reason = (
    "q=2 is even, so (q+1)/2 = 3/2 is not an integer. Every line intersection "
    "|S cap L| is an integer, hence no point set can meet every line in exactly "
    "1.5 points; there is no midpoint object."
)

hemisystem = {
    "q": 2,
    "definition": "a point set meeting every line in exactly (q+1)/2 points",
    "target_line_intersection": 1.5,
    "exists": False,
    "reason": hemisystem_reason,
    "parity_obstruction": (
        "q even => (q+1)/2 is not an integer; a hemisystem requires q odd."
    ),
    "incidence_obstruction": (
        "If every line contained h points of S, then 3|S| = sum_L |S cap L| "
        "= 15h, so |S| = 5h; h = 1.5 would force |S| = 7.5, impossible."
    ),
    "uniform_sets_by_line_hit": uniform_summary,
    "conclusion": (
        "The only uniform line-intersection values realised by subsets of the "
        "15 points are h = 0, 1, 2, 3 (sizes 0, 5, 10, 15); h = 1.5 is absent."
    ),
}

ceiling_analysis = {
    "formula": "floor(15*s/3) = 5*s",
    "derivation": (
        "Each point lies on exactly 3 lines, so sum over lines of |S cap L| = "
        "3|S|. If every line contains at most s points of S, then "
        "3|S| <= 15*s, i.e. |S| <= 5s."
    ),
    "all_ceilings_attained": all(row["attained"] for row in ladder),
    "witnesses": {
        "0": "empty set",
        "1": "ovoid (a star of K6), size 5",
        "2": "complement of an ovoid, size 10",
        "3": "full point set, size 15",
    },
}


# ---------------------------------------------------------------------------
# 6. Assemble result.json
# ---------------------------------------------------------------------------
result = {
    "experiment": "w33-hemisystem-20261201/independent_doily",
    "generated_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    "script": "compute.py",
    "method": (
        "exhaustive subset enumeration over all 2^15 = 32768 subsets; "
        "exact integer arithmetic; no solver"
    ),
    "runtime": {
        "python": platform.python_version(),
        "enumeration_seconds": round(enum_seconds, 4),
        "total_seconds": round(time.perf_counter() - T0, 4),
    },
    "board": {
        "name": "doily GQ(2,2) = W(3,2)",
        "q": 2,
        "gq_order": [2, 2],
        "points": point_labels,
        "lines": [[point_labels[p] for p in line] for line in lines],
        "point_count": 15,
        "line_count": 15,
        "points_per_line": 3,
        "lines_per_point": 3,
        "collinearity_rule": (
            "two points {a,b} and {c,d} are collinear iff {a,b} and {c,d} "
            "are disjoint"
        ),
        "checks": board_checks,
        "all_checks_pass": True,
    },
    "ladder": ladder,
    "ceiling_analysis": ceiling_analysis,
    "ovoids": {
        "definition": "5-point sets meeting every line in exactly one point",
        "count": len(ovoids),
        "all_lines_exactly_1": all(line_hits(m) == (1,) * 15 for m in ovoids),
        "identification": (
            "the six ovoids are exactly the six stars {{i,j}: j != i} of K6 "
            "on the labels i = 1..6"
        ),
        "is_exactly_the_star_family": set(ovoids) == set(stars),
        "pairwise_intersection_sizes": {
            str(k): v for k, v in sorted(ovoid_pair_intersections.items())
        },
        "ovoids_per_point": {
            str(k): v for k, v in sorted(point_ovoid_multiplicity.items())
        },
        "sets": ovoid_records,
    },
    "ovoid_complements": {
        "definition": "complements in the 15-point set of the six ovoids",
        "count": len(complements),
        "all_lines_exactly_2": all(
            line_hits(m) == (2,) * 15 for m in complements
        ),
        "equals_extremal_sets_for_s2": set(complements) == set(extremal_sets[2]),
        "pairwise_intersection_sizes": {
            str(k): v for k, v in sorted(complement_pair_intersections.items())
        },
        "sets": complement_records,
    },
    "hemisystem_exists": False,
    "hemisystem_reason": hemisystem_reason,
    "hemisystem": hemisystem,
    "even_q_contrast": {
        "q2_verified_here": {
            "ovoid_rung": {
                "s": 1,
                "ceiling": 5,
                "attained": True,
                "witnesses": 6,
            },
            "complement_rung": {
                "s": 2,
                "ceiling": 10,
                "attained": True,
                "witnesses": 6,
            },
            "both_end_ceilings_attained": True,
        },
        "q3_context_not_recomputed_here": {
            "space": "W(3,3)",
            "point_count": 40,
            "line_count": 40,
            "line_size": 4,
            "ovoid_rung": {
                "s": 1,
                "ceiling": 10,
                "attained": False,
                "reason": "W(3,3) has no ovoid (q=3 is odd)",
            },
            "complement_rung": {
                "s": 3,
                "ceiling": 30,
                "attained": False,
                "reason": (
                    "a size-30 set with 3 points on every line would have a "
                    "10-point ovoid as complement; W(3,3) has none"
                ),
            },
            "indexing_note": (
                "For q=3 the complement rung is s=q=3, not s=2. In general an "
                "ovoid has q^2+1 points (s=1 ceiling) and its complement has "
                "q(q^2+1) points and meets every line q times (s=q ceiling)."
            ),
        },
        "mechanism": (
            "Both end rungs are attained exactly when W(3,q) has an ovoid. "
            "This holds for q=2 (six star ovoids) and fails for q=3 "
            "(no ovoid in W(3,3), q odd)."
        ),
    },
    "scope_notes": [
        "All q=2 numbers in this file are computed here by exhaustive "
        "enumeration of all 32768 subsets.",
        "The q=3 (W(3,3)) statement is supplied context / known literature; "
        "it is not recomputed by this q=2 script. Rung indexing is clarified "
        "in even_q_contrast.",
        "The GQ order parameter (s,t)=(2,2) is unrelated to the ladder "
        "parameter s.",
    ],
}

result_path = HERE / "result.json"
result_path.write_text(
    json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
)
result_sha256 = hashlib.sha256(result_path.read_bytes()).hexdigest()


# ---------------------------------------------------------------------------
# 7. Assemble SUMMARY.md
# ---------------------------------------------------------------------------
def yn(value):
    return "yes" if value else "no"


check_rows = "\n".join(
    f"| `{name}` | {yn(ok)} |" for name, ok in board_checks.items()
)
ladder_rows = "\n".join(
    "| {s} | {ceiling} | {K} | {attained} | {count} | {every} |".format(
        s=row["s"],
        ceiling=row["ceiling"],
        K=row["K"],
        attained=yn(row["attained"]),
        count=row["count"],
        every=yn(row["every_line_exactly_s"]),
    )
    for row in ladder
)
ovoid_rows = "\n".join(
    "| {v} | {pts} | {hits} |".format(
        v=rec["star_at_vertex"],
        pts=", ".join(rec["points"]),
        hits="1 (every line)" if rec["all_15_lines_exactly_1"] else "CHECK FAILED",
    )
    for rec in ovoid_records
)
uniform_rows = "\n".join(
    "| {h} | {count} | {sizes} |".format(
        h=h,
        count=info["count"],
        sizes=", ".join(str(x) for x in info["set_sizes"]),
    )
    for h, info in uniform_summary.items()
)

summary = f"""# Independent doily GQ(2,2): exact K ladder for s = 0,1,2,3

Experiment: `research/experiments/w33-hemisystem-20261201/independent_doily`

- Script: `compute.py` (run: `python compute.py`)
- Generated (UTC): {result["generated_utc"]}
- Method: exhaustive enumeration of all 2^15 = 32768 subsets, exact integer
  arithmetic, no solver.
- Machine-readable result: `result.json` (SHA-256 `{result_sha256}`).
- Verdict: K = (0, 5, 10, 15) for s = 0,1,2,3; all four counting ceilings 5s
  are attained.

## 1. Board and verification

The doily GQ(2,2) = W(3,2):

- **Points**: the 15 pairs {{i,j}} of {{1,...,6}}.
- **Lines**: the 15 partitions of {{1,...,6}} into three pairs; a line is the
  set of its three pairs.
- **Collinearity**: two points are collinear iff the pairs are disjoint.

All of the following checks pass:

| check | result |
|---|---|
{check_rows}

Consequences used below: 15 points, 15 lines, 3 points per line, 3 lines per
point, 45 collinear pairs (one line each), 60 non-collinear pairs (no line).
The 15 lines are the 15 perfect matchings of K6. The line set was built twice
(recursive partition generation and all 720 permutations of {{1,...,6}}); the
two constructions agree.

## 2. Ladder

Counting ceiling: each point lies on exactly 3 lines, so
`sum_L |S cap L| = 3|S| <= 15*s`, hence `|S| <= 5s = floor(15*s/3)`.

| s | ceiling 5s | K(s) | attained | count | every line exactly s |
|---|---|---|---|---|---|
{ladder_rows}

For s=0 and s=3 the extremal sets are the empty set and the full point set.
For s=1 the extremal sets are exactly the six ovoids; for s=2 they are exactly
their six complements. In every case the counting bound is tight, so every
line has exactly s points of every extremal set.

## 3. Ovoids (s=1)

An ovoid is a 5-point set meeting every line exactly once. There are exactly
six; they are the six stars of K6:

| star at vertex i | points | line intersections |
|---|---|---|
{ovoid_rows}

- Each ovoid has 5 points and all 15 lines meet it exactly once (checked).
- Every pair of ovoids meets in exactly 1 point (15 of 15 pairs).
- Each of the 15 points lies on exactly 2 of the 6 ovoids.

## 4. Ovoid complements (s=2)

Complementing the six ovoids gives six 10-point sets. Each of them meets every
line exactly twice (checked for every complement). They are exactly the
extremal sets for s=2, and each is a blocking set (every line meets it).

Every pair of complements meets in exactly 6 points (15 of 15 pairs).

## 5. Hemisystem: parity obstruction

A hemisystem on W(3,q) is a set meeting every line in `(q+1)/2` points. For
q=2 this would require `(q+1)/2 = 3/2 = 1.5` points per line. Line
intersection sizes are integers, so no such set exists: there is no midpoint
object. Equivalently, a uniform set with h points on every line would satisfy
`3|S| = 15h`, i.e. `|S| = 5h`; h=1.5 would give `|S| = 7.5`, impossible.

The exhaustive enumeration confirms the only uniform intersection values are:

| h (points on every line) | number of sets | set sizes |
|---|---|---|
{uniform_rows}

So the uniform objects are exactly: empty set (h=0), 6 ovoids (h=1),
6 ovoid complements (h=2), full point set (h=3). The midpoint h=1.5 is absent
by parity: q=2 is even, hence `(q+1)/2` is not an integer.

## 6. Even-q contrast

For q=2 (even) both ovoid-related ceilings are attained: s=1 with the 6 ovoids
of size q^2+1 = 5, and s=2 with their 6 complements of size 10, which meet
every line exactly q = 2 times. In fact all four ladder ceilings 0, 5, 10, 15
are attained.

For q=3 (W(3,3)) the analogous ovoid rung is s=1 with ceiling q^2+1 = 10, and
the complement rung is s=q=3 with ceiling q(q^2+1) = 30 (not s=2: the
complement of an ovoid meets each line q = 3 times). W(3,3) has no ovoid
(q odd), so neither of those two ceilings is attained. The q=3 statement is
supplied context / known literature; this q=2 script does not recompute it.
The mechanism is parity: ovoids of W(3,q) exist for even q, not for odd q.

## 7. Reproduction

```sh
cd research/experiments/w33-hemisystem-20261201/independent_doily
python compute.py
```

The script rebuilds the board, verifies all board axioms, enumerates all 32768
subsets, checks the ovoid and complement families both by bitmask enumeration
and by direct 5-subset / 10-subset enumeration, and rewrites `result.json` and
this file.
"""

(HERE / "SUMMARY.md").write_text(summary, encoding="utf-8")


# ---------------------------------------------------------------------------
# 8. Console report (ASCII only)
# ---------------------------------------------------------------------------
print("doily GQ(2,2) = W(3,2) -- independent exact ladder")
print(f"board: {len(point_pairs)} points, {len(lines)} lines, "
      f"3 points/line, 3 lines/point; all checks pass: {not failed_checks}")
print()
print("s | ceiling | K(s) | attained | count | every line exactly s")
for row in ladder:
    print(
        f"{row['s']} | {row['ceiling']:>7} | {row['K']:>4} | "
        f"{str(row['attained']):>8} | {row['count']:>5} | "
        f"{row['every_line_exactly_s']}"
    )
print()
print(f"ovoids: {len(ovoids)} (all lines exactly 1: "
      f"{result['ovoids']['all_lines_exactly_1']}); "
      f"exactly the six stars of K6: {result['ovoids']['is_exactly_the_star_family']}")
print(f"ovoid complements: {len(complements)} (all lines exactly 2: "
      f"{result['ovoid_complements']['all_lines_exactly_2']})")
print(f"uniform sets by hit value: "
      f"{ {h: len(v) for h, v in sorted(uniform.items())} }")
print(f"hemisystem exists: False (target 1.5 points/line; parity obstruction)")
print(f"enumeration: {enum_seconds:.3f}s; total: {time.perf_counter() - T0:.3f}s")
print(f"wrote {result_path} and {HERE / 'SUMMARY.md'}")
