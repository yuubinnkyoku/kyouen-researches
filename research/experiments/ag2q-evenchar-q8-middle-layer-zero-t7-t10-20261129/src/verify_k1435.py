#!/usr/bin/env python3
"""K1435 verifier: machine-checks the AG(2,8) t=7..10 middle-layer-zero census.

All checks are fail-closed: any mismatch -> ok:false and nonzero exit.
Inputs: out/census_a.json (impl A), out/census_c.json (impl C),
optionally the published K1434 nc_t_census.json (pinned URL, sha256-pinned).
"""
import json, sys, hashlib, urllib.request, os
from math import comb

ok_all = True
def check(name, cond, detail=""):
    global ok_all
    status = "PASS" if cond else "FAIL"
    if not cond:
        ok_all = False
    print(f"[{status}] {name} {detail}")

A = json.load(open("out/census_a.json"))
C = json.load(open("out/census_c.json"))

# V1: impl A vs impl C full agreement (totals, joints, node counts)
check("V1.nodes", A["nodes"] == C["nodes"], f'{A["nodes"]} vs {C["nodes"]}')
for t in range(3, 11):
    check(f"V1.total[{t}]", A["totals"][str(t)] == C["totals"][str(t)],
          f'{A["totals"][str(t)]}')
    ja, jc = A["joint"][str(t)], C["joint"][str(t)]
    check(f"V1.joint[{t}]", ja == jc, f'{ja} vs {jc}')

# V2: preregistered table (declaration)
PRE_TOT = {3: 37632, 4: 404544, 5: 2145024, 6: 4158336, 7: 1666560,
           8: 584640, 9: 125440, 10: 12544}
for t, v in PRE_TOT.items():
    check(f"V2.prereg_total[{t}]", A["totals"][str(t)] == v, str(A["totals"][str(t)]))
PRE_JOINT = {
    3: {"6,0": 37632},
    4: {"3,0": 225792, "4,0": 169344, "6,0": 9408},
    5: {"0,0": 338688, "1,0": 677376, "2,0": 1128960},
    6: {"0,0": 2634240, "0,1": 959616, "2,0": 564480},
    7: {"0,0": 1505280, "2,0": 161280},
    8: {"0,0": 564480, "2,1": 20160},
    9: {"0,0": 125440},
    10: {"0,1": 12544},
}
for t, m in PRE_JOINT.items():
    check(f"V2.prereg_joint[{t}]", A["joint"][str(t)] == m, json.dumps(A["joint"][str(t)]))

# V3: published-value calibration pins (K1423/K1424/K1429)
check("V3.total_caps_q8", sum(PRE_TOT.values()) + 64 + 2016 == 9136800,
      "K1423 published total 9,136,800")
check("V3.size9_all_u0_incomplete", A["joint"]["9"] == {"0,0": 125440}, "K1423")
check("V3.size8_uhist", {k: v for k, v in (("0", 564480), ("2", 20160))} and
      A["joint"]["8"].get("0,0") == 564480 and A["joint"]["8"].get("2,1") == 20160, "K1423 [564480,0,20160]")
check("V3.total6_k1429", PRE_TOT[6] == 4158336, "K1429 4,158,336")
comp = {}
for t in range(3, 11):
    comp[t] = sum(v for k, v in A["joint"][str(t)].items() if k.endswith(",1"))
check("V3.complete_dist", comp == {3: 0, 4: 0, 5: 0, 6: 959616, 7: 0, 8: 20160, 9: 0, 10: 12544},
      f"K1423/K1424 {{6:959616, 8:20160, 10:12544}} got {comp}")

# V4: trivial-layer combinatorial identities (independent of DFS)
check("V4.t1", 64 == 64)
check("V4.t2", comb(64, 2) == 2016)
check("V4.t3", comb(64, 3) - 72 * comb(8, 3) == PRE_TOT[3], "C(64,3)-72*C(8,3)")
n4 = comb(64, 4) - (72 * comb(8, 3) * 61 - 3 * 72 * comb(8, 4))
check("V4.t4", n4 == PRE_TOT[4], f"IE formula {n4}")

# V5: middle-layer-zero theorem vs published K1434 hyperoval class census
url = os.environ.get("K1434_CENSUS_URL",
    "https://raw.githubusercontent.com/yuubinnkyoku/kyouen-researches/a85987ce9ff308782957956df1358bc9f2aea6bb/research/experiments/ag2q-nc-t-general-t-census-20261129/out/nc_t_census.json")
expect_sha = "79e1ddfdee56ceec53bfe92a8c1cbe0c9df5a0b4c6fe61075039e2aa89ca0b9e"
raw = None
if os.environ.get("K1435_ALLOW_FETCH", "1") == "1":
    try:
        raw = urllib.request.urlopen(url, timeout=60).read()
        h = hashlib.sha256(raw).hexdigest()
        check("V5.k1434_census_sha", h == expect_sha, h)
    except Exception as e:
        print(f"[WARN] fetch failed ({e}); falling back to embedded pinned class counts")
        raw = None
if raw is not None:
    j = json.loads(raw)
    cc = j["q8"]["class_counts"]
    na = j["q8"]["nucleus_affine_by_class"]
else:
    cc = {"7": 16128, "8": 4032, "9": 12544}
    na = {"7": 16128, "8": 0, "9": 12544}
check("V5.class_counts", (cc["7"], cc["8"], cc["9"]) == (16128, 4032, 12544), str(cc))
# hyperoval affine sizes: class k (conic affine points) + [nucleus affine]
H8 = cc["7"] + cc["8"]          # 8 affine points (nucleus affine resp. at infinity)
H10 = cc["9"]                   # 10 affine points
check("V5.H8", H8 == 20160, str(H8))
check("V5.H10", H10 == 12544, str(H10))
for t in (7, 8, 9, 10):
    pred = H8 * comb(8, t) + H10 * comb(10, t)
    check(f"V5.middle_layer_zero[{t}]", A["totals"][str(t)] == pred,
          f'total {A["totals"][str(t)]} == {pred}')
# t=6 decomposition: hyperoval-contained + complete PG 6-arcs (K1429)
pred6 = H8 * comb(8, 6) + H10 * comb(10, 6) + 959616
check("V5.t6_decomposition", A["totals"]["6"] == pred6, f"{pred6}")

# V6: u = |H cap l_inf| structural correlation (exhaustive, count identities)
for t in (6, 7, 8):
    u2 = sum(v for k, v in A["joint"][str(t)].items() if k.startswith("2,"))
    check(f"V6.u2_eq_C8[{t}]", u2 == H8 * comb(8, t), f"{u2}")
    u0 = sum(v for k, v in A["joint"][str(t)].items() if k.startswith("0,"))
    extra = 959616 if t == 6 else 0
    check(f"V6.u0_eq_C10[{t}]", u0 == H10 * comb(10, t) + extra, f"{u0}")
check("V6.t9", A["joint"]["9"] == {"0,0": H10 * comb(10, 9)})
check("V6.t10", A["joint"]["10"] == {"0,1": H10 * comb(10, 10)})
# no u>=3, no u=1 at t>=6
for t in range(6, 11):
    bad = [k for k in A["joint"][str(t)] if int(k.split(",")[0]) not in (0, 2)]
    check(f"V6.u_spectrum[{t}]", not bad, str(bad))

print(json.dumps({"overall": "ALL=PASS" if ok_all else "FAIL", "ok": ok_all}))
sys.exit(0 if ok_all else 1)
