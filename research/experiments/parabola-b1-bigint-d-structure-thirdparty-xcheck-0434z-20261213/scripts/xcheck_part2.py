#!/usr/bin/env python3
# XCHECK-0434Z Part 2 (V-E, V-G, V-B2): independent reproduction of the 0410z
# parabola-b1-bigint-1e8 kit claims for b1 boards (k % 4 != 1) in [4, 1e4],
# plus a second independent method (j-scan) for survivor k=115,965,452.
#
# No kit code is used. Formulas re-derived from published anchors:
#   n_b(k) = (C(k,3) + k - 1) // 2          (verified in Part 1 V-A)
#   D = k^2 - 5k + 8,  A = (k(k-3)//2)^2 - (k-2)
#   N = 2n(n+1)(2n+1)//3
#   moment condition (published pin rule): exists S in [0, Smax] with
#     D | N + 2A*S^2  AND  parity Q = S (mod 2), Q = (N + 2A*S^2)/D.
#     (Parity is a genuine necessary condition: t^2 = t (mod 2) for every
#      integer t, so Q = sum(t_i^2) = sum(t_i) = S (mod 2). The congruence
#      D | N + 2A*S^2 alone does NOT enforce it: k=232 has the unique
#      candidate S=40 with Q odd, correctly killed by the published sweep.
#      First pass of this xcheck missed the parity filter -> false alarm,
#      disclosed in the kit README.)
#     Smax = 6*(n-1)//(k*(k-3))   (K2226 erratum: |sum(u)| <= 3n-3)
#   QR kill (Theorem C necessary condition): some odd prime p | D, p != 7,
#     p not dividing N, with Legendre(N*(2k-5), p) == -1.
#     (p=7 is excluded unconditionally: 7|D <=> k=6 mod 7 => 7|(2k-5) =>
#      Theorem B gives 7|A, so 7 is always absorbed into g = gcd(2A,D).)
import sys, time
from math import isqrt, gcd

