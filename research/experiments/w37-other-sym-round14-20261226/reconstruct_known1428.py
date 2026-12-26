"""Reconstruct tracked B_pseudo-invariant 2-cover family (1428 logged solutions) in our scratch.

Self-contained copy of tracked w37-near-split-round10-20261226/pseudo1428_reconstruct.py logic
(output goes to THIS scratch dir; tracked input pseudo_full_240.log is read-only).
"""
from __future__ import annotations
import json, sys, time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
import wplane  # noqa: E402
sys.path.insert(0, str(ROOT / "research/experiments/w37-quotient-exact-20261206"))
import quotient as Q  # noqa: E402

PSEUDO = [0, 0, 6, 0, 0, 0, 0, 6, 1, 0, 0, 0, 0, 1, 0, 0]
OLD = ROOT / "research/experiments/w37-disjoint-2cover-trivial-stabilizer-20261226/output/pseudo_full_240.log"

def profile(lines, adj, S):
    S = sorted(S)
    maskS = sum(1 << u for u in S)
    h_non = Counter()
    for i, u in enumerate(S):
        nu = adj[u]
        for v in S[i + 1:]:
            if not ((nu >> v) & 1):
                h_non[(nu & adj[v] & maskS).bit_count()] += 1
    return {int(k): int(v) for k, v in sorted(h_non.items()) if v}

def main():
    t0 = time.time()
    g = wplane.build(7)
    wsets = [tuple(sorted(L)) for L in g["iso_lines"]]
    lines = wsets
    pt_lines = g["lines_through"]
    adj = [0] * 400
    for li, L in enumerate(lines):
        m = 0
        for p in L:
            for k in pt_lines[p]:
                m |= 1 << k
        adj[li] = m & ~(1 << li)
    y0 = json.loads((ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json").read_text())
    Y0mask = sum(1 << li for li in y0["solution"])
    text = OLD.read_text(errors="replace")
    bits = [line.split(None, 1)[1].strip() for line in text.splitlines() if line.strip().startswith("sol ")]
    mod, info, (pts, qlines, variables, side) = Q.model_for("B_pseudo", PSEUDO, q=7, m=2, verbose=False, side="lines")
    assert side == "lines" and info["order"] == 4
    print("model lines", len(qlines), "variables", len(variables), "solutions", len(bits), "elapsed", round(time.time() - t0, 2), flush=True)
    windex = {s: i for i, s in enumerate(wsets)}
    assert set(tuple(sorted(L)) for L in qlines) == set(wsets)
    lmap = [windex[tuple(sorted(L))] for L in qlines]
    KNOWN_PROFILES = {
        "H_A": {0: 2356, 1: 1664, 2: 456, 3: 72, 4: 2},
        "H_B": {0: 2296, 1: 1744, 2: 476, 3: 32, 4: 2},
        "Y0_type": {0: 2422, 1: 1592, 2: 416, 3: 104, 4: 16},
    }
    masks = []
    prof_labels = Counter()
    ov_hist = Counter()
    all_ok = True
    for idx, b in enumerate(bits):
        assert len(b) == len(variables)
        chosen = [k for k, c in enumerate(b) if c == "1"]
        S = sorted(lmap[li] for k in chosen for li in variables[k])
        ld = Counter()
        for l in S:
            for p in lines[l]:
                ld[p] += 1
        ok = len(S) == 100 and len(set(S)) == 100 and all(ld[p] == 2 for p in range(400))
        if not ok:
            all_ok = False
            print("BAD", idx)
            continue
        m = sum(1 << l for l in S)
        masks.append(m)
        pr = profile(lines, adj, S)
        lab = "NEW"
        for name, prof in KNOWN_PROFILES.items():
            if pr == prof:
                lab = name
        prof_labels[lab] += 1
        ov_hist[(m & Y0mask).bit_count()] += 1
    uniq = sorted(set(masks))
    print("n", len(masks), "unique", len(uniq), "all_ok", all_ok, "labels", dict(prof_labels),
          "ov", dict(sorted(ov_hist.items())), "elapsed", round(time.time() - t0, 2), flush=True)
    out = HERE / "known1428_masks.json"
    out.write_text(json.dumps(dict(source=str(OLD.relative_to(ROOT)), n=len(masks), unique=len(uniq),
                                   all_verified=all_ok, profile_label_counts=dict(prof_labels),
                                   overlapY0_hist={str(k): v for k, v in sorted(ov_hist.items())},
                                   mask_hex=[format(m, "0100x") for m in uniq])) + "\n")
    print("wrote", out, out.stat().st_size, "elapsed", round(time.time() - t0, 2), flush=True)

if __name__ == "__main__":
    main()
