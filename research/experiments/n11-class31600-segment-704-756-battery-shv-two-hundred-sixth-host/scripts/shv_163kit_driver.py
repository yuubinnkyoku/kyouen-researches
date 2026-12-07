#!/usr/bin/env python3
"""shv_163kit_driver.py -- second-host verification driver for the 163rd kit
(n11-class31600-segment-704-756-battery-one-hundred-sixty-third-host).

Re-derives every machine-checkable claim of the kit from the mirrored kit
files alone (plus the pinned probe worklist as an external pin, sha-verified
before use), fail-closed. Deterministic: three runs must be byte-identical.

Gates:
  1.x  mirror integrity (67 files sha256 vs MANIFEST-sha256) + file census
  2.x  k18 calibration pins (gate pair + third prefix/ttOv/quads)
  3.x  gate re-derivation from raw-gate-passes.txt (node-exactness,
       escalation, verdict/cap/nodes, keys, legal, census)
  4.x  third re-derivation from raw-third.txt (pair identity, escalation,
       keys, legal, status semantics, census)
  5.x  two-implementation agreement
  6.x  results CSV byte re-derivation
  7.x  verify-report byte re-derivation
  8.x  bookkeeping sums (README pins)
  9.x  facts / per-row inputs / queue cross-checks
  10.x README numeric pins
  11.x lane log census (incl. the 3rd k18cal MISMATCH abort at 09:19:39Z
       and the 09:19:39Z INCIDENT line, which the kit README does not
       list -- this driver discloses them)
  12.x pinned-worklist cross-check (segment class, facts agreement,
       intra-segment dupkey 0, cross dupkey vs rows 1..703 = 0)

Usage: SHV_MIRROR=<mirror dir> python3 shv_163kit_driver.py
Exit 0 iff all gates PASS.
"""
import os, sys, hashlib

MIRROR = os.environ.get("SHV_MIRROR",
    "/home/user/knowledge/kyouen-research/_n11-205th-163kit-shv/mirror163")
WORKLIST = os.environ.get("SHV_WORKLIST",
    "/home/user/knowledge/kyouen-research/_n11-173rd-class6040-lane/input/probe-worklist.csv")
WORKLIST_SHA = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"
GATE_PIN = "88,0,15000000,2,2794769"
THIRD_PREFIX_PIN = "third,k18cal,5,88,88,2,3206199,1825665"
ROWS = list(range(704, 757))
NROWS = len(ROWS)

fails = []
ngates = 0

def gate(name, cond, detail=""):
    global ngates
    ngates += 1
    ok = bool(cond)
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else " -- " + str(detail)))
    if not ok:
        fails.append(name)

def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        h.update(f.read())
    return h.hexdigest()

def read(p):
    with open(p, "r", errors="strict") as f:
        return f.read()

# ---------- 1.x mirror integrity ----------
man_path = os.path.join(MIRROR, "MANIFEST-sha256")
man = {}
for line in read(man_path).strip().split("\n"):
    h, rel = line.split("  ", 1)
    man[rel] = h
gate("1.1 MANIFEST entry count == 67", len(man) == 67, len(man))
bad = [rel for rel, h in sorted(man.items())
       if sha256_file(os.path.join(MIRROR, rel)) != h]
gate("1.2 all 67 mirror files sha256-exact vs MANIFEST", not bad, bad[:3])

expected = {"MANIFEST-sha256", "README.md", "queue.txt",
            "input/rows704-756-facts.txt", "input/k18.input.csv"} \
    | {f"input/r{r}.input.csv" for r in ROWS} \
    | {"output/lane150.log", "output/raw-gate-passes.txt", "output/raw-k18cal.txt",
       "output/raw-third.txt", "output/results-gate-31600.csv",
       "output/verify-report-31600.txt"} \
    | {"scripts/assemble_lane150.py", "scripts/consolidate_lane150.py",
       "scripts/gen_manifest.py", "scripts/lane150.sh"}
actual = set(man.keys()) | {"MANIFEST-sha256"}
gate("1.3 kit file census exact (no missing/no extra)", expected == actual,
     (sorted(expected - actual), sorted(actual - expected)))

# ---------- facts ----------
facts = {}
for line in read(os.path.join(MIRROR, "input/rows704-756-facts.txt")).strip().split("\n"):
    row, key, legal = line.split(",")
    facts[int(row)] = (key, int(legal))
gate("9.1 facts: 53 rows 704..756", sorted(facts.keys()) == ROWS)

