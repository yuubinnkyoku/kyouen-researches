#!/usr/bin/env python3
"""Assemble the 8816 win-child measurement into a verdict CSV + audits.

Reads output/raw/ (written by scripts/measure_winkey_8816.sh), checks the
n11 lane protocol invariants for the single key s5_index 313364 (the cost
child of closure class 8816 whose WIN verdict excludes the class under the
ifadopted_r5-family projection), and writes:
  output/winchild-verdict-8816.csv  (results-gate schema, 10 cols, 1 row)
  output/audit-log.txt
  output/summary.json

Naming note (same convention as the 1300z residual5 kit): the CSV uses the
results-gate SCHEMA but is NOT named results-gate-*.csv; its `row` value is
an s5_index, not a probe worklist row. Verdicts are NOT consumed; WIN/LOSS
adjudication is chain-owner only.
"""
import csv
import hashlib
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(os.path.dirname(os.path.dirname(ROOT)))
RAW = os.path.join(ROOT, "output", "raw")

KID = 313364
KEY = "5764607797912141824:65600"
LEGAL = 88
CAP = 15000000
CLASS = 8816
K18 = (1152921504606848033, 268435456)
K18_GATE_PIN = ("88", "0", "15000000", "2", "2794769")
K18_THIRD_PIN = ("k18cal", "5", "88", "88", "2", "3206199", "1825665")

WORKLIST = os.path.join(REPO, "research/experiments/n11-ifadopted-r5-reprojection-1300z-20261218/output/next-bracket-children-r5-u56.csv")
WORKLIST_SHA = "196eca6318174c3796c896c09ad54f2047d420e6e937d821ca9e4a8eb87b07db"
LEDGER = os.path.join(REPO, "research/experiments/n11-public-verdict-ledger-refresh-1015z-20261218/output/ledger-measured-rows.csv")
LEDGER_SHA = "47ae3ad9039f1105ef46ce4bca6f8393ea16f9d197bda5da5916c735a5b0f7ee"
RESIDUAL5 = os.path.join(REPO, "research/experiments/n11-residual-children-5key-measurement-1300z-20261218/output/residual-children-verdicts-1300z.csv")
RESIDUAL5_SHA = "9c6aa11c1880079336ddce2c1ec15d9430ab644d4e9170d7282a086bcd5da6b3"

audit = []


def check(name, ok, detail=""):
    audit.append(("PASS" if ok else "FAIL") + " " + name + (" " + detail if detail else ""))
    return ok


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def parse_gate(path):
    out = []
    if not os.path.exists(path):
        return out
    with open(path) as f:
        for line in f:
            line = line.rstrip("\n")
            if ",replay," not in line:
                continue
            pre, rep = line.split(",replay,", 1)
            out.append((pre.split(","), rep.split(",")))
    return out


def parse_third(path):
    out = []
    if not os.path.exists(path):
        return out
    with open(path) as f:
        for line in f:
            line = line.rstrip("\n")
            if ",third," not in line:
                continue
            pre, rest = line.split(",third,", 1)
            if rest.startswith("third,"):
                rest = rest[len("third,"):]
            out.append((pre.split(","), rest.split(",")))
    return out


