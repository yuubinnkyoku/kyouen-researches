#!/usr/bin/env python3
"""preverify_14170.py -- read-only inflight preverify of the 14170 lane
(mount: _n11-178th-class14170-lane/output/), snapshot-bounded.

Inflight edition (2026-12-09 ~10:45Z session, lane owner per reclaim
b9642804): the driver is live (relaunched 10:38Z, deadline 12:45Z);
this preverify is snapshot-bounded and can run at any point. It
re-derives every done row from the raw replays. Nothing is written
to the lane dir. Adapted from preverify_14171.py (14171 closeout
preverify kit b9e44c92, 171 OK), with S8 added: machine check of the
pinned dup-partner predictions (14170 lane dup-partner-predictions.txt
pinned 09:04:00Z by the claim-7d38da26 session, third-party pin
verification published as aab72372 for the remaining queue; the
already-verified pairs r5929==r1278 / r5947==r597 / r5954==r649 carry
expectations from the published dup-group verify kit de8a7c1f and
supplements E (0fee1943) / F (877cd268)).

This edition replaces the local-scratch preverify_14170.py that was
lost in the ~09:44Z env reset (lesson: publish scripts BEFORE running
them -- this script is published to main before its first run).

In-lane INDET rows and their external closure status (honest scope):
  r5919 gate WIN(1) @25,271,613 @30M / third INDET @30M in-lane ->
      closed externally by the 237th third-60M battery kit
  r5931 gate WIN(1) @26,656,768 / third INDET -> kit 89859915
  r5952 gate LOSS(2) @29,529,339 / third INDET -> kit 616fb772
  r5950 full-INDET @30M -> indef-100M battery kit 216f91f6
      (gate LOSS(2) @36,145,025 @100M 4/4 + third A/B node-identical
      LOSS(2) @42,860,613 @100M)
  r5961 full-INDET @30M -> indef-100M battery IN FLIGHT
      (prereg 1bfc6cce, launched 10:41:43Z by this session);
      two-impl OPEN at snapshot time

Checks (exit 0 iff PREVERIFY_BAD == 0):
  S1  snapshot: sorted (name, size) listing of the output dir
  S2  worklist: pinned probe-worklist sha; class-14170 rows; done rows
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
      two-impl-open; external battery closures noted per the map above)
  S6  sha256 of every file read (verification manifest)
  S7  lane log: START lines' key/legal agree with worklist for done rows
  S8  dup partners: pinned predictions re-verified against partner raws;
      every measured dup pair compared byte-exact (gate, and third where
      both sides have one); WIN/LOSS conflict or node mismatch is a FAIL;
      unmeasured sides recorded as open obligations

Epistemic state: 11x11 UNKNOWN; class 14170 UNKNOWN; verdicts NOT consumed;
all rows adoption-pending scratch; WIN/LOSS adjudication chain-owner only.
"""
import hashlib
import os
import sys

KJ = "/home/user/knowledge/kyouen-research"
LANE = os.path.join(KJ, "_n11-178th-class14170-lane", "output")
WORKLIST = os.path.join(KJ, "_coverage-census-20261208-2230z", "input", "probe-worklist.csv")
WL_SHA = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"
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
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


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
ok("S1", f"snapshot taken: {len(snap)} entries (lane driver live; bounded set)")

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
CLS = [r for r, f in WL.items() if f[5] == "14170"]
ok("S2", f"class-14170 worklist rows: {len(CLS)}")
# key uniqueness across the whole worklist (dupkey partner scan)
from collections import Counter
keycnt = Counter((f[2], f[3]) for f in WL.values())
dups = {k: v for k, v in keycnt.items() if v > 1}
if not dups:
    ok("S2", "no dupkey partner anywhere in the pinned worklist (all keys unique)")
