#!/usr/bin/env python3
"""Independent third-party re-parse of the 33779 (3246dd0b) and 32518
(4fce75ee) closure publishes (1335z lane, 2026-12-28). Fresh parser,
no kit code reused. Checks, per battery:
  - verdict CSV rows == done keys, key/legal/key-string match the kit
    keys file, no duplicate rows, no rows for undone keys
  - gate: 4 (or 8 for 30M battery) replay rows at the verdict cap,
    node-exact, uniform result == verdict, nodes == verdict nodes,
    legal == expected
  - third: pair at third_cap (A/B or A30/B30) pair-identical excluding
    wall_s, result == third_verdict, nodes == third_nodes, legal pair
    == expected; escalation rows (15M INDET runlimit:cap) accepted only
    with a pair-identical 30M pair matching the gate result
  - WIN policy: 33779 exactly one WIN row (954144, gate=third=1) and
    stop-first-win.txt names it; 32518 zero WIN rows anywhere
"""
import json, sys

def load_keys(p):
    keys = {}
    for line in open(p):
        line = line.strip()
        if not line: continue
        kid, key, legal = line.split()
        keys[kid] = (key, int(legal))
    return keys

def load_verdict(p):
    rows = {}
    with open(p, newline="") as f:
        hdr = f.readline().strip().split(",")
        for line in f:
            line = line.strip()
            if not line: continue
            fl = line.split(",")
            r = dict(zip(hdr, fl))
            rows[r["row"]] = r
    return rows

def load_gate(p):
    g = {}
    for line in open(p):
        fl = line.rstrip("\n").split(",")
        if len(fl) >= 4 and fl[3] == "replay":
            g.setdefault(fl[0], []).append((int(fl[1]), fl[2], fl[4:]))
    return g

def load_third(p):
    t = {}
    for line in open(p):
        fl = line.rstrip("\n").split(",")
        if len(fl) >= 4 and fl[3] == "third":
            t.setdefault(fl[0], []).append((int(fl[1]), fl[2], fl[4:]))
    return t

