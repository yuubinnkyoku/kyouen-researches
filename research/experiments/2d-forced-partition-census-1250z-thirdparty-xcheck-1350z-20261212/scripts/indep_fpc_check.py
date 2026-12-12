"""Independent third-party check for 2d-forced-partition-census-1250z.

Axes (all recomputed from scratch, no code shared with census_forced.js):
  A. minSigmaC closed form vs exhaustive profile enumeration (a<=8, b<=10).
  B. locus closed form (branch A: T=a+S for 1<=S<=a; branch B:
     T=(3a+S)/2 for a odd, a<=S<=3a) vs direct enumeration.
  C. K2166 unification: T=3a in locus <=> 3a = 2b-3 (a<=20, b<=40).
  D. Partition-instance counts for the 9 forced cases (independent
     bitmask DP, different code structure).
  E. Census recomputation (determined/undetermined/a7row) from the same
     published cap table, compared field-by-field with the JSON.
  F. Cross-checks against K2188 published partition facts:
     (3,3)@6 -> 1, (3,4)@7 -> 4, (3,5)@8 -> 3 sum-level/4 y-level,
     (3,6)@9 -> 0, (7,12)@21 -> 0.

Reads the published output/census_forced.json for comparison.
"""

import itertools
import json
import sys

PUB = sys.argv[1] if len(sys.argv) > 1 else "orig/output/census_forced.json"
fails = 0


def check(name, cond, detail=""):
    global fails
    if cond:
        print("OK  ", name, detail)
    else:
        fails += 1
        print("BAD ", name, detail)


# ---- A: minSigmaC ----
def min_sigma_c(T, a, b):
    """Min over profiles (k_x in 0..min(3,b), sum T) of sum C(k,2).
    Independent derivation: the cost function C(k,2) is convex, so the
    minimum profile levels all columns: fill cost-0 (k=1) across all
    columns, then cost-1 (k=2), then cost-2 (k=3)."""
    c = min(3, b)
    if T > c * a:
        return None
    # independent implementation via marginal costs
    costs = []
    for x in range(a):
        costs.append([0, 1, 2])  # marginal cost of 2nd, 3rd point... careful
    # marginal cost of going from k-1 to k points is k-1
    marg = []
    for x in range(a):
        for k in range(1, c + 1):
            marg.append(k - 1)
    marg.sort()
    if T > a * c:
        return None
    if T <= 0:
        return 0
    return sum(marg[:T]) if T <= len(marg) else None


