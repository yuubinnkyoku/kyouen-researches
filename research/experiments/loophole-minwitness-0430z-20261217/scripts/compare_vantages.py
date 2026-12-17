#!/usr/bin/env python3
"""compare_vantages.py — Node (minwitness_scan.js) と Python (xcheck_minwitness.py)
の全出力を class 単位で厳密比較する。"""
import json, os, sys

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "..", "outputs")

def load(p):
    return json.load(open(p))

node = load(os.path.join(OUT, "minwitness-table.json"))
fails = []
checks = 0

def chk(cond, msg):
    global checks
    checks += 1
    if not cond:
        fails.append(msg)

for scan in node["scans"]:
    q0 = scan["q0"]
    py = load(os.path.join(OUT, "xcheck-scan-q%d.json" % q0))
    chk(py["q0"] == q0, "q0 mismatch")
    chk(py["fCount"] == scan["fCount"], "fCount q0=%d: node=%s py=%s" % (q0, scan["fCount"], py["fCount"]))
    chk(py["primCount"] == scan["primCount"], "primCount q0=%d" % q0)
    chk(py["prodBelow5WithPrim"] == scan["prodBelow5WithPrim"] == 0, "prodBelow5 q0=%d" % q0)
    chk(py["Mstar"] == scan["Mstar"], "Mstar q0=%d: node=%s py=%s" % (q0, scan["Mstar"], py["Mstar"]))
    chk(py["witnesses"] == scan["witnesses"], "witnesses q0=%d" % q0)
    nl = load(os.path.join(OUT, "landscape-q%d.json" % q0))
    pl = py["landscape"]
    chk(len(nl) == len(pl), "landscape len q0=%d: node=%d py=%d" % (q0, len(nl), len(pl)))
    for ne, pe in zip(nl, pl):
        chk(ne["M"] == pe["M"], "landscape M order q0=%d" % q0)
        chk(ne["ncut5min"] == pe["ncut5min"], "ncut5min M=%d q0=%d: node=%s py=%s" % (ne["M"], q0, ne["ncut5min"], pe["ncut5min"]))
        chk(ne["prodEE"] == pe["prodEE"], "prodEE M=%d" % ne["M"])
        nc = sorted(ne["classes"], key=lambda c: (c["rho"][0], c["rho"][1], c["size"], c["ncut5"]))
        pc = sorted(pe["classes"], key=lambda c: (c["rho"][0], c["rho"][1], c["size"], c["ncut5"]))
        chk(len(nc) == len(pc), "class count M=%d q0=%d: %d vs %d" % (ne["M"], q0, len(nc), len(pc)))
        for a, b in zip(nc, pc):
            chk(a == b, "class mismatch M=%d q0=%d: node=%s py=%s" % (ne["M"], q0, a, b))

# mincheck comparison
pm = load(os.path.join(OUT, "xcheck-mincheck.json"))
nm = node["mincheck"]
chk(len(pm) == len(nm) == 64, "mincheck len")
for a, b in zip(nm, pm):
    chk(a["q0"] == b["q0"] and a["first"] == b["first"] and a["minM"] == b["minM"]
        and a["ncut5min_at_minM"] == b["ncut5min_at_minM"] and a["nfull_star"] == b["nfull_star"]
        and a["side"] == b["side"], "mincheck row q0=%s: node=%s py=%s" % (a.get("q0"), a, b))

print("checks=%d fails=%d" % (checks, len(fails)))
for f in fails[:20]:
    print("FAIL:", f)
sys.exit(1 if fails else 0)