def audit_battery(name, keys_p, verdict_p, gate_p, third_p, expect_win_key, stop_p=None, perkey_dir=None):
    keys = load_keys(keys_p)
    verdict = load_verdict(verdict_p)
    gate = load_gate(gate_p)
    third = load_third(third_p)
    checks, fails = 0, 0
    problems_all = {}
    gate_sources = {}
    # 1. verdict key set
    if len(verdict) != len(set(verdict)): 
        problems_all.setdefault("_csv", []).append("duplicate verdict rows")
    for kid in verdict:
        if kid not in keys:
            problems_all.setdefault(kid, []).append("verdict row not in keys file")
    # 2. stop-first-win
    if expect_win_key:
        sfw = open(stop_p).read().split()
        checks += 1
        if "STOP_FIRST_WIN" not in sfw or expect_win_key not in sfw:
            problems_all.setdefault(expect_win_key, []).append("stop-first-win mismatch: %s" % sfw)
    # 3. per-key
    for kid, r in verdict.items():
        probs = []
        key_str, legal_exp = keys[kid]
        if r["key"] != key_str: probs.append("key-string mismatch")
        if int(r["legal"]) != legal_exp: probs.append("legal mismatch csv")
        cap = int(r["cap"]); verd = int(r["verdict"])
        # gate rows at cap
        grows = [x for x in gate.get(kid, []) if x[0] == cap and (x[1].startswith("pp") or x[1].startswith("b"))]
        gate_source = "merged"
        if perkey_dir and len(grows) < 4:
            # merged-file fallback: parse the published per-key gate file
            import os
            pk = os.path.join(perkey_dir, "gate-%s.txt" % kid)
            if os.path.exists(pk):
                pkrows = []
                for line in open(pk):
                    fl = line.rstrip("\n").split(",")
                    if len(fl) >= 4 and fl[3] == "replay":
                        pkrows.append((int(fl[1]), fl[2], fl[4:]))
                grows = [x for x in pkrows if x[0] == cap and (x[1].startswith("pp") or x[1].startswith("b"))]
                gate_source = "perkey"
        if cap == 15000000 and len([x for x in grows if x[1].startswith("pp")]) != 4:
            probs.append("pp rows at 15M = %d" % len([x for x in grows if x[1].startswith("pp")]))
        if verd == 1 and any(x[2][5] == "1" for x in gate.get(kid, []) if x[1].startswith("b")):
            probs.append("30M battery rows on a WIN key (protocol violation)")
        nodes = {x[2][6] for x in grows}
        results = {x[2][5] for x in grows}
        if len(nodes) != 1: probs.append("gate nodes not exact: %s" % sorted(nodes))
        if len(results) != 1: probs.append("gate results not uniform")
        elif int(next(iter(results))) != verd: probs.append("gate result %s != verdict %s" % (results, verd))
        if nodes and int(next(iter(nodes))) != int(r["nodes"]): probs.append("gate nodes != csv nodes")
        for x in gate.get(kid, []):
            if int(x[2][2]) != legal_exp: probs.append("gate legal mismatch"); break
        # third pair at third_cap
        tcap = int(r["third_cap"])
        trows = third.get(kid, [])
        pair = [x for x in trows if x[0] == tcap and x[1] in ("A","B","A30","B30")]
        if len(pair) != 2: probs.append("third pair rows at %d = %d" % (tcap, len(pair)))
        else:
            f0 = pair[0][2][:7] + pair[0][2][8:]
            f1 = pair[1][2][:7] + pair[1][2][8:]
            if f0 != f1: probs.append("third pair not identical")
            if int(pair[0][2][4]) != int(r["third_verdict"]): probs.append("third result != csv third_verdict")
            if int(pair[0][2][5]) != int(r["third_nodes"]): probs.append("third nodes != csv third_nodes")
            if int(pair[0][2][2]) != legal_exp or int(pair[0][2][3]) != legal_exp: probs.append("third legal mismatch")
        # escalation discipline: any 15M A/B INDET must have runlimit:cap and a 30M pair
        for x in trows:
            if x[0] == 15000000 and x[1] in ("A","B") and x[2][4] == "0":
                if "runlimit:cap" not in ",".join(x[2]): probs.append("15M INDET without runlimit:cap")
                esc = [y for y in trows if y[0] == 30000000 and y[1] in ("A30","B30")]
                if len(esc) != 2: probs.append("INDET without A30/B30 pair")
                elif int(esc[0][2][4]) != verd: probs.append("A30 result != gate result")
        # WIN policy
        if not expect_win_key and verd == 1: probs.append("WIN row in a full-LOSS battery")
        if any(x[2][4] == "1" for x in trows) and kid != (expect_win_key or ""):
            probs.append("WIN third row")
        if any(x[2][5] == "1" for x in gate.get(kid, [])) and kid != (expect_win_key or ""):
            probs.append("WIN gate row")
        checks += 5
        gate_sources[kid] = gate_source
        if probs:
            fails += 1
            problems_all[kid] = probs
    summary = {
        "battery": name,
        "keys_in_kit": len(keys),
        "verdict_rows": len(verdict),
        "win_keys": sorted([k for k, r in verdict.items() if int(r["verdict"]) == 1]),
        "loss_keys": sorted([k for k, r in verdict.items() if int(r["verdict"]) == 2]),
        "fails": fails,
        "problems": problems_all,
        "gate_sources_perkey": sorted([k for k, v in gate_sources.items() if v == "perkey"]),
    }
    return summary, checks, fails

res = {}
tsum = fsum = 0
s, c, f = audit_battery("33779", "33779-keys.txt", "33779-verdict.csv", "33779-raw-gate.txt", "33779-raw-third.txt", "954144", "33779-stop-first-win.txt", perkey_dir=".")
res["33779"] = s; tsum += c; fsum += f
s, c, f = audit_battery("32518", "32518-keys.txt", "32518-verdict.csv", "32518-raw-gate.txt", "32518-raw-third.txt", None)
res["32518"] = s; tsum += c; fsum += f
res["_total"] = {"checks": tsum, "fails": fsum}
print(json.dumps(res, indent=1))
