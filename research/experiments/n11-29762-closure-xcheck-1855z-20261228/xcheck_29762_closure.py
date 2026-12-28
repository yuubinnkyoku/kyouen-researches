#!/usr/bin/env python3
"""xcheck_29762_closure.py -- independent scratch re-verification of the
published class-29762 STOP_AT_WIN terminal closure (19/62).

Written from scratch for this xcheck (does not import or reuse any kit
script). Parses the closure state re-fetched from main (per-key raws for
the 19 done keys, merged raws, done markers, stop-first-win, keys file,
costchild CSV, k18cal raws) and checks:

 X1 done-marker count == 19, each parses capres/res15.
 X2 per done key: exactly 4 pp rows @15M; b rows @30M iff res15==0
    (then exactly 4); resolving-cap rows >= 4, node-exact uniform,
    result uniform == resfin; every row's legal == keys-file legal.
 X3 third: A/B pair at capres pair-identical excluding wall_s; if
    INDET at capres with runlimit:cap, an A30/B30 pair @30M must exist
    (pair-identical); if that is also INDET (30M-cap case), a supp
    A60/B60 pair @60M must exist, pair-identical, result == resfin.
 X4 third final verdict == gate resfin for every done key.
 X5 stop-first-win.txt exists, names 496101; 496101 resfin == 1.
 X6 costchild CSV: 19 rows; per row verdict/nodes/third fields match
    the raws; third_pair == identical on all rows.
 X7 k18cal END: last 2 gate rows node-exact 2,794,769 result=2; last
    third row 3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792.
 X8 496101 dual service: its key string appears in keys-14846.txt.
 X9 no WIN rows outside 496101 (LOSS-only invariant for the other 18).
"""
import csv, os, sys

RAW = sys.argv[1]
KEYS = sys.argv[2]
CSV_PATH = sys.argv[3]
K18_GATE = os.path.join(RAW, "raw-k18cal-gate.txt")
K18_THIRD = os.path.join(RAW, "raw-k18cal-third.txt")

fails = []
def check(cond, msg):
    if not cond:
        fails.append(msg)

keys = {}
for line in open(KEYS):
    p = line.split()
    if len(p) == 3:
        keys[p[0]] = (p[1], p[2])

done = sorted(k[:-4].split("-", 1)[1] for k in os.listdir(RAW) if k.startswith("done-") and k.endswith(".txt"))
check(len(done) == 19, "X1 done count %d != 19" % len(done))

