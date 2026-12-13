#!/usr/bin/env python3
"""From-scratch raw-level closure of the class-20423 lane completion kit
(1000z) FINDING-1 publication gap, 1700z third-party session.

FINDING-1 (1615z session log): the completion kit's in-repo MANIFEST-sha256
pins `output/raw-gate-passes.txt` and `input/lane-output-gather-20423.txt`,
but neither file was published to the repo. This checker closes that gap from
the knowledge-mount lane output dir (`_n11-183rd-class20423-lane/output`):

  S0  transport pins vs the in-repo MANIFEST-sha256 (fetched from GitHub,
      main @ f605e3cc): the gather is REBUILT from the mount per-row raws
      (ls -1 | sort order, 3 completion artifacts excluded) and must match
      the pinned sha256; raw-gate-passes/raw-third/CSV/raw-k18cal/
      verify-report mount copies must match their pins; the 29 gap-rows
      files (r6910/r6911/r6912, published in the repo kit input/) must
      match their per-file pins.
  S1  raw-gate-passes.txt byte re-derivation from the per-row pp .out files.
  S2  raw-third.txt byte re-derivation from the per-row third.A/third.B files.
  S3  per-row gate: .done vs 4/4 node-exact passes vs results CSV
      (58 rows; gate 30M escalations r6908/r6912/r6921/r6930/r6946 with
      15M 4/4 INDET prefixes).
  S4  per-row third: .third.done vs raw-third A/B pair (identical except
      wall_s) vs CSV third fields; two-impl agreement; third-only 30M
      escalation r6900.
  S5  k18cal calibration: 2 gate passes + third vs the standard pin
      (gate 88,0,15000000,2,2794769 / third 2,3206199,1825665).
  S6  lane log: per-row completion lines vs .done/.third.done, escalation
      lines, LANE20423_DONE.
  S7  verify-report consistency vs CSV-derived counts.

Standard 11x11 empty board: UNKNOWN. No verdict is consumed; all rows are
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only; nodes
are df-pn bookkeeping, not win/loss distance.

check.py / build.py were not run (no repo checkout in sandbox; convention
disclosure as in prior kits).
"""

import hashlib
import os
import sys

LANE = "/home/user/knowledge/kyouen-research/_n11-183rd-class20423-lane/output"
ROWS = list(range(6898, 6956))
GATE_ESC = {6908, 6912, 6921, 6930, 6946}   # gate 15M INDET -> 30M
THIRD_ESC = {6900, 6908, 6912, 6921, 6930, 6946}  # third 15M runlimit -> 30M

