#!/usr/bin/env python3
"""Smap.py - CONJECTURED COMPLETE CLOSED FORM for the thirteen-pile family
S_w(n,y) = H(y+w, (n,1,1,1,1,1,1,1,1,1,1,1,1), y), diagonal coords w = R - z
(K3746 candidate). j=11 step of the reference-row tower: (n,1^{j+1}), j=11.

Engine semantics (pin 447f639d) for X = (n,1^12):
  - stone removal from pile n (n>=2): child (n-1,1^12) at (R-1, z) -> S_{w-1}(n-1, y)
  - removal of a 1-pile:             child (n,1^11) at (R-1, z+1) -> R_{w-2}(n, y+1)
    (R = K3745 twelve-pile closed form, proved)
  - z-hand (y>=1):                   1 ^ S_w(n, y-1)
Automaton identity (validated 20,300 cells BAD=0 against the engine with the
proved R_pred as the 1-pile child):
  S_w(n,y) = mex( {S_{w-1}(n-1,y)} [n>=2]  u  {R_{w-2}(n,y+1)}  u  {1^S_w(n,y-1)} [y>=1] )

COMPLETE MAP (observed n<=22, -4<=w<=62, y<=150; to be proved by saturated
finite case verification + strong induction on R):

Let [n odd] = n mod 2, B(n) = n + 12 + [n odd], R = y + w.
SAT(B') denotes 2[R odd] if R < B' else [n odd].

EXCEPTIONS (55 small-n breaks, all n<=12; machine-classified, no eyeballing):
  (1,3): Zeros(12,1)   (1,7): Zeros(10,1)   (1,11): Zeros(8,1)
  (1,15): Zeros(6,1)   (1,19): Zeros(4,1)   (1,23): Zeros(2,1)
  (2,4): Ones(11,0)   (2,6): C(0)          (2,8): Ones(9,0)
  (2,10): C(0)        (2,12): Ones(7,0)    (2,16): Ones(5,0)
  (2,20): Ones(3,0)   (2,24): Ones(1,0)
  (3,5): SAT(B(3))    (3,7): C(1)          (3,9): Zeros(8,1)
  (3,11): C(1)        (3,13): Zeros(6,1)   (3,15): C(1)
  (3,17): Zeros(4,1)  (3,21): Zeros(2,1)   (3,25): SAT(26)     [= Zeros(0,1)]
  (4,10): Ones(7,0)   (4,12): C(0)         (4,14): Ones(5,0)
  (4,17): C(0)        (4,18): Ones(3,0)    (4,22): Ones(1,0)
  (5,11): Zeros(8,1)  (5,15): Zeros(6,1)   (5,19): Zeros(4,1)   (5,23): Zeros(2,1)
  (6,12): Ones(7,0)   (6,14): C(0)         (6,16): Ones(5,0)
  (6,20): Ones(3,0)   (6,24): Ones(1,0)
  (7,13): SAT(B(7))   (7,15): C(1)         (7,17): Zeros(4,1)
  (7,19): C(1)        (7,21): Zeros(2,1)   (7,25): SAT(26)      [= Zeros(0,1)]
  (8,18): Ones(3,0)   (8,21): C(0)         (8,22): Ones(1,0)
  (9,19): Zeros(4,1)  (9,23): Zeros(2,1)
  (10,20): Ones(3,0)  (10,24): Ones(1,0)
  (11,21): SAT(B(11)) (11,23): C(1)        (11,25): SAT(26)     [= Zeros(0,1)]
  (12,25): C(0)

NEW AT j=11 (vs j<=10): the special band reaches w=25=2j+3 for the first time
since j=5 (1 mod 4 below the plateau start 2j+4=26); the small-n exception rows
organize into quasi-linear families for the first time:
  Zeros rows (n odd):  w = n+2 (mod 4), 2k+w = 2j+5-2[n=3 mod 4]  (27 / 25);
  Ones rows (n even):  w = n+2 (mod 4), 2k+w = 2j+4-2[n=0 mod 4] (26 / 24);
  SAT(B(n)) rows at (n,w)=(3,5),(7,13),(11,21)  (n=3 mod 4, w=2n-1);
  SAT(26)=SAT(2j+4) echo rows at (3,25),(7,25),(11,25) (n=3 mod 4, w=2j+3).

(A) w <= 0 or w in {2,3,4,6,7,8,10,11,12,14,15,16,18,19,20,22,23,24}  ["SAT law"]:
      S = SAT(B(n)) = 2[R odd] if R < B(n) else [n odd]
(B) w in {1,5,9,13,17,21,25}  ["special 1 mod 4", w = 1+4i, i=0..6]:
      n odd:  S = 1
      n even: S = Ones(n+12-4i, 0)
(E) n odd (n = j mod 2 -> Zeros type, EVEN w), w >= 26, w even:
      even w, 26 <= w <= n+11: S = 0 (y<=n-13) / 2 (y=n-12) / 1 (y>=n-11)   [Zeros(n-12,1)]
      w = n+13:               S = 0 (y<=n-15) / 2 (y=n-14) / 1 (y>=n-13)   [Zeros(n-14,1)]
      w = n+15:               S = 0 (y<=n-17) / 2 (y=n-16) / 1 (y>=n-15)   [Zeros(n-16,1)]
      w = n+17:               S = 0 (y<=n-19) / 2 (y=n-18) / 1 (y>=n-17)   [Zeros(n-18,1)]
      w = n+19:               S = 0 (y<=n-21) / 2 (y=n-20) / 1 (y>=n-19)  [Zeros(n-20,1)]
      w = n+21:               S = 0 (y<=n-23) / 2 (y=n-22) / 1 (y>=n-21)  [Zeros(n-22,1)]
      w = n+23:               S = 0 (y<=n-25) / 2 (y=n-24) / 1 (y>=n-23)  [Zeros(n-24,1)]
      otherwise (even w > n+23, odd w >= 25): S = 1
(F) n even (n !≡ j(2) -> Ones type, ODD w), w >= 27, w odd:
      odd w, 27 <= w <= n+11: S = 1 (y<=n-13) / 2 (y=n-12) / 0 (y>=n-11)   [Ones(n-12,0)]
      w = n+13:              S = 1 (y<=n-15) / 2 (y=n-14) / 0 (y>=n-13)   [Ones(n-14,0)]
      w = n+15:              S = 1 (y<=n-17) / 2 (y=n-16) / 0 (y>=n-15)   [Ones(n-16,0)]
      w = n+17:              S = 1 (y<=n-19) / 2 (y=n-18) / 0 (y>=n-17)   [Ones(n-18,0)]
      w = n+19:              S = 1 (y<=n-21) / 2 (y=n-20) / 0 (y>=n-19)  [Ones(n-20,0)]
      w = n+21:              S = 1 (y<=n-23) / 2 (y=n-22) / 0 (y>=n-21)  [Ones(n-22,0)]
      w = n+23:              S = 1 (y<=n-25) / 2 (y=n-24) / 0 (y>=n-23) [Ones(n-24,0)]
      otherwise (odd w > n+23, even w >= 26): S = 0

Degenerate Ones/Zeros with negative k collapse to the constant tail and
reproduce the small-n constants. Base R=0: falls in (A) SAT with R=0 < B(n)
-> 0 = H(0,X,z). Consistent.

Meta-conjecture checks at j=11 (tower (n,1^(j+1))):
  B_j(n) = n+j+1+[n=j mod 2] -> n+12+[n odd] CONFIRMED;
  SAT band {2,3,4} u ({6..2j+3} minus 1 mod 4) = {2,3,4,6,7,8,10,11,12,14,15,16,18,19,20,22,23,24} CONFIRMED;
  special w = 1 mod 4 below plateau start (2j+4=26) -> {1,5,9,13,17,21,25} CONFIRMED
  (first j since j=5 where the special band reaches 2j+3; w=25 -> k=n-12 which
  coincides with the plateau value, as at j=5/j=7 the last special hits the plateau);
  staircase typing n≡j(2) -> Zeros(k,1), n!≡j(2) -> Ones(k,0) CONFIRMED;
  staircase rows sit at w !≡ n (mod 2) (as at j=8, j=9, j=10);
  plateau k = n-2*ceil((j+1)/2) = n-12, from w = 2j+4/2j+5 (26 even / 27 odd)
  up to n+2*floor(j/2)+1 = n+11 CONFIRMED;
  steps floor((j+1)/2) = 6 (n-14..n-24 at w = n+13..n+23) CONFIRMED;
  stabilization w >= n+2j+2 = n+24 CONFIRMED; stable value [n = j mod 2] = [n odd] CONFIRMED.
  Exception count S:55 (F:3, G:6, I:13, J:10, L:16, M:23, N:26, P:32, Q:41, R:52, S:55).
  NEW: exception rows quasi-linear at j=11 (2k+w law above), unlike j<=10.

Engine pin 447f639d (git blob 447f639ded0c0a9e3857518bf643b5657862094d).
Finite verification windows only; no 11x11 claim; verdicts untouched.
"""


