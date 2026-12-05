#!/usr/bin/env python3
"""verify-q6-m10-pairverify-second-host-one-hundred-forty-second-host.py

Second-host verification of the published experiment
research/experiments/q6-m10-s19-perm0-independent-pairverify-20261205/
(commit caaa8302dd, fast lane 2026-12-05): the m=10 Sigma=19 perm0
set-level pairverify (independent Python full enumeration vs the published
dump, 136th host kit 9, md5 c2d09b66271282c66f891fbce80f63d7).

Everything is re-executed live from the published, sha256-pinned scripts
(no result is trusted from the publication alone):
  [0] checksums.txt: every present file matches its pin; enum_pairs.jsonl
      is pinned-not-included by design and must be absent pre-run
  [1] independent catalog calibration m=6..16 (17,24,35,46,61,76,95,114,
      137,162,191) via the published catalog_q6_m10.py
  [2] full independent enumeration 0..52920 (run 1): 2,554,680 solutions,
      enum_pairs sha256/lines/bytes == published pins
  [3] enumeration determinism: run 2 byte-identical to run 1
  [4] pairverify vs the pinned dump: rc 0, stdout byte-identical to the
      published pairverify_result.txt
  [5] constants == published enum_totals.json
  [A] negative control: one tampered per-pair md5  -> pairverify must FAIL
  [B] negative control: truncated dump (1000 lines) -> check [0] must FAIL
  [C] negative control: tampered per-pair count    -> pairverify must FAIL

Usage:
  python3 verify-q6-m10-pairverify-second-host-one-hundred-forty-second-host.py \
      <published_exp_dir> <dump_jsonl> <outdir>

<published_exp_dir> must contain checksums.txt, scripts/{catalog_q6_m10.py,
enumerate_m10_s19_perm0.py, compare_dump.py} and output/{pairverify_result.txt,
enum_totals.json} exactly as published (byte-identity is verified, not
assumed). <dump_jsonl> is the 136th host kit 9 artifact (not re-published;
its md5 is re-verified here before use).

Standard 11x11 empty board, 19 roots, two-stone root {60,27}, third move
{100,108}, and all closure classes (12643, 13758, 14103, 16513) remain
UNKNOWN at all times; this kit consumes no verdict.
"""
import ast
import hashlib
import json
import os
import subprocess
import sys

PUB = os.path.abspath(sys.argv[1])
DUMP = os.path.abspath(sys.argv[2])
OUT = os.path.abspath(sys.argv[3])
os.makedirs(OUT, exist_ok=True)
PY = sys.executable

PIN_ENUM_SHA = "b3254178565d68746ad0e4f4eb7ad60f87dbd2ab6073272cc74365b4ee96ef93"
PIN_ENUM_BYTES = 3790500
PIN_ENUM_LINES = 52920
PIN_RESULT_SHA = "4d792bccc3b61b4d41298c0997199f0c54c5a3fd9711284e0c76ce5fb8e9f619"
PIN_DUMP_MD5 = "c2d09b66271282c66f891fbce80f63d7"
PUB_SOLUTIONS = 2554680
PUB_WITNESS_PAIRS = 34912
PUB_ZERO_PAIRS = 18008
CALIB = {6: 17, 7: 24, 8: 35, 9: 46, 10: 61, 11: 76, 12: 95, 13: 114,
         14: 137, 15: 162, 16: 191}

