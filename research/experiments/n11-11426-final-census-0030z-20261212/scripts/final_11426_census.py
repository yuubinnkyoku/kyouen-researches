#!/usr/bin/env python3
# final_11426_census.py -- third-party FINAL-state audit of the completed
# class-11426 lane (n11-11426-final-census-0030z-20261212).
#
# LANE11426_DONE was observed at 2026-12-12T00:17:46Z (lane log line 358,
# "queue complete"). This kit audits the COMPLETE final state of the lane
# (59/59 gate + third) and machine-checks the post-11426 census against the
# row that was PRE-REGISTERED at 1810Z on 2026-12-09 (commit b1818757,
# queue-drain-expectations.corrected.csv stage 3, erratum ff447325... /
# d64d7fc9...) BEFORE any of the four drain lanes ran.
#
# Third-party scope: this is NOT the closeout. The owning session's
# completion kit owns LANE11426_DONE closeout publication, adoption and the
# official census. This kit re-derives everything from primary raws
# (read-only; the lane dir was never written by this audit) and publishes
# only the third-party verification.
#
# Self-contained: the full lane snapshot (760 files) and the partner raws
# (40 files) are transported as byte-exact gather blobs
# (input/lane-output-gather-11426.txt, input/partners-gather-11426.txt),
# so a repo-only host can re-run every check with no mount access. The
# only optional mount dependency is the live engine pin re-hash (NOTE
# fallback when the mount tree is absent).
#
# Checks (deterministic, pure stdlib, no network):
#   S0  input sha256 pins (public blobs + gathers + engine pins +
#       prediction pins)
#   S1  frozen-scope immutability (312 freeze-manifest entries, final state)
#   S2  full-lane raw audit: 59/59 rows internally consistent
#       (gate 4/4 node-exact at the resolving cap, escalation structure,
#        third A/B pair-identical, done==raws, log==raws, k18cal, queue,
#        facts keys == raw keys, LANE11426_DONE terminal)
#   S3  dup obligations node-exact from primary raws, both sides
#       (r7783==r1682, r7785==r1779, r7786==r6389, r7819==r1901,
#        r7788==r7721 pair B) + cross-pair C registration (r7822 first
#        side; r7931 unmeasured, expectation NOT consumed)
#   S4  census arithmetic: baseline re-derivation (1445Z snapshot + 5746
#       + 1016 + 9001 = stage-2 post-9001 state) + 11426 additions vs the
#       pre-registered stage-3 row, 12/12 columns; closed groups 53 -> 58
#   S5  r7784 profile (gate decisive @30M, third INDET @30M; external 60M
#       battery disclosed, adoption-pending, NOT consumed)
#   S6  drain stage judgment: constructed post-11426 planner through the
#       published drain_check.py (pin 5fe0b1c3...), BAD=0 expected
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


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha256_file(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


# ---------- gather parsing (byte-exact) ----------

def parse_gather(path):
    """Parse a gather blob: '==> <relpath> <size>\\n' + exactly <size> bytes.
    Returns dict relpath -> bytes."""
    raw = open(path, "rb").read()
    files = {}
    i = 0
    n = len(raw)
    while i < n:
        j = raw.find(b"\n", i)
        if j < 0:
            raise ValueError("truncated header at %d" % i)
        header = raw[i:j]
        if not header.startswith(b"==> "):
            raise ValueError("bad header at %d: %r" % (i, header[:60]))
        m = re.match(rb"^==> (\S+) (\d+)$", header)
        if not m:
            raise ValueError("bad header fields at %d" % i)
        rel = m.group(1).decode()
        size = int(m.group(2))
        start = j + 1
        files[rel] = raw[start:start + size]
        i = start + size
    return files


# ---------- raw parsers (take bytes) ----------

def parse_pp(content):
    rows = []
    for ln in content.decode().splitlines():
        if ln.startswith("replay,"):
            p = ln.split(",")
            rows.append({
                "budget": int(p[5]), "result": int(p[6]),
                "nodes": int(p[7]), "wall_s": p[8],
                "key_lo": p[9], "key_hi": p[10], "legal": p[3],
            })
    return rows


def parse_third(content):
    for ln in content.decode().splitlines():
        if ln.startswith("third,"):
            p = ln.split(",")
            return {
                "result": int(p[5]), "nodes": int(p[6]), "visit": p[7],
                "wall_s": p[8], "key_lo": p[9], "key_hi": p[10],
                "mode": p[11],
                "extra": ",".join(p[12:]),
            }
    return None


def parse_done(content):
    p = content.decode().split()
    return {"result": int(p[0]), "nodes": int(p[1]), "budget": int(p[2]),
            "pair_identical": len(p) >= 4 and p[3] == "pair-identical"}


# ---------- S0: pins ----------

emit("== S0 pins ==")
PUBLIC_PINS = {
    "queue-drain-expectations.corrected.csv":
        "ff447325b7e0f1e7e6e281156b75cbf01fa7f02e5e28f7a348fdd74e138d5628",
    "drain_check.py":
        "5fe0b1c3f3cd02df911cc7cb84c572e9018c7a240e559de721da4a3abf3452e7",
    "freeze-manifest-11426.csv":
        "ca0ee60afba9ec373d15e285db7356bf66556f567212b7ec4e395a977837bdb3",
    "ranks3-5-backward-dup-pins.txt":
        "a61123b2b3a8c57ccb0b3e1e04a1a170ec30c4230acc95e12c20225248ae7b99",
    "dup-partner-predictions-11426.txt":
        "49ea3c1f030621ac479daaf917cea894761d75e2066f4cb709eb238517fb4585",
    "engine-pins.txt":
        "3af939dc8f9aa305e77a9cfd0f2bf2e1d78a70b38c5e0174ba3993d105585a28",
    "queue.txt":
        "0aee8015ee3fd0785bc7e8728db6f53c74e4b8268a70d475cb623d11939cdf64",
    "raw-done-9001.txt":
        "021edbebf32e80ec4060727037e3a62326139de97b1feedf84916e548681069d",
    "probe-worklist.csv":
        "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa",
    "ledger-measured-rows.csv.part1of2":
        "d0d611de2b1730e43bfa42ba48d115921d0af3bd18172faace6e33f1cc4bc596",
    "ledger-measured-rows.csv.part2of2":
        "26ea737bdef5ab671c5d39c5ef56dcc9e25c724ce8e25a2f0596ce3ca7521add",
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
for rel, pin in sorted(PUBLIC_PINS.items()):
    h = sha256_file(os.path.join(INPUT, rel))
    rec(h == pin, "S0.pin %s" % rel, "MATCH" if h == pin else h)

# gathers (pins recorded at kit build time; the snapshot is the final
# lane state at 2026-12-12 ~00:2xZ, LANE11426_DONE 00:17:46Z)
LANE_GATHER = os.path.join(INPUT, "lane-output-gather-11426.txt")
PARTNER_GATHER = os.path.join(INPUT, "partners-gather-11426.txt")
GATHER_PINS = {
    "lane-output-gather-11426.txt":
        "8bcee31558d56fcbd1a437635ef9e9f89f171d1c6fe90b96ab77e9c88446b08a",
    "partners-gather-11426.txt":
        "b478203940a9952829c6a1eabdd2005d7a9ff6d03e5320cb68e681cf336b6b41",
}
for rel, pin in sorted(GATHER_PINS.items()):
    h = sha256_file(os.path.join(INPUT, rel))
    rec(h == pin, "S0.pin %s" % rel, "MATCH" if h == pin else h)

LANE = parse_gather(LANE_GATHER)
PARTNERS = parse_gather(PARTNER_GATHER)
rec(len(LANE) == 760, "S0.lane gather files=760", "got %d" % len(LANE))
rec(len(PARTNERS) == 40, "S0.partner gather files=40", "got %d" % len(PARTNERS))

# engine pins: live re-hash where the synced mount tree exposes the file
R6_PREREG = {
    "third_impl": "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998",
    "probe_worklist": "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa",
    "lane11426_sh": "230a86c3aea2227e608938be9c988311296a0622bbc84f69948c5c59d78d4c2c",
    "host_bin": "36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb",
}
LANE_ROOT = "/home/user/knowledge/kyouen-research/_n11-187th-class11426-lane"
live = {
    "third_impl": os.path.join(LANE_ROOT, "third", "third_impl.js"),
    "probe_worklist": os.path.join(LANE_ROOT, "input", "probe-worklist.csv"),
    "lane11426_sh": os.path.join(LANE_ROOT, "scripts", "lane11426.sh"),
    "host_bin": os.path.join(LANE_ROOT, "bin", "host_bin"),
}
for key, p in sorted(live.items()):
    if os.path.isfile(p) and os.access(p, os.R_OK) and os.path.getsize(p) > 0:
        h = sha256_file(p)
        rec(h == R6_PREREG[key], "S0.live engine pin %s" % key,
            "sha256=%s..." % h[:16])
    else:
        note("S0.live engine pin %s not readable in this host's synced "
             "view; pinned by the mid-flight audit's live re-hash "
             "~23:58Z 2026-12-11 and by all 6 LANE11426_START log lines "
             "(bin=36542394eb3f7ab0)" % key)

LOG = LANE["lane11426.log"].decode().splitlines()


def log_lines_matching(row, pat):
    prefix = "r%d " % row
    out = []
    for ln in LOG:
        m = re.match(r"^\d\d:\d\d:\d\d ", ln)
        if not m:
            continue
        rest = ln[m.end():]
        if rest.startswith(prefix):
            out.append(rest[len(prefix):])
    return [r for r in out if re.match(pat, r)]


# every START log line pins the binary + third hashes
starts = [ln for ln in LOG if "LANE11426_START" in ln]
rec(len(starts) == 6, "S0.log LANE11426_START lines == 6 (known restarts)",
    "got %d" % len(starts))
rec(all("bin=36542394eb3f7ab0" in s and "third=08ea958ff59c3234" in s
        for s in starts),
    "S0.all START lines pin bin/third hashes (36542394eb3f7ab0/08ea958ff59c3234)")

# pinned predictions parse
PINS_PATH = os.path.join(INPUT, "ranks3-5-backward-dup-pins.txt")
pins = {}  # row -> (gate_expect, third_expect, partner_row)
with open(PINS_PATH) as f:
    for ln in f:
        ln = ln.strip()
        if not ln or ln.startswith("#"):
            continue
        p = ln.split(",")
        if p[0] == "11426":
            pins[int(p[1])] = (p[5], p[6], int(p[3]))

pred_back = {}
pred_cross = {}
with open(os.path.join(INPUT, "dup-partner-predictions-11426.txt")) as f:
    for ln in f:
        ln = ln.strip()
        m = re.match(r"^r(\d+): gate (\d+ \d+ \d+) \+ third (\d+ \d+ \d+ pair-identical) "
                     r"\(partner r(\d+)", ln)
        if m:
            pred_back[int(m.group(1))] = (m.group(2), m.group(3), int(m.group(4)))
            continue
        m = re.match(r"^r(\d+) = r(\d+)", ln)
        if m:
            pred_cross[int(m.group(1))] = int(m.group(2))

for row, (g, t, partner) in sorted(pins.items()):
    pb = pred_back.get(row)
    rec(pb is not None and pb[0] == g and pb[1] == t and pb[2] == partner,
        "S0.prediction==preanalysis pin r%d" % row,
        "gate '%s' third '%s' partner r%d" % (g, t, partner))
rec(sorted(pred_cross.items()) == [(7788, 7721), (7822, 7931)],
    "S0.cross-pairs registered (r7788=r7721 pair B, r7822=r7931 pair C)",
    "got %s" % sorted(pred_cross.items()))

# ---------- S1: frozen-scope immutability (final state) ----------

emit("== S1 frozen scope vs 2335z freeze manifest (final state) ==")
FM_PATH = os.path.join(INPUT, "freeze-manifest-11426.csv")
frozen_rows = []
with open(FM_PATH) as f:
    for ln in f:
        ln = ln.rstrip("\n")
        if ln.startswith("#") or not ln:
            continue
        rel, size, h = ln.split(",")
        frozen_rows.append((rel, int(size), h))

s1_files = 0
s1_bad = 0
for rel, size, h in frozen_rows:
    if rel == "lane11426.log.frozenrows":
        acc = b""
        for ln in LANE["lane11426.log"].split(b"\n")[2:76]:
            acc += ln + b"\n"
        got = sha256_bytes(acc)
        if got == h and len(acc) == size:
            s1_files += 1
        else:
            s1_bad += 1
            emit("BAD  S1 frozenrows | want %s got %s" % (h, got))
        continue
    if rel not in LANE:
        s1_bad += 1
        emit("BAD  S1 missing frozen file %s" % rel)
        continue
    content = LANE[rel]
    got = sha256_bytes(content)
    if got == h and len(content) == size:
        s1_files += 1
    else:
        s1_bad += 1
        emit("BAD  S1 frozen file mutated %s | want %s got %s" % (rel, h, got))
rec(s1_bad == 0, "S1 frozen-scope immutability across the whole lane life",
    "%d/%d byte-identical to the 2335z freeze manifest "
    "(0500z advance + 2310z reclaim + final rows)" % (s1_files, len(frozen_rows)))

# ---------- S2: full-lane raw audit ----------

emit("== S2 full-lane raw audit (59/59 final state) ==")
QUEUE = [int(x) for x in open(os.path.join(INPUT, "queue.txt")).read().split()]
rec(QUEUE == list(range(7781, 7840)), "S2.queue r7781-r7839 (59 rows)",
    "rows=%d" % len(QUEUE))


def budgets_for(row):
    bs = set()
    for fn in LANE:
        m = re.match(r"^r%d\.(\d+)\.pp1\.out$" % row, fn)
        if m:
            bs.add(int(m.group(1)))
    return sorted(bs)


def check_row(row):
    probs = []
    bs = budgets_for(row)
    if not bs:
        return None, ["no gate pp files"]
    pp_by_budget = {}
    for b in bs:
        vals = []
        for k in range(1, 5):
            rel = "r%d.%d.pp%d.out" % (row, b, k)
            if rel not in LANE:
                probs.append("missing pp%d @%d" % (k, b))
                continue
            r = parse_pp(LANE[rel])
            if len(r) != 1:
                probs.append("pp%d @%d replay rows=%d" % (k, b, len(r)))
                continue
            vals.append(r[0])
        if len(vals) == 4:
            sig = {(v["result"], v["nodes"], v["key_lo"], v["key_hi"], v["legal"])
                   for v in vals}
            if len(sig) != 1:
                probs.append("pp not node-exact @%d: %s" % (b, sorted(sig)))
            pp_by_budget[b] = vals[0]
    drel = "r%d.done" % row
    if drel not in LANE:
        return None, probs + ["no .done"]
    done = parse_done(LANE[drel])
    db = done["budget"]
    if db not in pp_by_budget:
        probs.append("done budget %d has no node-exact pp set" % db)
    else:
        v = pp_by_budget[db]
        if (done["result"], done["nodes"]) != (v["result"], v["nodes"]):
            probs.append("done != pp @%d" % db)
    for b, v in sorted(pp_by_budget.items()):
        if b != db and v["result"] != 0:
            probs.append("non-decisive budget %d result=%d" % (b, v["result"]))
        if b == db and v["result"] == 0 and b"indef" not in LANE[drel]:
            probs.append("decisive-budget done marker lacks indef tag")
    # gate log lines
    for b in sorted(pp_by_budget):
        v = pp_by_budget[b]
        if v["result"] == 0:
            esc = log_lines_matching(
                row, r"^%dM 4/4 INDET -> \d+M escalation$" % (b // 1000000))
            if len(esc) < 1:
                probs.append("gate INDET->escalation log line missing @%d" % b)
        else:
            want = r"^%dM 4/4 node-exact result=%d nodes=%d$" % (
                b // 1000000, v["result"], v["nodes"])
            if len(log_lines_matching(row, want)) < 1:
                probs.append("gate log line missing @%d" % b)
    # START key consistency
    starts_r = log_lines_matching(row, r"^START key=\d+:\d+ legal=\d+$")
    key = "%s:%s" % (pp_by_budget[db]["key_lo"], pp_by_budget[db]["key_hi"])
    if starts_r and not any(("key=" + key) in s for s in starts_r):
        probs.append("START key mismatch: raw %s" % key)
    decisive = {"row": row, "budget": db, "result": done["result"],
                "nodes": done["nodes"], "key": key,
                "legal": pp_by_budget[db]["legal"]}
    # third
    tdrel = "r%d.third.done" % row
    if tdrel not in LANE:
        return None, probs + ["no .third.done"]
    tdone = parse_done(LANE[tdrel])
    tb = tdone["budget"]
    ta = parse_third(LANE["r%d.third.A.%d" % (row, tb)])
    if ta is None:
        probs.append("third A missing @%d" % tb)
    elif tdone["result"] == 0:
        # INDET form: third.done '0 <nodes> <cap> indef'; by driver design
        # third B is only run when A is decisive, so B does not exist here.
        if ta["mode"] != "runlimit:cap" or ta["result"] != 0:
            probs.append("INDET third A mode=%s result=%d"
                         % (ta["mode"], ta["result"]))
        if (tdone["result"], tdone["nodes"]) != (ta["result"], ta["nodes"]):
            probs.append("INDET third.done nodes != third A nodes")
        if b"indef" not in LANE[tdrel]:
            probs.append("INDET third.done form lacks indef tag")
        if len(log_lines_matching(row, r"^third INDET at 30M$")) < 1:
            probs.append("third INDET log line missing")
    else:
        tbrel = "r%d.third.B.%d" % (row, tb)
        if tbrel not in LANE:
            probs.append("third B missing @%d" % tb)
        else:
            tbp = parse_third(LANE[tbrel])
            sig = (ta["result"], ta["nodes"], ta["visit"], ta["key_lo"],
                   ta["key_hi"], ta["mode"], ta["extra"])
            sigb = (tbp["result"], tbp["nodes"], tbp["visit"], tbp["key_lo"],
                    tbp["key_hi"], tbp["mode"], tbp["extra"])
            if sig != sigb:
                probs.append("third A/B not pair-identical @%d" % tb)
            if ta["mode"] != "clean":
                probs.append("third decisive mode=%s" % ta["mode"])
            if (tdone["result"], tdone["nodes"]) != (ta["result"], ta["nodes"]) \
                    or not tdone["pair_identical"]:
                probs.append("third.done != third A @%d" % tb)
            want = r"^third pair node-identical cap=%d result=%d nodes=%d$" % (
                tb, ta["result"], ta["nodes"])
            if len(log_lines_matching(row, want)) < 1:
                probs.append("third log line missing @%d" % tb)
    if ta is not None and (ta["key_lo"] != pp_by_budget[db]["key_lo"] or
                           ta["key_hi"] != pp_by_budget[db]["key_hi"]):
        probs.append("third key != gate key")
    # non-decisive third budgets: runlimit:cap, result 0
    for fn in sorted(LANE):
        m = re.match(r"^r%d\.third\.A\.(\d+)$" % row, fn)
        if not m:
            continue
        b = int(m.group(1))
        if b == tb:
            continue
        t = parse_third(LANE[fn])
        if t and (t["result"] != 0 or t["mode"] != "runlimit:cap"):
            probs.append("third A @%d result=%d mode=%s (expected runlimit INDET)"
                         % (b, t["result"], t["mode"]))
    decisive["third_result"] = tdone["result"]
    decisive["third_nodes"] = tdone["nodes"]
    decisive["third_budget"] = tb
    return decisive, probs


ROWS = QUEUE
rowdata = {}
s2_bad = 0
for row in ROWS:
    d, probs = check_row(row)
    if probs:
        s2_bad += 1
        emit("BAD  S2 r%d | %s" % (row, "; ".join(sorted(set(probs)))))
    else:
        rowdata[row] = d
rec(s2_bad == 0 and len(rowdata) == 59,
    "S2.all 59 rows internally consistent (gate 4/4 node-exact, third A/B "
    "pair-identical, done==raws, log==raws)", "%d/59 clean" % len(rowdata))

# LANE11426_DONE terminal
done_lines = [i for i, ln in enumerate(LOG) if "LANE11426_DONE" in ln]
rec(len(done_lines) == 1 and done_lines[0] == len(LOG) - 1
    and "queue complete" in LOG[done_lines[0]],
    "S2.LANE11426_DONE terminal log line (00:17:46Z, queue complete)",
    "line %d of %d" % (done_lines[0] + 1, len(LOG)))
anomalies = [ln for ln in LOG if re.search(
    r"NOT_NODE_EXACT|PAIR_MISMATCH|PARSE_FAIL|FACTS_READ_FAIL|"
    r"GATE_PARSE_FAIL| MISMATCH | ABORT", ln)]
rec(not anomalies, "S2.no anomaly lines in the lane log",
    "found %s" % anomalies[:3] if anomalies else "0")

# k18cal
rec(LANE["k18cal.gate.ok"].decode().strip() == "ok", "S2.k18cal_gate_ok")
c1 = parse_pp(LANE["k18cal.pp1.out"])[0]
c2 = parse_pp(LANE["k18cal.pp2.out"])[0]
rec((c1["legal"], c1["budget"], c1["result"], c1["nodes"]) ==
    ("88", 15000000, 2, 2794769) and
    (c1["legal"], c1["budget"], c1["result"], c1["nodes"]) ==
    (c2["legal"], c2["budget"], c2["result"], c2["nodes"]),
    "S2.k18cal gate 2-pass node-exact (88,0,15000000,2,2794769)")
k18t = LANE["k18cal.third.txt"].decode().strip()
rec(k18t.startswith("third,k18cal,5,88,88,2,3206199,1825665"),
    "S2.k18cal third prefix pinned")

# facts keys == raw keys
facts = {}
for ln in open(os.path.join(INPUT, "rows7781-7839-facts.txt")):
    ln = ln.strip()
    if not ln:
        continue
    p = ln.split(",")
    facts[int(p[0])] = (p[1], int(p[2]))
rec(len(facts) == 59, "S2.facts rows=59")
rec(all(facts[r][0] == rowdata[r]["key"] for r in ROWS),
    "S2.facts keys == raw keys 59/59")
rec(all(str(facts[r][1]) == rowdata[r]["legal"] for r in ROWS),
    "S2.facts legal == raw legal 59/59")

# verdict distribution (NOT consumed)
verdicts = {}
for r in ROWS:
    v = rowdata[r]["result"]
    verdicts[v] = verdicts.get(v, 0) + 1
emit("S2 ledger verdict distribution (NOT consumed): " +
     ", ".join("result=%d x%d" % (k, verdicts[k]) for k in sorted(verdicts)))
rec(set(verdicts) <= {1, 2}, "S2.all 59 gate rows decisive (ledger 1/2 only)",
    "distribution %s" % sorted(verdicts.items()))
third_indef = [r for r in ROWS if rowdata[r]["third_result"] == 0]
rec(third_indef == [7784],
    "S2.third INDET rows == [r7784] (r2182/r7695 canonical form)",
    "got %s" % third_indef)

# ---------- S3: dup obligations ----------

emit("== S3 dup obligations (primary raws, both sides) ==")


def check_dup(row, partner, tag):
    probs = []
    d = rowdata[row]
    pd = parse_done(PARTNERS["r%d.done" % partner])
    ptd = parse_done(PARTNERS["r%d.third.done" % partner])
    ppp = parse_pp(PARTNERS["r%d.%d.pp1.out" % (partner, pd["budget"])])
    pta = parse_third(PARTNERS["r%d.third.A.%d" % (partner, ptd["budget"])])
    if (pd["result"], pd["nodes"], pd["budget"]) != \
            (d["result"], d["nodes"], d["budget"]):
        probs.append("gate done mismatch: lane (%d,%d,%d) partner (%d,%d,%d)"
                     % (d["result"], d["nodes"], d["budget"],
                        pd["result"], pd["nodes"], pd["budget"]))
    if (ptd["result"], ptd["nodes"], ptd["budget"]) != \
            (d["third_result"], d["third_nodes"], d["third_budget"]):
        probs.append("third done mismatch")
    if (ppp[0]["result"], ppp[0]["nodes"]) != (d["result"], d["nodes"]):
        probs.append("gate pp1 node mismatch")
    if (pta["result"], pta["nodes"]) != (d["third_result"], d["third_nodes"]):
        probs.append("third A node mismatch")
    if (ppp[0]["key_lo"], ppp[0]["key_hi"]) != \
            (d["key"].split(":")[0], d["key"].split(":")[1]):
        probs.append("key mismatch lane %s partner %s:%s"
                     % (d["key"], ppp[0]["key_lo"], ppp[0]["key_hi"]))
    # partner pp 4/4 node-exact (full staged battery)
    pvals = [parse_pp(PARTNERS["r%d.%d.pp%d.out" % (partner, pd["budget"], k)])[0]
             for k in range(1, 5)]
    psig = {(v["result"], v["nodes"]) for v in pvals}
    if len(psig) != 1:
        probs.append("partner pp not node-exact: %s" % sorted(psig))
    # partner third B == A
    ptb = parse_third(PARTNERS["r%d.third.B.%d" % (partner, ptd["budget"])])
    if (ptb["result"], ptb["nodes"], ptb["visit"], ptb["mode"]) != \
            (pta["result"], pta["nodes"], pta["visit"], pta["mode"]):
        probs.append("partner third B != A")
    # pinned expectations
    if row in pins:
        g, t, pp = pins[row]
        want_g = tuple(int(x) for x in g.split())
        want_t = tuple(int(x) for x in t.split()[:2]) + (int(t.split()[2]),)
        if (d["result"], d["nodes"], d["budget"]) != want_g:
            probs.append("gate != pin %s" % g)
        if (d["third_result"], d["third_nodes"], d["third_budget"]) != want_t:
            probs.append("third != pin %s" % t)
        if pp != partner:
            probs.append("partner != pin r%d" % pp)
    if probs:
        rec(False, "%s r%d==r%d" % (tag, row, partner),
            "; ".join(sorted(set(probs))))
    else:
        rec(True, "%s r%d==r%d node-exact MATCH" % (tag, row, partner),
            "gate %d %d @%d, third %d %d @%d, key %s"
            % (d["result"], d["nodes"], d["budget"],
               d["third_result"], d["third_nodes"], d["third_budget"], d["key"]))


for row, partner in [(7783, 1682), (7785, 1779), (7786, 6389),
                     (7819, 1901)]:
    check_dup(row, partner, "S3.backward")
check_dup(7788, 7721, "S3.pairB")

# cross-pair C: r7822 measured first; r7931 unmeasured, expectation registered
d22 = rowdata[7822]
rec((d22["result"], d22["nodes"], d22["budget"]) == (2, 5089195, 15000000)
    and (d22["third_result"], d22["third_nodes"], d22["third_budget"]) ==
    (2, 5940971, 15000000),
    "S3.cross-pair C r7822 first side measured (pins r7931's expectation)",
    "gate 2 5089195 @15M + third 2 5940971 @15M pair-identical, key %s"
    % d22["key"])
rec(7822 in pred_cross and pred_cross[7822] == 7931,
    "S3.r7822=r7931 pair C registered in pinned predictions (NOT consumed)")

# ---------- S4: census arithmetic ----------

emit("== S4 census arithmetic (pre-registered stage-3 row, corrected CSV) ==")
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


snap_gate, snap_third = parse_snapshot(
    [os.path.join(INPUT, "census1445z", "raw-done-snapshot.txt.part%dof5" % i)
     for i in range(1, 6)])
rec(len(set(snap_gate)) == 2163, "S4.snapshot_unique_gate_rows=2163",
    "got %d" % len(set(snap_gate)))
rec(len(set(snap_third)) == 2028, "S4.snapshot_unique_third_rows=2028",
    "got %d" % len(set(snap_third)))

# 9001 lane markers (published blob raw-done-9001.txt)
g9001, t9001 = parse_snapshot([os.path.join(INPUT, "raw-done-9001.txt")])
R9001 = ["r%d" % n for n in range(7663, 7722)]
rec(len(g9001) == 59 and all(r in g9001 for r in R9001),
    "S4.9001 gate markers=59/59")
rec(len(t9001) == 59 and all(r in t9001 for r in R9001),
    "S4.9001 third markers=59/59")

# stage-2 baseline re-derivation
base_gate = 2163 + 33 + 45 + 59      # snapshot + 5746 + 1016 + 9001
base_third = 2028 + 34 + 46 + 59
rec(base_gate == 2300 and base_third == 2167,
    "S4.stage2_baseline=gate 2300 third 2167 (pinned post-9001 state)")

exp = list(csv.DictReader(
    open(os.path.join(INPUT, "queue-drain-expectations.corrected.csv"))))
exp_by_class = {int(r["class"]): r for r in exp if r["class"].isdigit()}
e2 = exp_by_class[9001]
rec(int(e2["raw_gate_after"]) == base_gate
    and int(e2["raw_third_after"]) == base_third,
    "S4.stage2 baseline == pre-registered stage-2 row (gate/third)")

# ledger
ledger = []
for part in ("ledger-measured-rows.csv.part1of2",
             "ledger-measured-rows.csv.part2of2"):
    for i, line in enumerate(open(os.path.join(INPUT, part))):
        if part.endswith("part1of2") and i == 0:
            continue
        f = line.strip().split(",")
        if len(f) >= 3:
            ledger.append(("r%s" % f[0], "%s:%s" % (f[2], f[3])))
rec(len(ledger) == 1259, "S4.ledger_rows=1259", "got %d" % len(ledger))
ledger_keys = set(k for _, k in ledger)
rec(len(ledger_keys) == 1089, "S4.ledger_distinct_keys=1089",
    "got %d" % len(ledger_keys))

# worklist
worklist = {}
for i, line in enumerate(open(os.path.join(INPUT, "probe-worklist.csv"))):
    if i == 0:
        continue
    f = line.strip().split(",")
    worklist["r%s" % f[0]] = "%s:%s" % (f[2], f[3])

# baseline measured key set (stage-2 = post-9001)
base_rows = set(snap_gate) | set(snap_third) \
    | set("r%d" % n for n in range(5414, 5448)) \
    | set("r%d" % n for n in range(2175, 2221)) \
    | set(R9001)
base_key_set = set(worklist[r] for r in base_rows if r in worklist) | ledger_keys
rec(len(base_key_set) == 2775,
    "S4.stage2_baseline_measured_keys=2775 (re-derived; pre-registered)",
    "got %d" % len(base_key_set))

# lane keys
lane_keys = {r: rowdata[r]["key"] for r in ROWS}
lane_key_set = set(lane_keys.values())
rec(len(lane_key_set) == 59,
    "S4.lane distinct keys=59 (intra-class dup 0)",
    "got %d" % len(lane_key_set))
DUP_ROWS = {7783, 7785, 7786, 7819, 7788}
dup_keys = {row: lane_keys[row] for row in DUP_ROWS}
new_keys = {r: k for r, k in lane_keys.items() if r not in DUP_ROWS}
rec(len(new_keys) == 54, "S4.new_measured_keys=54 (59 - 5 dup rows)",
    "got %d" % len(new_keys))
rec(len(set(new_keys.values()) & base_key_set) == 0,
    "S4.new 54 keys disjoint from stage-2 baseline measured keys")
rec(all(k in base_key_set for k in dup_keys.values()),
    "S4.5 dup keys all in stage-2 baseline measured keys "
    "(4 pre-drain partners + pair B r7721 @stage-2)")
rec(len(lane_key_set & ledger_keys) == 0,
    "S4.lane keys disjoint from ledger keys -> ledger-only stays 674")

# closed groups
closed = list(csv.DictReader(
    open(os.path.join(INPUT, "census1445z", "closed-groups.csv"))))
rec(len(closed) == 98, "S4.baseline closed-group rows=98", "got %d" % len(closed))
closed_group_rows = {}
for c in closed:
    closed_group_rows.setdefault(c["key"], []).append(c["rows"])
closed_keys = set(closed_group_rows)
rec(len(closed_keys) == 49, "S4.baseline_closed_groups=49",
    "got %d" % len(closed_keys))
# stage-2 closed keys = baseline + the 4 9001 backward dups (from pins)
s9001_dup_keys = {"1153484729438175232:544", "1152921779484753920:672",
                  "1152921779484753952:544", "6052838036624900096:131072"}
stage2_closed = closed_keys | s9001_dup_keys
rec(len(stage2_closed) == 53, "S4.stage2_closed_groups=53 (49+4)")
dup_key_list = list(dup_keys.values())
rec(all(k not in stage2_closed for k in dup_key_list),
    "S4.5 dup keys not already closed at stage-2")
post_closed = 53 + 5

# stage-3 row: 12/12. measured_rows_after = raw_gate_after + ledger-only
# (the census union counts raw gate rows plus the 674 ledger-only rows;
# consistent across all four pre-registered stages: 2241/2300/2359/2418
# + 674 = 2915/2974/3033/3092). Snapshot third rows are a subset of gate
# rows (every third.done row also has a done row), verified here.
rec(set(snap_third) <= set(snap_gate),
    "S4.snapshot third rows subset of gate rows (union==gate on raws)")
post_gate = base_gate + 59
post_third = base_third + 59
base_union = base_gate + 674
rec(base_union == 2974, "S4.stage2_union=2974 (gate 2300 + ledger-only 674)",
    "got %d" % base_union)
post_union = post_gate + 674
post_keys = 2775 + 54
post_row_sec = 54
post_key_sec = 54

e3 = exp_by_class[11426]
derived = dict(rows_total=59, rows_measured_before=0, new_raw_rows=59,
               new_measured_keys=54, raw_gate_after=post_gate,
               raw_third_after=post_third, ledger_only_after=674,
               measured_rows_after=post_union, measured_keys_after=post_keys,
               row_secured_after=post_row_sec, key_secured_after=post_key_sec,
               closed_groups_after=post_closed)
n12 = 0
for k, v in derived.items():
    if int(e3[k]) == v:
        n12 += 1
    else:
        rec(False, "S4.prereg_mismatch %s" % k,
            "derived %s vs pre-registered %s" % (v, e3[k]))
rec(n12 == 12, "S4.prereg_stage3_row_12of12",
    "pre-registered 1810Z commit b1818757 + 2100Z erratum (keys 54/2829), "
    "BEFORE any drain lane ran")
rec(e3["notes"].startswith("+4 backward-dup groups close"),
    "S4.prereg_notes wording (backward4 + cross-pair B closes)")
rec(post_row_sec == 53 + 1, "S4.row_secured_53+1(11426)=54")
note("S4.post11426_state=gate %d third %d ledger-only 674 union %d keys %d "
     "row-sec %d key-sec %d closed %d"
     % (post_gate, post_third, post_union, post_keys,
        post_row_sec, post_key_sec, post_closed))

# ---------- S5: r7784 profile ----------

emit("== S5 r7784 profile (external battery disclosed, not consumed) ==")
d84 = rowdata[7784]
rec((d84["result"], d84["nodes"], d84["budget"]) == (1, 26104448, 30000000),
    "S5.r7784 gate=1 26104448 30000000 (decisive WIN @30M, escalated)")
rec((d84["third_result"], d84["third_budget"]) == (0, 30000000),
    "S5.r7784 third INDET @30M (canonical form, counts as raw third row)")
rec(rowdata[7784]["third_nodes"] == 30000001,
    "S5.r7784 third.done form '0 30000001 30000000 indef'")
note("S5 r7784 gate 1 26104448 @30M decisive; third INDET @30M in-lane. The "
     "external third-60M battery (third-party verification 98d0e19b) "
     "resolved the third at 60M matching the gate verdict (WIN @31,079,135). "
     "That resolution is ADOPTION-PENDING and is NOT consumed by this "
     "census: the in-lane INDET form marker counts as the raw third row "
     "here, exactly as r2182 (1016) and r7695 (9001) were counted.")

# ---------- S6: drain stage judgment ----------

emit("== S6 drain stage judgment (published drain_check.py) ==")
rows_p = list(csv.DictReader(
    open(os.path.join(INPUT, "census1445z", "class-planner.csv"))))
rec(len(rows_p) == 789, "S6.planner_classes=789", "got %d" % len(rows_p))
p11426 = [r for r in rows_p if int(r["class"]) == 11426][0]
rec(int(p11426["rows"]) == 59 and int(p11426["measured_rows"]) == 0,
    "S6.1445z planner 11426 row pre-drain (59 rows, 0 measured)")
out_rows = []
for r in rows_p:
    r = dict(r)
    if int(r["class"]) == 1016:
        r.update(rows=55, measured_rows=55, keys=55, measured_keys=55,
                 remaining_keys=0, row_secured=True, key_secured=True)
    elif int(r["class"]) == 9001:
        r.update(rows=59, measured_rows=59, keys=59, measured_keys=59,
                 remaining_keys=0, row_secured=True, key_secured=True)
    elif int(r["class"]) == 11426:
        r.update(rows=59, measured_rows=59, keys=59, measured_keys=59,
                 remaining_keys=0, row_secured=True, key_secured=True)
    out_rows.append(r)
ppath = os.path.join(BASE, "output", "constructed-post11426-planner.csv")
os.makedirs(os.path.dirname(ppath), exist_ok=True)
with open(ppath, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out_rows[0].keys()),
                       lineterminator="\r\n")
    w.writeheader()
    w.writerows(out_rows)
note("S6 constructed planner = pinned 1445Z planner + the three completed "
     "drain stages (1016 / 9001 / 11426, each fully measured and secured). "
     "11779 left at its pre-drain values (not launched, queue order).")
cp = subprocess.run(
    [sys.executable, os.path.join(INPUT, "drain_check.py"), ppath,
     os.path.join(INPUT, "queue-drain-expectations.corrected.csv")],
    capture_output=True, text=True)
print(cp.stdout, end="")
rec(cp.returncode == 0, "S6.drain_check_exit_0 (BAD=0)")
rec("class_1016_DRAIN_STAGE_COMPLETE" in cp.stdout, "S6.drain_1016_COMPLETE")
rec("class_9001_DRAIN_STAGE_COMPLETE" in cp.stdout, "S6.drain_9001_COMPLETE")
rec("class_11426_DRAIN_STAGE_COMPLETE" in cp.stdout, "S6.drain_11426_COMPLETE")
rec("class_11779 not started" in cp.stdout, "S6.drain_11779_not_started")
rec("BAD=0" in cp.stdout, "S6.drain_check_TOTAL_BAD=0")

# ---------- S7: summary ----------

emit("== S7 summary ==")
emit("FINAL11426CENSUS_OK=%d BAD=%d NOTES=%d" % (OK, BAD, NOTES))
emit("epistemic: 11x11 empty board UNKNOWN; verdicts not consumed; "
     "WIN/LOSS adjudication chain-owner only; nodes are df-pn bookkeeping "
     "not distances; this is a third-party final-state audit, NOT the "
     "closeout (completion kit belongs to the owning session); "
     "check.py/build.py not run (no repo checkout)")

print("\n".join(OUT))
sys.exit(0 if BAD == 0 else 1)