# In-repo MANIFEST-sha256 pins (repo yuubinnkyoku/kyouen-researches,
# research/experiments/n11-20423-lane-completion-1000z-20261213, main @
# f605e3cc, fetched via GitHub API this session).
PIN = {
    "gather": "ab9c1d9dc49d841b05de0e8a78e3882a028a203fcc3c1f536b8a9849e6f00bd5",
    "raw-gate-passes": "bbc6243d68854c01b8f14d33a82fe3a0f15957d4cc0f66fba846615ce61954a3",
    "raw-third": "3eb431071409cad96058844a91ff49fec51dd2e09ad6719b72061727bb2fbe9d",
    "csv": "2643582e75e081f3a4f20e0a9d219aa992846a745a6ad102c9d11c29aaa5393a",
    "raw-k18cal": "e339f03dc505a82b6cc82cb510a87e93a0a72fdf08aba1f136db0212a69af778",
    "verify-report": "ce4c489834dca6bce2158c96af6b21673930816e6ae046c65b5c360b9641acd6",
}
GAP_PINS = {
    "r6910.15000000.pp1.out": "6c5845d05a07a0928135aef39285eb87898a3b771964ace83e9ba08633db8d2c",
    "r6910.15000000.pp2.out": "6c5845d05a07a0928135aef39285eb87898a3b771964ace83e9ba08633db8d2c",
    "r6910.15000000.pp3.out": "6c5845d05a07a0928135aef39285eb87898a3b771964ace83e9ba08633db8d2c",
    "r6910.15000000.pp4.out": "0c324e3944c733a69dab2d717a42e1143ce915d09285dceb2bd883dec3044c54",
    "r6910.done": "65d65de3e84a95c398838cd6889d9f6af0ee8513ed8d5d10cbd8e3deee59f53c",
    "r6910.third.A.15000000": "6f8123fc77a246ed02fa12eff12c14e45c8ca21176a93f580e8103dfe52fd76a",
    "r6910.third.B.15000000": "1c5b1f8d5615876435428079eaa04669582acf9762cf75e21a560ff06d0d094c",
    "r6910.third.done": "d08232eed2df9b9598ce68cf009d4a54bff9dae79a6fad978b41e6806a0d19d1",
    "r6911.15000000.pp1.out": "91c46372ea84c4c2910358ef3526b519e81d567a3806ecf0278f9c318435d9f6",
    "r6911.15000000.pp2.out": "5203979e780242970e3625fdb42f13af63c5a7e3b9d45389131da7eeb244f284",
    "r6911.15000000.pp3.out": "59dfedf4b5d7dc14f38699eefda9ec3e80ec541b8f6664a41034aba5dee3d8b2",
    "r6911.15000000.pp4.out": "5203979e780242970e3625fdb42f13af63c5a7e3b9d45389131da7eeb244f284",
    "r6911.done": "3fa1cafe283d159072eacc9ff027c5a596a966bb972d05b76394ed05c8bff381",
    "r6911.third.A.15000000": "4430a23c51bc42d842ca28165ac9fed1d11c382b7d941bf3c675a82ffc40addb",
    "r6911.third.B.15000000": "61d248d15ae590e320e98584e02ac9e6420999381086b7f1c9f40cbc15a7bbcc",
    "r6911.third.done": "772304dbc3930bcfd5c53ead17143572f37f310dd68890abcf843defbd66fb3e",
    "r6912.15000000.pp1.out": "07910325327a9676256c3bdb4e02e15a3efd0dfdb6699389cd6bdfbe4fb22618",
    "r6912.15000000.pp2.out": "c81f98bdca2af5d1401a06674b2f835f09b230cb99e6133e33259fefde64437e",
    "r6912.15000000.pp3.out": "24a9438799aedc12bb1ce2cf0e607d67a6ca4d931572a6571697a5f0372e636c",
    "r6912.15000000.pp4.out": "eae06db60e5007ec52fb0f0ab25fa651442de0b2c8c32fbec5b100a4e5b7bdce",
    "r6912.30000000.pp1.out": "124e3ad7d0d18ae4c8738357d0a52c4347a53465cc491f8cb457f6ab3863f75a",
    "r6912.30000000.pp2.out": "901b39cc0167271b9f0a13c60ebc80ba8af77a7833402f4cbae71c279dcf68c6",
    "r6912.30000000.pp3.out": "d4318968eb36ffadff12b1a339426bb9321b97a10e08c61a208420e9fa99e157",
    "r6912.30000000.pp4.out": "84d7431456fa35763c0715004552460e7c41291508a29a8e5315d0f317b1c074",
    "r6912.done": "eb04d4f1c35d19cff1168a4a093495d004d79a7504cc1be1661f6378b3498c4b",
    "r6912.third.A.15000000": "0323ab7158b941b36fd558f133b8868fdc07e487a5fc27a84535e77e50548e1d",
    "r6912.third.A.30000000": "d9447440ec8a15a2e1802151061c86e2ee724d0cfbf0aad8698fef72ff06558d",
    "r6912.third.B.30000000": "09b75537b26ee2b74d97e3726d8a8dfa5708d219407d10cabe4f9621f8ee41dd",
    "r6912.third.done": "7b3b77d3cf06ced62bce034a4030064069eedfd876dae593c2c2da0754b88ee0",
}