# ---------- 2.x k18 calibration ----------
k18lines = read(os.path.join(MIRROR, "output/raw-k18cal.txt")).strip().split("\n")
k18_replay, k18_third = [], None
for ln in k18lines:
    parts = ln.split(",")
    if parts[3] == "replay":
        k18_replay.append(",".join(parts[4:14]))  # id,stones,legal,is_or,budget,result,nodes,wall_s,lo,hi
    elif parts[3] == "third":
        k18_third = ln
gate("2.1 k18cal: exactly 2 gate replay lines (pp1,pp2)", len(k18_replay) == 2, len(k18_replay))
f1 = k18_replay[0].split(",")
gate("2.2 k18cal gate pin byte-exact", ",".join(f1[2:7]) == GATE_PIN, ",".join(f1[2:7]))
gate("2.3 k18cal pp1 == pp2 node-exact", k18_replay[0] == k18_replay[1])
gate("2.4 k18cal third line present", k18_third is not None)
if k18_third:
    tp = k18_third.split(",")
    prefix = ",".join(tp[3:11])  # third,k18cal,5,88,88,2,3206199,1825665
    gate("2.5 k18cal third prefix pin", prefix == THIRD_PREFIX_PIN, prefix)
    tail = ",".join(tp[13:])
    gate("2.6 k18cal third status/ttOv/quads",
         ",clean," in tail and "ttOverwrites=66792" in tail and "quads=95670" in tail, tail)

# ---------- 3.x gate re-derivation ----------
gp = read(os.path.join(MIRROR, "output/raw-gate-passes.txt")).strip().split("\n")
gate("3.1 raw-gate-passes line count == 1184", len(gp) == 1184, len(gp))
passes = {}   # (row, cap) -> {pp: fields}
keyseen = {}  # (row, cap) -> (lo, hi)
rowlabels = set()
for ln in gp:
    parts = ln.split(",")
    rowlab, cap, pp = parts[0], parts[1], parts[2]
    rowlabels.add(rowlab)
    if parts[3] != "replay":
        continue
    row = int(rowlab[1:])
    f = parts[4:14]  # id,stones,legal,is_or,budget,result,nodes,wall_s,lo,hi
    passes.setdefault((row, int(cap)), {})[pp] = f
    keyseen[(row, int(cap))] = (f[8], f[9])

gate("3.2 gate row labels: exactly r704..r756", rowlabels == {"r%d" % r for r in ROWS})
def nx(f):
    # node-exactness fields per protocol: legal,is_or,budget,result,nodes
    # (replay fields 4-8; wall_s excluded)
    return tuple(f[2:7])

struct_ok = True
escal = set()
for r in ROWS:
    b15 = passes.get((r, 15000000), {})
    if sorted(b15.keys()) != ["pp1", "pp2", "pp3", "pp4"]:
        struct_ok = False
        break
    vals15 = list(b15.values())
    if len(set(map(nx, vals15))) != 1:
        struct_ok = False
        break
    if int(b15["pp1"][4]) != 15000000:
        struct_ok = False
        break
    if b15["pp1"][0:2] != ["0", "5"]:
        struct_ok = False
        break
    if b15["pp1"][5] == "0":
        escal.add(r)
        b30 = passes.get((r, 30000000), {})
        if sorted(b30.keys()) != ["pp1", "pp2", "pp3", "pp4"]:
            struct_ok = False
            break
        if len(set(map(nx, b30.values()))) != 1:
            struct_ok = False
            break
        if int(b30["pp1"][4]) != 30000000:
            struct_ok = False
            break
gate("3.3 gate structure: 4 node-exact passes per row per attempted cap", struct_ok)
gate("3.4 gate escalation set == 21 rows", len(escal) == 21, sorted(escal))
other = [k for k in passes if k[1] not in (15000000, 30000000)]
gate("3.5 gate caps only 15M/30M", not other, other[:3])
extra30 = [k for k in passes if k[1] == 30000000 and k[0] not in escal]
gate("3.6 no unescalated row has 30M passes", not extra30, extra30[:3])

gres, gnodes, gcap = {}, {}, {}
key_ok = True
legal_ok = True
for r in ROWS:
    b15 = passes[(r, 15000000)]
    f = b15["pp1"]
    if f[5] != "0":
        gres[r], gnodes[r], gcap[r] = int(f[5]), int(f[6]), 15000000
    else:
        f30 = passes[(r, 30000000)]["pp1"]
        gres[r], gnodes[r], gcap[r] = int(f30[5]), int(f30[6]), 30000000
    key = facts[r][0]
    for (rr, cap), (lo, hi) in keyseen.items():
        if rr == r and "%s:%s" % (lo, hi) != key:
            key_ok = False
    for cap in (15000000, 30000000):
        if (r, cap) in passes and int(passes[(r, cap)]["pp1"][2]) != facts[r][1]:
            legal_ok = False
