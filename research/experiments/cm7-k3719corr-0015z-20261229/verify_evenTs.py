#!/usr/bin/env python3
"""verify_evenTs.py - EVEN-s T_s left part: even-row COMPLETE LAW + anchors + odd-row structure.

T_s(m,j,z) := H(m+2j+z-s, (m,1^j), z), s EVEN, left part m in [1, s+1].
Engine pin 447f639d. All claims EMPIRICAL except the two anchors (K3716/K3717, proved).

EVEN-ROW LAW (m even in [2, s]) -- the new claim of this kit:
  sg = (m+j)%2.
  h(j) = (s-1) - 2*floor(j/2)   (ECHO staircase head)
  s = 2 (mod 4):  floor f(m) = s/2 - 2*floor((m+1)/4)
     j <= s-f      -> ECHO(h(j), 0) sign sg   [2@z<=h, z=h mod 2; 0@z<=h, z!=h; sg@z>h]
     j >= s+1-f    -> FIT@f: (1^sg)@z<f, 2@z=f, sg@z>f    (alive forever, empirically)
  s = 0 (mod 4):  death jm(m) = s/2 + 2*floor((m+1)/4) - [m==s]
     j <= jm       -> ECHO(h(j), 0) sign sg
     j >  jm       -> PURE sg                        (dead)

ANCHORS (cross-checks of the reparameterization; both PROVED master theorems):
  j=0 column == S_s (K3716);  m=1 row == A_{s+1} (K3717).

ODD-ROW STRUCTURE (observations, verified numerically; NOT a complete value law):
  floors: m=1(4): (s-m+3)/2;  m=3(4): (s-m+1)/2   (FIT-phase head at large j)
  PURE columns (only for m = s+1 mod 4): even j in [(s-m+1)/2, (s+m-5)/2]
  s=0(4) deaths: odd m: jm = floor((s+m)/2) - [m=1 mod 4];  dead tail PURE (m+j)%2
  s=2(4): no death observed through the caps (all rows alive).
"""
import sys
sys.setrecursionlimit(3000000)
from engine import H

def T(s, m, j, z):
    return H(m + 2*j + z - s, tuple([m] + [1]*j), z)

def S_law(s, m, z):
    """K3716 single-token closed form (proved)."""
    if m <= s:
        w = s - 1 + (m % 2)
        if z <= w:
            return 2 if (z - w) % 2 == 0 else 0
        return m % 2
    if s % 2 == 1:
        sg = m % 2
        if z < m: return 1 ^ sg
        if z == m: return 2
        return sg
    return m % 2

