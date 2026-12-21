#!/usr/bin/env python3
"""xcheck_4725.py -- third-party verification of the class-4725 60M
esc-watcher kit state as of commit d8352a02 (2026-12-13 13:55Z):
r2340 RESOLVED side-60M WIN-form + r2341 lane-30M INDET raws.

Usage: xcheck_4725.py <kit-dir>

<kit-dir> = research/experiments/n11-4725-60m-esc-watcher-1325z-20261213
as published at d8352a02. All checks derive from the kit's own files.

Checks:
  V1  MANIFEST-sha256 (39 entries, no ./ prefix convention)
  V2  r2340 lane-30M INDET state (15M/30M 4/4 INDET, third runlimit:cap, markers)
  V3  r2340 60M escalation RESOLVED WIN-form (gate 4/4 @46,548,012,
      third A/B pair node-identical @56,176,276, esc markers, two-impl, ratio)
  V4  r2341 lane-30M INDET state
  V5  key/legal consistency across input.csv / pp.out / third lines
  V6  esc.log / watcher.log internal consistency (quotes byte-match raws)
  V7  README prose-key digit erratum detection (raws authoritative) +
      input.csv sha256 pins
"""
import hashlib, os, re, sys

K = os.path.abspath(sys.argv[1])
results = []
def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))
    print(("PASS " if ok else "FAIL ") + name + ("  " + str(detail) if detail else ""))

