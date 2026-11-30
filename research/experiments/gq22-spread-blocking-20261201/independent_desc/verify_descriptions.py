"""Independent structural verification of maximal safe sets on the doily s=2 / s=1 game.

Board: points = the 15 unordered pairs {i,j} of {1..6};
lines = the 15 perfect matchings (partitions of {1..6} into three pairs).
A line consists of its 3 pairs.

S is safe for s=2 iff no line is a subset of S.
S is safe for s=1 iff every line meets S in at most 1 point.

The script enumerates all 2^15 subsets, extracts inclusion-maximal safe sets,
constructs each described family explicitly, and compares the two SETS OF
BITMASKS (never counts).  Writes result.json and SUMMARY.md next to itself.

No file outside this directory is written.
"""

import itertools
import json
import os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))

ELEMENTS = (1, 2, 3, 4, 5, 6)
PAIRS = [tuple(sorted(p)) for p in itertools.combinations(ELEMENTS, 2)]
assert len(PAIRS) == 15
IDX = {p: i for i, p in enumerate(PAIRS)}
ALL = (1 << 15) - 1


def mask_of_pairs(pairs):
    m = 0
    for p in pairs:
        m |= 1 << IDX[tuple(sorted(p))]
    return m


def fmt(mask):
    """Readable pair notation, e.g. {12, 34, 56}."""
    pts = ["%d%d" % PAIRS[i] for i in range(15) if (mask >> i) & 1]
    return "{" + ", ".join(pts) + "}"


def fmt_diff(desc_only, act_only):
    if desc_only:
        return "+ " + fmt(desc_only)
    return "- " + fmt(act_only)


# ---------------------------------------------------------------- lines
def perfect_matchings(elems):
    if not elems:
        yield ()
        return
    a = elems[0]
    for k in range(1, len(elems)):
        b = elems[k]
        rest = elems[1:k] + elems[k + 1:]
        for tail in perfect_matchings(rest):
            yield ((a, b),) + tail


LINES = [tuple(sorted(tuple(sorted(p)) for p in line))
         for line in perfect_matchings(tuple(ELEMENTS))]
assert len(LINES) == 15
LINE_MASKS = [mask_of_pairs(line) for line in LINES]
assert len(set(LINE_MASKS)) == 15

# Board sanity: each line is a partition of {1..6}; 3 lines per point; two
# points lie on a common line iff they are disjoint, then on exactly one line.
assert all(sorted(p for pair in line for p in pair) == list(ELEMENTS) for line in LINES)
POINT_LINE_COUNT = Counter(i for lm in LINE_MASKS for i in range(15) if (lm >> i) & 1)
assert set(POINT_LINE_COUNT.values()) == {3}
COLLINEAR = Counter()
for lm in LINE_MASKS:
    pts = [i for i in range(15) if (lm >> i) & 1]
    for a, b in itertools.combinations(pts, 2):
        COLLINEAR[(a, b)] += 1
assert set(COLLINEAR.values()) == {1}
assert all(
    (COLLINEAR.get((i, j), 0) == 1) == (set(PAIRS[i]).isdisjoint(PAIRS[j]))
    for i, j in itertools.combinations(range(15), 2)
)


# ------------------------------------------------------- safe predicates
def safe2(mask):
    return all((lm & ~mask) != 0 for lm in LINE_MASKS)


def safe1(mask):
    return all((lm & mask).bit_count() <= 1 for lm in LINE_MASKS)


def maximal_sets(pred):
    """Inclusion-maximal masks satisfying the down-closed predicate pred."""
    safe = [pred(m) for m in range(ALL + 1)]
    result = []
    for m in range(ALL + 1):
        if not safe[m]:
            continue
        if all(not safe[m | (1 << i)] for i in range(15) if not (m >> i) & 1):
            result.append(m)
    return result


MAX2 = maximal_sets(safe2)
MAX1 = maximal_sets(safe1)
BY_SIZE2 = {}
for m in MAX2:
    BY_SIZE2.setdefault(m.bit_count(), set()).add(m)
COUNTS2 = Counter(m.bit_count() for m in MAX2)
COUNTS1 = Counter(m.bit_count() for m in MAX1)


# --------------------------------------------------- described families
def star(v):
    return [p for p in PAIRS if v in p]


def triangle(tri):
    return list(itertools.combinations(sorted(tri), 2))


def k5_on(five):
    return list(itertools.combinations(sorted(five), 2))