def main():
    fails = 0

    # ---------------- A0: k18cal brackets (START + END) ----------------
    gate18, third18 = [], []
    for tag in ("START", "END"):
        for pp in ("k1", "k2"):
            gate18 += parse_gate(os.path.join(RAW, f"k18cal-gate-{tag}-{pp}.txt"))
        third18 += parse_third(os.path.join(RAW, f"k18cal-third-{tag}.txt"))
    ok = len(gate18) == 4
    for pre, rep in gate18:
        ok = ok and (rep[2], rep[3], rep[4], rep[5], rep[6]) == K18_GATE_PIN
        ok = ok and rep[8] == str(K18[0]) and rep[9] == str(K18[1])
    fails += not check("A0 k18cal gate bracket 4 passes (START+END) node-exact vs pin", ok, f"n={len(gate18)}")
    ok = len(third18) == 2
    for pre, tf in third18:
        ok = ok and tuple(tf[0:7]) == K18_THIRD_PIN
        ok = ok and tf[8] == str(K18[0]) and tf[9] == str(K18[1])
        ok = ok and tf[11] == "quads=95670" and tf[12] == "ttOverwrites=66792"
    fails += not check("A0 k18cal third bracket 2 runs (START+END) node-exact vs pin (incl ttOverwrites)", ok, f"n={len(third18)}")

    # ---------------- A10: pinned inputs ----------------
    ok = sha(WORKLIST) == WORKLIST_SHA
    fails += not check("A10a next-bracket worklist sha256 pin", ok)
    ok = sha(LEDGER) == LEDGER_SHA
    fails += not check("A10b 1015z ledger sha256 pin", ok)
    ok = sha(RESIDUAL5) == RESIDUAL5_SHA
    fails += not check("A10c residual5 CSV sha256 pin", ok)
    wl_rows = list(csv.DictReader(open(WORKLIST, encoding="utf-8")))
    wl = [r for r in wl_rows if int(r["s5_index"]) == KID]
    ok = len(wl) == 1 and wl[0]["key"] == KEY and int(wl[0]["legal"]) == LEGAL
    ok = ok and wl[0]["serves_classes"].split(" ") == [str(CLASS)]
    fails += not check("A10d s5_index 313364 is a fail-closed unknown cost child of class 8816 in the pinned worklist", ok,
                      f"rows={len(wl)}")

    # ---------------- A11: absence from prior decisive sources ----------------
    lo_s, hi_s = KEY.split(":")
    ledger_pairs = set()
    ledger_8816 = []
    with open(LEDGER, encoding="utf-8") as f:
        for row in csv.reader(f):
            if row and row[0] != "probe_order":
                ledger_pairs.add((row[1], row[2]))
                if row[4] == str(CLASS):
                    ledger_8816.append((row[1], row[2], row[5]))
    ok = (lo_s, hi_s) not in ledger_pairs
    fails += not check("A11a key absent from 1015z ledger measured rows", ok, f"ledger_rows={len(ledger_pairs)}")
    ok = len(ledger_8816) == 1 and ledger_8816[0][2] == "2"
    fails += not check("A11c class 8816 has exactly 1 prior ledger row, LOSS(2)", ok,
                      f"prior={ledger_8816}")
    r5_keys = set()
    with open(RESIDUAL5, encoding="utf-8") as f:
        for row in csv.reader(f):
            if row and row[0] != "row":
                r5_keys.add(row[1])
    ok = KEY not in r5_keys
    fails += not check("A11b key absent from 1300z residual-children verdicts", ok, f"r5_rows={len(r5_keys)}")

    # ---------------- gate passes ----------------
    g15 = {}
    for tag in ("pp1", "pp2", "pp3", "pp4"):
        rows = parse_gate(os.path.join(RAW, f"gate-{KID}-{tag}.txt"))
        if rows:
            g15[tag] = rows[0][1]
    ok = sorted(g15.keys()) == ["pp1", "pp2", "pp3", "pp4"]
    fails += not check("A1 gate 4 fresh-cold passes @15M present", ok, f"n={len(g15)}")
    sigs = {(rep[2], rep[3], rep[4], rep[5], rep[6], rep[8], rep[9]) for rep in g15.values()}
    ok = len(sigs) == 1
    fails += not check("A2 gate 15M node-exact across passes (legal,is_or,budget,result,nodes,key)", ok,
                      f"distinct={len(sigs)}")
    rep0 = list(g15.values())[0] if g15 else None
    if rep0 is None:
        print("\n".join(audit))
        return 1
    ok = rep0[1] == "5" and rep0[8] == KEY.split(":")[0] and rep0[9] == KEY.split(":")[1]
    fails += not check("A3 gate key/stones match worklist row", ok)
    verdict = int(rep0[5])
    nodes = int(rep0[6])
    ok = verdict == 1 and nodes < CAP
    fails += not check("A9 verdict is WIN(1) proven under the 15M cap (nodes < budget)", ok,
                      f"verdict={verdict} nodes={nodes} cap={CAP}")

    # ---------------- third A/B ----------------
    t = {}
    for tag in ("A", "B"):
        rows = parse_third(os.path.join(RAW, f"third-{KID}-{tag}.txt"))
        if rows:
            t[tag] = rows[0][1]
    ok = sorted(t.keys()) == ["A", "B"]
    fails += not check("A4 third A/B pair present at resolving cap 15M", ok, f"tags={sorted(t.keys())}")
    ta, tb = t["A"], t["B"]
    sig_a = [x for i, x in enumerate(ta) if i != 7]
    sig_b = [x for i, x in enumerate(tb) if i != 7]
    ok = sig_a == sig_b
    fails += not check("A5 third A/B node-identical (wallS excluded)", ok)
    tv = int(ta[4])
    tn = int(ta[5])
    ok = ta[0] == str(KID) and ta[3] == str(LEGAL) and ta[8] == KEY.split(":")[0] and ta[9] == KEY.split(":")[1]
    fails += not check("A6 third key/legal match gate", ok)
    ok = tv == verdict
    fails += not check("A7 gate vs third verdict agreement (both WIN(1)) at cap 15M", ok,
                      f"gate={verdict} third={tv}")
    ok = ta[10] == "clean"
    fails += not check("A8 third reason clean", ok, f"reason={ta[10]}")

    # ---------------- write outputs ----------------
    csv_path = os.path.join(ROOT, "output", "winchild-verdict-8816.csv")
    with open(csv_path, "w", newline="\n") as f:
        f.write("row,key,legal,cap,verdict,nodes,third_verdict,third_nodes,third_cap,third_pair\n")
        f.write(f"{KID},{KEY},{LEGAL},{CAP},{verdict},{nodes},{tv},{tn},{CAP},"
                f"{'identical' if sig_a == sig_b else 'MISMATCH'}\n")

    summary = {
        "kit": "n11-8816-winchild-measurement-1500z-20261218",
        "rows": [{
            "s5_index": KID, "class": CLASS, "key": KEY, "legal": LEGAL,
            "cap": CAP, "verdict": verdict, "nodes": nodes,
            "third_verdict": tv, "third_nodes": tn, "third_pair": "identical",
        }],
        "verdict_counts": {str(verdict): 1},
        "class_consequence": ("cost child WIN(1): under the ifadopted_r5-family "
                              "projection class 8816 is win_hit -> excluded_now "
                              "(projection, conditional on source adoption; not a "
                              "re-run of ifadopted_frontier_refresh)"),
        "audit_fail_count": fails,
    }
    with open(os.path.join(ROOT, "output", "summary.json"), "w") as f:
        json.dump(summary, f, indent=1, sort_keys=True)
        f.write("\n")

    with open(os.path.join(ROOT, "output", "audit-log.txt"), "w") as f:
        f.write("\n".join(audit) + "\n")
        f.write(f"TOTAL {'PASS' if fails == 0 else 'FAIL'} fails={fails}\n")

    print("\n".join(audit))
    print(f"TOTAL {'PASS' if fails == 0 else 'FAIL'} fails={fails}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
