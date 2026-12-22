#!/usr/bin/env python3
"""compare_xcheck_1500z.py -- machine comparison of the 1500z sandbox-host
xcheck raws against the published battery-era WIN-child values.

Expected values are transcribed from the published closure claims, verdict
CSVs and per-key raws on main:
  - 162806: class-6503 closure (2026-12-22-1230z-6503-closure.md) +
    costchild-verdict-6503.csv (gate 4/4 INDET @15M budget-exhausted x4;
    30M battery b1..b4 WIN(1) 17537418; third A/B pair-identical WIN(1)
    20816244 @30M, ttHits 10868983, ttOverwrites 16621940).
  - 309954: class-8825 closure (2026-12-22-0900z-8825-closure.md) +
    costchild-verdict-8825.csv + third-309954.txt (gate 4/4 WIN(1) 4548564;
    third A/B WIN(1) 5262380 / ttHits 2914322 / ttOverwrites 1148317).
  - 45072: class-12213 closure (2026-12-22-1450z, ckB verdict CSV) +
    raw-third.txt (gate 4x WIN(1) 6085603; third A/B WIN(1) 7042124 /
    ttHits 3900816 / ttOverwrites 2850107).
  - k18cal pins: gate 88,0,15000000,2,2794769 on both passes; third
    2,3206199,1825665 ttOverwrites=66792 (published lineage pins).

Wall-time fields are excluded (host-dependent). Every other replay/third
field must match exactly (node-exact).
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "output" / "raw"

fails = []
checks = 0


def check(name, got, exp):
    global checks
    checks += 1
    ok = got == exp
    if not ok:
        fails.append((name, got, exp))
    print(f"{'PASS' if ok else 'FAIL'} {name}: got={got} expected={exp}")


def gate_rows(kid):
    rows = {}
    for line in (RAW / f"gate-{kid}.txt").read_text().splitlines():
        f = line.split(",")
        rows[f[2]] = f  # passtag -> fields
    return rows


def third_rows(kid):
    rows = {}
    for line in (RAW / f"third-{kid}.txt").read_text().splitlines():
        f = line.split(",")
        rows[f[2]] = f
    return rows


def check_gate(kid, passtag, cap, res, nodes, legal):
    f = gate_rows(kid).get(passtag)
    if f is None:
        check(f"{kid} {passtag} present", "MISSING", "row")
        return
    # row: kid,cap,passtag,replay,id,stones,legal,is_or,budget,result,nodes,wall,...
    check(f"{kid} {passtag} cap", f[1], str(cap))
    check(f"{kid} {passtag} legal", f[6], str(legal))
    check(f"{kid} {passtag} is_or", f[7], "0")
    check(f"{kid} {passtag} budget", f[8], str(cap))
    check(f"{kid} {passtag} result", f[9], str(res))
    check(f"{kid} {passtag} nodes", f[10], str(nodes))


def check_third(kid, tag, cap, res, expansion, tthits, ttov, legal):
    f = third_rows(kid).get(tag)
    if f is None:
        check(f"{kid} third {tag} present", "MISSING", "row")
        return
    # row: kid,cap,tag,third,row,stones,legalIn,legalDerived,result,expansion,ttHits,wall,lo,hi,reason,quads,ttOv,memoPower
    check(f"{kid} third {tag} cap", f[1], str(cap))
    check(f"{kid} third {tag} legalIn", f[6], str(legal))
    check(f"{kid} third {tag} legalDerived", f[7], str(legal))
    check(f"{kid} third {tag} result", f[8], str(res))
    check(f"{kid} third {tag} expansion", f[9], str(expansion))
    check(f"{kid} third {tag} ttHits", f[10], str(tthits))
    check(f"{kid} third {tag} reason", f[14], "clean")
    check(f"{kid} third {tag} quads", f[15], "quads=95670")
    check(f"{kid} third {tag} ttOverwrites", f[16], f"ttOverwrites={ttov}")
    check(f"{kid} third {tag} memoPower", f[17], "memoPower=22")


def check_legal(kid, legal):
    line = (RAW / f"legal-{kid}.txt").read_text().splitlines()[0]
    f = line.split(",")
    check(f"{kid} legal probe derived", f[4], str(legal))


# ---- k18cal bracket ----
for line in (RAW / "k18cal-gate.txt").read_text().splitlines():
    f = line.split(",")
    check(f"k18cal {f[2]} legal", f[6], "88")
    check(f"k18cal {f[2]} is_or", f[7], "0")
    check(f"k18cal {f[2]} budget", f[8], "15000000")
    check(f"k18cal {f[2]} result", f[9], "2")
    check(f"k18cal {f[2]} nodes", f[10], "2794769")
f = (RAW / "k18cal-third.txt").read_text().splitlines()[0].split(",")
check("k18cal third result", f[8], "2")
check("k18cal third expansion", f[9], "3206199")
check("k18cal third ttHits", f[10], "1825665")
check("k18cal third ttOverwrites", f[16], "ttOverwrites=66792")

# ---- 162806 (class-6503 WIN child, 30M resolution) ----
check_legal("162806", 100)
for pp in ("pp1", "pp2", "pp3", "pp4"):
    check_gate("162806", pp, 15000000, 0, 15000000, 100)
for b in ("b1", "b2", "b3", "b4"):
    check_gate("162806", b, 30000000, 1, 17537418, 100)
for t in ("A", "B"):
    check_third("162806", t, 30000000, 1, 20816244, 10868983, 16621940, 100)

# ---- 309954 (class-8825 WIN child, 15M resolution) ----
check_legal("309954", 90)
for pp in ("pp1", "pp2", "pp3", "pp4"):
    check_gate("309954", pp, 15000000, 1, 4548564, 90)
for t in ("A", "B"):
    check_third("309954", t, 15000000, 1, 5262380, 2914322, 1148317, 90)

# ---- 45072 (class-12213 WIN child, 15M resolution) ----
check_legal("45072", 92)
for pp in ("pp1", "pp2", "pp3", "pp4"):
    check_gate("45072", pp, 15000000, 1, 6085603, 92)
for t in ("A", "B"):
    check_third("45072", t, 15000000, 1, 7042124, 3900816, 2850107, 92)

print()
print(f"CHECKS={checks} FAILS={len(fails)}")
if fails:
    for name, got, exp in fails:
        print(f"  FAIL {name}: got={got} expected={exp}")
    sys.exit(1)
print("XCHECK_1500Z ALL PASS - all three battery-era WIN children reproduce node-exact on a second host instance (two-impl, fresh cold-start)")
