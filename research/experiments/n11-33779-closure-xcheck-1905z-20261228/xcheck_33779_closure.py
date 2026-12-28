#!/usr/bin/env python3
"""xcheck_33779_closure.py -- independent scratch re-verification of the
published class-33779 STOP_AT_WIN terminal closure (51/62; closure 3246dd0b
+ corrigendum 8545f6e1, 0820z/1335z lanes, 2026-12-28).

Written from scratch for this xcheck (no kit script reused). Checks:

X1  done-marker count/parse (51 done keys, capres+res15 on every marker)
X2  per-key gate structure: pp1-pp4 @15M; b1-b4 @30M iff res15==0;
    resolving-cap rows >=4, node-exact, result uniform; res15 uniform
X3  legal derived == expected (keys-33779.txt) on every gate and third row
X4  third A/B at the resolving cap: exactly 2 rows, pair-identical
    excluding wall; third INDET at cap -> runlimit:cap on both rows and
    A30/B30 @30M pair-identical
X5  concordance: third final result == gate resfin (direct or escalated)
X6  stop-first-win names 954144; 954144 resfin=1 two-impl concordant
    (gate 4/4 node-exact result=1 + third A/B pair-identical result=1);
    LOSS-only invariant on the other 50 done keys
X7  costchild-verdict-33779.csv: 51 rows, one per done key, verdict/nodes/
    third fields match the raws, third_pair=identical verified
X8  k18cal END bracket pins: gate node-exact 2,794,769 result=2 (2
    passes), third 3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792
X9  dual service: 954144 absent from all 5 partner keys files
    (15052/17103/29892/33301/33576 -> non-dual WIN witness); the 5 dual
    keys 947012/951661/891144/562655/505222 present in both the 33779
    keyset and the respective partner keysets
X10 merged-file consistency: raw-gate-passes.txt / raw-third.txt equal the
    per-key file concatenation in published priority order (corrigendum
    8545f6e1 re-pushed a truncated merge; verify the fixed state)

Exit 1 on any FAIL. This xcheck does NOT adjudicate WIN/LOSS.
"""
import os
import sys

KIT = "/home/user/work/xcheck-33779/kit"
RAW = os.path.join(KIT, "output", "raw")
PARTNERS = "/home/user/work/xcheck-33779/partners"

fails = []
passes = []


def check(name, cond, detail=""):
    if cond:
        passes.append(name)
    else:
        fails.append(f"{name}: {detail}")
    print(("PASS " if cond else "FAIL ") + name + ((" - " + detail) if detail and not cond else ""))


# ---------- load keyset ----------
expected_legal = {}
order = []
with open(os.path.join(KIT, "input", "keys-33779.txt")) as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        kid, key, legal = line.split()
        expected_legal[kid] = legal
        order.append(kid)
check("X1a keyset", len(order) == 62 and len(set(order)) == 62,
      f"n={len(order)} uniq={len(set(order))}")

# ---------- X1 done markers ----------
done = {}
for kid in order:
    p = os.path.join(RAW, f"done-{kid}.txt")
    if not os.path.exists(p):
        continue
    txt = open(p).read()
    capres = res15 = None
    for tok in txt.split():
        if tok.startswith("capres="):
            capres = int(tok.split("=")[1])
        if tok.startswith("res15="):
            res15 = int(tok.split("=")[1])
    if capres is None or res15 is None:
        fails.append(f"X1 done-marker-unparsable {kid}")
        continue
    done[kid] = (capres, res15)
check("X1b done count", len(done) == 51, f"done={len(done)}")

