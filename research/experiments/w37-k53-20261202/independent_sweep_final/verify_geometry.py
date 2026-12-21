"""Independent audit of the *inputs* of the final k=53 report, from the raw files.

Reads (read-only):
  research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt          (400 lines)
  research/experiments/tau-q7-and-w35-census-20261202/independent_q7_machinery/spread_w37.txt
  .../independent_q7_machinery/reps_m3.txt

Nothing is imported from the parent's code: the board is re-parsed here and every
invariant the report leans on is re-derived.  Writes only check_geometry.json here.

usage: python verify_geometry.py
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.abspath(os.path.join(HERE, "..", "..",
                                    "tau-q7-and-w35-census-20261202"))
BOARD = os.path.join(BASE, "w37_board.txt")
SPREAD = os.path.join(BASE, "independent_q7_machinery", "spread_w37.txt")
REPS = os.path.join(BASE, "independent_q7_machinery", "reps_m3.txt")
OUT = os.path.join(HERE, "check_geometry.json")


def main():
    res = {}
    toks = open(BOARD).read().split()
    n, m = int(toks[0]), int(toks[1])
    vals = [int(t) for t in toks[2:]]
    lines = [vals[i * 8:(i + 1) * 8] for i in range(m)]
    res["board_header"] = [n, m]
    res["lines"] = m
    res["line_sizes_ok"] = all(len(L) == 8 for L in lines)
    res["point_range_ok"] = all(0 <= p < n for L in lines for p in L)

    on_line = [[] for _ in range(n)]
    for li, L in enumerate(lines):
        for p in L:
            on_line[p].append(li)
    res["degree8_ok"] = all(len(v) == 8 for v in on_line)

    # collinear pairs: each unordered pair on exactly one line
    pair_line = {}
    dup = 0
    for li, L in enumerate(lines):
        for a in range(8):
            for b in range(a + 1, 8):
                key = (L[a], L[b]) if L[a] < L[b] else (L[b], L[a])
                if key in pair_line:
                    dup += 1
                else:
                    pair_line[key] = li
    res["collinear_pairs"] = len(pair_line)
    res["collinear_pairs_expected"] = n * 56 // 2
    res["collinear_pair_duplicates"] = dup

    adj = [set() for _ in range(n)]
    for (a, b) in pair_line:
        adj[a].add(b)
        adj[b].add(a)
    lam_bad = mu_bad = 0
    counts = {"lam6": 0, "mu8": 0}
    for a in range(n):
        for b in range(a + 1, n):
            common = len(adj[a] & adj[b])
            if b in adj[a]:
                if common != 6:
                    lam_bad += 1
            else:
                if common != 8:
                    mu_bad += 1
                counts["mu8"] += 1
    res["lambda_bad_pairs"] = lam_bad
    res["mu_bad_pairs"] = mu_bad
    res["nonadjacent_pairs"] = counts["mu8"]
    res["srg"] = (lam_bad == 0 and mu_bad == 0,
                  "%d,56,6,8" % n)

    # spread = partition into 50 lines?
    spread = [int(t) for t in open(SPREAD).read().split()]
    res["spread_lines"] = len(spread)
    res["spread_distinct_lines"] = len(set(spread))
    covered = [0] * n
    for li in spread:
        for p in lines[li]:
            covered[p] += 1
    res["spread_covers_all_points_once"] = all(c == 1 for c in covered)
    res["spread_is_partition"] = (len(set(spread)) == 50 and
                                  all(c == 1 for c in covered))
    sset = set(spread)
    class_of = [None] * n
    for c, li in enumerate(spread):
        for p in lines[li]:
            class_of[p] = c
    nonspread = [li for li in range(m) if li not in sset]
    res["nonspread_lines"] = len(nonspread)
    res["nonspread_distinct_classes_ok"] = all(
        len({class_of[p] for p in lines[li]}) == 8 for li in nonspread)

    # the 86 triple representatives
    reps = [[int(t) for t in ln.split()] for ln in open(REPS) if ln.strip()]
    res["reps"] = len(reps)
    res["reps_are_sorted_distinct_triples"] = all(
        len(r) == 3 and r == sorted(set(r)) for r in reps)
    res["reps_pairwise_distinct"] = len({tuple(r) for r in reps}) == len(reps)
    res["reps_in_range"] = all(0 <= p < n for r in reps for p in r)

    pat = {}
    Ms = {}
    line_of_point = on_line
    for idx, E in enumerate(reps):
        mult = sorted(
            (sum(1 for p in E if class_of[p] == c) for c in range(50)),
            reverse=True)
        key = ",".join(str(x) for x in mult if x)      # "1,1,1" / "2,1" / "3"
        pat[key] = pat.get(key, 0) + 1
        covE = set()
        for e in E:
            for li in line_of_point[e]:
                if li not in sset:
                    covE.add(li)
        Ms[350 - len(covE)] = Ms.get(350 - len(covE), 0) + 1
    res["mulitiplicity_patterns"] = pat
    res["M_distribution"] = {str(k): v for k, v in sorted(Ms.items())}

    # collinearity type of each rep: an orbit invariant (collineations preserve collinearity)
    def n_collinear_pairs(E):
        return sum(1 for a in range(3) for b in range(a + 1, 3)
                   if (E[a], E[b]) in pair_line or (E[b], E[a]) in pair_line)

    ctype = {}
    for E in reps:
        mult = sorted((sum(1 for p in E if class_of[p] == c) for c in range(50)),
                      reverse=True)
        key = ",".join(str(x) for x in mult if x)
        ctype.setdefault(key, {}).setdefault(n_collinear_pairs(E), 0)
        ctype[key][n_collinear_pairs(E)] += 1
    res["collinearity_pairs_histogram"] = {k: dict(sorted(v.items()))
                                           for k, v in sorted(ctype.items())}
    # pattern (3,): all three points lie on one spread line, so all 3 pairs are collinear
    res["pattern_3_all_collinear"] = (list(ctype.get("3", {}).keys()) == [3])
    # pattern (2,1): the two points of the doubled class share a spread line => >= 1 pair
    res["pattern_21_min_one_collinear"] = (min(ctype.get("2,1", {1: 0}).keys() or [0]) >= 1)

    # closed forms for the triple space, split by class multiplicity pattern
    from math import comb
    n_111 = comb(50, 3) * 8 ** 3
    n_12 = 50 * 49 * comb(8, 2) * 8
    n_3 = 50 * comb(8, 3)
    res["triples_by_pattern"] = {"(1,1,1)": n_111, "(1,2)": n_12, "(3,)": n_3}
    res["triples_sum"] = n_111 + n_12 + n_3
    res["C4003"] = comb(400, 3)
    res["triples_partition_identity"] = (n_111 + n_12 + n_3 == comb(400, 3))
    res["reps_pattern_counts"] = pat
    res["pattern_counts_expected"] = {"1,1,1": 65, "2,1": 16, "3": 5}
    res["pattern_counts_match"] = (pat == {"1,1,1": 65, "2,1": 16, "3": 5})
    res["orbit_sizes_needed"] = {
        "(1,1,1)": n_111 / pat.get("1,1,1", 1),
        "(1,2)": n_12 / pat.get("1,2", 1),
        "(3,)": n_3 / pat.get("3", 1),
        "all": comb(400, 3) / len(reps),
    }
    json.dump(res, open(OUT, "w"), indent=1)
    for k, v in res.items():
        print("%-42s %s" % (k, v))
    print("wrote", OUT)


if __name__ == "__main__":
    main()
