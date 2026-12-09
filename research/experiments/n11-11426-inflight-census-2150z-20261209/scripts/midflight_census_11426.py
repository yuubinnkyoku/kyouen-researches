#!/usr/bin/env python3
"""Mid-flight census of the 11426 lane (frozen-row scope), third-party.

Reads ONLY:
  - the pinned lane directory (synced knowledge root copy of the mount
    session's own lane output; provenance disclosed in the kit README),
  - the freeze manifest (rows DONE at freeze time, with sha256 pins),
  - the 9001 lane's r7721 raws (cross-pair B partner),
  - the 11779 lane's staged predictions (readiness check).

Every check is scoped to the FROZEN row set, whose files are immutable once
written (driver resume-safety skips completed rows), so two runs of this
script are byte-identical even while the lane keeps progressing. The freeze
manifest pins every frozen file's sha256: any later mutation of a frozen row
is a BAD.

Pure stdlib. Exit 0 iff BAD == 0.
"""
import hashlib
import os
import re
import sys

ROOT = "/home/user/knowledge/kyouen-research"
LANE = os.path.join(ROOT, "_n11-187th-class11426-lane")
OUT = os.path.join(LANE, "output")
WL = os.path.join(LANE, "input", "probe-worklist.csv")
L9001 = os.path.join(ROOT, "_n11-186th-class9001-lane", "output")
L11779 = os.path.join(ROOT, "_n11-188th-class11779-lane")
MANIFEST = sys.argv[1] if len(sys.argv) > 1 else "freeze-manifest-11426.csv"

OK = 0
BAD = 0


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def pass_(name):
    global OK
    OK += 1
    print("PASS %s" % name)


def fail(name, why):
    global BAD
    BAD += 1
    print("FAIL %s :: %s" % (name, why))


def chk(name, exp, got):
    if exp == got:
        pass_(name)
    else:
        fail(name, "expected [%s] got [%s]" % (exp, got))


def state(msg):
    print("STATE %s" % msg)


# ---- S0: fleet / input pins ------------------------------------------------
PINS = [
    ("S0.host_bin", os.path.join(LANE, "bin", "host_bin"),
     "36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb"),
    ("S0.third_impl", os.path.join(LANE, "third", "third_impl.js"),
     "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998"),
    ("S0.worklist", WL,
     "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"),
    ("S0.k18_input", os.path.join(LANE, "input", "k18.input.csv"),
     "40a6aa78aa4eb7696b06347057d89e6baea2181a60cc0391759234b88ffb2629"),
    ("S0.predictions_11426", os.path.join(OUT, "dup-partner-predictions-11426.txt"),
     "49ea3c1f030621ac479daaf917cea894761d75e2066f4cb709eb238517fb4585"),
    ("S0.preanalysis_pins", os.path.join(ROOT, "research", "experiments",
                                         "n11-next-lanes-preanalysis-1600z-20261209",
                                         "output", "ranks3-5-backward-dup-pins.txt"),
     "a61123b2b3a8c57ccb0b3e1e04a1a170ec30c4230acc95e12c20225248ae7b99"),
]
print("== S0 pins")
for name, path, pin in PINS:
    if not os.path.exists(path):
        fail(name, "absent: %s" % path)
    else:
        chk(name, pin, sha256_file(path))

# ---- S1: freeze manifest verification (immutability) -----------------------
print("== S1 freeze-manifest immutability")
frozen_rows = []
manifest_files = {}
with open(MANIFEST, "r", encoding="utf-8") as f:
    for line in f:
        line = line.rstrip("\n")
        if line.startswith("# frozen rows"):
            frozen_rows = [int(x[1:]) for x in line.split(":")[1].split()]
        elif line and not line.startswith("#"):
            parts = line.split(",")
            if len(parts) == 3:
                manifest_files[parts[0]] = (int(parts[1]), parts[2])
