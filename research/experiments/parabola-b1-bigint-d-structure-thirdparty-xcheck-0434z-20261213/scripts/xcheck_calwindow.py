#!/usr/bin/env python3
# XCHECK-0434Z V-I: independent reproduction of the published calibration window
# [4, 1e7] (b1 boards, k % 4 != 1), kill rule = published pin rule
# (D | N + 2A*S^2 with |S| <= Smax AND parity Q = S (mod 2)).
# Independent implementation (no kit code). Emits SURVIVE lines with full
# (S, Q) candidate lists, progress lines every 100k, and FINAL, then compares
# everything against the published output/cal.log (fetched to pubdata/cal.log).
import sys, time
from math import gcd, isqrt

def nb(k): return (k*(k-1)*(k-2)//6 + k - 1)//2

K0, K1 = 4, 10000000
t0 = time.time()
out = []
def P(s):
    out.append(s); print(s, flush=True)

kills = 0; survivors = []
surv_cands = {}
next_prog = 100000
for k in range(K0, K1+1):
    if k % 4 == 1: continue
    n = nb(k)
    D = k*k - 5*k + 8
    A2 = 2*((k*(k-3)//2)**2 - (k-2))
    N = 2*n*(n+1)*(2*n+1)//3
    g = gcd(A2, D)
    cands = []
    if N % g == 0:
        Dp = D // g
        Smax = 6*(n-1)//(k*(k-3))
        if Dp == 1:
            for S in range(Smax+1):
                num = N + A2*S*S
                if num % D == 0:
                    Q = num // D
                    if Q % 2 == S % 2: cands.append((S, Q))
        else:
            c = (-(N//g) * pow((A2//g) % Dp, -1, Dp)) % Dp
            lim = Smax*Smax
            v = c; j = 0
            while v <= lim:
                r = isqrt(v)
                if r*r == v:
                    Q = (N + A2*r*r)//D
                    if Q % 2 == r % 2: cands.append((r, Q))
                j += 1; v = c + j*Dp
    if cands:
        survivors.append(k)
        full = []
        for (S, Q) in cands:
            full.append((S, Q))
            if S > 0: full.append((-S, Q))
        surv_cands[k] = (n, sorted(set(full)))
        P("SURVIVE k=%d n=%d cands=%s" % (k, n, sorted(set(full))))
    else:
        kills += 1
    if k == next_prog:
        P("progress k=%d kills=%d survivors=%s" % (k, kills, survivors))
        next_prog += 100000
P("FINAL range=(%d,%d] kills=%d survivors=%s" % (K0, K1, kills, survivors))
P("total time: %.1fs" % (time.time()-t0))

# ---------- comparison against published cal.log ----------
import os
PUB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pubdata", "cal.log")
pub_surv = {}; pub_prog = []; pub_final = None
import re
for line in open(PUB):
    line = line.strip()
    m = re.match(r"SURVIVE k=(\d+) n=(\d+) cands=\[(.*)\]", line)
    if m:
        k = int(m.group(1)); n = int(m.group(2))
        pairs = set()
        for pm in re.finditer(r"\((-?\d+), (\d+)\)", m.group(3)):
            pairs.add((int(pm.group(1)), int(pm.group(2))))
        pub_surv[k] = (n, pairs)
        continue
    m = re.match(r"progress k=(\d+) kills=(\d+) survivors=\[(.*)\]", line)
    if m:
        pub_prog.append((int(m.group(1)), int(m.group(2)),
                         [int(x) for x in m.group(3).split(",") if x.strip()]))
        continue
    m = re.match(r"FINAL range=\(4,10000000\] kills=(\d+) survivors=\[(.*)\]", line)
    if m:
        pub_final = (int(m.group(1)), [int(x) for x in m.group(2).split(",") if x.strip()])

checks = []
def check(name, cond, detail=""):
    checks.append((name, bool(cond)))
    P("[%s] %s%s" % ("PASS" if cond else "FAIL", name, (" " + detail) if detail else ""))

check("V-I-1 survivor k set matches published (18 boards)", set(surv_cands) == set(pub_surv),
      "mine=%d pub=%d" % (len(surv_cands), len(pub_surv)))
ok_c = True
for k in sorted(pub_surv):
    n_pub, pairs_pub = pub_surv[k]
    n_mine, pairs_mine = surv_cands.get(k, (None, None))
    if n_mine != n_pub or set(pairs_mine) != pairs_pub:
        ok_c = False
        P("  MISMATCH k=%d: mine n=%s cands=%s" % (k, n_mine, sorted(pairs_mine) if pairs_mine else None))
        P("                pub  n=%d cands=%s" % (n_pub, sorted(pairs_pub)))
check("V-I-2 all 18 SURVIVE lines match: n and full (S,Q) sets, all digits", ok_c)
# progress comparison: my emitted progress lines vs published
my_prog = []
for line in out:
    m = re.match(r"progress k=(\d+) kills=(\d+) survivors=\[(.*)\]", line)
    if m:
        my_prog.append((int(m.group(1)), int(m.group(2)),
                        [int(x) for x in m.group(3).split(",") if x.strip()]))
check("V-I-3 progress line count == 100", len(my_prog) == 100, "got %d" % len(my_prog))
ok_p = my_prog == pub_prog
if not ok_p:
    for a, b in zip(my_prog, pub_prog):
        if a != b: P("  first progress mismatch: mine=%s pub=%s" % (a, b)); break
check("V-I-4 all 100 progress lines identical (k, kills, survivor list)", ok_p)
check("V-I-5 FINAL identical: kills=7499980, survivors=18",
      kills == pub_final[0] and survivors == pub_final[1],
      "mine kills=%d" % kills)
P("total checks: %d/%d PASS" % (sum(1 for _,ok in checks if ok), len(checks)))
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "output", "xcheck_calwindow_output.txt"), "w") as f:
    f.write("\n".join(out) + "\n")
sys.exit(0 if all(ok for _,ok in checks) else 1)
