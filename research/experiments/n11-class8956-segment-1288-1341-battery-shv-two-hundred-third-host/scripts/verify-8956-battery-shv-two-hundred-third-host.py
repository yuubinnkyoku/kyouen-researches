#!/usr/bin/env python3
"""verify-8956-battery-shv-two-hundred-third-host.py -- offline, fail-closed
independent re-verification (203rd host) of the 198th kit (class-8956 segment 1288-1341
battery: 54 rows, 3 WIN / 51 LOSS / 0 INDET at 15M, two-impl agreement 54/54).

Layers:
  0.x  mirror intake (MANIFEST-sha256 pinned, 68/68 sha256 exact)
  1.x  k18 calibration transcripts
  2.x  gate raw transcripts (864 lines, 4/4 node-exact per row, key/legal)
  3.x  third raw transcripts (108 lines, A/B node-identical, two-impl)
  4.x  results CSV re-derivation (+ pinned WIN rows, bookkeeping sums)
  5.x  verify-report re-derivation (BAD=0)
  6.x  inputs / facts / queue consistency
  7.x  lane log structure (4 STARTs, 57 row-STARTs, 54+54 result lines,
       r1331 restoration line, DONE line)
  8.x  fresh-live layer: this host's independent re-measurement of the
       three WIN rows (r1292/r1321/r1332: gate 4 passes + third A/B each),
       the k18 calibration, and the r1331 pp1 restoration cross-check,
       node-exact against the kit transcripts (records ship as
       output/fresh-live-winrows-data.json with per-record sha256).

Usage: python3 verify-8956-battery-shv-two-hundred-third-host.py <mirror-198>
The mirror is the 198th kit fetched from live main (kit layout, 68 files).
The fresh-live JSON is located relative to this script
(../output/fresh-live-winrows-data.json).  Verdicts are NOT consumed; all
rows remain adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner only; nodes/wall_s are df-pn bookkeeping.
"""
import hashlib
import json
import os
import sys

MANIFEST_SHA256 = "3d553d3575dca918911c750ffbf4357d49108e34252d570adb8d06e18ecab7e2"
K18_GATE_FIELDS = "88,0,15000000,2,2794769"
K18_THIRD_PREFIX = "third,k18cal,5,88,88,2,3206199,1825665"
K18_INPUT = "target,0,5,1152921504606848033,268435456,88,0,0,0,0,0"
HOST_BIN_SHA256 = "36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb"
THIRD_IMPL_SHA256 = "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998"
ROWS = list(range(1288, 1342))
GATE_SUM = 304834840
THIRD_SUM = 352512952
WIN_ROWS = {1292: (4296620, 4902153), 1321: (9512876, 11198331), 1332: (8241616, 9555487)}
N_MANIFEST_ENTRIES = 68
LOG_STARTS = 4          # LANE8956_START lines
LOG_ROW_STARTS = 57     # "START rNNNN" lines (r1303/r1318/r1333 twice)
LOG_NODEEXACT = 54
LOG_THIRD = 54
LOG_SKIPS = 90
R1331_LINE = "13:58:54 r1331 15M 4/4 node-exact result=2 nodes=5651361"
DONE_LINE = "14:58:12 LANE8956_DONE (queue complete)"
K18CAL_OK_LINE = "11:16:47 k18cal OK gate[88,0,15000000,2,2794769] third-pair-prefix-ok"
VERIFY_REPORT_LAST = "BAD=0"

results = []
failed = 0


def gate(gid, cond, detail=""):
    global failed
    ok = bool(cond)
    if not ok:
        failed += 1
    results.append(f"gate {gid} {'PASS' if ok else 'FAIL'} {detail}")


