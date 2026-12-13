#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Q20 addendum: complete boundary decomposition for ALL m in [MLO, 111).

Extends the K2288 boundary inventory (fitted on [33, 111)) downwards:
- family fitting over pairs (m, m+1) for m in [MLO, 110],
- full per-m verification: extras(m) == fitted families present at m
  (+ listed one-off residuals), 0 phantoms,
- explicit attribution of the K2287 VO5b unexplained value 422 at m=22
  (and of every other small-m value outside the 159 stable forms).
MLO is sys.argv[1] (default 13, the published addendum run); MLO=1 gives
the full range [1, 111) (addendum 3).
Epistemic status: computed (finite complete enumeration, machine-verified
per m). The m >= 111 theorem (K2288) is unaffected.
"""
import json
import math
import sys
from fractions import Fraction

sys.path.insert(0, ".")
import q20_theorem
from q20_extract import bfs, schema_eval, canon_of
from q20_boundary import presence_interval

MLO = int(sys.argv[1]) if len(sys.argv) > 1 else 13
M20 = 111
CAP_C = 20


def fit(mlo):
    stable = {p[1] for p in q20_theorem.PATTERNS}
    families = {}
    for m in range(mlo, M20 - 1):
        seen0, par0 = bfs(m, CAP_C * m)
        seen1, par1 = bfs(m + 1, CAP_C * (m + 1))
        S0 = q20_theorem.S20(m)
        S1 = q20_theorem.S20(m + 1)
        c0 = {canon_of(st, par0): st for st in seen0}
        c1 = {canon_of(st, par1): st for st in seen1}
        for cn, u in c0.items():
            if u in S0:
                continue
            v = c1.get(cn)
            if v is None or v in S1 or len(u) != len(v):
                continue
            schema = []
            for (s0, e0), (s1, e1) in zip(u, v):
                sa = s1 - s0
                sb = s0 - sa * m
                ea = e1 - e0
                eb = e0 - ea * m
                schema.append(((sa, sb), (ea, eb)))
            schema = tuple(schema)
            i0 = seen0[u]
            i1 = seen1[v]
            c = i1 - i0
            d = i0 - c * m
            fam = families.setdefault(schema, {"inc": None, "ms": []})
            if fam["inc"] is None:
                fam["inc"] = (c, d)
            elif fam["inc"] != (c, d):
                continue
            fam["ms"].append(m)
    for k, (schema, fam) in enumerate(sorted(families.items())):
        fam["tag"] = f"B{k:03d}"
    return families


def main():
    q20_theorem.load()
    print(f"== family fitting over pairs in [{MLO}, {M20 - 1})")
    families = fit(MLO)
    print(f"  fitted families: {len(families)}")
    bad = 0
    for schema, fam in sorted(families.items(), key=lambda t: t[1]["tag"]):
        c, d = fam["inc"]
        if not (c > CAP_C or (c == CAP_C and d > 0)):
            print(f"  SUSPECT (c<=20): {fam['tag']} inc={c}m{d:+d}")
            bad += 1
    print(f"  families with c<=20 (suspect): {bad}")

    print(f"== full decomposition check, all m in [{MLO}, {M20})")
    residual_total = 0
    nbad = 0
    residuals = {}
    for m in range(MLO, M20):
        seen, _ = bfs(m, CAP_C * m)
        S = q20_theorem.S20(m)
        extras = set(seen) - S
        missing = S - set(seen)
        assert not missing, f"m={m}: S20 not reachable"
        pred = set()
        for schema, fam in families.items():
            iv = presence_interval(schema, fam["inc"])
            if iv is None:
                continue
            lo, hi = iv
            if lo <= m <= hi:
                ev = schema_eval(schema, m)
                valid = all(s <= e for s, e in ev) and all(
                    ev[k][1] + 2 <= ev[k + 1][0] for k in range(len(ev) - 1))
                if valid:
                    pred.add(ev)
        resid = extras - pred
        phantom = pred - extras
        if resid or phantom:
            nbad += 1
            residuals[m] = sorted(resid)
            residual_total += len(resid)
        if m <= 32 or resid or phantom:
            print(f"  m={m}: extras={len(extras)} fitted={len(pred & extras)} "
                  f"residual={len(resid)} phantom={len(phantom)}")
    print(f"  m with residual/phantom: {nbad}/{M20 - MLO}, "
          f"total one-off residual states: {residual_total}")
    print("== one-off residual states (explicit)")
    for m in sorted(residuals):
        seen, _ = bfs(m, CAP_C * m)
        for st in residuals[m]:
            print(f"  m={m} inc={seen[st]} blocks={st}")

    print("== attribution of small-m values outside the 159 stable forms")
    for m in range(MLO, 33):
        seen, _ = bfs(m, CAP_C * m)
        vals = set(v for v in seen.values() if v > 0)
        stable_vals = set()
        for tag, schema, inc, canon in q20_theorem.PATTERNS:
            if canon == ():
                continue
            c, d = inc
            v = c * m + d
            if 0 < v <= CAP_C * m:
                stable_vals.add(v)
        fam_vals = set()
        for schema, fam in families.items():
            c, d = fam["inc"]
            v = c * m + d
            if 0 < v <= CAP_C * m:
                fam_vals.add(v)
        outside = sorted(v for v in vals if v not in stable_vals)
        unexplained = [v for v in outside if v not in fam_vals]
        # one-off residuals' values
        oneoff_vals = set()
        for mm, sts in residuals.items():
            if mm == m:
                s2, _ = bfs(mm, CAP_C * mm)
                for st in sts:
                    if s2[st] > 0:
                        oneoff_vals.add(s2[st])
        still = [v for v in unexplained if v not in oneoff_vals]
        print(f"  m={m}: values={len(vals)} outside-stable={len(outside)} "
              f"unexplained-after-families={unexplained} "
              f"oneoff-covered={sorted(oneoff_vals)} still={still}")
    # m=22 focus: which families produce 422 and 438?
    print("== m=22 focus: families producing the VO5b unexplained value 422")
    m = 22
    for schema, fam in sorted(families.items(), key=lambda t: t[1]["tag"]):
        c, d = fam["inc"]
        v = c * m + d
        if v in (422, 438):
            iv = presence_interval(schema, fam["inc"])
            print(f"  {fam['tag']}: inc={c}m{d:+d} -> {v} at m=22, interval={iv}")
    with open("q20_boundary_small.json", "w") as f:
        out = []
        for schema, fam in sorted(families.items(), key=lambda t: t[1]["tag"]):
            iv = presence_interval(schema, fam["inc"])
            out.append({"tag": fam["tag"], "inc": list(fam["inc"]),
                        "schema": [[list(s), list(e)] for s, e in schema],
                        "interval": list(iv) if iv else None,
                        "obs_pairs": sorted(set(fam["ms"]))})
        json.dump({"range": [MLO, M20], "families": out,
                   "oneoffs": {str(m): [list(st) for st in sts]
                               for m, sts in residuals.items()}}, f, indent=1)
    print("SMALLM DONE")
    return 0


if __name__ == "__main__":
    sys.exit(main())