info = {}
for kid in done:
    dm = open(os.path.join(RAW, "done-%s.txt" % kid)).read()
    capres = res15 = None
    for tok in dm.split():
        if tok.startswith("capres="): capres = int(tok[7:])
        if tok.startswith("res15="): res15 = int(tok[6:])
    check(capres is not None and res15 is not None, "X1 unparsable done %s" % kid)

    grows = []
    for line in open(os.path.join(RAW, "gate-%s.txt" % kid)):
        f = line.rstrip("\n").split(",")
        if len(f) >= 4 and f[3] == "replay":
            grows.append((int(f[1]), f[2], f[4:]))
    pps = [g for g in grows if g[1].startswith("pp")]
    bs = [g for g in grows if g[1].startswith("b") and not g[1].startswith("pp")]
    check(len(pps) == 4, "X2 %s pp rows %d" % (kid, len(pps)))
    check(all(g[0] == 15000000 for g in pps), "X2 %s pp cap" % kid)
    res15s = {g[2][5] for g in pps}
    check(res15s == {str(res15)}, "X2 %s res15 %s vs %s" % (kid, res15s, res15))
    if res15 == 0:
        check(len(bs) == 4, "X2 %s b rows %d" % (kid, len(bs)))
        check(all(g[0] == 30000000 for g in bs), "X2 %s b cap" % kid)
    else:
        check(len(bs) == 0, "X2 %s unexpected b rows" % kid)
    caprows = [g for g in grows if g[0] == capres]
    check(len(caprows) >= 4, "X2 %s cap rows %d" % (kid, len(caprows)))
    nodes = {g[2][6] for g in caprows}
    results = {g[2][5] for g in caprows}
    check(len(nodes) == 1, "X2 %s nodes not exact %s" % (kid, nodes))
    check(len(results) == 1, "X2 %s results not uniform %s" % (kid, results))
    resfin = int(next(iter(results)))
    check(all(g[2][2] == keys[kid][1] for g in grows), "X2 %s legal mismatch" % kid)
    info[kid] = (capres, res15, resfin, next(iter(nodes)))

    trows = []
    tpath = os.path.join(RAW, "third-%s.txt" % kid)
    for line in open(tpath):
        f = line.rstrip("\n").split(",")
        if len(f) >= 4 and f[3] == "third":
            trows.append((int(f[1]), f[2], f[4:]))
    ab = [t for t in trows if t[1] in ("A", "B") and t[0] == capres]
    check(len(ab) == 2, "X3 %s A/B rows %d" % (kid, len(ab)))
    strip = lambda t: t[2][:7] + t[2][8:]
    check(strip(ab[0]) == strip(ab[1]), "X3 %s A/B not pair-identical" % kid)
    final = ab[0][2][4]
    if final == "0":
        check("runlimit:cap" in ab[0][2] and "runlimit:cap" in ab[1][2], "X3 %s INDET without runlimit" % kid)
        esc = [t for t in trows if t[1] in ("A30", "B30")]
        check(len(esc) == 2, "X3 %s A30/B30 rows %d" % (kid, len(esc)))
        check(strip(esc[0]) == strip(esc[1]), "X3 %s A30/B30 not pair-identical" % kid)
        final = esc[0][2][4]
        if final == "0":
            supp = [t for t in trows if t[1] in ("A60", "B60")]
            check(len(supp) == 2, "X3 %s A60/B60 rows %d" % (kid, len(supp)))
            check(strip(supp[0]) == strip(supp[1]), "X3 %s A60/B60 not pair-identical" % kid)
            final = supp[0][2][4]
    check(final == str(resfin), "X4 %s third final %s vs gate %s" % (kid, final, resfin))

sfw = open(os.path.join(RAW, "stop-first-win.txt")).read().split()
check("496101" in sfw, "X5 stop-first-win missing 496101")
check(info.get("496101", (0, 0, 0, ""))[2] == 1, "X5 496101 resfin != 1")

rows = list(csv.reader(open(CSV_PATH)))[1:]
check(len(rows) == 19, "X6 CSV rows %d" % len(rows))
for r in rows:
    kid = r[0]
    capres, res15, resfin, nodes = info[kid]
    check(r[3] == str(capres) and r[4] == str(resfin) and r[5] == nodes, "X6 CSV %s gate fields" % kid)
    check(r[9] == "identical", "X6 CSV %s pair %s" % (kid, r[9]))
    check(r[6] == str(resfin), "X6 CSV %s third verdict %s vs %s" % (kid, r[6], resfin))

g = [l for l in open(K18_GATE) if l.startswith("k18cal,") and ",replay," in l]
check(len(g) >= 2 and all(x.split(",")[10] == "2794769" and x.split(",")[9] == "2" for x in g[-2:]), "X7 k18cal gate pins")
t = [l for l in open(K18_THIRD) if l.startswith("k18cal,") and ",third," in l][-1].split(",")
check(t[9] == "3206199" and t[10] == "1825665", "X7 k18cal third pins")
check("ttOverwrites=66792" in open(K18_THIRD).read(), "X7 k18cal ttOverwrites")

k496101 = keys["496101"][0]
k14846 = open(sys.argv[4]).read()
check(k496101 in k14846, "X8 496101 key not in keys-14846.txt")

for kid in done:
    if kid != "496101":
        check(info[kid][2] == 2, "X9 %s resfin %d != 2" % (kid, info[kid][2]))

print("XCHECK done-keys=%d FAIL=%d" % (len(done), len(fails)))
for f in fails:
    print("FAIL:", f)
if not fails:
    print("ALL PASS")
sys.exit(1 if fails else 0)