def S_pred(w, n, y):
    """Thirteen-pile closed form: H(y+w, (n,)+ (1,)*12, y). None if R<0."""
    R = y + w
    if R < 0:
        return None
    c = n % 2               # [n odd] = stable value / SAT tail
    B = n + 12 + c
    # ---- exceptions (machine-classified) ----
    if n == 1 and w == 3:
        return 0 if y <= 11 else (2 if y == 12 else 1)       # Zeros(12,1)
    if n == 1 and w == 7:
        return 0 if y <= 9 else (2 if y == 10 else 1)        # Zeros(10,1)
    if n == 1 and w == 11:
        return 0 if y <= 7 else (2 if y == 8 else 1)         # Zeros(8,1)
    if n == 1 and w == 15:
        return 0 if y <= 5 else (2 if y == 6 else 1)         # Zeros(6,1)
    if n == 1 and w == 19:
        return 0 if y <= 3 else (2 if y == 4 else 1)         # Zeros(4,1)
    if n == 1 and w == 23:
        return 0 if y <= 1 else (2 if y == 2 else 1)         # Zeros(2,1)
    if n == 2 and w == 4:
        return 1 if y <= 10 else (2 if y == 11 else 0)       # Ones(11,0)
    if n == 2 and w == 6:
        return 0                                              # C(0)
    if n == 2 and w == 8:
        return 1 if y <= 8 else (2 if y == 9 else 0)         # Ones(9,0)
    if n == 2 and w == 10:
        return 0                                              # C(0)
    if n == 2 and w == 12:
        return 1 if y <= 6 else (2 if y == 7 else 0)         # Ones(7,0)
    if n == 2 and w == 16:
        return 1 if y <= 4 else (2 if y == 5 else 0)         # Ones(5,0)
    if n == 2 and w == 20:
        return 1 if y <= 2 else (2 if y == 3 else 0)         # Ones(3,0)
    if n == 2 and w == 24:
        return 1 if y <= 0 else (2 if y == 1 else 0)         # Ones(1,0)
    if n == 3 and w == 5:
        return 2 * (R % 2) if R < B else c                   # SAT(B(3))
    if n == 3 and w == 7:
        return 1                                              # C(1)
    if n == 3 and w == 9:
        return 0 if y <= 7 else (2 if y == 8 else 1)         # Zeros(8,1)
    if n == 3 and w == 11:
        return 1                                              # C(1)
    if n == 3 and w == 13:
        return 0 if y <= 5 else (2 if y == 6 else 1)         # Zeros(6,1)
    if n == 3 and w == 15:
        return 1                                              # C(1)
    if n == 3 and w == 17:
        return 0 if y <= 3 else (2 if y == 4 else 1)        # Zeros(4,1)
    if n == 3 and w == 21:
        return 0 if y <= 1 else (2 if y == 2 else 1)         # Zeros(2,1)
    if n == 3 and w == 25:
        return 2 * (R % 2) if R < 26 else c                   # SAT(26) = Zeros(0,1)
    if n == 4 and w == 10:
        return 1 if y <= 6 else (2 if y == 7 else 0)         # Ones(7,0)
    if n == 4 and w == 12:
        return 0                                              # C(0)
    if n == 4 and w == 14:
        return 1 if y <= 4 else (2 if y == 5 else 0)         # Ones(5,0)
    if n == 4 and w == 17:
        return 0                                              # C(0)
    if n == 4 and w == 18:
        return 1 if y <= 2 else (2 if y == 3 else 0)         # Ones(3,0)
    if n == 4 and w == 22:
        return 1 if y <= 0 else (2 if y == 1 else 0)         # Ones(1,0)
    if n == 5 and w == 11:
        return 0 if y <= 7 else (2 if y == 8 else 1)         # Zeros(8,1)
    if n == 5 and w == 15:
        return 0 if y <= 5 else (2 if y == 6 else 1)         # Zeros(6,1)
    if n == 5 and w == 19:
        return 0 if y <= 3 else (2 if y == 4 else 1)         # Zeros(4,1)
    if n == 5 and w == 23:
        return 0 if y <= 1 else (2 if y == 2 else 1)         # Zeros(2,1)
    if n == 6 and w == 12:
        return 1 if y <= 6 else (2 if y == 7 else 0)         # Ones(7,0)
    if n == 6 and w == 14:
        return 0                                              # C(0)
    if n == 6 and w == 16:
        return 1 if y <= 4 else (2 if y == 5 else 0)         # Ones(5,0)
    if n == 6 and w == 20:
        return 1 if y <= 2 else (2 if y == 3 else 0)         # Ones(3,0)
    if n == 6 and w == 24:
        return 1 if y <= 0 else (2 if y == 1 else 0)         # Ones(1,0)
    if n == 7 and w == 13:
        return 2 * (R % 2) if R < B else c                   # SAT(B(7))
    if n == 7 and w == 15:
        return 1                                              # C(1)
    if n == 7 and w == 17:
        return 0 if y <= 3 else (2 if y == 4 else 1)         # Zeros(4,1)
    if n == 7 and w == 19:
        return 1                                              # C(1)
    if n == 7 and w == 21:
        return 0 if y <= 1 else (2 if y == 2 else 1)         # Zeros(2,1)
    if n == 7 and w == 25:
        return 2 * (R % 2) if R < 26 else c                   # SAT(26)
    if n == 8 and w == 18:
        return 1 if y <= 2 else (2 if y == 3 else 0)         # Ones(3,0)
    if n == 8 and w == 21:
        return 0                                              # C(0)
    if n == 8 and w == 22:
        return 1 if y <= 0 else (2 if y == 1 else 0)         # Ones(1,0)
    if n == 9 and w == 19:
        return 0 if y <= 3 else (2 if y == 4 else 1)         # Zeros(4,1)
    if n == 9 and w == 23:
        return 0 if y <= 1 else (2 if y == 2 else 1)         # Zeros(2,1)
    if n == 10 and w == 20:
        return 1 if y <= 2 else (2 if y == 3 else 0)         # Ones(3,0)
    if n == 10 and w == 24:
        return 1 if y <= 0 else (2 if y == 1 else 0)         # Ones(1,0)
    if n == 11 and w == 21:
        return 2 * (R % 2) if R < B else c                   # SAT(B(11))
    if n == 11 and w == 23:
        return 1                                              # C(1)
    if n == 11 and w == 25:
        return 2 * (R % 2) if R < 26 else c                   # SAT(26)
    if n == 12 and w == 25:
        return 0                                              # C(0)
    # (A) SAT region
    if w <= 0 or w in (2, 3, 4, 6, 7, 8, 10, 11, 12, 14, 15, 16, 18, 19, 20, 22, 23, 24):
        return 2 * (R % 2) if R < B else c
    # (B) special w = 1 mod 4
    if w in (1, 5, 9, 13, 17, 21, 25):
        if n % 2 == 1:
            return 1
        k = n + 12 - 4 * ((w - 1) // 4)     # n+12, n+8, n+4, n, n-4, n-8, n-12
        if y <= k - 1:
            return 1
        if y == k:
            return 2
        return 0                           # degenerate k<0 -> constant 0
    # (E) n odd: Zeros type on even w
    if n % 2 == 1:
        if w >= 26 and w % 2 == 0:
            if w <= n + 11:
                if y <= n - 13:
                    return 0
                if y == n - 12:
                    return 2
                return 1
            if w == n + 13:
                if y <= n - 15:
                    return 0
                if y == n - 14:
                    return 2
                return 1
            if w == n + 15:
                if y <= n - 17:
                    return 0
                if y == n - 16:
                    return 2
                return 1
            if w == n + 17:
                if y <= n - 19:
                    return 0
                if y == n - 18:
                    return 2
                return 1
            if w == n + 19:
                if y <= n - 21:
                    return 0
                if y == n - 20:
                    return 2
                return 1
            if w == n + 21:
                if y <= n - 23:
                    return 0
                if y == n - 22:
                    return 2
                return 1
            if w == n + 23:
                if y <= n - 25:
                    return 0
                if y == n - 24:
                    return 2
                return 1
        return 1
    # (F) n even: Ones type on odd w
    else:
        if w >= 27 and w % 2 == 1:
            if w <= n + 11:
                if y <= n - 13:
                    return 1
                if y == n - 12:
                    return 2
                return 0
            if w == n + 13:
                if y <= n - 15:
                    return 1
                if y == n - 14:
                    return 2
                return 0
            if w == n + 15:
                if y <= n - 17:
                    return 1
                if y == n - 16:
                    return 2
                return 0
            if w == n + 17:
                if y <= n - 19:
                    return 1
                if y == n - 18:
                    return 2
                return 0
            if w == n + 19:
                if y <= n - 21:
                    return 1
                if y == n - 20:
                    return 2
                return 0
            if w == n + 21:
                if y <= n - 23:
                    return 1
                if y == n - 22:
                    return 2
                return 0
            if w == n + 23:
                if y <= n - 25:
                    return 1
                if y == n - 24:
                    return 2
                return 0
        return 0


def S_path(w, n, y):
    """S_pred with decision-path trace. Returns (value, path)."""
    R = y + w
    if R < 0:
        return None, ("R<0",)
    c = n % 2
    B = n + 12 + c
    exc = {(1, 3): "Z12", (1, 7): "Z10", (1, 11): "Z8", (1, 15): "Z6",
           (1, 19): "Z4", (1, 23): "Z2",
           (2, 4): "O11", (2, 6): "C0", (2, 8): "O9", (2, 10): "C0",
           (2, 12): "O7", (2, 16): "O5", (2, 20): "O3", (2, 24): "O1",
           (3, 5): "SATB", (3, 7): "C1", (3, 9): "Z8", (3, 11): "C1",
           (3, 13): "Z6", (3, 15): "C1", (3, 17): "Z4", (3, 21): "Z2",
           (3, 25): "SAT26",
           (4, 10): "O7", (4, 12): "C0", (4, 14): "O5", (4, 17): "C0",
           (4, 18): "O3", (4, 22): "O1",
           (5, 11): "Z8", (5, 15): "Z6", (5, 19): "Z4", (5, 23): "Z2",
           (6, 12): "O7", (6, 14): "C0", (6, 16): "O5", (6, 20): "O3",
           (6, 24): "O1",
           (7, 13): "SATB", (7, 15): "C1", (7, 17): "Z4", (7, 19): "C1",
           (7, 21): "Z2", (7, 25): "SAT26",
           (8, 18): "O3", (8, 21): "C0", (8, 22): "O1",
           (9, 19): "Z4", (9, 23): "Z2",
           (10, 20): "O3", (10, 24): "O1",
           (11, 21): "SATB", (11, 23): "C1", (11, 25): "SAT26",
           (12, 25): "C0"}
    if (n, w) in exc:
        return S_pred(w, n, y), ("X", exc[(n, w)])
    if w <= 0 or w in (2, 3, 4, 6, 7, 8, 10, 11, 12, 14, 15, 16, 18, 19, 20, 22, 23, 24):
        if R < B:
            return 2 * (R % 2), ("A", "ramp")
        return c, ("A", "tail")
    if w in (1, 5, 9, 13, 17, 21, 25):
        if n % 2 == 1:
            return 1, ("B", "odd")
        k = n + 12 - 4 * ((w - 1) // 4)
        if y <= k - 1:
            return 1, ("B", "even", "y<k")
        if y == k:
            return 2, ("B", "even", "y=k")
        return 0, ("B", "even", "y>k")
    if n % 2 == 1:
        if w >= 26 and w % 2 == 0:
            if w <= n + 11:
                if y <= n - 13:
                    return 0, ("E", "Z12", "y<=n-13")
                if y == n - 12:
                    return 2, ("E", "Z12", "y=n-12")
                return 1, ("E", "Z12", "y>=n-11")
            if w == n + 13:
                if y <= n - 15:
                    return 0, ("E", "Z14", "y<=n-15")
                if y == n - 14:
                    return 2, ("E", "Z14", "y=n-14")
                return 1, ("E", "Z14", "y>=n-13")
            if w == n + 15:
                if y <= n - 17:
                    return 0, ("E", "Z16", "y<=n-17")
                if y == n - 16:
                    return 2, ("E", "Z16", "y=n-16")
                return 1, ("E", "Z16", "y>=n-15")
            if w == n + 17:
                if y <= n - 19:
                    return 0, ("E", "Z18", "y<=n-19")
                if y == n - 18:
                    return 2, ("E", "Z18", "y=n-18")
                return 1, ("E", "Z18", "y>=n-17")
            if w == n + 19:
                if y <= n - 21:
                    return 0, ("E", "Z20", "y<=n-21")
                if y == n - 20:
                    return 2, ("E", "Z20", "y=n-20")
                return 1, ("E", "Z20", "y>=n-19")
            if w == n + 21:
                if y <= n - 23:
                    return 0, ("E", "Z22", "y<=n-23")
                if y == n - 22:
                    return 2, ("E", "Z22", "y=n-22")
                return 1, ("E", "Z22", "y>=n-21")
            if w == n + 23:
                if y <= n - 25:
                    return 0, ("E", "Z24", "y<=n-25")
                if y == n - 24:
                    return 2, ("E", "Z24", "y=n-24")
                return 1, ("E", "Z24", "y>=n-23")
        return 1, ("E", "else",)
    else:
        if w >= 27 and w % 2 == 1:
            if w <= n + 11:
                if y <= n - 13:
                    return 1, ("F", "O12", "y<=n-13")
                if y == n - 12:
                    return 2, ("F", "O12", "y=n-12")
                return 0, ("F", "O12", "y>=n-11")
            if w == n + 13:
                if y <= n - 15:
                    return 1, ("F", "O14", "y<=n-15")
                if y == n - 14:
                    return 2, ("F", "O14", "y=n-14")
                return 0, ("F", "O14", "y>=n-13")
            if w == n + 15:
                if y <= n - 17:
                    return 1, ("F", "O16", "y<=n-17")
                if y == n - 16:
                    return 2, ("F", "O16", "y=n-16")
                return 0, ("F", "O16", "y>=n-15")
            if w == n + 17:
                if y <= n - 19:
                    return 1, ("F", "O18", "y<=n-19")
                if y == n - 18:
                    return 2, ("F", "O18", "y=n-18")
                return 0, ("F", "O18", "y>=n-17")
            if w == n + 19:
                if y <= n - 21:
                    return 1, ("F", "O20", "y<=n-21")
                if y == n - 20:
                    return 2, ("F", "O20", "y=n-20")
                return 0, ("F", "O20", "y>=n-19")
            if w == n + 21:
                if y <= n - 23:
                    return 1, ("F", "O22", "y<=n-23")
                if y == n - 22:
                    return 2, ("F", "O22", "y=n-22")
                return 0, ("F", "O22", "y>=n-21")
            if w == n + 23:
                if y <= n - 25:
                    return 1, ("F", "O24", "y<=n-25")
                if y == n - 24:
                    return 2, ("F", "O24", "y=n-24")
                return 0, ("F", "O24", "y>=n-23")
        return 0, ("F", "else",)
