import random, time, pickle
from rowengine import row
from law4 import law4, form_vals
from closure import closure_check

# --- A. law vs engine, k<=6, s<=24 (clean statement of scope) ---
from engine import partitions
badA = 0; chkA = 0
for s in range(1, 25):
    for X in partitions(s):
        if len(X) > 6: continue
        f = law4(X); sig = s % 2
        ymax = (f[1]+3) if f[0]=="P" else 12
        ymax = max(ymax, 10)
        vals = [row(4, X, y) for y in range(ymax+1)]
        lv = form_vals(f, sig, ymax)
        chkA += 1
        if vals != lv:
            badA += 1
            print("BAD-A", X, f, vals[:10], lv[:10])
print("A. law==engine k<=6 s<=24:", chkA, "comps, bad:", badA)

# --- B. fuzz closure + law-vs-engine on random large comps (k<=6) ---
random.seed(20261229)
badB = 0; chkB = 0; chkB2 = 0; badB2 = 0
t0 = time.time()
for _ in range(3000):
    k = random.randint(1, 6)
    X = tuple(sorted([random.randint(1, 60) for _ in range(k)], reverse=True))
    ok, bad, ymax = closure_check(X)
    chkB += 1
    if not ok:
        badB += 1
        print("BAD-B closure", X, bad[:1])
    # engine cross on a subsample (cheap ones)
    if chkB % 25 == 0 and sum(X) <= 60:
        f = law4(X); sig = sum(X) % 2
        ymax2 = (f[1]+3) if f[0]=="P" else 10
        if ymax2 <= 24:
            vals = [row(4, X, y) for y in range(ymax2+1)]
            lv = form_vals(f, sig, ymax2)
            chkB2 += 1
            if vals != lv:
                badB2 += 1
                print("BAD-B2 engine", X, f, vals, lv)
print("B. fuzz closure:", chkB, "bad:", badB, "| engine cross:", chkB2, "bad:", badB2, "time %.1fs" % (time.time()-t0))

# --- C. j>=7 band probes for documentation ---
probes = [
 (5,5,5,5,5,5,5,5),      # (5^8) j=8 no-2s
 (4,4,4,4,4,4,4,2),      # j=8 with 2
 (4,4,4,4,4,4,2,2),
 (5,4,4,4,4,4,4,4),      # j=8 unique max
 (6,4,4,4,4,4,4,4),
 (7,4,4,4,4,4,4,4),
 (4,4,4,4,4,4,4,4,4),    # already known AS
 (5,5,5,5,5,5,5,5,5,5),  # (5^10) j=10
 (3,3,3,3,3,3,3,3,3),    # (3^9)
 (4,4,4,4,4,4,4,4,4,4),
 (5,4,4,4,4,4,4,4,4,4),
 (6,5,5,5,5,5,5,5,5,5),
 (5,3,3,3,3,3,3,3,3,3),
]
print("C. j>=8 probes (engine window 16):")
for X in probes:
    s = sum(X); k = len(X); n = max(X)
    t = 2*n - (s+k-1)
    vals = [row(4, X, y) for y in range(16)]
    sig = s % 2
    # extract tau if P-like
    if all(v == sig for v in vals):
        desc = "AS"
    else:
        anom = [(y,v) for y,v in enumerate(vals) if v != sig]
        desc = "anomalies " + str(anom[:6])
    print("   s=%2d k=%2d t=%3d %s -> %s" % (s, k, t, X, desc))
