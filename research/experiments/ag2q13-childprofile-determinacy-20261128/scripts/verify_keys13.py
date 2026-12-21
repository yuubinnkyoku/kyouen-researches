#!/usr/bin/env python3
"""verify_keys13.py — fail-closed verification for the ag2q13-childprofile kit.

Gates (all must PASS; any mismatch -> exit 1):
  V1  q=5,7,9,11: all 12 key partitions (classes / mixed_classes /
      mixed_positions) match the published K1405 kit outputs
      (shallow_q{q}.json for the 8 py keys; node_q11.json for all 12 at q=11).
  V2  q=5,7,9,11: cone_size / max_g / cone_maximal_counts match the published
      AG(2,q) spectrum kit (cone_ag2q{q}_py.json).
  V3  q=13: cone_size / max_g / cone_maximal_counts / positions_by_k_g /
      signature_g / mixed_signatures / uniform_parity_violations match the
      published q13 spectrum kit node2 output (cone_ag2q13_node2.json).
  V4  q=13: key results match the pre-registered declaration values.
  V5  all q: profile_bruteforce_violations == 0,
      profile_divisibility_violations == 0, profile_bruteforce_missing == 0,
      sechist_formula_mismatches == 0, uniform_parity_violations == 0.
  V6  submask_work matches the pre-registered declaration values.

Usage: verify_keys13.py <kitdir>
"""
import json
import os
import sys

FAIL = []

def chk(cond, name):
    if cond:
        print(f"PASS {name}")
    else:
        print(f"FAIL {name}")
        FAIL.append(name)

def load(p):
    with open(p) as f:
        return json.load(f)

def keys3(v):
    return (v["classes"], v["mixed_classes"], v["mixed_positions"])

def main():
    kd = sys.argv[1]
    pub = os.path.join(kd, "calibration")
    out = os.path.join(kd, "out")

    # pre-registered declaration values (q=13, from the disclosed scratch run)
    DECL13 = {
        "kM": (93, 33, 1589600),
        "E_kM_sechist": (93, 33, 1589600),
        "F_k_sechist": (12, 9, 10845078),
        "G_kM_sechist_childM": (1599, 94, 115020),
        "H_kM_sechist_profile": (2539, 264, 886852),
        "I_kM_childProfile": (5134, 0, 0),
        "J_kM_childM_childProfile": (5134, 0, 0),
        "K1_k_childProfile": (5134, 0, 0),
        "K2_M_childProfile": (5132, 2, 904344),
        "K3_childProfile": (5126, 2, 904344),
        "K4_kM_childProfileSet": (4908, 0, 0),
        "K5_kM_childMP": (5134, 0, 0),
    }
    DECL13_AUX = {"cone_size": 10845290, "max_g": 5, "distinct_profiles": 2508,
                  "distinct_M": 46, "submask_work": 139215232}

    for q in (5, 7, 9, 11):
        mine = load(os.path.join(out, f"cq{q}.json"))
        pubpy = load(os.path.join(pub, f"shallow_q{q}.json"))
        # V1 py keys
        ok = all(keys3(mine["results"][k]) == keys3(pubpy["results"][k])
                 for k in pubpy["results"])
        chk(ok, f"V1a q={q} py shallow keys ({len(pubpy['results'])} keys)")
        # V2
        conepy = load(os.path.join(pub, f"cone_ag2q{q}_py.json"))
        ok = (mine["cone_size"] == conepy["cone_size"]
              and mine["max_g"] == conepy["max_g"]
              and {int(k): v for k, v in mine["cone_maximal_counts"].items()}
              == {int(k): v for k, v in conepy["cone_maximal_counts"].items()})
        chk(ok, f"V2 q={q} cone base stats")
        # V5
        ok = (mine["profile_bruteforce_violations"] == 0
              and mine["profile_divisibility_violations"] == 0
              and mine["profile_bruteforce_missing"] == 0
              and mine["sechist_formula_mismatches"] == 0
              and mine["uniform_parity_violations"] == 0)
        chk(ok, f"V5 q={q} profile/parity/sechist gates")

    # q=11 node cross (all 12 keys)
    mine = load(os.path.join(out, "cq11.json"))
    node11 = load(os.path.join(pub, "node_q11.json"))
    ok = all(keys3(mine["results"][k]) == keys3(node11["results"][k])
             for k in node11["results"])
    chk(ok, "V1b q=11 node cross (12 keys)")

    # q=13
    m13 = load(os.path.join(out, "cq13.json"))
    pub13 = load(os.path.join(pub, "cone_ag2q13_node2.json"))
    ok = (m13["cone_size"] == pub13["cone_size"]
          and m13["max_g"] == pub13["max_g"]
          and {int(k): v for k, v in m13["cone_maximal_counts"].items()}
          == {int(k): v for k, v in pub13["cone_maximal_counts"].items()})
    chk(ok, "V3a q=13 cone base stats vs published node2")
    chk(m13["positions_by_k_g"] == pub13["positions_by_k_g"], "V3b q=13 positions_by_k_g")
    chk(m13["signature_g"] == pub13["signature_g"], "V3c q=13 signature_g exact")
    chk(m13["mixed_signatures"] == pub13["mixed_signatures"], "V3d q=13 mixed_signatures")
    chk(m13["uniform_parity_violations"] == pub13["uniform_parity_violations"] == 0,
        "V3e q=13 parity 0")
    # V4
    ok = all(keys3(m13["results"][k]) == DECL13[k] for k in DECL13)
    chk(ok, "V4 q=13 keys match declaration")
    ok = all(m13[k] == v for k, v in DECL13_AUX.items())
    chk(ok, "V6 q=13 aux values match declaration")
    # V5 q13
    ok = (m13["profile_bruteforce_violations"] == 0
          and m13["profile_divisibility_violations"] == 0
          and m13["profile_bruteforce_missing"] == 0
          and m13["uniform_parity_violations"] == 0)
    chk(ok, "V5 q=13 profile gates")

    print()
    if FAIL:
        print(f"VERIFY-FAIL: {len(FAIL)} gate(s) failed: {FAIL}")
        return 1
    print("VERIFY-PASS: all gates passed")
    return 0

if __name__ == "__main__":
    sys.exit(main())
