#!/usr/bin/env python3
# midflight_audit_11426.py -- read-only third-party mid-flight audit of the
# class-11426 lane (n11-11426-midflight-dup-audit-2350z-20261211).
#
# Verifies, against a ONE-TIME snapshot taken 2026-12-11T23:54:15Z (read-only;
# the owning session's lane dir was never written by this audit):
#   S0  engine/manifest/prediction pins
#   S1  frozen-scope immutability (311 files + k18cal + frozen log rows vs the
#       published 2335z freeze manifest, sha256 ca0ee60a...)
#   S2  0500z advance rows r7805-r7808 internal consistency
#       (+ r7805.pp1 byte-identity with the stall-evidence kit's stalled raw)
#   S3  post-claim landed rows r7809-r7829 (STATE semantics for in-flight rows)
#   S4  dup obligations node-exact from primary raws, both sides
#       (r7783==r1682, r7785==r1779, r7786==r6389, r7819==r1901, r7788==r7721)
#       + cross-pair C registration (r7822 pins r7931's expectation)
#   S5  mid-lane census delta (done rows, distinct keys, verdict ledger counts)
#   S6  summary
#
# Deterministic: no timestamps, no wall_s in output, all lists sorted.
# Exit 0 iff BAD == 0. STATE (mid-flight, not FAIL) is reported separately.
#
# Epistemic status: 11x11 empty board UNKNOWN; verdicts NOT consumed;
# WIN/LOSS adjudication chain-owner only; ledger result codes 1/2 are
# df-pn ledger entries, not distances.

import hashlib
import os
import re
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANE = os.path.join(BASE, "snapshot", "lane-output")
PARTNERS = os.path.join(BASE, "snapshot", "partners")
INPUT = os.path.join(BASE, "input")

OK = 0
BAD = 0
STATE = 0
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


def rec_state(label, detail=""):
    global STATE
    STATE += 1
    emit("STATE %s%s" % (label, (" | " + detail) if detail else ""))


def sha256_file(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


# ---------- parsers ----------

def parse_pp(path):
    """Return list of replay-row dicts from a gate pp .out file."""
    rows = []
    with open(path) as f:
        for ln in f:
            ln = ln.rstrip("\n")
            if ln.startswith("replay,"):
                p = ln.split(",")
                rows.append({
                    "budget": int(p[5]), "result": int(p[6]),
                    "nodes": int(p[7]), "wall_s": p[8],
                    "key_lo": p[9], "key_hi": p[10], "legal": p[3],
                })
    return rows


def parse_third(path):
    """Return the third-row dict from a third .A/.B file."""
    with open(path) as f:
        for ln in f:
            ln = ln.rstrip("\n")
            if ln.startswith("third,"):
                p = ln.split(",")
                return {
                    "result": int(p[5]), "nodes": int(p[6]), "visit": p[7],
                    "wall_s": p[8], "key_lo": p[9], "key_hi": p[10],
                    "mode": p[11],
                    "extra": ",".join(p[12:]),
                }
    return None


def parse_done(path):
    with open(path) as f:
        p = f.read().split()
    return {"result": int(p[0]), "nodes": int(p[1]), "budget": int(p[2]),
            "pair_identical": len(p) >= 4 and p[3] == "pair-identical"}


def load_log():
    with open(os.path.join(LANE, "lane11426.log")) as f:
        return [ln.rstrip("\n") for ln in f]


LOG = load_log()


def log_lines_matching(row, pat):
    """All log lines for `row` whose remainder matches regex `pat`
    (timestamp and 'r<row> ' prefix stripped)."""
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


# ---------- S0: pins ----------

emit("== S0 pins ==")
R6_PREREG = {
    "host_bin": "36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb",
    "third_impl": "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998",
    "probe_worklist": "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa",
    "lane11426_sh": "230a86c3aea2227e608938be9c988311296a0622bbc84f69948c5c59d78d4c2c",
}
with open(os.path.join(INPUT, "engine-pins.txt")) as f:
    for ln in f:
        ln = ln.strip()
        if not ln:
            continue
        h, p = ln.split(None, 1)
        name = os.path.basename(p.strip())
        key = {"host_bin": "host_bin", "third_impl.js": "third_impl",
               "probe-worklist.csv": "probe_worklist",
               "lane11426.sh": "lane11426_sh"}.get(name)
        if key:
            rec(h == R6_PREREG[key], "S0 engine pin %s" % name,
                "sha256=%s" % h[:16] + "...")

FM_PATH = os.path.join(INPUT, "freeze-manifest-11426.csv")
fm_sha = sha256_file(FM_PATH)
rec(fm_sha == "ca0ee60afba9ec373d15e285db7356bf66556f567212b7ec4e395a977837bdb3",
    "S0 freeze-manifest-11426.csv sha256", "got %s" % fm_sha)

PINS_PATH = os.path.join(INPUT, "ranks3-5-backward-dup-pins.txt")
pins_sha = sha256_file(PINS_PATH)
rec(pins_sha == "a61123b2b3a8c57ccb0b3e1e04a1a170ec30c4230acc95e12c20225248ae7b99",
    "S0 ranks3-5-backward-dup-pins.txt sha256", "got %s" % pins_sha)

# parse preanalysis pins (class 11426 rows)
pins = {}  # row -> (gate_expect, third_expect, partner_row)
with open(PINS_PATH) as f:
    for ln in f:
        ln = ln.strip()
        if not ln or ln.startswith("#"):
            continue
        p = ln.split(",")
        if p[0] == "11426":
            pins[int(p[1])] = (p[5], p[6], int(p[3]))

# parse lane predictions file (snapshot)
pred_back = {}   # row -> (gate_str, third_str, partner)
pred_cross = {}  # row -> partner row (other lane)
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
        "S0 prediction==preanalysis pin r%d" % row,
        "gate '%s' third '%s' partner r%d" % (g, t, partner))