chk("S1.frozen-row-count", 24, len(frozen_rows))
chk("S1.frozen-rows-contiguous-7781-7804", list(range(7781, 7805)), frozen_rows)
missing = 0
mutated = 0
real_files = 0
for rel, (size, pin) in sorted(manifest_files.items()):
    if rel == "lane11426.log.frozenrows":
        continue  # virtual entry: hash of frozen-row log lines, checked in S6
    real_files += 1
    p = os.path.join(OUT, rel)
    if not os.path.exists(p):
        fail("S1.exists.%s" % rel, "file vanished after freeze")
        missing += 1
    else:
        actual = sha256_file(p)
        if actual != pin or os.path.getsize(p) != size:
            fail("S1.immutable.%s" % rel, "size/sha256 changed after freeze")
            mutated += 1
if missing == 0 and mutated == 0:
    pass_("S1.all-frozen-files-immutable (%d files)" % real_files)

# ---- S2: per-row structural checks (frozen rows) ----------------------------
print("== S2 per-row (frozen scope)")
wl = {}
with open(WL, "r", encoding="utf-8") as f:
    header = f.readline()
    for line in f:
        parts = line.rstrip("\n").split(",")
        wl[int(parts[0])] = {"key": parts[2] + ":" + parts[3], "cls": parts[5]}
verdicts = {}
closed = 0
twoimpl = 0
for r in frozen_rows:
    chk("S2.r%d.class" % r, "11426", wl[r]["cls"])
    gd = open(os.path.join(OUT, "r%d.done" % r), "r", encoding="utf-8").read()
    g = gd.rstrip("\n").split(" ")
    chk("S2.r%d.done-format" % r, 3, len(g))
    res, nodes, budget = g[0], int(g[1]), int(g[2])
    verdicts[r] = res
    # replay passes
    passes = {}
    for name in sorted(os.listdir(OUT)):
        m = re.match(r"^r%d\.(\d+)\.pp(\d)\.out$" % r, name)
        if m:
            cap, pp = int(m.group(1)), int(m.group(2))
            for line in open(os.path.join(OUT, name), "r", encoding="utf-8"):
                if line.startswith("replay,"):
                    f2 = line.rstrip("\n").split(",")
                    passes[(cap, pp)] = (int(f2[5]), f2[6], int(f2[7]))
    caps = sorted(set(c for c, _ in passes))
    maxcap = caps[-1]
    at_max = [v for (c, p), v in passes.items() if c == maxcap]
    chk("S2.r%d.gate-4pass-at-max-budget" % r, 4, len(at_max))
    uniq = set((v[1], v[2]) for v in at_max)
    chk("S2.r%d.gate-node-exact-at-max" % r, 1, len(uniq))
    chk("S2.r%d.done-vs-replay" % r, (res, nodes, budget),
        (at_max[0][1], at_max[0][2], maxcap))
    for c in caps[:-1]:
        rung = [v for (cc, p), v in passes.items() if cc == c]
        chk("S2.r%d.esc-%d-4pass" % (r, c), 4, len(rung))
        chk("S2.r%d.esc-%d-indef" % (r, c), 1, len(set((v[1], v[2]) for v in rung)))
        chk("S2.r%d.esc-%d-indef-form" % (r, c), ("0", c), (rung[0][1], rung[0][2]))
    errsum = 0
    for name in sorted(os.listdir(OUT)):
        m = re.match(r"^r%d\.\d+\.pp\d\.err$" % r, name)
        if m:
            errsum += os.path.getsize(os.path.join(OUT, name))
    chk("S2.r%d.pp-err-empty" % r, 0, errsum)
    # third
    td = open(os.path.join(OUT, "r%d.third.done" % r), "r", encoding="utf-8").read()
    t = td.rstrip("\n").split(" ")
    ta = open(os.path.join(OUT, "r%d.third.A.%d" % (r, maxcap)), "r", encoding="utf-8").read()
    ta_f = ta.rstrip("\n").split(",")
    tb_path = os.path.join(OUT, "r%d.third.B.%d" % (r, maxcap))
    tres, tnod = ta_f[5], int(ta_f[6])
    if os.path.exists(tb_path):
        tb = open(tb_path, "r", encoding="utf-8").read()
        tb_f = tb.rstrip("\n").split(",")
        identical = (ta_f[:8] == tb_f[:8]) and (ta_f[9:] == tb_f[9:])
        chk("S2.r%d.third-AB-identical-excl-wall" % r, True, identical)
        chk("S2.r%d.third-done-prefix" % r, "%s %d %d" % (tres, tnod, maxcap),
            "%s %s %s" % (t[0], t[1], t[2]))
        chk("S2.r%d.third-done-suffix" % r, "pair-identical", t[3])
        chk("S2.r%d.two-impl-agreement" % r, res, tres)
        closed += 1
        state("r%d CLOSED (gate %s == third %s decisive; 4/4 node-exact + pair-identical)" % (r, res, tres))
    else:
        chk("S2.r%d.third-indef-nodes" % r, maxcap + 1, tnod)
        chk("S2.r%d.third-indef-format" % r, "indef", t[3])
        chk("S2.r%d.third-done-prefix-indef" % r, "0 %d %d" % (maxcap + 1, maxcap),
            "%s %s %s" % (t[0], t[1], t[2]))
        chk("S2.r%d.third-A-status" % r, "runlimit:cap", ta_f[11])
        twoimpl += 1
        state("r%d TWO-IMPL-OPEN (gate %s decisive @%d, third indef @%d; external battery path)" % (r, res, budget, maxcap))