fails = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + ((" :: " + detail) if detail else ""))
    if not ok:
        fails.append(name)


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def md5_file(p):
    h = hashlib.md5()
    with open(p, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def run(cmd, cwd=None, capture=True):
    r = subprocess.run(cmd, cwd=cwd, capture_output=capture, text=True)
    return r


SCRIPTS = os.path.join(PUB, "scripts")

# ---------- [0] published checksums
pins = {}
with open(os.path.join(PUB, "checksums.txt")) as f:
    for line in f:
        line = line.strip()
        if line:
            sha, rel = line.split(None, 1)
            pins[rel.strip()] = sha
check("[0] checksums.txt entries", len(pins) == 6, f"n={len(pins)}")
for rel, sha in sorted(pins.items()):
    p = os.path.join(PUB, rel)
    if rel == "output/enum_pairs.jsonl":
        check(f"[0] {rel} pinned-not-included (absent pre-run)",
              not os.path.exists(p), "absent" if not os.path.exists(p) else "PRESENT")
        continue
    ok = os.path.exists(p) and sha256_file(p) == sha
    check(f"[0] sha256 {rel}", ok,
          sha256_file(p) if os.path.exists(p) else "missing")

# dump pre-check (external pinned artifact)
check("[0] dump md5 == 136th kit 9 pin", md5_file(DUMP) == PIN_DUMP_MD5,
      md5_file(DUMP))

# ---------- [1] catalog calibration m=6..16
calib_ok = True
for m in range(6, 17):
    r = run([PY, os.path.join(SCRIPTS, "catalog_q6_m10.py"), str(m)], cwd=SCRIPTS)
    d = ast.literal_eval(r.stdout.strip())
    ok = (r.returncode == 0 and d["circles_ge6"] == CALIB[m]
          and d["expected_published"] == CALIB[m])
    calib_ok = calib_ok and ok
    if not ok:
        print(f"  catalog m={m}: {r.stdout.strip()} rc={r.returncode}")
check("[1] independent catalog calibration m=6..16", calib_ok,
      "17,24,35,46,61,76,95,114,137,162,191")

# ---------- [2] full independent enumeration, run 1
enum1 = os.path.join(OUT, "enum_pairs_run1.jsonl")
if os.path.exists(enum1):
    os.remove(enum1)
r1 = run([PY, os.path.join(SCRIPTS, "enumerate_m10_s19_perm0.py"),
          "enum", "0", "52920", enum1], cwd=SCRIPTS)
j1 = json.loads(r1.stdout.strip())
check("[2] enum run 1 stdout", j1 == {"from": 0, "to": 52920,
                                      "solutions": PUB_SOLUTIONS},
      r1.stdout.strip())
check("[2] enum run 1 sha256 == published pin",
      sha256_file(enum1) == PIN_ENUM_SHA, sha256_file(enum1))
sz = os.path.getsize(enum1)
with open(enum1, "rb") as f:
    nlines = sum(1 for _ in f)
check("[2] enum run 1 lines+bytes",
      nlines == PIN_ENUM_LINES and sz == PIN_ENUM_BYTES,
      f"lines={nlines} bytes={sz}")

# ---------- [3] enumeration determinism, run 2
enum2 = os.path.join(OUT, "enum_pairs_run2.jsonl")
if os.path.exists(enum2):
    os.remove(enum2)
r2 = run([PY, os.path.join(SCRIPTS, "enumerate_m10_s19_perm0.py"),
          "enum", "0", "52920", enum2], cwd=SCRIPTS)
check("[3] enum run 2 byte-identical to run 1",
      r2.stdout == r1.stdout and sha256_file(enum2) == sha256_file(enum1),
      sha256_file(enum2))

# ---------- [4] pairverify against the pinned dump
res1 = os.path.join(OUT, "pairverify_result_run1.txt")
rp = run([PY, os.path.join(SCRIPTS, "compare_dump.py"), DUMP, enum1],
         cwd=SCRIPTS)
with open(res1, "w") as f:
    f.write(rp.stdout)
pub_result = os.path.join(PUB, "output", "pairverify_result.txt")
check("[4] pairverify rc == 0", rp.returncode == 0, f"rc={rp.returncode}")
check("[4] pairverify stdout byte-identical to published result",
      rp.stdout == open(pub_result).read(), sha256_file(res1))
check("[4] pairverify result sha256 == published pin",
      sha256_file(res1) == PIN_RESULT_SHA, sha256_file(res1))

# ---------- [5] constants vs published enum_totals.json
tot = json.load(open(os.path.join(PUB, "output", "enum_totals.json")))
check("[5] enum_totals constants",
      tot["pairs"] == PIN_ENUM_LINES and tot["solutions"] == PUB_SOLUTIONS
      and tot["witness_pairs"] == PUB_WITNESS_PAIRS
      and tot["zero_solution_pairs"] == PUB_ZERO_PAIRS
      and tot["enum_pairs_jsonl_sha256"] == PIN_ENUM_SHA
      and tot["enum_pairs_jsonl_bytes"] == PIN_ENUM_BYTES
      and tot["published_dump_md5"] == PIN_DUMP_MD5,
      f"solutions={tot['solutions']} witness={tot['witness_pairs']} "
      f"zero={tot['zero_solution_pairs']}")

# ---------- [A] negative control: tampered per-pair md5
tamA = os.path.join(OUT, "enum_pairs_tampered_md5.jsonl")
with open(enum1) as fi, open(tamA, "w") as fo:
    for i, line in enumerate(fi):
        if i == 100:
            d = json.loads(line)
            bad = list(d["md5"])
            bad[0] = "0" if bad[0] != "0" else "1"
            d["md5"] = "".join(bad)
            fo.write(json.dumps(d) + "\n")
        else:
            fo.write(line)
rA = run([PY, os.path.join(SCRIPTS, "compare_dump.py"), DUMP, tamA],
         cwd=SCRIPTS)
check("[A] tampered per-pair md5 detected",
      rA.returncode != 0 and "FAIL [3] per-pair count+md5 equal" in rA.stdout,
      f"rc={rA.returncode} " + next((l for l in rA.stdout.splitlines()
                                     if l.startswith("FAIL")), "")[:90])

# ---------- [B] negative control: truncated dump
trunc = os.path.join(OUT, "dump_truncated_1000.jsonl")
with open(DUMP, "rb") as fi, open(trunc, "wb") as fo:
    for i, line in enumerate(fi):
        if i >= 1000:
            break
        fo.write(line)
rB = run([PY, os.path.join(SCRIPTS, "compare_dump.py"), trunc, enum1],
         cwd=SCRIPTS)
check("[B] truncated dump detected at check [0]",
      rB.returncode != 0 and "FAIL [0] dump line count" in rB.stdout,
      f"rc={rB.returncode} " + next((l for l in rB.stdout.splitlines()
                                     if l.startswith("FAIL")), "")[:90])

# ---------- [C] negative control: tampered per-pair count
tamC = os.path.join(OUT, "enum_pairs_tampered_count.jsonl")
with open(enum1) as fi, open(tamC, "w") as fo:
    for i, line in enumerate(fi):
        d = json.loads(line)
        if i == 200 and d["n"] > 0:
            d["n"] = d["n"] + 1
        fo.write(json.dumps(d) + "\n")
rC = run([PY, os.path.join(SCRIPTS, "compare_dump.py"), DUMP, tamC],
         cwd=SCRIPTS)
check("[C] tampered per-pair count detected",
      rC.returncode != 0 and ("FAIL [3] per-pair count+md5 equal" in rC.stdout
                              or "FAIL [4] total solutions" in rC.stdout),
      f"rc={rC.returncode} " + next((l for l in rC.stdout.splitlines()
                                     if l.startswith("FAIL")), "")[:90])

print(f"FAILURES: {len(fails)}")
sys.exit(1 if fails else 0)