rec(sorted(pred_cross.items()) == [(7788, 7721), (7822, 7931)],
    "S0 cross-pairs registered (r7788=r7721 pair B, r7822=r7931 pair C)",
    "got %s" % sorted(pred_cross.items()))

# ---------- S1: frozen-scope immutability ----------

emit("== S1 frozen scope vs 2335z freeze manifest ==")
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
        # derived: log lines 3..76 (row lines for r7781-r7804)
        acc = b""
        raw = open(os.path.join(LANE, "lane11426.log"), "rb").read()
        for ln in raw.split(b"\n")[2:76]:
            acc += ln + b"\n"
        got = hashlib.sha256(acc).hexdigest()
        if got == h and len(acc) == size:
            s1_files += 1
        else:
            s1_bad += 1
            emit("BAD  S1 frozenrows | want %s got %s" % (h, got))
        continue
    p = os.path.join(LANE, rel)
    if not os.path.exists(p):
        s1_bad += 1
        emit("BAD  S1 missing frozen file %s" % rel)
        continue
    got = sha256_file(p)
    if got == h and os.path.getsize(p) == size:
        s1_files += 1
    else:
        s1_bad += 1
        emit("BAD  S1 frozen file mutated %s | want %s got %s" % (rel, h, got))
rec(s1_bad == 0, "S1 frozen-scope immutability (311 files + k18cal + frozen log rows)",
    "%d/%d byte-identical to freeze manifest" % (s1_files, len(frozen_rows)))

# ---------- row-level checks ----------

def budgets_for(row):
    bs = set()
    for fn in os.listdir(LANE):
        m = re.match(r"^r%d\.(\d+)\.pp1\.out$" % row, fn)
        if m:
            bs.add(int(m.group(1)))
    return sorted(bs)