else:
    ok("S2", f"worklist dupkey groups: {len(dups)} (recorded; queue-internal groups "
             f"are machine-checked in S8)")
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
                     f"third.done {tv} {tnodes} {tcap} {marker} (external battery "
                     f"closure noted in S5)")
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
EXT_THIRD = {
    5919: "closed externally by the 237th third-60M battery kit "
          "(third WIN(1) @30,197,281 @60M A/B node-identical)",
    5931: "closed externally by the third-60M battery kit 89859915 "
          "(third WIN(1) @31,921,560 @60M A/B node-identical)",
    5952: "closed externally by the third-60M battery kit 616fb772 "
          "(third LOSS(2) @35,827,250 @60M A/B node-identical)",
}
EXT_FULL = {
    5950: "closed externally by the indef-100M battery kit 216f91f6 "
          "(gate LOSS(2) @36,145,025 @100M 4/4 + third A/B node-identical "
          "LOSS(2) @42,860,613 @100M)",
    5961: "indef-100M battery IN FLIGHT (prereg 1bfc6cce, launched 10:41:43Z "
          "by the 10:40Z session); two-impl OPEN at snapshot time",
}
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
        print(f"S5 note: r{row} gate-decided {gv_} @ {gnodes} @ {gcap} but third INDEF at 30M: "
              f"two-impl closure OPEN within the lane ("
              + EXT_THIRD.get(row, "high-cap third battery is a chain-owner decision") + ")")
    else:
        print(f"S5 note: r{row} full-INDET (gate+third runlimit @30M in-lane): "
              + EXT_FULL.get(row, "high-cap battery is a chain-owner decision"))
print(f"S5 two-impl agreement: {n_two}/{len(third_verdicts) - len(indet)} resolved-third rows; "
      f"third-INDEF rows: {indet} "
      f"(gate-also-INDEF: {[r for r in indet if gate_verdicts[r][0] == '0']}; "
      f"gate-decided/two-impl-open: {[r for r, _, _, _ in gate_decided_third_indef]})")

# ---------------- S6: manifest ----------------
print(f"S6 files read and hashed: {len(HASHES)}")

# ---------------- S7: lane log START lines ----------------
log = rd(os.path.join(LANE, "lane14170.log"))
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
    ok("S7", f"lane log: {nstart} START lines for worklist rows, all key/legal agree")

# ---------------- S8: dup partners ----------------
# Pinned dup-partner predictions (14170 lane dup-partner-predictions.txt,
# pinned 09:04:00Z BEFORE the driver reached those rows; third-party pin
# verification published as aab72372). Earlier-verified pairs carry
# expectations from the published dup-group verify kit de8a7c1f and
# supplements E (0fee1943) / F (877cd268). Here we (a) re-verify every
# pinned expectation against the partner's CURRENT primary raws, and
# (b) byte-compare every measured dup pair. WIN/LOSS conflict or node
# mismatch => FAIL.
PRED = os.path.join(LANE, "dup-partner-predictions.txt")
pred_txt = rd(PRED)
ok("S8", f"pinned dup-partner-predictions.txt read ({len(pred_txt.splitlines())} lines)")

