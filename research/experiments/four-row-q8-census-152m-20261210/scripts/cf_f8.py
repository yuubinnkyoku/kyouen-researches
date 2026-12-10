#!/usr/bin/env python3
"""cf_f8.py — continued-fraction search for the fundamental unit of
x^2 - D y^2 = 1 with D = P*Q = 573403507703437533025 (the f8 family,
slope A/B = 181273/40152, K2058).

Why this matters: every norm-1 unit u+v*sqrt(D) maps a solution of the family
equation Q M^2 - P L^2 = 8 to another solution (M2 = uM + vLP, L2 = uL + vMQ,
exact integer arithmetic). Hence the second-smallest same-orbit member of the
f8 family is member-1 (L,M)=(223,291) times the fundamental unit eps1.
If the CF period is small, we get eps1 exactly and with it the exact next
m-value of the f8 family; if the CF does not close within the time box, the
period (and hence eps1 >= (2*sqrt(D))^(p/2)) is astronomically large, which
proves the f8 same-orbit member-2 is far beyond the 9/1 generations.

Standard CF of sqrt(D): m_{k+1} = d_k a_k - m_k, d_{k+1} = (D - m_{k+1}^2)/d_k,
a_{k+1} = (a0 + m_{k+1}) // d_{k+1}; the period p is the first k>=1 with
a_k = 2 a0. Convergents are NOT tracked during the scan (they would grow to
p*log2(a0) bits); they are recomputed afterwards only if p is small.
"""
import sys, time
from math import isqrt

D = 573403507703437533025
P = 31247717425
Q = 18350252593
A, B = 181273, 40152
L0, M0 = 223, 291
TIME_LIMIT = float(sys.argv[1]) if len(sys.argv) > 1 else 240.0
LOG_EVERY = 1_000_000


def cf_period(D, time_limit, log_every=LOG_EVERY):
    a0 = isqrt(D)
    if a0 * a0 == D:
        return None, 0, "D is a square"
    m, d, a = 0, 1, a0
    t0 = time.time()
    k = 0
    while True:
        m = d * a - m
        d = (D - m * m) // d
        a = (a0 + m) // d
        k += 1
        if a == 2 * a0:
            return "found", k, None
        if k % log_every == 0:
            el = time.time() - t0
            print(f"  step {k}  elapsed {el:.1f}s  rate {k/el:.0f}/s  "
                  f"(m,d)=({m},{d})", flush=True)
            if el > time_limit:
                return "timeout", k, None


def convergent_at(D, n):
    """(h, k) of the n-th convergent of sqrt(D) (0-indexed: a0 is n=0)."""
    a0 = isqrt(D)
    m, d, a = 0, 1, a0
    h_m1, h_m2 = a0, 1          # h_{-1} = a0, h_{-2} = 1
    k_m1, k_m2 = 1, 0           # k_{-1} = 1, k_{-2} = 0
    for i in range(n):
        m = d * a - m
        d = (D - m * m) // d
        a = (a0 + m) // d
        h_m1, h_m2 = a * h_m1 + h_m2, h_m1
        k_m1, k_m2 = a * k_m1 + k_m2, k_m1
    return h_m1, k_m1


def main():
    print(f"D = {D}  a0 = {isqrt(D)}", flush=True)
    status, p, err = cf_period(D, TIME_LIMIT)
    if err:
        print(err)
        return 1
    if status == "timeout":
        # rigorous statement: period > p steps observed
        print(f"TIMEOUT: CF period > {p} steps (a_k never hit 2*a0).")
        print(f"  => eps1 >= (2*sqrt(D))^(p/2) ~ 10^{p*10.38/2} (astronomical)")
        print(f"  => f8 same-orbit member-2 is astronomically far;")
        print(f"     next known C8 jumps are the 9/1 generations.")
        return 0
    print(f"CF PERIOD FOUND: p = {p}", flush=True)
    if p > 200000:
        print("period too large to recompute convergents here; "
              "eps1 is astronomically large anyway")
        return 0
    # convergent index for norm +1: p-1 if p even, else 2p-1
    idx = p - 1 if p % 2 == 0 else 2 * p - 1
    u, v = convergent_at(D, idx)
    n = u * u - D * v * v
    print(f"unit candidate: u has {len(str(u))} digits, v has {len(str(v))} digits")
    print(f"u^2 - D v^2 = {n}")
    if n != 1:
        print("UNEXPECTED norm; aborting member-2 computation")
        return 1
    # is it the FUNDAMENTAL unit? for even p yes; for odd p we took 2p-1
    # which is the fundamental +1 unit.
    print(f"eps1 = u + v*sqrt(D),  v = {v}", flush=True)
    # member-2 of the f8 family (same orbit)
    L2 = u * L0 + Q * v * M0
    M2 = u * M0 + P * v * L0
    assert Q * M2 * M2 - P * L2 * L2 == 8
    a2 = A * L2 - 3 * B * M2
    b2 = A * M2 - B * L2
    c2 = A * M2 + B * L2
    d2 = A * L2 + 3 * B * M2
    print(f"f8 member-2 (same orbit): (a,b,c,d) digits = "
          f"{len(str(a2))},{len(str(b2))},{len(str(c2))},{len(str(d2))}")
    valid = (a2 > 0 and a2 < b2 < c2 < d2
             and all(x % 2 == 1 for x in (a2, b2, c2, d2))
             and a2 * a2 - 2 * b2 * b2 + c2 * c2 == -8
             and b2 * b2 - 2 * c2 * c2 + d2 * d2 == -8)
    print(f"template-valid (increasing odd, chord eqs): {valid}")
    if valid:
        print(f"m2 = d2 + 1 = {d2 + 1}")
        print(f"C8 jump term: +2[m-{d2+1}]_+")
    else:
        print("member-1 * eps1 is NOT a valid template; "
              "the family's valid members skip some unit powers")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