def check_row(row, tag):
    """Full internal-consistency check for a landed row. Returns
    (decisive_dict or None, problems list)."""
    probs = []
    bs = budgets_for(row)
    if not bs:
        return None, ["no gate pp files"]
    pp_by_budget = {}
    for b in bs:
        vals = []
        for k in range(1, 5):
            p = os.path.join(LANE, "r%d.%d.pp%d.out" % (row, b, k))
            if not os.path.exists(p):
                probs.append("missing pp%d @%d" % (k, b))
                continue
            r = parse_pp(p)
            if len(r) != 1:
                probs.append("pp%d @%d replay rows=%d" % (k, b, len(r)))
                continue
            vals.append(r[0])
        if len(vals) == 4:
            sig = {(v["result"], v["nodes"], v["key_lo"], v["key_hi"], v["legal"]) for v in vals}
            if len(sig) != 1:
                probs.append("pp not node-exact @%d: %s" % (b, sorted(sig)))
            pp_by_budget[b] = vals[0]
    # done marker
    dp = os.path.join(LANE, "r%d.done" % row)
    if not os.path.exists(dp):
        return None, probs + ["no .done"]
    done = parse_done(dp)
    db = done["budget"]
    if db not in pp_by_budget:
        probs.append("done budget %d has no node-exact pp set" % db)
    else:
        v = pp_by_budget[db]
        if (done["result"], done["nodes"]) != (v["result"], v["nodes"]):
            probs.append("done != pp @%d: done %s vs pp %s"
                         % (db, (done["result"], done["nodes"]),
                            (v["result"], v["nodes"])))
    # non-decisive budgets must be INDET (result 0)
    for b, v in sorted(pp_by_budget.items()):
        if b != db and v["result"] != 0:
            probs.append("non-decisive budget %d result=%d" % (b, v["result"]))
    # log gate lines
    for b in sorted(pp_by_budget):
        v = pp_by_budget[b]
        if v["result"] == 0:
            esc = log_lines_matching(row, r"^%dM 4/4 INDET -> \d+M escalation$" % (b // 1000000))
            rec(len(esc) >= 1, "%s r%d gate INDET->escalation log line @%dM" % (tag, row, b // 1000000),
                "" if esc else "missing")
        else:
            want = r"^%dM 4/4 node-exact result=%d nodes=%d$" % (
                b // 1000000, v["result"], v["nodes"])
            got = log_lines_matching(row, want)
            if len(got) < 1:
                probs.append("gate log line missing @%d (want %s)" % (b, want))
    # START key consistency
    starts = log_lines_matching(row, r"^START key=\d+:\d+ legal=\d+$")
    key = "%s:%s" % (pp_by_budget[db]["key_lo"], pp_by_budget[db]["key_hi"])
    if starts and not any(("key=" + key) in s for s in starts):
        probs.append("START key mismatch: raw %s log %s" % (key, starts[:1]))
    # third
    decisive = {"row": row, "budget": db, "result": done["result"],
                "nodes": done["nodes"], "key": key,
                "legal": pp_by_budget[db]["legal"]}
    tdp = os.path.join(LANE, "r%d.third.done" % row)
    if not os.path.exists(tdp):
        return decisive, probs  # third in flight: caller treats as STATE
    tdone = parse_done(tdp)
    tb = tdone["budget"]
    ta = parse_third(os.path.join(LANE, "r%d.third.A.%d" % (row, tb)))
    tbp = parse_third(os.path.join(LANE, "r%d.third.B.%d" % (row, tb)))
    if ta is None or tbp is None:
        probs.append("third A/B missing @%d" % tb)
    else:
        sig = (ta["result"], ta["nodes"], ta["visit"], ta["key_lo"], ta["key_hi"],
               ta["mode"], ta["extra"])
        sigb = (tbp["result"], tbp["nodes"], tbp["visit"], tbp["key_lo"], tbp["key_hi"],
                tbp["mode"], tbp["extra"])
        if sig != sigb:
            probs.append("third A/B not pair-identical @%d" % tb)
        if ta["mode"] != "clean":
            probs.append("third decisive mode=%s" % ta["mode"])
        if (tdone["result"], tdone["nodes"]) != (ta["result"], ta["nodes"]) \
                or not tdone["pair_identical"]:
            probs.append("third.done != third A @%d" % tb)
        if ta["key_lo"] != pp_by_budget[db]["key_lo"] or \
                ta["key_hi"] != pp_by_budget[db]["key_hi"]:
            probs.append("third key != gate key")
        want = r"^third pair node-identical cap=%d result=%d nodes=%d$" % (
            tb, ta["result"], ta["nodes"])
        if len(log_lines_matching(row, want)) < 1:
            probs.append("third log line missing @%d" % tb)
    # non-decisive third budgets: runlimit:cap, result 0
    for fn in sorted(os.listdir(LANE)):
        m = re.match(r"^r%d\.third\.A\.(\d+)$" % row, fn)
        if not m:
            continue
        b = int(m.group(1))
        if b == tb:
            continue
        t = parse_third(os.path.join(LANE, fn))
        if t and (t["result"] != 0 or t["mode"] != "runlimit:cap"):
            probs.append("third A @%d result=%d mode=%s (expected runlimit INDET)"
                         % (b, t["result"], t["mode"]))
    decisive["third_result"] = tdone["result"]
    decisive["third_nodes"] = tdone["nodes"]
    decisive["third_budget"] = tb
    return decisive, probs


def audit_row(row, tag):
    global OK, BAD, STATE
    d, probs = check_row(row, tag)
    if d is None and probs and "no .done" in str(probs):
        rec_state("r%d not landed at snapshot (gate in flight or pending)" % row,
                  "; ".join(sorted(set(probs))[:3]))
        return None
    if probs:
        BAD += 1
        emit("BAD  %s r%d | %s" % (tag, row, "; ".join(sorted(set(probs)))))
        return d
    OK += 1
    if "third_result" in d:
        emit("OK   %s r%d | gate %d %d @%d, third %d %d @%d pair-identical, key %s"
             % (tag, row, d["result"], d["nodes"], d["budget"],
                d["third_result"], d["third_nodes"], d["third_budget"], d["key"]))
    else:
        emit("OK   %s r%d | gate %d %d @%d, third IN FLIGHT, key %s"
             % (tag, row, d["result"], d["nodes"], d["budget"], d["key"]))
    return d


# ---------- S2: 0500z advance rows ----------

emit("== S2 0500z advance r7805-r7808 ==")
s2 = {}
for row in (7805, 7806, 7807, 7808):
    s2[row] = audit_row(row, "S2")
# r7805.pp1 byte-identity with stall-evidence kit published raw (21:31Z stall)
pp1_sha = sha256_file(os.path.join(LANE, "r7805.15000000.pp1.out"))
rec(pp1_sha == "4d60a752973ef3db25a5076c1f7c1b51ee66c4cc9c37144336b416e88a4a5e03",
    "S2 r7805.pp1 byte-identical to stall-evidence kit raw (resume reused stalled pp1)",
    "sha256=%s" % pp1_sha)
# r7808 escalation structure
if s2.get(7808):
    d = s2[7808]
    rec(d["budget"] == 30000000 and d["third_budget"] == 30000000,
        "S2 r7808 escalation 15M INDET -> 30M decisive (gate+third)",
        "gate %d @%d third %d @%d" % (d["result"], d["budget"],
                                     d.get("third_result", -1), d.get("third_budget", -1)))

# ---------- S3: post-claim landed rows ----------

emit("== S3 post-claim landed rows r7809-r7829 (snapshot 23:54:15Z) ==")
s3 = {}
for row in range(7809, 7830):
    s3[row] = audit_row(row, "S3")
done_marker = os.path.join(LANE, "LANE11426_DONE")
rec(not os.path.exists(done_marker),
    "S3 LANE11426_DONE absent (lane in flight at snapshot)")

# ---------- S4: dup obligations ----------

emit("== S4 dup obligations (primary raws, both sides) ==")


def partner_raw(partner, suffix):
    return os.path.join(PARTNERS, "r%d%s" % (partner, suffix))


def check_dup(row, partner, tag):
    global OK, BAD
    probs = []
    d = s2.get(row) or s3.get(row)
    # frozen rows r7783/r7785/r7786/r7788 are not in s2/s3; audit them fresh
    if d is None or "third_result" not in d:
        d2, p2 = check_row(row, tag)
        probs += p2
        d = d2
    if d is None or "third_result" not in d:
        BAD += 1
        emit("BAD  %s r%d==r%d | lane side incomplete: %s"
             % (tag, row, partner, "; ".join(sorted(set(probs))[:4])))
        return
    # partner side
    pd = parse_done(partner_raw(partner, ".done"))
    ptd = parse_done(partner_raw(partner, ".third.done"))
    ppp_path = partner_raw(partner, ".%d.pp1.out" % pd["budget"])
    if not os.path.exists(ppp_path):
        ppp_path = partner_raw(partner, ".15000000.pp1.out")
    ppp = parse_pp(ppp_path) if os.path.exists(ppp_path) else None
    pta_path = partner_raw(partner, ".third.A.%d" % ptd["budget"])
    if not os.path.exists(pta_path):
        pta_path = partner_raw(partner, ".third.A.15000000")
    pta = parse_third(pta_path) if os.path.exists(pta_path) else None
    if (pd["result"], pd["nodes"], pd["budget"]) != \
            (d["result"], d["nodes"], d["budget"]):
        probs.append("gate done mismatch: lane (%d,%d,%d) partner (%d,%d,%d)"
                     % (d["result"], d["nodes"], d["budget"],
                        pd["result"], pd["nodes"], pd["budget"]))
    if (ptd["result"], ptd["nodes"], ptd["budget"]) != \
            (d["third_result"], d["third_nodes"], d["third_budget"]):
        probs.append("third done mismatch")
    if ppp and ppp[0]["budget"] == pd["budget"] and \
            (ppp[0]["result"], ppp[0]["nodes"]) != (d["result"], d["nodes"]):
        probs.append("gate pp1 node mismatch")
    if pta and (pta["result"], pta["nodes"]) != (d["third_result"], d["third_nodes"]):
        probs.append("third A node mismatch")
    if ppp and (ppp[0]["key_lo"], ppp[0]["key_hi"]) != \
            (d["key"].split(":")[0], d["key"].split(":")[1]):
        probs.append("key mismatch lane %s partner %s:%s"
                     % (d["key"], ppp[0]["key_lo"], ppp[0]["key_hi"]))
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
        BAD += 1
        emit("BAD  %s r%d==r%d | %s" % (tag, row, partner,
                                        "; ".join(sorted(set(probs)))))
    else:
        OK += 1
        emit("OK   %s r%d==r%d node-exact MATCH | gate %d %d @%d, third %d %d @%d, key %s"
             % (tag, row, partner, d["result"], d["nodes"], d["budget"],
                d["third_result"], d["third_nodes"], d["third_budget"], d["key"]))


for row, partner in [(7783, 1682), (7785, 1779), (7786, 6389),
                     (7819, 1901), (7788, 7721)]:
    tag = "S4 backward" if row != 7788 else "S4 pairB"
    check_dup(row, partner, tag)

# frozen-scope dup rows also get the full internal-consistency audit
emit("== S4b frozen dup rows internal consistency ==")
for row in (7783, 7785, 7786, 7788):
    d, probs = check_row(row, "S4b")
    if probs:
        BAD += 1
        emit("BAD  S4b r%d | %s" % (row, "; ".join(sorted(set(probs)))))
    else:
        OK += 1
        emit("OK   S4b r%d internally consistent | gate %d %d @%d third %d %d @%d"
             % (row, d["result"], d["nodes"], d["budget"],
                d["third_result"], d["third_nodes"], d["third_budget"]))

# cross-pair C registration
emit("== S4c cross-pair C registration (r7822 pins r7931, consumed by 11779) ==")
d22 = s3.get(7822)
if d22 and "third_result" in d22:
    OK += 1
    emit("OK   S4c r7822 measured first; r7931 expectation REGISTERED (not consumed): "
         "gate %d %d @%d + third %d %d @%d pair-identical, key %s"
         % (d22["result"], d22["nodes"], d22["budget"],
            d22["third_result"], d22["third_nodes"], d22["third_budget"], d22["key"]))
    rec(7822 in pred_cross and pred_cross[7822] == 7931,
        "S4c r7822=r7931 pair C registered in pinned predictions")
else:
    BAD += 1
    emit("BAD  S4c r7822 incomplete at snapshot")

# ---------- S5: mid-lane census delta ----------

emit("== S5 mid-lane census delta (snapshot 23:54:15Z) ==")
queue = [int(x) for x in open(os.path.join(INPUT, "queue.txt")).read().split()]
rec(queue == list(range(7781, 7840)), "S5 queue r7781-r7839 (59 rows)",
    "rows=%d" % len(queue))
done_rows = [r for r in queue if os.path.exists(os.path.join(LANE, "r%d.done" % r))]
third_rows = [r for r in queue
              if os.path.exists(os.path.join(LANE, "r%d.third.done" % r))]
emit("S5 done rows: %d/59 (r%d-r%d)" % (len(done_rows), done_rows[0], done_rows[-1]))
emit("S5 third-done rows: %d/59" % len(third_rows))
keys = {}
for r in done_rows:
    b = parse_done(os.path.join(LANE, "r%d.done" % r))["budget"]
    v = parse_pp(os.path.join(LANE, "r%d.%d.pp1.out" % (r, b)))[0]
    keys[r] = "%s:%s" % (v["key_lo"], v["key_hi"])
distinct = sorted(set(keys.values()))
rec(len(distinct) == len(keys), "S5 intra-class dup among done rows = 0",
    "%d done rows, %d distinct keys" % (len(keys), len(distinct)))
DUP_ROWS = {7783, 7785, 7786, 7819, 7788}
new_keys = len(distinct) - len(DUP_ROWS)
emit("S5 new keys = %d (distinct %d - backward/pairB dup rows %d)"
     % (new_keys, len(distinct), len(DUP_ROWS)))
verdicts = {}
for r in done_rows:
    v = parse_done(os.path.join(LANE, "r%d.done" % r))["result"]
    verdicts[v] = verdicts.get(v, 0) + 1
emit("S5 ledger verdict distribution among done rows (NOT consumed): " +
     ", ".join("result=%d x%d" % (k, verdicts[k]) for k in sorted(verdicts)))
rec(set(verdicts) <= {1, 2}, "S5 all done rows decisive (ledger 1/2 only)",
    "distribution %s" % sorted(verdicts.items()))
rec(not os.path.exists(done_marker), "S5 LANE11426_DONE absent")

# ---------- S6: summary ----------

emit("== S6 summary ==")
emit("MIDFLIGHT11426AUDIT_OK=%d BAD=%d STATE=%d" % (OK, BAD, STATE))
emit("epistemic: 11x11 empty board UNKNOWN; verdicts not consumed; "
     "WIN/LOSS adjudication chain-owner only; snapshot read-only; "
     "owning 2310z lane session untouched")

print("\n".join(OUT))
sys.exit(0 if BAD == 0 else 1)
