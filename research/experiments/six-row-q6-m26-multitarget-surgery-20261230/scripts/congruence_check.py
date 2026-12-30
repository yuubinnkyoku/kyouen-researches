#!/usr/bin/env python3
"""Congruence (isomorphism-class) check for the self-board surgery witnesses.

Canonical form of a stone configuration = lex-min over the group generated
by translations and the board isometries. Two levels are computed:
  - canon4: translation + {id, H, V, HV} (the rectangle symmetries; the same
    comparison K0815/K1215 used, "non-isomorphic under H/V/HV"),
  - canonD4: translation + the full dihedral group of the bounding box
    (8 transforms; used as a cross-check - a D4 match between configurations
    with non-transposed bounding boxes is impossible, so canon4 is the
    operative notion and canonD4 is reported for completeness).

Checks:
  1. the 11 self-board witnesses are pairwise non-congruent (canon4 + D4),
  2. none is congruent to any published witness stone list checked here:
     the 4 frontier seeds (6x23 anchor, 6x24 class{1}/{2}, 6x25 class{2}),
     K0815's eight 6x23 deep-removal witnesses (w66_23.json), and
     K0815's four column-extension witnesses (extended.json: 6x29 q=5,
     6x22/6x21/6x19 q=6),
  3. the K0815 dai-6 "ninth isometry class" (6x23 direct-SAT witness,
     rows 4,5,5,5,5,5 - stone list never published) is excluded by the
     deficient-row orbit argument: congruence preserves the deficient-row
     orbit under V ({0,5} vs {1,4} vs {2,3}); the ninth class is in {0,5},
     all 11 new witnesses are in {1,4} or {2,3}.

Not checked (disclosed): pre-K0815 historical witnesses (K0808-K0811,
m=8..21) whose stone lists were not fetched this session.

Usage: congruence_check.py <outdir>  (writes congruence-selfboard.json)
"""
import json, os, sys
from itertools import combinations

NINTH_CLASS_ROWS = [4, 5, 5, 5, 5, 5]  # K0815 dai-6 6th round, documented


def canon4(stones):
    pts = sorted(stones)
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    x0, y0 = min(xs), min(ys)
    W, H = max(xs) - x0, max(ys) - y0
    base = sorted((x - x0, y - y0) for x, y in pts)
    cands = [
        base,
        sorted((W - (x - x0), y - y0) for x, y in pts),
        sorted((x - x0, H - (y - y0)) for x, y in pts),
        sorted((W - (x - x0), H - (y - y0)) for x, y in pts),
    ]
    return min(tuple(c) for c in cands), (W + 1, H + 1)


def canonD4(stones):
    pts = sorted(stones)
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    x0, y0 = min(xs), min(ys)
    W, H = max(xs) - x0, max(ys) - y0
    q = [(x - x0, y - y0) for x, y in pts]
    fl = [
        lambda x, y: (x, y),
        lambda x, y: (W - x, y),
        lambda x, y: (x, H - y),
        lambda x, y: (W - x, H - y),
        lambda x, y: (y, x),
        lambda x, y: (H - y, x),
        lambda x, y: (y, W - x),
        lambda x, y: (H - y, W - x),
    ]
    return min(tuple(sorted(f(x, y) for x, y in q)) for f in fl)


def rows_of(stones, w=6):
    r = [0] * w
    for _, y in stones:
        r[y] += 1
    return r


def deficient_orbit(rows):
    d = rows.index(min(rows))
    return tuple(sorted((d, len(rows) - 1 - d)))


def load_stones(path):
    d = json.load(open(path))
    stones = d["stones"] if isinstance(d, dict) and "stones" in d else d
    return [tuple(s) for s in stones]


def main():
    base = os.path.dirname(os.path.abspath(__file__))
    kit = os.path.dirname(base)
    witnesses_dir = os.path.join(kit, "output", "witnesses-selfboard")
    refs = {
        "seeds": [os.path.join(kit, "seeds", f) for f in
                  ["w6x23_pub.json", "w6x24_class1.json", "w6x24_class2.json",
                   "w6x25_class2.json"]],
        "k0815_w66_23": [os.path.join(kit, "ref", "k0815_w66_23.json")],
        "k0815_extended": [os.path.join(kit, "ref", "k0815_extended.json")],
    }
    mine = []
    for f in sorted(os.listdir(witnesses_dir)):
        if not f.startswith("w_") or not f.endswith(".json"):
            continue
        st = load_stones(os.path.join(witnesses_dir, f))
        c4, bb = canon4(st)
        mine.append({"file": f, "stones": st, "canon4": c4, "canonD4": canonD4(st),
                     "bbox": bb, "rows": rows_of(st), "size": len(st)})

    ref_recs = []
    for group, paths in refs.items():
        for p in paths:
            d = json.load(open(p))
            if isinstance(d, dict):
                items = [d]
            elif d and isinstance(d[0], dict):
                items = d
            else:  # bare stone list [[x, y], ...]
                items = [d]
            for it in items:
                if isinstance(it, dict):
                    stones = it["stones"]
                    meta = {k: it.get(k) for k in ("w", "q", "m", "rows")}
                else:
                    stones = it  # bare stone list (frontier seeds)
                    meta = {}
                st = [tuple(s) for s in stones]
                ref_recs.append({"group": group, "meta": meta,
                                 "canon4": canon4(st)[0],
                                 "canonD4": canonD4(st), "rows": rows_of(st),
                                 "size": len(st)})

    report = {"nNewWitnesses": len(mine), "pairwiseDistinctCanon4": None,
              "pairwiseDistinctCanonD4": None, "matchesVsRefs": [],
              "nMatches": 0, "ninthClassExclusion": {}, "perWitness": []}

    c4s = [tuple(m["canon4"]) for m in mine]
    cd4s = [m["canonD4"] for m in mine]
    report["pairwiseDistinctCanon4"] = len(set(c4s)) == len(mine)
    report["pairwiseDistinctCanonD4"] = len(set(cd4s)) == len(mine)

    for m in mine:
        for r in ref_recs:
            if m["canon4"] == r["canon4"] or m["canonD4"] == r["canonD4"]:
                report["matchesVsRefs"].append({"witness": m["file"],
                                                "refGroup": r["group"]})
    report["nMatches"] = len(report["matchesVsRefs"])

    ninth_orbit = deficient_orbit(NINTH_CLASS_ROWS)
    orbits = {}
    for m in mine:
        orb = deficient_orbit(m["rows"])
        orbits.setdefault(str(orb), []).append(m["file"])
        m["deficientRowOrbit"] = orb
    report["ninthClassExclusion"] = {
        "ninthClassOrbit": ninth_orbit,
        "newWitnessOrbits": orbits,
        "disjoint": str(ninth_orbit) not in orbits,
    }
    for m in mine:
        report["perWitness"].append({k: m[k] for k in
                                     ("file", "bbox", "rows", "size",
                                      "deficientRowOrbit")})
        report["perWitness"][-1]["canon4"] = [list(p) for p in m["canon4"]]

    out = os.path.join(kit, "output", "congruence-selfboard.json")
    json.dump(report, open(out, "w"), indent=1)
    print("witnesses:", len(mine), "| pairwise distinct (canon4/D4):",
          report["pairwiseDistinctCanon4"], report["pairwiseDistinctCanonD4"])
    print("matches vs published refs:", report["nMatches"])
    print("ninth-class orbit disjoint:", report["ninthClassExclusion"]["disjoint"])
    print("wrote", out)


if __name__ == "__main__":
    main()
