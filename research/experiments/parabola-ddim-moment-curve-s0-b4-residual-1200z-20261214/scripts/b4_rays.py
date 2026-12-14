#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""B4 step 2: the 4-block leftover (10,419 states, 255 canon groups)
organizes into affine m-rays keyed by canon grammar -- the 4-block
counterpart of the K2330 >=5-block ray analysis.

For each leftover canon group (b4_build, m <= 110):
  - members are one per m (checked; holes recorded)
  - state block endpoints and inc are affine in m: fit from the
    LAST two members, verified on ALL members  (checked)
  - non-affine multi-member grammars: maximal affine suffix found,
    anomalous prefix members counted as sporadics (disclosed)
  - singletons / fully non-affine groups: sporadics (disclosed)

Each ray is attributed by its ACTUAL members:
  - k2313_only: every member is a visible K2313 4-block ladder
    point (S web / TR / BL) inside the leftover (i.e. outside the
    six K2314 families)
  - dz0: every member matches the proved DZ q=0 closed form
  - new: neither (the genuine family-ization targets)

Outputs ../output/b4-rays.json and the check log.
"""
import json
import os
import sys
from collections import defaultdict, Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import b4_build as B                              # noqa: E402

CHECKS = [0]


def ok(cond, msg):
    if not cond:
        raise AssertionError(msg)
    CHECKS[0] += 1
    print("  ok:", msg)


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


def build_rays(leftover, census):
    """leftover: dict (m, st) -> inc.  Returns (rays, sporadics,
    quasi).  Ray records carry their actual member list."""
    bycanon = defaultdict(list)
    for (m, st), inc in leftover.items():
        bycanon[B.canon_of(st, census[m][1])].append(
            (m, tuple(st), inc))
    rays = []
    sporadics = []
    quasi = 0
    n_groups = 0
    for canon, mem in sorted(bycanon.items(), key=lambda kv: kv[0]):
        n_groups += 1
        mem = sorted(mem)
        ms = [x[0] for x in mem]
        assert len(ms) == len(set(ms)), canon
        holes = [t for t in range(ms[0], ms[-1] + 1)
                 if t not in set(ms)]
        affine = False
        if len(mem) >= 2:
            schema = []
            good = True
            for k in range(len(mem[0][1])):
                f = fit_form([(x[0], x[1][k][0]) for x in mem])
                g = fit_form([(x[0], x[1][k][1]) for x in mem])
                if f is None or g is None:
                    good = False
                    break
                schema.append([list(f), list(g)])
            incf = fit_form([(x[0], x[2]) for x in mem])
            if good and incf is not None:
                affine = True
                rays.append({
                    "canon": [list(p) for p in canon],
                    "n": len(mem),
                    "mlo": ms[0],
                    "schema": schema,
                    "inc": list(incf),
                    "at_cap": (incf[0] == 20 and incf[1] == 0),
                    "holes": holes,
                    "anomalous_prefix": [],
                    "members": [[x[0], [list(b) for b in x[1]]]
                                for x in mem],
                })
        if affine:
            continue
        if len(mem) == 1:
            sporadics.append({"m": ms[0], "inc": mem[0][2],
                              "canon": [list(p) for p in canon],
                              "state": [list(b) for b in mem[0][1]],
                              "singleton": True})
            continue
        # quasi: maximal affine suffix
        lo = 1
        placed = False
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
                    "members": [[x[0], [list(b) for b in x[1]]]
                                for x in sub],
                })
                for x in mem[:lo - 1]:
                    sporadics.append({
                        "m": x[0], "inc": x[2],
                        "canon": [list(p) for p in canon],
                        "state": [list(b) for b in x[1]],
                        "quasi_prefix": True})
                placed = True
                break
            lo += 1
        if not placed:
            for x in mem:
                sporadics.append({
                    "m": x[0], "inc": x[2],
                    "canon": [list(p) for p in canon],
                    "state": [list(b) for b in x[1]],
                    "nonaffine": True})
    ok(n_groups == 255, "canon groups %d == 255" % n_groups)
    return rays, sporadics, quasi


def attribute(rays, cov13, covdz):
    """Attribute each ray by its actual members; also count
    member-level ladder/DZ0 hits inside mixed rays."""
    dzset = set(covdz)
    mem13 = 0
    memdz = 0
    for r in rays:
        mem = set((mm, tuple(tuple(b) for b in st))
                  for mm, st in r["members"])
        mem13 += len(mem & cov13)
        memdz += len(mem & dzset)
        if mem <= cov13:
            r["attr"] = "k2313_only"
        elif mem <= dzset:
            r["attr"] = "dz0"
        else:
            r["attr"] = "new"
        del r["members"]
    return rays, mem13, memdz


def main():
    print("== B4 step 2: ray structure of the 4-block leftover")
    census = B.build_census()
    dump = B.dump_of(census)
    cov13, cov14, covdz = B.visible_family_points(census, dump)
    ok(len(cov14) == 2559 and len(dump) == 12978,
       "rebuild: dump %d, six-family coverage %d"
       % (len(dump), len(cov14)))
    leftover = {k: dump[k] for k in dump if k not in cov14}
    ok(len(leftover) == 10419, "leftover %d == 10,419" % len(leftover))
    rays, sporadics, quasi = build_rays(leftover, census)
    ray_mem = sum(r["n"] for r in rays)
    anom = sum(len(r.get("anomalous_prefix", [])) for r in rays)
    nholes = sum(len(r.get("holes", [])) for r in rays)
    ok(ray_mem + len(sporadics) == len(leftover),
       "accounting: %d ray members + %d sporadics == %d leftover"
       % (ray_mem, len(sporadics), len(leftover)))
    print("4-block leftover: %d states = %d ray members (%d rays, "
          "of which %d quasi with anomalous prefix, %d m-holes) + "
          "%d sporadics (%d quasi-prefix, %d singleton, %d nonaffine)"
          % (len(leftover), ray_mem, len(rays), quasi, nholes,
             len(sporadics),
             sum(1 for s in sporadics if s.get("quasi_prefix")),
             sum(1 for s in sporadics if s.get("singleton")),
             sum(1 for s in sporadics if s.get("nonaffine"))))
    rays, mem13, memdz = attribute(rays, cov13, covdz)
    attrs = Counter(r["attr"] for r in rays)
    attrmem = Counter()
    for r in rays:
        attrmem[r["attr"]] += r["n"]
    print("ray attribution (rays): %s" % dict(attrs))
    print("ray attribution (members): %s" % dict(attrmem))
    print("member-level: %d ladder points and %d DZ0 points live "
          "inside mixed/new rays; genuinely new members = %d"
          % (mem13 - attrmem.get("k2313_only", 0),
             memdz - attrmem.get("dz0", 0),
             len(leftover) - len(cov13 & set(leftover))
             - len(covdz)))
    atcap = [r for r in rays if r["at_cap"]]
    print("at-cap rays (inc == 20m): %d" % len(atcap))
    ms = [s["m"] for s in sporadics]
    if ms:
        print("sporadic m in [%d, %d]" % (min(ms), max(ms)))
    out = {
        "leftover": len(leftover),
        "rays": rays,
        "sporadics": sporadics,
        "summary": {
            "n_rays": len(rays), "quasi": quasi,
            "ray_members": ray_mem, "sporadics": len(sporadics),
            "holes": nholes, "anomalous_prefix": anom,
            "at_cap_rays": len(atcap),
            "ray_attr_counts": dict(attrs),
            "ray_attr_members": dict(attrmem),
            "member_level_ladder_in_mixed": mem13,
            "member_level_dz0_in_mixed": memdz,
            "genuinely_new_members":
                len(leftover) - len(cov13 & set(leftover))
                - len(covdz & set(leftover)),
        },
    }
    outdir = os.path.normpath(os.path.join(HERE, "..", "output"))
    with open(os.path.join(outdir, "b4-rays.json"), "w") as f:
        json.dump(out, f, separators=(",", ":"))
        f.write("\n")
    print("wrote ../output/b4-rays.json")
    print("B4RAYS_OK checks=%d" % CHECKS[0])
    return 0


if __name__ == "__main__":
    sys.exit(main())