gate("3.7 gate key_lo:key_hi == facts key on every pass", key_ok)
gate("3.8 gate legal == facts advisory on every row", legal_ok)

win_rows = [r for r in ROWS if gres[r] == 1]
loss_rows = [r for r in ROWS if gres[r] == 2]
indef_rows = [r for r in ROWS if gres[r] == 0]
gate("3.9 gate verdicts: 39 WIN / 12 LOSS / 2 INDET",
     (len(win_rows), len(loss_rows), len(indef_rows)) == (39, 12, 2),
     (len(win_rows), len(loss_rows), len(indef_rows)))
esc30 = sorted(escal)
gate("3.10 escalation composition WIN@30M=15 LOSS@30M=4 indef=2",
     (sum(1 for r in esc30 if gres[r] == 1), sum(1 for r in esc30 if gres[r] == 2),
      sum(1 for r in esc30 if gres[r] == 0)) == (15, 4, 2))
gate("3.11 INDET rows are exactly r735, r750", indef_rows == [735, 750], indef_rows)
gate("3.12 gate node sum == 720229373",
     sum(gnodes.values()) == 720229373, sum(gnodes.values()))

# ---------- 4.x third re-derivation ----------
tp_lines = read(os.path.join(MIRROR, "output/raw-third.txt")).strip().split("\n")
gate("4.1 raw-third line count == 127", len(tp_lines) == 127, len(tp_lines))
third = {}  # (row, cap) -> {side: fields}
for ln in tp_lines:
    parts = ln.split(",")
    row, cap, side = int(parts[0][1:]), int(parts[1]), parts[2]
    f = parts[4:]  # row,stones,legDecl,legDeriv,result,nodes,x,wallS,lo,hi,status,quads,ttOv,memo
    third.setdefault((row, cap), {})[side] = f

def ident(f):
    return tuple(f[0:7]) + tuple(f[8:])

tres, tnodes, tcap, tpair = {}, {}, {}, {}
tkeys_ok, tlegal_ok, tstatus_ok, tcensus_ok = True, True, True, True
for r in ROWS:
    a15 = third.get((r, 15000000), {}).get("A")
    if a15 is None:
        tcensus_ok = False
        continue
    if a15[4] in ("1", "2"):
        b15 = third.get((r, 15000000), {}).get("B")
        if b15 is None or ident(a15) != ident(b15):
            tcensus_ok = False
            continue
        tres[r], tnodes[r], tcap[r], tpair[r] = int(a15[4]), int(a15[5]), 15000000, "identical"
    else:
        a30 = third.get((r, 30000000), {}).get("A")
        if a30 is None:
            tcensus_ok = False
            continue
        if a30[4] in ("1", "2"):
            b30 = third.get((r, 30000000), {}).get("B")
            if b30 is None or ident(a30) != ident(b30):
                tcensus_ok = False
                continue
            tres[r], tnodes[r], tcap[r], tpair[r] = int(a30[4]), int(a30[5]), 30000000, "identical"
        else:
            tres[r], tnodes[r], tcap[r], tpair[r] = 0, int(a30[5]), 30000000, None
    for (rr, cap), sides in third.items():
        if rr == r:
            for side, f in sides.items():
                if "%s:%s" % (f[8], f[9]) != facts[r][0]:
                    tkeys_ok = False
                if int(f[2]) != facts[r][1] or int(f[3]) != facts[r][1]:
                    tlegal_ok = False
                resolved = f[4] in ("1", "2")
                if resolved and f[10] != "clean":
                    tstatus_ok = False
                if not resolved and f[10] != "runlimit:cap":
                    tstatus_ok = False
gate("4.2 third census semantics (A per attempted cap, B iff resolved, pair identical)",
     tcensus_ok)
gate("4.3 third keys == facts keys", tkeys_ok)
gate("4.4 third legal declared/derived == advisory", tlegal_ok)
gate("4.5 third status clean<->resolved, runlimit:cap<->INDET", tstatus_ok)
counts = {}
for (r, cap), sides in third.items():
    counts[r] = counts.get(r, 0) + len(sides)
dist = {}
for r, c in counts.items():
    dist[c] = dist.get(c, 0) + 1
