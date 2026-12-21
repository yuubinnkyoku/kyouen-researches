#!/usr/bin/env python3
"""In-flight preverify of the class-14161 lane (rows 5738-5795, 58 rows).

Read-only LIVE snapshot taken ~23:15Z 2026-12-08 by the ~22:49Z long-term-lane
session, which reclaimed and relaunched this lane (2nd reclaim, claim
46b7c60b 22:55:59Z; drivers relaunched 22:56Z and again 23:09/23:12Z after
two hosting-env resets). From-scratch parser adapted from the published
14171 preverify (ad398fa2 kit); no code shared with the lane's own
assembler. Re-derives every completed row's verdict from the primary
per-pass transcripts read directly from the knowledge mount (no bulk
copy); discloses in-flight/pending rows as such.

Live-snapshot race guard: the driver is writing while this runs. Any
file that vanishes or is unreadable mid-run is disclosed as a race and
excluded (not a verdict claim); PREVERIFY_BAD counts only substantive
derivation failures.

Exit code 0 iff PREVERIFY_BAD == 0.
"""
import hashlib
import os
import re
import sys
from collections import defaultdict

MOUNT = "/home/user/knowledge/kyouen-research"
LANE = f"{MOUNT}/_n11-220th-class14161-lane/output"
INPUT = f"{MOUNT}/_n11-220th-class14161-lane/input"
WORKLIST = f"{INPUT}/probe-worklist.csv"
ROWS = list(range(5738, 5796))
CAP15, CAP30 = 15000000, 30000000

fails = []
races = []


def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + " " + detail)
    if not cond:
        fails.append(name)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def read_or_race(path):
    """Read a file; on transient mount/driver race, record and return None."""
    try:
        with open(path) as f:
            return f.read()
    except (FileNotFoundError, OSError) as e:
        races.append((path, type(e).__name__))
        return None


# ------------------------------------------------------------- P1 pins
check("P1.bin-pin",
      sha256_file(f"{MOUNT}/_n11-220th-class14161-lane/bin/host_bin")
      == "36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb",
      "36542394... fleet")
check("P1.third-pin",
      sha256_file(f"{MOUNT}/_n11-220th-class14161-lane/third/third_impl.js")
      == "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998",
      "08ea958f... fleet")
check("P1.worklist-pin", sha256_file(WORKLIST) ==
      "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa",
      "202992f5... fleet")
check("P1.k18-pin", sha256_file(f"{INPUT}/k18.input.csv") ==
      "40a6aa78aa4eb7696b06347057d89e6baea2181a60cc0391759234b88ffb2629",
      "40a6aa78... fleet")

# ------------------------------------------------- P2 facts vs worklist
facts = {}
ff = [f for f in os.listdir(INPUT) if "facts" in f]
for fn in ff:
    for line in open(f"{INPUT}/{fn}"):
        if line.strip():
            row, key, legal = line.split(",")
            facts[int(row)] = (key, int(legal))
check("P2.facts-rows", sorted(facts) == ROWS, f"{len(facts)} rows 5738..5795")

wl = {}
with open(WORKLIST) as f:
    next(f)
    for line in f:
        p = line.rstrip("\n").split(",")
        if len(p) >= 6 and p[0]:
            wl[int(p[0])] = (p[2] + ":" + p[3], int(p[4]), int(p[5]))
bad = [r for r in ROWS if wl[r][0] != facts[r][0] or wl[r][1] != facts[r][1]
       or wl[r][2] != 14161]
check("P2.facts-vs-worklist", not bad, "58/58 key+legal+serving_class match"
      + (f" bad={bad[:3]}" if bad else ""))

inp_bad = []
for r in ROWS:
    parts = (read_or_race(f"{INPUT}/r{r}.input.csv") or "").strip().split(",")
    if len(parts) < 6 or f"{parts[3]}:{parts[4]}" != facts[r][0] \
            or int(parts[5]) != facts[r][1]:
        inp_bad.append(r)
