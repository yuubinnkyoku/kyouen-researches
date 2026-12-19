#!/usr/bin/env python3
"""intfail_census_ext.py — chunked extension of the integer-failure census.
Reads census.json (k<=KMAX0, t<=TMAX0 rectangle), extends to (KMAX1, TMAX1)
by scanning only the NEW cells: k in KMIN..KMAX1 x t in 2..TMAX1, plus
k in 1..KMIN-1 x t in TMAX0+1..TMAX1. Checkpoints per-k to census_ext.jsonl
so the run can be split across multiple invocations.

Usage: intfail_census_ext.py KMIN KMAX1 TMAX1
(assumes census.json covers k < KMIN fully up to TMAX0 recorded inside it)
"""
import sys, json, time
from intfail_census import model_points, WD_core, rung_coords, pt_label

CKPT = "census_ext.jsonl"

def load_ckpt():
    done_ks = set()
    recs = []
    try:
        with open(CKPT) as f:
            for line in f:
                r = json.loads(line)
                recs.append(r)
                done_ks.add(r["_k"])
    except FileNotFoundError:
        pass
    return done_ks, recs

def scan_k(k, tmax):
    out = []
    for t in range(2, tmax + 1):
        pts = model_points(k, t, 1)
        X = [p[0] for p in pts]; Y = [p[1] for p in pts]
        W, D, wp, dp = WD_core(X, Y)
        fail = (W == D)
        rec = {"k": k, "t": t, "W": str(W), "D": str(D), "fail": fail}
        if fail:
            rc = rung_coords(k, t, 1)
            ids = []
            for r in range(0, k + 1):
                Hr, xr = rc[r]
                if W == 2 * abs(xr): ids.append("2|x%d|" % r)
                if W == 2 * abs(Hr): ids.append("2|H%d|" % r)
            rec["value_ids"] = ids
            rec["wpair"] = [pt_label(k, i) for i in wp]
            rec["dpair"] = [pt_label(k, i) for i in dp]
        out.append(rec)
    return out

if __name__ == "__main__":
    KMIN = int(sys.argv[1]); KMAX1 = int(sys.argv[2]); TMAX1 = int(sys.argv[3])
    done_ks, recs = load_ckpt()
    with open(CKPT, "a") as ck:
        for k in range(KMIN, KMAX1 + 1):
            if k in done_ks:
                continue
            t0 = time.time()
            new = scan_k(k, TMAX1)
            for r in new:
                ck.write(json.dumps(dict(r, _k=k)) + "\n")
            ck.flush()
            nf = sum(1 for r in new if r["fail"])
            print("k=%d done %.1fs fails=%d" % (k, time.time() - t0, nf), file=sys.stderr)
