#!/usr/bin/env python3
"""Fail-closed verification for the shallow-invariant kit.

Checks (all must pass, exit 0 only if everything matches):
  V1: python vs node outputs identical (all boards, all keys, mechanism).
  V2: cone_size / maximal_counts / submask_work / max_g equal across engines
      and equal to the published K1388/K1404 kit values for q=11.
  V3: H key == published K1404 A key partition (7 classes / 1,680 mixed,
      identical per-class g-counts and (k,M,profile) triples).
  V4: G key == published K1404 B key partition (318 classes, 1 mixed class
      with {1:30, 2:60}).
  V5: sechist_fn_of_kM true at all boards; E classes == kM classes;
      E mixed_positions == kM mixed_positions.
  V6: key I mixed_classes == 0 at all boards.
  V7: obstacle drill-down values (90/270, 147 child profiles, 124 separating,
      children-G histograms).

Usage: verify_cross.py <kit_out_dir> <scratch_dir> <published_level2_q11.json>
       <published_refined_q11.json>
"""
import sys, json, os
from collections import defaultdict

def load(p):
    with open(p) as f:
        return json.load(f)

def main():
    outdir, scratch, pub_l2, pub_ref = sys.argv[1:5]
    fails = []
    QS = (5, 7, 9, 11)

    for q in QS:
        py = load(f"{outdir}/shallow_q{q}.json")
        nd = load(f"{outdir}/node_q{q}.json")
        # V1
        for k in py["results"]:
            if k not in nd["results"]:
                fails.append(f"q{q} key {k} missing in node output")
                continue
            a, b = py["results"][k], nd["results"][k]
            for f in ("classes", "mixed_classes", "mixed_positions", "mixed_detail"):
                if a[f] != b[f]:
                    fails.append(f"q{q} {k} field {f} py!=node")
        for key, v in py["mechanism_E_mixed"].items():
            nv = nd["mechanism_E_mixed"].get(key)
            if nv is None:
                fails.append(f"q{q} mechanism key {key} missing in node")
                continue
            for g, d in v.items():
                if g == "witness":
                    continue
                if dict(d["childG_multisets"]) != nv.get(g, {}):
                    fails.append(f"q{q} mechanism {key} g={g} mismatch")
        # V2 (cross-engine scalars)
        for f in ("cone_size", "maximal_counts", "submask_work", "max_g", "lines"):
            if py[f] != nd[f]:
                fails.append(f"q{q} scalar {f} py!=node")
        # scratch byte-equality of the JSON outputs
        sc = load(f"{scratch}/shallow_q{q}.json")
        if py != sc:
            fails.append(f"q{q} python out != scratch")
        scn = load(f"{scratch}/node_q{q}.json")
        if nd != scn:
            fails.append(f"q{q} node out != scratch")
        # V5
        if not py["sechist_fn_of_kM"] or not nd["sechist_fn_of_kM"]:
            fails.append(f"q{q} sechist_fn_of_kM false")
        if py["results"]["E_kM_sechist"]["classes"] != py["results"]["kM"]["classes"]:
            fails.append(f"q{q} E classes != kM classes")
        if py["results"]["E_kM_sechist"]["mixed_positions"] != py["results"]["kM"]["mixed_positions"]:
            fails.append(f"q{q} E mixed != kM mixed")
        # V6
        if py["results"]["I_kM_childProfile"]["mixed_classes"] != 0:
            fails.append(f"q{q} key I has mixed classes")

    # V2/V3/V4 against published K1404 kit (q=11)
    py = load(f"{outdir}/shallow_q11.json")
    l2 = load(pub_l2)
    ref = load(pub_ref)
    if py["cone_size"] != l2["cone_size"] or py["cone_size"] != ref["cone_size"]:
        fails.append("q11 cone_size != published")
    if py["maximal_counts"] != ref["maximal_counts"]:
        fails.append("q11 maximal_counts != published refined")
    if py["submask_work"] != ref["submask_work"]:
        fails.append("q11 submask_work != published refined")
    if py["max_g"] != ref["max_g"]:
        fails.append("q11 max_g != published refined")
    h, a = py["results"]["H_kM_sechist_profile"], l2["results"]["A_kM_profile"]
    if (h["classes"], h["mixed_classes"], h["mixed_positions"]) != (a["classes"], a["mixed_classes"], a["mixed_positions"]):
        fails.append("q11 H != published A (counts)")
    hm = sorted(tuple(sorted(v.items())) for v in h["mixed_detail"].values())
    am = sorted(tuple(sorted((str(g), c) for g, c in v.items())) for v in a["mixed_detail"].values())
    if hm != am:
        fails.append("q11 H != published A (per-class counts)")
    mykeys = {(k.split("|")[0], k.split("|")[1], k.split("|")[3]) for k in h["mixed_detail"]}
    pubkeys = {(k.split("|")[0], k.split("|")[1], k.split("|")[2]) for k in a["mixed_detail"]}
    if mykeys != pubkeys:
        fails.append("q11 H (k,M,profile) triples != published A")
    g, b = py["results"]["G_kM_sechist_childM"], l2["results"]["B_kM_childM"]
    if g["classes"] != b["classes"]:
        fails.append("q11 G classes != published B classes")
    gm = {tuple(sorted(v.items())): sum(v.values()) for v in g["mixed_detail"].values()}
    bm = {tuple(sorted(v.items())): sum(v.values()) for v in b["mixed_detail"].values()}
    if gm != bm:
        fails.append("q11 G mixed != published B mixed")

    # V7 obstacle
    ob = load(f"{outdir}/obstacle_q11.json")
    if ob["counts"] != {"1": 90, "2": 270}:
        fails.append(f"obstacle counts {ob['counts']}")
    if ob["detail"]["child_profiles_total"] != 147:
        fails.append("obstacle child_profiles_total != 147")
    if ob["detail"]["child_profiles_separating"] != 124:
        fails.append("obstacle separating != 124")
    if ob["detail"]["1"]["children_G_histogram"] != {"0": 1470, "3": 2100}:
        fails.append("obstacle G=1 children histogram")
    if ob["detail"]["2"]["children_G_histogram"] != {"0": 3600, "1": 1140, "3": 5940}:
        fails.append("obstacle G=2 children histogram")

    print(json.dumps({"checks": "V1..V7", "fails": fails}, sort_keys=True))
    if fails:
        sys.exit(1)
    print("VERIFY-PASS")

if __name__ == "__main__":
    main()