OK = 0
BAD = 0


def ok(msg):
    global OK
    OK += 1
    print("ok: " + msg)


def bad(msg):
    global BAD
    BAD += 1
    print("BAD: " + msg)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def rd(name):
    with open(os.path.join(LANE, name), "r") as f:
        return f.read()


# ---------------------------------------------------------------- S0 pins
print("== S0 transport pins (mount vs in-repo MANIFEST-sha256)")
# P1: gather rebuild (build_gather.sh convention: ls -1 | sort, ==> name size
# header + raw bytes; the 3 consolidate artifacts were written after the
# gather was built and are excluded).
artifacts = {"raw-gate-passes.txt", "raw-k18cal.txt", "raw-third.txt"}
names = sorted(n for n in os.listdir(LANE) if n not in artifacts)
buf = []
for n in names:
    p = os.path.join(LANE, n)
    data = open(p, "rb").read()
    buf.append(("==> %s %d\n" % (n, len(data))).encode() + data)
rebuilt = b"".join(buf)
h = hashlib.sha256(rebuilt).hexdigest()
if h == PIN["gather"]:
    ok("P1 gather rebuild from mount raws: %d files, %d bytes, sha256 %s == in-repo pin" % (len(names), len(rebuilt), h))
else:
    bad("P1 gather rebuild sha256 %s != pin %s (%d files, %d bytes)" % (h, PIN["gather"], len(names), len(rebuilt)))
if len(names) != 751:
    bad("P1 expected 751 gather sections, got %d" % len(names))
else:
    ok("P1 gather section count 751")

for label, fname, key in [
    ("P2 raw-gate-passes", "raw-gate-passes.txt", "raw-gate-passes"),
    ("P3 raw-third", "raw-third.txt", "raw-third"),
    ("P4 results CSV", "results-gate-20423.csv", "csv"),
    ("P5 raw-k18cal", "raw-k18cal.txt", "raw-k18cal"),
    ("P6 verify-report", "verify-report-20423.txt", "verify-report"),
]:
    got = sha256(os.path.join(LANE, fname))
    if got == PIN[key]:
        ok("%s mount sha256 == in-repo pin (%s)" % (label, got[:16] + "..."))
    else:
        bad("%s sha256 %s != pin %s" % (label, got, PIN[key]))

# P7: gap-rows per-file pins (29 files published in the repo kit input/)
for fname, pin in sorted(GAP_PINS.items()):
    got = sha256(os.path.join(LANE, fname))
    if got == pin:
        ok("P7 gap-rows pin %s" % fname)
    else:
        bad("P7 gap-rows %s sha256 %s != pin %s" % (fname, got, pin))
ok("P7 gap-rows pinned files: %d (r6910 pp1==pp2==pp3 and r6911 pp2==pp4 byte-identical per equal pins)" % len(GAP_PINS))

# P8: structural
errs = [n for n in os.listdir(LANE) if n.endswith(".err")]
nonempty = [n for n in errs if os.path.getsize(os.path.join(LANE, n)) > 0]
if len(errs) == 254 and not nonempty:
    ok("P8 %d .err files, all empty" % len(errs))
else:
    bad("P8 .err files: %d total, nonempty %s" % (len(errs), nonempty))
dones = [n for n in os.listdir(LANE) if n.endswith(".done") and not n.endswith(".third.done")]
tdones = [n for n in os.listdir(LANE) if n.endswith(".third.done")]
if len(dones) == 58 and len(tdones) == 58:
    ok("P8 58 .done + 58 .third.done")
else:
    bad("P8 done counts: %d/%d" % (len(dones), len(tdones)))
gate_esc_seen = {int(n.split(".")[0][1:]) for n in os.listdir(LANE) if ".30000000.pp1.out" in n}
if gate_esc_seen == GATE_ESC:
    ok("P8 gate 30M escalation rows == {%s}" % ",".join(str(r) for r in sorted(GATE_ESC)))
