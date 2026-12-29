#!/usr/bin/env python3
"""prove_a_general.py - MASTER THEOREM for the whole all-ones slice
family A_t (t >= 0), proved uniformly in t (A-side counterpart of the
S-side K3716; same K3700 framework, symbolic parity-case enumeration).

THEOREM. For every t >= 0, every k >= 0, every z >= 0 with
R = 2k+z-t >= 0:  H(R, (1^k), z) =
  k=0: 0 (empty family; the k=1 removal child).
  t <= 1: rows k>=1 PURE k%2 (dead).
  t >= 2, k=1: FIT@(t-1): 0@z<t-1, 2@z=t-1, 1@z>t-1.
  even t >= 2:
    2<=k<=t-2: ECHO(w,0), w=t-1-2*floor(k/2)
      (2@{z<=w: z==w mod 2}, 0@{z<=w: z!=w mod 2}, k%2@z>w);
    k=t-1: FIT@1 (0@z=0, 2@z=1, 1@z>=2);
    k>=t: PURE k%2 (dead).
  t == 1 (mod 4), t >= 5:
    2<=k<=(t-1)/2: ECHO(w,0) as above;
    k>=(t+1)/2: PURE k%2 (dead).
  t == 3 (mod 4), t >= 3:
    2<=k<=(t-1)/2: ECHO(w,0) as above;
    k>=(t+1)/2: FIT@((t+1)/2) (ALIVE half-line, sigma=k%2).
  Corollary: the all-ones boundary alternates ALIVE only for
  t == 3 (mod 4) (half-line from k=(t+1)/2), plus the universal k=1
  FIT@(t-1) row and the even-t k=t-1 FIT@1 singleton; death thresholds:
  t even: k>=t; t==1 (mod 4): k>=(t+1)/2; t==3 (mod 4): never (alive).
  This subsumes A5..A10 (K3693..K3715) and CORRECTS the recorded
  A6 threshold: k>=6, not k>=7 (engine-verified).

PROOF (uniform in t): (P1) R-induction (every move decreases R by 1;
R=0 terminal 0). (P2) the closure equation mex({A} u {B}) with
A = claim(t, k-1, z+1) (k=1: empty family 0) and B = 1^claim(t, k, z-1)
(absent at z=0) has all entering values determined by (row type,
z-region, parities) only - the row-type table above is piecewise with
breakpoints w(k) in {t-3, t-5, ...} (staircase), t-1 (k=1 FIT head),
1 (k=t-1 FIT head), (t+1)/2 (alive head); the enumeration below covers
every (t-class, k-class, z-region, parity) combination. (P3) each
symbolic case is validated at concrete representatives against the
claim function (catches hand-derivation slips). Numeric: closure grids
+ raw-engine cross-checks + far spots for t=0..15 guard the case list.

Engine pin 447f639d."""
import sys
sys.setrecursionlimit(1000000)
from engine import H


