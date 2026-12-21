#!/usr/bin/env python3
"""Construct explicit 4-ovoids of W(3,7) from the verified 2-ovoid partition.

Independent: reads the raw board file itself (400 points / 400 lines),
re-verifies every 2-ovoid, then verifies every union line-by-line.
Writes four_ovoids.json + verification.txt.
No assumptions from the sibling runs' summaries.
"""
import json
import os
import sys
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
BOARD = os.path.join(REPO, "research", "experiments",
                     "tau-q7-and-w35-census-20261202", "w37_board.txt")
PART = os.path.join(REPO, "research", "experiments", "w37-k53-20261202",
                    "independent_m3_partitions", "partition_2ovoids.txt")
SPREAD = os.path.join(REPO, "research", "experiments", "w37-k53-20261202",
                      "independent_dfs", "spread_w37.txt")

Q = 7
K = Q + 1  # 8


def load_board(path):
    with open(path) as f:
        toks = [ln.split() for ln in f if ln.strip()]
    assert toks[0] == [str(400), str(400)], toks[0]
    lines = [tuple(int(x) for x in t) for t in toks[1:]]
    assert len(lines) == 400, len(lines)
    assert all(len(L) == 8 for L in lines)
    return lines


def load_partition(path):
    names, sets = [], []
    with open(path) as f:
        for ln in f:
            ln = ln.strip()
            if not ln:
                continue
            if ln.startswith("#"):
                names.append(ln.lstrip("# ").split()[0])
            else:
                sets.append(sorted(int(x) for x in ln.split()))
    return names, sets


def load_spread(path):
    idx = []
    with open(path) as f:
        for ln in f:
            ln = ln.strip()
            if not ln or ln.startswith("#"):
                continue
            for x in ln.replace(",", " ").split():
                idx.append(int(x))
    return idx


def hist(S, lines):
    h = {}
    for L in lines:
        c = sum(1 for p in L if p in S)
        h[c] = h.get(c, 0) + 1
    return dict(sorted(h.items()))


