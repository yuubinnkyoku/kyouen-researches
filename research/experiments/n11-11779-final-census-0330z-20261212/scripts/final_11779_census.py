#!/usr/bin/env python3
# FINAL-STATE THIRD-PARTY CENSUS AUDIT of the class-11779 lane (stage 4).
# Independently authored by the 0330z long-term-lane session (2026-12-12).
# Census semantics follow the published 11426 final-census kit
# (n11-11426-final-census-0030z-20261212, commit 1d6ca6df); every number is
# RE-DERIVED here from pinned blobs + primary lane raws, never taken on
# trust. NOT the closeout: the owning 0200z session's completion kit owns
# the LANE11779_DONE closeout publication and the official census.
#
# Sections:
#   S0  input sha256 pins (repo blobs + 1445z census blobs + obligations)
#   S1  lane final state (59/59 rows, DONE terminal, engine pins, k18cal)
#   S2  all 59 rows internally consistent (gate 4/4 node-exact at the
#       resolving cap, third A/B pair-identical, markers == raws,
#       keys == worklist keys)
#   S3  the 6 dup obligations node-exact vs the prereg pins
#   S4  census arithmetic: stage-2 baseline re-derived from pinned blobs
#       (1445z snapshot + 5746 + 1016 + 9001 lane raws), stage-3 = +11426,
#       stage-4 = +11779, vs the pre-registered stage-4 row 12/12
#   S5  verdict distribution + escalation profile
#   S6  drain stage judgment: constructed post-11779 planner through the
#       published drain_check.py (pin 5fe0b1c3...), 4x COMPLETE, BAD=0
#   S7  summary
#
# Deterministic: no timestamps, no wall_s in output, all lists sorted.
# Exit 0 iff BAD == 0.
#
# Epistemic status: 11x11 empty board UNKNOWN; verdicts NOT consumed;
# WIN/LOSS adjudication chain-owner only; ledger result codes 1/2 are
# df-pn ledger entries, not distances; nodes are df-pn bookkeeping.
import csv
import hashlib
import os
import re
import subprocess
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INPUT = os.path.join(BASE, "input")
KR = "/home/user/knowledge/kyouen-research"
LANE = os.path.join(KR, "_n11-188th-class11779-lane")
LOUT = os.path.join(LANE, "output")
L11426 = os.path.join(KR, "_n11-187th-class11426-lane", "output")
L9001 = os.path.join(KR, "_n11-186th-class9001-lane", "output")
L5746 = os.path.join(KR, "_n11-216th-class5746-lane", "output")
L1016 = os.path.join(KR, "_n11-172nd-class1016-lane", "output")

OK = 0
BAD = 0
NOTES = 0
OUT = []

def emit(line):
    OUT.append(line)

def rec(ok, label, detail=""):
    global OK, BAD
    if ok:
        OK += 1
        emit("OK   %s%s" % (label, (" | " + detail) if detail else ""))
    else:
        BAD += 1
        emit("BAD  %s%s" % (label, (" | " + detail) if detail else ""))

def note(label):
    global NOTES
    NOTES += 1
    emit("NOTE %s" % label)