else:
    bad("P8 gate escalation rows %s != expected" % sorted(gate_esc_seen))
third_esc_seen = {int(n.split(".")[0][1:]) for n in os.listdir(LANE) if ".third.A.30000000" in n}
if third_esc_seen == THIRD_ESC:
    ok("P8 third 30M escalation rows == {%s} (r6900 is third-only)" % ",".join(str(r) for r in sorted(THIRD_ESC)))
else:
    bad("P8 third escalation rows %s != expected" % sorted(third_esc_seen))

# ------------------------------------------------- S1 raw-gate-passes re-derive
print("== S1 raw-gate-passes byte re-derivation from pp .out files")
expected = []
for r in ROWS:
    caps = [15000000] + ([30000000] if r in GATE_ESC else [])
    for cap in caps:
        for pp in range(1, 5):
            body = rd("r%d.%d.pp%d.out" % (r, cap, pp))
            for line in body.splitlines():
                expected.append("r%d,%d,pp%d,%s" % (r, cap, pp, line))
actual = [l for l in rd("raw-gate-passes.txt").splitlines()]
if expected == actual:
    ok("S1 raw-gate-passes == per-row pp.out re-derivation (%d lines, byte-exact)" % len(actual))
else:
    bad("S1 raw-gate-passes re-derivation mismatch (expected %d lines, actual %d)" % (len(expected), len(actual)))
    for i, (e, a) in enumerate(zip(expected, actual)):
        if e != a:
            print("  first diff at line %d:\n   exp: %s\n   act: %s" % (i + 1, e, a))
            break
replay = [l for l in actual if ",replay," in l]
if len(replay) == 252:
    ok("S1 replay line count 252 (58x4 + 5x4 escalations)")
else:
    bad("S1 replay line count %d != 252" % len(replay))

# ------------------------------------------------- S2 raw-third re-derive
print("== S2 raw-third byte re-derivation from third.A/B files")
expected = []
for r in ROWS:
    if r in THIRD_ESC:
        seq = [(15000000, "A"), (30000000, "A"), (30000000, "B")]
    else:
        seq = [(15000000, "A"), (15000000, "B")]
    for cap, side in seq:
        body = rd("r%d.third.%s.%d" % (r, side, cap))
        lines = body.splitlines()
        if len(lines) != 1:
            bad("S2 r%d third.%s.%d has %d lines (expected 1)" % (r, side, cap, len(lines)))
        for line in lines:
            expected.append("r%d,%d,%s,%s" % (r, cap, side, line))
actual = [l for l in rd("raw-third.txt").splitlines()]
if expected == actual:
    ok("S2 raw-third == per-row third.A/B re-derivation (%d lines, byte-exact)" % len(actual))
else:
    bad("S2 raw-third mismatch (expected %d, actual %d)" % (len(expected), len(actual)))
    for i, (e, a) in enumerate(zip(expected, actual)):
        if e != a:
            print("  first diff at line %d:\n   exp: %s\n   act: %s" % (i + 1, e, a))
            break
if len(actual) == 122:
    ok("S2 raw-third 122 lines (52x2 + 6x3)")
else:
    bad("S2 raw-third %d lines != 122" % len(actual))

# ------------------------------------------------- S3 per-row gate
print("== S3 per-row gate: .done vs 4/4 passes vs CSV")
csv = {}
lines = rd("results-gate-20423.csv").splitlines()
hdr = lines[0].split(",")
for l in lines[1:]:
    f = l.split(",")
    csv[int(f[0])] = dict(zip(["row", "key", "legal", "cap", "verdict", "nodes",
                               "third_verdict", "third_nodes", "third_cap", "third_pair"], f))
if len(csv) == 58 and sorted(csv) == ROWS:
    ok("S3 CSV 58 rows r6898..r6955 contiguous")
