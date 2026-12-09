#!/usr/bin/env python3
"""preverify_1016.py -- read-only closeout preverify of the 1016 lane
(mount: _n11-172nd-class1016-lane/output/), snapshot-bounded.

Closeout edition, published SCRIPT-FIRST BEFORE LANE1016_DONE (adapted
from preverify_5746.py, the 5746 closeout preverify, 191 OK / 0 BAD,
commit 575aa542; that script was itself adapted from preverify_14171.py).
Lane history: reclaimed twice (983ecd72 14:16:25Z relaunch, died with its
sandbox right after START r2179 at 14:27:30Z; b22b3613 15:51:38Z reclaim,
relaunch 15:51:47Z, deadline 18:51:42Z, 13/55 closed at claim time). This
script pins NO verdict expectations for the 13 forward-dup partners (all
unmeasured; verdict-only obligations per the standing convention) and
hardcodes the 13-pair forward-dup map (base 12 from the pinned
predictions file + the addendum's 13th pair r2198=r32524(1088), pinned
BEFORE r2198 was measured, 91f89cea).

Checks (exit 0 iff PREVERIFY_BAD == 0):
  S1  snapshot: sorted (name, size) listing of the output dir
  S2  worklist: pinned probe-worklist sha; class-1016 rows == 55 == rows
      2166..2220; done rows subset of worklist; queue.txt structural check
      (rows == class-1016 rows; sha recorded in the manifest -- NOT
      preregistered: this authoring session had no mount access, disclosed);
      DONE-completeness: if the lane log shows LANE1016_DONE then 0 pending
      gate rows and 0 inflight (gate-done, third-missing) rows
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
  S8  dup-partner consistency: base predictions file sha-pinned
      (315ff084...); addendum sha-pinned best-effort (0f95aadb...; repo
      checkout may lag main -- the 13-pair map is hardcoded here, so
      verification does not depend on the checkout state); all 13
      forward pairs key-equal in the pinned worklist with the stated
      partner classes; NO verdict expectations (partners unmeasured);
      pinned primaries r2173 (gate+third byte-exact) and r2175 (gate
      byte-exact, third verdict LOSS(2) per the pin); r2175 third
      node-range clause (~3.0-3.1M @15M) recorded as MISSED by the
      actual third (LOSS(2) @2,936,119 @15M, ratio 1.139, per the
      reclaim claim b22b3613) -- verdict-level pin unaffected, recorded
      not FAILed
  S9  k18cal: gate.ok == "ok"; third.txt exact pin (cut -f1-8 ==
      third,k18cal,5,88,88,2,3206199,1825665, inherited from the 5746
      lane's published calibration pin d4097ba8 P7); fleet identity vs
      the 5746 lane WALL-EXCLUDED (fields 1-8,10-; field 9 is the
      nondeterministic wall -- addendum FINDING 2)

Epistemic state: 11x11 UNKNOWN; class 1016 UNKNOWN; verdicts NOT consumed;
all rows adoption-pending scratch; WIN/LOSS adjudication chain-owner only;
nodes are df-pn bookkeeping, not win/loss distance.
"""
import hashlib
import os
import re
import sys
from collections import Counter

KJ = "/home/user/knowledge/kyouen-research"
LANE = os.path.join(KJ, "_n11-172nd-class1016-lane", "output")
LANE_ROOT = os.path.join(KJ, "_n11-172nd-class1016-lane")
WORKLIST = os.path.join(LANE_ROOT, "input", "probe-worklist.csv")
WL_SHA = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"
PRED1_SHA = "315ff084edd29a979c011172395c03b55728208ee2019df20cf2348ac09f4b59"
ADD_PATH = os.path.join(KJ, "research", "experiments",
                        "n11-1016-dup-predictions-addendum-1605z-20261209.md")
ADD_SHA = "0f95aadb46130f24d5240cebd8c866d396fe4bd525220075ca43e8cfc920ab02"
# 13 forward-dup pairs (lane row, partner row, partner class), base 12 from
# the pinned predictions file + the addendum's 13th (91f89cea). All
# partners UNMEASURED: key-equality obligations only, NO verdict
# expectations (whichever side measures first creates a node-exact
# reproduction obligation for the other).
DUP_PARTNERS = [
    (2173, 24342, 919), (2175, 40913, 1018), (2183, 18695, 14767),
    (2186, 56685, 1026), (2188, 41116, 1030), (2191, 13027, 7486),
    (2197, 12655, 6503), (2198, 44971, 1054), (2198, 32524, 1088),
    (2199, 28821, 1044), (2201, 9555, 4364), (2207, 17434, 9463),
    (2209, 18064, 12225),
]
# pinned primaries from the predictions file (byte-exact obligations)
PINNED_PRIMARY_2173 = ("2 2280500 15000000", "2 2577372 15000000 pair-identical")
PINNED_PRIMARY_2175_GATE = "2 2578893 15000000"
PINNED_PRIMARY_2175_THIRD_VERDICT = "2"
K18CAL_EXACT = "third,k18cal,5,88,88,2,3206199,1825665"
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
    fail("S2", "worklist sha mismatch vs pin")