# ---- S3: pinned obligations (backward-dup + cross-pair) ---------------------
print("== S3 obligations (pinned table, 11426 rows)")
OBL = [
    ("r7783", "1682", "5535", "1155876991862374400:0",
     "2 15410484 30000000", "2 17725822 30000000 pair-identical"),
    ("r7785", "1779", "6040", "1155314041908953088:128",
     "2 5507293 15000000", "2 6252973 15000000 pair-identical"),
    ("r7786", "6389", "8583", "1155314316786860032:0",
     "2 4003276 15000000", "2 4657487 15000000 pair-identical"),
    ("r7819", "1901", "14338", "1224979236083728384:131074",
     "1 4103300 15000000", "1 4729846 15000000 pair-identical"),
]
pred = open(os.path.join(OUT, "dup-partner-predictions-11426.txt"), "r", encoding="utf-8").read()
for row, part, pcls, key, gexp, texp in OBL:
    ri = int(row[1:])
    chk("S3.%s.key-vs-worklist" % row, key, wl[ri]["key"])
    chk("S3.%s.partner-class-vs-worklist" % row, pcls, wl[int(part)]["cls"])
    chk("S3.%s.prediction-file-contains-gate" % row, True, gexp in pred)
    chk("S3.%s.prediction-file-contains-third" % row, True, texp in pred)
    if ri in frozen_rows:
        gd = open(os.path.join(OUT, "r%d.done" % ri), "r", encoding="utf-8").read().rstrip("\n")
        td = open(os.path.join(OUT, "r%d.third.done" % ri), "r", encoding="utf-8").read().rstrip("\n")
        chk("S3.%s.gate-done-node-exact" % row, gexp, gd)
        chk("S3.%s.third-done-node-exact" % row, texp, td)
        state("%s backward-dup obligation vs partner %s (class %s) verified node-exact" % (row, part, pcls))
    else:
        state("%s PENDING (backward-dup obligation vs partner %s; driver has not reached)" % (row, part))
