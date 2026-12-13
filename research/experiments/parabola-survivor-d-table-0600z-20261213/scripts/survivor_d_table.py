#!/usr/bin/env python3
"""Survivor D-structure tabulation (0600z long lane) — K2238.

Consolidated machine table of all 19 known b1 moment-survivors
(18 in the calibration window [4, 10^7] + k = 115,965,452 from (10^8, 10^9]),
tabulating for each survivor:
  - k mod 4 (universe note: budget-1 boundary requires k not ≡ 1 mod 4,
    because n_b(k) = (C(k,3)+k-2)/2 is an integer only then)
  - n = n_b(k), published S candidates (S, Q) with parity Q ≡ S (mod 2)
  - D = k^2 - 5k + 8: full factorization (independent Pollard-rho +
    trial division), cross-checked against the published factorizations
  - every odd prime p | D: p mod 7 in {1,2,4} and (-7|p) = +1 (Theorem A)
  - 7 | D iff k ≡ 6 (mod 7), then v7(D) = 1 (Theorem A)
  - A = (k(k-3)/2)^2 - (k-2); Theorem B: 4A ≡ -8(2k-5) (mod D)
  - g = gcd(2A, D): factorization, odd part in {1, 7} (Theorem B corollary),
    g | N (moment congruence forces g | N)
  - moment congruence re-verification: D | N + 2A*S^2 for every published
    (S, Q) candidate
  - Theorem C: (N(2k-5) | p) = +1 for every odd p | D, p != 7, p not | N

No code from the published kits is used; survivor data (k, n, S, Q) is
embedded from the published logs (cal.log of parabola-b1-bigint-1e8-0410z
and K2236/K2237 for the big board) and re-verified from first principles.

Pure Python 3 stdlib only.
"""
import json, sys, time
from math import comb, gcd

