#!/usr/bin/env python3
"""Fourth-system third-party xcheck of K2229: x^2+7 = 23*2^c complete solution.

0434z long-term lane. Implemented from the published K2229 item and kit README
text ONLY (kit scripts not executed). Published systems: JS scalar+element scan
(certificate.mjs), JS BigInt matrix power (cert28_fast.mjs), Python matrix power
(indep_certificate.py). This is the 4th system: independent 2x2 matrix powers
mod 2^K, one direct 2^24+26 scan, exact Z[omega] pair arithmetic, plus numeric
checks of the paper proof's core steps (parity lemma, norm/valuation tracking).

Completeness structure being verified (as published):
  - preperiod [0, K): direct scan, hits {2} (q) / {3} (t) only
  - state(K) == state(K + 2^(K-2)) mod 2^K  => cycle from d=K, period | 2^(K-2)
  - cycle window [K, K + 2^(K-2)): exactly one hit, delta=530211 (odd, q) /
    eta=12664569 (1 mod 4, t)
  - kill: mod 11 (q pass {2,8} all even, period 10) / mod 29 (t pass {3},
    3 mod 4, period 28)
NOTE from this xcheck's first pass: pure periodicity from d=0 is FALSE
(det M = 2, non-invertible mod 2^K); the preperiod handling in the published
kit is essential and correct.
"""
import sys, math

def mulw(p, q, r, s):
    """(p + q*w)(r + s*w), w^2 = w - 2."""
    return (p*r - 2*q*s, p*s + q*r + q*s)

def mulwbar(p, q, r, s):
    """(p + q*w)(r + s*wbar), wbar = 1 - w, w*wbar = 2."""
    return (p*r + 2*q*s + p*s, q*r - p*s)

def seqs(n, mod=None):
    qs, ts = [], []
    pq, pt = (3, 2), (3, 2)
    for d in range(n):
        qs.append(pq[1]); ts.append(pt[1])
        pq = mulw(pq[0], pq[1], 0, 1)
        pt = mulwbar(pt[0], pt[1], 0, 1)
        if mod:
            pq = (pq[0] % mod, pq[1] % mod)
            pt = (pt[0] % mod, pt[1] % mod)
    return qs, ts

def matmul(A, B, m):
    return ((A[0][0]*B[0][0] + A[0][1]*B[1][0]) % m, (A[0][0]*B[0][1] + A[0][1]*B[1][1]) % m), \
           ((A[1][0]*B[0][0] + A[1][1]*B[1][0]) % m, (A[1][0]*B[0][1] + A[1][1]*B[1][1]) % m)

def matpow(A, e, m):
    R = ((1, 0), (0, 1))
    while e:
        if e & 1: R = matmul(R, A, m)
        A = matmul(A, A, m)
        e >>= 1
    return R

M = ((0, 1), (-2, 1))

def state_at(s0, d, m):
    P = matpow(M, d, m)
    return ((P[0][0]*s0[0] + P[0][1]*s0[1]) % m, (P[1][0]*s0[0] + P[1][1]*s0[1]) % m)