else:
    bad("S3 CSV row set mismatch (%d rows)" % len(csv))

passes = {}
for l in replay:
    f = l.split(",")
    # r,row,cap,pp,replay,order,stones,legal,is_or,budget,result,nodes,wall,key_lo,key_hi
    passes.setdefault((int(f[0][1:]), int(f[1])), []).append(
        dict(pp=f[2], order=f[4], stones=f[5], legal=f[6], is_or=f[7], budget=int(f[8]),
             result=int(f[9]), nodes=int(f[10]), wall=f[11], key_lo=f[12], key_hi=f[13]))

for r in ROWS:
    done = rd("r%d.done" % r).split()
    dv, dn, dcap = int(done[0]), int(done[1]), int(done[2])
    c = csv[r]
    ps = passes[(r, dcap)]
    if len(ps) == 4 and all(p["result"] == dv and p["nodes"] == dn for p in ps):
        ok("S3 r%d gate 4/4 node-exact verdict=%d nodes=%d cap=%d" % (r, dv, dn, dcap))
    else:
        bad("S3 r%d gate passes not 4/4 node-exact vs .done" % r)
    if all(p["budget"] == dcap for p in ps):
        ok("S3 r%d pass budgets == cap %d" % (r, dcap))
    else:
        bad("S3 r%d pass budget mismatch" % r)
    key = ps[0]["key_lo"] + ":" + ps[0]["key_hi"]
    legal = ps[0]["legal"]
    if all(p["key_lo"] + ":" + p["key_hi"] == key for p in ps):
        ok("S3 r%d 4 passes same key %s" % (r, key))
    else:
        bad("S3 r%d pass key mismatch" % r)
    if key == c["key"] and legal == c["legal"]:
        ok("S3 r%d key/legal match CSV (legal=%s)" % (r, legal))
    else:
        bad("S3 r%d key/legal vs CSV: %s/%s vs %s/%s" % (r, key, legal, c["key"], c["legal"]))
    if dv == int(c["verdict"]) and dn == int(c["nodes"]) and dcap == int(c["cap"]):
        ok("S3 r%d .done verdict/nodes/cap match CSV" % r)
    else:
        bad("S3 r%d .done vs CSV: %d %d %d vs %s %s %s" % (r, dv, dn, dcap, c["verdict"], c["nodes"], c["cap"]))
    if r in GATE_ESC:
        p15 = passes[(r, 15000000)]
        if len(p15) == 4 and all(p["result"] == 0 and p["nodes"] == 15000000 for p in p15):
            ok("S3 r%d 15M prefix 4/4 INDET (nodes=cap)" % r)
        else:
            bad("S3 r%d 15M prefix not 4/4 INDET" % r)

# ------------------------------------------------- S4 per-row third
print("== S4 per-row third: .third.done vs raw-third pair vs CSV")
third = {}
for l in rd("raw-third.txt").splitlines():
    f = l.split(",")
    # r,row,cap,side,third,row,stones,legal,legal,verdict,nodes,?,wall,key_lo,key_hi,clean,...
    third.setdefault(int(f[0][1:]), []).append(
        dict(cap=int(f[1]), side=f[2], stones=f[5], legal=f[6], verdict=int(f[8]),
             nodes=int(f[9]), other=f[10], wall=f[11], key_lo=f[12], key_hi=f[13],
             clean=f[14], tail=",".join(f[15:])))