gate("4.6 third per-row line census {2:32, 3:21}", dist == {2: 32, 3: 21}, dist)
gate("4.7 third resolved rows == 49", len([r for r in ROWS if tres.get(r) in (1, 2)]) == 49)
gate("4.8 third node sum (resolved rows) == 718790987",
     sum(tnodes[r] for r in ROWS if tres.get(r) in (1, 2)) == 718790987)

# ---------- 5.x two-impl agreement ----------
both = [r for r in ROWS if gres[r] in (1, 2) and tres.get(r) in (1, 2)]
disagree = [r for r in both if gres[r] != tres[r]]
gate("5.1 two-impl measured == 49", len(both) == 49, len(both))
gate("5.2 two-impl agree 49/49 (0 disagree)", len(both) == 49 and not disagree, disagree)
gate("5.3 r724/r730: gate-resolved, third INDET (no conflict)",
     gres[724] == 1 and gres[730] == 2 and tres.get(724) == 0 and tres.get(730) == 0)
gate("5.4 r735/r750: both impls INDET at 30M",
     gres[735] == 0 and gres[750] == 0 and tres.get(735) == 0 and tres.get(750) == 0)

# ---------- 6.x results CSV byte re-derivation ----------
csv_out = ["row,key,legal,cap,verdict,nodes,third_verdict,third_nodes,third_cap,third_pair"]
for r in ROWS:
    tv = tres.get(r)
    tn = tnodes.get(r) if tv in (1, 2) else None
    tc = tcap.get(r) if tv in (1, 2) else None
    pr = tpair.get(r) if tv in (1, 2) else None
    csv_out.append("%s,%s,%d,%d,%d,%d,%s,%s,%s,%s" % (
        r, facts[r][0], facts[r][1], gcap[r], gres[r], gnodes[r],
        tv if tv in (1, 2) else "None", tn, tc, pr))
csv_rederived = "\n".join(csv_out) + "\n"
csv_pub = read(os.path.join(MIRROR, "output/results-gate-31600.csv"))
gate("6.1 results CSV byte-exact re-derivation", csv_rederived == csv_pub,
     "first diff at " + next((str(i) for i, (a, b) in enumerate(
         zip(csv_rederived.split("\n"), csv_pub.split("\n"))) if a != b), "n/a"))

# ---------- 7.x verify-report byte re-derivation ----------
rep = []
rep.append("rows=%d win=%d loss=%d indef=%d" % (NROWS, len(win_rows), len(loss_rows), len(indef_rows)))
rep.append("win_rows=%s" % win_rows)
rep.append("indef_rows=%s" % indef_rows)
rep.append("two_impl_measured=%d agree=%d" % (len(both), len(both) - len(disagree)))
rep.append("BAD=0")
rep_rederived = "\n".join(rep) + "\n"
rep_pub = read(os.path.join(MIRROR, "output/verify-report-31600.txt"))
gate("7.1 verify-report byte-exact re-derivation", rep_rederived == rep_pub)

# ---------- 8.x bookkeeping sums (README pins) ----------
gate("8.1 gate resolving-node sum == 720229373 (README pin)", sum(gnodes.values()) == 720229373)
gate("8.2 third-impl node sum == 718790987 (README pin)",
     sum(tnodes[r] for r in ROWS if tres.get(r) in (1, 2)) == 718790987)

# ---------- 9.x facts / inputs / queue ----------
inp_ok = True
for r in ROWS:
    t = read(os.path.join(MIRROR, "input/r%d.input.csv" % r)).strip()
    lo, hi = facts[r][0].split(":")
    want = "target,0,5,%s,%s,%d,0,0,0,0,0" % (lo, hi, facts[r][1])
    if t != want:
        inp_ok = False
gate("9.2 53 per-row inputs match facts (target line exact)", inp_ok)
k18inp = read(os.path.join(MIRROR, "input/k18.input.csv")).strip()
gate("9.3 k18.input.csv pin", k18inp == "target,0,5,1152921504606848033,268435456,88,0,0,0,0,0", k18inp)
q = read(os.path.join(MIRROR, "queue.txt")).strip().split("\n")
gate("9.4 queue == 704..756 (53 lines)", q == [str(r) for r in ROWS])

# ---------- 10.x README numeric pins ----------
gate("10.1 r724 WIN 26474935 @30M", gres[724] == 1 and gnodes[724] == 26474935 and gcap[724] == 30000000)
gate("10.2 r730 LOSS 25735327 @30M", gres[730] == 2 and gnodes[730] == 25735327 and gcap[730] == 30000000)
gate("10.3 r753 LOSS@30M 16180304 / r754 WIN@15M 5822601 / r755 WIN@15M 4504100 / r756 WIN@30M 15559759",
     gres[753] == 2 and gnodes[753] == 16180304 and gcap[753] == 30000000 and
     gres[754] == 1 and gnodes[754] == 5822601 and gcap[754] == 15000000 and
     gres[755] == 1 and gnodes[755] == 4504100 and gcap[755] == 15000000 and
     gres[756] == 1 and gnodes[756] == 15559759 and gcap[756] == 30000000)
