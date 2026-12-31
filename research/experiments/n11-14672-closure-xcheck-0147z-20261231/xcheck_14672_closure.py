#!/usr/bin/env python3
"""xcheck_14672_closure.py -- independent third-party xcheck of the published
n11-14672 battery CLOSURE (full-LOSS 63/63; 0105z lane 2026-12-31 01:37Z;
closure commit 57cf4953; ck22 complete 768bb7ae).

Scratch parser: re-parses the published artifacts from scratch (keys file,
costchild-verdict CSV, per-key gate/third/legal/done raws, merged
raw-gate-passes / raw-third, k18cal raws). NO kit scripts are imported or
executed; every check is re-derived from the raw lines under the pinned
engine row semantics (gate replay rows, third rows, done markers).

Checks:
  X1  keyset coverage and file-set identity (63 keys)
  X2  gate structure (pp1-4 node-exact at base cap; b1-4 battery ladder;
      budget-exact INDET; legal/lo/hi consistency with keys file)
  X3  third structure (pair-identity at every ladder rung; final rung
      resolves clean; INDET rungs are runlimit:cap budget-exact)
  X4  two-impl concordance (gate == third == CSV verdict)
  X5  LOSS-only (zero WIN rows anywhere)
  X6  CSV-raw consistency (cap, verdict, nodes, third_*, legal)
  X7  k18cal pins (gate 2,794,769 / third 3,206,199 / 1,825,665 / 66,792)
  X8  per-key vs merged tuple identity (260 gate / 130 third rows)
  X9  escalation bookkeeping (2 battery keys 492458/492554 @30M gate;
      2 third-escalation keys 418253/492568 15M->30M; CSV third_cap
      59 @15M + 4 @30M)
  X10 done markers and legal probes

Epistemic note: this xcheck verifies published-artifact consistency under
the pinned-engine row semantics; it does not re-run the engines. 11x11
empty board remains UNKNOWN; verdicts are NOT consumed; all rows are
adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
exclusive right.
"""

import os
import re
import sys

KIT = os.environ.get("XCHECK_KIT", "kit")
RAW = os.path.join(KIT, "output", "raw")

PASS = 0
FAIL = 0
FAILS = []


def check(cond, label, detail=""):
    global PASS, FAIL
    if cond:
        PASS += 1
    else:
        FAIL += 1
        FAILS.append(f"{label}: {detail}")
        print(f"FAIL {label}: {detail}")


def read_lines(path):
    with open(path, "r", encoding="utf-8") as f:
        return [ln.rstrip("\n").rstrip("\r") for ln in f.readlines()]


# ---------- X1: keyset ----------
keys = {}  # keyid -> (lo, hi, legal)
for ln in read_lines(os.path.join(KIT, "input", "keys-14672.txt")):
    ln = ln.strip()
    if not ln:
        continue
    parts = ln.split()
    kid, lohi, legal = parts[0], parts[1], int(parts[2])
    lo, hi = lohi.split(":")
    check(kid not in keys, "X1 keys dup", kid)
    keys[kid] = (lo, hi, legal)
check(len(keys) == 63, "X1 keys count", str(len(keys)))

csv_rows = {}
header = None
for ln in read_lines(os.path.join(KIT, "output", "costchild-verdict-14672.csv")):
    ln = ln.strip()
    if not ln:
        continue
    if header is None:
        header = ln.split(",")
        check(header == ["row", "key", "legal", "cap", "verdict", "nodes",
                         "third_verdict", "third_nodes", "third_cap",
                         "third_pair"], "X1 csv header", str(header))
        continue
    f = ln.split(",")
    r = dict(zip(header, f))
    csv_rows[r["row"]] = r
check(len(csv_rows) == 63, "X1 csv count", str(len(csv_rows)))
check(set(csv_rows) == set(keys), "X1 csv keyset == keys keyset",
      str(set(csv_rows) ^ set(keys)))

