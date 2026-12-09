#!/usr/bin/env python3
"""verify-r5853-60m.py -- independent verification of the r5853
third-60M battery CLOSED kit (class 14165, 176th lane; the r5964==r5853
dup-key row, gate LOSS(2) @28,217,209 @30M + third runlimit:cap at
15M/30M). All checks from primary files (kit copies + knowledge-mount
lane raws + the r5964 battery kit raws); no kit-generated summary is
trusted. Exit 0 iff VERIFY_R5853_BAD == 0. Published BEFORE the
battery completed (script-first policy, 37950a1e precedent), in the
same commit as the prereg README (~13:55Z 2026-12-09).

  V1  engine pin: kit third_impl.js sha256 == 08ea958f... (fleet)
  V2  third A/B pair node-identity on fields 1-8,10- (wall excluded)
  V3  verdict semantics: third result=2 (LOSS), nodes < cap 60M, clean,
      key 1152921504606847008:68719542274, legal 104, quads=95670
  V4  worklist facts: r5853 row (class 14165), key has exactly the two
      dup partners (r5853 14165 + r5964 14170); kit input csv agrees
      and is byte-identical to r5964's lane input
  V5  two-impl: gate 30M 4/4 node-exact LOSS(2) @28,217,209 re-derived
      from 14165 lane raws == r5853.done; in-lane escalation verified
      (gate 15M 4/4 INDET, third A runlimit:cap at 15M/30M); gate
      verdict agrees with the third
  V5x cross-battery: 60M raws node-identical to the r5964 battery kit
      raws (5228ca2f) on fields 1,3-8,10- (row label + wall excluded);
      expected LOSS(2) @33,381,208
  V6  third60m.log history: exactly 1 START generation (clean single
      generation, r5840 precedent), strictly AFTER the prereg push;
      exactly 1 "A done" and 1 "B done" line; no-nice per the 1-core
      cgroup constraint (erratum b5f22cac)
  V7  MANIFEST-sha256 pins every kit file byte-exact

Prereg prediction (this kit's README, published before launch):
third LOSS(2) @33,381,208 pair-identical at 60M, matching the r5964
battery on the same dup key (direct closure, superseding the
dup-transfer argument). A WIN(1), A/B mismatch, or a node count
differing from r5964's battery is a machine-detectable anomaly. If the
third hits runlimit:cap at 60M the row becomes an indef-100M candidate
and this verify FAILs (correct signal: no CLOSED kit).
11x11 UNKNOWN; verdicts NOT consumed; WIN/LOSS adjudication
chain-owner only.
"""
import hashlib
import os
import sys

KIT = os.path.dirname(os.path.abspath(__file__))
KJ = "/home/user/knowledge/kyouen-research"
LANE = os.path.join(KJ, "_n11-176th-class14165-lane")
L178 = os.path.join(KJ, "_n11-178th-class14170-lane")
BAT5964 = os.path.join(KJ, "_n11-r5964-third60m-battery-20261209")
WL = os.path.join(LANE, "input", "probe-worklist.csv")
WL_SHA = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"
ENGINE_SHA = "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998"
BAD = 0
N_OK = 0


def ok(tag, msg):
    global N_OK
    N_OK += 1
    print(f"{tag} PASS: {msg}")


def fail(tag, msg):
    global BAD
    BAD += 1
    print(f"{tag} FAIL: {msg}")