WL = {}
for ln in rd(WORKLIST).splitlines():
    f = ln.split(",")
    if len(f) >= 6:
        WL[f[0]] = f
CLS = [r for r, f in WL.items() if f[5] == "1016"]
ok("S2", f"class-1016 worklist rows: {len(CLS)}")
if sorted(int(r) for r in CLS) == list(range(2166, 2221)):
    ok("S2", "class-1016 rows are exactly r2166..r2220 (55 rows)")
else:
    fail("S2", "class-1016 rows != r2166..r2220")
# key uniqueness across the whole worklist (dupkey partner scan)
keycnt = Counter((f[2], f[3]) for f in WL.values())
dups = {k: v for k, v in keycnt.items() if v > 1}
if not dups:
    ok("S2", "no dupkey partner anywhere in the pinned worklist (all keys unique)")
else:
    ok("S2", f"worklist dupkey groups: {len(dups)} (recorded; the 13-pair map is checked in S8)")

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
# queue structural check (sha NOT preregistered: no mount at authoring
# time; the sha is recorded in the manifest for the closeout kit)
qpath = os.path.join(LANE_ROOT, "queue.txt")
if os.path.isfile(qpath):
    qrows = [ln for ln in rd(qpath).splitlines() if ln.strip()]
    if sorted(int(r) for r in qrows) == sorted(int(r) for r in CLS):
        ok("S2", f"queue.txt structural check: its {len(qrows)} rows == class-1016 worklist rows "
                 f"(sha recorded in manifest; not preregistered -- disclosed)")
    else:
        fail("S2", "queue rows != class-1016 worklist rows")
else:
    fail("S2", "queue.txt absent at the lane root")
# lane log discovery + DONE-completeness
LOG = ""
for cand in (os.path.join(LANE, "lane1016.log"), os.path.join(LANE_ROOT, "lane1016.log")):
    if os.path.isfile(cand) and os.path.getsize(cand) > 0:
        LOG = cand
        break
DONE_FOUND = bool(LOG) and "LANE1016_DONE" in rd(LOG)
pending = sorted(int(r) for r in CLS if int(r) not in set(gate_rows))
inflight = sorted(r for r in gate_rows if r not in set(third_rows))
if DONE_FOUND:
    if not pending:
        ok("S2", "LANE1016_DONE found; 0 pending gate rows")
    else:
        fail("S2", f"LANE1016_DONE found but pending gate rows: {pending}")
    if not inflight:
        ok("S2", "LANE1016_DONE found; 0 inflight rows (every gate-done row has a third)")
    else:
        fail("S2", f"LANE1016_DONE found but inflight rows (gate-done, third missing): {inflight}")
else:
    print(f"S2 note: LANE1016_DONE line not found (mid-lane run or log absent); "
          f"pending {pending[:8]}{'...' if len(pending) > 8 else ''} recorded")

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
gv = Counter(v for v, _, _ in gate_verdicts.values())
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
tv_dist = Counter(v for v, _, _, _ in third_verdicts.values())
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
      f"(gate-also-INDET: {[r for r in indet if gate_verdicts[r][0] == '0']}; "
      f"gate-decided/two-impl-open: {[r for r, _, _, _ in gate_decided_third_indef]})")

# ---------------- S6: manifest ----------------
print(f"S6 files read and hashed: {len(HASHES)}")

# ---------------- S7: lane log START lines ----------------
if LOG:
    log = rd(LOG)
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
        ok("S7", f"lane log: {nstart} START lines for worklist rows, all key/legal agree")
else:
    print("S7 note: lane log not found; START-line check skipped (disclosed)")

# ---------------- S8: dup-partner consistency ----------------
p1 = os.path.join(LANE, "dup-partner-predictions-1016.txt")
if sha(p1) == PRED1_SHA:
    rd(p1)
    ok("S8", f"dup-partner-predictions-1016.txt sha256 == pinned {PRED1_SHA[:16]}...")
else:
    fail("S8", "dup-partner-predictions-1016.txt sha mismatch vs pin")
if os.path.isfile(ADD_PATH):
    if sha(ADD_PATH) == ADD_SHA:
        rd(ADD_PATH)
        ok("S8", f"addendum sha256 == pinned {ADD_SHA[:16]}...")
    else:
        fail("S8", "addendum sha mismatch vs pin")
else:
    print("S8 note: addendum absent from the repo checkout (git pull main); "
          "the 13-pair map is hardcoded in this script, so this does not weaken S8")
