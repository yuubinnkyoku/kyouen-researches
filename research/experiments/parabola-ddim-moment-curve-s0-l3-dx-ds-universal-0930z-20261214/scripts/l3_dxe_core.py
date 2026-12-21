"""l3_dxe_core.py -- shared core for the DZ/TB1/TB2/G4 residue
schemas (computed observation; see l3_dxe.py)."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from l3_resid import build_leftover, fam_members_all
from l3_cover import MHI
from l3_dx import dx_state, dx_m, ds_state, ds_m


def norm_int(blocks):
    t = 0
    for (s, e) in blocks:
        for k in range(s, e + 1):
            t += k * k
    return t


def norm_W_int(m):
    return (sum(k * k for k in range(0, m))
            + sum(k * k for k in range(m + 1, 4 * m + 1)))


# ---------------- schemas ----------------

def dxe_state(m, w, p, q):
    """DZ(w,p,q) for q in {0,1} (the DXE shape; q >= 2 is
    falsified by the census biconditional)."""
    return ((-(p + 1), w - p - 2), (w - 1, w + q - 2),
            (w + q + 1, 4 * m))


def dxe_m(w, p, q):
    return 3 * q + w * (p + 2) - 1


def tb1_state(m, w, p):
    """TB1(w,p) for w >= 4 (w <= 3 is falsified)."""
    return ((-(p + 1), w - p - 3), (w, 4 * m - 1),
            (4 * m + 1, 4 * m + 1))


def tb1_m(w, p):
    return 3 * (w + p + 1) - 10


def tb2_state(m, B):
    """TB2(B) for B >= 0 (clean on the whole grid)."""
    return ((-1, B), (B + 3, 4 * m - 1), (4 * m + 2, 4 * m + 2))


def tb2_m(B):
    return 2 * B + 2


def g4_state(m, A, w, t, E):
    """G4(A,w,t,E) for E in {5,6} and (w >= 2 or A >= -4).
    Falsified outside: E in {3,4,7,8} (62+1 failures), and the
    degenerate column w = 1 with A <= -5 (10 failures)."""
    return ((A, A + w - 1), (w + 2 - E, t), (t + E, 4 * m))


def g4_ok(A, w, E):
    """Domain predicate for G4."""
    return E in (5, 6) and (w >= 2 or A >= -4)


def g4_m(A, w, t, E):
    return 4 * t - 2 * A + w + 5 * E - 17


# ---------------- the 17 unclassified ----------------

def unclassified():
    """The 17 L3 residue states with m >= 5 not covered by DX/Ds
    (K2318)."""
    unc = build_leftover() - fam_members_all()
    dxm = set()
    dsm = set()
    for m in range(1, MHI + 1):
        for w in range(1, m + 1):
            rem = m - 3
            if rem - 4 * w < 0:
                break
            for p in range(2, rem // w - 1):
                for q in range((rem - w * (p + 2)) // 3 + 1):
                    if dx_m(w, p, q) != m:
                        continue
                    dxm.add((m, dx_state(m, w, p, q)))
        if m >= 5 and (m - 5) % 3 == 0:
            t = (m - 5) // 3
            if ds_m(t) == m:
                dsm.add((m, ds_state(m, t)))
    cov = dxm | dsm
    return sorted(s for s in unc if s not in cov and s[0] >= 5)
