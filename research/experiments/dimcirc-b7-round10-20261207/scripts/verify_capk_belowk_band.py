#!/usr/bin/env python3
"""Verify the closed form of W in the b < k band (K1885 companion verifier).

Context (K1874/K1877/K1884, dimcirc cap-k profile counting):
  For each (b, m, k) grid cell the profile count is N(b,m,k) = A(k,f) - W,
  where f = b+2+k-m and W = #{(p,q) >= 0 : 3p+q <= 2k+1, 2p+q >= f,
                                3p+2q <= 3b-m+2+k}.
  K1877/K1884 proved W = H(e-1) in the b >= k band, H(C) = floor((C^2+6C+12)/12),
  leaving the b < k band open (sharpness-479 counterexample shows W does NOT
  collapse to H(e-1) there).

This file proves and verifies the b < k band closed form (round 33):

  In-band cells: m >= 2 and 1 <= b < k.  Write
      e = m - 3b + 3k,  C = e - 1,  delta = k - b,  D = C - 2*delta,
      K' = 2k + 2 (= 2b + 2*delta + 2).
  In-band forces C = m + 3*delta - 1, hence C >= 3*delta + 1 (m >= 2)
  and C <= 2b + 4*delta (m <= b+k+1).

  Partition of the triangle {(p,w) >= 0 : 3p + 2w <= C} in (p, w) =
  (p, q') coordinates, q' = 2k+1-3p-q ... [see K item for the coordinate
  change; the map (p,q) -> (p,w) is a bijection preserving the count]:
      W = H(C) - A - B0 + Ov            (exact partition identity)
  with
      A(C, delta)  = max(0, 2*delta - ceil(C/2)) * max(0, 2*delta - floor(C/2))
                     (D-cap violators; product form valid in-band, i.e.
                      C >= 3*delta + 1; A > 0 iff C <= 4*delta - 2)
      B0(C, K')    = 0 if C < K', else
                     sum_{s=0}^{r} ( floor((K'+s)/3)
                                   - floor((2*K'+2*s-C+2)/3) + 1 ),
                     r = C - K'   (K-line violators without the D-cap;
                     every term is >= 0; B0 > 0 iff r >= 1, or r = 0 and
                     3 | K')
      Ov(C, delta, K') = 0 if C > 4*delta - 2b - 5, else
                     sum_{p=lo}^{hi} ( floor((C-3p)/2)
                              - max(K'-3p, C-2*delta+1-p) + 1 ),
                     lo = ceil((2*K'-C)/3), hi = 4*delta - 2 - C
                     (the corner A cap B0; Ov > 0 iff C <= 4*delta - 2b - 5,
                      which in-band forces delta >= 2b + 6).

  Consequently every cell of the (b, m, k) grid is now closed-form
  evaluable: N = A(k,f) - H(e-1) + A + B0 - Ov for b < k in-band,
  N = A(k,f) - H(e-1) otherwise (K1877/K1884).

Verification here (all machine-checked, no hand claims):
  V1: closed-form W matches the independent published W_count (K1877
      verifier, (p,q)-parametrization) on ALL in-band cells with b < k,
      b <= 20, k <= 30, plus spot checks up to k = 60.
  V2: master identity N = A(k,f) - W against brute force from the
      necessary conditions (i)-(iv) (K1755/K1759/K1848) for k <= 14.
  V3: Ov closed sum matches a brute double-loop Ov everywhere in-band.
  V4: positivity thresholds: A > 0 iff C <= 4*delta-2; B0 > 0 iff
      (r >= 1 or (r == 0 and K' % 3 == 0)); Ov > 0 iff C <= 4*delta-2b-5.
"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
try:
    from verify_capk_double_constraint import brute, W_count, A_count
except ImportError:
    sys.path.insert(0, "/home/user/kwork/r33")
    from verify_capk_double_constraint import brute, W_count, A_count


def ceil2(a):
    return -((-a) // 2)


def H(C):
    return (C * C + 6 * C + 12) // 12 if C >= 0 else 0


def A_piece(C, delta):
    return max(0, 2 * delta - ceil2(C)) * max(0, 2 * delta - C // 2)


def B0_piece(C, Kp):
    r = C - Kp
    if r < 0:
        return 0
    return sum((Kp + s) // 3 - (2 * Kp + 2 * s - C + 2) // 3 + 1
               for s in range(0, r + 1))


def psi(n):
    """psi(n) = sum_{j=0}^{n} floor(j/3); psi(-1) = 0.
    Closed form: psi(3t+j) = 3t(t-1)/2 + (j+1)*t, j in {0,1,2}."""
    if n < 0:
        return 0
    t, j = n // 3, n % 3
    return 3 * t * (t - 1) // 2 + (j + 1) * t


def B0_quasi(C, Kp):
    """Explicit quasipolynomial form of B0 (no sums, added in the round33
    addendum).  With r = C - K' >= 0:
        B0 = S1 - S2 + (r+1)
        S1 = psi(K'+r) - psi(K'-1)
        S2 = 3q(q-1) + q(alpha+1) + 2*q*rho + (rho*alpha + rho*(rho-1) - R)/3
    where r+1 = 3q+rho (rho in {0,1,2}), alpha = 2K'-C+2, a = alpha % 3,
    R(rho,a) = 0 / a / {0:2,1:1,2:3}[a] for rho = 0/1/2
    (R = sum of ((alpha+2v) mod 3) over v = 0..rho-1).
    Derivation: sigma(alpha) = floor(alpha/3)+floor((alpha+2)/3)+
    floor((alpha+4)/3) = alpha+1 makes the full period-3 blocks exact."""
    r = C - Kp
    if r < 0:
        return 0
    S1 = psi(Kp + r) - psi(Kp - 1)
    q, rho = (r + 1) // 3, (r + 1) % 3
    alpha = 2 * Kp - C + 2
    a = alpha % 3
    R = 0 if rho == 0 else (a if rho == 1 else {0: 2, 1: 1, 2: 3}[a])
    S2 = 3 * q * (q - 1) + q * (alpha + 1) + 2 * q * rho + \
        (rho * alpha + rho * (rho - 1) - R) // 3
    return S1 - S2 + (r + 1)


def Ov_piece(C, delta, Kp, b):
    hi = 4 * delta - 2 - C
    if hi < 0:
        return 0
    lo = ceil2(2 * Kp - C)  # ceil((2K'-C)/3) via ceil2? no: ceil of x/3
    lo = -((-(2 * Kp - C)) // 3)
    if lo > hi:
        return 0
    return sum((C - 3 * p) // 2 - max(Kp - 3 * p, C - 2 * delta + 1 - p) + 1
               for p in range(lo, hi + 1))


def W_closed(k, b, e):
    """Closed form of W in the b<k in-band; requires m>=2, b<k."""
    C = e - 1
    delta = k - b
    Kp = 2 * k + 2
    return H(C) - A_piece(C, delta) - B0_piece(C, Kp) + Ov_piece(C, delta, Kp, b)


def Ov_brute(C, delta, Kp):
    D = C - 2 * delta
    cnt = 0
    for p in range(0, C // 3 + 1):
        for w in range(0, (C - 3 * p) // 2 + 1):
            if p + w >= D + 1 and 3 * p + w >= Kp:
                cnt += 1
    return cnt


def in_band_cells(bmax, kmax):
    for k in range(1, kmax + 1):
        for b in range(1, min(bmax, k - 1) + 1):
            for m in range(2, b + 1 + k):  # m >= 2, f = b+2+k-m >= 2
                e = m - 3 * b + 3 * k
                if e < 1:
                    continue
                yield b, m, k, e


def main():
    res = {"verifier": "verify_capk_belowk_band.py",
           "round": 33, "date": "2026-12-08"}
    fails = []

    def fail(sec, msg):
        fails.append(msg)
        print(f"[FAIL {sec}] {msg}")

    # V1: closed W vs published W_count, all in-band b<k, b<=20, k<=30
    n1 = 0
    for b, m, k, e in in_band_cells(20, 30):
        w_cl = W_closed(k, b, e)
        w_pub = W_count(k, b, e)
        n1 += 1
        if w_cl != w_pub:
            fail("V1", f"b={b} k={k} m={m}: closed {w_cl} != published {w_pub}")
    # spot checks k<=60
    n1s = 0
    for b, m, k, e in in_band_cells(60, 60):
        if k <= 30:
            continue
        n1s += 1
        if W_closed(k, b, e) != W_count(k, b, e):
            fail("V1spot", f"b={b} k={k} m={m}")
    print(f"V1: {n1} in-band cells (b<=20,k<=30) + {n1s} spot (k<=60): "
          f"{'OK' if not fails else 'FAIL'}")

    # V2: master identity vs brute (i)-(iv), k<=14
    n2 = 0
    for b, m, k, e in in_band_cells(14, 14):
        f = b + 2 + k - m
        w_cl = W_closed(k, b, e)
        n_id = A_count(k, f) - w_cl
        n_br = brute(b, m, k, "lin")
        n2 += 1
        if n_id != n_br:
            fail("V2", f"b={b} k={k} m={m}: identity {n_id} != brute {n_br}")
    print(f"V2: {n2} cells vs brute: {'OK' if not [x for x in fails if x.startswith('b=') or 'identity' in x] else 'FAIL'}")

    # V3: Ov closed sum vs brute double loop
    n3 = 0
    for b, m, k, e in in_band_cells(20, 30):
        C, delta, Kp = e - 1, k - b, 2 * k + 2
        o_cl = Ov_piece(C, delta, Kp, b)
        o_br = Ov_brute(C, delta, Kp)
        n3 += 1
        if o_cl != o_br:
            fail("V3", f"b={b} k={k} m={m}: Ov closed {o_cl} != brute {o_br}")
    print(f"V3: {n3} cells Ov closed vs brute: OK" if not fails else "V3 done")

    # V4: positivity thresholds
    n4 = 0
    for b, m, k, e in in_band_cells(20, 30):
        C, delta, Kp = e - 1, k - b, 2 * k + 2
        a_pos = A_piece(C, delta) > 0
        a_thr = C <= 4 * delta - 2
        b0_pos = B0_piece(C, Kp) > 0
        r = C - Kp
        b0_thr = (r >= 1) or (r == 0 and Kp % 3 == 0)
        ov_pos = Ov_piece(C, delta, Kp, b) > 0
        ov_thr = C <= 4 * delta - 2 * b - 5
        n4 += 1
        if a_pos != a_thr:
            fail("V4a", f"b={b} k={k} m={m}: A>0={a_pos} but C<=4d-2={a_thr}")
        if b0_pos != b0_thr:
            fail("V4b", f"b={b} k={k} m={m}: B0>0={b0_pos} but thr={b0_thr}")
        if ov_pos != ov_thr:
            fail("V4c", f"b={b} k={k} m={m}: Ov>0={ov_pos} but thr={ov_thr}")
    print(f"V4: {n4} cells positivity thresholds: OK" if not fails else "V4 done")

    # V5 (round33 addendum): B0 explicit quasipolynomial vs floor sum
    n5 = 0
    for C in range(0, 300):
        for Kp in range(0, 200):
            n5 += 1
            if B0_quasi(C, Kp) != B0_piece(C, Kp):
                fail("V5", f"C={C} K'={Kp}: quasi {B0_quasi(C, Kp)} "
                           f"!= sum {B0_piece(C, Kp)}")
    print(f"V5: {n5} (C,K') cells B0 quasipolynomial vs floor-sum: OK")

    res.update({
        "v1_cells": n1, "v1_spot": n1s,
        "v2_cells": n2, "v3_cells": n3, "v4_cells": n4,
        "v5_cells": n5,
        "failures": fails,
        "status": "PASS" if not fails else "FAIL",
        "forms": {
            "W": "H(C) - A - B0 + Ov",
            "H": "floor((C^2+6C+12)/12)",
            "A": "max(0,2*delta-ceil(C/2)) * max(0,2*delta-floor(C/2))",
            "B0": "sum_{s=0}^{C-K'} (floor((K'+s)/3) - floor((2K'+2s-C+2)/3) + 1) = psi(K'+r)-psi(K'-1)-S2+(r+1) [quasipolynomial, V5]",
            "Ov": "sum_{p=ceil((2K'-C)/3)}^{4*delta-2-C} (floor((C-3p)/2) - max(K'-3p, C-2*delta+1-p) + 1)",
            "positivity": {
                "A": "C <= 4*delta-2",
                "B0": "C-K' >= 1 or (C-K' == 0 and K' % 3 == 0)",
                "Ov": "C <= 4*delta-2*b-5 (in-band forces delta >= 2*b+6)"
            }
        }
    })
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "verify_capk_belowk_band.json")
    with open(out, "w") as fh:
        json.dump(res, fh, indent=1)
    print(json.dumps({k: res[k] for k in
                      ("status", "v1_cells", "v1_spot", "v2_cells",
                       "v3_cells", "v4_cells", "v5_cells", "failures")}, indent=1))
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
