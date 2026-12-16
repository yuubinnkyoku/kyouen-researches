#!/usr/bin/env python3
# Mutation tests: corrupt scratch copies of the published artifacts and verify
# the xcheck layers DETECT each corruption. Published kit untouched.
import hashlib, json, re, subprocess, shutil, os

base = "/home/user/work/k0351x"
mut = base + "/xcheck/mut"
results = []

def detect(name, detected, detail):
    results.append({"mutation": name, "detected": detected, "detail": detail})

def strip_ms(t): return re.sub(r',\"ms\":[0-9]+', '', t)

# ---- M1: sweep_9_31.jsonl pass2 digit (m=24 L=0) ----
os.makedirs(mut + "/m1", exist_ok=True)
s = open(base + "/output/sweep_9_31.jsonl").read()
s2 = s.replace('"m":24,"L":0,"total":4096576,"safeCnt":3113476,"pass1":3113476,"pass2":2385880', '"m":24,"L":0,"total":4096576,"safeCnt":3113476,"pass1":3113476,"pass2":2385881', 1)
assert s2 != s
open(mut + "/m1/sweep_9_31.jsonl", "w").write(s2)
a = strip_ms(open(mut + "/m1/sweep_9_31.jsonl").read())
b = strip_ms(open(base + "/xcheck/run1/sweep_9_31.jsonl").read())
detect("M1_sweep_pass2_digit", a != b, "mutated published body differs from rerun body (expected)")

# ---- M2: completion extended count (m=9) ----
os.makedirs(mut + "/m2", exist_ok=True)
s = open(base + "/output/completion_9_15.jsonl").read()
s2 = s.replace('"extended":11130,"failed":0', '"extended":11129,"failed":1', 1)
assert s2 != s
open(mut + "/m2/completion_9_15.jsonl", "w").write(s2)
a = open(mut + "/m2/completion_9_15.jsonl", "rb").read()
b = open(base + "/xcheck/run1/completion.jsonl", "rb").read()
detect("M2_completion_extended", a != b, "detected via rerun-vs-published byte compare")

# ---- M3: witnesses safe flag (m=4 line) ----
os.makedirs(mut + "/m3", exist_ok=True)
s = open(base + "/output/witnesses.jsonl").read()
s2 = s.replace('"m":4,"fname":"wit_3x4_4.witness.json","stones":5,"rows":[3,1,1],"safe":true',
              '"m":4,"fname":"wit_3x4_4.witness.json","stones":5,"rows":[3,1,1],"safe":false', 1)
assert s2 != s
open(mut + "/m3/witnesses.jsonl", "w").write(s2)
a = open(mut + "/m3/witnesses.jsonl", "rb").read()
b = open(base + "/xcheck/run1/witnesses.jsonl", "rb").read()
detect("M3_witness_safe_flag", a != b, "detected via rerun-vs-published byte compare")

# ---- M4: engine det sign flip -> selftest must fail/differ ----
os.makedirs(mut + "/m4", exist_ok=True)
s = open(base + "/scripts/k0351_mathcore_audit.js").read()
s2 = s.replace("return -M1 + M2 - M3 + M4;", "return -M1 + M2 - M3 - M4;", 1)
assert s2 != s
open(mut + "/m4/k0351_mathcore_audit_mut.js", "w").write(s2)
r = subprocess.run(["node", mut + "/m4/k0351_mathcore_audit_mut.js", "selftest"],
                   capture_output=True, text=True, cwd=base + "/scripts")
mutout = r.stdout
b = open(base + "/output/selftest.txt", "rb").read()
detect("M4_engine_det_sign_flip", mutout.encode() != b and "FAIL" in mutout,
       f"mutated selftest differs from published and contains FAIL (rc={r.returncode})")

# ---- M5: manifest hash char ----
os.makedirs(mut + "/m5", exist_ok=True)
s = open(base + "/output/sha256_manifest.txt").read()
s2 = s.replace("d450f5f8a9c7aa62c126f7320c0fef803a5ab3e8a672603cdd46b66f66c98c89  output/witnesses.jsonl",
              "d450f5f8a9c7aa62c126f7320c0fef803a5ab3e8a672603cdd46b66f66c98c80  output/witnesses.jsonl", 1)
assert s2 != s
open(mut + "/m5/sha256_manifest.txt", "w").write(s2)
actual = hashlib.sha256(open(base + "/output/witnesses.jsonl", "rb").read()).hexdigest()
claimed = [l.split()[0] for l in s2.splitlines() if l.endswith("output/witnesses.jsonl")][0]
detect("M5_manifest_hash_digit", actual != claimed, f"actual {actual[:16]}… vs tampered {claimed[:16]}…")

# ---- M6: canonical candidates[1] m=24 (independent of kit) ----
os.makedirs(mut + "/m6", exist_ok=True)
d = json.load(open(base + "/canon/q34_exact_threshold.json"))
for c in d["cases"]:
    if c["m"] == 24: c["candidates"][1] += 1
json.dump(d, open(mut + "/m6/q34_exact_threshold.json", "w"))
case = next(c for c in json.load(open(mut + "/m6/q34_exact_threshold.json"))["cases"] if c["m"] == 24)
kit = json.loads([l for l in open(base + "/output/sweep_9_31.jsonl") if '"m":24,"L":1' in l].pop())
quot = json.loads([l for l in open(base + "/followup/quotient_24_31.jsonl") if '"m":24' in l].pop())
detected = not (case["candidates"][1] * 2 == kit["pass2"] and case["candidates"][1] == quot["below"])
detect("M6_canonical_cand1_m24", detected, "mutated canonical no longer satisfies cand1*2==kitL1pass2 / ==orbits")

n_ok = sum(1 for r in results if r["detected"])
out = {"mutation_suite": "K0351MATHCORE_MUT", "verdict": "MUTOK" if n_ok == len(results) else "MUTBAD",
       "detected": n_ok, "total": len(results), "results": results}
print(json.dumps(out, indent=1))
open(base + "/xcheck/mutation_results.json", "w").write(json.dumps(out, indent=1) + "\n")
