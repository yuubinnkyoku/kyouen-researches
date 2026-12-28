#!/usr/bin/env python3
"""Independent third-party xcheck of the 8459 closure (1550z lane, STOP_AT_WIN terminal 4/63).
Written from scratch by the 1630z lane; does NOT reuse the 8459 kit's audit script.
Checks per-key raw invariants, merge consistency, verdict CSV consistency, k18cal pins,
STOP_AT_WIN terminal semantics, and keys-order measurement discipline."""
import hashlib, os, re, sys, json

KIT = sys.argv[1] if len(sys.argv) > 1 else os.path.join("research", "experiments", "n11-8459-battery-1550z-20261228")
RAW = os.path.join(KIT, "output", "raw")
fails = []
def check(cond, msg):
    if not cond:
        fails.append(msg)
    return cond

# 1. keys file: 63 keys
keys = []
with open(os.path.join(KIT, "input", "keys-8459.txt")) as f:
    for line in f:
        p = line.split()
        if len(p) == 3:
            keys.append((p[0], p[1], p[2]))
check(len(keys) == 63, "keys-count=%d" % len(keys))
order = [k[0] for k in keys]
legal_exp = {k[0]: k[2] for k in keys}

done = sorted((f[5:-4] for f in os.listdir(RAW) if f.startswith("done-")), key=lambda x: order.index(x))
check(set(done) == {"304116", "304117", "215148", "304115"}, "done-set=%s" % done)

# 2. per-key invariants
summary = {}
for kid in done:
    dtxt = open(os.path.join(RAW, "done-%s.txt" % kid)).read()
    capres = int(re.search(r"capres=(\d+)", dtxt).group(1))
    res15 = int(re.search(r"res15=(\d+)", dtxt).group(1))
    gate = [l.split(",") for l in open(os.path.join(RAW, "gate-%s.txt" % kid)) if ",replay," in l]
    pp = [g for g in gate if g[2].startswith("pp")]
    check(len(pp) == 4, "%s pp-rows=%d" % (kid, len(pp)))
    check(all(int(g[1]) == 15000000 for g in pp), "%s pp-cap" % kid)
    nodes = {g[10] for g in pp}
    res = {g[9] for g in pp}
    check(len(nodes) == 1, "%s nodes-not-exact %s" % (kid, nodes))
    check(len(res) == 1, "%s results-not-uniform %s" % (kid, res))
    r = int(next(iter(res)))
    check(r == res15, "%s res15 %s vs %s" % (kid, r, res15))
    check(all(g[6] == legal_exp[kid] for g in pp), "%s gate-legal" % kid)
    third = [l.rstrip("\n").split(",") for l in open(os.path.join(RAW, "third-%s.txt" % kid)) if ",third," in l]
    ab = [t for t in third if t[2] in ("A", "B")]
    check(len(ab) == 2, "%s third-AB=%d" % (kid, len(ab)))
    if len(ab) == 2:
        f0 = ab[0][4:11] + ab[0][12:]
        f1 = ab[1][4:11] + ab[1][12:]
        check(f0 == f1, "%s third-AB-not-pair-identical" % kid)
        tr = int(ab[0][8])
        check(tr == r, "%s third-vs-gate %s vs %s" % (kid, tr, r))
        check(ab[0][6] == legal_exp[kid] and ab[0][7] == legal_exp[kid], "%s third-legal" % kid)
    legal = open(os.path.join(RAW, "legal-%s.txt" % kid)).read().strip().split(",") 
    check(legal[4] == legal_exp[kid], "%s legal-probe %s vs %s" % (kid, legal[4], legal_exp[kid]))
    summary[kid] = {"result": r, "nodes": next(iter(nodes)), "capres": capres}

# 3. STOP_AT_WIN terminal semantics
sfw = open(os.path.join(RAW, "stop-first-win.txt")).read().strip()
check("304116" in sfw, "stop-first-win content: %s" % sfw)
win_kids = [k for k, v in summary.items() if v["result"] == 1]
check(win_kids == ["304116"], "win-set=%s" % win_kids)
# measurement discipline: done keys are a prefix of the keys order (terminal at first WIN)
done_order = [k for k in order if k in set(done)]
check(done_order == order[:4], "done-prefix %s" % done_order)
check(order.index("304116") == 0, "304116 position %d" % order.index("304116"))

# 4. merge consistency
exp_gate = "".join(open(os.path.join(RAW, "gate-%s.txt" % k)).read() for k in order if os.path.exists(os.path.join(RAW, "gate-%s.txt" % k)))
got_gate = open(os.path.join(RAW, "raw-gate-passes.txt")).read()
check(got_gate == exp_gate, "raw-gate-passes merge mismatch")
exp_third = "".join(open(os.path.join(RAW, "third-%s.txt" % k)).read() for k in order if os.path.exists(os.path.join(RAW, "third-%s.txt" % k)))
got_third = open(os.path.join(RAW, "raw-third.txt")).read()
check(got_third == exp_third, "raw-third merge mismatch")

# 5. verdict CSV consistency
import csv as csvmod
rows = list(csvmod.DictReader(open(os.path.join(KIT, "output", "costchild-verdict-8459.csv"))))
check(len(rows) == 4, "csv-rows=%d" % len(rows))
for row in rows:
    kid = row["row"]
    s = summary.get(kid)
    check(s is not None, "csv-unknown-row %s" % kid)
    if s:
        check(row["verdict"] == str(s["result"]), "csv-verdict %s %s vs %s" % (kid, row["verdict"], s["result"]))
        check(row["nodes"] == s["nodes"], "csv-nodes %s" % kid)
        check(row["third_verdict"] == str(s["result"]), "csv-third %s" % kid)
        check(row["third_pair"] == "identical", "csv-pair %s" % kid)

# 6. k18cal bracket pins
kg = [l.split(",") for l in open(os.path.join(RAW, "raw-k18cal-gate.txt")) if ",replay," in l]
check(len(kg) == 4, "k18cal-gate-rows=%d (expect START+END brackets)" % len(kg))
for g in kg:
    check(g[9] == "2" and g[10] == "2794769", "k18cal-gate-pin %s" % g)
kt = [l.rstrip("\n").split(",") for l in open(os.path.join(RAW, "raw-k18cal-third.txt")) if ",third," in l]
check(len(kt) == 2, "k18cal-third-rows=%d (expect START+END brackets)" % len(kt))
for t in kt:
    check(t[8] == "2" and t[9] == "3206199" and t[10] == "1825665", "k18cal-third-pin %s" % t[:12])
    check("ttOverwrites=66792" in ",".join(t), "k18cal-ttOv")

print("XCHECK8459 done-keys=%d" % len(done))
for kid in done:
    print("  %s result=%s nodes=%s capres=%d" % (kid, summary[kid]["result"], summary[kid]["nodes"], summary[kid]["capres"]))
print("FAILS: %d" % len(fails))
for f_ in fails:
    print("FAIL", f_)
sys.exit(1 if fails else 0)
