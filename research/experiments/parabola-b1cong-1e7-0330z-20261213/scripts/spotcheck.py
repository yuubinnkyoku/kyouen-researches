#!/usr/bin/env python3
# spotcheck.py — independent verification of b1cong at large k by direct
# S-iteration (the published method), on:
#  - the 4 new survivors (full direct scan of their S range)
#  - all k in a few random windows (full direct scan)
#  - k with high 2-adic valuation of D (stress sqrt_mod_2power paths)
import sys, random
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import b1cong

def C3(k):
    return k * (k - 1) * (k - 2) // 6

def direct_valid(k):
    n = (C3(k) + k - 2) // 2
    D = k * k - 5 * k + 8
    A = (k * k * (k - 3) * (k - 3)) // 4 - (k - 2)
    N = 2 * n * (n + 1) * (2 * n + 1) // 3
    Smax = (6 * n) // (k * (k - 3))
    out = []
    for S in range(-Smax, Smax + 1):
        if (N + 2 * A * S * S) % D == 0:
            out.append(S)
    return n, D, Smax, out

def cong_valid(k, sc):
    n = (C3(k) + k - 2) // 2
    D = k * k - 5 * k + 8
    A = (k * k * (k - 3) * (k - 3)) // 4 - (k - 2)
    N = 2 * n * (n + 1) * (2 * n + 1) // 3
    Smax = (6 * n) // (k * (k - 3))
    cof, facs = sc.factor_chunk(k, k + 1)
    fac = list(facs[0])
    if cof[0] > 1:
        assert b1cong.is_probable_prime(cof[0])
        fac.append((cof[0], 1))
    return sc.valid_S(k, n, D, A, N, Smax, fac), fac

def main():
    random.seed(20261213)
    kmax = 10 ** 6
    sc = b1cong.Scanner(kmax)
    fails = 0
    # 1) the 4 survivors, full direct scan
    for k in (22576, 25723, 25884, 34095):
        n, D, Smax, dirS = direct_valid(k)
        cgS, fac = cong_valid(k, sc)
        ok = dirS == cgS
        print(f"k={k} n={n} D={D} Smax={Smax}: direct={dirS} cong={cgS} {'OK' if ok else 'FAIL'}")
        print(f"  D factors: {fac}")
        if not ok:
            fails += 1
    # 2) random windows: all k in [r, r+40) for r in (1e5, 1e6), 6 windows
    windows = [random.randint(100001, 999960) for _ in range(6)]
    for r in windows:
        for k in range(r, r + 40):
            if (C3(k) + k - 1) % 2 == 0:
                continue
            _, _, _, dirS = direct_valid(k)
            cgS, _ = cong_valid(k, sc)
            if dirS != cgS:
                print(f"MISMATCH k={k}: direct={dirS} cong={cgS}")
                fails += 1
        print(f"window [{r},{r+40}) checked")
    # 3) high 2-adic valuation stress: find k in (1e5, 1e6) with v2(D) >= 8
    found = 0
    k = 100001
    while found < 8 and k <= kmax:
        D = k * k - 5 * k + 8
        v, t = 0, D
        while t % 2 == 0:
            t //= 2; v += 1
        if v >= 8 and (C3(k) + k - 1) % 2 == 1:
            _, _, _, dirS = direct_valid(k)
            cgS, _ = cong_valid(k, sc)
            st = "OK" if dirS == cgS else "FAIL"
            print(f"v2(D)={v} k={k}: direct={dirS} cong={cgS} {st}")
            if dirS != cgS:
                fails += 1
            found += 1
        k += 1
    print(f"# spotcheck: fails={fails} {'ALL PASS' if fails == 0 else 'FAILED'}")

if __name__ == '__main__':
    main()
