#!/usr/bin/env python3
"""verify_even.py — fail-closed verification for the ag2q-evenchar cone kit.

Gates (all must PASS; any mismatch -> exit 1):
  V1  odd-q calibration: fresh C outputs cq5/cq7/cq9 and deg5/deg7/deg9 match
      the PUBLISHED K1407 kit outputs (calibration/) on every field except
      "impl" (the even-char engine introduces no change on odd q).
  V2  fresh C outputs == disclosed scratch (pre-registered) values for q=4,8
      (main and degenerate modes).
  V3  independent implementation: py_cone_even.py outputs match the C outputs
      on every comparable field at q=4,5,7,8,9 (q=9 py uses an independent
      GF(9) element encoding).
  V4  cone invariance at q=4,8: the F2-triangle runs reproduce all game
      statistics; M/profile multisets agree as sorted multisets.
  V5  parity collapse law at q=4,8: positions_by_k_g has a single Grundy value
      per k and it equals k mod 2 (both C and py); py minM_parity_violations==0
      at q=4,8 and >0 at q=5,7,9 (odd-q contrast).
  V6  fail-closed gates: profile brute-force/divisibility/missing == 0,
      uniform parity violations == 0, sechist formula mismatches == 0 in all
      fresh C and py outputs.
  V7  degenerate census at q=4,8: exact group tables; zero k-collisions
      (no (profile,nc) group carries two different k).
  V8  all 12 keys pure (0 mixed classes/positions) at q=4,8.
  V9  board-wide census: AG(2,4) maximal caps {4:120,6:48} all even;
      AG(2,8) {6:959616,8:20160,10:12544} all even; AG(2,8) caps_total
      == 9136801 == published K1300 anchor.

Usage: verify_even.py <kitdir>
"""
import json
import os
import sys

FAIL = []


def chk(cond, name):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        FAIL.append(name)


def load(p):
    with open(p) as f:
        return json.load(f)


def keys3(v):
    return (v["classes"], v["mixed_classes"], v["mixed_positions"])


def cfields(d):
    return {k: v for k, v in d.items() if k != "impl"}


