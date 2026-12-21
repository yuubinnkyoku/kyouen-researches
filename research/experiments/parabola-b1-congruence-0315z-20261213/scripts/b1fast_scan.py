#!/usr/bin/env python3
# b1fast_scan.py — INDEPENDENT Python implementation of the budget-1 moment
# test by direct quadratic-congruence solving (0315z session, 2026-12-13).
#
# Same mathematical content as b1fast_scan.mjs (JS main implementation), but
# written fresh against the K2226 lemma statement:
#   budget-1 board (C(k,3)+k-1 odd), n = (C(k,3)+k-2)//2, |S| <= Smax =
#   6n//(k(k-3)), D = k^2-5k+8, 2A = k^2(k-3)^2/2 - 2(k-2),
#   N = 2n(n+1)(2n+1)//3; kill unless some S with D | N + 2A*S^2 and
#   (N+2A*S^2)/D == S (mod 2).
# Congruence path: g = gcd(2A, D); need g | N; S^2 == c (mod D') with
#   D' = D//g, c = (-N//g) * inverse(2A//g, D') mod D';
#   in-range roots: S^2 = c + j*D' for 0 <= j <= (Smax^2 - c)//D'.
#
# Usage: python3 b1fast_scan.py <kmin> <kmax> [all]
#   Prints one JSON line per SURVIVOR (or per board with `all`).
import sys, json, math

def moment_test(k):
    C3 = k*(k-1)*(k-2)//6
    if (C3 + k - 1) % 2 == 0:
        return None  # budget-0 board (k = 1 mod 4): K2223
    n = (C3 + k - 2)//2
    D = k*k - 5*k + 8
    A2 = k*k*(k-3)*(k-3)//2 - 2*(k-2)
    N = 2*n*(n+1)*(2*n+1)//3
    Smax = (6*n)//(k*(k-3))
    g = math.gcd(A2 % D, D)
    if N % g != 0:
        return {"k": k, "verdict": "kill", "why": "g_not_div_N"}
    Dp = D//g
    if Dp == 1:
        surs = []
        for S in range(0, Smax+1):
            sumsq = (N + A2*S*S)//D
            if sumsq % 2 == S % 2:
                surs.append({"S": S, "sumsq": str(sumsq)})
                if len(surs) > 4096: break
        if surs:
            return {"k": k, "verdict": "survive", "why": "Dp1", "survivors": surs}
        return {"k": k, "verdict": "kill", "why": "parity_Dp1"}
    a = (A2//g) % Dp
    c = ((-(N//g)) % Dp) * pow(a, -1, Dp) % Dp
    J = (Smax*Smax - c)//Dp
    surs = []
    for j in range(0, J+1):
        T = c + j*Dp
        s = math.isqrt(T)
        if s*s == T and s <= Smax:
            S = s
            sumsq = (N + A2*S*S)//D
            if sumsq % 2 == S % 2:
                surs.append({"S": S, "sumsq": str(sumsq)})
    if surs:
        return {"k": k, "verdict": "survive", "survivors": surs,
                "n": str(n), "D": D, "Smax": Smax, "g": g, "Dp": Dp, "c": c}
    return {"k": k, "verdict": "kill", "why": "no_inrange_root" if J >= 0 else "c_gt_smaxsq",
            "n": str(n), "D": D, "Smax": Smax, "g": g, "Dp": Dp, "c": c}

def main():
    kmin, kmax = int(sys.argv[1]), int(sys.argv[2])
    show_all = len(sys.argv) > 3 and sys.argv[3] == "all"
    kills = surv = skipped = 0
    for k in range(kmin, kmax+1):
        if k < 4: continue
        r = moment_test(k)
        if r is None:
            skipped += 1; continue
        if r["verdict"] == "kill":
            kills += 1
            if show_all: print(json.dumps(r))
        else:
            surv += 1
            print(json.dumps(r))
    print(f"# b1fast_scan.py: k={kmin}..{kmax}: kills={kills} survivors={surv} skipped={skipped}",
          file=sys.stderr)

main()