def A_law(t, k, z):
    """K3717 all-ones closed form (proved). H(2k+z-t, (1^k), z)."""
    if k == 0: return 0
    if t <= 1: return k % 2
    if k == 1:
        h = t - 1
        if z < h: return 0      # 1 ^ sigma, sigma=1
        if z == h: return 2
        return 1
    if t % 2 == 0:
        if k <= t - 2:
            w = t - 1 - 2*(k//2)
            if z <= w: return 2 if (z - w) % 2 == 0 else 0
            return k % 2
        if k == t - 1:
            if z < 1: return 0  # FIT@1 sigma=k%2=1 -> below: 1^1=0
            if z == 1: return 2
            return 1
        return k % 2
    # t odd
    if k <= (t - 1)//2:
        w = t - 1 - 2*(k//2)
        if z <= w: return 2 if (z - w) % 2 == 0 else 0
        return k % 2
    if t % 4 == 1:
        return k % 2
    # t = 3 (mod 4): alive half-line FIT@((t+1)/2), sigma = k%2
    h = (t + 1)//2
    sg = k % 2
    if z < h: return 1 ^ sg
    if z == h: return 2
    return sg

def even_row_law(s, m, j, z):
    sg = (m + j) % 2
    if s % 4 == 2:
        f = s//2 - 2*((m+1)//4)
        if j <= s - f:
            h = (s - 1) - 2*(j//2)
            if z > h: return sg
            return 2 if (z - h) % 2 == 0 else 0
        else:
            if z < f: return 1 ^ sg
            if z == f: return 2
            return sg
    else:
        jm = s//2 + 2*((m+1)//4) - (1 if m == s else 0)
        if j > jm: return sg
        h = (s - 1) - 2*(j//2)
        if z > h: return sg
        return 2 if (z - h) % 2 == 0 else 0

def main():
    core = [4, 6, 8, 10, 12, 14]
    hold = [16, 18]
    JCAP = 30
    ZPAD = 50
    print("verify_evenTs: even-row law + anchors + odd-row structure (pin 447f639d)")
    print(f"core s={core}, HOLDOUT s={hold}, j<={JCAP}, z<=s+{ZPAD}, R>=1")
    tot = bad = 0
    b_s = b_a = b_e = 0
    n_s = n_a = n_e = 0
    # odd-row structure tallies
    odd_floor_bad = odd_pure_bad = odd_jm_bad = odd_alive_bad = 0
    odd_floor_n = odd_pure_n = odd_jm_n = 0
    fails = []
    for s in core + hold:
        tag = "HOLDOUT" if s in hold else "core"
        zcap = s + ZPAD
        sb = ab = eb = 0
        for m in range(1, s + 2):
            for j in range(0, JCAP + 1):
                for z in range(0, zcap + 1):
                    R = m + 2*j + z - s
                    if R < 1: continue
                    tot += 1
                    v = T(s, m, j, z)
                    # anchors
                    if j == 0:
                        n_s += 1
                        if S_law(s, m, z) != v:
                            b_s += 1; sb += 1
                            if len(fails) < 10: fails.append(("S", s, m, j, z))
                    if m == 1:
                        n_a += 1
                        if A_law(s + 1, j + 1, z) != v:
                            b_a += 1; ab += 1
                            if len(fails) < 10: fails.append(("A", s, m, j, z))
                    # even-row law
                    if m % 2 == 0 and m <= s:
                        n_e += 1
                        if even_row_law(s, m, j, z) != v:
                            b_e += 1; eb += 1
                            if len(fails) < 10: fails.append(("E", s, m, j, z, even_row_law(s,m,j,z), v))
        # odd-row structure checks (heads/PURE/death only, not full values)
        for m in range(3, s + 2, 2):
            zcap = s + ZPAD
            # column classification over the cap window
            alive = []
            purejs = []
            for j in range(0, JCAP + 1):
                col = [(z, T(s, m, j, z)) for z in range(0, zcap+1) if m+2*j+z-s >= 1]
                vs = [v for _, v in col]
                if len(set(vs)) == 1:
                    purejs.append(j)
                else:
                    alive.append(j)
            # floor: head at the last alive column (must be stable = floor)
            if s % 4 == 2:
                # expected floor
                f = (s - m + 3)//2 if m % 4 == 1 else (s - m + 1)//2
                # NO DEATH through caps: last alive column must be the cap itself
                # (PURE columns may exist but only inside the finite window, checked below)
                if not alive or max(alive) != JCAP:
                    odd_alive_bad += 1
                    print(f"  ODD-ALIVE-BAD s={s} m={m}: lastalive {max(alive) if alive else None} != cap {JCAP}")
                else:
                    # head at last 5 alive cols == f (stable floor)
                    heads = [max(z for z, v in [(z, T(s,m,j,z)) for z in range(0, zcap+1) if m+2*j+z-s>=1] if v == 2) for j in alive[-5:]]
                    odd_floor_n += 1
                    if any(h != f for h in heads):
                        odd_floor_bad += 1
                        print(f"  ODD-FLOOR-BAD s={s} m={m}: heads {heads} != floor {f}")
                # PURE columns: exactly the window for m = s+1 mod 4, else none
                if m % 4 == (s + 1) % 4:
                    jstar = (s - m + 1)//2
                    jend = (s + m - 5)//2
                    expect = set(j for j in range(0, JCAP+1) if j % 2 == 0 and jstar <= j <= min(jend, JCAP))
                else:
                    expect = set()
                odd_pure_n += 1
                if expect != set(purejs):
                    odd_pure_bad += 1
                    print(f"  ODD-PURE-BAD s={s} m={m}: got {purejs} expected~{sorted(expect)}")
            else:
                # death index
                jm = (s + m)//2 - (1 if m % 4 == 1 else 0)
                odd_jm_n += 1
                if alive and max(alive) != min(jm, JCAP):
                    odd_jm_bad += 1
                    print(f"  ODD-JM-BAD s={s} m={m}: lastalive {max(alive)} != jm {jm}")
                if jm < JCAP and alive and max(alive) != jm:
                    odd_jm_bad += 1
                # dead tail PURE (m+j)%2
                for j in range(jm + 1, min(jm + 4, JCAP) + 1):
                    col = [T(s, m, j, z) for z in range(0, zcap+1) if m+2*j+z-s >= 1]
                    if len(set(col)) != 1 or col[0] != (m + j) % 2:
                        odd_jm_bad += 1
                        print(f"  ODD-TAIL-BAD s={s} m={m} j={j}")
        print(f"s={s:2d} [{tag}] cells so far bad: S={b_s} A={b_a} even={b_e}")
    print()
    print(f"TOTALS cells={tot} | anchors: S {n_s} BAD {b_s}, A {n_a} BAD {b_a} | even-row law {n_e} BAD {b_e}")
    print(f"odd structure: floors {odd_floor_n} BAD {odd_floor_bad} | pure-windows {odd_pure_n} BAD {odd_pure_bad} | deaths {odd_jm_n} BAD {odd_jm_bad} | alive-through-cap BAD {odd_alive_bad}")
    for f in fails[:10]:
        print("FAIL", f)
    ok = (b_s == 0 and b_a == 0 and b_e == 0 and odd_floor_bad == 0 and
          odd_pure_bad == 0 and odd_jm_bad == 0 and odd_alive_bad == 0)
    print("RESULT:", "ALL PASS" if ok else "FAILED")

if __name__ == "__main__":
    main()
