#!/usr/bin/env python3
"""Independent third-party xcheck of the n11-33069 battery TERMINAL CLOSURE (0926z kit).

1620z long-term lane, 2026-12-29. NOT the closure author (1700z lane, takeover11 r17).
Scratch parser: no kit scripts are imported or executed; all parsing logic below
was written from scratch against the raw file formats. The kit was bridged from
main with per-file git-blob-SHA1 verification (270/270 byte-exact) before this run.

Checks X1..X15 (see NOTES.md). Verdict semantics: result codes are the engine's
own (0=INDET budget-exhaust, 1=WIN, 2=LOSS); this xcheck does NOT consume
verdicts and does NOT adjudicate WIN/LOSS - it only re-derives the closure
bookkeeping from the published raws. 11x11 remains UNKNOWN.

Usage: python3 xcheck_33069_closure.py <bridge_dir>
"""
import hashlib
import os
import re
import sys

PASS = 0
FAIL = 0
FAILURES = []


def check(name, cond, detail=""):
    global PASS, FAIL
    if cond:
        PASS += 1
        print(f"PASS {name} {detail}")
    else:
        FAIL += 1
        FAILURES.append((name, detail))
        print(f"FAIL {name} {detail}")


def main():
    bridge = sys.argv[1] if len(sys.argv) > 1 else "bridge"
    raw = os.path.join(bridge, "output", "raw")

    # ---------- load keys file ----------
    keys = {}  # rowid -> (canonical, legal)
    with open(os.path.join(bridge, "input", "keys-33069.txt")) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = line.split()
            keys[parts[0]] = (parts[1], int(parts[2]))
    check("X1a-keysfile-62", len(keys) == 62, f"n={len(keys)}")

    # ---------- load CSV ----------
    csv = {}
    with open(os.path.join(bridge, "output", "costchild-verdict-33069.csv"), newline="") as f:
        header = f.readline().strip()
        check("X6a-csv-header", header == "row,key,legal,cap,verdict,nodes,third_verdict,third_nodes,third_cap,third_pair", header)
        for line in f:
            line = line.strip()
            if not line:
                continue
            p = line.split(",")
            csv[p[0]] = {
                "key": p[1], "legal": int(p[2]), "cap": int(p[3]), "verdict": int(p[4]),
                "nodes": int(p[5]), "tverdict": int(p[6]), "tnodes": int(p[7]),
                "tcap": int(p[8]), "tpair": p[9],
            }
    check("X1b-csv-62", len(csv) == 62, f"n={len(csv)}")
    check("X1c-keyset-equal", set(keys) == set(csv), "")
    check("X1d-unique", len(set(keys)) == 62 and len(set(csv)) == 62, "")
    for rid in keys:
        check(f"X1e-canonical-{rid}", keys[rid][0] == csv[rid]["key"], f"{keys[rid][0]} vs {csv[rid]['key']}")

    battery = sorted(r for r in csv if csv[r]["cap"] == 30000000)
    standard = sorted(r for r in csv if csv[r]["cap"] == 15000000)
    check("X10a-battery-count", len(battery) == 3, f"battery={battery}")

    # ---------- per-key gate files ----------
    gate_rows = {}  # (rid, cap, phase) -> replay row tuple
    for rid in keys:
        path = os.path.join(raw, f"gate-{rid}.txt")
        rows = []
        cur_phase = None
        with open(path) as f:
            for line in f:
                line = line.rstrip("\n")
                p = line.split(",")
                if len(p) >= 4 and p[3] == "replay":
                    rows.append({
                        "cap": int(p[1]), "phase": p[2], "order": int(p[4]),
                        "stones": int(p[5]), "legal": int(p[6]), "is_or": int(p[7]),
                        "budget": int(p[8]), "result": int(p[9]), "nodes": int(p[10]),
                        "key_lo": p[12], "key_hi": p[13],
                    })
        # X2: structure
        phases = [r["phase"] for r in rows]
        check(f"X2a-gate-phases-{rid}", phases == ["pp1", "pp2", "pp3", "pp4"] or
              (phases == ["pp1", "pp2", "pp3", "pp4", "b1", "b2", "b3", "b4"] and rid in battery),
              f"{phases}")
        pp = rows[:4]
        nodes_pp = {r["nodes"] for r in pp}
        res_pp = {r["result"] for r in pp}
        check(f"X2b-gate-pp-nodeexact-{rid}", len(nodes_pp) == 1 and len(res_pp) == 1,
              f"nodes={nodes_pp} res={res_pp}")
        check(f"X2c-gate-pp-budget-{rid}", all(r["budget"] == 15000000 and r["cap"] == 15000000 for r in pp), "")
        check(f"X15a-gate-keylo-{rid}", all(f"{r['key_lo']}:{r['key_hi']}" == keys[rid][0] for r in rows), "")
        check(f"X2d-gate-legal-{rid}", all(r["legal"] == keys[rid][1] for r in rows), "")
        if rid in battery:
            check(f"X2e-gate-pp-indet-{rid}", res_pp == {0} and nodes_pp == {15000000},
                  f"res={res_pp} nodes={nodes_pp}")
            bb = rows[4:]
            nodes_b = {r["nodes"] for r in bb}
            res_b = {r["result"] for r in bb}
            check(f"X2f-gate-b-nodeexact-{rid}", len(nodes_b) == 1 and len(res_b) == 1, f"{nodes_b} {res_b}")
            check(f"X2g-gate-b-loss-{rid}", res_b == {2}, f"res={res_b}")
            check(f"X2h-gate-b-budget-{rid}", all(r["budget"] == 30000000 and r["cap"] == 30000000 for r in bb), "")
            check(f"X6b-csv-nodes-{rid}", csv[rid]["nodes"] == bb[0]["nodes"],
                  f"csv={csv[rid]['nodes']} raw={bb[0]['nodes']}")
        else:
            check(f"X2i-gate-pp-loss-{rid}", res_pp == {2}, f"res={res_pp}")
            check(f"X2j-gate-pp-clean-{rid}", nodes_pp.pop() < 15000000, "")
            check(f"X6b-csv-nodes-{rid}", csv[rid]["nodes"] == pp[0]["nodes"],
                  f"csv={csv[rid]['nodes']} raw={pp[0]['nodes']}")
        for r in rows:
            gate_rows[(rid, r["cap"], r["phase"])] = r

    # ---------- per-key third files ----------
    third_rows = {}  # rid -> list of rows
    for rid in keys:
        path = os.path.join(raw, f"third-{rid}.txt")
        rows = []
        with open(path) as f:
            for line in f:
                line = line.rstrip("\n")
                p = line.split(",")
                if len(p) >= 15 and p[3] == "third":
                    rows.append({
                        "cap": int(p[1]), "impl": p[2], "stones": int(p[5]),
                        "legal1": int(p[6]), "legal2": int(p[7]), "result": int(p[8]),
                        "nodes": int(p[9]), "tt": int(p[10]), "key_lo": p[12],
                        "key_hi": p[13], "status": p[14] if len(p) > 14 else "",
                    })
        check(f"X3a-third-ab-{rid}", [r["impl"] for r in rows] == ["A", "B"], "")
        a, b = rows[0], rows[1]
        check(f"X3b-third-pair-identical-{rid}", a["result"] == b["result"] and a["nodes"] == b["nodes"],
              f"A={a['result']}/{a['nodes']} B={b['result']}/{b['nodes']}")
        check(f"X3c-third-loss-{rid}", a["result"] == 2, f"res={a['result']}")
        check(f"X3d-third-clean-{rid}", a["status"] == "clean" and b["status"] == "clean", a["status"])
        check(f"X3e-third-legal-{rid}", a["legal1"] == keys[rid][1] and a["legal2"] == keys[rid][1], "")
        check(f"X15b-third-keylo-{rid}", f"{a['key_lo']}:{a['key_hi']}" == keys[rid][0], "")
        exp_cap = 30000000 if rid in battery else 15000000
        check(f"X3f-third-cap-{rid}", a["cap"] == exp_cap and csv[rid]["tcap"] == exp_cap, f"cap={a['cap']}")
        check(f"X6c-csv-tnodes-{rid}", csv[rid]["tnodes"] == a["nodes"],
              f"csv={csv[rid]['tnodes']} raw={a['nodes']}")
        check(f"X6d-csv-tpair-{rid}", csv[rid]["tpair"] == "identical", csv[rid]["tpair"])
        check(f"X6e-csv-tverdict-{rid}", csv[rid]["tverdict"] == 2 == a["result"], "")
        third_rows[rid] = rows

    # ---------- X4 two-impl concordance + X5 LOSS-only ----------
    for rid in keys:
        gate_final = 2  # established above (battery b-rows or pp rows)
        third_res = third_rows[rid][0]["result"]
        check(f"X4-concordance-{rid}", gate_final == third_res == csv[rid]["verdict"] == 2, "")
    # no WIN anywhere in per-key raws
    win_found = []
    for (rid, cap, phase), r in gate_rows.items():
        if r["result"] == 1:
            win_found.append(("gate", rid, phase))
    for rid, rows in third_rows.items():
        for r in rows:
            if r["result"] == 1:
                win_found.append(("third", rid, r["impl"]))
    check("X5-no-win-perkey", not win_found, f"{win_found[:5]}")
    check("X5b-all-loss-csv", all(csv[r]["verdict"] == 2 for r in csv), "")

    # ---------- X8 done markers ----------
    for rid in keys:
        path = os.path.join(raw, f"done-{rid}.txt")
        with open(path) as f:
            txt = f.read().strip()
        m = re.match(r"^KEY_DONE (\S+) capres=(\d+) res15=(\d) \S+$", txt)
        check(f"X8a-done-format-{rid}", bool(m), txt)
        if not m:
            continue
        check(f"X8b-done-id-{rid}", m.group(1) == rid, "")
        if rid in battery:
            check(f"X8c-done-battery-{rid}", m.group(2) == "30000000" and m.group(3) == "0", txt)
        else:
            check(f"X8c-done-standard-{rid}", m.group(2) == "15000000" and m.group(3) == "2", txt)

    # ---------- X9 legal files ----------
    for rid in keys:
        path = os.path.join(raw, f"legal-{rid}.txt")
        with open(path) as f:
            line = f.readline().rstrip("\n")
        p = line.split(",")
        # third,<id>,5,-1,<legal>,0,<result>,0,<wall>,lo,hi,runlimit:cap,...
        check(f"X9a-legal-row-{rid}", p[0] == "third" and p[1] == rid and p[11] == "runlimit:cap", line[:80])
        check(f"X9b-legal-count-{rid}", int(p[4]) == keys[rid][1] == csv[rid]["legal"], "")
        check(f"X9c-legal-result-{rid}", int(p[6]) == 2, p[6])
        check(f"X15c-legal-keylo-{rid}", f"{p[9]}:{p[10]}" == keys[rid][0], "")

    # ---------- X7 k18cal pins ----------
    kgate = []
    with open(os.path.join(raw, "raw-k18cal-gate.txt")) as f:
        for line in f:
            p = line.rstrip("\n").split(",")
            if len(p) >= 4 and p[3] == "replay":
                kgate.append(p)
    check("X7a-kgate-nonempty", len(kgate) >= 2, f"n={len(kgate)}")
    check("X7b-kgate-pin", all(int(p[10]) == 2794769 and int(p[9]) == 2 for p in kgate),
          f"n={len(kgate)} nodes={sorted({int(p[10]) for p in kgate})}")
    kthird = []
    with open(os.path.join(raw, "raw-k18cal-third.txt")) as f:
        for line in f:
            p = line.rstrip("\n").split(",")
            if len(p) >= 4 and p[3] == "third":
                kthird.append(p)
    check("X7c-kthird-count", len(kthird) == 15, f"n={len(kthird)}")
    check("X7d-kthird-pin", all(int(p[9]) == 3206199 and int(p[10]) == 1825665 and p[14] == "clean" and int(p[8]) == 2
                                for p in kthird), "")
    check("X7e-kthird-ttoverwrites", all(p[16].split("=")[1] == "66792" for p in kthird), "")

    # ---------- X11 merge reconstruction ----------
    merged_gate = []
    with open(os.path.join(raw, "raw-gate-passes.txt")) as f:
        lines = f.readlines()
    n_replay = 0
    for line in lines:
        p = line.rstrip("\n").split(",")
        if len(p) >= 4 and p[3] == "replay":
            n_replay += 1
            merged_gate.append((p[0], int(p[1]), p[2], int(p[9]), int(p[10])))
    check("X11a-merged-gate-260", n_replay == 260, f"n={n_replay}")
    perkey_gate = []
    for (rid, cap, phase), r in gate_rows.items():
        perkey_gate.append((str(rid), cap, phase, r["result"], r["nodes"]))
    check("X11b-merged-gate-set", sorted(merged_gate) == sorted(perkey_gate),
          f"diff={len(set(merged_gate) ^ set(perkey_gate))}")
    # structure: 4 lines per replay row (2 comments + replay + done)
    check("X11c-merged-gate-lines", len(lines) == 4 * n_replay, f"lines={len(lines)}")
    # merged file completeness (the 62f20f97 fixup re-push): byte size
    size = os.path.getsize(os.path.join(raw, "raw-gate-passes.txt"))
    check("X11d-merged-gate-size", size == 93750, f"size={size}")

    merged_third = []
    with open(os.path.join(raw, "raw-third.txt")) as f:
        tlines = f.readlines()
    for line in tlines:
        p = line.rstrip("\n").split(",")
        if len(p) >= 4 and p[3] == "third":
            merged_third.append((p[0], int(p[1]), p[2], int(p[8]), int(p[9])))
    perkey_third = []
    for rid, rows in third_rows.items():
        for r in rows:
            perkey_third.append((str(rid), r["cap"], r["impl"], r["result"], r["nodes"]))
    check("X11e-merged-third-124", len(merged_third) == 124, f"n={len(merged_third)}")
    check("X11f-merged-third-set", sorted(merged_third) == sorted(perkey_third),
          f"diff={len(set(merged_third) ^ set(perkey_third))}")
    # no WIN in merged files; result=0 (INDET budget-exhaust) allowed only for
    # the 3 battery keys' pp rows @15M (12 rows), which the b1-b4 @30M rows resolve.
    wins = [t for t in merged_gate + merged_third if t[3] == 1]
    check("X5c-no-win-merged", not wins, f"{wins[:5]}")
    indet = [t for t in merged_gate if t[3] == 0]
    battery_ids = set(battery)
    check("X5d-merged-indet-only-battery-pp",
          len(indet) == 12 and all(t[0] in battery_ids and t[2].startswith("pp") and t[1] == 15000000 for t in indet),
          f"n={len(indet)}")

    # ---------- X12 MANIFEST-sha256 ----------
    # The MANIFEST was written at stake time (0926z). claim.md / battery-log.md are
    # appended by every ck commit and the raw-k18cal files accumulate bracket runs,
    # so those 4 are expected to be MANIFEST-stale. Static files must match exactly.
    man_path = os.path.join(bridge, "MANIFEST-sha256")
    static_ok, static_bad, stale = 0, [], []
    MUTABLE = {"claim.md", "output/battery-log.md", "output/raw/raw-k18cal-gate.txt",
               "output/raw/raw-k18cal-third.txt"}
    with open(man_path) as f:
        for line in f:
            parts = line.split()
            if len(parts) != 2:
                continue
            sha, rel = parts
            if rel == "MANIFEST-sha256":
                continue  # placeholder convention (sha256 of empty)
            fp = os.path.join(bridge, rel)
            if not os.path.exists(fp):
                static_bad.append((rel, "missing"))
                continue
            h = hashlib.sha256(open(fp, "rb").read()).hexdigest()
            if h == sha:
                static_ok += 1
            elif rel in MUTABLE:
                stale.append(rel)
            else:
                static_bad.append((rel, f"{h[:12]}!={sha[:12]}"))
    check("X12a-manifest-static", static_ok == 11 and not static_bad,
          f"ok={static_ok} bad={static_bad}")
    check("X12b-manifest-stale-mutable", sorted(stale) == sorted(MUTABLE),
          f"stale={sorted(stale)}")

    # ---------- X13 audit-closure log ----------
    audit = []
    with open(os.path.join(raw, "audit-closure-1700z.log")) as f:
        for line in f:
            m = re.match(r"^PASS (\d+) capres=(\d+) res15=(\d) result=(\d) nodes=(\d+)", line.strip())
            if m:
                audit.append(m)
    check("X13a-audit-62", len(audit) == 62, f"n={len(audit)}")
    audit_bad = []
    for m in audit:
        rid = m.group(1)
        if rid not in csv:
            audit_bad.append((rid, "unknown"))
            continue
        exp_nodes = csv[rid]["nodes"]
        if int(m.group(5)) != exp_nodes or int(m.group(4)) != 2:
            audit_bad.append((rid, f"nodes {m.group(5)} vs {exp_nodes}"))
    check("X13b-audit-consistent", not audit_bad, f"{audit_bad[:5]}")

    # ---------- X14 battery-log / claim closure statement ----------
    with open(os.path.join(bridge, "output", "battery-log.md")) as f:
        blog = f.read()
    m = re.search(r"(\d+)/62", blog[-3000:])
    check("X14a-battery-log-62", "62/62" in blog[-3000:], "")
    with open(os.path.join(bridge, "claim.md")) as f:
        claim = f.read()
    check("X14b-claim-closure", "TERMINAL" in claim or "closure" in claim.lower(), "")

    print()
    print(f"TOTAL PASS={PASS} FAIL={FAIL}")
    if FAILURES:
        print("FAILURES:")
        for name, detail in FAILURES[:40]:
            print(f"  {name}: {detail}")
    sys.exit(1 if FAIL else 0)


if __name__ == "__main__":
    main()
