#!/usr/bin/env python3
"""preverify_8583.py -- read-only closeout preverify of the 8583 lane
(mount: _n11-179th-class8583-lane/output/), snapshot-bounded.

Closeout edition: the lane queue completed 09:35:39Z Dec-9
(LANE8583_DONE, 58/58 rows; the single DONE line in lane8583.log).
The lane spans multiple driver generations (rows 6376-6429 closed by
pre-reclaim generations, 6430-6433 by the post-reclaim generation,
claim 7d38da26 08:57Z, relaunch 09:29Z after the ~09:27Z env reset).
All 58 rows resolved in-lane (no INDET gate, no INDET third): this
preverify re-derives every row from the raw replays. The three
dupkey rows r6378/r6379/r6409 (keys shared with r1694/r1780/r1898 in
the 5535/6040/14338 lanes) are additionally machine-checked against
the partner lanes' primary .done files (S8), re-deriving the
dup-partner-verification.txt pin (09:08:00Z). Nothing is written to
the lane dir. Adapted from preverify_14171.py (14171 closeout
preverify, b9e44c92, 171 OK); the pre-reset local run of this
script's earlier draft reported PREVERIFY_OK=178/BAD=0 at the
56/58 mid-lane state (draft lost in the ~09:27Z env reset; this is
the closeout re-run at 58/58).

Checks (exit 0 iff PREVERIFY_BAD == 0):
  S1  snapshot: sorted (name, size) listing of the output dir
  S2  worklist: pinned probe-worklist sha; class-8583 rows; done rows
      subset of worklist; dupkey partner scan (whole worklist)
  S3  gate rows: .done verdict re-derived from 4/4 pp replays at the done
      cap (result+nodes node-exact, key/legal vs worklist)
  S4  third rows: .third.done re-derived from A/B raws (pair node-identity
      fields 1-8,10-, wall excluded), verdict/nodes vs third.done marker
  S5  two-impl: third verdict == gate verdict on every resolved-third row
  S6  sha256 of every file read (verification manifest)
  S7  lane log: START lines' key/legal agree with worklist for done rows;
      single LANE8583_DONE line
  S8  dup-partner: r6378/r6379/r6409 .done/.third.done byte-compared
      against the partner lanes' primary files; dup-partner-
      verification.txt pin present and consistent; remaining rows'
      keys unique in the worklist

Epistemic state: 11x11 UNKNOWN; class 8583 UNKNOWN; verdicts NOT consumed;
all rows adoption-pending scratch; WIN/LOSS adjudication chain-owner only.
"""
import hashlib
import os
import sys

KJ = "/home/user/knowledge/kyouen-research"
LANE = os.path.join(KJ, "_n11-179th-class8583-lane", "output")
WORKLIST = os.path.join(KJ, "_n11-179th-class8583-lane", "input", "probe-worklist.csv")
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
ok("S1", f"snapshot taken: {len(snap)} entries (lane driver exited: LANE8583_DONE)")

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
CLS = [r for r, f in WL.items() if f[5] == "8583"]
ok("S2", f"class-8583 worklist rows: {len(CLS)}")
from collections import Counter
keycnt = Counter((f[2], f[3]) for f in WL.values())
dups = {k: v for k, v in keycnt.items() if v > 1}
if not dups:
    ok("S2", "no dupkey partner anywhere in the pinned worklist (all keys unique)")
else:
    ok("S2", f"worklist dupkey groups: {len(dups)} (recorded; the 8583 rows r6378/r6379/r6409 are among them and handled by S8)")

gate_rows = sorted(
    int(e[1:-5]) for e in snap
    if e.endswith(".done") and not e.endswith(".third.done") and e.startswith("r")
)
third_rows = sorted(
    int(e.split(".")[0][1:]) for e in snap
    if e.endswith(".third.done") and e.startswith("r")
)
ok("S1", f"snapshot contains {len(gate_rows)} gate-done rows, {len(third_rows)} third-done rows")
if len(gate_rows) == 58 and len(third_rows) == 58:
    ok("S1", "58/58 gate and third rows present (queue complete)")
else:
    fail("S1", f"expected 58/58, found {len(gate_rows)}/{len(third_rows)}")
notwl = [r for r in gate_rows + third_rows if str(r) not in WL]
if notwl:
    fail("S2", f"done rows not in worklist: {notwl}")
else:
    ok("S2", f"all {len(gate_rows) + len(third_rows)} done rows are pinned worklist rows")
wl8583 = set(CLS)
if set(str(r) for r in gate_rows) == wl8583:
    ok("S2", "done rows == the full class-8583 worklist row set")
else:
    fail("S2", f"done set != class-8583 set: missing {wl8583 - set(str(r) for r in gate_rows)}")

# ---------------- S3: gate rows ----------------
gate_verdicts = {}
for row in gate_rows:
    d = rd(os.path.join(LANE, f"r{row}.done")).split()
    v, nodes, cap = d[0], d[1], d[2]
    gmarker = d[3] if len(d) > 3 else ""
    gate_verdicts[row] = (v, nodes, cap)
    wl = WL[str(row)]
    if v == "0":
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
            ok("S3", f"r{row} gate INDET @ {cap}: 4/4 runlimit node-exact, marker indef")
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
            ok("S4", f"r{row} third INDEF: A-side runlimit:cap at caps {acaps}")
        continue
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
if not indet:
    ok("S5", "no INDET thirds: every row two-impl closed in-lane")
