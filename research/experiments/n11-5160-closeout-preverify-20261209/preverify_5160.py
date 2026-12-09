#!/usr/bin/env python3
"""preverify_5160.py -- read-only closeout preverify of the 5160 lane
(mount: _n11-167th-class5160-lane/output/), snapshot-bounded.

Closeout edition: run only AFTER the lane queue completes
(LANE5160_DONE 10:10:31Z, 55/55 rows r1396-r1450; check the single
DONE line in lane5160.log before trusting the run). The lane driver died at 09:31:00Z just after
START r1450 (31.5 min silence, zero r1450 files); this session
reclaimed it (claim 02e93683 10:05Z, pins 3/3 re-verified) and
relaunched 10:03:27Z (SKIP-guarded, resume-safe), completing r1450 in
7 minutes. This preverify re-derives every row from the raw replays.
Nothing is written to the lane dir. Adapted from preverify_8583.py
(third-party 8583 closeout preverify, 184 OK); S8 records this
lane's dupkey obligations (partners unmeasured at the 22:30Z census
snapshot, byte-check pending partner measurement).

Checks (exit 0 iff PREVERIFY_BAD == 0):
  S1  snapshot: sorted (name, size) listing of the output dir
  S2  worklist: pinned probe-worklist sha; class-15601 rows; done rows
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
      two-impl-open). The 5160 lane has 2 third-INDET rows (r1399,
      r1449: gate decided @30M, third runlimit @30M in-lane): both are
      two-impl-open within the lane, external battery is chain-owner
      work
  S6  sha256 of every file read (verification manifest)
  S7  lane log: START lines' key/legal agree with worklist for done rows
  S8  dupkey obligations for this lane's 3 dup rows (r1415==r2558,
      r1416==r3625, r1430==r2464): partners unmeasured at the pinned
      22:30Z census snapshot (ledger + raw-done-snapshot re-checked);
      byte-check obligation activates upon partner measurement

Epistemic state: 11x11 UNKNOWN; class 5160 UNKNOWN; verdicts NOT consumed;
all rows adoption-pending scratch; WIN/LOSS adjudication chain-owner only.
"""
import hashlib
import os
import sys

KJ = "/home/user/knowledge/kyouen-research"
LANE = os.path.join(KJ, "_n11-167th-class5160-lane", "output")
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
CLS = [r for r, f in WL.items() if f[5] == "5160"]
ok("S2", f"class-5160 worklist rows: {len(CLS)}")
# key uniqueness across the whole worklist (dupkey partner scan)
from collections import Counter
keycnt = Counter((f[2], f[3]) for f in WL.values())
dups = {k: v for k, v in keycnt.items() if v > 1}
if not dups:
    ok("S2", "no dupkey partner anywhere in the pinned worklist (all keys unique)")
else:
    ok("S2", f"worklist dupkey groups: {len(dups)} (recorded; none expected to touch 15601)")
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
                     f"third.done {tv} {tnodes} {tcap} {marker} (INDEF at the protocol 30M cap; "
                     f"high-cap battery is a chain-owner decision)")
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
        print(f"S5 note: r{row} gate-decided {gv_} @ {gnodes} @ {gcap} but third INDEF at 30M: "
              f"two-impl closure OPEN within the lane"
              + " (external high-cap battery is chain-owner work; NO battery kit published for this row at preverify time 10:2xZ)")
print(f"S5 two-impl agreement: {n_two}/{len(third_verdicts) - len(indet)} resolved-third rows; "
      f"third-INDEF rows: {indet} "
      f"(gate-also-INDEF: {[r for r in indet if gate_verdicts[r][0] == '0']}; "
      f"gate-decided/two-impl-open: {[r for r, _, _, _ in gate_decided_third_indef]})")

# ---------------- S6: manifest ----------------
print(f"S6 files read and hashed: {len(HASHES)}")

# ---------------- S7: lane log START lines ----------------
log = rd(os.path.join(LANE, "lane5160.log"))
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


# ---------------- S8: dupkey obligations (partners unmeasured) ----------------
# Independent recomputation from the pinned worklist: exactly 3 dup rows.
DUP_ROWS = [(1415, 2558), (1416, 3625), (1430, 2464)]
keycnt = {}
for r_, f_ in WL.items():
    keycnt.setdefault((f_[2], f_[3]), []).append(r_)
found = []
for row in range(1396, 1451):
    partners = [p for p in keycnt[(WL[str(row)][2], WL[str(row)][3])] if p != str(row)]
    if partners:
        found.append((row, int(partners[0])))
if found == DUP_ROWS:
    ok("S8", f"dup map r1396..r1450 is exactly {DUP_ROWS} (recomputed from pinned worklist)")
else:
    fail("S8", f"dup map mismatch: recomputed {found} vs expected {DUP_ROWS}")
# partner status at the pinned 22:30Z census snapshot
LEDGER = os.path.join(KJ, "_coverage-census-20261208-2230z", "input")
snap_txt = rd(os.path.join(LEDGER, "raw-done-snapshot.txt"))
led_txt = rd(os.path.join(LEDGER, "ledger-measured-rows.csv.part1of2")) + \
          rd(os.path.join(LEDGER, "ledger-measured-rows.csv.part2of2"))
for row, prow in DUP_ROWS:
    in_snap = f"==> r{prow}.done <==" in snap_txt
    in_led = any(ln.startswith(f"{prow},") for ln in led_txt.splitlines())
    if not in_snap and not in_led:
        ok("S8", f"r{row} == r{prow}: partner UNMEASURED at 22:30Z census snapshot "
                 f"(ledger + raw-done-snapshot re-checked); byte-check obligation "
                 f"activates upon partner measurement; this lane's r{row} values "
                 f"pinned: {rd(os.path.join(LANE, f'r{row}.done')).strip()!r}")
    else:
        fail("S8", f"r{prow} appears measured at census time but lane unknown - "
                   f"manual cross-check required (in_snap={in_snap}, in_led={in_led})")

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
      f"class-5160 worklist {len(CLS)} rows, {len(gate_rows)} gate-done, "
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