def nb(k): return (k*(k-1)*(k-2)//6 + k - 1)//2
def params(k):
    n = nb(k)
    D = k*k - 5*k + 8
    A = (k*(k-3)//2)**2 - (k-2)
    N = 2*n*(n+1)*(2*n+1)//3
    return n, D, A, N

out = []
def P(*a):
    s = " ".join(str(x) for x in a)
    out.append(s); print(s, flush=True)

checks = []
def check(name, cond, detail=""):
    checks.append((name, bool(cond)))
    P(("[%s] %s" % ("PASS" if cond else "FAIL", name)) + ((" " + detail) if detail else ""))

# ---------- V-E: QR-only kill reproduction (Theorem C necessary condition) ----------
t0 = time.time()
P("== V-E: QR-only kill, k in [4,10000], b1 boards (k%4!=1) ==")
qr_kill = set(); qr_pass = set()
for k in range(4, 10001):
    if k % 4 == 1: continue
    n, D, A, N = params(k)
    killed = False
    d = D
    while d % 2 == 0: d //= 2
    p = 3
    while p*p <= d and not killed:
        if d % p == 0:
            while d % p == 0: d //= p
            if p != 7 and N % p != 0:
                a = (N % p) * ((2*k - 5) % p) % p
                if a != 0 and pow(a, (p-1)//2, p) == p - 1:
                    killed = True
        p += 2
    if not killed and d > 1 and d != 7 and N % d != 0:
        a = (N % d) * ((2*k - 5) % d) % d
        if a != 0 and pow(a, (d-1)//2, d) == d - 1:
            killed = True
    (qr_kill if killed else qr_pass).add(k)
P("boards=%d qr_kill=%d qr_pass=%d (%.1fs)" % (len(qr_kill)+len(qr_pass), len(qr_kill), len(qr_pass), time.time()-t0))
check("V-E-1 b1 board count == 7498", len(qr_kill)+len(qr_pass) == 7498)
check("V-E-2 QR-only kills == 5106", len(qr_kill) == 5106, "got %d" % len(qr_kill))
check("V-E-3 QR-pass == 2392", len(qr_pass) == 2392, "got %d" % len(qr_pass))

# ---------- V-G: brute-force b1 moment scan ----------
t1 = time.time()
P("== V-G: brute-force moment scan, k in [4,10000], b1 boards ==")
PUB = {  # from cal.log SURVIVE lines (k<=1e4), nonnegative-S entries only
 4: [(0,14),(1,15),(2,18),(3,23)],
 8: [(0,1302),(4,1696)],
 11: [(3,12539)],
 12: [(0,22330)],
 16: [(0,172200)],
 19: [(3,586373)],
 28: [(1,9211801)],
 56: [(16,1247311816)],
 143: [(20,918171699502)],
 1362: [(174,6689024843415486916)],
 2679: [(558,763056085030948881628)],
 7887: [(631,1464056141079105932925751)],
}
PUB_N = {4:3, 8:31, 11:87, 12:115, 16:287, 19:493, 28:1651, 56:13887,
         143:238666, 1362:210084640, 2679:1600481928, 7887:40868538490}
my_surv = {}
boards = 0
for k in range(4, 10001):
    if k % 4 == 1: continue
    boards += 1
    n, D, A, N = params(k)
    Smax = 6*(n-1)//(k*(k-3))
    Nm = N % D; twoAm = (2*A) % D
    cands = []
    for S in range(Smax+1):
        if (Nm + twoAm*(S*S % D)) % D == 0:
            Q = (N + 2*A*S*S)//D
            if Q % 2 == S % 2:   # published pin rule parity filter
                cands.append((S, Q))
    if cands: my_surv[k] = cands
P("boards=%d kills=%d survivors=%d (%.1fs)" % (boards, boards-len(my_surv), len(my_surv), time.time()-t1))
P("survivor ks: %s" % sorted(my_surv))
check("V-G-1 boards == 7498", boards == 7498)
check("V-G-2 moment kills == 7486", boards-len(my_surv) == 7486, "got %d" % (boards-len(my_surv)))
check("V-G-3 survivor set == published 12", set(my_surv) == set(PUB), "got %s" % sorted(my_surv))
ok_c = True; ok_n = True
for k in sorted(PUB):
    if my_surv.get(k) != PUB[k]:
        ok_c = False; P("  CANDS MISMATCH k=%d: mine=%s pub=%s" % (k, my_surv.get(k), PUB[k]))
    if nb(k) != PUB_N[k]:
        ok_n = False; P("  N MISMATCH k=%d: mine=%d pub=%d" % (k, nb(k), PUB_N[k]))
check("V-G-4 all survivor (S,Q) candidate lists match cal.log, all digits", ok_c)
check("V-G-5 all survivor n_b values match cal.log", ok_n)
check("V-G-6 QR-killed boards are all moment-killed (QR kill => no S)", qr_kill.isdisjoint(set(my_surv)))
check("V-G-7 all 12 survivors are QR-pass", set(my_surv) <= qr_pass)
ok_p = True
for k in sorted(PUB):
    for (S, Q) in PUB[k]:
        if Q % 2 != S % 2: ok_p = False; P("  PARITY FAIL in published cands k=%d S=%d" % (k, S))
check("V-G-8 all published cands satisfy pin-rule parity Q=S (mod 2)", ok_p)
# near-miss disclosure: k=232 has a congruence solution killed only by parity
n, D, A, N = params(232)
Smax232 = 6*(n-1)//(232*229)
c232 = [S for S in range(Smax232+1) if (N + 2*A*S*S) % D == 0]
P("k=232 disclosure: congruence-only cands=%s (all fail parity -> correctly killed)" %
  [(S, (N + 2*A*S*S)//D, ((N + 2*A*S*S)//D) % 2, S % 2) for S in c232])
check("V-G-9 k=232 congruence solution exists but fails parity (kill confirmed)", c232 == [40])

# ---------- V-B2: j-scan second independent check of survivor k=115965452 ----------
t2 = time.time()
P("== V-B2: j-scan (S^2 = c + j*D') for k=115965452 ==")
k = 115965452
n, D, A, N = params(k)
g = gcd(2*A, D)
check("V-B2-0 g | N", N % g == 0)
Dp = D // g
c = (-(N//g) * pow((2*A//g) % Dp, -1, Dp)) % Dp
Smax = 6*(n-1)//(k*(k-3))
P("n=%d" % n)
P("D=%d g=%d D'=%d Smax=%d (published Smax=57982726)" % (D, g, Dp, Smax))
check("V-B2-1 Smax == 57982726", Smax == 57982726)
found = []
v = c; j = 0
while v <= Smax*Smax:
    r = isqrt(v)
    if r*r == v: found.append(r)
    j += 1; v = c + j*Dp
P("S roots in [0,Smax]: %s" % found)
check("V-B2-2 unique S root == 10614118", found == [10614118], "got %s" % found)
PUBQ = 217618272811422009401577228183261292196169365559805574
for S in found:
    Q = (N + 2*A*S*S)//D
    P("S=%d Q=%d" % (S, Q))
    check("V-B2-3 Q(S=%d) matches published, all digits" % S, Q == PUBQ)

P("total: %d/%d checks PASS" % (sum(1 for _,ok in checks if ok), len(checks)))
import os
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "output", "xcheck_part2_output.txt"), "w") as f:
    f.write("\n".join(out) + "\n")
sys.exit(0 if all(ok for _,ok in checks) else 1)