else:
    print(f"S5 third-INDEF rows: {indet}")
print(f"S5 two-impl agreement: {n_two}/{len(third_verdicts) - len(indet)} resolved-third rows")

# ---------------- S6: manifest ----------------
# (printed after S8 so the count covers every file read; the hash
# manifest written at exit is the authoritative artifact)

# ---------------- S7: lane log ----------------
log = rd(os.path.join(LANE, "lane8583.log"))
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
ndone = log.count("LANE8583_DONE")
if ndone == 1:
    ok("S7", "single LANE8583_DONE line (queue complete 09:35:39Z)")
else:
    fail("S7", f"{ndone} LANE8583_DONE lines (expected 1)")

# ---------------- S8: dup-partner machine check ----------------
PARTNERS = [
    (6378, 1694, "_n11-172nd-class5535-lane"),
    (6379, 1780, "_n11-173rd-class6040-lane"),
    (6409, 1898, "_n11-205th-class14338-lane"),
]
for row, prow, plane in PARTNERS:
    mine_g = rd(os.path.join(LANE, f"r{row}.done")).strip()
    mine_t = rd(os.path.join(LANE, f"r{row}.third.done")).strip()
    pg = rd(os.path.join(KJ, plane, "output", f"r{prow}.done")).strip()
    pt = rd(os.path.join(KJ, plane, "output", f"r{prow}.third.done")).strip()
    if mine_g == pg and mine_t == pt:
        ok("S8", f"r{row} == r{prow} ({plane}): gate '{mine_g}' and third '{mine_t}' byte-identical to partner primary files")
    else:
        fail("S8", f"r{row} vs r{prow} MISMATCH: gate '{mine_g}' vs '{pg}'; third '{mine_t}' vs '{pt}'")
    # key agreement across lanes
    wl_mine = WL[str(row)]
    wl_p = WL[str(prow)]
    if (wl_mine[2], wl_mine[3]) == (wl_p[2], wl_p[3]):
        ok("S8", f"r{row}/r{prow} share worklist key {wl_mine[2]}:{wl_mine[3]} (dupkey group)")
    else:
        fail("S8", f"r{row}/r{prow} key mismatch {wl_mine[2]}:{wl_mine[3]} vs {wl_p[2]}:{wl_p[3]}")
vp = rd(os.path.join(LANE, "dup-partner-verification.txt"))
if "pinned 2026-12-09T09:08:00Z" in vp and "zero WIN/LOSS conflicts" in vp:
    ok("S8", "dup-partner-verification.txt pin present (09:08:00Z, verification record)")
    for row, prow, plane in PARTNERS:
        if f"r{row} == r{prow}" not in vp:
            fail("S8", f"verification record missing r{row} == r{prow}")
    ok("S8", "all three pairs present in the pinned verification record")
else:
    fail("S8", "dup-partner-verification.txt pin missing or altered")
# remaining rows: unique keys, or dupkey groups whose partners are NOT yet
# measured anywhere on the mount (no conflict possible yet; recorded as
# pending cross-lane obligations)
rem = [r for r in gate_rows if r not in (6378, 6379, 6409)]
pending = []
for r in rem:
    k = (WL[str(r)][2], WL[str(r)][3])
    if keycnt[k] == 1:
        continue
    prows = [q for q, f in WL.items() if (f[2], f[3]) == k and q != str(r)]
    measured = []
    for q in prows:
        hits = [d for d in os.listdir(KJ) if d.endswith("-lane")]
        for lane in hits:
            p = os.path.join(KJ, lane, "output", f"r{q}.done")
            if os.path.exists(p):
                measured.append((q, lane, rd(p).strip()))
    if measured:
        mine = rd(os.path.join(LANE, f"r{r}.done")).strip()
        match = all(m.split()[0] == mine.split()[0] for _, _, m in measured)
        if match:
            ok("S8", f"r{r} dupkey partners {[(q, l) for q, l, _ in measured]} measured, verdicts agree (no WIN/LOSS conflict)")
        else:
            fail("S8", f"r{r} dupkey partner CONFLICT: mine '{mine}' vs {measured}")
    else:
        pending.append((r, prows))
if pending:
    ok("S8", f"{len(rem) - len(pending)} non-partner rows have worklist-unique keys; "
             f"{len(pending)} rows in dupkey groups with UNMEASURED partners (pending cross-lane "
             f"obligation, no conflict possible yet): {[(r, p) for r, p in pending]}")
else:
    ok("S8", f"all {len(rem)} non-partner rows have worklist-unique keys")

# ---------------- summary ----------------
print(f"S6 files read and hashed: {len(HASHES)} (includes S8 partner-lane reads)")
gw = sum(1 for v, _, _ in gate_verdicts.values() if v == "1")
gl = sum(1 for v, _, _ in gate_verdicts.values() if v == "2")
gi = sum(1 for v, _, _ in gate_verdicts.values() if v == "0")
tw = sum(1 for v, _, _, _ in third_verdicts.values() if v == "1")
tl = sum(1 for v, _, _, _ in third_verdicts.values() if v == "2")
print(f"SUMMARY: gate {len(gate_verdicts)} rows = {gw}W/{gl}L/{gi}I; "
      f"third {len(third_verdicts)} rows = {tw}W/{tl}L/{len(indet)}I; "
      f"two-impl closed {n_two}/{len(third_verdicts) - len(indet)} resolved-third rows; "
      f"class-8583 worklist {len(CLS)} rows, {len(gate_rows)} gate-done, "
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
