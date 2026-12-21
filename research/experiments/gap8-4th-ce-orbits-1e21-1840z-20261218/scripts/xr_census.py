#!/usr/bin/env python3
"""Session s11 (2026-12-18 evening): Lemma XR structural census.

Lemma XR (candidate, this session): for any 5-subset S of B with
span = range_y (true for all in-zone w2 configs by W2y),
    delta = span_rot - span >= |x(P+) - x(P-)|
where P+ = argmax y, P- = argmin y. Proof: range_v >= v(P+)-v(P-) =
span + (x+ - x-), range_u >= u(P-)-u(P+) = span + (x- - x+).

This script enumerates ALL in-zone configs (span <= W+6) of every w2 gap
class m <= LIMIT and records, per config: type, delta, extreme rungs
x+/x-, |x+ - x-|, which of range_u/range_v achieves span_rot, and
tightness of the XR chain. Checks:
  (a) XR inequality delta >= |x+ - x-| on every in-zone config;
  (b) trichotomy: delta <= 6 implies |x+ - x-| in {0, 4};
  (c) per-type min of |x+ - x-| and delta;
  (d) for |x+ - x-| = 4 configs: the Diophantine data
      (c, d, span, rung positions, u/v windows).
Output: outputs/xr-census-20000.jsonl (per class) and
        outputs/xr-configs-20000.jsonl (per config, arc/other only +
        any config with delta <= 8 or |x+ - x-| <= 8).
"""
import sys, json, os, time
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kyouen_lib import spf_sieve, coset_B, spans
from a4_lib import complete_inzone, subset_spans, structure

HERE = os.path.dirname(os.path.abspath(__file__))
LIMIT = 20001
OUT = os.path.join(HERE, "..", "outputs", "xr-census-20000.jsonl")
CFG = os.path.join(HERE, "..", "outputs", "xr-configs-20000.jsonl")


def extremes(S):
    """(P+, P-) = (argmax y, argmin y) with deterministic tie-break:
    among argmax-y points take max x; among argmin-y take min x."""
    Pp = max(S, key=lambda p: (p[1], p[0]))
    Pm = min(S, key=lambda p: (p[1], -p[0]))
    return Pp, Pm


def main():
    spf = spf_sieve(LIMIT)
    t0 = time.time()
    ncls = 0
    ncfg = 0
    xr_viol = 0
    tri_viol = 0
    with open(OUT, "w") as f, open(CFG, "w") as fc:
        for m in range(5, LIMIT, 2):
            B = coset_B(m, spf)
            if len(B) < 5:
                continue
            W, D = spans(B)
            if W % 4 != 2 or W == D:
                continue
            ncls += 1
            subs = complete_inzone(B, W + 6)
            rec = {"m": m, "W": W, "D": D, "n_inzone": len(subs)}
            bytype = {}
            gapmin = {}
            adj4 = []      # configs with |x+ - x-| == 4 (any type)
            samerung_small = []  # x+ == x- and delta <= 6
            for S in subs:
                sp, srot, rx, ry = subset_spans(S)
                # W2y check: span must equal range_y for in-zone w2
                assert sp == ry or sp == rx, (m, S)
                w2y = (sp == ry)
                ty = structure(S, m)
                delta = srot - sp
                Pp, Pm = extremes(S)
                xg = abs(Pp[0] - Pm[0])
                us = [p[0] - p[1] for p in S]
                vs = [p[0] + p[1] for p in S]
                ru = max(us) - min(us)
                rv = max(vs) - min(vs)
                tight_v = (rv == srot)
                tight_u = (ru == srot)
                ncfg += 1
                key = ty
                d = bytype.setdefault(key, {"n": 0, "min_delta": None, "min_gap": None,
                                            "delta_hist": Counter(), "gap_hist": Counter(),
                                            "n_w2y": 0})
                d["n"] += 1
                d["n_w2y"] += 1 if w2y else 0
                if d["min_delta"] is None or delta < d["min_delta"]:
                    d["min_delta"] = delta
                if d["min_gap"] is None or xg < d["min_gap"]:
                    d["min_gap"] = xg
                d["delta_hist"][delta] += 1
                d["gap_hist"][xg] += 1
                # XR check (only meaningful when span = range_y)
                if w2y:
                    if delta < xg:
                        xr_viol += 1
                        rec.setdefault("xr_violations", []).append([list(p) for p in S])
                    # trichotomy check
                    if delta <= 6 and xg not in (0, 4):
                        tri_viol += 1
                        rec.setdefault("tri_violations", []).append([list(p) for p in S])
                if xg == 4:
                    adj4.append({"S": [list(p) for p in S], "type": ty, "span": sp,
                                 "span_rot": srot, "delta": delta, "w2y": w2y,
                                 "tight_u": tight_u, "tight_v": tight_v,
                                 "Pp": list(Pp), "Pm": list(Pm)})
                if xg == 0 and delta <= 6:
                    samerung_small.append({"S": [list(p) for p in S], "type": ty,
                                           "span": sp, "delta": delta})
                # log interesting configs
                if ty in ("arc", "other") and (delta <= 8 or xg <= 8):
                    fc.write(json.dumps({"m": m, "type": ty, "span": sp, "delta": delta,
                                         "xg": xg, "S": [list(p) for p in S],
                                         "Pp": list(Pp), "Pm": list(Pm),
                                         "ru": ru, "rv": rv}) + "\n")
            rec["bytype"] = {k: {"n": v["n"], "n_w2y": v["n_w2y"],
                                 "min_delta": v["min_delta"], "min_gap": v["min_gap"],
                                 "delta_hist": dict(v["delta_hist"]),
                                 "gap_hist": dict(v["gap_hist"])}
                             for k, v in bytype.items()}
            rec["n_adj4"] = len(adj4)
            rec["adj4"] = adj4[:40]
            rec["samerung_small_delta"] = samerung_small[:40]
            f.write(json.dumps(rec) + "\n")
            if ncls % 200 == 0:
                print(f"  m={m} classes={ncls} cfg={ncfg} elapsed={time.time()-t0:.0f}s", flush=True)
    print(f"done: classes={ncls} configs={ncfg} xr_viol={xr_viol} tri_viol={tri_viol}", flush=True)


if __name__ == "__main__":
    main()