def main():
    out = []
    def say(s=""):
        print(s)
        out.append(s)

    lines = load_board(BOARD)
    pts_on_line = {}
    for i, L in enumerate(lines):
        for p in L:
            pts_on_line.setdefault(p, []).append(i)
    line_on_pt = {}
    for i, L in enumerate(lines):
        for p in L:
            line_on_pt.setdefault(p, set()).add(i)
    say("[board] 400 lines of 8 points; 400 point labels %d..%d"
        % (min(pts_on_line), max(pts_on_line)))
    say("[board] every point on exactly 8 lines: %s"
        % (set(len(v) for v in line_on_pt.values()) == {8}))
    say("[board] points covered: %d" % len(line_on_pt))

    # pair-of-points on at most one line (GQ axiom: any two lines meet in <=1 pt)
    pair_cnt = {}
    for L in lines:
        for a, b in combinations(sorted(L), 2):
            pair_cnt[(a, b)] = pair_cnt.get((a, b), 0) + 1
    say("[board] distinct collinear pairs: %d ; max lines through a pair: %d"
        % (len(pair_cnt), max(pair_cnt.values())))

    # line intersections
    maxint = 0
    for i in range(400):
        Si = set(lines[i])
        for j in range(i + 1, 400):
            c = len(Si & set(lines[j]))
            if c > maxint:
                maxint = c
    say("[board] max intersection of two distinct lines: %d (generalized quadrangle: 1)" % maxint)

    names, sets = load_partition(PART)
    say()
    say("[partition] %d blocks %s, sizes %s" % (len(names), names, [len(s) for s in sets]))
    allp = [p for s in sets for p in s]
    say("[partition] disjoint + covers all 400 points: %s (%d/%d)"
        % (len(allp) == len(set(allp)) == 400, len(set(allp)), len(allp)))
    assert len(allp) == len(set(allp)) == 400

    for n, s in zip(names, sets):
        h = hist(set(s), lines)
        say("[2-ovoid] %s  |S|=%d  histogram=%s  -> is 2-ovoid: %s"
            % (n, len(s), h, h == {2: 400}))
        assert h == {2: 400}, (n, h)

    # unions of disjoint pairs
    say()
    say("[construction] union of two disjoint 2-ovoids P_i,P_j: for every line L,")
    say("               |(Pi u Pj) ^ L| = |Pi ^ L| + |Pj ^ L| - |Pi ^ Pj ^ L| = 2+2-0 = 4,")
    say("               because Pi and Pj are disjoint point sets. Hence a 4-ovoid.")
    say()
    results = {}
    ok = 0
    for i, j in combinations(range(len(sets)), 2):
        S = sorted(set(sets[i]) | set(sets[j]))
        key = "%s+%s" % (names[i], names[j])
        h = hist(set(S), lines)
        good = (len(S) == 200 and h == {4: 400})
        ok += good
        results[key] = {"pair": [names[i], names[j]], "size": len(S),
                        "histogram": h, "is_4_ovoid": good, "points": S}
        say("[4-ovoid] %-9s |S|=%3d  histogram=%s  verified=%s"
            % (key, len(S), h, good))
    say()
    say("[construction] %d/6 unions are 4-ovoids" % ok)
    assert ok == 6

    # complements: S^c meets each line in 8-4 = 4 -> also a 4-ovoid
    say()
    say("[complement] complement of a 4-ovoid is a 4-ovoid (8-4=4). Pairs collapse:")
    for i, j in combinations(range(len(sets)), 2):
        key = "%s+%s" % (names[i], names[j])
        S = set(results[key]["points"])
        comp = sorted(set(range(400)) - S)
        h = hist(set(comp), lines)
        say("   complement of %-9s = %s : histogram=%s"
            % (key, "+".join(names[k] for k in range(len(sets)) if k not in (i, j)), h))
        assert h == {4: 400}
    say("   -> the 6 unions form 3 complementary (antipodal) pairs; 6 distinct 4-ovoids.")

    # distinctness of the 6 sets
    tuples = {k: tuple(v["points"]) for k, v in results.items()}
    say("[distinct] distinct point sets among the 6: %d" % len(set(tuples.values())))
    assert len(set(tuples.values())) == 6

    # spread cross-check: every 4-ovoid meets every spread line in exactly 4
    if os.path.exists(SPREAD):
        sp = load_spread(SPREAD)
        say()
        say("[spread] %s: %d line indices, distinct=%s" % (
            os.path.basename(SPREAD), len(sp), len(set(sp)) == len(sp)))
        if len(set(sp)) == 50:
            disj = all(not (set(lines[sp[a]]) & set(lines[sp[b]]))
                       for a in range(50) for b in range(a + 1, 50))
            cover = set()
            for t in sp:
                cover |= set(lines[t])
            say("[spread] pairwise disjoint: %s ; covers %d points" % (disj, len(cover)))
            for key, v in results.items():
                S = set(v["points"])
                counts = [len(S & set(lines[t])) for t in sp]
                say("[spread] %-9s |S ^ L| over the 50 spread lines = %s"
                    % (key, sorted(set(counts))))
                assert set(counts) == {4}

    write_json(results, names)
    with open(os.path.join(HERE, "verification.txt"), "w") as f:
        f.write("\n".join(out) + "\n")
    say()
    say("wrote four_ovoids.json and verification.txt")


def write_json(results, names):
    doc = {
        "target": "W(3,7): 400 points, 400 lines, 8 points/line, 8 lines/point",
        "claim": "explicit 4-ovoids: 200-point sets meeting every line in exactly 4 points",
        "construction": "S = P_i u P_j for two disjoint 2-ovoids of a partition of the point set into four 2-ovoids",
        "board_file": "research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt",
        "board_format": "first line '400 400'; then 400 lines, each 8 point indices (0-based)",
        "source_2ovoids": "research/experiments/w37-k53-20261202/independent_m3_partitions/partition_2ovoids.txt",
        "point_labels": "0..399, exactly the board's labels",
        "count": len(results),
        "verification": "each set: histogram of |S cap L| over all 400 board lines == {4: 400}",
        "ovoids": {k: {"members": v["pair"], "size": v["size"],
                       "histogram": {str(a): b for a, b in v["histogram"].items()},
                       "points": v["points"]} for k, v in results.items()},
    }
    with open(os.path.join(HERE, "four_ovoids.json"), "w") as f:
        json.dump(doc, f, indent=1)
        f.write("\n")


if __name__ == "__main__":
    sys.exit(main())