def sha256_text(t):
    return hashlib.sha256(t.encode()).hexdigest()


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def main():
    if len(sys.argv) != 2:
        print("usage: verify-8956-battery-shv-two-hundred-third-host.py <mirror-198>")
        return 2
    mirror = sys.argv[1]
    man_path = os.path.join(mirror, "MANIFEST-sha256")
    if not os.path.isfile(man_path):
        print("gate 0.0 FAIL manifest not found")
        return 1

    # ---- 0.x mirror intake ----
    gate("0.1", sha256_file(man_path) == MANIFEST_SHA256, "manifest sha256 pinned")
    entries = []
    with open(man_path) as f:
        for line in f:
            line = line.strip()
            if line:
                h, p = line.split(None, 1)
                p = p.strip()
                entries.append((h, p))
    gate("0.2", len(entries) == N_MANIFEST_ENTRIES, f"manifest entries {len(entries)}=={N_MANIFEST_ENTRIES}")
    bad = [p for h, p in entries if not os.path.isfile(os.path.join(mirror, p)) or sha256_file(os.path.join(mirror, p)) != h]
    gate("0.3", not bad, f"68/68 sha256 exact (bad={bad[:3]})")

    rd = lambda p: open(os.path.join(mirror, p)).read()

    # ---- 1.x k18 calibration ----
    k18cal = rd("output/raw-k18cal.txt").splitlines()
    gate("1.1", len(k18cal) == 9, f"k18cal lines {len(k18cal)}==9")
    gate("1.2", k18cal[0].startswith("k18cal,15000000,pp1,# exact replay: order=0") and k18cal[4].startswith("k18cal,15000000,pp2,# exact replay: order=0") and k18cal[8].startswith("k18cal,15000000,third,third,k18cal,"), "k18cal structure")
    repl = {}
    for i, pp in ((2, 1), (6, 2)):
        fields = k18cal[i].split(f"k18cal,15000000,pp{pp},", 1)[1].split(",")
        gate(f"1.3.pp{pp}", len(fields) == 11 and ",".join(fields[3:8]) == K18_GATE_FIELDS, f"pp{pp} replay fields 4-8")
        repl[pp] = fields
    gate("1.4", repl[1][3:8] == repl[2][3:8], "k18cal pp1==pp2 node-exact")
    k18_third = k18cal[8].split("k18cal,15000000,third,", 1)[1].split(",")
    gate("1.5", ",".join(k18_third[:8]) == K18_THIRD_PREFIX, "k18cal third prefix")
    gate("1.6", k18_third[9] == "1152921504606848033" and k18_third[10] == "268435456" and k18_third[11] == "clean", "k18cal third key/clean")
    gate("1.7", rd("input/k18.input.csv").strip() == K18_INPUT, "k18 input pin")

    # ---- inputs (needed by later gates) ----
    inputs = {}
    for r in ROWS:
        t = rd(f"input/r{r}.input.csv").strip()
        f = t.split(",")
        inputs[r] = (f[3], f[4], f[5])
        gate(f"6.1.r{r}", len(f) == 11 and f[0] == "target" and f[1] == "0" and f[2] == "5" and f[6:] == ["0"] * 5, f"r{r} input shape")

    # ---- 2.x gate transcripts ----
    gp = rd("output/raw-gate-passes.txt").splitlines()
    gate("2.1", len(gp) == 864, f"gate lines {len(gp)}==864")
    gate_verdict, gate_nodes = {}, {}
    struct_ok, exact_ok, keylegal_ok, budget_ok = True, True, True, True
    idx = 0
    for r in ROWS:
        pass_fields = []
        for p in range(1, 5):
            block = gp[idx:idx + 4]
            idx += 4
            if not (len(block) == 4 and block[0].startswith(f"r{r},15000000,pp{p},# exact replay: order=0")
                    and block[1] == f"r{r},15000000,pp{p},# exact replay: id,stones,legal,is_or,budget,result,nodes,wall_s,key_lo,key_hi"
                    and block[2].startswith(f"r{r},15000000,pp{p},replay,")
                    and block[3].startswith(f"r{r},15000000,pp{p},# replay_done rows=1 wall_s=")):
                struct_ok = False
                continue
            fields = block[2].split(f"r{r},15000000,pp{p},", 1)[1].split(",")
            if len(fields) != 11:
                struct_ok = False
                continue
            pass_fields.append(fields)
            lo, hi, legal = inputs[r]
            if fields[9] != lo or fields[10] != hi or fields[3] != legal:
                keylegal_ok = False
            if fields[5] != "15000000":
                budget_ok = False
        if len(pass_fields) == 4:
            first = pass_fields[0][3:8]
            if not all(pf[3:8] == first for pf in pass_fields):
                exact_ok = False
            else:
                gate_verdict[r] = first[3]
                gate_nodes[r] = first[4]
        else:
            struct_ok = False
    gate("2.2", struct_ok, "54x4x4 tagged block structure")
    gate("2.3", exact_ok, "4/4 node-exact per row (replay fields 4-8)")
    gate("2.4", keylegal_ok, "key/legal agreement vs inputs 54/54")
    gate("2.5", budget_ok and set(gate_verdict.values()) <= {"1", "2"}, "all caps 15M, all resolved (no INDET, no 30M)")
    for r in ROWS:  # fail-closed defaults for rows whose gate blocks failed to parse
        gate_verdict.setdefault(r, "?")
        gate_nodes.setdefault(r, "?")

    # ---- 3.x third transcripts ----
    tp = rd("output/raw-third.txt").splitlines()
    gate("3.1", len(tp) == 108, f"third lines {len(tp)}==108")
    third_verdict, third_nodes = {}, {}
    mirror_third = {}
    pair_ok, agree_ok, key_ok = True, True, True
    for i, r in enumerate(ROWS):
        la, lb = tp[2 * i], tp[2 * i + 1]
        if not (la.startswith(f"r{r},15000000,A,third,") and lb.startswith(f"r{r},15000000,B,third,")):
            pair_ok = False
            continue
        fa = la.split(f"r{r},15000000,A,", 1)[1].split(",")
        fb = lb.split(f"r{r},15000000,B,", 1)[1].split(",")
        if len(fa) < 13 or len(fb) < 13:
            pair_ok = False
            continue
        if fa[:8] + fa[9:] != fb[:8] + fb[9:]:
            pair_ok = False
            continue
        if fa[11] != "clean":
            pair_ok = False
            continue
        lo, hi, legal = inputs[r]
        if fa[9] != lo or fa[10] != hi or fa[3] != legal:
            key_ok = False
        third_verdict[r] = fa[5]
        third_nodes[r] = fa[6]
        mirror_third[r] = fa
        if fa[5] != gate_verdict.get(r):
            agree_ok = False
    gate("3.2", pair_ok, "A/B node-identical (fields 1-8,10-), clean, 54/54")
    gate("3.3", key_ok, "third key/legal agreement 54/54")
    gate("3.4", agree_ok, "two-implementation agreement 54/54")
    for r in ROWS:  # fail-closed defaults for rows whose third blocks failed to parse
        third_verdict.setdefault(r, "?")
        third_nodes.setdefault(r, "?")
        mirror_third.setdefault(r, [])

    # ---- 4.x results CSV ----
    csv = rd("output/results-gate-8956.csv").splitlines()
    gate("4.1", csv[0] == "row,key,legal,cap,verdict,nodes,third_verdict,third_nodes,third_cap,third_pair" and len(csv) == 55, "csv header+55 rows")
    csv_ok = True
    for i, r in enumerate(ROWS):
        f = csv[i + 1].split(",")
        lo, hi, legal = inputs[r]
        exp = [str(r), f"{lo}:{hi}", legal, "15000000", gate_verdict[r], gate_nodes[r], third_verdict[r], third_nodes[r], "15000000", "identical"]
        if f != exp:
            csv_ok = False
    gate("4.2", csv_ok, "csv re-derivation 54/54")
    try:
        gsum = sum(int(gate_nodes[r]) for r in ROWS)
        tsum = sum(int(third_nodes[r]) for r in ROWS)
    except (TypeError, ValueError):
        gsum, tsum = -1, -1
    gate("4.3", gsum == GATE_SUM and tsum == THIRD_SUM, f"sums gate {gsum}=={GATE_SUM} third {tsum}=={THIRD_SUM}")
    wins = sorted(r for r in ROWS if gate_verdict[r] == "1")
    try:
        win_ok = wins == sorted(WIN_ROWS) and all((int(gate_nodes[r]), int(third_nodes[r])) == WIN_ROWS[r] for r in WIN_ROWS)
    except (TypeError, ValueError):
        win_ok = False
    gate("4.4", win_ok, f"WIN rows {wins} with pinned node counts")

    # ---- 5.x verify report ----
    rep = rd("output/verify-report-8956.txt").splitlines()
    exp_rep = [
        "rows_total=54 measured=54 pending=0",
        f"win={len(wins)} loss={54 - len(wins)} indef=0",
        "win_rows=[" + ", ".join(str(r) for r in wins) + "]",
        "indef_rows=[]",
        "pending_rows=[]",
        f"two_impl_measured=54 agree={54 if agree_ok else 0}",
        "dupkey cross-check: intra 0; cross vs rows 1..1287 = 0 (string-compared, machine-checked at prep 2026-12-07 and re-checkable via the awk one-liner in the lane README)",
        "BAD=0",
    ]
    gate("5.1", rep == exp_rep, "verify-report exact re-derivation (BAD=0)")

    # ---- 6.x facts / queue ----
    facts = rd("input/rows1288-1341-facts.txt").splitlines()
    facts_ok = len(facts) == 54
    for i, r in enumerate(ROWS):
        f = facts[i].split(",")
        lo, hi, legal = inputs[r]
        if f != [str(r), f"{lo}:{hi}", legal]:
            facts_ok = False
    gate("6.2", facts_ok, "facts vs inputs 54/54")
    queue = rd("queue.txt").splitlines()
    gate("6.3", queue == [str(r) for r in ROWS], "queue 1288..1341")

    # ---- 7.x lane log ----
    log = rd("output/lane8956.log").splitlines()
    starts = [l for l in log if "LANE8956_START" in l]
    gate("7.1", len(starts) == LOG_STARTS and all(("bin=36542394eb3f7ab0" in l and "third=08ea958ff59c3234" in l and "deadline=" in l) for l in starts), f"{LOG_STARTS} START lines with pins")
    gate("7.2", any(l == K18CAL_OK_LINE for l in log), "k18cal OK line")
    row_starts = [l for l in log if " START r" in l]
    rs_ok = len(row_starts) == LOG_ROW_STARTS
    for l in row_starts:
        parts = l.split(" START r")
        r = int(parts[1].split(" ")[0])
        lo, hi, legal = inputs[r]
        if f"key={lo}:{hi} legal={legal}" not in l:
            rs_ok = False
    gate("7.3", rs_ok, f"{LOG_ROW_STARTS} row-START lines, key/legal agree 54 rows")
    ne = [l for l in log if " 15M 4/4 node-exact result=" in l]
    ne_ok = len(ne) == LOG_NODEEXACT
    for l in ne:
        f = l.split(" r", 1)[1].split(" ", 1)
        r = int(f[0])
        if f"result={gate_verdict[r]} nodes={gate_nodes[r]}" not in l:
            ne_ok = False
    gate("7.4", ne_ok, f"{LOG_NODEEXACT} node-exact lines agree with transcripts")
    th = [l for l in log if "third pair node-identical cap=15000000 result=" in l]
    th_ok = len(th) == LOG_THIRD
    for l in th:
        r = int(l.split(" r", 1)[1].split(" ", 1)[0])
        if f"result={third_verdict[r]} nodes={third_nodes[r]}" not in l:
            th_ok = False
    gate("7.5", th_ok, f"{LOG_THIRD} third lines agree with transcripts")
    gate("7.6", len([l for l in log if "SKIP (done)" in l]) == LOG_SKIPS, f"{LOG_SKIPS} SKIP lines")
    gate("7.7", any(l == R1331_LINE for l in log), "r1331 restoration log line")
    gate("7.8", any(l == DONE_LINE for l in log), "DONE line")

    # ---- 8.x fresh-live layer ----
    json_path = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "output", "fresh-live-winrows-data.json"))
    if not os.path.isfile(json_path):
        gate("8.0", False, f"fresh-live json missing: {json_path}")
    else:
        fl = json.load(open(json_path))
        gate("8.1", fl.get("pins", {}).get("host_bin_sha256") == HOST_BIN_SHA256 and fl.get("pins", {}).get("third_impl_sha256") == THIRD_IMPL_SHA256, "fresh-live binary/third pins")

        def rec_ok(rec):
            return isinstance(rec, dict) and isinstance(rec.get("text"), str) and rec.get("sha256") == sha256_text(rec["text"])

        def rec_text(rec):
            return rec["text"]

        def gate_block(text):
            for l in text.splitlines():
                if l.startswith("replay,"):
                    return l.split(",")
            return None

        def third_fields(text):
            for l in text.splitlines():
                if l.startswith("third,"):
                    return l.split(",")
            return None

        # 8.2 k18cal
        k = fl.get("k18cal", {})
        ok_82 = all(rec_ok(k.get(x)) for x in ("pp1", "pp2", "third"))
        if ok_82:
            f1 = gate_block(rec_text(k["pp1"]))
            f2 = gate_block(rec_text(k["pp2"]))
            tfl = third_fields(rec_text(k["third"]))
            ok_82 = (f1 is not None and f2 is not None and tfl is not None
                     and f1[3:8] == f2[3:8] == K18_GATE_FIELDS.split(",")
                     and f1[3:8] == repl[1][3:8]
                     and tfl is not None and tfl[:8] + tfl[9:] == k18_third[:8] + k18_third[9:])
        gate("8.2", ok_82, "fresh-live k18cal node-exact vs kit transcripts")

        # 8.3 WIN rows
        ok_83 = True
        for r in (1292, 1321, 1332):
            rec = fl.get("rows", {}).get(str(r), {})
            if not all(rec_ok(rec.get(x)) for x in ("pp1", "pp2", "pp3", "pp4", "third_A", "third_B")):
                ok_83 = False
                continue
            pfs = [gate_block(rec_text(rec[f"pp{i}"])) for i in (1, 2, 3, 4)]
            if any(p is None for p in pfs) or not all(p[3:8] == pfs[0][3:8] for p in pfs):
                ok_83 = False
                continue
            lo, hi, legal = inputs[r]
            if pfs[0][9:11] != [lo, hi] or pfs[0][3] != legal or pfs[0][5] != "15000000":
                ok_83 = False
                continue
            if pfs[0][6] != gate_verdict[r] or pfs[0][7] != gate_nodes[r]:
                ok_83 = False
                continue
            ta = third_fields(rec_text(rec["third_A"]))
            tb = third_fields(rec_text(rec["third_B"]))
            if ta is None or tb is None or ta[:8] + ta[9:] != tb[:8] + tb[9:]:
                ok_83 = False
                continue
            mt = mirror_third[r]
            if ta[:8] + ta[9:] != mt[:8] + mt[9:]:
                ok_83 = False
        gate("8.3", ok_83, "fresh-live WIN rows 1292/1321/1332 node-exact vs kit transcripts")

        # 8.4 r1331 pp1 restoration cross-check
        rec = fl.get("r1331_pp1", {})
        ok_84 = rec_ok(rec)
        if ok_84:
            pf = gate_block(rec_text(rec))
            lo, hi, legal = inputs[1331]
            ok_84 = (pf is not None and pf[3:8] == ["97", "0", "15000000", "2", "5651361"]
                     and pf[9:11] == [lo, hi])
        gate("8.4", ok_84, "fresh-live r1331 pp1 node-exact (restoration cross-check)")

    print("\n".join(results))
    print(f"rc={'0' if failed == 0 else '1'} failed={failed}")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())

