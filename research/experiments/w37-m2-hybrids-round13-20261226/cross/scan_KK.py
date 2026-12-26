"""Exhaustive pairwise component scan within known1428 and Y0-vs-known1428."""
from __future__ import annotations
import json, sys, time
from collections import Counter
from multiprocessing import Pool
from lib_hybrids import *

_G = {}


def init():
    lines, pt_lines, recs, masks186, known, y0 = load_population()
    _G["pt_lines"] = pt_lines
    _G["known"] = known
    _G["y0"] = y0


def work(i):
    Ki = _G["known"][i]
    known = _G["known"]
    pt = _G["pt_lines"]
    ks = []
    multi = []
    for j in range(i + 1, len(known)):
        Kj = known[j]
        k = components_fast(Ki & ~Kj, Kj & ~Ki, pt)
        ks.append(k)
        if k > 1:
            multi.append((i, j, (Ki & Kj).bit_count(), k))
    return i, ks, multi


def work_y0(i):
    y0 = _G["y0"]
    K = _G["known"][i]
    k = components_fast(y0 & ~K, K & ~y0, _G["pt_lines"])
    return i, k, (y0 & K).bit_count()


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "KK"
    nproc = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    t0 = time.time()
    if mode == "YK":
        with Pool(nproc, initializer=init) as pool:
            rows = list(pool.imap_unordered(work_y0, range(1428)))
        rows.sort()
        hist = Counter(r[1] for r in rows)
        print("Y0 x known1428 k histogram:", dict(sorted(hist.items())), "elapsed", round(time.time() - t0, 1))
        multi = [r for r in rows if r[1] > 1]
        print("multi:", multi[:50])
        (HERE / "components_Y0K.json").write_text(json.dumps(dict(
            k_hist={str(k): v for k, v in sorted(hist.items())}, rows=rows,
            elapsed_s=round(time.time() - t0, 1))) + "\n")
    else:
        hist = Counter()
        multi = []
        ks_rows = [None] * 1428
        with Pool(nproc, initializer=init) as pool:
            for n, (i, ks, m) in enumerate(pool.imap_unordered(work, range(1427))):
                ks_rows[i] = ks
                for k in ks:
                    hist[k] += 1
                multi.extend(m)
                if (n + 1) % 100 == 0:
                    print(f"done {n+1}/1427 elapsed {time.time()-t0:.1f}s hist {dict(sorted(hist.items()))}", flush=True)
        hist = dict(sorted(hist.items()))
        multi.sort()
        print("KK FINAL k histogram:", hist, "total pairs", sum(hist.values()), "elapsed", round(time.time() - t0, 1))
        print("multi-component pairs:", len(multi))
        for r in multi[:100]:
            print(" ", r)
        (HERE / "components_KK.json").write_text(json.dumps(dict(
            nproc=nproc, elapsed_s=round(time.time() - t0, 1),
            k_hist={str(k): v for k, v in hist.items()}, total_pairs=sum(hist.values()),
            multi=multi, ks_rows=ks_rows)) + "\n")


if __name__ == "__main__":
    main()
