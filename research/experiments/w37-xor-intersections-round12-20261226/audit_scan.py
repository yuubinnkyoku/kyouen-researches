"""Independent pure-Python audit of the C high-overlap scan on selected pools.

Re-reads the tracked gzip pools directly (not masks.bin), recomputes pairwise
intersection sizes with Python int.bit_count(), and checks:
  * full intersection-size histograms for r11new self pairs (all sizes)
  * s=150 and s>=150 counts for several raw-pool pairs, including all
    r11new-vs-older-family pairs and key gen2/r9new pairs.
Compares against output/raw_audit_expected.json computed from scanner outputs.
Writes output/scan_audit.json only.
"""
from __future__ import annotations
import gzip, json, time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
R = ROOT / "research/experiments"
OUT = HERE / "output"
PATHS = {
    "known": "w37-newtrades-round10-20261226/known27480_masks.txt.gz",
    "r9new": "w37-automorphic-switch-round9-20261226/output/new_covers_all1670_masks.txt.gz",
    "gen2": "w37-switch-closure-round10-20261226/output/gen2_unique_masks_all.txt.gz",
    "r11new": "w37-trade-apply-gen2-round11-20261226/output/outside_masks.txt.gz",
}


def load(k):
    out = []
    with gzip.open(R / PATHS[k], "rt") as f:
        for line in f:
            s = line.strip()
            if s:
                out.append(int(s, 16))
    assert len(out) == len(set(out)), k
    return out


def scan_same(A):
    h = Counter()
    s150 = 0
    for i, a in enumerate(A):
        for b in A[i + 1:]:
            s = (a & b).bit_count()
            h[s] += 1
            if s == 150:
                s150 += 1
    return dict(h), s150


def scan_cross(A, B):
    h = Counter()
    for a in A:
        for b in B:
            h[(a & b).bit_count()] += 1
    return dict(h)


def main():
    t0 = time.time()
    pools = {k: load(k) for k in PATHS}
    print({k: len(v) for k, v in pools.items()}, flush=True)
    cand = json.load(open(OUT / "candidate_results.json"))
    raw150 = cand["s150_raw_pool_pair_counts"]
    rawany = cand["sge150_raw_pool_pair_counts"]
    res = {"checks": []}

    def check(name, got, exp):
        ok = got == exp
        res["checks"].append({"check": name, "got": got, "expected": exp, "ok": ok})
        print(("OK  " if ok else "FAIL"), name, got, "expected", exp, flush=True)

    # r11new self: full histogram available from pure Python.
    h, s150 = scan_same(pools["r11new"])
    res["r11new_self_full_hist"] = {str(k): v for k, v in sorted(h.items())}
    check("r11new_self_pairs_total", sum(h.values()), 236 * 235 // 2)
    check("r11new_self_hist_sge150_total", sum(v for k, v in h.items() if k >= 150), rawany.get("r11new x r11new", 0))
    check("r11new_self_s150", s150, raw150.get("r11new x r11new", 0))
    check("r11new_self_max_s", max(h), 176)
    print(f"r11new self full hist done {time.time()-t0:.1f}s", flush=True)

    # r11new vs older disjoint families.
    for other in ("r9new", "gen2", "known"):
        t1 = time.time()
        h = scan_cross(pools["r11new"], pools[other])
        res[f"r11new_x_{other}_full_hist"] = {str(k): v for k, v in sorted(h.items())}
        key = " x ".join(sorted(("r11new", other)))
        check(f"r11new_x_{other}_pairs_total", sum(h.values()), 236 * len(pools[other]))
        check(f"r11new_x_{other}_sge150", sum(v for k, v in h.items() if k >= 150), rawany.get(key, 0))
        check(f"r11new_x_{other}_s150", h.get(150, 0), raw150.get(key, 0))
        check(f"r11new_x_{other}_max_s", max(h), 176)
        print(f"  done in {time.time()-t1:.1f}s", flush=True)

    # r9new self and cross with gen2 (no overlap between these pools).
    h, s150 = scan_same(pools["r9new"])
    check("r9new_self_pairs_total", sum(h.values()), 1670 * 1669 // 2)
    check("r9new_self_sge150", sum(v for k, v in h.items() if k >= 150), rawany.get("r9new x r9new", 0))
    check("r9new_self_s150", s150, raw150.get("r9new x r9new", 0))
    res["r9new_self_full_hist"] = {str(k): v for k, v in sorted(h.items())}
    t1 = time.time()
    h = scan_cross(pools["r9new"], pools["gen2"])
    res["r9new_x_gen2_full_hist"] = {str(k): v for k, v in sorted(h.items())}
    key = "gen2 x r9new"
    check("r9new_x_gen2_pairs_total", sum(h.values()), 1670 * 11524)
    check("r9new_x_gen2_sge150", sum(v for k, v in h.items() if k >= 150), rawany.get(key, 0))
    check("r9new_x_gen2_s150", h.get(150, 0), raw150.get(key, 0))
    check("r9new_x_gen2_max_s", max(h), 176)
    print(f"  r9new-gen2 done in {time.time()-t1:.1f}s", flush=True)
    res["elapsed_s"] = round(time.time() - t0, 2)
    json.dump(res, open(OUT / "scan_audit.json", "w"), indent=1)
    print("ALL OK" if all(c["ok"] for c in res["checks"]) else "SOME FAILED", f"elapsed {res['elapsed_s']}s")


if __name__ == "__main__":
    main()