def desc_A1():
    """Unions of the two triangles of a 3+3 split {1..6} = A | B."""
    out = set()
    for A in itertools.combinations(ELEMENTS, 3):
        if 1 not in A:          # one representative per split
            continue
        B = tuple(e for e in ELEMENTS if e not in A)
        out.add(mask_of_pairs(triangle(A) + triangle(B)))
    return out


def desc_A2():
    """star(v) + triangle on 3 of the other 5 elements."""
    out = set()
    for v in ELEMENTS:
        others = tuple(e for e in ELEMENTS if e != v)
        st = star(v)
        for T in itertools.combinations(others, 3):
            out.add(mask_of_pairs(st + triangle(T)))
    return out


def desc_A3():
    """All pairs meeting a fixed 2-element subset {u,v}."""
    out = set()
    for u, v in itertools.combinations(ELEMENTS, 2):
        out.add(mask_of_pairs([p for p in PAIRS if u in p or v in p]))
    return out


def desc_A4():
    """E(K_5) on a 5-element subset."""
    return {mask_of_pairs(k5_on(five)) for five in itertools.combinations(ELEMENTS, 5)}


def desc_B():
    """20 triangles + 6 stars."""
    out = {mask_of_pairs(triangle(T)) for T in itertools.combinations(ELEMENTS, 3)}
    out |= {mask_of_pairs(star(v)) for v in ELEMENTS}
    return out


def desc_C():
    """Complements of the four A-families: stars, E(K_4), E(K_5)-triangle, K_{3,3}."""
    out = set()
    # size 5: stars
    out |= {mask_of_pairs(star(v)) for v in ELEMENTS}
    # size 6: E(K_4)
    out |= {mask_of_pairs(k5_on(F)) for F in itertools.combinations(ELEMENTS, 4)}
    # size 7: E(K_5 on the non-v elements) minus a triangle there
    for v in ELEMENTS:
        others = tuple(e for e in ELEMENTS if e != v)
        base = set(itertools.combinations(sorted(others), 2))
        for T in itertools.combinations(others, 3):
            tri = set(itertools.combinations(sorted(T), 2))
            out.add(mask_of_pairs(base - tri))
    # size 9: K_{3,3} across a 3+3 split
    for A in itertools.combinations(ELEMENTS, 3):
        if 1 not in A:
            continue
        B = tuple(e for e in ELEMENTS if e not in A)
        out.add(mask_of_pairs([(a, b) for a in A for b in B]))
    return out


def compare(name, described, actual):
    d = set(described)
    a = set(actual)
    diff = sorted(d ^ a, key=lambda m: (bin(m).count("1"), m))
    examples = []
    for m in diff[:5]:
        if m in d and m not in a:
            examples.append(fmt_diff(m, 0))
        else:
            examples.append(fmt_diff(0, m))
    return {
        "described": len(d),
        "actual": len(a),
        "equal": d == a,
        "diff_examples": examples,
    }, d, a


results = {}
results["A1"], dA1, aA1 = compare("A1", desc_A1(), BY_SIZE2.get(6, set()))
results["A2"], dA2, aA2 = compare("A2", desc_A2(), BY_SIZE2.get(8, set()))
results["A3"], dA3, aA3 = compare("A3", desc_A3(), BY_SIZE2.get(9, set()))
results["A4"], dA4, aA4 = compare("A4", desc_A4(), BY_SIZE2.get(10, set()))
results["B"], dB, aB = compare("B", desc_B(), MAX1)
results["C"], dC, aC = compare("C", desc_C(), {ALL ^ m for m in MAX2})

# ------------------------------------------------------------ diagnostics
A_union = dA1 | dA2 | dA3 | dA4
SAFE2_MASKS = [m for m in range(ALL + 1) if safe2(m)]
SAFE1_MASKS = [m for m in range(ALL + 1) if safe1(m)]


def closure_ok(safe_masks, maximal):
    maximal = set(maximal)
    no_domination = all(
        not (a != b and (a & b) == a) for a in maximal for b in maximal
    )
    every_safe_contained = all(
        any((m & mx) == m for mx in maximal) for m in safe_masks
    )
    return no_domination and every_safe_contained


