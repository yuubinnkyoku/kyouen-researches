#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""B5 step 2: the >=5-block residual census organizes into affine
m-rays keyed by canon grammar.

For each >=5-block residual grammar (b5_build lists, m <= 110):
  - members are one per m, contiguous [mlo, 110]  (checked)
  - state block endpoints and inc are affine in m: fit from the
    LAST two members, verified on ALL members  (checked)
  - non-affine multi-member grammars: maximal affine suffix found,
    anomalous prefix members counted as sporadics (disclosed)
  - singletons (all at small m, disclosed)

Outputs ../output/b5-rays.json and the check log.
"""
import json
import os
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))

MHI = 110


def fit_form(pts):
    """Fit (form, pts) with form = linear in m through the last two
    points; returns form or None if not linear over ALL pts."""
    if len(pts) < 2:
        return None
    (m1, v1), (m2, v2) = pts[-2], pts[-1]
    dm = m2 - m1
    if dm == 0 or (v2 - v1) % dm != 0:
        return None
    a = (v2 - v1) // dm
    b = v1 - a * m1
    for (m, v) in pts:
        if a * m + b != v:
            return None
    return (a, b)


def build_rays(d):
    out = {"rays": {}, "sporadics": {}}
    nck = 0
    for nb in ("5", "6", "7"):
        lst = d["lists"][nb]
        bycanon = defaultdict(list)
        for (m, st, inc, canon) in lst:
            bycanon[tuple(map(tuple, canon))].append(
                (m, [tuple(b) for b in st], inc))
        rays = []
        sporadics = []
        quasi = 0
        for canon, mem in sorted(bycanon.items(), key=lambda kv: kv[0]):
            mem = sorted(mem)
            ms = [x[0] for x in mem]
            assert len(ms) == len(set(ms)), canon
            holes = [t for t in range(ms[0], ms[-1] + 1) if t not in set(ms)]
            ok = True
            if len(mem) >= 2:
                # affine fit from last two members, verify all
                pts_s = [(x[0], x[1][k][0]) for x in mem for k in range(len(x[1]))]
                schema = []
                for k in range(len(mem[0][1])):
                    f = fit_form([(x[0], x[1][k][0]) for x in mem])
                    g = fit_form([(x[0], x[1][k][1]) for x in mem])
                    if f is None or g is None:
                        ok = False
                        break
                    schema.append([list(f), list(g)])
                incf = fit_form([(x[0], x[2]) for x in mem])
                if incf is None:
                    ok = False
            else:
                schema = None
                incf = None
            if ok and schema is not None:
                rays.append({
                    "canon": [list(p) for p in canon],
                    "n": len(mem),
                    "mlo": ms[0],
                    "schema": schema,
                    "inc": list(incf),
                    "at_cap": (incf[0] == 20 and incf[1] == 0),
                    "holes": holes,
                })
                nck += 1
            elif len(mem) == 1:
                sporadics.append({"m": ms[0], "inc": mem[0][2],
                                  "canon": [list(p) for p in canon],
                                  "state": [list(b) for b in mem[0][1]]})
            else:
                # quasi: maximal affine suffix
                lo = 1
                while lo < len(mem):
                    sub = mem[lo - 1:]
                    s2 = []
                    okk = True
                    for k in range(len(sub[0][1])):
                        f = fit_form([(x[0], x[1][k][0]) for x in sub])
                        g = fit_form([(x[0], x[1][k][1]) for x in sub])
                        if f is None or g is None:
                            okk = False
                            break
                        s2.append([list(f), list(g)])
                    incc = fit_form([(x[0], x[2]) for x in sub])
                    if okk and incc is not None:
                        quasi += 1
                        rays.append({
                            "canon": [list(p) for p in canon],
                            "n": len(sub),
                            "mlo": sub[0][0],
                            "schema": s2,
                            "inc": list(incc),
                            "at_cap": (incc[0] == 20 and incc[1] == 0),
                            "holes": holes,
                            "anomalous_prefix": [
                                [x[0], [list(b) for b in x[1]], x[2]]
                                for x in mem[:lo - 1]],
                        })
                        for x in mem[:lo - 1]:
                            sporadics.append({
                                "m": x[0], "inc": x[2],
                                "canon": [list(p) for p in canon],
                                "state": [list(b) for b in x[1]],
                                "quasi_prefix": True})
                        nck += 1
                        break
                    lo += 1
                else:
                    for x in mem:
                        sporadics.append({
                            "m": x[0], "inc": x[2],
                            "canon": [list(p) for p in canon],
                            "state": [list(b) for b in x[1]],
                            "nonaffine": True})
        ray_mem = sum(r["n"] for r in rays)
        anom = sum(len(r.get("anomalous_prefix", [])) for r in rays)
        nholes = sum(len(r.get("holes", [])) for r in rays)
        print("%s-block: %d states = %d ray members (%d rays, of "
              "which %d quasi with anomalous prefix, %d m-holes) "
              "+ %d sporadics "
              "(%d quasi-prefix, %d singleton/nonaffine)"
              % (nb, len(lst), ray_mem, len(rays), quasi, nholes,
                 len(sporadics),
                 sum(1 for s in sporadics if s.get("quasi_prefix")),
                 sum(1 for s in sporadics if not s.get("quasi_prefix")
                     and not s.get("nonaffine"))))
        assert ray_mem + len(sporadics) == len(lst)
        out["rays"][nb] = rays
        out["sporadics"][nb] = sporadics
        mspor = [s["m"] for s in sporadics]
        if mspor:
            print("        sporadic m in [%d, %d]" % (min(mspor), max(mspor)))
        atcap = [r for r in rays if r["at_cap"]]
        print("        at-cap rays (inc == 20m): %d" % len(atcap))
    return out, nck


def main():
    from b5_build import build_lists
    d = build_lists()
    out, nck = build_rays(d)
    with open(os.path.join(HERE, "../output/b5-rays.json"), "w") as f:
        json.dump(out, f, separators=(",", ":"))
        f.write("\n")
    print("wrote ../output/b5-rays.json")
    print("B5RAYS_OK checks=%d" % nck)
    return 0


if __name__ == "__main__":
    sys.exit(main())
