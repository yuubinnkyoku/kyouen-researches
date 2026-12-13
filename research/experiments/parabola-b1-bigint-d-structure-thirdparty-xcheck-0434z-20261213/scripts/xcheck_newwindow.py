#!/usr/bin/env python3
# XCHECK-0434Z V-H: independent reproduction of the published new.log window
# [94906268, 1e8] (b1 boards, k % 4 != 1), kill rule = published pin rule:
# no S in [0, Smax] with D | N + 2A*S^2 AND parity Q = S (mod 2).
# Method: g = gcd(2A,D); if g !| N -> kill; else S^2 = c (mod D') solved by
# perfect-square scan S^2 = c + j*D' (j >= 0), parity filter on Q.
# Independent implementation (no kit code); the emitted progress/FINAL lines
# are compared against pubdata/new.log (verbatim copy of the published file).
import sys, os, re, time
from math import gcd, isqrt

def nb(k): return (k*(k-1)*(k-2)//6 + k - 1)//2

out = []
def P(s):
    out.append(s); print(s, flush=True)

K0, K1 = 94906268, 100000000
t0 = time.time()
kills = 0; survivors = []
next_prog = 95000000
k = K0
while k <= K1:
    if k % 4 != 1:
        n = nb(k)
        D = k*k - 5*k + 8
        A2 = 2*((k*(k-3)//2)**2 - (k-2))     # 2A
        N = 2*n*(n+1)*(2*n+1)//3
        g = gcd(A2, D)
        alive = (N % g == 0)
        if alive:
            Dp = D // g
            Smax = 6*(n-1)//(k*(k-3))
            lim = Smax*Smax
            if Dp == 1:
                # every S is a congruence solution; check parity for S=0..Smax
                for S in range(Smax+1):
                    num = N + A2*S*S
                    if num % D == 0:
                        Q = num // D
                        if Q % 2 == S % 2:
                            break
                else:
                    alive = False
            else:
                c = (-(N//g) * pow((A2//g) % Dp, -1, Dp)) % Dp
                alive = False
                v = c; j = 0
                while v <= lim:
                    r = isqrt(v)
                    if r*r == v:
                        Q = (N + A2*r*r)//D
                        if Q % 2 == r % 2:
                            alive = True
                            survivors.append((k, r, Q))
                            break
                    j += 1; v = c + j*Dp
        if not alive:
            kills += 1
    if k == next_prog:
        P("progress k=%d kills=%d survivors=%s" % (k, kills, [s[0] for s in survivors]))
        next_prog += 100000
    k += 1
P("FINAL range=(%d,%d] kills=%d survivors=%s" % (K0, K1, kills, [s[0] for s in survivors]))
P("total time: %.1fs" % (time.time()-t0))

# ---------- comparison against published new.log ----------
PUB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pubdata", "new.log")
pub_prog = []; pub_final = None
for line in open(PUB):
    line = line.strip()
    m = re.match(r"progress k=(\d+) kills=(\d+) survivors=\[(.*)\]$", line)
    if m:
        pub_prog.append((int(m.group(1)), int(m.group(2)),
                         [int(x) for x in m.group(3).split(",") if x.strip()]))
        continue
    m = re.match(r"FINAL range=\((\d+),(\d+)\] kills=(\d+) survivors=\[(.*)\]$", line)
    if m:
        pub_final = (int(m.group(1)), int(m.group(2)), int(m.group(3)),
                     [int(x) for x in m.group(4).split(",") if x.strip()])

my_prog = []
for line in out:
    m = re.match(r"progress k=(\d+) kills=(\d+) survivors=\[(.*)\]$", line)
    if m:
        my_prog.append((int(m.group(1)), int(m.group(2)),
                        [int(x) for x in m.group(3).split(",") if x.strip()]))

checks = []
def check(name, cond, detail=""):
    checks.append((name, bool(cond)))
    P("[%s] %s%s" % ("PASS" if cond else "FAIL", name, (" " + detail) if detail else ""))

check("V-H-1 progress line count == 51", len(my_prog) == 51 and len(pub_prog) == 51,
      "mine=%d pub=%d" % (len(my_prog), len(pub_prog)))
ok = my_prog == pub_prog
if not ok:
    for a, b in zip(my_prog, pub_prog):
        if a != b: P("  first mismatch: mine=%s pub=%s" % (a, b)); break
check("V-H-2 all 51 progress lines identical (k, kills, survivor list)", ok)
check("V-H-3 FINAL identical: kills=3820300, survivors=[]",
      kills == pub_final[2] and [s[0] for s in survivors] == pub_final[3]
      and K0 == pub_final[0] and K1 == pub_final[1],
      "mine kills=%d" % kills)
P("total checks: %d/%d PASS" % (sum(1 for _,ok in checks if ok), len(checks)))
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "output", "xcheck_newwindow_output.txt"), "w") as f:
    f.write("\n".join(out) + "\n")
sys.exit(0 if all(ok for _,ok in checks) else 1)