def min_sigma_c_brute(T, a, b):
    c = min(3, b)
    if T > c * a:
        return None
    best = [None]

    def rec(i, rem, s):
        if i == a:
            if rem == 0 and (best[0] is None or s < best[0]):
                best[0] = s
            return
        for v in range(min(c, rem) + 1):
            rec(i + 1, rem - v, s + v * (v - 1) // 2)

    rec(0, T, 0)
    return best[0]


badA = 0
nA = 0
for a in range(1, 9):
    for b in range(1, 11):
        for T in range(1, 3 * a + 1):
            nA += 1
            if min_sigma_c(T, a, b) != min_sigma_c_brute(T, a, b):
                badA += 1
check("A: minSigmaC closed vs brute (1080)", badA == 0, f"checked={nA} bad={badA}")

# ---- B: locus ----
def locus_enum(a, b):
    out = []
    if b < 2:
        return out
    S = 2 * b - 3
    for T in range(1, 3 * a + 1):
        m = min_sigma_c(T, a, b)
        if m is not None and m == S:
            out.append(T)
    return out


def locus_closed(a, b):
    if b < 2:
        return []
    S = 2 * b - 3
    out = []
    if 1 <= S <= a:
        out.append(a + S)
    if a % 2 == 1 and a <= S <= 3 * a and (3 * a + S) % 2 == 0:
        T = (3 * a + S) // 2
        if T not in out:
            out.append(T)
    return sorted(out)


badB = 0
nB = 0
for a in range(1, 13):
    for b in range(1, 15):
        nB += 1
        if locus_enum(a, b) != locus_closed(a, b):
            badB += 1
check("B: locus closed vs enum (168)", badB == 0, f"checked={nB} bad={badB}")

# ---- C: K2166 unification ----
badC = 0
for b in range(2, 41):
    for a in range(1, 21):
        in_locus = (3 * a) in locus_enum(a, b)
        in_family = (3 * a == 2 * b - 3)
        if in_locus != in_family:
            badC += 1
check("C: K2166 unification (a<=20, b<=40)", badC == 0, f"bad={badC}")

# ---- D: partition counts (independent DP) ----
def count_partitions(b, n_trip, n_sing):
    """Partition [1..S], S=2b-3, into n_trip pair-sum triples of height
    3-subsets and n_sing singles (value = pair sum, multiplicity = #
    realizing pairs). Returns (sum_level, y_level)."""
    S = 2 * b - 3
    if S < 0 or n_trip * 3 + n_sing != S:
        return (0, 0)
    full = (1 << S) - 1
    # triples by bitmask over values 1..S (bit v-1)
    trip_masks = []
    for y1, y2, y3 in itertools.combinations(range(b), 3):
        m = (1 << (y1 + y2 - 1)) | (1 << (y1 + y3 - 1)) | (1 << (y2 + y3 - 1))
        trip_masks.append(m)
    sing_mult = {}
    for y1, y2 in itertools.combinations(range(b), 2):
        sing_mult[y1 + y2] = sing_mult.get(y1 + y2, 0) + 1
    # group triples by smallest covered value for canonical enumeration
    by_first = {}
    for m in trip_masks:
        v = ((m & -m).bit_length() - 1) + 1  # smallest value in mask
        by_first.setdefault(v, []).append(m)

    from functools import lru_cache

    @lru_cache(maxsize=None)
    def rec(mask, t, s):
        if mask == full:
            return (1, 1) if (t == 0 and s == 0) else (0, 0)
        # smallest uncovered value
        inv = (~mask) & full
        v = (inv & -inv).bit_length()  # value = bit index + 1
        sl = yl = 0
        if t > 0:
            for m in by_first.get(v, ()):
                if m & mask:
                    continue
                a1, b1 = rec(mask | m, t - 1, s)
                sl += a1
                yl += b1
        if s > 0 and sing_mult.get(v, 0) > 0:
            a1, b1 = rec(mask | (1 << (v - 1)), t, s - 1)
            sl += a1
            yl += b1 * sing_mult[v]
        return (sl, yl)

    return rec(0, n_trip, n_sing)


def profiles_forced(T, a, b):
    c = min(3, b)
    S = 2 * b - 3
    seen = set()
    for ks in itertools.product(range(c + 1), repeat=a):
        if sum(ks) != T:
            continue
        if sum(k * (k - 1) // 2 for k in ks) != S:
            continue
        key = tuple(sorted(ks))
        seen.add(key)
    return sorted(seen)


import math

CASES = [
    ("(3,3)@6", 3, 3, 6),
    ("(3,4)@7", 3, 4, 7),
    ("(3,5)@8", 3, 5, 8),
    ("(3,6)@9", 3, 6, 9),
    ("(6,2)@7", 6, 2, 7),
    ("(3,7)@10", 7, 3, 10),
    ("(7,10)@19", 7, 10, 19),
    ("(7,11)@20", 7, 11, 20),
    ("(7,12)@21", 7, 12, 21),
]

pub = json.load(open(PUB))
pub_cases = {c["label"].split(" ")[0]: c for c in pub["forcedCases"]}

for label, a, b, T in CASES:
    profs = profiles_forced(T, a, b)
    # published profile (as counts vector [n0,n1,n2,n3])
    plabel = label if label != "(3,7)@10" else "(3,7)@10 (orient (7,3))"
    pcase = None
    for c in pub["forcedCases"]:
        if c["label"].startswith(label.split(" ")[0]):
            pcase = c
            break
    def to_counts(prof_tuple):
        return [prof_tuple.count(k) for k in range(4)]
    mine_counts = sorted(to_counts(p) for p in profs)
    check(f"D: {label} profiles", mine_counts == sorted([list(x) for x in pcase["profiles"]]),
          f"mine={mine_counts} pub={pcase['profiles']}")
    if len(profs) == 1:
        prof = sorted(profs)[0]
        n_trip = prof.count(3)
        n_sing = prof.count(2)
        sl, yl = count_partitions(b, n_trip, n_sing)
        check(f"D: {label} partition counts", (sl, yl) == (pcase["partitionsSumLevel"], pcase["partitionsYLevel"]),
              f"mine=({sl},{yl}) pub=({pcase['partitionsSumLevel']},{pcase['partitionsYLevel']})")
        check(f"D: {label} columnOrderings", math.factorial(n_trip + n_sing) == pcase["columnOrderings"])

# ---- F: K2188 cross-checks ----
c33 = next(c for c in pub["forcedCases"] if c["label"] == "(3,3)@6")
c34 = next(c for c in pub["forcedCases"] if c["label"] == "(3,4)@7")
c35 = next(c for c in pub["forcedCases"] if c["label"] == "(3,5)@8")
c36 = next(c for c in pub["forcedCases"] if c["label"] == "(3,6)@9")
c712 = next(c for c in pub["forcedCases"] if c["label"] == "(7,12)@21 (K2166)")
check("F: (3,3)@6 sum-level == 1 (K2188)", c33["partitionsSumLevel"] == 1)
check("F: (3,4)@7 sum-level == 4 (K2188)", c34["partitionsSumLevel"] == 4)
check("F: (3,5)@8 3 sum-level / 4 y-level (K2188 C-column 2-way)",
      c35["partitionsSumLevel"] == 3 and c35["partitionsYLevel"] == 4)
check("F: (3,6)@9 partitions == 0 (K2188)", c36["partitionsSumLevel"] == 0 and c36["partitionsYLevel"] == 0)
check("F: (7,12)@21 partitions == 0 (K2166)", c712["partitionsSumLevel"] == 0 and c712["partitionsYLevel"] == 0)

# ---- E: census recomputation ----
ROWS = {
    1: ({1: 1, 2: 2}, None, 3, 3),
    2: ({1: 2, 2: 3, 3: 4, 4: 5}, None, 6, 5),
    3: ({1: 3, 2: 4, 3: 5, 4: 6, 5: 7, 6: 8}, None, 9, 7),
    4: ({1: 3, 2: 5, 3: 6, 4: 7, 5: 9, 6: 9, 7: 10, 8: 11}, None, 12, 9),
    5: ({1: 3, 2: 6, 3: 7, 4: 9, 5: 9, 6: 10, 7: 11, 8: 12, 9: 13, 10: 14, 11: 14}, None, 15, 12),
    6: ({1: 3, 2: 6, 3: 8, 4: 9, 5: 10, 6: 11, 7: 13, 8: 13, 9: 14, 10: 15, 11: 16, 12: 17}, None, 18, 13),
    7: ({1: 3, 2: 6, 3: 9, 4: 10, 5: 11, 6: 13, 7: 14, 8: 14, 9: 16},
         {10: (16, 20), 11: (17, 20), 12: (18, 20), 13: (18, 20), 14: (18, 21), 15: (18, 21)}, None, None),
}


def cap_of(a, b):
    A, B = (a, b) if a <= b else (b, a)
    if A not in ROWS:
        return ("unknown", 15, 3 * A - (0 if B >= 14 else 1))
    exact, interval, tail, pos = ROWS[A]
    if exact and B in exact:
        return ("exact", exact[B], None)
    if interval and B in interval:
        return ("interval", interval[B][0], interval[B][1])
    if pos and B >= pos:
        if tail is not None:
            return ("exact", tail, None)
    return None


det, undet = [], []
seen = set()
for a in range(1, 11):
    for b in range(1, 22):
        key = (min(a, b), max(a, b))
        if key in seen:
            continue
        seen.add(key)
        cap = cap_of(a, b)
        if cap is None:
            continue
        if cap[0] == "exact":
            T = cap[1] + 1
            orients = []
            if T in locus_closed(a, b):
                orients.append(f"({a},{b})")
            if T in locus_closed(b, a):
                orients.append(f"({b},{a})")
            if orients:
                det.append({"face": f"{key[0]},{key[1]}", "cap": cap[1], "T": T, "orients": orients})
        elif cap[0] in ("interval", "unknown"):
            lo, hi = cap[1], cap[2]
            routes = []
            for (A, B) in [(a, b), (b, a)]:
                for T in locus_closed(A, B):
                    if lo + 1 <= T <= hi + 1:
                        routes.append({"T": T, "orient": f"({A},{B})"})
            routes.sort(key=lambda r: r["T"])
            pinnable = any(r["T"] == lo + 1 for r in routes)
            if pinnable or routes:
                undet.append({"face": f"{key[0]},{key[1]}", "lo": lo, "hi": hi, "pinnable": pinnable, "routes": routes})

check("E: determined list matches", det == pub["determined"],
      f"mine={len(det)} pub={len(pub['determined'])}")
if det != pub["determined"]:
    print("MINE:", json.dumps(det))
    print("PUB :", json.dumps(pub["determined"]))
check("E: undetermined list matches", undet == pub["undetermined"],
      f"mine={len(undet)} pub={len(pub['undetermined'])}")
check("E: verify.minSigmaC 1080/0", pub["verify"]["minSigmaC"] == {"checked": 1080, "mismatches": 0})
check("E: verify.locus 168/0", pub["verify"]["locus"] == {"checked": 168, "mismatches": 0})
check("E: verify.k2166unification true", pub["verify"]["k2166unification"] is True)

# a7row
a7 = []
for b in range(10, 16):
    L1 = locus_closed(7, b)
    L2 = locus_closed(b, 7)
    cap = cap_of(7, b)
    routes = []
    for T in L1:
        if cap[1] + 1 <= T <= cap[2] + 1:
            routes.append({"T": T, "orient": f"(7,{b})"})
    for T in L2:
        if cap[1] + 1 <= T <= cap[2] + 1:
            routes.append({"T": T, "orient": f"({b},7)"})
    a7.append({"b": b, "interval": [cap[1], cap[2]],
               "locus": {f"(7,{b})": L1, f"({b},7)": L2},
               "pinnableNow": any(r["T"] == cap[1] + 1 for r in routes),
               "routesInInterval": routes})
check("E: a7row matches", a7 == pub["a7row"], f"mine={len(a7)} pub={len(pub['a7row'])}")

# README omission check: (4,5) is in JSON determined but not in README table
faces_readme = {"3,3", "3,4", "3,5", "3,6", "2,6", "3,7"}
faces_json = {d["face"] for d in pub["determined"]}
check("ERRATUM-CHECK: JSON determined faces", faces_json == faces_readme | {"4,5"},
      f"json_only={sorted(faces_json - faces_readme)} readme_only={sorted(faces_readme - faces_json)}")

print("ALL PASS" if fails == 0 else f"FAILURES={fails}")
sys.exit(1 if fails else 0)
