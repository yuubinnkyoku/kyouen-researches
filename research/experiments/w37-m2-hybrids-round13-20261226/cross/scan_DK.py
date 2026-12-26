"""Exhaustive D(186) x K(known1428) component-count scan (multiprocessing)."""
from __future__ import annotations
import json, os, sys, time
from collections import Counter
from multiprocessing import Pool
from lib_hybrids import *

_G = {}


def init():
    lines, pt_lines, recs, masks186, known, y0 = load_population()
    _G["lines"] = lines
    _G["pt_lines"] = pt_lines
    _G["m186"] = masks186
    _G["known"] = known
    _G["recs"] = recs


def work(i):
    D = _G["m186"][i]
    known = _G["known"]
    pt = _G["pt_lines"]
    ks = []
    multi = []
    for j, K in enumerate(known):
        P = D & ~K
        N = K & ~D
        k = components_fast(P, N, pt)
        ks.append(k)
        if k > 1:
            multi.append((i, j, (D & K).bit_count(), k))
    return i, ks, multi


def main():
    t0 = time.time()
    nproc = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    hist = Counter()
    multi = []
    ks_rows = [None] * 186
    with Pool(nproc, initializer=init) as pool:
        for n, (i, ks, m) in enumerate(pool.imap_unordered(work, range(186))):
            ks_rows[i] = ks
            for k in ks:
                hist[k] += 1
            multi.extend(m)
            if (n + 1) % 20 == 0:
                print(f"done {n+1}/186 elapsed {time.time()-t0:.1f}s hist {dict(sorted(hist.items()))}", flush=True)
    hist = dict(sorted(hist.items()))
    print("FINAL k histogram:", hist, "total pairs", sum(hist.values()), "elapsed", round(time.time() - t0, 1))
    multi.sort()
    print("multi-component pairs:", len(multi))
    for r in multi[:100]:
        print(" ", r)
    out = dict(nproc=nproc, elapsed_s=round(time.time() - t0, 1),
               k_hist={str(k): v for k, v in hist.items()},
               total_pairs=sum(hist.values()), multi=multi, ks_rows=ks_rows)
    (HERE / "components_DK.json").write_text(json.dumps(out) + "\n")


if __name__ == "__main__":
    main()