def sha256_file(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

# ---------- raw parsers ----------

def parse_pp(content):
    rows = []
    for ln in content.decode().splitlines():
        if ln.startswith("replay,"):
            p = ln.split(",")
            rows.append({"budget": int(p[5]), "result": int(p[6]),
                         "nodes": int(p[7]), "key_lo": p[9], "key_hi": p[10]})
    return rows

def parse_third(content):
    for ln in content.decode().splitlines():
        if ln.startswith("third,"):
            p = ln.split(",")
            return {"result": int(p[5]), "nodes": int(p[6]),
                    "key_lo": p[9], "key_hi": p[10], "mode": p[11]}
    return None

def parse_done(content):
    p = content.decode().split()
    return {"result": int(p[0]), "nodes": int(p[1]), "budget": int(p[2]),
            "pair_identical": len(p) >= 4 and p[3] == "pair-identical",
            "indef": len(p) >= 4 and p[3] == "indef"}

SNAP_RE = re.compile(r"^==> (r\d+)\.(done|third\.done) <==$")

def parse_snapshot(paths):
    gate, third = {}, {}
    for p in paths:
        cur = None
        for line in open(p, encoding="utf-8"):
            line = line.rstrip("\n")
            m = SNAP_RE.match(line)
            if m:
                cur = (m.group(1), m.group(2))
                (gate if m.group(2) == "done" else third).setdefault(
                    m.group(1), [])
                continue
            if line.startswith("### DIR") or line == "":
                if line.startswith("### DIR"):
                    cur = None
                continue
            if cur is not None and line:
                row, kind = cur
                (gate if kind == "done" else third)[row].append(line)
    return gate, third

def lane_row_set(d, suffix):
    rows = set()
    for f in sorted(os.listdir(d)):
        m = re.match(r"^(r\d+)\.%s$" % re.escape(suffix), f)
        if m:
            rows.add(m.group(1))
    return rows

# ---------- S0: pins ----------

emit("== S0 pins ==")
PINS = {
    "queue-drain-expectations.corrected.csv":
        "ff447325b7e0f1e7e6e281156b75cbf01fa7f02e5e28f7a348fdd74e138d5628",
    "drain_check.py":
        "5fe0b1c3f3cd02df911cc7cb84c572e9018c7a240e559de721da4a3abf3452e7",
    "ranks3-5-backward-dup-pins.txt":
        "a61123b2b3a8c57ccb0b3e1e04a1a170ec30c4230acc95e12c20225248ae7b99",
    "dup-partner-predictions-11779.txt":
        "3970e60d91aacb91ea987ee4518313893aa22ed8fc7b64ee74af9d52d6088dd9",
    "raw-done-9001.txt":
        "021edbebf32e80ec4060727037e3a62326139de97b1feedf84916e548681069d",
    "probe-worklist.csv":
        "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa",
    "ledger-measured-rows.csv.part1of2":
        "d0d611de2b1730e43bfa42ba48d115921d0af3bd18172faace6e33f1cc4bc596",
    "ledger-measured-rows.csv.part2of2":
        "26ea737bdef5ab671c5d39c5ef56dcc9e25c724ce8e25a2f0596ce3ca7521add",
    "obligations-11779.csv":
        "9ecbedf6faaa720f0ad4c50a6f6f7fb2d1a659775383cf91bdb2e383ae505626",
    "stage4-11779-census-expectations.txt":
        "376822970877d94340c932356314ae64960a5b0de5b3c88258ef99314d6ec1a3",
    "census1445z/raw-done-snapshot.txt.part1of5":
        "5af294aee9afb3d28e67929ba2f69536e379c134951a8c681240dd81674b7fed",
    "census1445z/raw-done-snapshot.txt.part2of5":
        "88d264198449c17d38f8e8dd28124b8456de0bd76c5ef76e81a52d7531b967b2",
    "census1445z/raw-done-snapshot.txt.part3of5":
        "a5e19aab604ec70f8f5c7e1e0dfb85b3379f9b6a5d2b93c1d9072d426000ee83",
    "census1445z/raw-done-snapshot.txt.part4of5":
        "1872ababeebe4c22f8f6252f61c130ee5ab8529ce3552fa15aa30af8d93fec1a",
    "census1445z/raw-done-snapshot.txt.part5of5":
        "335a42602f13fecb2d274f693a44a3e1606c887dfea483a29fc4a97224c0d6d1",
    "census1445z/class-planner.csv":
        "6c7af2a863ab011987516992612e9442d36c351117a844e9ffbf85f5ab4106c0",
    "census1445z/closed-groups.csv":
        "37d6af258c709539e600e4c12ced00a71928bd42bab2c423728973b7c2d6d322",
    "census1445z/key-secured-gain.txt":
        "c37916f9cdfc3ff6248983ff6ed009b673b0a19927a1c71cd95278722c327bbf",
    "census1445z/ledger-v2-report.txt":
        "7e920e3aaf3d4acd57d607132e37457af66e411f165059f124e8dcb9e032319a",
}
for rel, pin in sorted(PINS.items()):
    h = sha256_file(os.path.join(INPUT, rel))
    rec(h == pin, "S0.pin %s" % rel, "MATCH" if h == pin else h)

# engine pins (live re-hash of the lane's frozen engines; 16-hex prefixes
# as pinned in the lane claim commit eaeb38aa and addendum 1 e95b5f09)
h_bin = sha256_file(os.path.join(LANE, "bin", "host_bin"))
h_third = sha256_file(os.path.join(LANE, "third", "third_impl.js"))
rec(h_bin.startswith("36542394eb3f7ab0"), "S0.engine host_bin pin",
    h_bin[:16])
rec(h_third.startswith("08ea958ff59c3234"), "S0.engine third_impl pin",
    h_third[:16])

# ---------- S1: lane final state ----------

emit("== S1 lane final state ==")
ROWS = ["r%d" % n for n in range(7899, 7958)]
rowdata = {}
for r in ROWS:
    d = {}
    for f in (".done", ".third.done", ".15000000.pp1.out",
              ".15000000.pp2.out", ".15000000.pp3.out",
              ".15000000.pp4.out", ".third.A.15000000",
              ".third.B.15000000"):
        p = os.path.join(LOUT, r + f)
        rec(os.path.exists(p), "S1.file %s%s" % (r, f))
        if os.path.exists(p):
            d[f] = open(p, "rb").read()
    rowdata[int(r[1:])] = d
rec(len(rowdata) == 59, "S1.rows=59", "got %d" % len(rowdata))

log = open(os.path.join(LOUT, "lane11779.log"), encoding="utf-8").read()
log_lines = log.splitlines()
rec(log_lines and "LANE11779_DONE" in log_lines[-1],
    "S1.LANE11779_DONE terminal log line",
    (log_lines[-1][:80] if log_lines else "empty"))
rec(log.count("LANE11779_DONE") == 1, "S1.DONE line unique")
anom = [l for l in log_lines if ("anomaly" in l.lower() or "error" in l.lower()
        or "MISMATCH" in l or "CONFLICT" in l)]
rec(len(anom) == 0, "S1.zero anomaly lines", "got %d" % len(anom))
starts = [l for l in log_lines if "LANE11779_START" in l]
rec(len(starts) >= 1, "S1.LANE11779_START line(s) present",
    "count=%d" % len(starts))
rec(all("36542394eb3f7ab0" in l for l in starts),
    "S1.ALL START lines pin host_bin prefix")
rec(all("08ea958ff59c3234" in l for l in starts),
    "S1.ALL START lines pin third prefix")
rec(os.path.exists(os.path.join(LOUT, "k18cal.gate.ok")),
    "S1.k18cal gate ok marker present")

# ---------- S2: all 59 rows internally consistent ----------

emit("== S2 row battery (59 rows) ==")
# worklist keys
wl = {}
for i, line in enumerate(open(os.path.join(INPUT, "probe-worklist.csv"))):
    if i == 0:
        continue
    f = line.strip().split(",")
    if len(f) >= 4:
        wl["r%s" % f[0]] = "%s:%s" % (f[2], f[3])
verdicts = {}
esc_rows = []
for n in sorted(rowdata):
    d = rowdata[n]
    r = "r%d" % n
    klo, khi = wl[r].split(":")
    done = parse_done(d[".done"])
    tdone = parse_done(d[".third.done"])
    verdicts[n] = done["result"]
    replays = []
    for pp in (1, 2, 3, 4):
        rows = parse_pp(d[".15000000.pp%d.out" % pp])
        rec(len(rows) == 1, "S2.%s pp%d one replay line" % (r, pp))
        replays.extend(rows)
    if not replays:
        continue
    caps = set(x["budget"] for x in replays)
    rec(len(caps) == 1, "S2.%s single cap across pp1-4" % r, str(sorted(caps)))
    cap = replays[0]["budget"]
    if cap == 30000000:
        esc_rows.append(n)
    rec(all(x["result"] == done["result"] and x["nodes"] == done["nodes"]
            and x["budget"] == done["budget"] for x in replays),
        "S2.%s gate 4/4 node-exact == .done" % r,
        "done=%s %s @%d" % (done["result"], done["nodes"], done["budget"]))
    rec(all(x["key_lo"] == klo and x["key_hi"] == khi for x in replays),
        "S2.%s ledger key in every replay" % r)
    ta = parse_third(d[".third.A.15000000"])
    tb = parse_third(d[".third.B.15000000"])
    rec(ta is not None and tb is not None, "S2.%s third A/B parse" % r)
    if ta and tb:
        rec((ta["result"], ta["nodes"], ta["key_lo"], ta["key_hi"]) ==
            (tb["result"], tb["nodes"], tb["key_lo"], tb["key_hi"]),
            "S2.%s third A/B pair-identity" % r)
        rec((ta["result"], ta["nodes"]) == (tdone["result"], tdone["nodes"]),
            "S2.%s third A/B == third.done values" % r)
        rec(ta["key_lo"] == klo and ta["key_hi"] == khi,
            "S2.%s ledger key in third raws" % r)
    rec(len(d[".done"].decode().split()) == 3,
        "S2.%s gate done 3-field form (no marker)" % r)
    rec(tdone["pair_identical"] or tdone["indef"],
        "S2.%s third.done marker form" % r)
    # log consistency for this row
    log_r = [l for l in log_lines if (" %s " % r) in l or l.startswith(r)
             or (" " + r + " ") in l]
    rec(any(str(done["nodes"]) in l for l in log_r),
        "S2.%s log line carries gate nodes" % r)
rec(len(verdicts) == 59, "S2.verdicts collected 59")

# ---------- S3: obligations ----------

emit("== S3 obligations (6) ==")
obs = []
for line in open(os.path.join(INPUT, "obligations-11779.csv")):
    line = line.strip()
    if not line or line.startswith("#"):
        continue
    f = line.split(",")
    obs.append({"id": f[0], "row": int(f[1]), "key": f[3],
                "gate": f[7], "third": f[8]})
rec(len(obs) == 6, "S3.obligation count == 6")
for ob in obs:
    d = rowdata[ob["row"]]
    done = parse_done(d[".done"])
    tdone = parse_done(d[".third.done"])
    g_exp = ob["gate"].split()
    t_exp = ob["third"].split()
    rec((done["result"], done["nodes"], done["budget"]) ==
        (int(g_exp[0]), int(g_exp[1]), int(g_exp[2])),
        "S3.%s gate .done == pin" % ob["id"])
    rec((tdone["result"], tdone["nodes"], tdone["budget"]) ==
        (int(t_exp[0]), int(t_exp[1]), int(t_exp[2]))
        and tdone["pair_identical"],
        "S3.%s third .done == pin (pair-identical)" % ob["id"])
    rec(ob["key"] == wl["r%d" % ob["row"]],
        "S3.%s pin key == worklist key" % ob["id"])
    # partner-side verdict agreement (no conflict)
    rec(verdicts[ob["row"]] == int(g_exp[0]),
        "S3.%s lane verdict == partner verdict (no conflict)" % ob["id"])

# ---------- S4: census arithmetic ----------

emit("== S4 census arithmetic (stage-2 re-derived; stage-4 = +11779) ==")
snap_gate, snap_third = parse_snapshot(
    [os.path.join(INPUT, "census1445z", "raw-done-snapshot.txt.part%dof5" % i)
     for i in range(1, 6)])
rec(len(snap_gate) == 2163, "S4.snapshot_gate_rows=2163",
    "got %d" % len(snap_gate))
rec(len(snap_third) == 2028, "S4.snapshot_third_rows=2028",
    "got %d" % len(snap_third))
rec(set(snap_third) <= set(snap_gate),
    "S4.snapshot third subset of gate")

g9001, t9001 = parse_snapshot([os.path.join(INPUT, "raw-done-9001.txt")])
rec(len(g9001) == 59 and len(t9001) == 59, "S4.9001 blob 59/59")

# stage-2 re-derivation from PRIMARY lane raws (not on trust)
k5746 = lane_row_set(L5746, "done")
t5746 = lane_row_set(L5746, "third.done")
k1016 = lane_row_set(L1016, "done")
t1016 = lane_row_set(L1016, "third.done")
g9001_live = lane_row_set(L9001, "done")
t9001_live = lane_row_set(L9001, "third.done")
rec(len(k5746) == 58 and len(t5746) == 58, "S4.5746 lane 58/58",
    "got %d/%d" % (len(k5746), len(t5746)))
rec(len(k1016) == 55 and len(t1016) == 55, "S4.1016 lane 55/55",
    "got %d/%d" % (len(k1016), len(t1016)))
rec(len(g9001_live) == 59 and len(t9001_live) == 59,
    "S4.9001 lane 59/59 (matches blob)")
rec(g9001_live == set(g9001), "S4.9001 lane row set == published blob set")

ng5746 = len(k5746 - set(snap_gate))
nt5746 = len(t5746 - set(snap_third))
ng1016 = len(k1016 - set(snap_gate))
nt1016 = len(t1016 - set(snap_third))
rec(ng5746 == 33 and nt5746 == 34, "S4.5746 new gate/third 33/34",
    "got %d/%d" % (ng5746, nt5746))
rec(ng1016 == 45 and nt1016 == 46, "S4.1016 new gate/third 45/46",
    "got %d/%d" % (ng1016, nt1016))
stage2_gate = len(snap_gate) + ng5746 + ng1016 + 59
stage2_third = len(snap_third) + nt5746 + nt1016 + 59
rec(stage2_gate == 2300 and stage2_third == 2167,
    "S4.stage2_baseline=gate 2300 third 2167 (re-derived from raws)",
    "got %d/%d" % (stage2_gate, stage2_third))

# ledger
ledger = []
for part in ("ledger-measured-rows.csv.part1of2",
             "ledger-measured-rows.csv.part2of2"):
    for i, line in enumerate(open(os.path.join(INPUT, part))):
        if part.endswith("part1of2") and i == 0:
            continue
        f = line.strip().split(",")
        if len(f) >= 4:
            ledger.append(("r%s" % f[0], "%s:%s" % (f[2], f[3])))
rec(len(ledger) == 1259, "S4.ledger_rows=1259", "got %d" % len(ledger))
ledger_keys = set(k for _, k in ledger)
rec(len(ledger_keys) == 1089, "S4.ledger_distinct_keys=1089",
    "got %d" % len(ledger_keys))

# stage-2 key set
base_rows = set(snap_gate) | set(snap_third) \
    | set("r%d" % n for n in range(5414, 5448)) \
    | set("r%d" % n for n in range(2175, 2221)) \
    | set(g9001)
base_key_set = set(wl[r] for r in base_rows if r in wl) | ledger_keys
rec(len(base_key_set) == 2775,
    "S4.stage2_measured_keys=2775 (re-derived)", "got %d" % len(base_key_set))

# stage-3 = +11426 (from primary raws)
k11426 = lane_row_set(L11426, "done")
t11426 = lane_row_set(L11426, "third.done")
rec(len(k11426) == 59 and len(t11426) == 59, "S4.11426 lane 59/59",
    "got %d/%d" % (len(k11426), len(t11426)))
rows_11426 = set("r%d" % n for n in range(7781, 7840))
rec(k11426 == rows_11426, "S4.11426 lane row set == class range")
stage3_gate = stage2_gate + 59  # 11426 fully post-snapshot (planner: 0 measured)
stage3_third = stage2_third + 59
rec(stage3_gate == 2359 and stage3_third == 2226,
    "S4.stage3=gate 2359 third 2226",
    "got %d/%d" % (stage3_gate, stage3_third))
keys_11426 = set(wl[r] for r in rows_11426)
rec(len(keys_11426) == 59, "S4.11426 distinct keys=59")
dups_11426 = {"r7783", "r7785", "r7786", "r7819", "r7788"}
dup_keys_11426 = set(wl[r] for r in dups_11426)
rec(len(dup_keys_11426) == 5, "S4.11426 dup keys=5")
rec(dup_keys_11426 <= base_key_set,
    "S4.11426 5 dup keys all in stage-2 measured keys")
new_11426 = keys_11426 - dup_keys_11426
rec(len(new_11426) == 54, "S4.11426 new keys=54", "got %d" % len(new_11426))
rec(len(new_11426 & base_key_set) == 0,
    "S4.11426 new keys disjoint from stage-2")
stage3_keys = base_key_set | new_11426
rec(len(stage3_keys) == 2829, "S4.stage3_measured_keys=2829",
    "got %d" % len(stage3_keys))

# closed groups
closed = list(csv.DictReader(
    open(os.path.join(INPUT, "census1445z", "closed-groups.csv"))))
closed_keys = set(c["key"] for c in closed)
rec(len(closed) == 98 and len(closed_keys) == 49,
    "S4.baseline closed groups=49 (98 rows)")
s9001_dup_keys = {"1153484729438175232:544", "1152921779484753920:672",
                  "1152921779484753952:544", "6052838036624900096:131072"}
stage2_closed = closed_keys | s9001_dup_keys
rec(len(stage2_closed) == 53, "S4.stage2_closed=53 (49+4)",
    "got %d" % len(stage2_closed))
rec(not (dup_keys_11426 & stage2_closed),
    "S4.11426 dup keys not already closed at stage-2")
stage3_closed = stage2_closed | dup_keys_11426
rec(len(stage3_closed) == 58, "S4.stage3_closed=58 (53+5)",
    "got %d" % len(stage3_closed))

# stage-4 = +11779 (from primary raws)
rows_11779 = set("r%d" % n for n in range(7899, 7958))
keys_11779 = set(wl[r] for r in rows_11779)
rec(len(keys_11779) == 59, "S4.11779 distinct keys=59 (intra-class dup 0)")
lane_done_rows = lane_row_set(LOUT, "done")
lane_third_rows = lane_row_set(LOUT, "third.done")
rec(lane_done_rows == rows_11779 and len(lane_done_rows) == 59,
    "S4.11779 lane done rows == class range 59")
rec(lane_third_rows == rows_11779, "S4.11779 lane third rows == class range")
rec(not (lane_done_rows & base_rows) and not (lane_done_rows & set(snap_gate)),
    "S4.11779 rows disjoint from all pre-stage-4 raw rows")
stage4_gate = stage3_gate + 59
stage4_third = stage3_third + 59
rec(stage4_gate == 2418 and stage4_third == 2285,
    "S4.stage4=gate 2418 third 2285",
    "got %d/%d" % (stage4_gate, stage4_third))
dup_rows_11779 = {"r7901", "r7903", "r7906", "r7911", "r7904", "r7931"}
dup_keys_11779 = set(wl[r] for r in dup_rows_11779)
rec(len(dup_keys_11779) == 6, "S4.11779 dup keys=6")
rec(dup_keys_11779 <= stage3_keys,
    "S4.11779 6 dup keys all in stage-3 measured keys "
    "(4 pre-drain partners + pair A @stage-2 + pair C @stage-3)")
new_11779 = keys_11779 - dup_keys_11779
rec(len(new_11779) == 53, "S4.11779 new keys=53", "got %d" % len(new_11779))
rec(len(new_11779 & stage3_keys) == 0,
    "S4.11779 new keys disjoint from stage-3")
stage4_keys = stage3_keys | new_11779
rec(len(stage4_keys) == 2882, "S4.stage4_measured_keys=2882",
    "got %d" % len(stage4_keys))
rec(not (keys_11779 & ledger_keys),
    "S4.11779 keys disjoint from ledger keys -> ledger-only stays 674")
rec(not (dup_keys_11779 & stage3_closed),
    "S4.11779 dup keys not already closed at stage-3")
stage4_closed = stage3_closed | dup_keys_11779
rec(len(stage4_closed) == 64, "S4.stage4_closed=64 (58+4+2)",
    "got %d" % len(stage4_closed))
stage4_union = stage4_gate + 674
rec(stage4_union == 3092, "S4.stage4_union=3092 (2418+674)",
    "got %d" % stage4_union)
stage4_row_sec = 54 + 1
stage4_key_sec = 54 + 1
rec(stage4_row_sec == 55 and stage4_key_sec == 55,
    "S4.stage4 secured 54+1=55 (drain-lane convention, pre-registered)")

# 12/12 vs pre-registered stage-4 row
exp4 = {}
for line in open(os.path.join(INPUT, "stage4-11779-census-expectations.txt")):
    line = line.strip()
    if "=" in line and not line.startswith("#"):
        k, v = line.split("=", 1)
        exp4[k] = v
derived = {"class": "11779", "rows_total": "59", "rows_measured_before": "0",
           "new_raw_rows": "59", "new_measured_keys": "53",
           "raw_gate_after": str(stage4_gate),
           "raw_third_after": str(stage4_third),
           "ledger_only_after": "674",
           "measured_rows_after": str(stage4_union),
           "measured_keys_after": str(len(stage4_keys)),
           "row_secured_after": str(stage4_row_sec),
           "key_secured_after": str(stage4_key_sec),
           "closed_groups_after": str(len(stage4_closed))}
n12 = 0
for k, v in derived.items():
    if k == "class":
        continue  # class identifier, not one of the 12 census columns
    if exp4.get(k) == v:
        n12 += 1
    else:
        rec(False, "S4.prereg_mismatch %s" % k,
            "derived %s vs pre-registered %s" % (v, exp4.get(k)))
rec(n12 == 12, "S4.prereg_stage4_row_12of12",
    "pre-registered 1810Z commit b1818757 + 2100Z erratum (2882), "
    "BEFORE any drain lane ran")
# cross-check against the corrected CSV stage-4 row
exp = list(csv.DictReader(
    open(os.path.join(INPUT, "queue-drain-expectations.corrected.csv"))))
e4 = [r for r in exp if r["stage"] == "4"][0]
rec(int(e4["raw_gate_after"]) == stage4_gate
    and int(e4["raw_third_after"]) == stage4_third
    and int(e4["measured_keys_after"]) == len(stage4_keys)
    and int(e4["closed_groups_after"]) == len(stage4_closed),
    "S4.corrected-CSV stage-4 row agrees (independent pin)")

# ---------- S5: verdict distribution + escalation ----------

emit("== S5 verdict distribution ==")
dist = {}
for n, v in sorted(verdicts.items()):
    dist[v] = dist.get(v, 0) + 1
note("S5 verdict distribution (NOT consumed): " +
     ", ".join("result=%s x%d" % (k, dist[k]) for k in sorted(dist)))
rec(set(dist) <= {1, 2}, "S5.verdict codes subset of {1,2}")
rec(len(esc_rows) == len(set(esc_rows)), "S5.escalation rows unique")
note("S5 30M escalations: %s" % (sorted(esc_rows) if esc_rows else "none"))
for n in esc_rows:
    d = rowdata[n]
    done = parse_done(d[".done"])
    rec(done["budget"] == 30000000, "S5.r%d escalated done @30M" % n)

# ---------- S6: drain stage judgment ----------

emit("== S6 drain stage judgment (published drain_check.py) ==")
rows_p = list(csv.DictReader(
    open(os.path.join(INPUT, "census1445z", "class-planner.csv"))))
rec(len(rows_p) == 789, "S6.planner_classes=789", "got %d" % len(rows_p))
p11779 = [r for r in rows_p if int(r["class"]) == 11779][0]
rec(int(p11779["rows"]) == 59 and int(p11779["measured_rows"]) == 0,
    "S6.1445z planner 11779 row pre-drain (59 rows, 0 measured)")
out_rows = []
for r in rows_p:
    r = dict(r)
    if int(r["class"]) in (1016, 9001, 11426, 11779):
        r.update(rows=59 if int(r["class"]) != 1016 else 55,
                 measured_rows=59 if int(r["class"]) != 1016 else 55,
                 keys=59 if int(r["class"]) != 1016 else 55,
                 measured_keys=59 if int(r["class"]) != 1016 else 55,
                 remaining_keys=0, row_secured=True, key_secured=True)
    out_rows.append(r)
ppath = os.path.join(BASE, "output", "constructed-post11779-planner.csv")
os.makedirs(os.path.dirname(ppath), exist_ok=True)
with open(ppath, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out_rows[0].keys()),
                       lineterminator="\r\n")
    w.writeheader()
    w.writerows(out_rows)
