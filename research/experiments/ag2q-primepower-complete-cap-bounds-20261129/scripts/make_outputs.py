#!/usr/bin/env python3
"""Assemble calibration.json and verify_witnesses.json for the prime-power
complete-cap kit. Runs the C census (gfcap) and the independent Python
verifier (gf_verify.py) on (a) the new prime-power witnesses and (b) the
published witnesses of K1412 (q=7,11,13 prime) and K1410 (q=16), the latter
also pinning the published GF(16) encoding as F2[t]/(t^4+t+1) poly-basis
digits. Deterministic: no timestamps, fixed ordering."""
import json, subprocess, sys, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
GFCAP = os.path.join(ROOT, "gfcap")

WITNESSES = {
    "q25_k12": {"p": 5, "e": 2, "mod": "2,0,1", "q": 25, "k": 12,
        "ids": [28, 106, 120, 160, 197, 271, 287, 386, 415, 478, 584, 623]},
    "q27_k12": {"p": 3, "e": 3, "mod": "1,2,0,1", "q": 27, "k": 12,
        "ids": [129, 187, 190, 227, 240, 282, 295, 309, 449, 463, 489, 615]},
    "q27_k13": {"p": 3, "e": 3, "mod": "1,2,0,1", "q": 27, "k": 13,
        "ids": [19, 121, 194, 225, 232, 274, 409, 424, 476, 496, 604, 681, 691]},
    "q32_k14": {"p": 2, "e": 5, "mod": "1,0,1,0,0,1", "q": 32, "k": 14,
        "ids": [37, 40, 151, 271, 298, 329, 463, 491, 503, 544, 617, 706, 787, 930]},
    "q32_k15": {"p": 2, "e": 5, "mod": "1,0,1,0,0,1", "q": 32, "k": 15,
        "ids": [38, 48, 102, 132, 143, 205, 271, 323, 514, 587, 657, 691, 706, 846, 909]},
}

# All published witnesses have full secant direction coverage (q+1 directions),
# so each transfers to a PG(2,q) complete k-arc upper bound via D2. The
# mechanism is kept explicit in case a future witness without full coverage
# is added (such a witness only bounds AG(2,q), not PG(2,q)).
EXPECT_ALL_DIRS = {"q25_k12": True, "q27_k12": True, "q27_k13": True,
                   "q32_k14": True, "q32_k15": True}

# published calibration witnesses: K1412 (prime q, results.json of that kit) and
# K1410 q16 9-cap (B&B witness), encoding-sensitive.
CALIBRATION = {
    "K1412_q7_k6":  {"p": 7, "e": 1, "mod": "0,1", "q": 7, "k": 6,
        "ids": [0, 1, 7, 8, 17, 18]},
    "K1412_q11_k7": {"p": 11, "e": 1, "mod": "0,1", "q": 11, "k": 7,
        "ids": [18, 34, 35, 48, 90, 117, 118]},
    "K1412_q13_k8": {"p": 13, "e": 1, "mod": "0,1", "q": 13, "k": 8,
        "ids": [4, 110, 112, 117, 126, 152, 157, 160]},
    "K1410_q16_k9": {"p": 2, "e": 4, "mod": "1,1,0,0,1", "q": 16, "k": 9,
        "ids": [0, 1, 16, 17, 36, 40, 70, 133, 138]},
}

def census(w):
    cmd = [GFCAP, str(w["p"]), str(w["e"]), w["mod"], "census", str(w["k"])] + [str(i) for i in w["ids"]]
    r = subprocess.run(cmd, capture_output=True, text=True, check=True)
    lines = r.stdout.strip().split("\n")
    d = {}
    for kv in lines[0].split()[1:]:
        key, val = kv.split("=")
        d[key] = int(val)
    res = {}
    for kv in lines[1].split()[1:]:
        key, val = kv.split("=")
        res[key] = (val == "yes")
    d["result"] = res
    return d

def pyverify(w):
    cmd = ["python3", os.path.join(HERE, "gf_verify.py"), str(w["p"]), str(w["e"]),
           w["mod"], str(w["k"]), json.dumps(w["ids"])]
    r = subprocess.run(cmd, capture_output=True, text=True, check=True)
    return json.loads(r.stdout)

def main():
    out = {}
    for name, w in WITNESSES.items():
        out[name] = {"params": {kk: w[kk] for kk in ("p", "e", "mod", "q", "k")},
                     "ids": w["ids"], "census_c": census(w), "verify_python": pyverify(w)}
    with open(os.path.join(ROOT, "out", "verify_witnesses.json"), "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
        f.write("\n")
    cal = {}
    for name, w in CALIBRATION.items():
        cal[name] = {"params": {kk: w[kk] for kk in ("p", "e", "mod", "q", "k")},
                     "ids": w["ids"], "census_c": census(w), "verify_python": pyverify(w)}
    with open(os.path.join(ROOT, "out", "calibration.json"), "w") as f:
        json.dump(cal, f, indent=1, sort_keys=True)
        f.write("\n")
    # consistency gate: both implementations must agree on cap/complete/all_dirs
    for name, rec in list(out.items()) + list(cal.items()):
        c, v = rec["census_c"]["result"], rec["verify_python"]
        assert c["cap"] and v["cap"], f"{name}: cap"
        assert c["complete"] and v["complete"], f"{name}: complete"
        assert c["all_dirs"] == v["all_dirs"], f"{name}: all_dirs agreement"
        assert c["all_dirs"] == EXPECT_ALL_DIRS.get(name, True), f"{name}: all_dirs expected value"
        assert rec["census_c"]["sec"] == v["sec"] and rec["census_c"]["tan"] == v["tan"], f"{name}: counts"
    print("GATE-OK both implementations agree on all witnesses and calibration")

if __name__ == "__main__":
    main()