check("P2.input-csv-vs-facts", not inp_bad, "58/58 field-exact"
      + (f" bad={inp_bad[:3]}" if inp_bad else ""))

# ------------------------------------------------- P3 gate re-derivation
gate = {}
inflight = []
gate_bad = []
for r in ROWS:
    caps = [CAP15]
    if os.path.exists(f"{LANE}/r{r}.{CAP30}.pp1.out"):
        caps.append(CAP30)
    ps = {}
    complete = True
    for cap in caps:
        recs = []
        for pp in range(1, 5):
            fn = f"{LANE}/r{r}.{cap}.pp{pp}.out"
            if not os.path.exists(fn):
                complete = False
                continue
            content = read_or_race(fn)
            if content is None:
                complete = False
                continue
            if "# replay_done" not in content:
                # pass still being written by the live driver (the lane
                # script itself uses the replay_done marker as completion)
                races.append((fn, "pass-in-progress"))
                complete = False
                break
            m = re.search(r"^replay,(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),(\d+)$",
                          content, re.M)
            if not m:
                gate_bad.append((r, f"no replay line pp{pp}"))
                continue
            recs.append({
                "id": int(m.group(1)), "stones": int(m.group(2)),
                "legal": int(m.group(3)), "is_or": int(m.group(4)),
                "budget": int(m.group(5)), "result": int(m.group(6)),
                "nodes": int(m.group(7)), "key_lo": m.group(9),
                "key_hi": m.group(10)})
        ps[cap] = recs
    if not ps[CAP15] or len(ps[CAP15]) < 4:
        if any(ps.values()):
            inflight.append(r)
        continue
    if not complete and not ps.get(CAP30):
        inflight.append(r)
        continue
    t15 = {(p["result"], p["nodes"], p["legal"], p["budget"],
            p["key_lo"], p["key_hi"]) for p in ps[CAP15]}
    if len(t15) != 1:
        gate_bad.append((r, "15M passes not node-exact"))
        continue
    t = t15.pop()
    if t[0] == 0:
        recs30 = ps.get(CAP30, [])
        if len(recs30) < 4:
            inflight.append(r)
            continue
        t30 = {(p["result"], p["nodes"]) for p in recs30}
        if len(t30) != 1 or list(t30)[0][0] == 0:
            gate_bad.append((r, "30M not node-exact/decisive"))
            continue
        gate[r] = (CAP30, list(t30)[0][0], list(t30)[0][1])
    else:
        gate[r] = (CAP15, t[0], t[1])
    if f"{ps[CAP15][0]['key_lo']}:{ps[CAP15][0]['key_hi']}" != facts[r][0] \
            or ps[CAP15][0]["legal"] != facts[r][1]:
        gate_bad.append((r, "gate key/legal vs facts"))

check("P3.gate-node-exact", not gate_bad,
      f"{len(gate)} rows re-derived, {len(inflight)} in-flight/partial"
      + (f" bad={gate_bad[:4]}" if gate_bad else ""))

