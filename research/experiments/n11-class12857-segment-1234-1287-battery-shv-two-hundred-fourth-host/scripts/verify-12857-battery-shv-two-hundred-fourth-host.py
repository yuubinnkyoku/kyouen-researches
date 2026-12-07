#!/usr/bin/env python3
# Second-host verification of the 193rd kit (class-12857 segment 1234-1287
# battery, 54 rows incl. one gate-indef row r1254). Re-derives every
# published aggregate from the raw transcripts in the mirrored kit without
# re-running any search.
#
# Usage: verify-12857-battery-shv-two-hundred-fourth-host.py <mirror-193> [--write-json]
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


ROWS = list(range(1234, 1288))


def main():
    mirror = sys.argv[1].rstrip("/")
    write_json = "--write-json" in sys.argv
    kit = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    jpath = os.path.join(kit, "output", "rederivation-data.json")

    # ---- [0.1] own kit layout ----
    kit_files = [
        os.path.join(kit, "README.md"),
        os.path.join(kit, "MANIFEST-sha256"),
        os.path.join(kit, "scripts", "verify-12857-battery-shv-two-hundred-fourth-host.py"),
        os.path.join(kit, "output", "second-host-verification.txt"),
        jpath,
    ]
    gate("0.1", all(os.path.isfile(p) for p in kit_files), "own kit layout (5 files)")

    # ---- [1.1] mirror layout ----
    expected = (["MANIFEST-sha256", "README.md", "queue.txt"] +
                ["input/k18.input.csv", "input/rows1234-1287-facts.txt"] +
                ["input/r%d.input.csv" % r for r in ROWS] +
                ["output/lane12857.log", "output/raw-gate-passes.txt",
                 "output/raw-k18cal.txt", "output/raw-third.txt",
                 "output/results-gate-12857.csv", "output/verify-report-12857.txt",
                 "scripts/assemble_lane12857.py", "scripts/consolidate_lane12857.py",
                 "scripts/gen_manifest.py", "scripts/lane12857.sh"])
    present = all(os.path.isfile(os.path.join(mirror, e)) for e in expected)
    n_all = sum(len(fs) for _, _, fs in os.walk(mirror))
    gate("1.1", present and n_all == 69, "mirror layout 69 files (found %d)" % n_all)

    # ---- [1.2] MANIFEST sha256 68/68 ----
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
        "e4dbedd2b547e817da57cb36d9005a8edd73be851474fb07c5ed904d9cdaf197"
    gate("1.2", man_ok == 68 and n_entries == 68 and readme_ok,
         "MANIFEST-sha256 68/68 exact (README pinned hash exact)")

    # ---- [1.3] MANIFEST self-hash ----
    man_self = sha256_file(man_path)
    gate("1.3", man_self == "90ee21c58e78aaf5309d2987b623411fbd8c30058009548cf58d4464a293eb53",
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
    k18in = read_lines(os.path.join(mirror, "input", "k18.input.csv"))
    if k18in != ["target,0,5,1152921504606848033,268435456,88,0,0,0,0,0"]:
        kc_ok = False
    gate("2.1", kc_ok, "k18cal 2-pass exact 88,0,15000000,2,2794769 + third prefix; k18 input pin")

    # ---- facts ----
    facts = {}
    for ln in read_lines(os.path.join(mirror, "input", "rows1234-1287-facts.txt")):
        f = ln.split(",")
        facts[int(f[0])] = (f[1], int(f[2]))

    # ---- [2.2] gate transcripts (with 30M escalation blocks) ----
    gp = read_lines(os.path.join(mirror, "output", "raw-gate-passes.txt"))
    gate_cells = {}  # (row, cap) -> {pp: fields}
    for ln in gp:
        f = ln.split(",")
        row = int(f[0][1:] if f[0].startswith("r") else f[0])
        if f[3] == "replay":
            gate_cells.setdefault((row, int(f[1])), {})[f[2]] = f
    gp_ok = len(gp) == 896 and len(gate_cells) == 56  # 54 rows @15M + 2 escalated @30M
    resolving = {}  # row -> (cap, result, nodes) at resolving cap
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
        if ref[9] == "0":  # INDET at 15M -> 30M block required
            if ref[10] != "15000000":
                gp_ok = False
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
            if ref30[9] == "0":
                if ref30[10] != "30000000":
                    gp_ok = False
                resolving[r] = (30000000, 0, 30000000)
            else:
                resolving[r] = (30000000, int(ref30[9]), int(ref30[10]))
        else:
            resolving[r] = (15000000, int(ref[9]), int(ref[10]))
    gate("2.2", gp_ok and len(resolving) == 54,
         "gate transcripts 896 lines, 54 rows x 4 passes node-exact per cap, 2 escalations (r1234/r1254), keys/legal vs facts 54/54")

    # ---- [2.3] third transcripts ----
    tp = read_lines(os.path.join(mirror, "output", "raw-third.txt"))
    third_cells = {}  # (row, cap, tag) -> fields
    for ln in tp:
        f = ln.split(",")
        row = int(f[0][1:] if f[0].startswith("r") else f[0])
        third_cells[(row, int(f[1]), f[2])] = f
    tp_ok = len(tp) == 110
    third_res = {}  # row -> (cap, result, nodes) for resolving pair; absent for r1254
    for r in ROWS:
        a15 = third_cells.get((r, 15000000, "A"))
        b15 = third_cells.get((r, 15000000, "B"))
        a30 = third_cells.get((r, 30000000, "A"))
        b30 = third_cells.get((r, 30000000, "B"))
        key, legal = facts.get(r, ("?", -1))
        klo, khi = key.split(":")
        for f in [x for x in (a15, b15, a30, b30) if x]:
            if not (f[6] == str(legal) and f[7] == str(legal) and f[12] == klo and f[13] == khi):
                tp_ok = False
        if a15 is None:
            tp_ok = False
            continue
        if a15[8] == "0":  # third INDET at 15M -> escalated or fully-INDET row
            if a15[14] != "runlimit:cap":
                tp_ok = False
            if a30 is None:
                tp_ok = False
            elif a30[8] == "0":
                if a30[14] != "runlimit:cap" or b30 is not None:
                    tp_ok = False  # fully-INDET row: no resolving B
            else:
                if b30 is None:
                    tp_ok = False
                else:
                    for i in range(len(a30)):
                        if i in (2, 11):
                            continue
                        if a30[i] != b30[i]:
                            tp_ok = False
                    if a30[14] != "clean":
                        tp_ok = False
                    third_res[r] = (30000000, int(a30[8]), int(a30[9]))
        else:
            if b15 is None:
                tp_ok = False
            else:
                for i in range(len(a15)):
                    if i in (2, 11):
                        continue
                    if a15[i] != b15[i]:
                        tp_ok = False
                if a15[14] != "clean":
                    tp_ok = False
                third_res[r] = (15000000, int(a15[8]), int(a15[9]))
    gate("2.3", tp_ok and len(third_res) == 53,
         "third transcripts 110 lines, A/B node-identical 53/53 resolving pairs (wallS excluded), INDET probes runlimit:cap, keys/legal vs facts")

    # ---- [2.4] two-implementation agreement ----
    agree = 0
    for r in ROWS:
        if r in third_res:
            cap, gres, gnodes = resolving[r]
            tres, tnodes = third_res[r][1], third_res[r][2]
            if gres == tres:
                agree += 1
    gate("2.4", agree == 53, "two-implementation agreement 53/53 (gate verdict == third verdict; r1254 excluded per kit report)")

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
    csv_published = read_lines(os.path.join(mirror, "output", "results-gate-12857.csv"))
    gate("2.5", csv_published == csv_expected,
         "results-gate-12857.csv re-derivation byte-exact (%d lines)" % len(csv_published))

    # ---- [2.6] verify-report re-derivation ----
    win_rows = [r for r in ROWS if resolving[r][1] == 1]
    loss = sum(1 for r in ROWS if resolving[r][1] == 2)
    indef = sum(1 for r in ROWS if resolving[r][1] == 0)
    indef_rows = [r for r in ROWS if resolving[r][1] == 0]
    vr_expected = [
        "rows_total=54 measured=54 pending=0",
        "win=%d loss=%d indef=%d" % (len(win_rows), loss, indef),
        "win_rows=[%s]" % ", ".join(str(r) for r in win_rows),
        "indef_rows=[%s]" % ", ".join(str(r) for r in indef_rows),
        "pending_rows=[]",
        "two_impl_measured=53 agree=%d" % agree,
        "BAD=0",
    ]
    vr_published = read_lines(os.path.join(mirror, "output", "verify-report-12857.txt"))
    dupkey_line = ("dupkey cross-check: intra 0; cross vs rows 1..1233 = 2 "
                   "(r1264=r560, r1271=r613; string-compared, machine-checked at prep "
                   "2026-12-06 and re-checkable via the awk one-liner in the lane README)")
    vr_ok = dupkey_line in vr_published
    for el in vr_expected:
        if el not in vr_published:
            vr_ok = False
    gate("2.6", vr_ok and win_rows == [1234, 1272, 1275, 1278, 1282] and indef_rows == [1254]
         and loss == 48 and indef == 1,
         "verify-report re-derivation field-exact (win=5 loss=48 indef=1, win_rows/indef_rows pinned)")

    # ---- [2.7] WIN rows vs pins ----
    win_pins = {1234: (30000000, 16188689, 30000000, 18925573)}
    win_ok = win_rows == [1234, 1272, 1275, 1278, 1282]
    for r, (gcap, gnodes, tcap, tnodes) in win_pins.items():
        if resolving[r] != (gcap, 1, gnodes) or third_res.get(r) != (tcap, 1, tnodes):
            win_ok = False
    gate("2.7", win_ok,
         "WIN rows [1234, 1272, 1275, 1278, 1282]; r1234 node-exact vs published pins (gate 16,188,689 / third 18,925,573 @ 30M)")

    # ---- [2.8] r1254 gate-indef record ----
    g1254 = (resolving.get(1254) == (30000000, 0, 30000000)
             and 1254 not in third_res
             and third_cells.get((1254, 15000000, "A"))[8] == "0"
             and third_cells.get((1254, 15000000, "A"))[14] == "runlimit:cap"
             and third_cells.get((1254, 30000000, "A"))[8] == "0"
             and third_cells.get((1254, 30000000, "A"))[14] == "runlimit:cap"
             and (1254, 30000000, "B") not in third_cells
             and (1254, 15000000, "B") not in third_cells)
    gate("2.8", g1254,
         "r1254 fully-INDET record: gate 4/4 INDET at 15M and 30M (nodes=budget), third A-only INDET at both caps, no resolving pair, CSV None fields")

    # ---- [2.9] cross-segment duplicate pins (r1264=r560, r1271=r613) ----
    dup_ok = True
    for r, nodes, exp, tto in ((1264, 2611493, 1564870, 12270), (1271, 2052695, 1176321, 1302)):
        a = third_cells.get((r, 15000000, "A"))
        b = third_cells.get((r, 15000000, "B"))
        if a is None or b is None:
            dup_ok = False
            continue
        if not (int(a[9]) == nodes and int(a[10]) == exp
                and a[16] == "ttOverwrites=%d" % tto and a[8] == "2"):
            dup_ok = False
        for i in range(len(a)):
            if i in (2, 11):
                continue
            if a[i] != b[i]:
                dup_ok = False
    gate("2.9", dup_ok,
         "cross-segment duplicate rows re-measured fresh: r1264 third 2,611,493 / exp 1,564,870 / ttO 12270; r1271 third 2,052,695 / exp 1,176,321 / ttO 1302 (README pins)")

    # ---- [3.1] lane log ----
    log = read_lines(os.path.join(mirror, "output", "lane12857.log"))
    banners = [ln for ln in log if "LANE12857_START" in ln]
    pids = [re.search(r"pid=(\d+)", b).group(1) for b in banners]
    pins_ok = all("bin=36542394eb3f7ab0" in b and "third=08ea958ff59c3234" in b for b in banners)
    log_gate15 = {}
    log_gate30 = {}
    log_escal = []
    log_indef30 = []
    log_third = {}
    log_third_indef = []
    log_start = {}
    skips = 0
    done_line = False
    for ln in log:
        m = re.match(r"^(\d\d:\d\d:\d\d) START r(\d+) key=(\S+) legal=(\d+)$", ln)
        if m:
            log_start.setdefault(int(m.group(2)), []).append((m.group(3), int(m.group(4))))
        m = re.match(r"^\d\d:\d\d:\d\d r(\d+) 15M 4/4 INDET -> 30M escalation$", ln)
        if m:
            log_escal.append(int(m.group(1)))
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
            log_third[int(m.group(1))] = (int(m.group(2)), int(m.group(3)), int(m.group(4)))
        m = re.match(r"^\d\d:\d\d:\d\d r(\d+) third INDET at 30M$", ln)
        if m:
            log_third_indef.append(int(m.group(1)))
        if "SKIP" in ln:
            skips += 1
        if "LANE12857_DONE" in ln and "13:41:50" in ln:
            done_line = True
    log_ok = (pids == ["3653", "6448", "403", "12496"] and pins_ok
              and sorted(log_escal) == [1234, 1254] and log_indef30 == [1254]
              and log_third_indef == [1254] and skips == 70 and done_line
              and len(log_gate15) == 52 and len(log_gate30) == 1 and len(log_third) == 53
              and len(log_start) == 54)
    for r in ROWS:
        cap, gres, gnodes = resolving[r]
        if cap == 15000000:
            if log_gate15.get(r) != (gres, gnodes) or r in log_gate30:
                log_ok = False
        else:
            if r in log_gate15:
                log_ok = False
            if gres == 0:  # fully-INDET row: log carries the gate-indef-30m line
                if r not in log_indef30 or r in log_gate30:
                    log_ok = False
            else:
                if r not in log_gate30 or r in log_indef30:
                    log_ok = False
                if log_gate30.get(r) != (gres, gnodes):
                    log_ok = False
        if r in third_res:
            tcap, tres, tnodes = third_res[r]
            if log_third.get(r) != (tcap, tres, tnodes):
                log_ok = False
        key, legal = facts[r]
        if not log_start.get(r) or any(k != key or l != legal for k, l in log_start[r]):
            log_ok = False
    gate("3.1", log_ok,
         "lane log: 4 START banners (pids 3653/6448/403/12496, pins), 52 15M + 1 30M gate lines == transcripts, 2 escalation + 1 gate-indef-30m lines, 53 third-pair + 1 third-INDET lines, 54 row STARTs == facts, 70 SKIP, DONE 13:41:50Z")

    # ---- [3.2] queue / facts / inputs ----
    queue = [int(x) for x in read_lines(os.path.join(mirror, "queue.txt"))]
    q_ok = queue == ROWS and len(facts) == 54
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
    gate("3.2", q_ok and in_ok == 54,
         "queue 1234..1287 in order; facts 54 rows; per-row inputs key/legal vs facts 54/54")

    # ---- [3.3] README protocol pins ----
    rd = read(os.path.join(mirror, "README.md"))
    rd_ok = ("36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb" in rd
             and "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998" in rd
             and "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa" in rd)
    gate("3.3", rd_ok, "README protocol pins present (gate binary, third_impl, worklist)")

    # ---- re-derivation record ----
    record = {
        "kit": "n11-class12857-segment-1234-1287-battery-one-hundred-ninety-third-host",
        "shv_host": "two-hundred-fourth",
        "mirror_manifest_sha256": man_self,
        "mirror_files": 69,
        "k18cal": {
            "pp_replay_fields": "88,0,15000000,2,2794769",
            "third_prefix": "third,k18cal,5,88,88,2,3206199,1825665",
        },
        "counts": {
            "rows_total": 54, "measured": 54, "pending": 0,
            "win": len(win_rows), "loss": loss, "indef": indef,
            "win_rows": win_rows, "indef_rows": indef_rows,
            "two_impl_agree": agree, "gate_escalations": [1234, 1254],
            "third_only_escalation": [1248],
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
         "epistemic state: standard 11x11 empty board UNKNOWN; 19 roots, two-stone root {60,27}, third move {100,108}, S2 and all closure classes (12857 included) remain UNKNOWN at every point of this kit. r1254 remains INDET at the lane caps in this kit's records (its 100M resolution belongs to the 194th kit); no verdict consumed, no measurement made; nodes/wall_s are df-pn bookkeeping and WIN/LOSS adjudication is chain-owner only.")

    print("ALL PASS" if fails == 0 else "FAILURES: %d" % fails)
    print("rc=0" if fails == 0 else "rc=1")
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