def sha256(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

def read(p):
    return open(os.path.join(K, p)).read()

def replay_sig(p):
    for line in read(p).split("\n"):
        if line.startswith("replay,"):
            f = line.strip().split(",")
            return ",".join(f[3:8]), f[9], f[10]
    return None, None, None

def third_fields(p):
    for line in read(p).split("\n"):
        if line.startswith("third,"):
            return line.strip().split(",")
    return None

# V1
man_ok, man_bad = 0, []
for line in read("MANIFEST-sha256").strip().split("\n"):
    h, p = line.split()
    if p.startswith("./"):
        p = p[2:]
    fp = os.path.join(K, p)
    if os.path.isfile(fp) and sha256(fp) == h:
        man_ok += 1
    else:
        man_bad.append(p)
check("V1 MANIFEST-sha256 39/39", man_ok == 39 and not man_bad, f"ok={man_ok} bad={man_bad}")

# V2 r2340 lane-30M
sig15 = [replay_sig(f"r2340/lane30m/r2340.15000000.pp{i}.out") for i in (1, 2, 3, 4)]
sig30 = [replay_sig(f"r2340/lane30m/r2340.30000000.pp{i}.out") for i in (1, 2, 3, 4)]
check("V2 r2340 15M 4/4 INDET node-exact", all(s[0] == "101,0,15000000,0,15000000" for s in sig15))
check("V2 r2340 30M 4/4 INDET node-exact (gate-indef-30m)", all(s[0] == "101,0,30000000,0,30000000" for s in sig30))
check("V2 r2340.done indef marker", read("r2340/lane30m/r2340.done") == "0 30000000 30000000 indef\n")
t15 = third_fields("r2340/lane30m/r2340.third.A.15000000")
t30 = third_fields("r2340/lane30m/r2340.third.A.30000000")
check("V2 r2340 third A 15M runlimit:cap INDET", t15[5] == "0" and t15[6] == "15000001" and t15[11] == "runlimit:cap")
check("V2 r2340 third A 30M runlimit:cap INDET", t30[5] == "0" and t30[6] == "30000001" and t30[11] == "runlimit:cap")
check("V2 r2340.third.done indef marker", read("r2340/lane30m/r2340.third.done") == "0 30000001 30000000 indef\n")

# V3 r2340 60M esc
esig = [replay_sig(f"r2340/esc/r2340.60000000.pp{i}.out") for i in (1, 2, 3, 4)]
check("V3 r2340 esc gate 60M 4/4 node-exact WIN(1) @46,548,012",
      all(s[0] == "101,0,60000000,1,46548012" for s in esig))
check("V3 r2340 esc.gate marker", read("r2340/esc/r2340.esc.gate") == "1 46548012 60000000 esc\n")
A = third_fields("r2340/esc/r2340.third.A.60000000")
B = third_fields("r2340/esc/r2340.third.B.60000000")
check("V3 r2340 esc third A/B pair node-identical (wallS excluded) result=1 @56,176,276",
      A[0:8] == B[0:8] and A[9:] == B[9:] and A[8] != B[8] and A[5] == "1" and A[6] == "56176276",
      f"wallS A={A[8]} B={B[8]}")
check("V3 r2340 esc.done marker", read("r2340/esc/r2340.esc.done") == "1 56176276 60000000 esc (gate 1/46548012)\n")
check("V3 r2340 two-impl agreement (gate=1, third=1)", A[5] == "1")
ratio = 56176276 / 46548012
check("V3 r2340 node ratio 1.2069 (observed; band ~1.185, prior upper 1.206)",
      abs(ratio - 1.2069) < 0.0005, f"ratio={ratio:.4f}")

# V4 r2341 lane-30M
s15 = [replay_sig(f"r2341/lane30m/r2341.15000000.pp{i}.out") for i in (1, 2, 3, 4)]
s30 = [replay_sig(f"r2341/lane30m/r2341.30000000.pp{i}.out") for i in (1, 2, 3, 4)]
check("V4 r2341 15M 4/4 INDET node-exact", all(s[0] == "102,0,15000000,0,15000000" for s in s15))
check("V4 r2341 30M 4/4 INDET node-exact (gate-indef-30m)", all(s[0] == "102,0,30000000,0,30000000" for s in s30))
check("V4 r2341.done indef marker", read("r2341/lane30m/r2341.done") == "0 30000000 30000000 indef\n")
ta15 = third_fields("r2341/lane30m/r2341.third.A.15000000")
ta30 = third_fields("r2341/lane30m/r2341.third.A.30000000")
check("V4 r2341 third A 15M/30M runlimit:cap INDET",
      ta15[5] == "0" and ta15[6] == "15000001" and ta15[11] == "runlimit:cap"
      and ta30[5] == "0" and ta30[6] == "30000001" and ta30[11] == "runlimit:cap")
check("V4 r2341.third.done indef marker", read("r2341/lane30m/r2341.third.done") == "0 30000001 30000000 indef\n")

# V5 key/legal consistency
KEY40, KEY41 = "1729945206880469000", "1729945206880469120"
in40 = read("r2340/input/r2340.input.csv").strip().split(",")
in41 = read("r2341/input/r2341.input.csv").strip().split(",")
check("V5 r2340 input.csv key/legal", in40[3] == KEY40 and in40[4] == "0" and in40[5] == "101")
check("V5 r2341 input.csv key/legal", in41[3] == KEY41 and in41[4] == "0" and in41[5] == "102")
keys_ok = True
for s in sig15 + sig30 + esig:
    if s[1] != KEY40 or s[2] != "0":
        keys_ok = False
for s in s15 + s30:
    if s[1] != KEY41 or s[2] != "0":
        keys_ok = False
for t in (t15, t30, A, B, ta15, ta30):
    if t[9] != (KEY40 if t[1] == "2340" else KEY41) or t[10] != "0":
        keys_ok = False
check("V5 all pp.out/third key fields consistent with input.csv", keys_ok)
check("V5 third legal declared/derived consistent",
      t15[3] == t15[4] == "101" and t30[3] == t30[4] == "101" and A[3] == A[4] == "101"
      and ta15[3] == ta15[4] == "102" and ta30[3] == ta30[4] == "102")

# V6 logs
esc = read("r2340/esc/esc.log")
check("V6 esc.log key line matches raws", f"key={KEY40}:0 legal=101" in esc)
for i, ts in ((1, "13:28:36"), (2, "13:31:58"), (3, "13:35:38"), (4, "13:39:27")):
    if f"{ts} pass{i} done: 101,0,60000000,1,46548012" not in esc:
        check(f"V6 esc.log pass{i} line", False, ts)
        break
else:
    check("V6 esc.log 4 pass lines match raw signatures", True)
check("V6 esc.log third A/B quotes byte-match raw files",
      "third A@60000000: " + read("r2340/esc/r2340.third.A.60000000").strip() in esc
      and "third B@60000000: " + read("r2340/esc/r2340.third.B.60000000").strip() in esc)
check("V6 esc.log DONE line", "13:50:57 R2340ESC_DONE result=1 agrees with gate 1" in esc)
w = read("watcher.log")
check("V6 watcher.log r2340 dispatch/finish",
      "2026-12-13 13:24:50 dispatch r2340 mode=full" in w
      and "2026-12-13 13:50:57 finished r2340 mode=full rc=0" in w)
check("V6 watcher.log r2341 dispatched 13:50:57", "2026-12-13 13:50:57 dispatch r2341 mode=full" in w)

# V7 README erratum + pins
rd = read("README.md")
prose_keys = set(re.findall(r"key (1729945206\d+):0", rd))
erratum = prose_keys - {KEY40, KEY41}
check("V7 README key-digit erratum detected (raws authoritative)", bool(erratum),
      f"prose={sorted(prose_keys)} raws={[KEY40, KEY41]} erratum={sorted(erratum)}")
check("V7 r2340 input.csv sha256 pin",
      sha256(os.path.join(K, "r2340/input/r2340.input.csv"))
      == "0e39f7f47537149c015d205e59877cd9ad98d1210c41cc098f70b2fb48f05c22")
check("V7 r2341 input.csv sha256 pin",
      sha256(os.path.join(K, "r2341/input/r2341.input.csv"))
      == "0a818aa5f092c0b82308ea75136011530f4b4179bca9bf00909bc00153a9e4d7")

npass = sum(1 for _, ok, _ in results if ok)
print(f"\nTOTAL: {npass}/{len(results)} PASS")
sys.exit(0 if npass == len(results) else 1)
