#!/usr/bin/env python3
# gen_x23_records.py — X2（出版verify_witness.py再実行）と X3（独立検証器）
# の機械可読JSON記録を生成する。両者のstdoutを丸ごと記録する。
import json, subprocess, sys
from datetime import datetime, timezone

def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

KIT = "/home/user/kit1415z"
XC = "/home/user/kit1415z-xcheck"

witnesses = [
    ("cal_(7,7)@14", 7, 7, 14, [0, 1, 5, 8, 9, 19, 20, 24, 26, 28, 38, 39, 41, 42]),
    ("ext88_(8,8)@15", 8, 8, 15, [0, 1, 5, 9, 10, 21, 22, 23, 27, 29, 32, 43, 44, 48, 60]),
    ("k2_8x8_15_(8,8)@15", 8, 8, 15, [0, 1, 9, 13, 17, 23, 29, 38, 39, 40, 42, 52, 55, 56, 59]),
    ("cp5_(8,9)@17", 8, 9, 17, [0, 2, 3, 15, 17, 20, 26, 33, 37, 43, 45, 46, 58, 61, 62, 64, 68]),
]
controls = [
    ("ctrl_unit_square", 2, 2, [(0, 0), (0, 1), (1, 0), (1, 1)]),
    ("ctrl_2x3_rect", 3, 2, [(0, 0), (0, 1), (2, 0), (2, 1)]),
]

# X2: published verify_witness.py (integer determinant), rerun in this env
x2 = {"check": "X2_published_witness_rerun", "ts": now(), "verifier": "scripts/verify_witness.py (published kit)", "runs": {}}
for name, a, b, T, w in witnesses:
    r = subprocess.run([sys.executable, KIT + "/scripts/verify_witness.py", str(a), str(b), str(T), json.dumps(w)],
                       capture_output=True, text=True)
    x2["runs"][name] = {"rc": r.returncode, "stdout": r.stdout.strip()}
for name, a, b, pts in controls:
    w = [y * b + x if False else x + y * b for (x, y) in pts]  # index = x + y*b? verify below
    # verify_witness.py uses idx -> (i//b, i%b) i.e. x=i//b, y=i%b => idx = x*b + y
    w = [x * b + y for (x, y) in pts]
    r = subprocess.run([sys.executable, KIT + "/scripts/verify_witness.py", str(a), str(b), str(4), json.dumps(w)],
                       capture_output=True, text=True)
    x2["runs"][name] = {"rc": r.returncode, "stdout": r.stdout.strip()}
ok_w = all("WITNESS-OK" in v["stdout"] for k, v in x2["runs"].items() if not k.startswith("ctrl_"))
ok_c = all("WITNESS-INVALID" in v["stdout"] for k, v in x2["runs"].items() if k.startswith("ctrl_"))
x2["result"] = "PASS" if ok_w and ok_c else "FAIL"
json.dump(x2, open(XC + "/output/x2_published_witness_rerun.json", "w"), indent=1)
print("X2:", x2["result"])

# X3: independent third implementation (Fraction circumcenter + cross-product collinearity)
x3 = {"check": "X3_indep_witness_thirdimpl", "ts": now(), "verifier": "indep_witness_check.py (this kit, zero shared code)", "runs": {}}
r = subprocess.run([sys.executable, XC + "/indep_witness_check.py"], capture_output=True, text=True)
x3["stdout"] = r.stdout
x3["rc"] = r.returncode
x3["result"] = "PASS" if "INDEP-WITNESS-RESULT: ALL-OK" in r.stdout and r.returncode == 0 else "FAIL"
json.dump(x3, open(XC + "/output/x3_indep_witness.json", "w"), indent=1)
print("X3:", x3["result"])
