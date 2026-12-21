#!/usr/bin/env python3
"""W62 sequential driver: run the same work()/summarize() as w62_k1_scan.py
one prime at a time (avoids the 4-way pool loading all big edge lists at once
on a 2 GB box) and merge into the shared output JSON, resumable per prime.

Usage: w62_run.py <comma-primes>
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from w62_k1_scan import BUDGET, KMAX, summarize, work  # noqa: E402

OUT = HERE.parent / "cross-prime-k-window-20261118/output/w62_k1_scan.json"


def main() -> int:
    primes = [int(x) for x in sys.argv[1].split(",")]
    out = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}
    for p in primes:
        if str(p) in out:
            print(f"p={p} already present, skip", flush=True)
            continue
        t0 = time.time()
        _, rows, wall = work(p)
        s = summarize(rows)
        out[str(p)] = dict(s, p=p, sqrt_p=round(p ** 0.5, 4),
                           K1_contig_over_sqrt=(round(s["K1_contig"] / p ** 0.5, 4)
                                                if s["K1_contig"] else None),
                           scan_wall_seconds=wall, budget=BUDGET,
                           kmax=KMAX, rows=rows)
        print(f"p={p} K1_max={s['K1_max']} K1_contig={s['K1_contig']} "
              f"ratio={s['K1_contig'] / p ** 0.5:.4f} "
              f"break_k={s['contig_break_k']} ({s['contig_break_status']}) "
              f"UNKNOWN={len(s['UNKNOWN_k'])} wall={wall}s "
              f"(driver {time.time() - t0:.1f}s)", flush=True)
        OUT.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
        print(f"  wrote {OUT}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