def main():
    kd = sys.argv[1]
    out = os.path.join(kd, "out")
    cal = os.path.join(kd, "calibration")

    # V1 odd-q calibration vs published K1407 kit outputs
    for q in (5, 7, 9):
        a = load(os.path.join(out, f"cq{q}.json"))
        b = load(os.path.join(cal, f"cq{q}.json"))
        chk(cfields(a) == cfields(b), f"V1a q={q} C output == published K1407 cq{q} (all fields but impl)")
        a = load(os.path.join(out, f"deg{q}.json"))
        b = load(os.path.join(cal, f"deg{q}.json"))
        chk(cfields(a) == cfields(b), f"V1b q={q} C degen output == published K1407 deg{q}")

    # V2 pre-registered values for q=4,8
    PRE = {
        4: {"cone_size": 16, "max_g": 1,
            "cone_maximal_counts": {"4": 1, "6": 2},
            "positions_by_k_g": {"3": {"1": 1}, "4": {"0": 7}, "5": {"1": 6}, "6": {"0": 2}},
            "submask_work": 18},
        8: {"cone_size": 5564, "max_g": 1,
            "cone_maximal_counts": {"6": 510, "8": 30, "10": 40},
            "positions_by_k_g": {"3": {"1": 1}, "4": {"0": 43}, "5": {"1": 570},
                                 "6": {"0": 2210}, "7": {"1": 1550}, "8": {"0": 870},
                                 "9": {"1": 280}, "10": {"0": 40}},
            "submask_work": 10160},
    }
    KEYPRE = {
        4: {"kM": (5, 0, 0), "E_kM_sechist": (5, 0, 0), "F_k_sechist": (4, 0, 0),
            "G_kM_sechist_childM": (5, 0, 0), "H_kM_sechist_profile": (5, 0, 0),
            "I_kM_childProfile": (5, 0, 0), "J_kM_childM_childProfile": (5, 0, 0),
            "K1_k_childProfile": (5, 0, 0), "K2_M_childProfile": (5, 0, 0),
            "K3_childProfile": (4, 0, 0), "K4_kM_childProfileSet": (5, 0, 0),
            "K5_kM_childMP": (5, 0, 0)},
        8: {"kM": (13, 0, 0), "E_kM_sechist": (13, 0, 0), "F_k_sechist": (8, 0, 0),
            "G_kM_sechist_childM": (16, 0, 0), "H_kM_sechist_profile": (16, 0, 0),
            "I_kM_childProfile": (16, 0, 0), "J_kM_childM_childProfile": (16, 0, 0),
            "K1_k_childProfile": (16, 0, 0), "K2_M_childProfile": (16, 0, 0),
            "K3_childProfile": (14, 0, 0), "K4_kM_childProfileSet": (14, 0, 0),
            "K5_kM_childMP": (16, 0, 0)},
    }
    DEGPRE = {
        4: {(tuple([0, 0, 1]), 2, 4): {"0": 6}},
        8: {(tuple([3, 0, 1, 0, 1]), 24, 4): {"0": 1},
            (tuple([0, 0, 1, 0, 0]), 2, 6): {"0": 300},
            (tuple([0, 0, 0, 0, 1]), 2, 8): {"0": 840},
            (tuple([0, 0, 0, 0, 1]), 3, 7): {"1": 1400},
            (tuple([0, 0, 0, 0, 1]), 4, 6): {"0": 1400}},
    }
    for q in (4, 8):
        a = load(os.path.join(out, f"cq{q}.json"))
        ok = all(a[k] == v for k, v in PRE[q].items())
        chk(ok, f"V2a q={q} pre-registered cone/key aux values")
        ok = all(keys3(a["results"][k]) == v for k, v in KEYPRE[q].items())
        chk(ok, f"V2b q={q} pre-registered 12-key (classes,mixed,mixedpos)")
        # degenerate census exact
        d = load(os.path.join(out, f"deg{q}.json"))
        groups = {}
        for k, v in d["degenerate_children_profile"].items():
            pid, nc, kk = (int(t) for t in k.split("|"))
            pv = tuple(d["profile_vectors"][pid])
            groups[(pv, nc, kk)] = {g: c for g, c in v.items() if g != "witness"}
        chk(groups == DEGPRE[q], f"V2c q={q} degenerate census exact (group tables)")

    # V3 py cross-implementation
    for q in (4, 5, 7, 8, 9):
        a = load(os.path.join(out, f"pycq{q}.json"))
        b = load(os.path.join(out, f"cq{q}.json"))
        fields = ["cone_size", "max_g", "cone_maximal_counts", "positions_by_k_g",
                  "submask_work", "uniform_parity_violations",
                  "signature_g", "mixed_signatures"]
        ok = all(a[f] == b[f] for f in fields)
        ok = ok and all(keys3(a["results"][k]) == keys3(b["results"][k])
                        for k in b["results"])
        ok = ok and sorted(map(tuple, a["profile_vectors"])) == sorted(map(tuple, b["profile_vectors"]))
        ok = ok and sorted(a["M_bitmasks"]) == sorted(b["M_bitmasks"])
        chk(ok, f"V3 q={q} py independent impl matches C on all fields")

    # V4 cone invariance (F2)
    for q, f2 in ((4, "cq4F2"), (8, "cq8F2")):
        a = load(os.path.join(out, f"{f2}.json"))
        b = load(os.path.join(out, f"cq{q}.json"))
        fields = ["cone_size", "max_g", "cone_maximal_counts", "positions_by_k_g",
                  "results", "signature_g", "mixed_signatures",
                  "uniform_parity_violations"]
        ok = all(a[f] == b[f] for f in fields)
        ok = ok and sorted(map(tuple, a["profile_vectors"])) == sorted(map(tuple, b["profile_vectors"]))
        ok = ok and sorted(a["M_bitmasks"]) == sorted(b["M_bitmasks"])
        chk(ok, f"V4 q={q} F2-triangle cone invariance (stats + sorted multisets)")

    # V5 parity collapse law
    for q in (4, 8):
        for impl, fn in (("C", f"cq{q}.json"), ("py", f"pycq{q}.json")):
            a = load(os.path.join(out, fn))
            pkg = a["positions_by_k_g"]
            ok = all(len(v) == 1 and int(next(iter(v))) == (int(k) % 2)
                     for k, v in pkg.items())
            chk(ok, f"V5 q={q} {impl} G(S)=k mod 2 for every k")
        p = load(os.path.join(out, f"pycq{q}.json"))
        chk(p["minM_parity_violations"] == 0, f"V5 q={q} py minM-parity violations == 0")
    viol = {q: load(os.path.join(out, f"pycq{q}.json"))["minM_parity_violations"] for q in (5, 7, 9)}
    chk(viol == {5: 7, 7: 30, 9: 4365}, f"V5 odd-q contrast minM violations == {viol}")

    # V6 fail-closed gates
    for q in (4, 5, 7, 8, 9):
        a = load(os.path.join(out, f"cq{q}.json"))
        ok = (a["profile_bruteforce_violations"] == 0
              and a["profile_divisibility_violations"] == 0
              and a["profile_bruteforce_missing"] == 0
              and a["uniform_parity_violations"] == 0
              and a["sechist_formula_mismatches"] == 0)
        chk(ok, f"V6a q={q} C fail-closed gates (brute/div/missing/parity/sechist)")
        p = load(os.path.join(out, f"pycq{q}.json"))
        chk(p["uniform_parity_violations"] == 0 and p["sechist_formula_mismatches"] == 0,
            f"V6b q={q} py fail-closed gates (parity/sechist)")
    for q in (4, 5, 7, 8, 9):
        d = load(os.path.join(out, f"deg{q}.json"))
        chk(d["profile_bruteforce_violations"] == 0 and d["profile_divisibility_violations"] == 0,
            f"V6c q={q} degen-mode brute/div gates")

    # V7 degenerate k-collision census at q=4,8 (zero k-collisions)
    for q in (4, 8):
        d = load(os.path.join(out, f"deg{q}.json"))
        bypnc = {}
        for k, v in d["degenerate_children_profile"].items():
            pid, nc, kk = (int(t) for t in k.split("|"))
            bypnc.setdefault((tuple(d["profile_vectors"][pid]), nc), set()).add(kk)
        chk(all(len(s) == 1 for s in bypnc.values()),
            f"V7 q={q} degenerate (profile,nc) groups have a single k (zero k-collisions)")

    # V8 all 12 keys pure at q=4,8
    for q in (4, 8):
        a = load(os.path.join(out, f"cq{q}.json"))
        ok = all(v["mixed_classes"] == 0 and v["mixed_positions"] == 0
                 for v in a["results"].values())
        chk(ok, f"V8 q={q} all 12 keys pure")
        chk(a["mixed_signatures"] == [], f"V8b q={q} zero mixed signatures")

    # V9 board-wide census
    bw4 = load(os.path.join(out, "boardwide_q4.json"))
    bw8 = load(os.path.join(out, "boardwide_q8.json"))
    chk(bw4 == {"impl": "py-boardwide-caps", "q": 4, "caps_total": 1793,
                "maximal_cap_size_census": {"4": 120, "6": 48},
                "all_maximal_caps_even": True}, "V9a AG(2,4) board-wide census")
    chk(bw8["caps_total"] == 9136801
        and bw8["maximal_cap_size_census"] == {"6": 959616, "8": 20160, "10": 12544}
        and bw8["all_maximal_caps_even"], "V9b AG(2,8) board-wide census + K1300 anchor")

    print()
    if FAIL:
        print(f"VERIFY-FAIL: {len(FAIL)} gate(s) failed: {FAIL}")
        return 1
    print("VERIFY-PASS: all gates passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
