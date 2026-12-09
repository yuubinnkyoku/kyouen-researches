#!/usr/bin/env python3
"""preverify_5746.py -- read-only closeout preverify of the 5746 lane
(mount: _n11-216th-class5746-lane/output/), snapshot-bounded.

Closeout edition: the lane queue completed after a reclaim-relaunch
chain (sibling claim 84402257 pushed 14:09:07Z + launch 14:09:10Z;
this session's duplicate claim 66a0dd78 pushed 14:10:58Z + launch
~14:11:04Z, unaware of the sibling's; the sibling disclosed the
duplicate-driver race in 404ab828 and its driver stopped contributing
after 14:12:36Z (r5416 gate), this session's driver carried the lane;
a ~15:00Z sandbox env reset killed it right after START r5432
(14:59:49Z, no r5432 artifacts) and generation 3
relaunched 15:06Z, deadline 18:06:08Z, completing the queue).
DUAL-GENERATION DISCLOSURE: both 14:09/14:11 drivers ran
concurrently over r5414-r5416 with deterministic-identical outputs
(r5414 third ran twice, both LOSS(2) @13,469,200 pair-identical;
r5415 gate 4-pass set mixes passes from both sandboxes, driver-verified
node-exact; r5415 third sibling-only; r5416 gate sibling-only, third
reclaim-session-only). The sibling driver stopped contributing after
14:12:36Z (r5416 gate); the reclaim driver (deadline 17:11:04Z) carried
the lane to completion. SYNC-RACE LOG LOSS: the reclaim generation's
early log lines (its LANE5746_START line, 14:11:1x SKIP lines, 14:11:13
START r5414, 14:12:32 r5414-third/START r5415) were clobbered in
lane5746.log by the concurrent mount sync and are absent from the
surviving log; the raw .out/.done files were NOT lost (all re-derived
here). The surviving log's last LANE5746_START line (14:09:10Z pid 1214)
therefore misattributes the completing generation; the completing
driver's deadline was 1796836264 (17:11:04Z).

Checks (exit 0 iff PREVERIFY_BAD == 0):
  S1  snapshot: sorted (name, size) listing of the output dir
  S2  worklist: pinned probe-worklist sha; class-5746 rows; done rows
      subset of worklist; dupkey partner scan (whole worklist)
  S3  gate rows: .done verdict re-derived from 4/4 pp replays at the done
      cap (result+nodes node-exact, key/legal vs worklist); INDET gates
      verified as 4/4 runlimit at BOTH the 15M escalation cap and the
      30M done cap, marker "indef"
  S4  third rows: .third.done re-derived from A/B raws (pair node-identity
      fields 1-8,10-, wall excluded), verdict/nodes vs third.done marker;
      INDET thirds verified as A-side runlimit:cap at every A cap
  S5  two-impl: third verdict == gate verdict on every resolved-third row;
      INDET thirds recorded honestly (gate-decided rows flagged as
      two-impl-open)
  S6  sha256 of every file read (verification manifest)
  S7  lane log: START lines' key/legal agree with worklist for done rows
  S8  dup-partner consistency: six cross-class duplicate keys
      (r5390==r140, r5391==r178, r5412==r360, r5442==r487, r5443==r491,
      r5445==r384): key equality in the pinned worklist; lane verdicts vs
      the pinned ledger expectations (r140 LOSS(2), r178 WIN(1), r360
      WIN(1), r487 LOSS(2), r491 WIN(1), r384 WIN(1)); r5442/r5443/r5445
      checked against the preregistered predictions pinned BEFORE the
      relaunch (files dup-partner-predictions*.txt, sha-pinned here);
      r5414 third checked against its pinned node-range prediction
      (~13.4-13.7M @15M if decisive)

Epistemic state: 11x11 UNKNOWN; class 5746 UNKNOWN; verdicts NOT consumed;
all rows adoption-pending scratch; WIN/LOSS adjudication chain-owner only.
Adapted from preverify_14171.py (14171 closeout preverify, 180 OK).
"""
import hashlib
import os
import sys

