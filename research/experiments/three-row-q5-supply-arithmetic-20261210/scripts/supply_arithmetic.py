#!/usr/bin/env python3
"""Supply arithmetic for the 3xm q=5 circle-template equation
    2 V^2 = U^2 + W^2 + 8      (U, V, W >= 1 for 6-point templates).

Theorem A (parity split, proved on paper in the kit README):
  (i) V = 0 (mod 4) is impossible: U, W are even, and with V = 2v, v even,
      u^2 + w^2 = 2v^2 - 2 = 6 (mod 8), not a sum of two squares.
  (ii) Even family: V = 4a + 2 (a >= 1). Then U = 4s, W = 4t with
       s^2 + t^2 = 2a(a+1), and the number of ordered (s, t), s, t >= 1, is
           P(a) = f(a) f(a+1) - [ a(a+1)/2 is a square ]
       where f(n) = sum_{d | n} chi_4(d) = r_2(n) / 4.
       The subtracted case (square triangular a) is exactly the tangent
       (Pell) family: a(a+1) = 2k^2  <=>  template (U, V, W) = (8k, 4a+2, 0)
       up to the U/W mirror.
  (iii) Odd family: V odd (V >= 3). U, W odd, U^2 + W^2 = 2(V-2)(V+2), and
       the number of ordered (U, W), U, W >= 1, is exactly
           f(V-2) f(V+2)
       (no zero reps: 2(V-2)(V+2) is twice an odd number, never a square;
        no U = W reps: U^2 = V^2 - 4 has no solution for odd V >= 3).

Consequence (supply reduction): the template supply
    S_V(x) = #{(U,V,W): 2V^2 = U^2 + W^2 + 8, U, W >= 1, V <= x}
      = sum_{a <= (x-2)/4} P(a)  +  sum_{V odd, 3 <= V <= x} f(V-2) f(V+2)
is a sum of two correlation sums of f = chi_4 * 1 (the r_2/4 function):
    T1(x) = sum_{a <= x} f(a) f(a+1)          (gap-1 correlation)
    T2(y) = sum_{n odd <= y} f(n) f(n+4)      (gap-4 correlation over odds)
and the true supply A(m) = #{solutions: max(U,V,W) <= m-1} satisfies
    S_V((m-1)/sqrt(2)) <= A(m) <= S_V(m-1),
so N_5 = Theta(m^2) <=> S_V = Theta(x) <=> T1 + T2 both linear.

This script:
 1. brute-force enumerates all solutions with max span <= L (L = 5000),
 2. verifies Theorem A per-V formulas exactly for every V <= L,
 3. computes A(m) for all m <= L+1 and cross-checks the K2043 published
    values (m = 45, 100, 200, 400, 800, 1500, 2000),
 4. computes T1, T2, S_V up to N = 10^7 and reports the growth trend
    (linear constant vs log^alpha growth),
 5. calibrates sum f(n)/x -> pi/4 and sum f(n)^2 ~ C x log x
    (the pole order behind the unconditional O(m^2 log m) upper bound).
"""
import array
import json
import math
import sys
import time

t0 = time.time()
L = int(sys.argv[1]) if len(sys.argv) > 1 else 5000      # brute span cap
N = int(sys.argv[2]) if len(sys.argv) > 2 else 10 ** 7    # sieve bound
OUT = sys.argv[3] if len(sys.argv) > 3 else "supply_arithmetic.json"

log = []


def say(*a):
    s = " ".join(str(x) for x in a)
    log.append(s)
    print(s, flush=True)


# ---------------------------------------------------------------- r2 sieve
say(f"# r2 sieve to N={N}")
r2 = array.array("i", bytes(4 * (N + 1)))
rt = math.isqrt(N)
for a in range(1, rt + 1):
    a2 = a * a
    for b in range(a, math.isqrt(N - a2) + 1):
        idx = a2 + b * b
        r2[idx] += 4 if a == b else 8
# zero-coordinate representations: n = k^2 has reps (+-k, 0), (0, +-k)
for k in range(1, rt + 1):
    r2[k * k] += 4
say(f"# sieve done t={time.time()-t0:.1f}s")

f = r2  # f(n) = r2(n)/4 ; we keep r2 and divide on the fly