gate_files = {fn[5:-4] for fn in os.listdir(RAW) if fn.startswith("gate-") and fn.endswith(".txt")}
third_files = {fn[6:-4] for fn in os.listdir(RAW) if fn.startswith("third-") and fn.endswith(".txt")}
legal_files = {fn[6:-4] for fn in os.listdir(RAW) if fn.startswith("legal-") and fn.endswith(".txt")}
done_files = {fn[5:-4] for fn in os.listdir(RAW) if fn.startswith("done-") and fn.endswith(".txt")}
check(gate_files == set(keys), "X1 gate fileset", str(gate_files ^ set(keys)))
check(third_files == set(keys), "X1 third fileset", str(third_files ^ set(keys)))
check(legal_files == set(keys), "X1 legal fileset", str(legal_files ^ set(keys)))
check(done_files == set(keys), "X1 done fileset", str(done_files ^ set(keys)))

# ---------- parse per-key raws ----------
GATE_RE = re.compile(r"^(\d+),(\d+),(pp\d|b\d),replay,(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),([\d.]+),(\d+),(\d+)$")
THIRD_RE = re.compile(r"^(\d+),(\d+),(A\d*|B\d*),third,(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),([\d.]+),(\d+),(\d+),(clean|runlimit:cap),quads=(\d+),ttOverwrites=(\d+),memoPower=(\d+)$")
LEGAL_RE = re.compile(r"^third,(\d+),(\d+),(-?\d+),(\d+),(\d+),(\d+),(\d+),([\d.]+),(\d+),(\d+),([\w:]+),quads=(\d+),ttOverwrites=(\d+),memoPower=(\d+)$")
DONE_RE = re.compile(r"^KEY_DONE (\d+) capres=(\d+) res15=(\d+) (\d\d:\d\d:\d\dZ)$")

gate = {}   # kid -> list of dicts
third = {}  # kid -> list of dicts
legal = {}  # kid -> dict
done = {}   # kid -> dict

for kid in keys:
    # gate row: kid,cap,tag,replay,id,stones,legal,is_or,budget,result,nodes,wall_s,key_lo,key_hi
    rows = []
    for ln in read_lines(os.path.join(RAW, f"gate-{kid}.txt")):
        m = GATE_RE.match(ln)
        if m:
            rows.append(dict(cap=int(m.group(2)), tag=m.group(3), id=int(m.group(4)),
                             stones=int(m.group(5)), legal=int(m.group(6)), is_or=int(m.group(7)),
                             budget=int(m.group(8)), result=int(m.group(9)), nodes=int(m.group(10)),
                             lo=m.group(12), hi=m.group(13), raw=ln))
    gate[kid] = rows

    # third row: kid,cap,tag,third,kid,stones,legal1,legal2,result,nodes,ttHits,wall_s,key_lo,key_hi,status,quads=,ttOv=,memoPower=
    rows = []
    for ln in read_lines(os.path.join(RAW, f"third-{kid}.txt")):
        m = THIRD_RE.match(ln)
        if m:
            rows.append(dict(cap=int(m.group(2)), tag=m.group(3), stones=int(m.group(5)),
                             legal1=int(m.group(6)), legal2=int(m.group(7)), result=int(m.group(8)),
                             nodes=int(m.group(9)), ttHits=int(m.group(10)),
                             lo=m.group(12), hi=m.group(13), status=m.group(14),
                             quads=int(m.group(15)), ttOv=int(m.group(16)), raw=ln))
    third[kid] = rows

    for ln in read_lines(os.path.join(RAW, f"legal-{kid}.txt")):
        m = LEGAL_RE.match(ln)
        if m:
            legal[kid] = dict(stones=int(m.group(2)), legal=int(m.group(4)), lo=m.group(9),
                              hi=m.group(10), status=m.group(11))
            break

    for ln in read_lines(os.path.join(RAW, f"done-{kid}.txt")):
        m = DONE_RE.match(ln)
        if m:
            done[kid] = dict(capres=int(m.group(2)), res15=int(m.group(3)), ts=m.group(4))
            break

check(all(k in legal for k in keys), "X10 legal parsed", str(set(keys) - set(legal)))
check(all(k in done for k in keys), "X10 done parsed", str(set(keys) - set(done)))