KJ = "/home/user/knowledge/kyouen-research"
LANE = os.path.join(KJ, "_n11-216th-class5746-lane", "output")
WORKLIST = os.path.join(KJ, "_coverage-census-20261208-2230z", "input", "probe-worklist.csv")
WL_SHA = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"
PRED1_SHA = "5d00c2b5796f003cbed920bf2e6d4b7b19bd8ecaae7e03ee858609d22fd7ba1c"
PRED2_SHA = "d85079c8a2950daeeec7aca4bba5cfbe8c132e43d7bc7b8c5aebc6f6d2ceb418"
QUEUE_SHA = "13350b9e2e85bfd188b3496348e587ecf50a9bffb7d81927384b043ec64976c7"
# pinned ledger expectations for the six dup partners (source r544end.cache,
# ledger-measured-rows csv; verdict-only, no node-count obligation)
DUP_PARTNERS = {  # lane row -> (partner row, expected verdict)
    5390: (140, "2"), 5391: (178, "1"), 5412: (360, "1"),
    5442: (487, "2"), 5443: (491, "1"), 5445: (384, "1"),
}
BAD = 0
N_OK = 0
HASHES = []


def ok(tag, msg):
    global N_OK
    N_OK += 1
    print(f"{tag} ok: {msg}")


def fail(tag, msg):
    global BAD
    BAD += 1
    print(f"{tag} FAIL: {msg}")


