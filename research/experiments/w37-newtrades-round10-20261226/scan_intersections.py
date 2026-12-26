"""Round10 task-42 stage A: exact pairwise line-set intersection sizes.
new1670 vs known27480 (45,891,600 ordered cross pairs) and
new1670 vs new1670 (1,393,? unordered distinct pairs).
Stores full histograms and all pairs with intersection >=150 for later
trade decomposition / constant-load inspection. Read-only tracked inputs.
"""
from __future__ import annotations
import gzip, json, time, sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
THRESH = 150
HIST_COLLECT_LOW = 0


def load(path):
    out = []
    with gzip.open(path, "rt") as f:
        for line in f:
            s = line.strip()
            if s:
                out.append(int(s, 16))
    return out


def main():
    t0 = time.time()
    known = load(HERE / "known27480_masks.txt.gz")
    new = load(HERE / "new1670_masks.txt.gz")
    print("loaded", len(known), len(new), "wall", round(time.time() - t0, 2), flush=True)
    assert len(known) == 27480 and len(new) == 1670
    NN = len(new)
    NK = len(known)
    h_nn = [0] * 201
    h_nk = [0] * 201
    high_nn = []
    high_nk = []
    gt176_nn = []
    gt176_nk = []
    # new-new unordered distinct i<j
    for i in range(NN):
        mi = new[i]
        for j in range(i + 1, NN):
            s = (mi & new[j]).bit_count()
            h_nn[s] += 1
            if s >= THRESH:
                high_nn.append((i, j, s))
            if s > 176:
                gt176_nn.append((i, j, s))
        if (i + 1) % 200 == 0:
            print("nn progress", i + 1, "wall", round(time.time() - t0, 2), flush=True)
    print("nn done wall", round(time.time() - t0, 2), "high_nn", len(high_nn), flush=True)
    # new-known ordered cross pairs (inline collection of all s>=THRESH)
    for i in range(NN):
        mi = new[i]
        h = h_nk
        a_high = high_nk
        a_gt = gt176_nk
        ks = known
        for j, k in enumerate(ks):
            s = (mi & k).bit_count()
            h[s] += 1
            if s >= THRESH:
                a_high.append((i, j, s))
            if s > 176:
                a_gt.append((i, j, s))
        if (i + 1) % 100 == 0:
            print("nk progress", i + 1, "wall", round(time.time() - t0, 2), flush=True)
    print("scan wall", round(time.time() - t0, 2), flush=True)
    out = {
        "threshold": THRESH,
        "new_new_pairs": NN * (NN - 1) // 2,
        "new_known_pairs": NN * NK,
        "hist_new_new": {str(i): c for i, c in enumerate(h_nn) if c},
        "hist_new_known": {str(i): c for i, c in enumerate(h_nk) if c},
        "high_count_new_new": len(high_nn),
        "high_count_new_known": len(high_nk),
        "gt176_count_new_new": len(gt176_nn),
        "gt176_count_new_known": len(gt176_nk),
        "seconds": round(time.time() - t0, 2),
    }
    json.dump(out, open(HERE / "hist_scan.json", "w"), indent=1)
    # records: include i,j,s,xor mask hex; xors needed for component decomposition
    with gzip.open(HERE / "high_pairs_nn.jsonl.gz", "wt") as f:
        for i, j, s in high_nn:
            f.write(json.dumps([i, j, s, f"{new[i] ^ new[j]:x}"]) + "\n")
    with gzip.open(HERE / "high_pairs_nk.jsonl.gz", "wt") as f:
        for i, j, s in high_nk:
            f.write(json.dumps([i, j, s, f"{new[i] ^ known[j]:x}"]) + "\n")
    notice = {"gt176_new_new": [(i, j, s, f"{new[i] ^ new[j]:x}") for i, j, s in gt176_nn],
              "gt176_new_known": [(i, j, s, f"{new[i] ^ known[j]:x}") for i, j, s in gt176_nk]}
    json.dump(notice, open(HERE / "gt176_pairs.json", "w"), indent=1)
    print("nn total", sum(h_nn), "nk total", sum(h_nk), flush=True)
    print("max nn", max(i for i, c in enumerate(h_nn) if c), "max nk", max(i for i, c in enumerate(h_nk) if c), flush=True)
    for s in range(199, -1, -1):
        if h_nn[s] or h_nk[s]:
            print("s", s, "nn", h_nn[s], "nk", h_nk[s], flush=True)
    print("gt176 nn", len(gt176_nn), "nk", len(gt176_nk), "wall", round(time.time() - t0, 2), flush=True)


if __name__ == "__main__":
    main()