# ------------------------------------------------- P4 third re-derivation
third = {}
third_indet = {}
third_pending = []
third_bad = []
lane_files = os.listdir(LANE)
for r in gate:
    fns = sorted(f for f in lane_files
                 if re.match(rf"r{r}\.third\.[AB]\.\d+$", f))
    entries = []
    empty_attempts = set()
    for fn in fns:
        m = re.match(r"r(\d+)\.third\.([AB])\.(\d+)$", fn)
        content = (read_or_race(f"{LANE}/{fn}") or "").strip()
        if not content:
            empty_attempts.add((m.group(2), int(m.group(3))))
            continue
        f2 = content.split(",")
        entries.append({
            "cap": int(m.group(3)), "side": m.group(2),
            "result": int(f2[5]), "nodes": int(f2[6]), "second": int(f2[7]),
            "key": f"{f2[9]}:{f2[10]}", "marker": f2[11]})
    clean = [e for e in entries if e["marker"] == "clean"]
    run = [e for e in entries if e["marker"].startswith("runlimit")]
    a = [e for e in clean if e["side"] == "A"]
    b = [e for e in clean if e["side"] == "B"]
    # live-snapshot: gate done but third pair not yet complete -> disclosed
    if (len(a) != 1 or len(b) != 1) and \
            not os.path.exists(f"{LANE}/r{r}.third.done"):
        third_pending.append(r)
        continue
    # third-INDET pattern (r1564/r2746 precedent)
    if not clean and run and all(e["side"] == "A" for e in run) \
            and all(e["result"] == 0 and e["nodes"] == e["cap"] + 1
                    for e in run):
        td = read_or_race(f"{LANE}/r{r}.third.done")
        if td:
            tds = td.split()
            if len(tds) == 4 and tds[3] == "indef" and int(tds[0]) == 0:
                third_indet[r] = sorted(e["cap"] for e in run)
                continue
    if len(a) != 1 or len(b) != 1:
        third_bad.append((r, f"A={len(a)} B={len(b)}"))
        continue
    ea, eb = a[0], b[0]
    if (ea["cap"], ea["result"], ea["nodes"], ea["second"]) != \
            (eb["cap"], eb["result"], eb["nodes"], eb["second"]):
        third_bad.append((r, "A/B not node-identical"))
        continue
    if ea["result"] != gate[r][1]:
        third_bad.append((r, f"third {ea['result']} != gate {gate[r][1]}"))
        continue
    if ea["cap"] != gate[r][0] and not (
            any(e["cap"] == gate[r][0] for e in run)
            or ("A", gate[r][0]) in empty_attempts):
        third_bad.append((r, f"cap {ea['cap']} != gate {gate[r][0]} no "
                            f"runlimit/empty attempt at gate cap"))
        continue
    if ea["key"] != facts[r][0]:
        third_bad.append((r, "third key vs facts"))
        continue
    for e in run:
        if not (e["result"] == 0 and e["nodes"] == e["cap"] + 1
                and e["side"] == "A" and e["cap"] < max(ea["cap"], gate[r][0])):
            third_bad.append((r, f"unexpected runlimit {e}"))
    third[r] = (ea["cap"], ea["result"], ea["nodes"])

check("P4.third-pairs", not third_bad,
      f"{len(third)}/{len(gate)} A/B node-identical @resolving cap, "
      f"{len(third_indet)} third-INDET, {len(third_pending)} third-pending "
      f"(in flight, disclosed)"
      + (f" bad={third_bad[:4]}" if third_bad else ""))

# ------------------------------------------------- P5 done markers
dm_bad = []
for r in gate:
    if r in third:
        d = (read_or_race(f"{LANE}/r{r}.done") or "").split()
        td = (read_or_race(f"{LANE}/r{r}.third.done") or "").split()
        if (int(d[0]), int(d[1]), int(d[2])) != \
                (gate[r][1], gate[r][2], gate[r][0]):
            dm_bad.append((r, "gate done", d))
        if (int(td[0]), int(td[1]), int(td[2])) != \
                (third[r][1], third[r][2], third[r][0]) \
                or td[3] != "pair-identical":
            dm_bad.append((r, "third done", td))
    elif r in third_indet:
        d = (read_or_race(f"{LANE}/r{r}.done") or "").split()
        td = (read_or_race(f"{LANE}/r{r}.third.done") or "").split()
        if (int(d[0]), int(d[1]), int(d[2])) != \
                (gate[r][1], gate[r][2], gate[r][0]):
            dm_bad.append((r, "gate done", d))
        if td[3] != "indef" or int(td[0]) != 0:
            dm_bad.append((r, "third done indef marker", td))