# cross-pair B: r7788 (this lane) vs r7721 (9001 lane, measured)
chk("S3.r7788.key-vs-worklist", "5836665254511116288:131072", wl[7788]["key"])
chk("S3.r7721.key-vs-worklist", "5836665254511116288:131072", wl[7721]["key"])
chk("S3.r7721.class-vs-worklist", "9001", wl[7721]["cls"])
g7788 = open(os.path.join(OUT, "r7788.done"), "r", encoding="utf-8").read().rstrip("\n")
t7788 = open(os.path.join(OUT, "r7788.third.done"), "r", encoding="utf-8").read().rstrip("\n")
g7721 = open(os.path.join(L9001, "r7721.done"), "r", encoding="utf-8").read().rstrip("\n")
t7721 = open(os.path.join(L9001, "r7721.third.done"), "r", encoding="utf-8").read().rstrip("\n")
chk("S3.pairB.gate-node-exact-r7788-vs-r7721", g7721, g7788)
chk("S3.pairB.third-node-exact-r7788-vs-r7721", t7721, t7788)
state("pair B (r7788 == r7721) gate+third node-exact: group closure condition met mid-flight (adoption chain-owner only)")
# cross-pair C: r7822 (this lane) vs r7931 (11779, unmeasured)
chk("S3.r7822.key-vs-worklist", "1224979236083728384:131073", wl[7822]["key"])
chk("S3.r7931.key-vs-worklist", "1224979236083728384:131073", wl[7931]["key"])
chk("S3.r7931.class-vs-worklist", "11779", wl[7931]["cls"])
if 7822 in frozen_rows:
    fail("S3.pairC.r7822", "unexpected: r7822 frozen but pair C partner unmeasured")
else:
    state("r7822 PENDING (cross-pair C vs r7931, class 11779; 11426 measures first)")

# ---- S4: escalation checks --------------------------------------------------
print("== S4 escalation")
for r, expect_cap in [(7783, 30000000), (7784, 30000000)]:
    gd = open(os.path.join(OUT, "r%d.done" % r), "r", encoding="utf-8").read().rstrip("\n")
    chk("S4.r%d.decisive-budget" % r, expect_cap, int(gd.split(" ")[2]))
    # 15M rung must be 4/4 INDET
    rung = []
    for name in sorted(os.listdir(OUT)):
        m = re.match(r"^r%d\.15000000\.pp(\d)\.out$" % r, name)
        if m:
            for line in open(os.path.join(OUT, name), "r", encoding="utf-8"):
                if line.startswith("replay,"):
                    f2 = line.rstrip("\n").split(",")
                    rung.append((f2[6], int(f2[7])))
    chk("S4.r%d.15M-rung-4pass" % r, 4, len(rung))
    chk("S4.r%d.15M-rung-indef" % r, 1, len(set(rung)))
    chk("S4.r%d.15M-rung-form" % r, ("0", 15000000), rung[0])

# ---- S5: two-impl-open registry (external battery candidates) ---------------
print("== S5 two-impl-open registry (frozen scope)")
for r in frozen_rows:
    td = open(os.path.join(OUT, "r%d.third.done" % r), "r", encoding="utf-8").read().rstrip("\n")
    if td.endswith("indef"):
        gd = open(os.path.join(OUT, "r%d.done" % r), "r", encoding="utf-8").read().rstrip("\n")
        ta = open(os.path.join(OUT, "r%d.third.A.30000000" % r), "r", encoding="utf-8").read().rstrip("\n").split(",")
        state("r%d REGISTER gate=[%s] third=[%s] key=%s:%s legal=%s -- external 60M battery candidate (r2182/r7695 precedent class)"
              % (r, gd, td, ta[9], ta[10], ta[3]))
chk("S5.two-impl-open-count-frozen", 1, twoimpl)
chk("S5.closed-count-frozen", 23, closed)

# ---- S6: integrity scan (torn lines, encoding) -------------------------------
print("== S6 integrity (frozen files)"
      if False else "== S6 integrity (frozen files)")