# ---------- X2/X3/X4/X5 per-key ----------
perkey = {}
for kid in done:
    capres, res15 = done[kid]
    problems = []
    gate_rows = []
    for line in open(os.path.join(RAW, f"gate-{kid}.txt")):
        fl = line.rstrip("\n").split(",")
        if len(fl) >= 4 and fl[3] == "replay":
            gate_rows.append((int(fl[1]), fl[2], fl[4:]))
    pp = [r for r in gate_rows if r[1].startswith("pp")]
    bb = [r for r in gate_rows if r[1].startswith("b")]
    if len(pp) != 4 or any(r[0] != 15000000 for r in pp):
        problems.append(f"pp-rows={len(pp)}")
    res15_set = {r[2][5] for r in pp}
    if res15_set != {str(res15)}:
        problems.append(f"res15-set={res15_set}")
    if res15 == 0:
        if len(bb) != 4 or any(r[0] != 30000000 for r in bb):
            problems.append(f"b-rows={len(bb)}")
    else:
        if bb:
            problems.append(f"b-rows-should-be-0={len(bb)}")
    cap_rows = [r for r in gate_rows if r[0] == capres]
    if len(cap_rows) < 4:
        problems.append(f"cap-rows={len(cap_rows)}")
    nodes = {r[2][6] for r in cap_rows}
    results = {r[2][5] for r in cap_rows}
    if len(nodes) != 1:
        problems.append(f"nodes-not-exact={sorted(nodes)}")
    if len(results) != 1:
        problems.append(f"results-not-uniform={sorted(results)}")
    resfin = int(next(iter(results))) if results else None
    for r in gate_rows:
        if r[2][2] != expected_legal[kid]:
            problems.append(f"gate-legal {r[2][2]}!={expected_legal[kid]}")
            break
    third_rows = []
    for line in open(os.path.join(RAW, f"third-{kid}.txt")):
        fl = line.rstrip("\n").split(",")
        if len(fl) >= 4 and fl[3] == "third":
            third_rows.append((int(fl[1]), fl[2], fl[4:]))
    for r in third_rows:
        if r[2][2] != expected_legal[kid] or r[2][3] != expected_legal[kid]:
            problems.append("third-legal-mismatch")
            break
    ab = [r for r in third_rows if r[1] in ("A", "B") and r[0] == capres]
    if len(ab) != 2:
        problems.append(f"AB-rows={len(ab)}")
    else:
        f0 = ab[0][2][:7] + ab[0][2][8:]
        f1 = ab[1][2][:7] + ab[1][2][8:]
        if f0 != f1:
            problems.append("AB-not-pair-identical")
        third_res = ab[0][2][4]
        if third_res == "0":
            if "runlimit:cap" not in ab[0][2] or "runlimit:cap" not in ab[1][2]:
                problems.append("INDET-without-runlimit")
            esc = [r for r in third_rows if r[1] in ("A30", "B30")]
            if len(esc) != 2:
                problems.append(f"A30B30-rows={len(esc)}")
            else:
                e0 = esc[0][2][:7] + esc[0][2][8:]
                e1 = esc[1][2][:7] + esc[1][2][8:]
                if e0 != e1:
                    problems.append("A30B30-not-pair-identical")
                if esc[0][2][4] != str(resfin):
                    problems.append(f"A30-res {esc[0][2][4]} vs {resfin}")
        elif third_res != str(resfin):
            problems.append(f"third-res {third_res} vs gate {resfin}")
    if problems:
        fails.append("X2-5 " + kid + ": " + "; ".join(problems))
    else:
        perkey[kid] = {
            "capres": capres, "res15": res15, "resfin": resfin,
            "nodes": next(iter(nodes)), "third": ab,
            "third_rows": third_rows,
        }
check("X2-5 per-key structure+legal+pair+concordance", len(perkey) == len(done),
      f"ok={len(perkey)}/{len(done)}")

# ---------- X6 stop-first-win / WIN witness / LOSS-only ----------
sfw = open(os.path.join(RAW, "stop-first-win.txt")).read().split()
check("X6a stop-first-win names 954144", "954144" in sfw, str(sfw))
w = perkey.get("954144")
check("X6b 954144 WIN two-impl concordant",
      w is not None and w["resfin"] == 1 and w["res15"] == 1,
      f"954144={w}")
third_res = {r[2][4] for r in w["third"]} if w else set()
check("X6c 954144 third result=1", third_res == {"1"}, str(third_res))
others = [k for k in perkey if k != "954144"]
check("X6d LOSS-only on other 50", len(others) == 50 and all(perkey[k]["resfin"] == 2 for k in others),
      f"n={len(others)} nonLOSS={[k for k in others if perkey[k]['resfin'] != 2]}")