def main():
    ok = True
    def chk(name, cond):
        nonlocal ok
        print(("PASS " if cond else "FAIL ") + name)
        ok &= bool(cond)

    # ---------- V1: definitions vs published initial runs ----------
    qs, ts = seqs(8)
    chk("V1 q initial run == [2,5,1,-9,-11,7]", qs[:6] == [2, 5, 1, -9, -11, 7])
    chk("V1 t initial run == [2,-3,-7,-1,13]", ts[:5] == [2, -3, -7, -1, 13])
    chk("V1 both satisfy u_{d+2}=u_{d+1}-2u_d",
        all(qs[d+2] == qs[d+1] - 2*qs[d] for d in range(6)) and
        all(ts[d+2] == ts[d+1] - 2*ts[d] for d in range(6)))
    # mid-range cross-check: pair arithmetic vs scalar recurrence, mod 2^60
    m60 = 1 << 60
    qsp, tsp = seqs(5000, mod=m60)
    q0, q1, t0, t1 = 2, 5, 2, -3
    agree = True
    for d in range(5000):
        if q0 % m60 != qsp[d] or t0 % m60 != tsp[d]: agree = False; break
        q0, q1 = q1, q1 - 2*q0
        t0, t1 = t1, t1 - 2*t0
    chk("V1 pair arithmetic == scalar recurrence for d<5000 (mod 2^60)", agree)

    # ---------- P2: rho, rhobar, norms ----------
    chk("P2 rho*rhobar = 23 (rho = 3+2w = 4+sqrt(-7))", mulwbar(3, 2, 3, 2) == (23, 0))
    chk("P2 w*wbar = 2", mulwbar(0, 1, 0, 1) == (2, 0))

    # ---------- V2: cycle periodicity from d=K (published form) ----------
    for K in (26, 28):
        m = 1 << K
        per = 1 << (K - 2)
        for s0, name in [((2, 5), "q"), ((2, -3), "t")]:
            sK = state_at(s0, K, m)
            sKp = state_at(s0, K + per, m)
            chk(f"V2 K={K} {name}: state({K}) == state({K}+2^{K-2}) mod 2^{K} (cycle from d={K})", sK == sKp)
    # cross-anchor with published cert28_fast value state(28) = [6469, 268360583] (q family)
    s28 = state_at((2, 5), 28, 1 << 28)
    chk("V2b state(28) q mod 2^28 == [6469, 268360583] (published anchor)", s28 == (6469, 268360583))

    # ---------- V3: direct scan [0, 2^24+26) mod 2^26 ----------
    m = 1 << 26
    K = 26
    qhits, thits = [], []
    q0, q1, t0, t1 = 2 % m, 5 % m, 2 % m, (-3) % m
    for d in range((1 << 24) + K):
        if q0 == 1 or q0 == m - 1: qhits.append(d)
        if t0 == 1 or t0 == m - 1: thits.append(d)
        q0, q1 = q1, (q1 - 2*q0) % m
        t0, t1 = t1, (t1 - 2*t0) % m
    chk("V3 q preperiod hits in [0,26) == {2}", [d for d in qhits if d < K] == [2])
    chk("V3 t preperiod hits in [0,26) == {3}", [d for d in thits if d < K] == [3])
    win_q = [d for d in qhits if K <= d < K + (1 << 24)]
    win_t = [d for d in thits if K <= d < K + (1 << 24)]
    chk(f"V3 q cycle window [26,26+2^24) hits == {{530211}} (got {win_q})", win_q == [530211])
    chk(f"V3 t cycle window [26,26+2^24) hits == {{12664569}} (got {win_t})", win_t == [12664569])
    chk("V3 no extra q hits beyond window end", [d for d in qhits if d >= K + (1 << 24)] == [])
    chk("V3 no extra t hits beyond window end", [d for d in thits if d >= K + (1 << 24)] == [])
    chk("V3 delta=530211 odd; eta=12664569 == 1 mod 4", 530211 % 2 == 1 and 12664569 % 4 == 1)
    chk("V3 eta_28=62996217 == eta_26 mod 2^24 (62996217-12664569 == 3*2^24)",
        62996217 % (1 << 24) == 12664569 and 62996217 - 12664569 == 3 * (1 << 24))

    # ---------- V4: K=28 lift among candidates ----------
    m28 = 1 << 28
    cands_q = [2] + [530211 + j * (1 << 24) for j in range(4)] + [2 + j * (1 << 24) for j in range(1, 4)]
    hits_q28 = []
    for d in cands_q:
        st = state_at((2, 5), d, m28)
        if st[0] == 1 or st[0] == m28 - 1: hits_q28.append(d)
    chk(f"V4 q hits mod 2^28 among 8 candidates == {{2, 530211}} (delta K-independent) (got {sorted(hits_q28)})",
        sorted(hits_q28) == [2, 530211])
    cands_t = [3] + [12664569 + j * (1 << 24) for j in range(4)] + [3 + j * (1 << 24) for j in range(1, 4)]
    hits_t28 = []
    for d in cands_t:
        st = state_at((2, -3), d, m28)
        if st[0] == 1 or st[0] == m28 - 1: hits_t28.append(d)
    chk(f"V4 t hits mod 2^28 among 8 candidates == {{3, 62996217}} (eta_28) (got {sorted(hits_t28)})",
        sorted(hits_t28) == [3, 62996217])
    # preperiod mod 2^28: for d < 60, |q_d| < 2^28 so mod-hit <=> exact +-1
    qe, te = seqs(28)
    chk("V4 |q_d|,|t_d| < 2^28 for d<28 (preperiod exact reasoning valid; growth ~2^(d/2))",
        all(abs(v) < m28 for v in qe) and all(abs(v) < m28 for v in te))
    chk("V4 preperiod [0,28) mod 2^28 hits: q {2}, t {3} only",
        [d for d in range(28) if abs(qe[d]) == 1] == [2] and [d for d in range(28) if abs(te[d]) == 1] == [3])

    # ---------- V5: mod 11 / mod 29 pass sets, periods, kill ----------
    qs11, _ = seqs(10, mod=11)
    pass11 = [d for d in range(10) if qs11[d] in (1, 10)]
    chk(f"V5 mod 11 q pass set == {{2,8}} all even (got {pass11})", pass11 == [2, 8] and all(d % 2 == 0 for d in pass11))
    chk("V5 mod 11 state(10) == state(0) (period | 10; pattern excludes 1,2,5 => exact 10)",
        state_at((2, 5), 10, 11) == (2, 5))
    _, ts29 = seqs(28, mod=29)
    pass29 = [d for d in range(28) if ts29[d] in (1, 28)]
    chk(f"V5 mod 29 t pass set == {{3}} (3 mod 4) (got {pass29})", pass29 == [3])
    chk("V5 mod 29 state(28) == state(0) (period | 28; pattern => exact 28)",
        state_at((2, -3), 28, 29) == (2, (-3) % 29))

    # ---------- V6: kill logic ----------
    chk("V6 q: d>=26 hits all odd (delta odd, period 2^24 even) + mod 11 needs d even => only d=2",
        530211 % 2 == 1 and (1 << 24) % 2 == 0)
    chk("V6 t: d>=26 hits all 1 mod 4 (eta 1 mod 4, 2^24 = 0 mod 4) + mod 29 needs 3 mod 4 => only d=3",
        12664569 % 4 == 1 and (1 << 24) % 4 == 0)

    # ---------- V7: solutions from hits ----------
    p = (3, 2)
    for _ in range(2): p = mulw(p[0], p[1], 0, 1)
    chk(f"V7 q hit d=2: x = 2p_2+q_2 = {2*p[0]+p[1]} (expect -19), c=4", 2*p[0] + p[1] == -19)
    pt = (3, 2)
    for _ in range(3): pt = mulwbar(pt[0], pt[1], 0, 1)
    chk(f"V7 t hit d=3: x = 2s_3+t_3 = {2*pt[0]+pt[1]} (expect -27), c=5", 2*pt[0] + pt[1] == -27)
    chk("V7 19^2+7 == 23*16, 27^2+7 == 23*32, 4^2+7 == 23*1",
        19**2 + 7 == 368 and 27**2 + 7 == 736 and 4**2 + 7 == 23)

    # ---------- V8: brute force c <= 200 ----------
    sols = set()
    for c in range(201):
        n = 23 * (1 << c) - 7
        r = math.isqrt(n)
        if r * r == n:
            sols |= {(r, c), (-r, c)}
    expected = {(-27, 5), (-19, 4), (-4, 0), (4, 0), (19, 4), (27, 5)}
    chk(f"V8 brute force c<=200 == 6 claimed solutions (got {sorted(sols)})", sols == expected)

    # ---------- V9: exact scan d <= 2000 ----------
    q0, q1, t0, t1 = 2, 5, 2, -3
    qh, th = [], []
    for d in range(2001):
        if q0 in (1, -1): qh.append((d, q0))
        if t0 in (1, -1): th.append((d, t0))
        q0, q1 = q1, q1 - 2*q0
        t0, t1 = t1, t1 - 2*t0
    chk(f"V9 exact |q_d|=1 d<=2000 only at (2,1) (got {qh})", qh == [(2, 1)])
    chk(f"V9 exact |t_d|=1 d<=2000 only at (3,-1) (got {th})", th == [(3, -1)])

    # ---------- P1: parity lemma core ----------
    pl = True
    for a in range(1, 9):
        for b in range(1, 9):
            for eps in (0, 1):
                z = (1, 0)
                for _ in range(a): z = mulw(z[0], z[1], 0, 1)
                for _ in range(b): z = mulwbar(z[0], z[1], 0, 1)
                if eps == 1: z = mulw(z[0], z[1], 3, 2)
                else: z = mulwbar(z[0], z[1], 3, 2)
                if z[1] % 2 != 0: pl = False
                nrm = mulwbar(z[0], z[1], z[0], z[1])  # z * conj(z): conj in wbar-form is (z0, z1)
                if nrm != (2 ** (a + b) * 23, 0): pl = False
    chk("P1 parity lemma core: w^a*wbar^b*rho^eps*rhobar^(1-eps) (1<=a,b<=8) has EVEN w-coeff and norm 2^(a+b)*23", pl)

    print()
    print("OVERALL:", "XCHECK-0434Z-EQ23 OK (4th system)" if ok else "FAIL")
    sys.exit(0 if ok else 1)

main()