torn = 0
scanned = 0
for rel in sorted(manifest_files):
    if rel == "lane11426.log.frozenrows" or rel.startswith("k18cal"):
        continue
    scanned += 1
    p = os.path.join(OUT, rel)
    data = open(p, "rb").read()
    if b"\x00" in data:
        fail("S6.nul.%s" % rel, "NUL byte found")
        torn += 1
    if b"\r" in data:
        fail("S6.cr.%s" % rel, "CR byte found (LF-only convention)")
        torn += 1
    if rel.endswith(".err"):
        if len(data) != 0:
            fail("S6.err-nonempty.%s" % rel, "%d bytes" % len(data))
            torn += 1
    elif len(data) == 0:
        fail("S6.empty.%s" % rel, "zero-length non-err file")
        torn += 1
    elif not data.endswith(b"\n"):
        fail("S6.torn-no-final-newline.%s" % rel, "file does not end with newline (1845z byte-boundary split bug class)")
        torn += 1
if torn == 0:
    pass_("S6.all-frozen-files-integrity (%d files scanned)" % scanned)
# frozen-row log lines re-hash
pat = re.compile(r"r(\d+)\b")
lines = []
for line in open(os.path.join(OUT, "lane11426.log"), "r", encoding="utf-8", errors="replace"):
    mm = pat.search(line)
    if mm and int(mm.group(1)) in frozen_rows:
        lines.append(line)
blob = "".join(lines).encode("utf-8")
chk("S6.frozen-log-lines-hash", manifest_files["lane11426.log.frozenrows"][1],
    hashlib.sha256(blob).hexdigest())

# ---- S7: progress snapshot (frozen scope) ------------------------------------
print("== S7 progress (frozen scope)")
chk("S7.frozen-done-of-59", 24, len(frozen_rows))
v1 = sum(1 for r in frozen_rows if verdicts[r] == "1")
v2 = sum(1 for r in frozen_rows if verdicts[r] == "2")
print("STATE S7.verdicts-frozen WIN(1)=%d LOSS(2)=%d (adoption-pending scratch; verdicts NOT consumed)" % (v1, v2))
ts = []
for line in lines:
    mm = re.match(r"^(\d\d):(\d\d):(\d\d)", line)
    if mm:
        ts.append(int(mm.group(1)) * 3600 + int(mm.group(2)) * 60 + int(mm.group(3)))
if ts:
    span = ts[-1] - ts[0]
    pace = span / float(len(frozen_rows))
    remaining = 59 - len(frozen_rows)
    eta = ts[-1] + int(remaining * pace)
    print("STATE S7.pace frozen-span=%ds over %d rows = %.2f min/row; remaining %d rows -> projected +%d min (frozen-data extrapolation, escalation costs excluded)" % (span, len(frozen_rows), pace / 60.0, remaining, int(remaining * pace / 60)))
chk("S7.monotone-log-timestamps", True, ts == sorted(ts))

# ---- S8: 11779 readiness (queue discipline) ----------------------------------
print("== S8 11779 readiness")
chk("S8.predictions_11779_pin", "3970e60d91aacb91ea987ee4518313893aa22ed8fc7b64ee74af9d52d6088dd9",
    sha256_file(os.path.join(L11779, "output", "dup-partner-predictions-11779.txt")))
extra = [n for n in os.listdir(os.path.join(L11779, "output"))
         if n != "dup-partner-predictions-11779.txt"]
chk("S8.11779-output-only-predictions", 0, len(extra))
q = [int(x) for x in open(os.path.join(L11779, "queue.txt"), "r", encoding="utf-8").read().split()]
chk("S8.11779-queue-59-rows", 59, len(q))
chk("S8.11779-queue-range", list(range(7899, 7958)), q)
state("11779 NOT launched (queue order 9001 -> 11426 -> 11779; launch only after LANE11426_DONE)")

# ---- summary -----------------------------------------------------------------
print("SUMMARY MIDFLIGHT11426_OK=%d BAD=%d" % (OK, BAD))
sys.exit(0 if BAD == 0 else 1)
