"""Independent verifier for the small-trades-round7 report claims.

Recomputes the geometry facts from scratch (quotient.geometry line ordering),
checks the root-supplied a24/a28 trades, checks the a24 bipartite graph, and
checks the arithmetic in the partial-spread lower-bound proof.
"""
from __future__ import annotations

import json
import sys
from collections import Counter, deque
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import geom  # noqa: E402


def main():
    _, lines, through, nm = geom.geometry()
    assert len(lines) == 400 and all(len(t) == 8 for t in through)
    # (1) exhaustive pair/triple transversal counts
    skew = [[i != j and not ((nm[i] >> j) & 1) for j in range(400)] for i in range(400)]
    pair_hist = Counter()
    tri_hist = Counter()
    for i in range(400):
        Ni = nm[i]
        for j in range(i + 1, 400):
            if not skew[i][j]:
                continue
            C = Ni & nm[j]
            pair_hist[C.bit_count()] += 1
            for k in range(j + 1, 400):
                if skew[i][k] and skew[j][k]:
                    tri_hist[(C & nm[k]).bit_count()] += 1
    assert dict(pair_hist) == {8: 68600}, pair_hist
    assert dict(tri_hist) == {0: 2881200, 2: 3841600}, tri_hist
    # (2) arithmetic of a>=15 for partial-spread trades
    for a in range(1, 15):
        assert 56 * a > 2 * (a * (a - 1) * (a - 2) // 6), a
    assert 56 * 15 <= 2 * (15 * 14 * 13 // 6)
    # (3) root a24 trade: exact, partial spreads, connected 8-regular G
    p24 = ROOT / "research/experiments/w37-trades25-20261226/output/a24_normalized_hint.json"
    d = json.load(open(p24))
    A, R = d["A"], d["R"]
    v24 = geom.verify_trade(A, R, a=24)
    assert v24["ok"] and v24["partial_spread_A"] and v24["partial_spread_R"]
    assert v24["load_hist"] == {"0": 208, "1": 192}
    incA = geom.loads_of(A)
    adjA = {l: set() for l in A}
    adjR = {l: set() for l in R}
    for p in range(400):
        if incA[p]:
            al = [l for l in A if l in through[p]]
            rl = [l for l in R if l in through[p]]
            assert len(al) == len(rl) == 1
            adjA[al[0]].add(rl[0])
            adjR[rl[0]].add(al[0])
    assert all(len(x) == 8 for x in adjA.values()) and all(len(x) == 8 for x in adjR.values())
    seenA, seenR = set(), set()
    comps = []
    for l in A:
        if l in seenA:
            continue
        q = deque([("A", l)])
        seenA.add(l)
        ca, cr = [], []
        while q:
            s, x = q.popleft()
            if s == "A":
                ca.append(x)
                for y in adjA[x]:
                    if y not in seenR:
                        seenR.add(y)
                        q.append(("R", y))
            else:
                cr.append(x)
                for y in adjR[x]:
                    if y not in seenA:
                        seenA.add(y)
                        q.append(("A", y))
        comps.append((len(ca), len(cr)))
    assert comps == [(24, 24)], comps
    # (4) root a28 counterexample to "every trade is a partial spread"
    p28 = ROOT / "research/experiments/w37-trades25-20261226/output/a28_trade.json"
    d28 = json.load(open(p28))
    v28 = geom.verify_trade(d28["A"], d28["R"], a=28)
    assert v28["ok"] and not v28["partial_spread_A"] and not v28["partial_spread_R"]
    assert v28["load_hist"] == {"0": 192, "1": 192, "2": 16}
    # (5) status records: exactly the two nonempty general CP-SAT runs, both UNKNOWN
    recs = [json.loads(x) for x in open(HERE / "runs_free_general.jsonl") if x.strip()]
    assert [(r["a"], r["status"], r["mode"]) for r in recs] == [(8, "UNKNOWN", "free"), (23, "UNKNOWN", "free")]
    assert [r["tag"] for r in recs] == ["general_a8_smoke", "free_general_a23_a24hint"]
    print("ALL VERIFIER CLAIMS OK")
    print("pair_hist", dict(pair_hist), "tri_hist", dict(tri_hist))
    print("a24", v24["load_hist"], "G", comps, "a28", v28["load_hist"])


if __name__ == "__main__":
    main()
