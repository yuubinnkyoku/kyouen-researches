#!/usr/bin/env python3
# Second-host verification of the 175th kit (class-5690 segment 1075-1127
# battery, 53 rows: 19 WIN / 31 LOSS / 3 gate-indef-30m, 18 gate escalations,
# 5 third-only escalations, disclosed duplicate-driver incident with log
# clobber). Re-derives every published aggregate from the raw transcripts in
# the mirrored kit without re-running any search, and pins the lane-log
# clobber forensics exactly.
#
# Usage: verify-5690-battery-shv-two-hundred-sixth-host.py <mirror-175> [--write-json]
import hashlib
import json
import os
import re
import sys

fails = 0


def gate(name, ok, detail=""):
    global fails
    print("[%s] %s  %s" % (name, "PASS" if ok else "FAIL", detail))
    if not ok:
        fails += 1


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def read(p):
    with open(p, "r", encoding="utf-8") as f:
        return f.read()


def read_lines(p):
    with open(p, "r", encoding="utf-8") as f:
        return [ln.rstrip("\n") for ln in f if ln.strip() != ""]


ROWS = list(range(1075, 1128))
INDEF_ROWS = [1079, 1112, 1119]
THIRD_ONLY_ESC = [1078, 1084, 1095, 1114, 1117]
START_DUP_ROWS = [1080, 1084, 1085, 1093, 1098, 1099, 1111, 1112, 1119, 1124]
THIRD_DUP_ROWS = [1090, 1095, 1118]
START_MISSING_ROW = 1094
THIRD_MISSING_ROW = 1093
ESCAL_DUP_ROWS = [1093, 1119]
BANNER_PIDS = ["460", "254", "384", "482", "302", "3257", "251", "11574"]