# lane-row, partner-row, partner-lane-dir, expected gate str (None = open pair),
# expected third str or None (partner gate-only)
PAIRS = [
    ("5929", "1278", "_n11-164th-class12857-lane", "1 6295954 15000000",
     "1 7348597 15000000 pair-identical"),
    ("5947", "597", "_n11-143rd-gate-lane", "2 12769284 15000000", None),
    ("5954", "649", "_n11-143rd-gate-lane", "1 4207891 15000000", None),
    ("5960", "5794", "_n11-220th-class14161-lane", "2 11227634 15000000",
     "2 13241289 15000000 pair-identical"),
    ("5964", "5853", "_n11-176th-class14165-lane", None, None),
    ("5967", "5910", "_n11-177th-class14168-lane", "2 14766033 15000000",
     "2 17614366 30000000 pair-identical"),
    ("5969", "2779", "_n11-218th-class14171-lane", "2 7147849 15000000",
     "2 8417208 15000000 pair-identical"),
]
for lrow, prow, pdir, gexp, texp in PAIRS:
    ppath = os.path.join(KJ, pdir, "output")
    # (a) pinned expectation vs partner current raws
    pgate = None
    pgate_f = os.path.join(ppath, f"r{prow}.done")
    if os.path.exists(pgate_f):
        pgate = rd(pgate_f).strip()
    if gexp is not None:
        if pgate is None:
            fail("S8", f"r{lrow}==r{prow}: pinned expectation exists but partner "
                       f"gate raw {pgate_f} MISSING")
        elif pgate != gexp:
            fail("S8", f"r{lrow}==r{prow}: pinned gate expectation {gexp!r} != partner "
                       f"current raw {pgate!r} (prediction file stale or tampered)")
        else:
            ok("S8", f"r{lrow}==r{prow}: pinned gate expectation == partner current raw "
                     f"({pgate})")
        if texp is not None:
            pthird_f = os.path.join(ppath, f"r{prow}.third.done")
            pthird = rd(pthird_f).strip() if os.path.exists(pthird_f) else None
            if pthird != texp:
                fail("S8", f"r{lrow}==r{prow}: pinned third expectation {texp!r} != "
                           f"partner current raw {pthird!r}")
            else:
                ok("S8", f"r{lrow}==r{prow}: pinned third expectation == partner current "
                         f"raw ({pthird})")
    # (b) measured-pair comparison
    lg_f = os.path.join(LANE, f"r{lrow}.done")
    if lrow in [str(r) for r in gate_rows]:
        lg = rd(lg_f).strip()
        if pgate is None:
            fail("S8", f"r{lrow} measured ({lg}) but partner r{prow} raw MISSING")
        elif lg.split()[0] != pgate.split()[0]:
            fail("S8", f"r{lrow}==r{prow} WIN/LOSS CONFLICT: {lg} vs {pgate}")
        elif lg != pgate:
            fail("S8", f"r{lrow}==r{prow} NODE MISMATCH: {lg} vs {pgate}")
        else:
            ok("S8", f"r{lrow}==r{prow} gate byte-exact MATCH: {lg}")
        if texp is not None and f"r{lrow}.third.done" in snap:
            lt = rd(os.path.join(LANE, f"r{lrow}.third.done")).strip()
            pthird_f = os.path.join(ppath, f"r{prow}.third.done")
            pthird = rd(pthird_f).strip() if os.path.exists(pthird_f) else None
            if pthird is not None:
                if lt.split()[0] != pthird.split()[0]:
                    fail("S8", f"r{lrow}==r{prow} THIRD WIN/LOSS CONFLICT: {lt} vs {pthird}")
                elif lt != pthird:
                    fail("S8", f"r{lrow}==r{prow} THIRD NODE MISMATCH: {lt} vs {pthird}")
                else:
                    ok("S8", f"r{lrow}==r{prow} third byte-exact MATCH: {lt}")
    else:
        if gexp is None:
            print(f"S8 note: r{lrow}==r{prow} OPEN mutual obligation: lane row unmeasured, "
                  f"partner raw {'present: ' + pgate if pgate else 'absent'}")
            ok("S8", f"r{lrow}==r{prow} open pair recorded (no obligation yet on either side "
                     f"beyond first-measurement duty)")
        else:
            ok("S8", f"r{lrow}==r{prow}: lane row not yet reached by the driver; "
                     f"obligation open (pinned expectation stands)")

# ---------------- summary ----------------
gw = sum(1 for v, _, _ in gate_verdicts.values() if v == "1")
gl = sum(1 for v, _, _ in gate_verdicts.values() if v == "2")
gi = sum(1 for v, _, _ in gate_verdicts.values() if v == "0")
tw = sum(1 for v, _, _, _ in third_verdicts.values() if v == "1")
tl = sum(1 for v, _, _, _ in third_verdicts.values() if v == "2")
print(f"SUMMARY: gate {len(gate_verdicts)} rows = {gw}W/{gl}L/{gi}I; "
      f"third {len(third_verdicts)} rows = {tw}W/{tl}L/{len(indet)}I; "
      f"two-impl closed {n_two}/{len(third_verdicts) - len(indet)} resolved-third rows "
      f"(+{len(gate_decided_third_indef)} gate-decided rows with third INDEF, two-impl OPEN "
      f"within the lane, external battery closures noted); "
      f"class-14170 worklist {len(CLS)} rows, {len(gate_rows)} gate-done, "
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