for r in ROWS:
    td = rd("r%d.third.done" % r).split()
    tv, tn, tcap = int(td[0]), int(td[1]), int(td[2])
    pair = td[3] if len(td) > 3 else None
    c = csv[r]
    ent = [e for e in third[r] if e["cap"] == tcap]
    a = [e for e in ent if e["side"] == "A"]
    b = [e for e in ent if e["side"] == "B"]
    if len(a) == 1 and len(b) == 1:
        ok("S4 r%d third A/B present at cap %d" % (r, tcap))
    else:
        bad("S4 r%d third A/B missing at cap %d (A=%d B=%d)" % (r, tcap, len(a), len(b)))
        continue
    a, b = a[0], b[0]
    if a["verdict"] == tv and a["nodes"] == tn and b["verdict"] == tv and b["nodes"] == tn:
        ok("S4 r%d third A/B verdict/nodes == .third.done (%d @%d)" % (r, tv, tn))
    else:
        bad("S4 r%d third A/B vs .third.done mismatch" % r)
    if a["clean"] == "clean" and b["clean"] == "clean":
        ok("S4 r%d third A/B clean" % r)
    else:
        bad("S4 r%d third clean marker %s/%s" % (r, a["clean"], b["clean"]))
    # pair-identical: all fields except wall and the A/B side label
    fa = {k: v for k, v in a.items() if k not in ("wall", "side")}
    fb = {k: v for k, v in b.items() if k not in ("wall", "side")}
    if fa == fb:
        ok("S4 r%d third pair-identical (wall_s excluded)" % r)
    else:
        bad("S4 r%d third pair differs beyond wall_s" % r)
    if pair == "pair-identical" and c["third_pair"] == "identical":
        ok("S4 r%d pair markers consistent (.third.done & CSV)" % r)
    else:
        bad("S4 r%d pair marker mismatch: %s / csv=%s" % (r, pair, c["third_pair"]))
    key = a["key_lo"] + ":" + a["key_hi"]
    if key == c["key"]:
        ok("S4 r%d third key == CSV key" % r)
    else:
        bad("S4 r%d third key %s != CSV %s" % (r, key, c["key"]))
    if tv == int(c["third_verdict"]) and tn == int(c["third_nodes"]) and tcap == int(c["third_cap"]):
        ok("S4 r%d .third.done verdict/nodes/cap match CSV" % r)
    else:
        bad("S4 r%d .third.done vs CSV third fields mismatch" % r)
    dv = int(rd("r%d.done" % r).split()[0])
    if dv == tv:
        ok("S4 r%d two-impl agreement (gate verdict == third verdict)" % r)
    else:
        bad("S4 r%d two-impl disagreement gate=%d third=%d" % (r, dv, tv))
    if r in THIRD_ESC:
        pre = [e for e in third[r] if e["cap"] == 15000000]
        if len(pre) == 1 and pre[0]["side"] == "A" and pre[0]["verdict"] == 0 and pre[0]["clean"] == "runlimit:cap":
            ok("S4 r%d third 15M prefix A runlimit:cap INDET" % r)
        else:
            bad("S4 r%d third 15M prefix unexpected: %s" % (r, pre))

# ------------------------------------------------- S5 k18cal
print("== S5 k18cal calibration")
k18 = rd("raw-k18cal.txt").splitlines()
k18_gate = [l for l in k18 if ",replay," in l]
k18_third = [l for l in k18 if l.split(",")[3] == "third"]
if len(k18_gate) == 2 and len(k18_third) == 1:
    ok("S5 raw-k18cal structure: 2 gate passes + 1 third")
else:
    bad("S5 raw-k18cal structure: gate=%d third=%d" % (len(k18_gate), len(k18_third)))
for l in k18_gate:
    f = l.split(",")
    # k18cal,15000000,ppN,replay,order,stones,legal,is_or,budget,result,nodes,wall,key_lo,key_hi
    if f[6] == "88" and f[8] == "15000000" and f[9] == "2" and f[10] == "2794769" \
            and f[12] == "1152921504606848033":
        ok("S5 k18cal %s gate 88 legal, 15M, result=2 @2,794,769 (standard pin)" % f[2])
    else:
        bad("S5 k18cal %s gate line unexpected: %s" % (f[2], l))