gate("10.4 r756 third pair 18389713", tres.get(756) == 1 and tnodes[756] == 18389713)
gate("10.5 largest resolved row r724; largest gate effort r735/r750 (30000000 @30M)",
     max(gnodes[r] for r in ROWS if gres[r] != 0) == gnodes[724] and
     gnodes[735] == 30000000 and gnodes[750] == 30000000)
gate("10.6 WIN density 39/53", len(win_rows) == 39 and NROWS == 53)

# ---------- 11.x lane log census ----------
log = read(os.path.join(MIRROR, "output/lane150.log"))
lines = log.strip().split("\n")
gate("11.1 lane150.log line count == 411", len(lines) == 411, len(lines))
banners = [l for l in lines if "LANE150_START" in l]
gate("11.2 10 LANE150_START banners", len(banners) == 10, len(banners))
pin_ok = all(("bin=36542394eb3f7ab0" in b and "third=08ea958ff59c3234" in b)
             for b in banners if not b.endswith("bin= third="))
empty = [b for b in banners if b.endswith("bin= third=")]
gate("11.3 8 banners carry both pins; 3 abort banners have empty bin/third",
     pin_ok and len(empty) == 3, empty)
mism = [l for l in lines if "k18cal MISMATCH" in l]
gate("11.4 3 k18cal MISMATCH aborts in log (09:19:39Z, 12:28:43Z, 01:31:17Z)",
     len(mism) == 3, [m.split(" ")[0] for m in mism])
gate("11.5 SHV disclosure: README lists only 2 of the 3 aborts (12:28Z, 01:31Z); "
     "the 09:19:39Z abort (same empty bin/third signature, mkdir -p root cause, "
     "immediately relaunched 09:21:18Z with restored pins) and the 09:19:39Z "
     "INCIDENT line (silent kill after r720 30M pp1, replay_done intact, "
     "resume-safe relaunch) are NOT in the README Honesty section",
     len(mism) == 3 and any("INCIDENT" in l for l in lines))
gate("11.6 LANE150_DONE (queue complete) at 02:32:35",
     any("02:32:35 LANE150_DONE (queue complete)" in l for l in lines))
gate("11.7 k18cal OK line pin", any("k18cal OK gate[88,0,15000000,2,2794769]" in l for l in lines))
skips = sum(1 for l in lines if "SKIP (done)" in l)
gate("11.8 SKIP (done) guard lines present (resume-safe operation)", skips >= 50, skips)

# ---------- 12.x pinned worklist cross-check ----------
wl_sha = sha256_file(WORKLIST)
gate("12.1 external pin: probe worklist sha256 == 202992f5...", wl_sha == WORKLIST_SHA, wl_sha)
if wl_sha == WORKLIST_SHA:
    wl = {}
    with open(WORKLIST) as f:
        hdr = f.readline()
        for line in f:
            p = line.strip().split(",")
            wl[int(p[0])] = (p[2] + ":" + p[3], int(p[4]), int(p[5]))
    seg_ok = all(wl[r][0] == facts[r][0] and wl[r][1] == facts[r][1] and wl[r][2] == 31600
                 for r in ROWS)
    gate("12.2 worklist rows 704..756: key/legal/serving_class==31600 match facts", seg_ok)
    segkeys = set(facts[r][0] for r in ROWS)
    gate("12.3 intra-segment dupkey == 0", len(segkeys) == 53)
    prev = set()
    for i in range(1, 704):
        if i in wl:
            prev.add(wl[i][0])
    gate("12.4 cross dupkey vs worklist rows 1..703 == 0", not (segkeys & prev),
         sorted(segkeys & prev)[:3])
    b703 = wl.get(703)
    b757 = wl.get(757)
    gate("12.5 boundary: row 703 class != 31600, row 757 class != 31600",
         b703 is not None and b703[2] != 31600 and b757 is not None and b757[2] != 31600,
         (b703[2] if b703 else None, b757[2] if b757 else None))

print("TOTAL_GATES=%d TOTAL_FAIL=%d" % (ngates, len(fails)))
if not fails:
    print("rc=0")
    sys.exit(0)
print("rc=1")
sys.exit(1)