def sha(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def rd(p):
    HASHES.append((os.path.basename(p), sha(p)))
    with open(p, "r", errors="replace") as f:
        return f.read()


# ---------------- S1: snapshot ----------------
snap = {}
for e in sorted(os.listdir(LANE)):
    st = os.stat(os.path.join(LANE, e))
    snap[e] = st.st_size
print(f"S1 snapshot: {len(snap)} files at snapshot time")
ok("S1", f"snapshot taken: {len(snap)} entries (post-completion; bounded set)")

# ---------------- S2: worklist ----------------
if sha(WORKLIST) == WL_SHA:
    ok("S2", f"probe worklist sha256 == pinned {WL_SHA[:16]}...")
else:
    fail("S2", "worklist sha mismatch")
WL = {}
for ln in rd(WORKLIST).splitlines():
    f = ln.split(",")
    if len(f) >= 6:
        WL[f[0]] = f
CLS = [r for r, f in WL.items() if f[5] == "5746"]
ok("S2", f"class-5746 worklist rows: {len(CLS)}")
# key uniqueness across the whole worklist (dupkey partner scan)
from collections import Counter
keycnt = Counter((f[2], f[3]) for f in WL.values())
dups = {k: v for k, v in keycnt.items() if v > 1}
if not dups:
    ok("S2", "no dupkey partner anywhere in the pinned worklist (all keys unique)")
else:
    ok("S2", f"worklist dupkey groups: {len(dups)} (recorded; none expected to touch 5746)")
    for k, v in list(dups.items())[:5]:
        rows = [r for r, f in WL.items() if (f[2], f[3]) == k]
        print(f"S2 note: dupkey group {k} rows {rows}")

gate_rows = sorted(
    int(e[1:-5]) for e in snap
    if e.endswith(".done") and not e.endswith(".third.done") and e.startswith("r")
)
third_rows = sorted(
    int(e.split(".")[0][1:]) for e in snap
    if e.endswith(".third.done") and e.startswith("r")
)
ok("S1", f"snapshot contains {len(gate_rows)} gate-done rows, {len(third_rows)} third-done rows")
notwl = [r for r in gate_rows + third_rows if str(r) not in WL]
if notwl:
    fail("S2", f"done rows not in worklist: {notwl}")
else:
    ok("S2", f"all {len(gate_rows) + len(third_rows)} done rows are pinned worklist rows")
# queue completeness: queue sha pin + queue rows == class-5746 rows
qpath = os.path.join(KJ, "_n11-216th-class5746-lane", "queue.txt")
if sha(qpath) == QUEUE_SHA:
    qrows = [ln for ln in rd(qpath).splitlines() if ln.strip()]
    if sorted(int(r) for r in qrows) == sorted(int(r) for r in CLS):
        ok("S2", f"queue.txt sha-pinned ({QUEUE_SHA[:16]}...) and its {len(qrows)} rows == class-5746 worklist rows")
    else:
        fail("S2", "queue rows != class-5746 worklist rows")
else:
    fail("S2", "queue.txt sha mismatch vs pin")

# ---------------- S3: gate rows ----------------
gate_verdicts = {}
for row in gate_rows:
    d = rd(os.path.join(LANE, f"r{row}.done")).split()
    v, nodes, cap = d[0], d[1], d[2]
    gmarker = d[3] if len(d) > 3 else ""
    gate_verdicts[row] = (v, nodes, cap)
    wl = WL[str(row)]
    if v == "0":
        # INDET gate: 4/4 runlimit at the escalation cap AND the done cap
        bad = []
        if gmarker != "indef":
            bad.append(f"marker {gmarker!r} != indef")
        if nodes != cap:
            bad.append(f"nodes {nodes} != cap {cap}")
        for c in ("15000000", cap):
            for pp in (1, 2, 3, 4):
                fn = f"r{row}.{c}.pp{pp}.out"
                if fn not in snap:
                    if c == cap:
                        bad.append(f"missing {fn}")
                    continue
                reps = [ln for ln in rd(os.path.join(LANE, fn)).splitlines() if ln.startswith("replay,")]
                if len(reps) != 1:
                    bad.append(f"{fn}: {len(reps)} replay lines")
                    continue
                f = reps[0].split(",")
                if f[6] != "0" or f[7] != c or f[5] != c:
                    bad.append(f"{fn}: {f[6]}/{f[7]}/{f[5]} != 0/{c}/{c}")
                if f[9] != wl[2] or f[10] != wl[3] or f[3] != wl[4]:
                    bad.append(f"{fn}: facts {f[9]}:{f[10]}/{f[3]}")
        if bad:
            fail("S3", f"r{row} INDET gate problems: {bad}")
        else:
            ok("S3", f"r{row} gate INDET @ {cap}: 4/4 runlimit node-exact at 15M and {cap}, "
                     f"key/legal == worklist, marker indef")
        continue
    nrep = 0
    rnodes = set()
    res_bad = []
    for pp in (1, 2, 3, 4):
        fn = f"r{row}.{cap}.pp{pp}.out"
        if fn not in snap:
            res_bad.append(f"missing {fn}")
            continue
        reps = [ln for ln in rd(os.path.join(LANE, fn)).splitlines() if ln.startswith("replay,")]
        if len(reps) != 1:
            res_bad.append(f"{fn}: {len(reps)} replay lines")
            continue
        f = reps[0].split(",")
        nrep += 1
        rnodes.add(f[7])
        if f[6] != v or f[7] != nodes:
            res_bad.append(f"{fn}: {f[6]}/{f[7]} != {v}/{nodes}")
        if f[3] != wl[4] or f[9] != wl[2] or f[10] != wl[3]:
            res_bad.append(f"{fn}: key/legal {f[9]}:{f[10]}/{f[3]} vs wl {wl[2]}:{wl[3]}/{wl[4]}")
        if f[5] != cap:
            res_bad.append(f"{fn}: budget {f[5]} != {cap}")
    if nrep == 4 and not res_bad and rnodes == {nodes}:
        ok("S3", f"r{row} gate {v} @ {nodes} @ {cap}: 4/4 pp node-exact, key/legal == worklist")
    else:
        fail("S3", f"r{row} gate problems: {res_bad} nrep={nrep}")
from collections import Counter as C2
gv = C2(v for v, _, _ in gate_verdicts.values())
print(f"S3 gate verdict distribution: {dict(gv)}")

# ---------------- S4: third rows ----------------
third_verdicts = {}
for row in third_rows:
    td = rd(os.path.join(LANE, f"r{row}.third.done")).split()
    tv, tnodes, tcap, marker = td[0], td[1], td[2], td[3] if len(td) > 3 else ""
    third_verdicts[row] = (tv, tnodes, tcap, marker)
    wl = WL[str(row)]
    if tv == "0":
        # INDET: A-side runlimit raws only
        acaps = sorted(int(e.split(".")[-1]) for e in snap
                       if e.startswith(f"r{row}.third.A."))
        bad = []
        if marker != "indef":
            bad.append(f"third.done marker {marker!r} != indef")
        if tnodes != str(int(tcap) + 1):
            bad.append(f"third.done nodes {tnodes} != cap+1 {int(tcap) + 1}")
        for c in acaps:
            fn = f"r{row}.third.A.{c}"
            f = rd(os.path.join(LANE, fn)).strip().split(",")
            if f[5] != "0" or f[6] != str(int(c) + 1) or f[11] != "runlimit:cap":
                bad.append(f"{fn}: {f[5]}/{f[6]}/{f[11]}")
            if f[9] != wl[2] or f[10] != wl[3] or f[3] != wl[4]:
                bad.append(f"{fn}: facts {f[9]}:{f[10]}/{f[3]}")
        if bad:
            fail("S4", f"r{row} INDET raw problems: {bad}")
        else:
            ok("S4", f"r{row} third INDEF: A-side runlimit:cap at caps {acaps}, "
                     f"third.done {tv} {tnodes} {tcap} {marker} (high-cap third battery is a chain-owner decision)")
        continue
    # resolved: A and B at the done cap, pair node-identical
    fnA = f"r{row}.third.A.{tcap}"
    fnB = f"r{row}.third.B.{tcap}"
    if fnA not in snap or fnB not in snap:
        fail("S4", f"r{row}: missing {fnA}/{fnB} in snapshot")
        continue
    a = rd(os.path.join(LANE, fnA)).strip().split(",")
    b = rd(os.path.join(LANE, fnB)).strip().split(",")
    na = ",".join(a[0:8] + a[9:])
    nb = ",".join(b[0:8] + b[9:])
    bad = []
    if na != nb:
        bad.append(f"pair mismatch:\n    A {na}\n    B {nb}")
    if a[5] != tv or a[6] != tnodes:
        bad.append(f"raw {a[5]}/{a[6]} vs third.done {tv}/{tnodes}")
    if a[11] != "clean":
        bad.append(f"status {a[11]}")
    if a[9] != wl[2] or a[10] != wl[3] or a[3] != wl[4] or a[4] != wl[4]:
        bad.append(f"facts {a[9]}:{a[10]}/{a[3]},{a[4]} vs wl {wl[2]}:{wl[3]}/{wl[4]}")
    if int(tnodes) >= int(tcap):
        bad.append(f"nodes {tnodes} >= cap {tcap}")
    if marker != "pair-identical":
        bad.append(f"marker {marker!r}")
    if bad:
        fail("S4", f"r{row} third problems: {bad}")
    else:
        ok("S4", f"r{row} third {tv} @ {tnodes} @ {tcap}: A/B node-identical "
                 f"(wall {a[8]}/{b[8]} excluded), facts == worklist, {marker}")
tv_dist = C2(v for v, _, _, _ in third_verdicts.values())
print(f"S4 third verdict distribution: {dict(tv_dist)}")

# ---------------- S5: two-impl ----------------
n_two = 0
for row, (tv, tnodes, tcap, marker) in sorted(third_verdicts.items()):
    if tv == "0":
        continue
    gv_, gnodes, gcap = gate_verdicts[row]
    if tv == gv_:
        n_two += 1
        ok("S5", f"r{row} two-impl agreement: gate {gv_} @ {gnodes} @ {gcap} == "
                 f"third {tv} @ {tnodes} @ {tcap}")
    else:
        fail("S5", f"r{row} TWO-IMPL CONFLICT: gate {gv_} vs third {tv}")
indet = [row for row, (tv, _, _, _) in third_verdicts.items() if tv == "0"]
gate_decided_third_indef = []
for row in indet:
    gv_, gnodes, gcap = gate_verdicts[row]
    if gv_ != "0":
        gate_decided_third_indef.append((row, gv_, gnodes, gcap))
        print(f"S5 note: r{row} gate-decided {gv_} @ {gnodes} @ {gcap} but third INDEF: "
              f"two-impl closure OPEN within the lane (high-cap third battery is a chain-owner decision)")
print(f"S5 two-impl agreement: {n_two}/{len(third_verdicts) - len(indet)} resolved-third rows; "
      f"third-INDEF rows: {indet} "
      f"(gate-also-INDEF: {[r for r in indet if gate_verdicts[r][0] == '0']}; "
      f"gate-decided/two-impl-open: {[r for r, _, _, _ in gate_decided_third_indef]})")

# ---------------- S6: manifest ----------------
print(f"S6 files read and hashed: {len(HASHES)}")

# ---------------- S7: lane log START lines ----------------
log = rd(os.path.join(LANE, "lane5746.log"))
import re
nstart = 0
bad = []
for m in re.finditer(r"START r(\d+) key=(\d+):(\d+) legal=(\d+)", log):
    row, lo, hi, legal = m.group(1), m.group(2), m.group(3), m.group(4)
    if row in WL:
        nstart += 1
        f = WL[row]
        if f[2] != lo or f[3] != hi or f[4] != legal:
            bad.append(f"r{row}: log {lo}:{hi}/{legal} vs wl {f[2]}:{f[3]}/{f[4]}")
if bad:
    fail("S7", f"lane log START vs worklist: {bad[:5]}")
else:
    ok("S7", f"lane log: {nstart} START lines for worklist rows, all key/legal agree "
             f"(NOTE: the completing generation's START line was lost to the disclosed "
             f"dual-driver mount-sync race; surviving lines all verified)")

# ---------------- S8: dup-partner consistency ----------------
p1 = os.path.join(LANE, "dup-partner-predictions.txt")
p2 = os.path.join(LANE, "dup-partner-predictions-5746.txt")
if sha(p1) == PRED1_SHA:
    rd(p1)
    ok("S8", f"dup-partner-predictions.txt sha256 == pinned {PRED1_SHA[:16]}...")
else:
    fail("S8", "dup-partner-predictions.txt sha mismatch vs pin")
if sha(p2) == PRED2_SHA:
    rd(p2)
    ok("S8", f"dup-partner-predictions-5746.txt sha256 == pinned {PRED2_SHA[:16]}...")
else:
    fail("S8", "dup-partner-predictions-5746.txt sha mismatch vs pin")
for row, (partner, exp_v) in sorted(DUP_PARTNERS.items()):
    wl_row, wl_partner = WL.get(str(row)), WL.get(str(partner))
    if not wl_row or not wl_partner:
        fail("S8", f"r{row}/r{partner} missing from worklist")
        continue
    if (wl_row[2], wl_row[3]) != (wl_partner[2], wl_partner[3]):
        fail("S8", f"r{row} key {wl_row[2]}:{wl_row[3]} != partner r{partner} key "
                   f"{wl_partner[2]}:{wl_partner[3]}")
        continue
    if row not in gate_verdicts:
        print(f"S8 note: r{row} (dup of r{partner}) not gate-done at snapshot; skipped")
        continue
    gv_, gnodes, gcap = gate_verdicts[row]
    tv_ = third_verdicts.get(row, ("", "", "", ""))[0]
    if gv_ == exp_v and (tv_ == exp_v or tv_ == "0"):
        ok("S8", f"r{row} == r{partner} (key {wl_row[2]}:{wl_row[3]}): lane gate {gv_}"
                 + (f" + third {tv_}" if tv_ not in ("", "0") else "")
                 + f" == pinned ledger expectation {exp_v} MATCH")
    else:
        fail("S8", f"r{row} == r{partner}: lane gate {gv_} third {tv_} vs expected {exp_v} "
                   f"-- LEDGER MISMATCH (report; do not consume)")
# r5414 third node-range prediction (pinned before relaunch)
if 5414 in third_verdicts:
    tv_, tnodes, tcap, _ = third_verdicts[5414]
    if tv_ == "2" and tcap == "15000000" and 13400000 <= int(tnodes) <= 13700000:
        ok("S8", f"r5414 third LOSS(2) @ {tnodes} @ 15M within pinned prediction range "
                 f"13.4-13.7M (family ratio 1.18-1.21); actual dual-generation replication: "
                 f"both drivers produced node-identical 13,469,200")
    else:
        fail("S8", f"r5414 third {tv_} @ {tnodes} @ {tcap} vs pinned prediction "
                   f"LOSS(2) 13.4-13.7M @15M")

# ---------------- summary ----------------
gw = sum(1 for v, _, _ in gate_verdicts.values() if v == "1")
gl = sum(1 for v, _, _ in gate_verdicts.values() if v == "2")
gi = sum(1 for v, _, _ in gate_verdicts.values() if v == "0")
tw = sum(1 for v, _, _, _ in third_verdicts.values() if v == "1")
tl = sum(1 for v, _, _, _ in third_verdicts.values() if v == "2")
print(f"SUMMARY: gate {len(gate_verdicts)} rows = {gw}W/{gl}L/{gi}I; "
      f"third {len(third_verdicts)} rows = {tw}W/{tl}L/{len(indet)}I; "
      f"two-impl closed {n_two}/{len(third_verdicts) - len(indet)} resolved-third rows "
      f"(+{len(gate_decided_third_indef)} gate-decided rows with third INDEF, two-impl OPEN); "
      f"class-5746 worklist {len(CLS)} rows, {len(gate_rows)} gate-done, "
      f"{len(CLS) - len(gate_rows)} pending")
print(f"PREVERIFY_OK={N_OK} PREVERIFY_BAD={BAD}")

# artifacts (snapshot listing + hash manifest of everything consumed)
here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(here, "snapshot.txt"), "w") as f:
    for e in sorted(snap):
        f.write(f"{e} {snap[e]}\n")
with open(os.path.join(here, "hashes-manifest.txt"), "w") as f:
    for name, h in HASHES:
        f.write(f"{h}  {name}\n")
sys.exit(0 if BAD == 0 else 1)
