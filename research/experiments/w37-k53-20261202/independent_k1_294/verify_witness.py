"""Verify a maximum-independent-set certificate for H, three independent ways.

Usage:
  python verify_witness.py w252_quick.txt            # clique of G252q7 = indep. set of H''
  python verify_witness.py w294.txt --g294           # clique of G294q7 = indep. set of H'
  python verify_witness.py wH32.txt --H              # 32 points of H (chart)

Chain used:  indep. set I of H''  ->  I + {v1} in H'  ->  + {P} in H  ->  + {p0}.
Checks
 1. graph level: the H-points are pairwise non-adjacent in H (edge list Hq7.txt);
 2. coordinates: rebuild W(3,7) from F_7^4 and check B(x,y) != 0 for all pairs
    of the full witness including p0;
 3. board file: every one of the 400 lines contains at most one witness point.
"""
from __future__ import annotations

import itertools
import json
import sys

BOARD = "../../tau-q7-and-w35-census-20261202/w37_board.txt"
Q = 7


def canon(v, q):
    for x in v:
        if x % q:
            inv = pow(int(x), -1, q)
            return tuple((inv * y) % q for y in v)
    raise ValueError("zero vector")


def bform(x, y, q):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q


def load_graph(path):
    with open(path, encoding="utf-8") as f:
        n, m = map(int, f.readline().split())
        ed = [tuple(int(x) for x in ln.split()) for ln in f if ln.strip()]
    assert len(ed) == m, (len(ed), m)
    return n, ed


def main():
    args = sys.argv[1:]
    path = args[0]
    mode = args[1] if len(args) > 1 else "--g252"
    raw = [ln.strip() for ln in open(path, encoding="utf-8") if ln.strip()]
    labels = [int(x) for x in raw[1:]]
    assert int(raw[0]) == len(labels), (raw[0], len(labels))
    chart = json.load(open("chart_q7.json", encoding="utf-8"))
    Hrecs = chart["H"]
    report = {"input": path, "mode": mode, "input_clique_size": len(labels)}

    if mode == "--H":
        setH = list(labels)
    elif mode == "--g294":
        setH = [chart["G294"][v]["H"] for v in labels]
    else:                                        # --g252
        setH = [chart["G252"][v]["H"] for v in labels]
        v1 = chart["v1"]["H"]
        assert v1 not in setH
        setH.append(v1)
        report["added_stabilised_point_v1"] = v1
    # every independent set of H that we build lives in H' = H - N[P]; add P
    P = Hrecs.index(next(r for r in Hrecs if r["t"] == 0 and r["u"] == [0, 0]))
    if P not in setH:
        setH.append(P)
        report["added_chart_point_P"] = {"H": P, "board": Hrecs[P]["board"],
                                         "t": 0, "u": [0, 0]}

    # --- 1. graph level ------------------------------------------------------
    nH, eH = load_graph("Hq7.txt")
    assert nH == 343
    hs = set(setH)
    assert len(hs) == len(setH), "duplicate H vertices"
    report["H_independent_set_size"] = len(hs)
    report["H_edges_inside"] = sum(1 for a, b in eH if a in hs and b in hs)

    # --- 2. coordinates ------------------------------------------------------
    allpts = sorted({canon(v, Q) for v in itertools.product(range(Q), repeat=4) if any(v)})
    assert len(allpts) == 400
    boards = [Hrecs[h]["board"] for h in sorted(hs)]
    witness = sorted(set(boards) | {0})           # 0 = board point p0
    report["witness_size"] = len(witness)
    vecs = [allpts[b] for b in witness]
    p0 = allpts[0]
    assert p0 == (0, 0, 0, 1)
    pairs = bad = 0
    for i in range(len(vecs)):
        for j in range(i + 1, len(vecs)):
            pairs += 1
            if bform(vecs[i], vecs[j], Q) == 0:
                bad += 1
    report["coordinate_pairs"] = pairs
    report["coordinate_collinear_pairs"] = bad

    # --- 3. board file -------------------------------------------------------
    lines = open(BOARD, encoding="utf-8").read().split("\n")
    assert lines[0].split() == ["400", "400"]
    blines = [sorted(int(x) for x in ln.split()) for ln in lines[1:] if ln.strip()]
    assert len(blines) == 400
    hist = {}
    badlines = 0
    for L in blines:
        c = len(set(L) & set(witness))
        hist[c] = hist.get(c, 0) + 1
        if c > 1:
            badlines += 1
    lt = {}
    for i, L in enumerate(blines):
        for p in L:
            lt.setdefault(p, set()).add(i)
    clash = 0
    for a in range(len(witness)):
        for b in range(a + 1, len(witness)):
            if lt[witness[a]] & lt[witness[b]]:
                clash += 1
    report["board_lines"] = len(blines)
    report["line_hit_histogram"] = hist
    report["board_lines_with_2plus"] = badlines
    report["board_line_clashes"] = clash
    report["witness_board_points"] = witness
    report["verdict"] = ("partial ovoid of W(3,7) of size %d, verified" % len(witness)
                         if (badlines == 0 and clash == 0 and bad == 0 and
                             report["H_edges_inside"] == 0)
                         else "FAILED")
    print(json.dumps(report, indent=1))
    with open("witness_verify.json", "w", encoding="utf-8") as f:
        json.dump(report, f, indent=1)


if __name__ == "__main__":
    main()