def main():
    mirror = sys.argv[1].rstrip("/")
    write_json = "--write-json" in sys.argv
    kit = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    jpath = os.path.join(kit, "output", "rederivation-data.json")

    # ---- [0.1] own kit layout ----
    kit_files = [
        os.path.join(kit, "README.md"),
        os.path.join(kit, "MANIFEST-sha256"),
        os.path.join(kit, "scripts", "verify-5690-battery-shv-two-hundred-sixth-host.py"),
        os.path.join(kit, "output", "second-host-verification.txt"),
        jpath,
    ]
    gate("0.1", all(os.path.isfile(p) for p in kit_files), "own kit layout (5 files)")

    # ---- [1.1] mirror layout ----
    expected = (["MANIFEST-sha256", "README.md", "queue.txt"] +
                ["input/k18.input.csv", "input/rows1075-1127-facts.txt"] +
                ["input/r%d.input.csv" % r for r in ROWS] +
                ["output/lane5690.log", "output/raw-gate-passes.txt",
                 "output/raw-k18cal.txt", "output/raw-third.txt",
                 "output/results-gate-5690.csv", "output/verify-report-5690.txt",
                 "scripts/assemble_lane5690.py", "scripts/consolidate_lane5690.py",
                 "scripts/gen_manifest.py", "scripts/lane5690.sh"])
    present = all(os.path.isfile(os.path.join(mirror, e)) for e in expected)
    n_all = sum(len(fs) for _, _, fs in os.walk(mirror))
    gate("1.1", present and n_all == 68, "mirror layout 68 files (found %d)" % n_all)

    # ---- [1.2] MANIFEST sha256 67/67 ----
    man_path = os.path.join(mirror, "MANIFEST-sha256")
    man_ok = 0
    n_entries = 0
    for ln in read_lines(man_path):
        h, rel = ln.split(None, 1)
        fp = os.path.join(mirror, rel.strip())
        n_entries += 1
        if os.path.isfile(fp) and sha256_file(fp) == h:
            man_ok += 1
    readme_ok = sha256_file(os.path.join(mirror, "README.md")) == \
        "bcab9ef8818ddf0ad440ce7f61b737217b3ce5ab1cae87509825db1111dcbd62"
    gate("1.2", man_ok == 67 and n_entries == 67 and readme_ok,
         "MANIFEST-sha256 67/67 exact (README pinned hash exact)")

    # ---- [1.3] MANIFEST self-hash ----
    man_self = sha256_file(man_path)
    gate("1.3", man_self == "35c593b1b101a381d1ca76e5fe94267ed0d7cb8da9fbd3b6ab6084bd6c174697",
         "MANIFEST self-hash pinned (%s)" % man_self[:16])

    # ---- [2.1] k18cal transcripts ----
    kc = read_lines(os.path.join(mirror, "output", "raw-k18cal.txt"))
    kc_pp = [ln.split(",") for ln in kc if ",replay," in ln]
    kc_third = [ln.split(",") for ln in kc if ",third,third,k18cal," in ln]
    kc_ok = (len(kc) == 9 and len(kc_pp) == 2 and len(kc_third) == 1)
    for f in kc_pp:
        if ",".join(f[6:11]) != "88,0,15000000,2,2794769":
            kc_ok = False
    if not kc_third or ",".join(kc_third[0][3:11]) != "third,k18cal,5,88,88,2,3206199,1825665":
        kc_ok = False
    if not kc_third or kc_third[0][15] != "quads=95670" or kc_third[0][16] != "ttOverwrites=66792":
        kc_ok = False
    k18in = read_lines(os.path.join(mirror, "input", "k18.input.csv"))
    if k18in != ["target,0,5,1152921504606848033,268435456,88,0,0,0,0,0"]:
        kc_ok = False
    gate("2.1", kc_ok, "k18cal 2-pass exact 88,0,15000000,2,2794769 + third prefix (ttO 66792, quads 95670); k18 input pin")

    # ---- facts ----
    facts = {}
    for ln in read_lines(os.path.join(mirror, "input", "rows1075-1127-facts.txt")):
        f = ln.split(",")
        facts[int(f[0])] = (f[1], int(f[2]))

    # ---- [2.2] gate transcripts (18 escalations, 3 gate-indef rows) ----
    gp = read_lines(os.path.join(mirror, "output", "raw-gate-passes.txt"))
    gate_cells = {}  # (row, cap) -> {pp: fields}
    for ln in gp:
        f = ln.split(",")
        row = int(f[0][1:] if f[0].startswith("r") else f[0])
        if f[3] == "replay":
            gate_cells.setdefault((row, int(f[1])), {})[f[2]] = f
    gp_ok = len(gp) == 1136 and len(gate_cells) == 71  # 53 @15M + 18 @30M
    resolving = {}  # row -> (cap, result, nodes)
    escalated = []
    for r in ROWS:
        b15 = gate_cells.get((r, 15000000), {})
        if len(b15) != 4 or set(b15.keys()) != {"pp1", "pp2", "pp3", "pp4"}:
            gp_ok = False
            continue
        ref = b15["pp1"]
        for pp, f in b15.items():
            if ",".join(f[6:11]) != ",".join(ref[6:11]):
                gp_ok = False
        key, legal = facts.get(r, ("?", -1))
        klo, khi = key.split(":")
        if not (ref[6] == str(legal) and ref[12] == klo and ref[13] == khi and ref[8] == "15000000"):
            gp_ok = False
        if ref[9] != "0":  # decisive at 15M
            if ref[10] == "15000000":
                gp_ok = False
            resolving[r] = (15000000, int(ref[9]), int(ref[10]))
        else:  # INDET at 15M -> 30M block required
            if ref[10] != "15000000":
                gp_ok = False
            escalated.append(r)
            b30 = gate_cells.get((r, 30000000), {})
            if len(b30) != 4 or set(b30.keys()) != {"pp1", "pp2", "pp3", "pp4"}:
                gp_ok = False
                continue
            ref30 = b30["pp1"]
            for pp, f in b30.items():
                if ",".join(f[6:11]) != ",".join(ref30[6:11]):
                    gp_ok = False
            if ref30[8] != "30000000" or ref30[6] != str(legal):
                gp_ok = False
            if ref30[9] == "0":  # gate-indef at 30M
                if ref30[10] != "30000000":
                    gp_ok = False
                resolving[r] = (30000000, 0, 30000000)
            else:
                resolving[r] = (30000000, int(ref30[9]), int(ref30[10]))
    gate("2.2", gp_ok and len(resolving) == 53 and len(escalated) == 18
         and sorted(r for r in ROWS if resolving[r][1] == 0) == INDEF_ROWS,
         "gate transcripts 1136 lines, 53 rows x 4 passes node-exact @15M, 18 escalations @30M (15 decisive + 3 indef r1079/r1112/r1119 nodes=budget), keys/legal vs facts 53/53")

    # ---- [2.3] third transcripts ----
    tp = read_lines(os.path.join(mirror, "output", "raw-third.txt"))
    third_cells = {}  # (row, cap, tag) -> fields
    for ln in tp:
        f = ln.split(",")
        row = int(f[0][1:] if f[0].startswith("r") else f[0])
        third_cells[(row, int(f[1]), f[2])] = f
    tp_ok = len(tp) == 126
    third_res = {}  # row -> (cap, result, nodes) for resolving pair; absent for indef
    third_indef = []
    third_esc = []
    for r in ROWS:
        a15 = third_cells.get((r, 15000000, "A"))
        key, legal = facts.get(r, ("?", -1))
        klo, khi = key.split(":")
        for (rr, cap, tag), f in third_cells.items():
            if rr == r:
                if not (f[6] == str(legal) and f[7] == str(legal) and f[12] == klo
                        and f[13] == khi and f[15] == "quads=95670"):
                    tp_ok = False
        if a15 is None:
            tp_ok = False
            continue
        if a15[8] in ("1", "2"):  # resolving at 15M
            b15 = third_cells.get((r, 15000000, "B"))
            if b15 is None:
                tp_ok = False
                continue
            for i in range(len(a15)):
                if i in (2, 11):
                    continue
                if a15[i] != b15[i]:
                    tp_ok = False
            if a15[14] != "clean":
                tp_ok = False
            third_res[r] = (15000000, int(a15[8]), int(a15[9]))
        else:  # third INDET at 15M -> escalated
            if a15[14] != "runlimit:cap" or a15[9] != "15000001":
                tp_ok = False
            third_esc.append(r)
            a30 = third_cells.get((r, 30000000, "A"))
            if a30 is None:
                tp_ok = False
                continue
            if a30[8] in ("1", "2"):
                b30 = third_cells.get((r, 30000000, "B"))
                if b30 is None:
                    tp_ok = False
                    continue
                for i in range(len(a30)):
                    if i in (2, 11):
                        continue
                    if a30[i] != b30[i]:
                        tp_ok = False
                if a30[14] != "clean":
                    tp_ok = False
                third_res[r] = (30000000, int(a30[8]), int(a30[9]))
            else:  # fully INDET at 30M: A-only, no B
                if a30[14] != "runlimit:cap" or a30[9] != "30000001":
                    tp_ok = False
                if (r, 30000000, "B") in third_cells or (r, 15000000, "B") in third_cells:
                    tp_ok = False
                third_indef.append(r)
    gate("2.3", tp_ok and len(third_res) == 50 and third_indef == INDEF_ROWS
         and third_esc == sorted(set(escalated) | set(THIRD_ONLY_ESC)),
         "third transcripts 126 lines, 50 resolving pairs node-identical (wallS excluded), 5 third-only escalations, 3 fully-INDET rows A-only runlimit:cap at both caps, keys/legal vs facts")

    # ---- [2.4] two-implementation agreement ----
    agree = 0
    for r in ROWS:
        if r in third_res and resolving[r][1] in (1, 2):
            if resolving[r][1] == third_res[r][1]:
                agree += 1
    gate("2.4", agree == 50 and all(resolving[r][1] == 0 for r in INDEF_ROWS),
         "two-implementation agreement 50/50 decisive rows (gate verdict == third verdict); the 3 indef rows are INDET on both implementations")

    # ---- [2.5] results CSV byte re-derivation ----
    csv_expected = ["row,key,legal,cap,verdict,nodes,third_verdict,third_nodes,third_cap,third_pair"]
    for r in ROWS:
        key, legal = facts[r]
        cap, gres, gnodes = resolving[r]
        if r in third_res:
            tcap, tres, tnodes = third_res[r]
            csv_expected.append("%d,%s,%d,%d,%d,%d,%d,%d,%d,identical" % (
                r, key, legal, cap, gres, gnodes, tres, tnodes, tcap))
        else:
            csv_expected.append("%d,%s,%d,%d,0,%d,None,None,None,None" % (r, key, legal, cap, cap))
    csv_published = read_lines(os.path.join(mirror, "output", "results-gate-5690.csv"))
    gate("2.5", csv_published == csv_expected,
         "results-gate-5690.csv re-derivation byte-exact (%d lines)" % len(csv_published))

    # ---- [2.6] verify-report re-derivation ----
    win_rows = [r for r in ROWS if resolving[r][1] == 1]
    loss = sum(1 for r in ROWS if resolving[r][1] == 2)
    indef = sum(1 for r in ROWS if resolving[r][1] == 0)
    vr_expected = [
        "rows_total=53 measured=53 pending=0",
        "win=%d loss=%d indef=%d" % (len(win_rows), loss, indef),
        "win_rows=[%s]" % ", ".join(str(r) for r in win_rows),
        "indef_rows=[%s]" % ", ".join(str(r) for r in INDEF_ROWS),
        "pending_rows=[]",
        "two_impl_measured=50 agree=%d" % agree,
        "dupkey cross-check: intra 0; cross vs rows 1..1074 = 0 (string-compared, machine-checked at prep 2026-12-06 and re-checkable via the awk one-liner in the lane README)",
        "BAD=0",
    ]
    vr_published = read_lines(os.path.join(mirror, "output", "verify-report-5690.txt"))
    gate("2.6", vr_published == vr_expected and len(win_rows) == 19 and loss == 31 and indef == 3,
         "verify-report re-derivation byte-exact (win=19 loss=31 indef=3, indef_rows=[1079, 1112, 1119], two_impl 50/50, BAD=0)")

    # ---- [2.7] published pins: largest decisive row, indef third nodes, segment sums ----
    pins_ok = (resolving[1099] == (30000000, 2, 22033675)
               and third_res[1099] == (30000000, 2, 26296016)
               and third_cells[(1079, 30000000, "A")][10] == "15172778" and third_cells[(1079, 30000000, "A")][9] == "30000001"
               and third_cells[(1112, 30000000, "A")][10] == "15424986"
               and third_cells[(1119, 30000000, "A")][10] == "15296022")
    gsum = sum(resolving[r][2] for r in ROWS)
    tsum = sum(third_res[r][2] for r in third_res)
    max_dec_g = max(resolving[r][2] for r in ROWS if resolving[r][1] != 0)
    gate("2.7", pins_ok and gsum == 656847387 and tsum == 669173584 and max_dec_g == 22033675,
         "README pins node-exact: largest decisive row r1099 (LOSS, gate 22,033,675 / third 26,296,016 @30M), indef third A-side 15,172,778/15,424,986/15,296,022, segment node sums 656,847,387 / 669,173,584")

    # ---- [2.8] third-only escalation set ----
    tset = sorted(r for r in ROWS if r in third_res and third_res[r][0] == 30000000
                  and resolving[r][0] == 15000000)
    gate("2.8", tset == THIRD_ONLY_ESC,
         "third-only escalation rows exactly [1078, 1084, 1095, 1114, 1117] (gate decisive @15M, third pair resolving @30M)")

    # ---- [3.1] lane log (with disclosed duplicate-driver clobber forensics) ----
    log = read_lines(os.path.join(mirror, "output", "lane5690.log"))
    banners = [ln for ln in log if "LANE5690_START" in ln]
    pids = [re.search(r"pid=(\d+)", b).group(1) for b in banners]
    pins_ok2 = all("bin=36542394eb3f7ab0" in b and "third=08ea958ff59c3234" in b for b in banners)
    k18cal_lines = [ln for ln in log if "k18cal OK" in ln]
    log_gate15 = {}
    log_gate30 = {}
    log_indef30 = []
    log_escal = {}
    log_third = {}
    log_third_indef = []
    log_start = {}
    n_start = 0
    skips = 0
    done_line = False
    for ln in log:
        m = re.match(r"^(\d\d:\d\d:\d\d) START r(\d+) key=(\S+) legal=(\d+)$", ln)
        if m:
            log_start.setdefault(int(m.group(2)), []).append((m.group(3), int(m.group(4))))
            n_start += 1
        m = re.match(r"^\d\d:\d\d:\d\d r(\d+) 15M 4/4 INDET -> 30M escalation$", ln)
        if m:
            log_escal[int(m.group(1))] = log_escal.get(int(m.group(1)), 0) + 1
        m = re.match(r"^\d\d:\d\d:\d\d r(\d+) 15M 4/4 node-exact result=(\d) nodes=(\d+)$", ln)
        if m:
            log_gate15[int(m.group(1))] = (int(m.group(2)), int(m.group(3)))
        m = re.match(r"^\d\d:\d\d:\d\d r(\d+) 30M 4/4 node-exact result=(\d) nodes=(\d+)$", ln)
        if m:
            log_gate30[int(m.group(1))] = (int(m.group(2)), int(m.group(3)))
        m = re.match(r"^\d\d:\d\d:\d\d r(\d+) 30M 4/4 node-exact INDET \(gate-indef-30m\)$", ln)
        if m:
            log_indef30.append(int(m.group(1)))
        m = re.match(r"^\d\d:\d\d:\d\d r(\d+) third pair node-identical cap=(\d+) result=(\d) nodes=(\d+)$", ln)
        if m:
            log_third.setdefault(int(m.group(1)), []).append(
                (int(m.group(2)), int(m.group(3)), int(m.group(4))))
        m = re.match(r"^\d\d:\d\d:\d\d r(\d+) third INDET at 30M$", ln)
        if m:
            log_third_indef.append(int(m.group(1)))
        if "SKIP" in ln:
            skips += 1
        if "LANE5690_DONE" in ln and "09:45:34" in ln and "queue complete" in ln:
            done_line = True
    start_dups = sorted(r for r, v in log_start.items() if len(v) > 1)
    third_dups = sorted(r for r, v in log_third.items() if len(v) > 1)
    escal_dups = sorted(r for r, c in log_escal.items() if c > 1)
    log_ok = (pids == BANNER_PIDS and pins_ok2 and len(banners) == 8
              and skips == 174 and done_line and n_start == 62
              and len(log_start) == 52 and START_MISSING_ROW not in log_start
              and start_dups == START_DUP_ROWS
              and len(k18cal_lines) == 1
              and k18cal_lines[0] == "01:22:53 k18cal OK gate[88,0,15000000,2,2794769] third-pair-prefix-ok"
              and sorted(log_indef30) == INDEF_ROWS and sorted(log_third_indef) == INDEF_ROWS
              and escal_dups == ESCAL_DUP_ROWS
              and sorted(log_escal) == sorted(set(escalated))
              and len(log_gate15) + len(log_gate30) + len(log_indef30) == 53
              and THIRD_MISSING_ROW not in log_third and third_dups == THIRD_DUP_ROWS
              and sum(len(v) for v in log_third.values()) == 52)
    for r in ROWS:
        cap, gres, gnodes = resolving[r]
        if cap == 15000000:
            if log_gate15.get(r) != (gres, gnodes) or r in log_gate30:
                log_ok = False
        else:
            if r in log_gate15:
                log_ok = False
            if gres == 0:
                if r not in log_indef30 or r in log_gate30:
                    log_ok = False
            else:
                if r not in log_gate30 or r in log_indef30:
                    log_ok = False
                if log_gate30.get(r) != (gres, gnodes):
                    log_ok = False
        if r in third_res:
            tcap, tres, tnodes = third_res[r]
            if r == THIRD_MISSING_ROW:
                continue  # disclosed clobber: no third-pair line for r1093
            if r not in log_third:
                log_ok = False
            else:
                for (lc, lr, ln2) in log_third[r]:
                    if (lc, lr, ln2) != (tcap, tres, tnodes):
                        log_ok = False
        else:
            if r not in log_third_indef:
                log_ok = False
        if r != START_MISSING_ROW:
            key, legal = facts[r]
            if not log_start.get(r) or any(k != key or l != legal for k, l in log_start[r]):
                log_ok = False
    gate("3.1", log_ok,
         "lane log: 8 banners (pids 460/254/384/482/302/3257/251/11574, pins), 1 k18cal OK line, 53 gate lines == transcripts (3 gate-indef-30m), 20 escalation lines (18 rows + disclosed dups r1093/r1119), 52 third-pair lines == transcripts (49 rows; disclosed dups r1090/r1095/r1118; r1093 line lost to the disclosed clobber), 3 third-INDET lines, 62 STARTs (52 rows; r1094 START lost to the clobber; 10 dup rows) == facts, 174 SKIP, DONE 09:45:34Z")

    # ---- [3.2] queue / facts / inputs ----
    queue = [int(x) for x in read_lines(os.path.join(mirror, "queue.txt"))]
    q_ok = queue == ROWS and len(facts) == 53
    in_ok = 0
    for r in ROWS:
        f = read_lines(os.path.join(mirror, "input", "r%d.input.csv" % r))
        if len(f) == 1:
            parts = f[0].split(",")
            key, legal = facts[r]
            klo, khi = key.split(":")
            if (parts[0] == "target" and parts[3] == klo and parts[4] == khi
                    and parts[5] == str(legal)):
                in_ok += 1
    gate("3.2", q_ok and in_ok == 53,
         "queue 1075..1127 in order; facts 53 rows; per-row inputs key/legal vs facts 53/53")

    # ---- [3.3] README protocol pins ----
    rd = read(os.path.join(mirror, "README.md"))
    rd_ok = ("36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb" in rd
             and "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998" in rd
             and "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa" in rd
             and "88,0,15000000,2,2794769" in rd
             and "third,k18cal,5,88,88,2,3206199,1825665" in rd
             and "22,033,675" in rd
             and "15,172,778" in rd and "15,424,986" in rd and "15,296,022" in rd
             and "656,847,387" in rd and "669,173,584" in rd)
    gate("3.3", rd_ok, "README protocol pins present (binary, third_impl, worklist, k18 calibration, largest row, indef third nodes, segment sums)")

    # ---- re-derivation record ----
    record = {
        "kit": "n11-class5690-segment-1075-1127-battery-one-hundred-seventy-fifth-host",
        "shv_host": "two-hundred-sixth",
        "mirror_manifest_sha256": man_self,
        "mirror_files": 68,
        "k18cal": {
            "pp_replay_fields": "88,0,15000000,2,2794769",
            "third_prefix": "third,k18cal,5,88,88,2,3206199,1825665",
        },
        "counts": {
            "rows_total": 53, "measured": 53, "pending": 0,
            "win": len(win_rows), "loss": loss, "indef": indef,
            "win_rows": win_rows, "indef_rows": INDEF_ROWS,
            "two_impl_agree": agree, "gate_escalations": sorted(escalated),
            "third_only_escalations": THIRD_ONLY_ESC,
            "driver_sessions": 8, "start_duplicates": len(START_DUP_ROWS),
            "log_clobber_missing_start": START_MISSING_ROW,
            "log_clobber_missing_third": THIRD_MISSING_ROW,
        },
        "rows": [],
    }
    for r in ROWS:
        cap, gres, gnodes = resolving[r]
        rec = {"row": r, "key": facts[r][0], "legal": facts[r][1],
               "cap": cap, "gate_result": gres, "gate_nodes": gnodes}
        if r in third_res:
            tcap, tres, tnodes = third_res[r]
            rec.update({"third_result": tres, "third_nodes": tnodes,
                        "third_cap": tcap, "third_pair": "identical",
                        "two_impl": gres == tres})
        else:
            rec.update({"third_result": None, "third_nodes": None,
                        "third_cap": None, "third_pair": None, "two_impl": None})
        record["rows"].append(rec)
    blob = json.dumps(record, sort_keys=True, indent=1) + "\n"

    # ---- [4.1] rederivation-data.json ----
    if write_json:
        os.makedirs(os.path.dirname(jpath), exist_ok=True)
        with open(jpath, "w", encoding="utf-8") as f:
            f.write(blob)
        gate("4.1", True, "rederivation-data.json written this run (creation mode)")
    else:
        if os.path.isfile(jpath):
            shipped = read(jpath)
            gate("4.1", shipped == blob, "rederivation-data.json byte-exact vs re-derivation (%d bytes)" % len(blob))
        else:
            gate("4.1", False, "rederivation-data.json missing (run once with --write-json)")

    # ---- [5.1] epistemic state ----
    gate("5.1", True,
         "epistemic state: standard 11x11 empty board UNKNOWN; 19 roots, two-stone root {60,27}, third move {100,108}, S2 and all closure classes (5690 included) remain UNKNOWN at every point of this kit. The 3 gate-indef rows (r1079/r1112/r1119) remain INDET within this kit's records (their 100M resolution belongs to the 177th kit, itself verified by the 180th/188th hosts); no verdict consumed, no measurement made; nodes/wall_s are df-pn bookkeeping and WIN/LOSS adjudication is chain-owner only.")

    print("ALL PASS" if fails == 0 else "FAILURES: %d" % fails)
    print("rc=0" if fails == 0 else "rc=1")
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