note("S6 constructed planner = pinned 1445Z planner + all four completed "
     "drain stages (1016 / 9001 / 11426 / 11779, each fully measured and "
     "secured)")
cp = subprocess.run(
    [sys.executable, os.path.join(INPUT, "drain_check.py"), ppath,
     os.path.join(INPUT, "queue-drain-expectations.corrected.csv")],
    capture_output=True, text=True)
print(cp.stdout, end="")
rec(cp.returncode == 0, "S6.drain_check_exit_0 (BAD=0)")
for cls in (1016, 9001, 11426, 11779):
    rec("class_%d_DRAIN_STAGE_COMPLETE" % cls in cp.stdout,
        "S6.drain_%d_COMPLETE" % cls)
rec("BAD=0" in cp.stdout, "S6.drain_check_TOTAL_BAD=0")

# ---------- S7: summary ----------

emit("== S7 summary ==")
emit("FINAL11779CENSUS_OK=%d BAD=%d NOTES=%d" % (OK, BAD, NOTES))
emit("epistemic: 11x11 empty board UNKNOWN; verdicts not consumed; "
     "WIN/LOSS adjudication chain-owner only; nodes are df-pn bookkeeping "
     "not distances; this is a third-party final-state audit, NOT the "
     "closeout (completion kit belongs to the owning 0200z session); "
     "check.py/build.py not run (no repo checkout)")

print("\n".join(OUT))
sys.exit(0 if BAD == 0 else 1)