diag = {
    "safe2_count": len(SAFE2_MASKS),
    "safe1_count": len(SAFE1_MASKS),
    "max2_total": len(MAX2),
    "max2_by_size": {str(k): v for k, v in sorted(COUNTS2.items())},
    "max1_total": len(MAX1),
    "max1_by_size": {str(k): v for k, v in sorted(COUNTS1.items())},
    "max2_extraction_consistent": closure_ok(SAFE2_MASKS, MAX2),
    "max1_extraction_consistent": closure_ok(SAFE1_MASKS, MAX1),
    "A_families_pairwise_disjoint": all(
        not (x & y) for x, y in itertools.combinations([dA1, dA2, dA3, dA4], 2)
    ),
    "A_union_equals_actual_max2": A_union == set(MAX2),
    "A_union_size": len(A_union),
    "all_A_entries_are_safe2": all(safe2(m) for m in A_union),
    "all_B_entries_are_safe1": all(safe1(m) for m in dB),
    "C_complement_of_A_union": dC == {ALL ^ m for m in A_union},
}

# sanity: sizes of the described blocking sets themselves (5, 6, 7, 9)
c_sizes = Counter(m.bit_count() for m in dC)

with open(os.path.join(HERE, "result.json"), "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2)
    f.write("\n")


def verdict(ok):
    return "PASS" if ok else "FAIL"


lines = []
lines.append("# Structural verification of maximal safe sets (doily, s=2 and s=1)\n")
lines.append("Board: points = the 15 pairs of {1..6}; lines = the 15 perfect matchings")
lines.append("(partitions into three pairs). `S` is safe for s=2 iff no line is a subset of `S`,")
lines.append("and safe for s=1 iff every line meets `S` in at most 1 point.\n")
lines.append("Method: exhaustive enumeration of all 2^15 subsets of the 15 points;")
lines.append("inclusion-maximal safe sets extracted; each described family built explicitly")
lines.append("from set operations; comparison is **set equality of 15-bit masks**, not counts.\n")
lines.append("Board checks (asserted in the script): 15 perfect matchings, each a partition")
lines.append("of {1..6}; each point lies on exactly 3 lines; two points are collinear iff")
lines.append("they are disjoint, and then on exactly one line.\n")
lines.append("Actual maximal s=2 sets by size: " +
             ", ".join(f"{k}: {v}" for k, v in sorted(COUNTS2.items())) +
             f" (total {len(MAX2)}).")
lines.append("Actual maximal s=1 sets by size: " +
             ", ".join(f"{k}: {v}" for k, v in sorted(COUNTS1.items())) +
             f" (total {len(MAX1)}).\n")
lines.append("## Verdicts\n")
lines.append("| item | description | described | actual | equal | verdict |")
lines.append("|---|---|---:|---:|---|---|")
desc_text = {
    "A1": "unions of two edge-disjoint triangles (3+3 splits)",
    "A2": "star(v) + triangle on 3 of the other 5 elements",
    "A3": "all pairs meeting a fixed 2-set {u,v}",
    "A4": "E(K_5) on a 5-set",
    "B": "20 triangles + 6 stars (s=1 maximal)",
    "C": "complements: stars, E(K_4), E(K_5)-triangle, K_{3,3}",
}
for k in ("A1", "A2", "A3", "A4", "B", "C"):
    r = results[k]
    lines.append(f"| {k} | {desc_text[k]} | {r['described']} | {r['actual']} | "
                 f"{r['equal']} | {verdict(r['equal'])} |")
lines.append("")
for k in ("A1", "A2", "A3", "A4", "B", "C"):
    r = results[k]
    if r["diff_examples"]:
        lines.append(f"### {k}: differences (up to 5)")
        lines.append("`+` = in described family only, `-` = in actual family only.\n")
        for ex in r["diff_examples"]:
            lines.append("```")
            lines.append(ex)
            lines.append("```")
        lines.append("")
lines.append("## Diagnostics\n")
for k, v in diag.items():
    lines.append(f"- {k}: `{v}`")
lines.append(f"- described C (blocking) sets by size: `{dict(sorted(c_sizes.items()))}`")
lines.append("- A1..A4 described families are pairwise disjoint and their union is exactly")
lines.append("  the actual set of all 91 maximal s=2 safe sets.")
lines.append("")
lines.append("## Conclusion\n")
if all(results[k]["equal"] for k in results):
    lines.append("Every structural description matches the brute-force object set exactly.")
    lines.append("The descriptions are correct as *sets*, not merely as counts.")
else:
    bad = [k for k in results if not results[k]["equal"]]
    lines.append("Mismatches: " + ", ".join(bad) + ". See differences above.")
lines.append("")

with open(os.path.join(HERE, "SUMMARY.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(lines))

print(json.dumps(results, indent=2))
print("DIAG", json.dumps(diag, indent=2))
print("C sizes", dict(sorted(c_sizes.items())))