# ---------- X2: gate structure ----------
gate_res = {}   # kid -> (resolving_cap, result, nodes)
for kid, (lo, hi, lg) in keys.items():
    rows = gate[kid]
    bytag = {}
    for r in rows:
        k = (r["cap"], r["tag"])
        if k in bytag:
            prev = bytag[k]
            check(prev["result"] == r["result"] and prev["nodes"] == r["nodes"],
                  "X2 dup row node-exact", f"{kid} {k}")
        else:
            bytag[k] = r
    base = sorted({c for c, t in bytag if t.startswith("pp")})
    check(base == [15000000], "X2 base cap", f"{kid} {base}")
    pp = [bytag[(15000000, f"pp{i}")] for i in (1, 2, 3, 4)]
    check(all((15000000, f"pp{i}") in bytag for i in (1, 2, 3, 4)), "X2 pp1-4 present", kid)
    nodes0 = {r["nodes"] for r in pp}
    res0 = {r["result"] for r in pp}
    check(len(nodes0) == 1, "X2 pp node-exact", f"{kid} {nodes0}")
    check(len(res0) == 1, "X2 pp result-uniform", f"{kid} {res0}")
    for r in rows:
        check(r["legal"] == lg, "X2 gate legal==keys", f"{kid} {r['legal']} vs {lg}")
        check(r["lo"] == lo and r["hi"] == hi, "X2 gate lo/hi", kid)
        check(r["stones"] == 5, "X2 stones", kid)
    r15 = pp[0]
    if r15["result"] == 0:
        check(r15["nodes"] == r15["budget"], "X2 INDET budget-exact", f"{kid} {r15['nodes']}")
        batt = sorted({c for c, t in bytag if t.startswith("b")})
        check(batt == [30000000], "X2 battery cap", f"{kid} {batt}")
        b = [bytag.get((30000000, f"b{i}")) for i in (1, 2, 3, 4)]
        check(all(b), "X2 b1-4 present", kid)
        bn = {r["nodes"] for r in b if r}
        br = {r["result"] for r in b if r}
        check(len(bn) == 1, "X2 b node-exact", f"{kid} {bn}")
        check(len(br) == 1, "X2 b result-uniform", f"{kid} {br}")
        gate_res[kid] = (30000000, b[0]["result"], b[0]["nodes"])
    else:
        check(not any(t.startswith("b") for c, t in bytag), "X2 no battery rows", kid)
        gate_res[kid] = (15000000, r15["result"], r15["nodes"])

# ---------- X3: third structure ----------
third_res = {}  # kid -> (final_cap, result, nodes)
for kid, (lo, hi, lg) in keys.items():
    rows = third[kid]
    check(len(rows) >= 2, "X3 third rows", kid)
    caps = sorted({r["cap"] for r in rows})
    for c in caps:
        arows = [r for r in rows if r["cap"] == c and r["tag"].startswith("A")]
        brows = [r for r in rows if r["cap"] == c and r["tag"].startswith("B")]
        check(len(arows) >= 1 and len(brows) >= 1, "X3 pair present", f"{kid}@{c}")
        if arows and brows:
            an = {(r["nodes"], r["result"], r["ttHits"], r["ttOv"]) for r in arows}
            bn = {(r["nodes"], r["result"], r["ttHits"], r["ttOv"]) for r in brows}
            check(an == bn and len(an) == 1, "X3 pair-identical", f"{kid}@{c} {an} vs {bn}")
            stat = {r["status"] for r in arows} | {r["status"] for r in brows}
            if c == caps[-1]:
                check(stat == {"clean"}, "X3 final rung clean", f"{kid}@{c} {stat}")
                check(next(iter(an))[1] in (1, 2), "X3 final rung resolved", f"{kid}@{c}")
            else:
                check(stat == {"runlimit:cap"}, "X3 mid rung INDET", f"{kid}@{c} {stat}")
                check(next(iter(an))[1] == 0, "X3 mid rung result 0", f"{kid}@{c}")
                check(next(iter(an))[0] == c + 1, "X3 mid rung budget-exact", f"{kid}@{c} {next(iter(an))[0]}")
        for r in arows + brows:
            check(r["lo"] == lo and r["hi"] == hi, "X3 lo/hi", kid)
            check(r["legal1"] == lg and r["legal2"] == lg, "X3 legal", f"{kid} {r['legal1']}/{r['legal2']} vs {lg}")
            check(r["quads"] == 95670, "X3 quads const", kid)
    fin = [r for r in rows if r["cap"] == caps[-1] and r["tag"].startswith("A")][0]
    third_res[kid] = (caps[-1], fin["result"], fin["nodes"])

