#!/usr/bin/env python3
"""ktpi_lean_scan.py — resume-safe ktpi scan (k=22j, t=7j) with the lean pipeline.

Usage: scan JLO JHI OUT   (appends one JSONL line per j, skips done j)
"""
import sys, json, time
import ray_pipeline_lean as L


def main():
    jlo, jhi, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    done = set()
    try:
        with open(out) as f:
            for line in f:
                try:
                    done.add(json.loads(line)["j"])
                except Exception:
                    pass
    except FileNotFoundError:
        pass
    for j in range(jlo, jhi + 1):
        if j in done:
            continue
        k, t = 22 * j, 7 * j
        t0 = time.time()
        B = L.Lean(k, t)
        rec = L.decide(B)
        rec["j"] = j
        rec["build_s"] = time.time() - t0
        o2 = B.order + B.order
        rec["winW_pts"] = [L.pt_label(k, o2[rec["winW_i"] + q]) for q in range(5)]
        rec["winD_pts"] = [L.pt_label(k, o2[rec["winD_i"] + q]) for q in range(5)]
        with open(out, "a") as f:
            f.write(json.dumps(rec) + "\n")
        print("j=%d k=%d %s Xw/m=%.8g minTT/m=%.8g Xd/m=%.8g tt=%s (%.1fs)" %
              (j, k, rec["verdict"], rec["Xw_over_m"], rec["minTT_over_m"],
               rec["Xd_over_m"], rec["tt_pair"], rec["build_s"]), flush=True)


if __name__ == "__main__":
    main()