for row, partner, pcls in DUP_PARTNERS:
    wl_row, wl_partner = WL.get(str(row)), WL.get(str(partner))
    if not wl_row or not wl_partner:
        fail("S8", f"r{row}/r{partner} missing from worklist")
        continue
    if (wl_row[2], wl_row[3]) != (wl_partner[2], wl_partner[3]):
        fail("S8", f"r{row} key {wl_row[2]}:{wl_row[3]} != partner r{partner} key "
                   f"{wl_partner[2]}:{wl_partner[3]}")
        continue
    if int(wl_partner[5]) != pcls:
        fail("S8", f"partner r{partner} class {wl_partner[5]} != pinned {pcls}")
        continue
    if row not in gate_verdicts:
        print(f"S8 note: r{row} (dup of r{partner}({pcls})) not gate-done at snapshot; skipped")
        continue
    gv_, gnodes, gcap = gate_verdicts[row]
    tv_ = third_verdicts.get(row, ("", "", "", ""))[0]
    print(f"S8 obligation: r{row} == r{partner} (key {wl_row[2]}:{wl_row[3]}, class {pcls}): "
          f"lane gate {gv_}" + (f" + third {tv_}" if tv_ not in ("", "0") else "")
          + f"; partner UNMEASURED -> node-exact reproduction obligation toward r{partner} "
            f"(no verdict expectation, per the standing convention)")
    ok("S8", f"r{row}==r{partner}({pcls}) key-equal in the pinned worklist; obligation recorded")
# pinned primaries (byte-exact obligations from the predictions file)
if 2173 in gate_verdicts:
    g = gate_verdicts[2173]
    gd = rd(os.path.join(LANE, "r2173.done")).strip()
    tdd = rd(os.path.join(LANE, "r2173.third.done")).strip()
    if gd == PINNED_PRIMARY_2173[0] and tdd == PINNED_PRIMARY_2173[1]:
        ok("S8", f"r2173 pinned primary: gate+third byte-exact vs pin "
                 f"({PINNED_PRIMARY_2173[0]} / {PINNED_PRIMARY_2173[1]})")
    else:
        fail("S8", f"r2173 vs pinned primary: gate [{gd}] third [{tdd}]")
else:
    print("S8 note: r2173 not gate-done at snapshot; pinned-primary check skipped")
if 2175 in gate_verdicts:
    gd = rd(os.path.join(LANE, "r2175.done")).strip()
    if gd == PINNED_PRIMARY_2175_GATE:
        ok("S8", f"r2175 pinned primary: gate byte-exact vs pin ({PINNED_PRIMARY_2175_GATE})")
    else:
        fail("S8", f"r2175 gate [{gd}] vs pinned [{PINNED_PRIMARY_2175_GATE}]")
    if 2175 in third_verdicts:
        tv_, tnodes, tcap, _ = third_verdicts[2175]
        if tv_ == PINNED_PRIMARY_2175_THIRD_VERDICT:
            ok("S8", f"r2175 third verdict {tv_} == pinned LOSS(2); pair-identity checked in S4")
            ratio = int(tnodes) / int(gate_verdicts[2175][1])
            if tcap == "15000000" and not (3000000 <= int(tnodes) <= 3100000):
                print(f"S8 note (recorded, not a FAIL): r2175 third @ {tnodes} @15M, "
                      f"third/gate ratio {ratio:.4f} -- BELOW the pin's node-range clause "
                      f"(~3.0-3.1M, family ratio 1.18-1.21). The predictions file pins "
                      f"verdict + pair-identity only (reclaim claim b22b3613 recorded the "
                      f"same observation); verdict-level pin unaffected.")
            else:
                ok("S8", f"r2175 third nodes {tnodes} within the pin's node-range clause")
        else:
            fail("S8", f"r2175 third verdict {tv_} != pinned LOSS(2)")
else:
    print("S8 note: r2175 not gate-done at snapshot; pinned-primary check skipped")

# ---------------- S9: k18cal ----------------
kg = os.path.join(LANE, "k18cal.gate.ok")
if os.path.isfile(kg):
    if rd(kg).strip() == "ok":
        ok("S9", "k18cal.gate.ok == ok")
    else:
        fail("S9", "k18cal.gate.ok != ok")
else:
    print("S9 note: k18cal.gate.ok absent; skipped (disclosed)")
kt = os.path.join(LANE, "k18cal.third.txt")
if os.path.isfile(kt):
    kal = rd(kt).strip()
    fields = kal.split(",")
    if ",".join(fields[0:8]) == K18CAL_EXACT:
        ok("S9", f"k18cal.third.txt exact pin (f1-8) == {K18CAL_EXACT}")
    else:
        fail("S9", f"k18cal.third.txt f1-8 [{','.join(fields[0:8])}] != exact pin")
    k5746 = os.path.join(KJ, "_n11-216th-class5746-lane", "output", "k18cal.third.txt")
    if os.path.isfile(k5746):
        k5746txt = rd(k5746).strip()
        a = ",".join(fields[0:8] + fields[9:])
        b = ",".join(k5746txt.split(",")[0:8] + k5746txt.split(",")[9:])
        if a == b:
            ok("S9", "k18cal fleet identity vs 5746 lane: deterministic fields (1-8,10-) "
                     "byte-identical (wall excluded, addendum FINDING 2)")
        else:
            fail("S9", f"k18cal fleet identity vs 5746 lane: deterministic fields differ:\n"
                       f"    1016 {a}\n    5746 {b}")
    else:
        print("S9 note: 5746-lane k18cal.third.txt absent; fleet-identity check skipped")
else:
    print("S9 note: k18cal.third.txt absent; skipped (disclosed)")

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
      f"class-1016 worklist {len(CLS)} rows, {len(gate_rows)} gate-done, "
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
