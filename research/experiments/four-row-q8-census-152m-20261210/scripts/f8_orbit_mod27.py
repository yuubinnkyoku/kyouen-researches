#!/usr/bin/env python3
"""f8_orbit_mod27.py — exact mod-27 signature cycle of the f8 family's
member-1 orbit, without computing the astronomical fundamental unit itself.

For D = 573403507703437533025 the CF period of sqrt(D) is p = 14,097,669
(odd), so the fundamental norm-+1 unit eps1 = (h_{2p-1}, k_{2p-1}) of the
convergent recurrence. We track (h, k) mod 27 through 2p-1 = 28,195,337 CF
steps (exact small-integer arithmetic, ~30-60 s), then:
  - verify (h, k)^2 gives norm 1 mod 27 in the ring sense: the unit action
    L2 = u*L + Q*v*M, M2 = u*M + P*v*L (mod 27) maps the family equation
    mod 27 to itself (Q*M2^2 - P*L2^2 == 8 mod 27 for all orbit points),
  - enumerate the orbit cycle of (L, M) = (223, 291) mod 27 under this unit,
  - compute the squared chord signature (a^2,b^2,c^2,d^2 mod 27) at every
    orbit point and check whether (19,0,0,19) ever occurs.
Cross-check: the orbit must close (finite cycle) and contain member-1's own
census signature (10,0,9,10) (f8's published sig27).
"""
import sys, time
from math import isqrt

D = 573403507703437533025
P = 31247717425
Q = 18350252593
A, B = 181273, 40152
L0, M0 = 223, 291
MOD = 27


def unit_mod27(idx):
    """(h_idx, k_idx) mod 27 of the idx-th convergent of sqrt(D)."""
    a0 = isqrt(D)
    m, d, a = 0, 1, a0
    h1, h2 = a0 % MOD, 1          # h_{-1}, h_{-2}
    k1, k2 = 1, 0                 # k_{-1}, k_{-2}
    t0 = time.time()
    for i in range(idx):
        m = d * a - m
        d = (D - m * m) // d
        a = (a0 + m) // d
        h1, h2 = (a * h1 + h2) % MOD, h1
        k1, k2 = (a * k1 + k2) % MOD, k1
        if (i + 1) % 5_000_000 == 0:
            el = time.time() - t0
            print(f"  step {i+1}/{idx}  elapsed {el:.1f}s", flush=True)
    return h1, k1


def main():
    p = 14_097_669
    assert p % 2 == 1
    idx = 2 * p - 1
    print(f"tracking convergent h_{idx} mod {MOD} (CF period p={p}, odd)", flush=True)
    u, v = unit_mod27(idx)
    print(f"eps1 mod 27: u = {u}, v = {v}", flush=True)
    # norm check mod 27: u^2 - D v^2 == 1 (mod 27)
    print(f"u^2 - D v^2 mod 27 = {(u*u - (D % MOD)*v*v) % MOD} (expect 1)")
    # orbit of member-1 under the unit action, mod 27
    Pr, Qr = P % MOD, Q % MOD
    Lr, Mr = L0 % MOD, M0 % 27
    seen = {}
    seq = []
    k = 0
    while (Lr, Mr) not in seen and k < 10000:
        seen[(Lr, Mr)] = k
        seq.append((Lr, Mr))
        Lr, Mr = (u * Lr + Qr * v * Mr) % MOD, (u * Mr + Pr * v * Lr) % MOD
        k += 1
    prec = seen[(Lr, Mr)]
    period = k - prec
    # family equation mod 27 at every orbit point
    for (Lm, Mm) in seq:
        assert (Qr * Mm * Mm - Pr * Lm * Lm) % MOD == 8 % MOD, \
            f"family equation fails mod 27 at {(Lm, Mm)}"
    sigs = []
    for (Lm, Mm) in seq[prec:]:
        a = (A * Lm - 3 * B * Mm) % MOD
        b = (A * Mm - B * Lm) % MOD
        c = (A * Mm + B * Lm) % MOD
        d = (A * Lm + 3 * B * Mm) % MOD
        sigs.append((a * a % MOD, b * b % MOD, c * c % MOD, d * d % MOD))
    distinct = []
    for s in sigs:
        if s not in distinct:
            distinct.append(s)
    print(f"orbit mod 27: preperiod={prec} period={period}")
    print(f"distinct squared sigs in cycle: {distinct}")
    print(f"(19,0,0,19) occurs: {(19, 0, 0, 19) in distinct}")
    # member-1's own signature must equal the census f8 signature (10,0,9,10)
    a = (A * (L0 % MOD) - 3 * B * (M0 % MOD)) % MOD
    b = (A * (M0 % MOD) - B * (L0 % MOD)) % MOD
    c = (A * (M0 % MOD) + B * (L0 % MOD)) % MOD
    d = (A * (L0 % MOD) + 3 * B * (M0 % MOD)) % MOD
    sig0 = (a * a % MOD, b * b % MOD, c * c % MOD, d * d % MOD)
    print(f"member-1 sig27 = {sig0} (census f8: (10, 0, 9, 10)) "
          f"match={sig0 == (10, 0, 9, 10)}")
    print(f"member-1 in orbit cycle: {sig0 in sigs}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