check("P5.done-markers", not dm_bad,
      f"{len([r for r in gate if r in third])} rows consistent + "
      f"{len(third_indet)} third-INDET markers"
      + (f" bad={dm_bad[:4]}" if dm_bad else ""))

# ------------------------------------------------- P6 k18cal
kfiles = [f for f in lane_files if f.startswith("k18cal")]
kg = [f for f in kfiles if re.match(r"k18cal\.pp[12]\.out$", f)]
kg_ok = all(
    re.search(r"^replay,0,5,88,0,15000000,2,2794769,", read_or_race(f"{LANE}/{f}") or "", re.M)
    for f in kg)
kt_ok = False
for f in kfiles:
    c = read_or_race(f"{LANE}/{f}") or ""
    if re.search(r"third,k18cal,5,88,88,2,3206199,1825665,", c):
        kt_ok = True
check("P6.k18cal", len(kg) == 2 and kg_ok and kt_ok,
      f"gate 88,0,15000000,2,2794769 x2 + third 2 @3,206,199/1,825,665 "
      f"(files={sorted(kfiles)})")

# ------------------------------------------------- P7 dupkey
seg_keys = {facts[r][0] for r in ROWS}
intra = len(facts) - len(seg_keys)
back = defaultdict(list)
for q in range(1, 5738):
    if wl[q][0] in seg_keys:
        for r in ROWS:
            if wl[r][0] == wl[q][0]:
                back[r].append((q, wl[q][2]))
fwd = defaultdict(list)
for q in range(5796, max(wl) + 1):
    if q in wl and wl[q][0] in seg_keys:
        for r in ROWS:
            if wl[r][0] == wl[q][0]:
                fwd[r].append((q, wl[q][2]))
check("P7.dupkey-intra", intra == 0, f"{intra} intra")
expected_back = {5755: [(1272, 12857)], 5772: [(583, 13758)],
                 5779: [(636, 14103)], 5793: [(2771, 14171)]}
check("P7.dupkey-cross-backward",
      {r: sorted(v) for r, v in back.items()} == expected_back,
      f"vs rows 1..5737: {dict(back)}")
expected_fwd = {5786: [(5902, 14168)], 5791: [(5844, 14165)],
                 5794: [(5960, 14170)]}
check("P7.dupkey-forward",
      {r: sorted(v) for r, v in fwd.items()} == expected_fwd,
      f"forward partners={dict(fwd)}")

# P7b: dupkey anchor verification against partner raws (mount lanes,
# sources documented; partner values read from the pinned lane outputs)
# r1272 raws: _n11-164th-class12857-lane (193rd kit publisher lane)
r1272 = (read_or_race(f"{MOUNT}/_n11-164th-class12857-lane/output/r1272.done") or "").split()
r1272t = (read_or_race(f"{MOUNT}/_n11-164th-class12857-lane/output/r1272.third.done") or "").split()
check("P7b.anchor-r5755-eq-r1272",
      5755 in gate and 5755 in third
      and (gate[5755][1], gate[5755][2]) == (int(r1272[0]), int(r1272[1]))
      and (third[5755][1], third[5755][2]) == (int(r1272t[0]), int(r1272t[1])),
      f"gate {gate.get(5755)} vs r1272 {r1272[0]}@{r1272[1]}, "
      f"third {third.get(5755)} vs r1272 {r1272t[0]}@{r1272t[1]} "
      f"(node-exact; dup group CLOSED)")
# r583 raws: _n11-143rd-gate-lane (gate-only lane, no third)
r583 = (read_or_race(f"{MOUNT}/_n11-143rd-gate-lane/output/r583.done") or "").split()
check("P7b.anchor-r5772-eq-r583",
      5772 in gate and (gate[5772][1], gate[5772][2]) ==
      (int(r583[0]), int(r583[1])),
      f"gate {gate.get(5772)} vs r583 {r583[0]}@{r583[1]} (node-exact; "
      f"r5772 adds this key's first third measurement {third.get(5772)}; "
      f"dup group CLOSED on the gate side)")