# ---------- X4/X5: concordance and LOSS-only ----------
for kid in keys:
    cap, gres, gnodes = gate_res[kid]
    tcap, tres, tnodes = third_res[kid]
    check(gres == tres, "X4 gate==third", f"{kid} {gres} vs {tres}")
    check(gres == 2, "X4 LOSS(2)", f"{kid} result={gres}")
    check(tres == 2, "X5 third LOSS(2)", f"{kid} result={tres}")
    for r in gate[kid]:
        check(r["result"] != 1, "X5 no WIN in gate", kid)
    for r in third[kid]:
        check(r["result"] != 1, "X5 no WIN in third", kid)
    check(done[kid]["res15"] in (0, 2), "X5 done res15", f"{kid} {done[kid]['res15']}")

# ---------- X6: CSV consistency ----------
for kid, (lo, hi, lg) in keys.items():
    r = csv_rows[kid]
    cap, gres, gnodes = gate_res[kid]
    tcap, tres, tnodes = third_res[kid]
    check(r["key"] == f"{lo}:{hi}", "X6 csv key", f"{kid} {r['key']}")
    check(int(r["legal"]) == lg, "X6 csv legal", kid)
    check(int(r["cap"]) == cap, "X6 csv cap", f"{kid} {r['cap']} vs {cap}")
    check(int(r["verdict"]) == gres, "X6 csv verdict", kid)
    check(int(r["nodes"]) == gnodes, "X6 csv nodes", f"{kid} {r['nodes']} vs {gnodes}")
    check(int(r["third_verdict"]) == tres, "X6 csv third_verdict", kid)
    check(int(r["third_nodes"]) == tnodes, "X6 csv third_nodes", f"{kid} {r['third_nodes']} vs {tnodes}")
    check(int(r["third_cap"]) == tcap, "X6 csv third_cap", f"{kid} {r['third_cap']} vs {tcap}")
    check(r["third_pair"] == "identical", "X6 csv pair", kid)

# ---------- X7: k18cal pins ----------
kg = [ln for ln in read_lines(os.path.join(RAW, "raw-k18cal-gate.txt")) if ",replay," in ln]
check(len(kg) >= 2, "X7 k18cal gate rows", str(len(kg)))
for ln in kg:
    f = ln.split(",")
    check(f[3] == "replay" and int(f[6]) == 88 and int(f[9]) == 2 and int(f[10]) == 2794769
          and f[12] == "1152921504606848033" and f[13] == "268435456",
          "X7 k18cal gate pin", ln[:60])
kt = [ln for ln in read_lines(os.path.join(RAW, "raw-k18cal-third.txt")) if ",third," in ln]
check(len(kt) >= 2, "X7 k18cal third rows", str(len(kt)))
for ln in kt:
    f = ln.split(",")
    check(int(f[8]) == 2 and int(f[9]) == 3206199 and int(f[10]) == 1825665
          and "ttOverwrites=66792" in ln and f[14] == "clean",
          "X7 k18cal third pin", ln[:80])

# ---------- X8: per-key vs merged identity (full data-row lines) ----------
merged_g = [ln for ln in read_lines(os.path.join(RAW, "raw-gate-passes.txt")) if ",replay," in ln]
merged_t = [ln for ln in read_lines(os.path.join(RAW, "raw-third.txt")) if ",third," in ln]
per_g = [r["raw"] for kid in keys for r in gate[kid]]
per_t = [r["raw"] for kid in keys for r in third[kid]]
check(sorted(merged_g) == sorted(per_g), "X8 merged gate == per-key",
      f"{len(merged_g)} vs {len(per_g)}")
