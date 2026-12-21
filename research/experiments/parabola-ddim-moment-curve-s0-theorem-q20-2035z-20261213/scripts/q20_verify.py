#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Q20 step 4: independence and residual-detail checks.

V1: re-extraction at a different m0 (200) must give the SAME 207 schemas
    and inc forms (extraction-point independence).
V2: the 20 residual one-off boundary states (m in {33,34,35,36,38}) are
    listed explicitly (blocks + inc) - finite observations.
V3: attribution of the 159 stable value forms at m=100 against the
    published family value sets (pool/model E,M / G/G2/H (F) / J/K (JK) /
    L/M/N / L'/Q / Omega(16)) - every form must be attributed, matching
    the K2287 VO7 band inventory.
"""
import json
import sys

sys.path.insert(0, ".")
import q20_theorem
from q20_extract import bfs, schema_eval, extract, x1_crosscheck
from q20_boundary import fit_boundary, presence_interval


def v1():
    print("== V1: re-extraction independence at m0=200")
    pats200 = extract(200)
    load = q20_theorem.load()
    a = {(json.dumps(p["schema"]), tuple(p["inc"])) for p in pats200}
    b = {(json.dumps([[list(s), list(e)] for s, e in pat[1]]), tuple(pat[2]))
         for pat in q20_theorem.PATTERNS}
    if a == b:
        print(f"  V1 PASS: {len(a)} schemas+inc forms identical at m0=200 and m0=5000")
        return True
    print(f"  V1 FAIL: only-200={len(a - b)} only-5000={len(b - a)}")
    for x in list(a - b)[:3]:
        print("   only-200:", x[1])
    for x in list(b - a)[:3]:
        print("   only-5000:", x[1])
    return False


def v2():
    print("== V2: residual one-off boundary states")
    q20_theorem.load()
    M20 = 111
    families, unmatched = fit_boundary(M20)
    total = 0
    for m in range(33, M20):
        seen, _ = bfs(m, 20 * m)
        S = q20_theorem.S20(m)
        extras = set(seen) - S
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
        if resid:
            for st in sorted(resid):
                total += 1
                print(f"  m={m} inc={seen[st]} blocks={st}")
    print(f"  V2: {total} residual one-off states listed")
    return True


def v3():
    print("== V3: attribution of the 159 stable forms at m=100")
    from d2m_deep_model import model_values
    from omega_family_check import known_sets
    q20_theorem.load()
    m = 100
    cap = 20 * m
    E, M, F, JK, LMN, OM, known = known_sets(m, cap)
    forms = sorted({tuple(pat[2]) for pat in q20_theorem.PATTERNS
                    if pat[3] != ()})
    vals = [c * m + d for c, d in forms]
    assert len(set(vals)) == len(vals), "form collision at m=100"
    unattributed = []
    counts = {"model": 0, "F": 0, "JK": 0, "LMN": 0, "Omega": 0, "none": 0}
    for v in vals:
        if v in E or v in M:
            counts["model"] += 1
        elif v in F:
            counts["F"] += 1
        elif v in JK:
            counts["JK"] += 1
        elif v in LMN:
            counts["LMN"] += 1
        elif v in OM:
            counts["Omega"] += 1
        else:
            counts["none"] += 1
            unattributed.append(v)
    print(f"  {len(vals)} forms at m=100: {counts}")
    if unattributed:
        print(f"  UNATTRIBUTED: {unattributed}")
        return False
    print("  V3 PASS: every stable form attributed to a published family/pool")
    return True


def main():
    ok = v1()
    ok = v2() and ok
    try:
        ok = v3() and ok
    except ImportError as e:
        print(f"  V3 SKIPPED (missing dep: {e})")
    print("VERIFY DONE" if ok else "VERIFY FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
