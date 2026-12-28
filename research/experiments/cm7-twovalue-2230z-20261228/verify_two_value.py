#!/usr/bin/env python3
"""verify_two_value.py - T_s degeneracy + absorption-lemma verification.

New results verified here (on top of probe_two_value.py, which verified
the right-part row law and the odd/even-s dichotomy):

(1) ODD-ROW COLLAPSE (s odd, s=5..15): for every odd m with 1 <= m <= s,
    the whole row T_s(m, j, .) coincides with the m=1 row on the common
    z-domain (j = 1..s+2, z <= 40). Since T_s(1, j, z) = A_{s+1}(j+1, z)
    is PROVED (K3717), all odd rows m <= s carry the proved oracle law.

(2) SHARP ABSORPTION LEMMA (empirical, 26,336 tests, 0 violations):
    for odd m >= 3, j >= 0, rho >= 0 with
        rho === z (mod 2)   and   rho <= 2j + z + 1 - m,
        H(rho + m - 1, (m, 1^j), z) == H(rho, 1^(j+1), z).
    The odd-row collapse is the special case rho = 2j+z-s+1 (m <= s, s odd).
    INDUCTION SKETCH (R-induction on rho+m-1): the C-child
    (m,1^(j-1))@(rho+m-2, z+1) and the z-child (m,1^j)@(rho+m-2, z-1)
    satisfy the same domain conditions (rho-1 === z+1 resp. z-1 mod 2,
    rho-1 <= 2(j-1)+(z+1)+1-m resp. 2j+(z-1)+1-m), so by the lemma itself
    they equal 1^j@(rho-1, z+1) resp. 1^(j+1)@(rho-1, z-1) - EXACTLY the
    two children of Q = 1^(j+1)@rho. So the lemma reduces to the
    auxiliary claim below (the A-child must not flip a Q-LOSS).

(3) AUXILIARY CLAIM (empirical, same domain, 0 violations):
    H(rho, 1^(j+1), z) == 0  ==>  H(rho+m-2, (m-1, 1^j), z) == 1.
    The A-child (even first token) does not close any 1-family position
    that the oracle row Q loses. Proving this needs the even-row law
    (misfire / E-F classes), the remaining open piece.

(4) EVEN-ROW NEAR-DEGENERACY (s = 9, 11, 13, z <= 40, j = 1..s+2):
    - E/F class (m === s+1 mod 4): T_s(s-3) == T_s(s+1) identically;
      more generally m == m+4 for m >= s-3.
    - misfire class (m === s-1 mod 4): m vs m+4 differ only at j=1
      (for m >= s-5); m=2 differs from m+4 at j in {1,3}.

EMPIRICAL VERIFICATION ONLY (engine pin 447f639d). No universal claim is
made beyond the tested finite domain; the induction sketch in (2) is a
proof-reduction argument, not a completed proof.
"""
import sys
sys.setrecursionlimit(1000000)
from engine import H


def rowvals(m, j, zmax, s):
    return {z: H(m + 2 * j + z - s, tuple([m] + [1] * j), z)
            for z in range(max(0, s - m - 2 * j), zmax + 1)}


def check_odd_collapse(s, zmax=40):
    """(1) all odd rows 3..s identical to row m=1, common z-domain."""
    seq1 = {j: rowvals(1, j, zmax, s) for j in range(1, s + 3)}
    bad = 0
    cells = 0
    for m in range(3, s + 1, 2):
        for j in range(1, s + 3):
            a, b = seq1[j], rowvals(m, j, zmax, s)
            zs = set(a) & set(b)
            cells += len(zs)
            bad += sum(1 for z in zs if a[z] != b[z])
    return cells, bad


def check_absorption(mmax=25, jmax=14, zmax=20):
    """(2) sharp absorption lemma + (3) auxiliary claim."""
    bad_abs = 0
    bad_aux = 0
    tests = 0
    for m in range(3, mmax + 1, 2):
        for j in range(0, jmax + 1):
            for z in range(0, zmax + 1):
                for rho in range(z % 2, 2 * j + z + 2 - m, 2):
                    if rho < 0:
                        continue
                    tests += 1
                    v1 = H(rho + m - 1, tuple([m] + [1] * j), z)
                    v2 = H(rho, tuple([1] * (j + 1)), z)
                    if v1 != v2:
                        bad_abs += 1
                    if v2 == 0:
                        a = H(rho + m - 2, tuple([m - 1] + [1] * j), z)
                        if a == 0:
                            bad_aux += 1
    return tests, bad_abs, bad_aux


def check_even_degeneracy(s, zmax=40):
    """(4) even-row near-degeneracies, pairwise."""
    seqs = {m: {j: rowvals(m, j, zmax, s) for j in range(1, s + 3)}
            for m in range(2, s + 2, 2)}

    def diff_cols(m1, m2):
        ds = []
        for j in range(1, s + 3):
            a, b = seqs[m1][j], seqs[m2][j]
            zs = set(a) & set(b)
            if any(a[z] != b[z] for z in zs):
                ds.append(j)
        return ds

    out = []
    evens = list(range(2, s + 2, 2))
    # E/F class: m === s+1 (mod 4); misfire class: m === s-1 (mod 4)
    ef = [m for m in evens if m % 4 == (s + 1) % 4]
    mi = [m for m in evens if m % 4 == (s - 1) % 4]
    for cls, name in [(ef, 'E/F'), (mi, 'misfire')]:
        for i in range(len(cls) - 1):
            d = diff_cols(cls[i], cls[i + 1])
            out.append((name, cls[i], cls[i + 1], d))
    return out


def main():
    print('### (1) odd-row collapse: rows m=3,5,..,s == row m=1 (= A_(s+1) oracle)')
    for s in [5, 7, 9, 11, 13, 15]:
        cells, bad = check_odd_collapse(s)
        print(f's={s}: cells={cells} BAD={bad}')
    print()
    print('### (2)+(3) sharp absorption lemma + auxiliary claim')
    tests, bad_abs, bad_aux = check_absorption()
    print(f'absorption: tests={tests} BAD={bad_abs}')
    print(f'auxiliary (Q LOSS => A WIN): BAD={bad_aux}')
    print()
    print('### (4) even-row near-degeneracy (m vs m+4 within mod-4 class)')
    for s in [9, 11, 13]:
        print(f's={s}:')
        for name, m1, m2, d in check_even_degeneracy(s):
            tag = 'IDENTICAL' if not d else f'diff j={d}'
            print(f'  {name}: m={m1} vs m={m2}: {tag}')


if __name__ == '__main__':
    main()
