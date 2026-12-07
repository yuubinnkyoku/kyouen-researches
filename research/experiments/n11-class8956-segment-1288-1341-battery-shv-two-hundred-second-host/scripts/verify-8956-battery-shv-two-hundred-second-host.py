#!/usr/bin/env python3
# Second-host verification of the 198th kit (class-8956 segment 1288-1341
# battery, 54 rows). Re-derives every published aggregate from the raw
# transcripts in the mirrored kit without re-running any search.
#
# Usage: verify-8956-battery-shv-two-hundred-second-host.py <mirror-198> [--write-json]
#
# <mirror-198> is a byte-exact mirror of
# research/experiments/n11-class8956-segment-1288-1341-battery-one-hundred-ninety-eighth-host/
# (MANIFEST-sha256 gate enforces this). With --write-json the re-derivation
# record is (re)written to <kit>/output/rederivation-data.json; without it the
# existing file is compared byte-exact (gate 4.1).
import hashlib
import json
import os
import re
import sys

fails = 0
PASS_LINES = []


def gate(name, ok, detail=""):
    global fails
    line = "[%s] %s  %s" % (name, "PASS" if ok else "FAIL", detail)
    print(line)
    PASS_LINES.append(line)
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


def main():
    mirror = sys.argv[1].rstrip("/")
    write_json = "--write-json" in sys.argv
    kit = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    jpath = os.path.join(kit, "output", "rederivation-data.json")

    # ---- [0.1] own kit layout ----
    kit_files = [
        os.path.join(kit, "README.md"),
        os.path.join(kit, "MANIFEST-sha256"),
        os.path.join(kit, "scripts", "verify-8956-battery-shv-two-hundred-second-host.py"),
        os.path.join(kit, "output", "second-host-verification.txt"),
        jpath,
    ]
    gate("0.1", all(os.path.isfile(p) for p in kit_files),
         "own kit layout (5 files)")

    # ---- [1.1] mirror layout ----
    expected = (["MANIFEST-sha256", "README.md", "queue.txt"] +
                ["input/k18.input.csv", "input/rows1288-1341-facts.txt"] +
                ["input/r%d.input.csv" % r for r in range(1288, 1342)] +
                ["output/lane8956.log", "output/raw-gate-passes.txt",
                 "output/raw-k18cal.txt", "output/raw-third.txt",
                 "output/results-gate-8956.csv", "output/verify-report-8956.txt",
                 "scripts/assemble_lane8956.py", "scripts/consolidate_lane8956.py",
                 "scripts/gen_manifest.py", "scripts/lane8956.sh"])
    present = all(os.path.isfile(os.path.join(mirror, e)) for e in expected)
    n_all = sum(len([f for f in fs if f != "."]) for _, _, fs in os.walk(mirror))
    gate("1.1", present and n_all == 69, "mirror layout 69 files (found %d)" % n_all)

    # ---- [1.2] MANIFEST sha256 68/68 ----
    man_path = os.path.join(mirror, "MANIFEST-sha256")
    man_ok = 0
    man_entries = []
    for ln in read_lines(man_path):
        h, rel = ln.split(None, 1)
        rel = rel.strip()
        man_entries.append((h, rel))
        fp = os.path.join(mirror, rel)
        if os.path.isfile(fp) and sha256_file(fp) == h:
            man_ok += 1
    readme_hash = sha256_file(os.path.join(mirror, "README.md"))
    readme_ok = readme_hash == "e3c4b31efb3be02eb414e8360e52fa11ccc651e721c008652d02d56b2aefab38"
    gate("1.2", man_ok == 68 and len(man_entries) == 68 and readme_ok,
         "MANIFEST-sha256 68/68 exact (README pinned hash exact)")

    # ---- [1.3] MANIFEST self-hash ----
    man_self = sha256_file(man_path)
    gate("1.3", man_self == "3d553d3575dca918911c750ffbf4357d49108e34252d570adb8d06e18ecab7e2",
         "MANIFEST self-hash pinned (%s)" % man_self[:16])

    # ---- [2.1] k18cal transcripts ----
    kc = read_lines(os.path.join(mirror, "output", "raw-k18cal.txt"))
    kc_pp = [ln.split(",") for ln in kc if ",replay," in ln]
    kc_third = [ln.split(",") for ln in kc if ",third,third,k18cal," in ln]
    kc_ok = (len(kc) == 9 and len(kc_pp) == 2 and len(kc_third) == 1)
    for f in kc_pp:
        if ",".join(f[6:11]) != "88,0,15000000,2,2794769":
            kc_ok = False
    kc_third_fields = ",".join(kc_third[0][3:11]) if kc_third else ""
    if kc_third_fields != "third,k18cal,5,88,88,2,3206199,1825665":
        kc_ok = False
    k18in = read_lines(os.path.join(mirror, "input", "k18.input.csv"))
    if k18in != ["target,0,5,1152921504606848033,268435456,88,0,0,0,0,0"]:
        kc_ok = False
    gate("2.1", kc_ok, "k18cal 2-pass exact 88,0,15000000,2,2794769 + third prefix; k18 input pin")

    # ---- facts ----
    facts = {}
    facts_ok = True
    for ln in read_lines(os.path.join(mirror, "input", "rows1288-1341-facts.txt")):
        f = ln.split(",")
        if len(f) != 3:
            facts_ok = False
            continue
        facts[int(f[0])] = (f[1], int(f[2]))

    # ---- [2.2] gate transcripts ----
    gp = read_lines(os.path.join(mirror, "output", "raw-gate-passes.txt"))
    gate_rows = {}
    gp_ok = len(gp) == 864
    for ln in gp:
        f = ln.split(",")
        row = int(f[0][1:] if f[0].startswith("r") else f[0])
        if f[3] == "replay":
            gate_rows.setdefault(row, {})[f[2]] = f
    per_ok = True
    for r in range(1288, 1342):
        passes = gate_rows.get(r, {})
        if len(passes) != 4 or set(passes.keys()) != {"pp1", "pp2", "pp3", "pp4"}:
            per_ok = False
            continue
        ref = passes["pp1"]
        node_fields = ",".join(ref[6:11])  # legal,is_or,budget,result,nodes
        for pp, f in passes.items():
            if ",".join(f[6:11]) != node_fields:
                per_ok = False
        key, legal = facts.get(r, ("?", -1))
        klo, khi = key.split(":")
        if not (ref[6] == str(legal) and ref[12] == klo and ref[13] == khi and ref[8] == "15000000"):
            per_ok = False
    gate("2.2", gp_ok and per_ok and len(gate_rows) == 54,
         "gate transcripts 864 lines, 54 rows x 4 passes node-exact, keys/legal vs facts 54/54")

    # ---- [2.3] third transcripts ----
    tp = read_lines(os.path.join(mirror, "output", "raw-third.txt"))
    third_rows = {}
    tp_ok = len(tp) == 108
    for ln in tp:
        f = ln.split(",")
        third_rows.setdefault(int(f[0][1:] if f[0].startswith("r") else f[0]), {})[f[2]] = f
    ab_ok = True
    for r in range(1288, 1342):
        d = third_rows.get(r, {})
        if set(d.keys()) != {"A", "B"}:
            ab_ok = False
            continue
        a, b = d["A"], d["B"]
        for i in range(len(a)):
            if i in (2, 11):  # A/B tag, wallS
                continue
            if a[i] != b[i]:
                ab_ok = False
        key, legal = facts.get(r, ("?", -1))
        klo, khi = key.split(":")
        if not (a[6] == str(legal) and a[7] == str(legal) and a[12] == klo and a[13] == khi
                and a[1] == "15000000" and a[14] == "clean"):
            ab_ok = False
    gate("2.3", tp_ok and ab_ok and len(third_rows) == 54,
         "third transcripts 108 lines, A/B node-identical 54/54 (wallS excluded), keys/legal vs facts")

    # ---- [2.4] two-implementation agreement ----
    agree = 0
    for r in range(1288, 1342):
        g = gate_rows[r]["pp1"]
        t = third_rows[r]["A"]
        if g[9] == t[8]:
            agree += 1
    gate("2.4", agree == 54, "two-implementation agreement 54/54 (gate verdict == third verdict)")

    # ---- [2.5] results CSV byte re-derivation ----
    csv_expected = ["row,key,legal,cap,verdict,nodes,third_verdict,third_nodes,third_cap,third_pair"]
    for r in range(1288, 1342):
        g = gate_rows[r]["pp1"]
        t = third_rows[r]["A"]
        key, legal = facts[r]
        csv_expected.append("%s,%s,%s,15000000,%s,%s,%s,%s,15000000,identical" % (
            r, key, legal, g[9], g[10], t[8], t[9]))
    csv_published = read_lines(os.path.join(mirror, "output", "results-gate-8956.csv"))
    gate("2.5", csv_published == csv_expected,
         "results-gate-8956.csv re-derivation byte-exact (%d lines)" % len(csv_published))

    # ---- [2.6] verify-report re-derivation ----
    win_rows = [r for r in range(1288, 1342) if gate_rows[r]["pp1"][9] == "1"]
    loss = sum(1 for r in range(1288, 1342) if gate_rows[r]["pp1"][9] == "2")
    indef = sum(1 for r in range(1288, 1342) if gate_rows[r]["pp1"][9] not in ("1", "2"))
    vr_expected = [
        "rows_total=54 measured=54 pending=0",
        "win=%d loss=%d indef=%d" % (len(win_rows), loss, indef),
        "win_rows=[%s]" % ", ".join(str(r) for r in win_rows),
        "indef_rows=[]",
        "pending_rows=[]",
        "two_impl_measured=54 agree=%d" % agree,
        "BAD=0",
    ]
    vr_published = read_lines(os.path.join(mirror, "output", "verify-report-8956.txt"))
    dupkey_line = ("dupkey cross-check: intra 0; cross vs rows 1..1287 = 0 "
                   "(string-compared, machine-checked at prep 2026-12-07 and "
                   "re-checkable via the awk one-liner in the lane README)")
    vr_ok = dupkey_line in vr_published
    for el in vr_expected:
        if el not in vr_published:
            vr_ok = False
    gate("2.6", vr_ok and len(win_rows) == 3 and win_rows == [1292, 1321, 1332] and loss == 51 and indef == 0,
         "verify-report re-derivation field-exact (win=3 loss=51 indef=0, win_rows pinned)")

    # ---- [2.7] bookkeeping sums ----
    gate_sum = sum(int(gate_rows[r]["pp1"][10]) for r in range(1288, 1342))
    third_sum = sum(int(third_rows[r]["A"][9]) for r in range(1288, 1342))
    gate("2.7", gate_sum == 304834840 and third_sum == 352512952,
         "bookkeeping sums exact (gate %d, third %d)" % (gate_sum, third_sum))

    # ---- [2.8] WIN rows vs README pins ----
    win_pins = {
        1292: ("1153484729438175232:1040", 82, 4296620, 4902153),
        1321: ("1152921779484753920:1048", 80, 9512876, 11198331),
        1332: ("1152921779484753920:1072", 76, 8241616, 9555487),
    }
    win_ok = win_rows == [1292, 1321, 1332]
    for r, (key, legal, gnodes, tnodes) in win_pins.items():
        g = gate_rows[r]["pp1"]
        t = third_rows[r]["A"]
        if not (g[9] == "1" and t[8] == "1" and int(g[10]) == gnodes and int(t[9]) == tnodes
                and facts[r][0] == key and facts[r][1] == legal):
            win_ok = False
    gate("2.8", win_ok, "WIN rows r1292/r1321/r1332 node-exact vs README pins (gate+third nodes, key, legal)")

    # ---- [2.9] r1331 restoration record ----
    g31 = gate_rows[1331]
    t31 = third_rows[1331]["A"]
    r1331_ok = (
        all(",".join(g31[pp][6:11]) == "97,0,15000000,2,5651361" for pp in ("pp1", "pp2", "pp3", "pp4"))
        and g31["pp1"][11] == "28"
        and t31[8] == "2" and t31[9] == "6635096"
        and third_rows[1331]["B"][9] == "6635096")
    gate("2.9", r1331_ok,
         "r1331 restoration: pp1 wall_s=28, 4/4 node-exact 97,0,15000000,2,5651361, third 2 @ 6,635,096")

    # ---- [2.10] r1324 duplicate-overwrite record ----
    t24 = third_rows[1324]
    r1324_ok = (t24["A"][11] == "67.59" and t24["B"][11] == "69.61"
                and t24["A"][9] == t24["B"][9] and t24["A"][8] == t24["B"][8]
                and ",".join(gate_rows[1324]["pp1"][6:11]) == "99,0,15000000,2,8034775")
    gate("2.10", r1324_ok,
         "r1324 duplicate-overwrite record: third wallS 67.59/69.61, node fields identical, gate 99,0,15000000,2,8034775")

    # ---- [3.1] lane log ----
    log = read_lines(os.path.join(mirror, "output", "lane8956.log"))
    banners = [ln for ln in log if "LANE8956_START" in ln]
    pids = [re.search(r"pid=(\d+)", b).group(1) for b in banners]
    pins_ok = all("bin=36542394eb3f7ab0" in b and "third=08ea958ff59c3234" in b for b in banners)
    log_gate = {}
    log_third = {}
    log_start = {}
    skips = 0
    done_line = False
    for ln in log:
        m = re.match(r"^(\d\d:\d\d:\d\d) START r(\d+) key=(\S+) legal=(\d+)$", ln)
        if m:
            log_start.setdefault(int(m.group(2)), []).append((m.group(3), int(m.group(4))))
        m = re.match(r"^\d\d:\d\d:\d\d r(\d+) 15M 4/4 node-exact result=(\d) nodes=(\d+)$", ln)
        if m:
            log_gate[int(m.group(1))] = (m.group(2), int(m.group(3)))
        m = re.match(r"^\d\d:\d\d:\d\d r(\d+) third pair node-identical cap=15000000 result=(\d) nodes=(\d+)$", ln)
        if m:
            log_third[int(m.group(1))] = (m.group(2), int(m.group(3)))
        if "SKIP" in ln:
            skips += 1
        if "LANE8956_DONE" in ln and "14:58:12" in ln:
            done_line = True
    log_ok = (pids == ["4199", "3397", "12513", "372"] and pins_ok
              and len(log_gate) == 54 and len(log_third) == 54 and skips == 90
              and done_line and len(log_start) == 54)
    for r in range(1288, 1342):
        g = gate_rows[r]["pp1"]
        t = third_rows[r]["A"]
        if log_gate.get(r) != (g[9], int(g[10])):
            log_ok = False
        if log_third.get(r) != (t[8], int(t[9])):
            log_ok = False
        key, legal = facts[r]
        if not log_start.get(r) or any(k != key or l != legal for k, l in log_start[r]):
            log_ok = False
    gate("3.1", log_ok,
         "lane log: 4 START banners (pids 4199/3397/12513/372, pins), 54 gate + 54 third lines == transcripts, 54 row STARTs == facts, 90 SKIP, DONE 14:58:12Z")

    # ---- [3.2] queue / facts / inputs ----
    queue = [int(x) for x in read_lines(os.path.join(mirror, "queue.txt"))]
    q_ok = queue == list(range(1288, 1342)) and len(facts) == 54 and facts_ok
    in_ok = 0
    for r in range(1288, 1342):
        f = read_lines(os.path.join(mirror, "input", "r%d.input.csv" % r))
        if len(f) == 1:
            parts = f[0].split(",")
            key, legal = facts[r]
            klo, khi = key.split(":")
            if (parts[0] == "target" and parts[3] == klo and parts[4] == khi
                    and parts[5] == str(legal)):
                in_ok += 1
    gate("3.2", q_ok and in_ok == 54,
         "queue 1288..1341 in order; facts 54 rows; per-row inputs key/legal vs facts 54/54")

    # ---- [3.3] README protocol pins ----
    rd = read(os.path.join(mirror, "README.md"))
    rd_ok = ("36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb" in rd
             and "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998" in rd
             and "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa" in rd)
    gate("3.3", rd_ok, "README protocol pins present (gate binary, third_impl, worklist)")

    # ---- re-derivation record ----
    record = {
        "kit": "n11-class8956-segment-1288-1341-battery-one-hundred-ninety-eighth-host",
        "shv_host": "two-hundred-second",
        "mirror_manifest_sha256": man_self,
        "mirror_files": 69,
        "k18cal": {
            "pp_replay_fields": "88,0,15000000,2,2794769",
            "third_prefix": "third,k18cal,5,88,88,2,3206199,1825665",
        },
        "counts": {
            "rows_total": 54, "measured": 54, "pending": 0,
            "win": len(win_rows), "loss": loss, "indef": indef,
            "win_rows": win_rows, "two_impl_agree": agree,
        },
        "sums": {"gate_nodes": gate_sum, "third_nodes": third_sum},
        "rows": [],
    }
    for r in range(1288, 1342):
        g = gate_rows[r]["pp1"]
        t = third_rows[r]["A"]
        record["rows"].append({
            "row": r, "key": facts[r][0], "legal": facts[r][1],
            "gate_result": int(g[9]), "gate_nodes": int(g[10]),
            "third_result": int(t[8]), "third_nodes": int(t[9]),
            "third_pair": "identical", "two_impl": g[9] == t[8],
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
         "epistemic state: standard 11x11 empty board UNKNOWN; 19 roots, two-stone root {60,27}, third move {100,108}, S2 and all closure classes (8956 included) remain UNKNOWN at every point of this kit. Reproducibility verification only: no verdict consumed, no measurement made; nodes/wall_s are df-pn bookkeeping and WIN/LOSS adjudication is chain-owner only.")

    print("ALL PASS" if fails == 0 else "FAILURES: %d" % fails)
    print("rc=0" if fails == 0 else "rc=1")
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