f = k18_third[0].split(",")
# k18cal,15000000,third,third,k18cal,5,88,88,2,3206199,1825665,wall,key,clean...
if f[8] == "2" and f[9] == "3206199" and f[10] == "1825665" and f[14] == "clean":
    ok("S5 k18cal third 2 @3,206,199 (1,825,665) clean (standard pin)")
else:
    bad("S5 k18cal third line unexpected: %s" % k18_third[0])
# re-derive k18cal lines from lane files
exp_k = []
for pp in ("pp1", "pp2"):
    for line in rd("k18cal.%s.out" % pp).splitlines():
        exp_k.append("k18cal,15000000,%s,%s" % (pp, line))
for line in rd("k18cal.third.txt").splitlines():
    exp_k.append("k18cal,15000000,third,%s" % line)
if exp_k == k18:
    ok("S5 raw-k18cal == lane k18cal file re-derivation (%d lines byte-exact)" % len(k18))
else:
    bad("S5 raw-k18cal re-derivation mismatch")
if rd("k18cal.gate.ok").strip() == "ok":
    ok("S5 k18cal.gate.ok == ok")
else:
    bad("S5 k18cal.gate.ok unexpected")

# ------------------------------------------------- S6 lane log
print("== S6 lane log consistency")
log = rd("lane20423.log").splitlines()
if any("LANE20423_DONE" in l for l in log):
    ok("S6 LANE20423_DONE present")
else:
    bad("S6 LANE20423_DONE missing")
for r in ROWS:
    done = rd("r%d.done" % r).split()
    dv, dn, dcap = int(done[0]), int(done[1]), int(done[2])
    td = rd("r%d.third.done" % r).split()
    tv, tn, tcap = int(td[0]), int(td[1]), int(td[2])
    capstr = "30M" if dcap == 30000000 else "15M"
    gl = [l for l in log if (" r%d " % r) in l and ("%s 4/4 node-exact" % capstr) in l]
    if gl and ("result=%d" % dv) in gl[-1] and ("nodes=%d" % dn) in gl[-1]:
        ok("S6 r%d log gate line == .done (%s @%d)" % (r, dv, dn))
    else:
        bad("S6 r%d log gate line missing/mismatch: %s" % (r, gl[-1] if gl else None))
    tcapstr = "30M" if tcap == 30000000 else "15M"
    tl = [l for l in log if (" r%d " % r) in l and "third pair node-identical" in l]
    if tl and ("cap=%d" % tcap) in tl[-1] and ("result=%d" % tv) in tl[-1] and ("nodes=%d" % tn) in tl[-1]:
        ok("S6 r%d log third line == .third.done (%s @%d)" % (r, tv, tn))
    else:
        bad("S6 r%d log third line missing/mismatch: %s" % (r, tl[-1] if tl else None))
    if r in GATE_ESC:
        el = [l for l in log if (" r%d " % r) in l and "15M 4/4 INDET -> 30M escalation" in l]
        if el:
            ok("S6 r%d log escalation line present" % r)
        else:
            bad("S6 r%d log escalation line missing" % r)

# ------------------------------------------------- S7 verify-report
print("== S7 verify-report consistency")
vr = rd("verify-report-20423.txt")
wins = [r for r in ROWS if csv[r]["verdict"] == "1"]
losses = [r for r in ROWS if csv[r]["verdict"] == "2"]
if "rows_total=58 measured=58 pending=0" in vr and "win=1 loss=57 indef=0" in vr \
        and "win_rows=[6921]" in vr and "two_impl_measured=58 agree=58" in vr \
        and wins == [6921] and len(losses) == 57:
    ok("S7 verify-report counts == CSV-derived (win=1 r6921, loss=57, two_impl 58/58)")
else:
    bad("S7 verify-report vs CSV mismatch (wins=%s)" % wins)

print()
print("CLOSURE_OK=%d CLOSURE_BAD=%d" % (OK, BAD))
sys.exit(0 if BAD == 0 else 1)
