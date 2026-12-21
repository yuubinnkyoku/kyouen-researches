#!/usr/bin/env python3
# Second-host verification of the 173rd kit (class-34263 segment 1128-1180
# battery, 53 rows, zero 30M escalations, 4 WIN / 49 LOSS). Re-derives every
# published aggregate from the raw transcripts in the mirrored kit without
# re-running any search.
#
# Usage: verify-34263-battery-shv-two-hundred-fifth-host.py <mirror-173> [--write-json]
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


ROWS = list(range(1128, 1181))


def main():
    mirror = sys.argv[1].rstrip("/")
    write_json = "--write-json" in sys.argv
    kit = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    jpath = os.path.join(kit, "output", "rederivation-data.json")

    # ---- [0.1] own kit layout ----
    kit_files = [
        os.path.join(kit, "README.md"),
        os.path.join(kit, "MANIFEST-sha256"),
        os.path.join(kit, "scripts", "verify-34263-battery-shv-two-hundred-fifth-host.py"),
        os.path.join(kit, "output", "second-host-verification.txt"),
        jpath,
    ]
    gate("0.1", all(os.path.isfile(p) for p in kit_files), "own kit layout (5 files)")

    # ---- [1.1] mirror layout ----
    expected = (["MANIFEST-sha256", "README.md", "queue.txt"] +
                ["input/k18.input.csv", "input/rows1128-1180-facts.txt"] +
                ["input/r%d.input.csv" % r for r in ROWS] +
                ["output/lane34263.log", "output/raw-gate-passes.txt",
                 "output/raw-k18cal.txt", "output/raw-third.txt",
                 "output/results-gate-34263.csv", "output/verify-report-34263.txt",
                 "scripts/assemble_lane34263.py", "scripts/consolidate_lane34263.py",
                 "scripts/gen_manifest.py", "scripts/lane34263.sh"])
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
        "b3622768b9e84bf5d499aadbd717cd23784e6229baabcd14a5912b0c1237851a"
    gate("1.2", man_ok == 67 and n_entries == 67 and readme_ok,
         "MANIFEST-sha256 67/67 exact (README pinned hash exact)")

    # ---- [1.3] MANIFEST self-hash ----
    man_self = sha256_file(man_path)
    gate("1.3", man_self == "588c225117e7c36003e1b2bb3f95c37a849747682a3d76d7cf412fe1202ce0f5",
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
    for ln in read_lines(os.path.join(mirror, "input", "rows1128-1180-facts.txt")):
        f = ln.split(",")
        facts[int(f[0])] = (f[1], int(f[2]))

    # ---- [2.2] gate transcripts (no escalations in this segment) ----
    gp = read_lines(os.path.join(mirror, "output", "raw-gate-passes.txt"))
    gate_cells = {}  # (row, cap) -> {pp: fields}
    n_30m = 0
    for ln in gp:
        f = ln.split(",")
        row = int(f[0][1:] if f[0].startswith("r") else f[0])
        if int(f[1]) == 30000000:
            n_30m += 1
        if f[3] == "replay":
            gate_cells.setdefault((row, int(f[1])), {})[f[2]] = f
    gp_ok = len(gp) == 848 and len(gate_cells) == 53 and n_30m == 0
    resolving = {}  # row -> (cap, result, nodes)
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
        if not (ref[6] == str(legal) and ref[12] == klo and ref[13] == khi
                and ref[8] == "15000000" and ref[9] in ("1", "2")):
            gp_ok = False
        if ref[9] == "0" or ref[10] == "15000000":  # INDET impossible in this segment
            gp_ok = False
        resolving[r] = (15000000, int(ref[9]), int(ref[10]))
    gate("2.2", gp_ok and len(resolving) == 53,
         "gate transcripts 848 lines, 53 rows x 4 passes node-exact @15M, zero 30M lines, all rows decisive (no INDET), keys/legal vs facts 53/53")

    # ---- [2.3] third transcripts ----
    tp = read_lines(os.path.join(mirror, "output", "raw-third.txt"))
    third_cells = {}  # (row, cap, tag) -> fields
    for ln in tp:
        f = ln.split(",")
        row = int(f[0][1:] if f[0].startswith("r") else f[0])
        third_cells[(row, int(f[1]), f[2])] = f
    tp_ok = len(tp) == 106
    third_res = {}  # row -> (cap, result, nodes)
    for r in ROWS:
        a15 = third_cells.get((r, 15000000, "A"))
        b15 = third_cells.get((r, 15000000, "B"))
        key, legal = facts.get(r, ("?", -1))
        klo, khi = key.split(":")
        for f in [x for x in (a15, b15) if x]:
            if not (f[6] == str(legal) and f[7] == str(legal) and f[12] == klo
                    and f[13] == khi and f[15] == "quads=95670"):
                tp_ok = False
        if a15 is None or b15 is None:
            tp_ok = False
            continue
        if a15[8] not in ("1", "2"):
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
    gate("2.3", tp_ok and len(third_res) == 53,
         "third transcripts 106 lines, A/B node-identical 53/53 resolving pairs (wallS excluded), all clean @15M, quads 95670, keys/legal vs facts")

    # ---- [2.4] two-implementation agreement ----
    agree = 0
    for r in ROWS:
        if r in third_res:
            cap, gres, gnodes = resolving[r]
            tres, tnodes = third_res[r][1], third_res[r][2]
            if gres == tres:
                agree += 1
    gate("2.4", agree == 53, "two-implementation agreement 53/53 (gate verdict == third verdict on every row)")

    # ---- [2.5] results CSV byte re-derivation ----
    csv_expected = ["row,key,legal,cap,verdict,nodes,third_verdict,third_nodes,third_cap,third_pair"]
    for r in ROWS:
        key, legal = facts[r]
        cap, gres, gnodes = resolving[r]
        tcap, tres, tnodes = third_res[r]
        csv_expected.append("%d,%s,%d,%d,%d,%d,%d,%d,%d,identical" % (
            r, key, legal, cap, gres, gnodes, tres, tnodes, tcap))
    csv_published = read_lines(os.path.join(mirror, "output", "results-gate-34263.csv"))
    gate("2.5", csv_published == csv_expected,
         "results-gate-34263.csv re-derivation byte-exact (%d lines)" % len(csv_published))

    # ---- [2.6] verify-report re-derivation ----
    win_rows = [r for r in ROWS if resolving[r][1] == 1]
    loss = sum(1 for r in ROWS if resolving[r][1] == 2)
    indef = sum(1 for r in ROWS if resolving[r][1] == 0)
    vr_expected = [
        "rows_total=53 measured=53 pending=0",
        "win=%d loss=%d indef=%d" % (len(win_rows), loss, indef),
        "win_rows=[%s]" % ", ".join(str(r) for r in win_rows),
        "indef_rows=[]",
        "pending_rows=[]",
        "two_impl_measured=53 agree=%d" % agree,
        "dupkey cross-check: intra 0; cross vs rows 1..1127 = 2 (r1136=r668, r1137=r703; string-compared, machine-checked at prep 2026-12-06 and re-checkable via the awk one-liner in the lane README)",
        "BAD=0",
    ]
    vr_published = read_lines(os.path.join(mirror, "output", "verify-report-34263.txt"))
    gate("2.6", vr_published == vr_expected and win_rows == [1136, 1137, 1170, 1180]
         and loss == 49 and indef == 0,
         "verify-report re-derivation byte-exact (win=4 loss=49 indef=0, win_rows=[1136, 1137, 1170, 1180], BAD=0)")

    # ---- [2.7] WIN rows vs pins ----
    win_pins = {
        1136: (5638052, 6602327),
        1137: (3306094, 3804765),
        1170: (9024422, 10600882),
        1180: (3443598, 3874483),
    }
    win_ok = win_rows == [1136, 1137, 1170, 1180]
    for r, (gnodes, tnodes) in win_pins.items():
        if resolving[r] != (15000000, 1, gnodes) or third_res.get(r) != (15000000, 1, tnodes):
            win_ok = False
    gate("2.7", win_ok,
         "WIN rows [1136, 1137, 1170, 1180] node-exact vs published pins (gate/third @15M: 5,638,052/6,602,327; 3,306,094/3,804,765; 9,024,422/10,600,882; 3,443,598/3,874,483)")

    # ---- [2.8] cross-segment duplicate pins (r1136=r668, r1137=r703) ----
    dup_ok = True
    for r, nodes, exp, tto in ((1136, 6602327, 3739685, 2413231), (1137, 3804765, 2108283, 211137)):
        a = third_cells.get((r, 15000000, "A"))
        b = third_cells.get((r, 15000000, "B"))
        if a is None or b is None:
            dup_ok = False
            continue
        if not (int(a[9]) == nodes and int(a[10]) == exp
                and a[16] == "ttOverwrites=%d" % tto and a[8] == "1"):
            dup_ok = False
        for i in range(len(a)):
            if i in (2, 11):
                continue
            if a[i] != b[i]:
                dup_ok = False
    gate("2.8", dup_ok,
         "cross-segment duplicate rows re-measured fresh: r1136(=r668) third 6,602,327 / exp 3,739,685 / ttO 2,413,231; r1137(=r703) third 3,804,765 / exp 2,108,283 / ttO 211,137 (README pins, both WIN)")

    # ---- [2.9] largest-row pin (r1164) ----
    big_ok = (resolving.get(1164) == (15000000, 2, 12515248)
              and third_res.get(1164) == (15000000, 2, 14478356))
    max_g = max(resolving[r][2] for r in ROWS)
    max_t = max(third_res[r][2] for r in ROWS)
    gate("2.9", big_ok and max_g == 12515248 and max_t == 14478356,
         "largest row r1164 (LOSS) node-exact vs README pin (gate 12,515,248 / third 14,478,356) and is the segment max on both implementations")

    # ---- [3.1] lane log ----
    log = read_lines(os.path.join(mirror, "output", "lane34263.log"))
    banners = [ln for ln in log if "LANE34263_START" in ln]
    pids = [re.search(r"pid=(\d+)", b).group(1) for b in banners]
    pins_ok = all("bin=36542394eb3f7ab0" in b and "third=08ea958ff59c3234" in b for b in banners)
    k18cal_lines = [ln for ln in log if "k18cal OK" in ln]
    log_gate15 = {}
    log_gate30 = {}
    log_escal = []
    log_third = {}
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
            log_escal.append(int(m.group(1)))
        m = re.match(r"^\d\d:\d\d:\d\d r(\d+) 15M 4/4 node-exact result=(\d) nodes=(\d+)$", ln)
        if m:
            log_gate15[int(m.group(1))] = (int(m.group(2)), int(m.group(3)))
        m = re.match(r"^\d\d:\d\d:\d\d r(\d+) 30M 4/4 node-exact result=(\d) nodes=(\d+)$", ln)
        if m:
            log_gate30[int(m.group(1))] = (int(m.group(2)), int(m.group(3)))
        m = re.match(r"^\d\d:\d\d:\d\d r(\d+) third pair node-identical cap=(\d+) result=(\d) nodes=(\d+)$", ln)
        if m:
            log_third[int(m.group(1))] = (int(m.group(2)), int(m.group(3)), int(m.group(4)))
        if "SKIP" in ln:
            skips += 1
        if "LANE34263_DONE" in ln and "06:20:47" in ln and "queue complete" in ln:
            done_line = True
    dup_start_rows = sorted(r for r, v in log_start.items() if len(v) > 1)
    log_ok = (pids == ["461", "255", "385", "545", "215", "192", "216"] and pins_ok
              and len(banners) == 7 and log_escal == [] and len(log_gate30) == 0
              and skips == 159 and done_line and n_start == 59 and len(log_start) == 53
              and len(k18cal_lines) == 1
              and k18cal_lines[0] == "01:22:53 k18cal OK gate[88,0,15000000,2,2794769] third-pair-prefix-ok"
              and dup_start_rows == [1144, 1149, 1151, 1155, 1156, 1172]
              and len(log_gate15) == 53 and len(log_third) == 53)
    for r in ROWS:
        cap, gres, gnodes = resolving[r]
        if log_gate15.get(r) != (gres, gnodes):
            log_ok = False
        tcap, tres, tnodes = third_res[r]
        if log_third.get(r) != (tcap, tres, tnodes):
            log_ok = False
        key, legal = facts[r]
        if not log_start.get(r) or any(k != key or l != legal for k, l in log_start[r]):
            log_ok = False
    gate("3.1", log_ok,
         "lane log: 7 START banners (pids 461/255/385/545/215/192/216, bin/third pins), 1 k18cal OK line, 53 gate + 53 third lines == transcripts, 59 row STARTs (6 restart duplicates: r1144/r1149/r1151/r1155/r1156/r1172) == facts, 159 SKIP, zero escalation lines, DONE 06:20:47Z")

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
         "queue 1128..1180 in order; facts 53 rows; per-row inputs key/legal vs facts 53/53")

    # ---- [3.3] README protocol pins ----
    rd = read(os.path.join(mirror, "README.md"))
    rd_ok = ("36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb" in rd
             and "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998" in rd
             and "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa" in rd
             and "88,0,15000000,2,2794769" in rd
             and "third,k18cal,5,88,88,2,3206199,1825665" in rd)
    gate("3.3", rd_ok, "README protocol pins present (gate binary, third_impl, worklist sha, k18 gate/third calibration)")

    # ---- re-derivation record ----
    record = {
        "kit": "n11-class34263-segment-1128-1180-battery-one-hundred-seventy-third-host",
        "shv_host": "two-hundred-fifth",
        "mirror_manifest_sha256": man_self,
        "mirror_files": 68,
        "k18cal": {
            "pp_replay_fields": "88,0,15000000,2,2794769",
            "third_prefix": "third,k18cal,5,88,88,2,3206199,1825665",
        },
        "counts": {
            "rows_total": 53, "measured": 53, "pending": 0,
            "win": len(win_rows), "loss": loss, "indef": indef,
            "win_rows": win_rows, "indef_rows": [],
            "two_impl_agree": agree, "gate_escalations": [],
            "driver_sessions": 7, "start_duplicates": 6,
        },
        "rows": [],
    }
    for r in ROWS:
        cap, gres, gnodes = resolving[r]
        tcap, tres, tnodes = third_res[r]
        record["rows"].append({
            "row": r, "key": facts[r][0], "legal": facts[r][1],
            "cap": cap, "gate_result": gres, "gate_nodes": gnodes,
            "third_result": tres, "third_nodes": tnodes,
            "third_cap": tcap, "third_pair": "identical",
            "two_impl": gres == tres,
        })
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
         "epistemic state: standard 11x11 empty board UNKNOWN; 19 roots, two-stone root {60,27}, third move {100,108}, S2 and all closure classes (34263 included) remain UNKNOWN at every point of this kit. No verdict is consumed by this verification; all rows remain adoption-pending scratch; WIN/LOSS adjudication belongs to the chain owner; nodes/wall_s are df-pn bookkeeping.")

    print("ALL PASS" if fails == 0 else "FAILURES: %d" % fails)
    print("rc=0" if fails == 0 else "rc=1")
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