check(sorted(merged_t) == sorted(per_t), "X8 merged third == per-key",
      f"{len(merged_t)} vs {len(per_t)}")
check(len(merged_g) == 260, "X8 merged gate count", str(len(merged_g)))
check(len(merged_t) == 130, "X8 merged third count", str(len(merged_t)))

# ---------- X9: escalation bookkeeping ----------
esc15 = sorted(kid for kid in keys if third_res[kid][0] == 30000000 and gate_res[kid][0] == 15000000)
batt = sorted(kid for kid in keys if gate_res[kid][0] == 30000000)
deep = sorted(kid for kid in keys if third_res[kid][0] == 60000000)
check(len(esc15) == 2, "X9 esc15 count", f"{esc15}")
check(esc15 == ["418253", "492568"], "X9 esc15 set", f"{esc15}")
check(len(batt) == 2, "X9 battery count", f"{batt}")
check(batt == ["492458", "492554"], "X9 battery set", f"{batt}")
check(len(deep) == 0, "X9 deep-esc count", f"{deep}")
tcap_dist = {}
for kid in keys:
    tcap_dist[third_res[kid][0]] = tcap_dist.get(third_res[kid][0], 0) + 1
check(tcap_dist == {15000000: 59, 30000000: 4}, "X9 third_cap dist", str(tcap_dist))
for kid in esc15:
    caps = sorted({r["cap"] for r in third[kid]})
    check(caps == [15000000, 30000000], "X9 esc15 ladder", f"{kid} {caps}")
    check(int(csv_rows[kid]["third_cap"]) == 30000000, "X9 esc15 csv", kid)
for kid in batt:
    check(int(csv_rows[kid]["cap"]) == 30000000, "X9 batt csv cap", kid)
    check(int(csv_rows[kid]["third_cap"]) == 30000000, "X9 batt csv third_cap", kid)

# ---------- X10: done markers and legal probes ----------
for kid, (lo, hi, lg) in keys.items():
    cap, gres, _ = gate_res[kid]
    check(done[kid]["capres"] == cap, "X10 done capres", f"{kid} {done[kid]['capres']} vs {cap}")
    r15 = [r for r in gate[kid] if r["cap"] == 15000000 and r["tag"] == "pp1"][0]
    check(done[kid]["res15"] == r15["result"], "X10 done res15", kid)
    check(done[kid]["ts"].endswith("Z"), "X10 done ts", kid)
    lg_ = legal[kid]
    check(lg_["legal"] == lg, "X10 legal probe value", f"{kid} {lg_['legal']} vs {lg}")
    check(lg_["lo"] == lo and lg_["hi"] == hi, "X10 legal lo/hi", kid)
    check(lg_["status"] == "runlimit:cap", "X10 legal status", kid)

print()
print("=== 14672 closure structure summary (verified) ===")
print(f"keys: {len(keys)}  csv rows: {len(csv_rows)}")
print(f"gate replay rows: {sum(len(v) for v in gate.values())}  third rows: {sum(len(v) for v in third.values())}")
print(f"merged gate rows: {len(merged_g)}  merged third rows: {len(merged_t)}")
print(f"gate cap dist: {sorted({(gate_res[k][0]) for k in keys})}")
print(f"battery keys (gate 15M INDET -> 30M LOSS): {batt}")
print(f"third-escalation keys (third 15M INDET -> 30M clean): {esc15}")
print(f"deep third-escalation keys (->60M): {deep}")
print(f"third_cap dist: {tcap_dist}")
print(f"k18cal pins: gate nodes=2794769 result=2 | third nodes=3206199 ttHits=1825665 ttOv=66792 legal=88 clean")
print(f"all 63 keys: gate=LOSS(2) third=LOSS(2) pair=identical no-WIN-rows")
print()
print(f"XCHECK RESULT: PASS={PASS} FAIL={FAIL}")
if FAILS:
    print("first failures:")
    for f in FAILS[:20]:
        print("  -", f)
sys.exit(0 if FAIL == 0 else 1)