def nb(k): return (comb(k, 3) + k - 2) // 2
def D_of(k): return k * k - 5 * k + 8
def A_of(k): return (k * (k - 3) // 2) ** 2 - (k - 2)
def N_of(n): return 2 * n * (n + 1) * (2 * n + 1) // 3

def legendre(a, p):
    a %= p
    if a == 0: return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1

def is_probable_prime(n):
    if n < 2: return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0: return n == p
    d = n - 1; r = 0
    while d % 2 == 0: d //= 2; r += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True

def pollard_rho(n):
    if n % 2 == 0: return 2
    if n % 3 == 0: return 3
    x = 2; y = 2; c = 1; d = 1
    while d == 1:
        x = (x * x + c) % n
        y = (y * y + c) % n
        y = (y * y + c) % n
        d = gcd(abs(x - y), n)
        if d == n:
            c += 1; x = y = 2; d = 1
    return d

def factorize(n):
    """Return dict prime -> exponent (complete, Pollard rho + trial)."""
    f = {}
    if n <= 1: return f
    # trial division small primes
    for p in range(2, 100000):
        if p * p > n: break
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
    if n <= 1: return f
    stack = [n]
    while stack:
        m = stack.pop()
        if m == 1: continue
        if is_probable_prime(m):
            f[m] = f.get(m, 0) + 1
            continue
        d = pollard_rho(m)
        stack.append(d)
        stack.append(m // d)
    return f

def fac_str(f):
    return "*".join(f"{p}^{e}" if e > 1 else f"{p}" for p, e in sorted(f.items()))

# ---- published survivor data (k, n, [(S, Q), ...]) ------------------------
# 18 survivors from cal.log (parabola-b1-bigint-1e8-0410z-20261213, window [4,1e7])
# + the 19th k=115,965,452 (K2235/K2236, window (1e8,1e9]).
SURVIVORS = [
    (4, 3, [(0, 14), (1, 15), (-1, 15), (2, 18), (-2, 18), (3, 23), (-3, 23)]),
    (8, 31, [(0, 1302), (4, 1696), (-4, 1696)]),
    (11, 87, [(3, 12539), (-3, 12539)]),
    (12, 115, [(0, 22330)]),
    (16, 287, [(0, 172200)]),
    (19, 493, [(3, 586373), (-3, 586373)]),
    (28, 1651, [(1, 9211801), (-1, 9211801)]),
    (56, 13887, [(16, 1247311816), (-16, 1247311816)]),
    (143, 238666, [(20, 918171699502), (-20, 918171699502)]),
    (1362, 210084640, [(174, 6689024843415486916), (-174, 6689024843415486916)]),
    (2679, 1600481928, [(558, 763056085030948881628), (-558, 763056085030948881628)]),
    (7887, 40868538490, [(631, 1464056141079105932925751), (-631, 1464056141079105932925751)]),
    (22576, 958742622687, [(10694, 2305934877611682169995410286), (-10694, 2305934877611682169995410286)]),
    (25723, 1418185232971, [(4304, 5748821159986319915996977476), (-4304, 5748821159986319915996977476)]),
    (25884, 1444982522483, [(10910, 6005478718063578222361487214), (-10910, 6005478718063578222361487214)]),
    (34095, 3302574522754, [(16301, 41321770035206286688339983623), (-16301, 41321770035206286688339983623)]),
    (2837612, 1904045538129526515, [(259722, 1143050638765222780971131227092775580747254), (-259722, 1143050638765222780971131227092775580747254)]),
    (4616155, 8197088439093158419, [(772406, 34463335129676685176954161649687326489880808), (-772406, 34463335129676685176954161649687326489880808)]),
    (115965452, 129958478442598773954675, [(10614118, 217618272811422009401577228183261292196169365559805574), (-10614118, 217618272811422009401577228183261292196169365559805574)]),
]

# published D factorizations (qr_theorem.log for 18; K2235/K2236/0434z xcheck for the big board)
PUBLISHED_D = {
    4: "2^2", 8: "2^5", 11: "2*37", 12: "2^2*23", 16: "2^3*23", 19: "2*137",
    28: "2^2*163", 56: "2^4*179", 143: "2*9871", 1362: "2*11*84011",
    2679: "2*3581827", 7887: "2*863*36017", 22576: "2^3*63695363",
    25723: "2*330772061", 25884: "2^2*3221*51991", 34095: "2*163*3565333",
    2837612: "2^2*4099*491097077", 4616155: "2*1289*8265657061",
    115965452: "2^2*11*7001*43656053933",
}

def parse_fac(s):
    f = {}
    for part in s.split("*"):
        if "^" in part:
            p, e = part.split("^"); f[int(p)] = int(e)
        else:
            f[int(part)] = 1
    return f

def main():
    t0 = time.time()
    all_ok = True
    rows = []
    print("=== 19 b1 moment-survivors: D-structure tabulation ===")
    hdr = f"{'k':>10} {'k%4':>3} {'k%7':>3} {'n_b(k)':>24} {'v2(D)':>5} {'D odd part':>34} {'g=gcd(2A,D)':>12} {'ThB':>3} {'ThC':>3} {'cong':>3} {'par':>3}"
    print(hdr)
    for (k, n_pub, cands) in SURVIVORS:
        row = {"k": k, "k_mod4": k % 4, "k_mod7": k % 7}
        ok = True
        # n_b
        n = nb(k)
        row["n"] = n
        ok &= (n == n_pub)
        # D factorization
        d = D_of(k)
        f = factorize(d)
        row["D"] = d
        row["D_fac"] = fac_str(f)
        pub = parse_fac(PUBLISHED_D[k])
        row["D_fac_match_published"] = (f == pub)
        ok &= (f == pub)
        v2 = f.get(2, 0)
        row["v2_D"] = v2
        # Theorem A: odd primes split, 7-structure
        odd_primes = sorted(p for p in f if p > 2)
        thA = True
        for p in odd_primes:
            if p == 7:
                thA &= (k % 7 == 6 and f[7] == 1)
            else:
                thA &= (p % 7 in (1, 2, 4)) and (legendre(-7 % p, p) == 1)
        if k % 7 != 6: thA &= (7 not in f)
        row["theoremA"] = thA
        ok &= thA
        row["odd_primes"] = [{"p": p, "e": f[p], "p_mod7": p % 7, "minus7_qr": (legendre((-7) % p, p) if p != 7 else None)} for p in odd_primes]
        # A, Theorem B
        A = A_of(k)
        row["A"] = A
        thB = (4 * A - (-8 * (2 * k - 5))) % d == 0
        row["theoremB"] = thB
        ok &= thB
        # g = gcd(2A, D)
        g = gcd(2 * A, d)
        gf = factorize(g)
        odd_g = [p for p in gf if p > 2]
        g_odd_ok = all(p == 7 for p in odd_g)
        row["g"] = g
        row["g_fac"] = fac_str(gf)
        row["g_odd_ok"] = g_odd_ok
        ok &= g_odd_ok
        # N, g | N, moment congruence, parity
        N = N_of(n)
        row["g_div_N"] = (N % g == 0)
        ok &= (N % g == 0)
        cong_ok = True; par_ok = True
        for (S, Q) in cands:
            cong_ok &= ((N + 2 * A * S * S) % d == 0)
            par_ok &= ((Q - S) % 2 == 0)
        row["moment_congruence_all_cands"] = cong_ok
        row["parity_all_cands"] = par_ok
        ok &= cong_ok and par_ok
        # Theorem C
        x = 2 * k - 5
        thC = True
        tc_detail = []
        for p in odd_primes:
            if p == 7: continue
            if N % p == 0:
                tc_detail.append({"p": p, "status": "p|N(no-obstr)"})
                continue
            lr = legendre(N * x, p)
            tc_detail.append({"p": p, "status": "OK" if lr == 1 else "FAIL"})
            thC &= (lr == 1)
        row["theoremC"] = thC
        row["theoremC_detail"] = tc_detail
        ok &= thC
        # print table row
        oddstr = fac_str({p: e for p, e in f.items() if p > 2}) or "1"
        print(f"{k:>10} {k%4:>3} {k%7:>3} {n:>24} {v2:>5} {oddstr:>34} {fac_str(gf):>12} {'OK' if thB else 'X':>3} {'OK' if thC else 'X':>3} {'OK' if cong_ok else 'X':>3} {'OK' if par_ok else 'X':>3}")
        rows.append(row)
        all_ok &= ok
    print()
    print("=== structural summary ===")
    from collections import Counter
    mod4 = Counter(r["k_mod4"] for r in rows)
    v2s = Counter(r["v2_D"] for r in rows)
    nodd = Counter(len([p for p in r["D_fac"].split("*") if not p.startswith("2")]) for r in rows)
    print("k mod 4 distribution:", dict(sorted(mod4.items())),
          "(k≡1 mod 4 impossible: budget-1 boundary n_b(k)=(C(k,3)+k-2)/2 non-integral)")
    print("v2(D) distribution:", dict(sorted(v2s.items())),
          "(k≡3 mod 4 => v2(D)=1 in all 8 odd-k survivors)")
    gmax = max(r["g"] for r in rows)
    print("max g over survivors:", gmax, " all g odd part in {1,7}:", all(r["g_odd_ok"] for r in rows))
    print("all 19 Theorem C PASS:", all(r["theoremC"] for r in rows))
    print("all D factorizations match published:", all(r["D_fac_match_published"] for r in rows))
    print("all moment congruences re-verified:", all(r["moment_congruence_all_cands"] for r in rows))
    print("all parities Q≡S (mod 2):", all(r["parity_all_cands"] for r in rows))
    print("all n_b match published:", all(r["n"] == s[1] for r, s in zip(rows, SURVIVORS)))
    # ---- Theorem B+ (complete determination of g) ---------------------------
    # Claim: for every budget-1 boundary board (k not ≡ 1 mod 4):
    #   g = gcd(2A, D) = (4 if 4|k else 2) * (7 if k ≡ 6 mod 7 else 1)
    # Proof sketch (mod 4 / mod 7):
    #   v2(D)=1 for k≡2,3 mod 4 (k(k-5)=2*odd); v2(D)>=2 for k≡0 mod 4.
    #   v2(2A)=1 for k≡2,3 mod 4; v2(2A)=2 for k≡0 mod 4 (A≡2 mod 4).
    #   odd part of g in {1,7} (K2233 Theorem B); 7|D iff k≡6 mod 7 (v7=1);
    #   A ≡ 0 mod 7 iff k ≡ 6 mod 7 (A mod 7 over k mod 7: 2,5,1,6,2,1,0).
    print()
    print("=== Theorem B+ : complete determination of g = gcd(2A,D) ===")
    t1 = time.time()
    bad_g = 0; bad_gn = 0; bad_nb5 = 0; cnt = 0
    for k in range(4, 300000):
        if k % 4 == 1: continue
        cnt += 1
        d = D_of(k); A = A_of(k); n = nb(k); N = N_of(n)
        g_pred = (4 if k % 4 == 0 else 2) * (7 if k % 7 == 6 else 1)
        g = gcd(2 * A, d)
        if g != g_pred: bad_g += 1
        # Theorem D: g | N fails exactly on k ≡ 6 mod 7
        if (N % g != 0) != (k % 7 == 6): bad_gn += 1
        # n_b ≡ 5 mod 7 for k ≡ 6 mod 7 (=> 7 ∤ N since 5*6*11 ≡ 1 mod 7)
        if k % 7 == 6 and n % 7 != 5: bad_nb5 += 1
    print(f"k=4..299,999 (k not ≡ 1 mod 4): {cnt} boards")
    print(f"g == (4 if 4|k else 2)*(7 if k≡6 mod 7 else 1) for all: {bad_g == 0} (mismatches {bad_g})")
    print(f"(N % g != 0) ⟺ (k ≡ 6 mod 7) for all: {bad_gn == 0} (mismatches {bad_gn})")
    print(f"n_b ≡ 5 (mod 7) on k ≡ 6 mod 7: {bad_nb5 == 0} (mismatches {bad_nb5})")
    all_ok &= (bad_g == 0) and (bad_gn == 0) and (bad_nb5 == 0)
    # ---- exact window count vs published g_not_div_N kill count -------------
    # K2236 window [94,906,269, 10^9]: g_not_div_N kills = 96,974,329.
    # Theorem D predicts this equals #{k in window: k≡6 mod 7, k not ≡ 1 mod 4}.
    t2 = time.time()
    c = 0
    for k in range(94906269, 1000000001):
        if k % 7 == 6 and k % 4 != 1: c += 1
    print(f"window [94906269, 1e9]: #{{k≡6 mod 7, k≢1 mod 4}} = {c}  (published g_not_div_N = 96,974,329)  match = {c == 96974329}")
    all_ok &= (c == 96974329)
    print(f"(B+/D checks wall {time.time()-t1:.1f}s + {time.time()-t2:.1f}s)")
    wall = time.time() - t0
    print(f"ALL_OK = {all_ok} (wall {wall:.1f}s)")
    summary = {"rows": rows, "ALL_OK": all_ok, "wall_s": round(wall, 1),
               "k_mod4_dist": dict(mod4), "v2_D_dist": dict(v2s)}
    with open("survivor_d_table_summary.json", "w") as fh:
        json.dump(summary, fh, indent=1)
    return all_ok

if __name__ == "__main__":
    ok = main()
    sys.exit(0 if ok else 1)