# ------------------------------------------------------- brute enumeration
say(f"# brute solution enumeration, max span <= {L}")
sols = []            # (U, V, W) with U, W >= 1
per_V = {}           # V -> count
v_parity_bad = 0     # solutions with V = 0 mod 4 (must stay 0)
for V in range(1, L + 1):
    n = 2 * V * V - 8
    if n < 2:
        continue
    cnt = 0
    for W in range(1, math.isqrt(n - 1) + 1):
        u2 = n - W * W
        u = math.isqrt(u2)
        if u * u == u2 and u >= 1:
            sols.append((u, V, W))
            cnt += 1
    if cnt:
        per_V[V] = cnt
    if cnt and V % 4 == 0:
        v_parity_bad += cnt
say(f"# brute done t={time.time()-t0:.1f}s: {len(sols)} solutions with max<={L}")

# --------------------------------------------------- Theorem A verification
mismatches = []
pronic_as = []
for V in range(1, L + 1):
    n = 2 * V * V - 8
    if n < 2:
        continue
    actual = per_V.get(V, 0)
    if V % 4 == 0:
        # forbidden by Theorem A (i)
        if actual:
            mismatches.append(("parity", V, actual))
    elif V % 4 == 2:
        a = (V - 2) // 4
        if a == 0:
            expected = 0
        else:
            tri = a * (a + 1) // 2
            k = math.isqrt(tri)
            sqtri = (k * k == tri)
            if sqtri:
                pronic_as.append(a)
            expected = (r2[a] // 4) * (r2[a + 1] // 4) - (1 if sqtri else 0)
        if actual != expected:
            mismatches.append(("even", V, actual, expected))
    else:
        expected = (r2[V - 2] // 4) * (r2[V + 2] // 4)
        if actual != expected:
            mismatches.append(("odd", V, actual, expected))

say(f"# Theorem A per-V formula check (all V <= {L}): "
    f"mismatches={len(mismatches)} parity_violations={v_parity_bad}")
if mismatches:
    for mm in mismatches[:20]:
        say("  MISMATCH", mm)

# ------------------------------------------------------------- A(m) counts
maxspans = sorted(max(s) for s in sols)
# A(m) = #{solutions with max span <= m-1}


def A_of(m):
    # number of maxspans <= m-1
    key = m - 1
    lo, hi = 0, len(maxspans)
    while lo < hi:
        mid = (lo + hi) // 2
        if maxspans[mid] <= key:
            lo = mid + 1
        else:
            hi = mid
    return lo


k2043_stats = {45: 18, 100: 48, 200: 92, 400: 198, 800: 392,
               1500: 738, 2000: 984}
k2043_check = {}
for m, expect in sorted(k2043_stats.items()):
    got = A_of(m)
    k2043_check[m] = {"expected": expect, "got": got,
                      "match": got == expect}
say("# K2043 published supply cross-check:",
    "ALL MATCH" if all(v["match"] for v in k2043_check.values())
    else "MISMATCH", json.dumps(k2043_check))

# family split of A(m)
maxspans_even = sorted(max(s) for s in sols if s[1] % 4 == 2)
maxspans_odd = sorted(max(s) for s in sols if s[1] % 4 == 1 or s[1] % 4 == 3)


def prefix_le(arr, key):
    lo, hi = 0, len(arr)
    while lo < hi:
        mid = (lo + hi) // 2
        if arr[mid] <= key:
            lo = mid + 1
        else:
            hi = mid
    return lo


A_table = []
for m in [45, 100, 200, 400, 800, 1500, 2000, 3000, 4000, 5000, L + 1]:
    if m - 1 > L:
        continue
    A = A_of(m)
    Ae = prefix_le(maxspans_even, m - 1)
    Ao = prefix_le(maxspans_odd, m - 1)
    A_table.append({"m": m, "A": A, "A_over_m": A / m,
                    "even": Ae, "odd": Ao})
say("# A(m) family split (m, A, A/m, even, odd):")
for row in A_table:
    say(f"  m={row['m']:5d}  A={row['A']:6d}  A/m={row['A_over_m']:.4f}"
        f"  even={row['even']:5d} odd={row['odd']:5d}")

# ----------------------------------------------- T1, T2, S_V growth to N
say(f"# correlation sums T1, T2, S_V up to {N}")
checkpoints = sorted(set(
    [10 ** e * m for e in range(3, 8) for m in (1, 2, 5)] + [N]))
checkpoints = [c for c in checkpoints if c <= N]
growth = []
cp_set = set(checkpoints)
T1 = 0
T2 = 0
SV = 0
sum_f = 0
sum_f2 = 0
prev = None
for n in range(1, N + 1):
    fn = r2[n] // 4
    sum_f += fn
    sum_f2 += fn * fn
    if n + 1 <= N:
        T1 += fn * (r2[n + 1] // 4)
    if n >= 3 and n % 2 == 1 and n + 4 <= N:
        T2 += fn * (r2[n + 4] // 4)
    # S_V(x) for x = n: add per-V counts for V = n
    if n <= N - 2:
        if n % 4 == 2:
            a = (n - 2) // 4
            if a >= 1:
                tri = a * (a + 1) // 2
                k = math.isqrt(tri)
                SV += (r2[a] // 4) * (r2[a + 1] // 4) - (1 if k * k == tri else 0)
        elif n % 2 == 1 and n >= 3:
            SV += (r2[n - 2] // 4) * (r2[n + 2] // 4)
    if n in cp_set:
        row = {"x": n, "T1": T1, "T1_over_x": T1 / n,
               "T2": T2, "T2_over_x": T2 / n,
               "SV": SV, "SV_over_x": SV / n,
               "sum_f_over_x": sum_f / n,
               "sum_f2_over_xlogx": sum_f2 / (n * math.log(n))}
        if prev is not None:
            # local log-log slope of SV/x vs log x
            if prev["SV_over_x"] > 0 and row["SV_over_x"] > 0:
                num = math.log(row["SV_over_x"] / prev["SV_over_x"])
                den = math.log(math.log(n) / math.log(prev["x"]))
                row["alpha_local"] = num / den if den else None
        growth.append(row)
        prev = row
say("# x, T1/x, T2/x, S_V/x, alpha_local(SV):")
for row in growth:
    al = row.get("alpha_local")
    say(f"  x={row['x']:9d}  T1/x={row['T1_over_x']:.4f}"
        f"  T2/x={row['T2_over_x']:.4f}  SV/x={row['SV_over_x']:.4f}"
        f"  alpha={al if al is None else round(al, 3)}")
say(f"# calibration: sum_f/x at N = {sum_f / N:.5f} (pi/4 = "
    f"{math.pi / 4:.5f})")
say(f"# sum_f2/(x log x) at N = {sum_f2 / (N * math.log(N)):.4f}")

# ------------------------------------------------- gap scan (constants c_h)
say("# gap scan: c_h = (1/x) sum_{n<=x, n in class} f(n) f(n+h), x = 10^6")
XG = N // 10 if N >= 10 ** 7 else N
gap_scan = []
for h in range(1, 33):
    call = 0
    codd = 0
    c1mod4 = 0
    for n in range(1, XG + 1):
        if n + h > N:
            break
        fn = r2[n] // 4
        fh = r2[n + h] // 4
        p = fn * fh
        call += p
        if n % 2 == 1:
            codd += p
            if n % 4 == 1:
                c1mod4 += p
    gap_scan.append({"h": h, "all_over_x": call / XG,
                     "odd_over_x": codd / XG,
                     "n1mod4_per_class": c1mod4 / (XG / 4)})
    say(f"  h={h}: all/x={call / XG:.4f}  odd/x={codd / XG:.4f}"
        f"  per n=1mod4: {c1mod4 / (XG / 4):.4f}")

# ------------------------------------------------------------- sqtri list
sqtri = []
a = 1
while a * (a + 1) // 2 <= (L // 4 + 2) ** 2 * 2:
    tri = a * (a + 1) // 2
    k = math.isqrt(tri)
    if k * k == tri:
        sqtri.append(a)
    a += 1
    if a > 20000:
        break
say("# square-triangular a (tangent/Pell family) up to", L, ":", sqtri[:12])

result = {
    "params": {"L": L, "N": N},
    "theorem_A": {
        "mismatches": len(mismatches),
        "parity_violations_V0mod4": v_parity_bad,
        "brute_solutions_maxle_L": len(sols),
        "pronic_sqtri_a_up_to_L": pronic_as,
    },
    "k2043_crosscheck": k2043_check,
    "A_table": A_table,
    "growth": growth,
    "gap_scan": gap_scan,
    "calibration": {
        "sum_f_over_x": sum_f / N,
        "pi_over_4": math.pi / 4,
        "sum_f2_over_xlogx": sum_f2 / (N * math.log(N)),
    },
    "sqtri_list": sqtri[:20],
    "elapsed_s": time.time() - t0,
}
with open(OUT, "w") as fh:
    json.dump(result, fh, indent=1)
say(f"# wrote {OUT}  elapsed={time.time()-t0:.1f}s")