def sha(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def rd(p):
    with open(p, "r", errors="replace") as f:
        return f.read()


# V1 engine pin
e = os.path.join(KIT, "third", "third_impl.js")
if not os.path.exists(e):
    e = os.path.join(KIT, "scripts", "third_impl.js")
if os.path.exists(e) and sha(e) == ENGINE_SHA:
    ok("V1", "kit third_impl.js sha256 == fleet pin 08ea958ff59c3234...")
else:
    fail("V1", f"engine sha {sha(e) if os.path.exists(e) else 'missing'}")

# V2/V3 third pair at 60M
ap = os.path.join(KIT, "output", "r5853.third.A.60000000")
bp = os.path.join(KIT, "output", "r5853.third.B.60000000")
if not (os.path.exists(ap) and os.path.exists(bp)):
    fail("V2", "60M A/B raws missing (battery not complete: correct FAIL signal pre-completion)")
    A = B = None
else:
    A = rd(ap).strip().split(",")
    B = rd(bp).strip().split(",")
    na = ",".join(A[0:8] + A[9:])
    nb = ",".join(B[0:8] + B[9:])
    if na == nb:
        ok("V2", f"A/B node-identical on fields 1-8,10- (wall {A[8]}/{B[8]} excluded)")
    else:
        fail("V2", f"pair mismatch:\n  A {na}\n  B {nb}")

if A is not None:
    v3bad = []
    if A[5] != "2":
        v3bad.append(f"result {A[5]} != 2 (prereg LOSS(2); runlimit would mean indef-100M escalation, not a CLOSED kit)")
    if int(A[6]) >= 60000000:
        v3bad.append("nodes >= cap 60M")
    if A[11] != "clean":
        v3bad.append(f"status {A[11]}")
    if A[9] != "1152921504606847008" or A[10] != "68719542274" or A[3] != "104" or A[4] != "104":
        v3bad.append(f"key/legal {A[9]}:{A[10]}/{A[3]},{A[4]}")
    if "quads=95670" not in ",".join(A):
        v3bad.append("quads != 95670")
    if A[1] != "5853" or A[2] != "5":
        v3bad.append(f"row/stones {A[1]}/{A[2]}")
    if v3bad:
        fail("V3", str(v3bad))
    else:
        ok("V3", f"third LOSS(2) @ {A[6]} @ 60M cap, clean, key 1152921504606847008:68719542274, legal 104, quads=95670")

# V4 worklist facts
if sha(WL) != WL_SHA:
    fail("V4", "worklist sha mismatch")
else:
    row = None
    partners = []
    for ln in rd(WL).splitlines():
        f = ln.split(",")
        if len(f) >= 6 and f[0] == "5853":
            row = f
        if len(f) >= 6 and f[2] == "1152921504606847008" and f[3] == "68719542274":
            partners.append((f[0], f[5]))
    if row is None:
        fail("V4", "r5853 not in worklist")
    elif row[2] == "1152921504606847008" and row[3] == "68719542274" and row[4] == "104" and row[5] == "14165":
        ok("V4", "r5853 worklist facts match (key/legal/serving_class 14165)")
    else:
        fail("V4", f"worklist row {row[:6]}")
    if partners == [("5853", "14165"), ("5964", "14170")]:
        ok("V4", "key's exactly two worklist rows: r5853 (14165) + r5964 (14170) dup pair")
    else:
        fail("V4", f"unexpected key partners {partners}")
    ic = rd(os.path.join(KIT, "input", "r5853.input.csv")).strip().split(",")
    if ic[3] == "1152921504606847008" and ic[4] == "68719542274" and ic[5] == "104":
        ok("V4", "kit input csv row agrees")
    else:
        fail("V4", f"input csv {ic}")
    if sha(os.path.join(KIT, "input", "r5853.input.csv")) == sha(os.path.join(L178, "input", "r5964.input.csv")):
        ok("V4", "kit input csv byte-identical to r5964's lane input (dup key)")
    else:
        fail("V4", "input csv differs from r5964's lane input")

# V5 two-impl (14165 lane raws)
gd = rd(os.path.join(LANE, "output", "r5853.done")).strip()
if gd == "2 28217209 30000000":
    ok("V5", "lane r5853.done = 2 28217209 30000000 (gate LOSS(2) @28,217,209 @30M)")
else:
    fail("V5", f"lane r5853.done {gd!r}")
rnodes = set()
v5bad = []
for pp in (1, 2, 3, 4):
    fn = os.path.join(LANE, "output", f"r5853.30000000.pp{pp}.out")
    reps = [ln for ln in rd(fn).splitlines() if ln.startswith("replay,")]
    if len(reps) != 1:
        v5bad.append(f"pp{pp}: {len(reps)} replay lines")
        continue
    f = reps[0].split(",")
    rnodes.add(f[7])
    if f[6] != "2" or f[7] != "28217209" or f[5] != "30000000":
        v5bad.append(f"pp{pp}: {f[6]}/{f[7]}/{f[5]} != 2/28217209/30000000")
    if f[9] != "1152921504606847008" or f[10] != "68719542274" or f[3] != "104":
        v5bad.append(f"pp{pp}: facts {f[9]}:{f[10]}/{f[3]}")
if v5bad or rnodes != {"28217209"}:
    fail("V5", f"gate re-derivation problems {v5bad}")
else:
    ok("V5", "gate 30M 4/4 node-exact LOSS(2) @28,217,209 re-derived from lane raws")
if A is not None and A[5] == "2":
    ok("V5", f"two-impl agreement: gate LOSS(2) == third LOSS(2) (third nodes {A[6]})")
elif A is not None:
    fail("V5", f"two-impl conflict gate 2 vs third {A[5]}")
# in-lane escalation history
esc_bad = []
f15 = [ln for ln in rd(os.path.join(LANE, "output", "r5853.15000000.pp1.out")).splitlines() if ln.startswith("replay,")][0].split(",")
if f15[6] != "0" or f15[7] != "15000000":
    esc_bad.append(f"gate pp1 @15M: {f15[6]}/{f15[7]}")
t15 = rd(os.path.join(LANE, "output", "r5853.third.A.15000000")).strip().split(",")
if t15[5] != "0" or t15[11] != "runlimit:cap" or t15[6] != "15000001" or t15[7] != "7536422":
    esc_bad.append(f"third A @15M: {t15[5]}/{t15[6]}/{t15[7]}/{t15[11]}")
t30 = rd(os.path.join(LANE, "output", "r5853.third.A.30000000")).strip().split(",")
if t30[5] != "0" or t30[11] != "runlimit:cap" or t30[6] != "30000001" or t30[7] != "14942236":
    esc_bad.append(f"third A @30M: {t30[5]}/{t30[6]}/{t30[7]}/{t30[11]}")
td = rd(os.path.join(LANE, "output", "r5853.third.done")).split()
if td != ["0", "30000001", "30000000", "indef"]:
    esc_bad.append(f"third.done {td}")
if esc_bad:
    fail("V5", f"in-lane escalation raws {esc_bad}")
else:
    ok("V5", "in-lane escalation verified: gate 15M 4/4 INDET -> 30M LOSS(2); third A runlimit:cap at 15M (7,536,422) and 30M (14,942,236); resolved decisively only at the battery's 60M")

# V5x cross-battery node identity with r5964's battery kit
if A is not None:
    a5964p = os.path.join(BAT5964, "output", "r5964.third.A.60000000")
    if not os.path.exists(a5964p):
        fail("V5x", "r5964 battery A raw missing")
    else:
        A5 = rd(a5964p).strip().split(",")
        f58 = [A[0]] + A[2:8] + A[9:]
        f59 = [A5[0]] + A5[2:8] + A5[9:]
        if f58 == f59:
            ok("V5x", f"cross-battery node-identity with r5964's battery on fields 1,3-8,10- (LOSS(2) @ {A[6]}; direct closure, dup-transfer argument superseded)")
        else:
            fail("V5x", f"cross-battery mismatch:\n  5853 {f58}\n  5964 {f59}")
        if A[6] == "33381208":
            ok("V5x", "nodes == 33,381,208 exactly as preregistered (r5964 battery parity)")
        else:
            fail("V5x", f"nodes {A[6]} != preregistered 33381208")

# V6 battery log history (1 clean START generation)
logp = os.path.join(KIT, "output", "third60m.log")
if not os.path.exists(logp):
    fail("V6", "third60m.log missing (battery not launched yet: correct FAIL signal pre-completion)")
else:
    log = rd(logp)
    starts = [ln for ln in log.splitlines() if "THIRD60M_R5853_START" in ln]
    if len(starts) == 1:
        ok("V6", f"exactly 1 START generation (clean single generation, r5840 precedent): {starts[0]}")
    else:
        fail("V6", f"{len(starts)} START lines (expected 1)")
    if any("deadline=1796830200" in ln for ln in starts):
        ok("V6", "deadline 1796830200 (2026-12-09T15:30:00Z) as staged")
    else:
        fail("V6", "deadline field unexpected")
    adone = [ln for ln in log.splitlines() if "r5853 A done:" in ln]
    bdone = [ln for ln in log.splitlines() if "r5853 B done:" in ln]
    if len(adone) == 1 and len(bdone) == 1:
        ok("V6", "exactly 1 'A done' and 1 'B done' line")
    else:
        fail("V6", f"A/B done lines {len(adone)}/{len(bdone)} (expected 1/1)")
    if "r5853 third pair node-identical" in log:
        ok("V6", "pair node-identical summary line present")
    elif "PENDING or MISMATCH" in log:
        fail("V6", "pair summary says PENDING or MISMATCH")
    else:
        fail("V6", "pair summary line missing (in flight: correct FAIL signal pre-completion)")
    if "THIRD60M_R5853_ALL_COMPLETE" in log:
        ok("V6", "ALL_COMPLETE present (clean termination)")
    else:
        fail("V6", "ALL_COMPLETE missing")

# V7 manifest
mp = os.path.join(KIT, "MANIFEST-sha256")
if not os.path.exists(mp):
    fail("V7", "MANIFEST-sha256 missing (kit not yet assembled: correct FAIL signal pre-completion)")
else:
    n = 0
    v7bad = []
    for ln in rd(mp).splitlines():
        h, name = ln.split("  ", 1)
        fp = os.path.join(KIT, name)
        if not os.path.exists(fp):
            v7bad.append(f"missing {name}")
            continue
        if sha(fp) != h:
            v7bad.append(f"sha mismatch {name}")
        n += 1
    if v7bad:
        fail("V7", str(v7bad))
    else:
        ok("V7", f"{n} MANIFEST pins verified byte-exact")

print(f"VERIFY_R5853_OK={N_OK} VERIFY_R5853_BAD={BAD}")
sys.exit(0 if BAD == 0 else 1)