def claimA(t, k, z):
    if k == 0:
        return 0
    if t <= 1:
        return k % 2
    if k == 1:
        if z < t - 1:
            return 0
        if z == t - 1:
            return 2
        return 1
    if t % 2 == 0:
        if 2 <= k <= t - 2:
            w = t - 1 - 2 * (k // 2)
            if z <= w:
                return 2 if (z - w) % 2 == 0 else 0
            return k % 2
        if k == t - 1:
            if z == 0:
                return 0
            if z == 1:
                return 2
            return 1
        return k % 2  # k >= t: PURE
    if t % 4 == 1:
        if 2 <= k <= (t - 1) // 2:
            w = t - 1 - 2 * (k // 2)
            if z <= w:
                return 2 if (z - w) % 2 == 0 else 0
            return k % 2
        return k % 2  # k >= (t+1)/2: PURE
    # t % 4 == 3
    if 2 <= k <= (t - 1) // 2:
        w = t - 1 - 2 * (k // 2)
        if z <= w:
            return 2 if (z - w) % 2 == 0 else 0
        return k % 2
    head = (t + 1) // 2
    sigma = k % 2
    if z < head:
        return 1 ^ sigma
    if z == head:
        return 2
    return sigma


def mex(opts):
    g = 0
    while g in opts:
        g += 1
    return g


def symbolic_cases():
    BAD = 0
    TOT = 0

    def chk(name, opts, want):
        nonlocal BAD, TOT
        TOT += 1
        if mex(opts) != want:
            BAD += 1
            print(f"SYM-BAD {name}: mex({sorted(opts)}) != {want}")

    # R=0 base cells: claim must be 0 (direct value checks, not mex).
    # k=1, z=t-2: FIT(t-1,1) left region -> 0.
    TOT += 1
    if claimA(5, 1, 3) != 0 or claimA(2, 1, 0) != 0 or claimA(9, 1, 7) != 0:
        BAD += 1
        print("SYM-BAD R0 k=1: FIT left value != 0")
    # staircase k, z=t-2k: even k: w=t-1-k, (t-2k-w)%2=(1-k)%2=1;
    # odd k: w=t-k, (t-2k-w)%2=(-k)%2=1 -> echo value 0 for both.
    TOT += 1
    for t in range(2, 16):
        for k in range(2, t // 2 + 1):
            TOT += 1
            if claimA(t, k, t - 2 * k) != 0:
                BAD += 1
                print(f"SYM-BAD R0 staircase t={t} k={k}")
    # A0: t<=1, all rows PURE.
    chk("A0a k=1 z=0", {0}, 1)                 # child empty; no B
    chk("A0b k=1 z>=1", {0, 0}, 1)              # B=1^1=0
    for sigma in (0, 1):
        chk(f"A0c k>=2 z=0 s={sigma}", {1 ^ sigma}, sigma)
        chk(f"A0d k>=2 z>=1 s={sigma}", {1 ^ sigma, 1 ^ sigma}, sigma)
    # A1: k=1 (t>=2): FIT(t-1,1); child empty.
    chk("A1a z=t-1", {0, 1}, 2)                 # B=1^own(t-2)=1^0
    chk("A1b z=t", {0, 3}, 1)                   # B=1^own(t-1)=1^2
    chk("A1c z>=t+1", {0, 0}, 1)                # B=1^1
    # A2: k=2 staircase (w=t-3, sigma=0); child k=1 FIT(t-1,1,z+1).
    chk("A2a z=t-3", {0, 1}, 2)                 # child=0, B=1^0
    chk("A2b z=t-2", {2, 3}, 0)                 # child=2, B=1^2
    chk("A2c z=t-1", {1, 1}, 0)                 # child=1, B=1^0
    chk("A2d z>=t", {1}, 0)                     # child=1, B=1^0
    # A3: k ODD staircase 3<=k (w=t-k, sigma=1); child k-1 EVEN
    #     staircase (SAME w, sigma'=0, z+1).
    chk("A3a z<=w-1, z==w(2)", {0, 1}, 2)       # child=0, B=1^0
    chk("A3b z<=w-1, z!=w(2)", {2, 3}, 0)       # child=2, B=1^2
    chk("A3c z=w", {0, 1}, 2)                   # child tail 0, B=1^0
    chk("A3d z=w+1", {0, 3}, 1)                 # child 0, B=1^2
    chk("A3e z>=w+2", {0, 0}, 1)                # child 0, B=1^1
    # A4: k EVEN staircase 4<=k (w=t-1-k, sigma=0); child k-1 ODD
    #     staircase (w'=w+2, sigma'=1, z+1).
    chk("A4a z<=w-1, z==w(2)", {0, 1}, 2)       # child=0, B=1^0
    chk("A4b z<=w-1, z!=w(2)", {2, 3}, 0)       # child=2, B=1^2
    chk("A4c z=w", {0, 1}, 2)                   # child=0, B=1^0
    chk("A4d z=w+1", {2, 3}, 0)                 # child=2, B=1^2
    chk("A4e z>=w+2", {1}, 0)                   # child tail 1, B=1^0
    # A5: even t, k=t-1: FIT(1,1); child k-1=t-2 ECHO(1,0,z+1).
    chk("A5a z=0", {2}, 0)                      # child(1)=2, no B
    chk("A5b z=1", {0, 1}, 2)                   # child tail 0, B=1^0
    chk("A5c z=2", {0, 3}, 1)                   # child 0, B=1^2
    chk("A5d z>=3", {0, 0}, 1)                  # child 0, B=1^1
    # A6: even t, k=t: PURE 0; child k-1=t-1 FIT(1,1,z+1).
    chk("A6a z=0", {2}, 0)                      # child(1)=2
    chk("A6b z>=1", {1, 1}, 0)                  # child tail 1, B=1^0
    # A7: even t, k>=t+1: PURE sigma; child PURE 1^sigma.
    for sigma in (0, 1):
        chk(f"A7a z=0 s={sigma}", {1 ^ sigma}, sigma)
        chk(f"A7b z>=1 s={sigma}", {1 ^ sigma, 1 ^ sigma}, sigma)
    # A8: t==1(4), k=(t+1)/2 (sigma=1): PURE 1; child k-1=(t-1)/2
    #     EVEN staircase ECHO(w',0,z+1), w'=(t-1)/2 EVEN.
    chk("A8a z<=w'-1, z!=w'(2)", {2, 0}, 1)     # child=2, B=1^1=0
    chk("A8b z<=w'-1, z==w'(2)", {0, 0}, 1)     # child=0, B=0 (z=0 here: {0})
    chk("A8c z>=w'", {0, 0}, 1)                 # child tail 0, B=0
    # A9: t==1(4), k>=(t+1)/2+1: PURE; child PURE.
    for sigma in (0, 1):
        chk(f"A9a z=0 s={sigma}", {1 ^ sigma}, sigma)
        chk(f"A9b z>=1 s={sigma}", {1 ^ sigma, 1 ^ sigma}, sigma)
    # A10: t==3(4), k=(t+1)/2 (sigma=0, head=(t+1)/2 EVEN): FIT(head,0);
    #     child k-1=(t-1)/2 ODD staircase ECHO(head,1,z+1).
    chk("A10a z<=head-1, z!=head(2)", {2, 0}, 1)   # child=2, B=1^1=0
    chk("A10b z<=head-1, z==head(2)", {0, 0}, 1)  # child=0, B=0 (z=0: {0})
    chk("A10c z=head", {1, 0}, 2)                 # child tail 1, B=1^1
    chk("A10d z=head+1", {1, 3}, 0)               # child 1, B=1^2
    chk("A10e z>=head+2", {1, 1}, 0)              # child 1, B=1^0
    # A11: t==3(4), k>=(t+1)/2+1: FIT(head,sigma); child FIT(head,1^sigma,z+1).
    for sigma in (0, 1):
        sp = 1 ^ sigma
        chk(f"A11a z<head-1 s={sigma}", {sigma, sigma}, 1 ^ sigma)  # child=1^sp=sigma, B=sigma
        chk(f"A11b z=head-1 s={sigma}", {2, sigma}, 1 ^ sigma)      # child=2, B=sigma
        chk(f"A11c z=head s={sigma}", {sp, sigma}, 2)              # child=sp, B=sigma
        chk(f"A11d z=head+1 s={sigma}", {sp, 3}, sigma)            # child=sp, B=1^2=3
        chk(f"A11e z>=head+2 s={sigma}", {sp, 1 ^ sigma}, sigma)   # child=sp, B=1^sigma
    print(f"symbolic cases: identities={TOT} BAD={BAD}")
    return BAD


def case_instantiations():
    """representatives: each symbolic case at a concrete (t, k, z)."""
    reps = [
        # A0
        ("A0a", 0, 1, 0, {0}, 1), ("A0b", 0, 1, 1, {0}, 1),
        ("A0c-s0", 0, 2, 0, {1}, 0), ("A0d-s0", 0, 2, 1, {1}, 0),
        ("A0c-s1", 1, 3, 0, {0}, 1), ("A0d-s1", 1, 3, 1, {0}, 1),
        # A1 (t=5, k=1)
        ("A1a", 5, 1, 4, {0, 1}, 2), ("A1b", 5, 1, 5, {0, 3}, 1), ("A1c", 5, 1, 6, {0}, 1),
        # A2 (t=6, k=2, w=3)
        ("A2a", 6, 2, 3, {0, 1}, 2), ("A2b", 6, 2, 4, {2, 3}, 0),
        ("A2c", 6, 2, 5, {1}, 0), ("A2d", 6, 2, 6, {1}, 0),
        # A3 (t=8, k=3, w=5)
        ("A3a", 8, 3, 3, {0, 1}, 2), ("A3b", 8, 3, 4, {2, 3}, 0),
        ("A3c", 8, 3, 5, {0, 1}, 2), ("A3d", 8, 3, 6, {0, 3}, 1), ("A3e", 8, 3, 7, {0}, 1),
        # A4 (t=10, k=4, w=5, child w'=7)
        ("A4a", 10, 4, 3, {0, 1}, 2), ("A4b", 10, 4, 4, {2, 3}, 0),
        ("A4c", 10, 4, 5, {0, 1}, 2), ("A4d", 10, 4, 6, {2, 3}, 0), ("A4e", 10, 4, 7, {1}, 0),
        # A5 (t=6, k=5)
        ("A5a", 6, 5, 0, {2}, 0), ("A5b", 6, 5, 1, {0, 1}, 2),
        ("A5c", 6, 5, 2, {0, 3}, 1), ("A5d", 6, 5, 3, {0}, 1),
        # A6 (t=6, k=6)
        ("A6a", 6, 6, 0, {2}, 0), ("A6b", 6, 6, 1, {1}, 0),
        # A7 (t=6, k=7 s1 / k=8 s0)
        ("A7a-s1", 6, 7, 0, {0}, 1), ("A7b-s1", 6, 7, 1, {0}, 1),
        ("A7a-s0", 6, 8, 0, {1}, 0), ("A7b-s0", 6, 8, 1, {1}, 0),
        # A8 (t=9, k=5, w'=4)
        ("A8a", 9, 5, 3, {2, 0}, 1), ("A8b-z0", 9, 5, 0, {0}, 1),
        ("A8b", 9, 5, 2, {0}, 1), ("A8c", 9, 5, 4, {0}, 1),
        # A9 (t=9, k=6 s0 / k=7 s1)
        ("A9a-s0", 9, 6, 0, {1}, 0), ("A9b-s0", 9, 6, 1, {1}, 0),
        ("A9a-s1", 9, 7, 0, {0}, 1), ("A9b-s1", 9, 7, 1, {0}, 1),
        # A10 (t=7, k=4, head=4)
        ("A10a", 7, 4, 3, {2, 0}, 1), ("A10b-z0", 7, 4, 0, {0}, 1),
        ("A10b", 7, 4, 2, {0}, 1), ("A10c", 7, 4, 4, {1, 0}, 2),
        ("A10d", 7, 4, 5, {1, 3}, 0), ("A10e", 7, 4, 6, {1}, 0),
        # A11 sigma=1 (t=7, k=5, head=4)
        ("A11a-s1", 7, 5, 2, {1}, 0), ("A11b-s1", 7, 5, 3, {2, 1}, 0),
        ("A11c-s1", 7, 5, 4, {0, 1}, 2), ("A11d-s1", 7, 5, 5, {0, 3}, 1),
        ("A11e-s1", 7, 5, 6, {0}, 1),
        # A11 sigma=0 (t=7, k=6, head=4)
        ("A11a-s0", 7, 6, 2, {0}, 1), ("A11b-s0", 7, 6, 3, {2, 0}, 1),
        ("A11c-s0", 7, 6, 4, {1, 0}, 2), ("A11d-s0", 7, 6, 5, {1, 3}, 0),
        ("A11e-s0", 7, 6, 6, {1}, 0),
        # A11 edge: t=3, k=2 (child is the k=1 FIT row, same form)
        ("A11-edge-t3", 3, 2, 0, {0}, 1), ("A11-edge-t3b", 3, 2, 1, {2, 0}, 1),
        # A1 edge: t=2, k=1 (FIT(1))
        ("A1-edge-t2", 2, 1, 1, {0, 1}, 2),
        # A6 edge: t=2, k=2 (child k=1 FIT(1,1,z+1))
        ("A6-edge-t2", 2, 2, 0, {2}, 0), ("A6-edge-t2b", 2, 2, 1, {1}, 0),
    ]
    BAD = 0
    for name, t, k, z, sym_opts, want in reps:
        R = 2 * k + z - t
        if R < 1:
            print(f"INST-BAD {name}: R={R} < 1")
            BAD += 1
            continue
        real_opts = set()
        real_opts.add(claimA(t, k - 1, z + 1))
        if z >= 1:
            real_opts.add(1 ^ claimA(t, k, z - 1))
        if real_opts != sym_opts:
            BAD += 1
            print(f"INST-BAD {name}: real {sorted(real_opts)} != symbolic {sorted(sym_opts)}")
        if mex(real_opts) != want or claimA(t, k, z) != want:
            BAD += 1
            print(f"INST-BAD {name}: mex={mex(real_opts)} claim={claimA(t, k, z)} want={want}")
    print(f"case instantiations: reps={len(reps)} BAD={BAD}")
    return BAD


def closure_grid(tmax=15):
    BAD = 0
    TOT = 0
    for t in range(0, tmax + 1):
        for k in range(0, t + 16):
            for z in range(0, 2 * t + 60):
                R = 2 * k + z - t
                if R < 0:
                    continue
                TOT += 1
                if R == 0:
                    if claimA(t, k, z) != 0:
                        BAD += 1
                        print(f"CLO-BAD base t={t} k={k} z={z}")
                    continue
                opts = set()
                opts.add(claimA(t, k - 1, z + 1))   # k=0 impossible here (R>=1, k>=1)
                if z >= 1:
                    opts.add(1 ^ claimA(t, k, z - 1))
                if mex(opts) != claimA(t, k, z):
                    BAD += 1
                    if BAD <= 20:
                        print(f"CLO-BAD t={t} k={k} z={z}")
    print(f"closure grids (t=0..{tmax}): cells={TOT} BAD={BAD}")
    return BAD


def cross_engine(tmax=15):
    BAD = 0
    TOT = 0
    for t in range(0, tmax + 1):
        for k in range(0, t + 16):
            for z in range(0, 2 * t + 60):
                R = 2 * k + z - t
                if R < 0:
                    continue
                TOT += 1
                if H(R, tuple([1] * k), z) != claimA(t, k, z):
                    BAD += 1
                    if BAD <= 20:
                        print(f"X-BAD t={t} k={k} z={z}")
    # empty-family sanity (k=1 removal child)
    for R in range(0, 20):
        for z in range(0, 20):
            TOT += 1
            if H(R, (), z) != 0:
                BAD += 1
                print(f"X-EMPTY R={R} z={z}")
    print(f"cross-engine (t=0..{tmax}): cells={TOT} BAD={BAD}")
    return BAD


def far_spots():
    BAD = 0
    TOT = 0
    for t in range(0, 16):
        marks = [1, 2, 3, t // 2, (t - 1) // 2, (t + 1) // 2, t - 2, t - 1, t, t + 1, t + 2, 30]
        for k in marks:
            if k < 1:
                continue
            for z in [0, 1, 2, t - 2, t - 1, t, t + 1, t + 2, 2 * t, 2 * t + 9, 120, 300]:
                if z < 0:
                    continue
                R = 2 * k + z - t
                if R < 0:
                    continue
                TOT += 1
                if H(R, tuple([1] * k), z) != claimA(t, k, z):
                    BAD += 1
                    print(f"FAR-BAD t={t} k={k} z={z}")
    print(f"far spots (t=0..15): cells={TOT} BAD={BAD}")
    return BAD


if __name__ == "__main__":
    b = []
    b.append(symbolic_cases())
    b.append(case_instantiations())
    b.append(closure_grid())
    b.append(cross_engine())
    b.append(far_spots())
    print("ALL PASS" if sum(b) == 0 else "FAILED")