# r636 raws: _n11-143rd-gate-lane (gate-only; r5779 NOW MEASURED here ->
# upgraded from obligation to full anchor check this snapshot; the lane
# satisfied the published obligation exactly: WIN(1) @7,307,912 node-exact)
r636 = (read_or_race(f"{MOUNT}/_n11-143rd-gate-lane/output/r636.done") or "").split()
check("P7b.anchor-r5779-eq-r636",
      r636[0] == "1" and r636[1] == "7307912" and r636[2] == "15000000"
      and 5779 in gate and (gate[5779][1], gate[5779][2]) ==
      (int(r636[0]), int(r636[1])),
      f"gate {gate.get(5779)} vs r636 {r636[0]}@{r636[1]} (node-exact; "
      f"r5779 adds this key's first third measurement {third.get(5779)}; "
      f"dup group [5779,638-class-14103 anchor r636] CLOSED, re-derived)")
print("INFO dup_obligation-r5793-eq-r2771: BOTH sides pending (14171 lane "
      "running); whichever measures first sets the node pin for the other.")

# ------------------------------------------------- P8 aggregate + log
wins = sorted(r for r in gate if gate[r][1] == 1)
losses = sorted(r for r in gate if gate[r][1] == 2)
indefs = sorted(r for r in gate if gate[r][1] == 0)
two_impl = len(third)
print(f"INFO aggregate measured={len(gate)} win={len(wins)} "
      f"loss={len(losses)} indef={len(indefs)} two_impl={two_impl}")
print(f"INFO win_rows={wins}")
print(f"INFO loss_rows={losses}")
print(f"INFO indef_rows={indefs}")
print(f"INFO third_indet_rows={sorted(third_indet)}")
print(f"INFO third_pending_rows={sorted(third_pending)} (gate done, third "
      f"in flight at snapshot, disclosed)")
print(f"INFO inflight_rows={sorted(set(inflight))}")
print(f"INFO pending_rows={sorted(set(ROWS) - set(gate) - set(inflight))}")
asym = sorted(r for r in third if third[r][0] != gate[r][0])
print(f"INFO cap_asymmetry_rows={asym} (verdict-only cross-cap comparison "
      f"per the ledger-v2 pair rule)")
print("INFO forward_unmeasured_partners: r5786=r5902 (14168 lane, "
      "running), r5791=r5844 (14165 lane, running), r5794=r5960 (14170 "
      "lane, running); backward r5793=r2771 (14171 lane, running). "
      "Whichever side measures first sets the node pin.")
if races:
    print(f"INFO snapshot_races={races[:6]} (disclosed, excluded)")

logf = [f for f in lane_files if f.startswith("lane14161") and f.endswith(".log")]
if logf:
    log = (read_or_race(f"{LANE}/{logf[0]}") or "").splitlines()
    gens = [l for l in log if "LANE14161_START" in l]
    skips = [l for l in log if "SKIP" in l]
    check("P8.lane-log", True,
          f"{len(gens)} generations, {len(skips)} SKIP, "
          f"last: {log[-1][:60] if log else '(empty)'}")

errs = [f for f in lane_files if f.endswith(".err")
        and os.path.getsize(f"{LANE}/{f}") > 0]
check("P8.err-files", not errs,
      f"{sum(1 for f in lane_files if f.endswith('.err'))} .err files"
      + (f", NONZERO: {errs[:3]}" if errs else ", all 0 bytes"))

print()
print(f"PREVERIFY_BAD={len(fails)}")
print("Epistemic state: 11x11 empty board UNKNOWN; all closure classes "
      "(incl. 14161) UNKNOWN; verdicts NOT consumed; rows adoption-pending "
      "scratch; WIN/LOSS adjudication chain-owner only; in-flight rows "
      "disclosed, not verdict-claimed.")
sys.exit(1 if fails else 0)