# ---------- X7 verdict CSV ----------
import csv as csvmod
rows = list(csvmod.DictReader(open(os.path.join(KIT, "output", "costchild-verdict-33779.csv"))))
check("X7a verdict CSV 51 rows", len(rows) == 51, f"n={len(rows)}")
csv_problems = []
seen = set()
for r in rows:
    kid = r["row"]
    if kid not in perkey:
        csv_problems.append(f"row {kid} not in done/raws")
        continue
    seen.add(kid)
    pk = perkey[kid]
    if int(r["legal"]) != int(expected_legal[kid]):
        csv_problems.append(f"{kid} legal")
    if int(r["cap"]) != pk["capres"]:
        csv_problems.append(f"{kid} cap")
    if int(r["verdict"]) != pk["resfin"]:
        csv_problems.append(f"{kid} verdict")
    if int(r["nodes"]) != int(pk["nodes"]):
        csv_problems.append(f"{kid} nodes")
    tv = {x[2][4] for x in pk["third"]}
    tnodes = {x[2][5] for x in pk["third"]}
    final_third = [x for x in pk["third_rows"] if x[1] in ("A30", "B30")] if tv == {"0"} else pk["third"]
    ftv = {x[2][4] for x in final_third}
    ftn = {x[2][5] for x in final_third}
    if ftv and int(r["third_verdict"]) != int(next(iter(ftv))):
        csv_problems.append(f"{kid} third_verdict")
    if ftn and int(r["third_nodes"]) != int(next(iter(ftn))):
        csv_problems.append(f"{kid} third_nodes")
    if r["third_pair"] != "identical":
        csv_problems.append(f"{kid} third_pair={r['third_pair']}")
check("X7b verdict CSV matches raws", not csv_problems and seen == set(perkey),
      "; ".join(csv_problems[:5]) or f"covered={len(seen)}/{len(perkey)}")

# ---------- X8 k18cal END pins ----------
gk = open(os.path.join(RAW, "raw-k18cal-gate.txt")).read().split("\n")
gate_cal = [l for l in gk if ",replay," in l]
check("X8a k18cal gate all node-exact 2794769 result=2",
      gate_cal and all(l.split(",")[10] == "2794769" and l.split(",")[9] == "2" for l in gate_cal),
      f"n={len(gate_cal)}")
tk = open(os.path.join(RAW, "raw-k18cal-third.txt")).read().split("\n")
third_cal = [l for l in tk if ",third," in l]
ok_cal = all(l.split(",")[9] == "3206199" and l.split(",")[10] == "1825665" for l in third_cal)
ov_ok = all("ttOverwrites=66792" in l for l in third_cal)
check("X8b k18cal third pins", ok_cal and ov_ok, f"n={len(third_cal)}")

# ---------- X9 dual service ----------
duals = {"947012": "33301", "951661": "33576", "891144": "29892", "562655": "17103", "505222": "15052"}
partner_kids = {}
for dk, pcl in duals.items():
    txt = open(os.path.join(PARTNERS, f"keys-{pcl}.txt")).read()
    partner_kids[pcl] = {l.split()[0] for l in txt.split("\n") if l.strip()}
nine_problems = []
for dk, pcl in duals.items():
    if dk not in expected_legal:
        nine_problems.append(f"{dk} not in 33779 keyset")
    if dk not in partner_kids[pcl]:
        nine_problems.append(f"{dk} not in partner {pcl} keyset")
for pcl, kids in partner_kids.items():
    if "954144" in kids:
        nine_problems.append(f"954144 in partner {pcl} keyset (should be non-dual)")
check("X9 dual-service", not nine_problems, "; ".join(nine_problems) or "5 duals confirmed both sides, 954144 non-dual")

# ---------- X10 merged files ----------
def merged_check(fname, rowtag):
    merged = open(os.path.join(RAW, fname)).read()
    per = []
    for kid in order:
        p = os.path.join(RAW, f"{rowtag}-{kid}.txt")
        if os.path.exists(p):
            per.append(open(p).read())
    return merged == "".join(per)

check("X10a raw-gate-passes.txt == concat", merged_check("raw-gate-passes.txt", "gate"))
check("X10b raw-third.txt == concat", merged_check("raw-third.txt", "third"))

# ---------- summary ----------
print()
print(f"XCHECK done-keys={len(done)} PASS={len(passes)} FAIL={len(fails)}")
for f in fails:
    print("FAILDETAIL " + f)
sys.exit(1 if fails else 0)
