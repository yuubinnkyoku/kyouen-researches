#!/usr/bin/env python3
"""Tmap.py - CONJECTURED COMPLETE CLOSED FORM for the fourteen-pile family
T_w(n,y) = H(y+w, (n,1,1,1,1,1,1,1,1,1,1,1,1,1), y), diagonal coords w = R - z
(K3747 candidate). j=12 step of the reference-row tower: (n,1^{j+1}), j=12.

Engine semantics (pin 447f639d) for X = (n,1^13):
  - stone removal from pile n (n>=2): child (n-1,1^13) at (R-1, z) -> T_{w-1}(n-1, y)
  - removal of a 1-pile:             child (n,1^12) at (R-1, z+1) -> S_{w-2}(n, y+1)
    (S = K3746 thirteen-pile closed form, proved)
  - z-hand (y>=1):                   1 ^ T_w(n, y-1)

COMPLETE MAP (observed n<=22, -4<=w<=66, y<=150; to be proved by saturated
finite case verification + strong induction on R):

Let [n even] = 1 - n mod 2, B(n) = n + 13 + [n even], R = y + w.
SAT(B') denotes 2[R odd] if R < B' else [n even].

EXCEPTIONS (66 small-n breaks, all n<=11; machine-classified, no eyeballing):
  (1,3): C(0)   (1,5): Ones(12,0)  (1,7): C(0)   (1,9): Ones(10,0)
  (1,11): C(0)  (1,13): Ones(8,0)  (1,17): Ones(6,0)  (1,21): Ones(4,0)
  (1,25): Ones(2,0)
  (2,4): C(1)   (2,6): Zeros(11,1)  (2,8): C(1)   (2,10): Zeros(9,1)
  (2,12): C(1)  (2,14): Zeros(7,1)  (2,18): Zeros(5,1)  (2,22): Zeros(3,1)
  (2,26): SAT(28)     [= Zeros(1,1)]
  (3,5): SAT(B(3))    (3,7): Ones(10,0)  (3,9): C(0)   (3,11): Ones(8,0)
  (3,13): C(0)  (3,15): Ones(6,0)  (3,17): C(0)  (3,19): Ones(4,0)
  (3,23): Ones(2,0)   (3,27): SAT(28)     [= Ones(0,0)]
  (4,10): C(1)  (4,12): Zeros(7,1)  (4,14): C(1)  (4,16): Zeros(5,1)
  (4,20): Zeros(3,1)  (4,24): SAT(26)      [= Zeros(1,1)]
  (5,11): C(0)  (5,13): Ones(8,0)  (5,15): C(0)  (5,17): Ones(6,0)
  (5,21): Ones(4,0)   (5,25): Ones(2,0)
  (6,12): C(1)  (6,14): Zeros(7,1)  (6,16): C(1)  (6,18): Zeros(5,1)
  (6,22): Zeros(3,1)  (6,26): SAT(28)
  (7,13): SAT(B(7))   (7,15): Ones(6,0)  (7,17): C(0)  (7,19): Ones(4,0)
  (7,21): C(0)  (7,23): Ones(2,0)   (7,27): SAT(28)
  (8,18): C(1)  (8,20): Zeros(3,1)  (8,24): SAT(26)
  (9,19): C(0)  (9,21): Ones(4,0)   (9,25): Ones(2,0)
  (10,20): C(1)  (10,22): Zeros(3,1)  (10,26): SAT(28)
  (11,21): SAT(B(11))  (11,23): Ones(2,0)  (11,25): C(0)  (11,27): SAT(28)

QUASI-LINEAR EXCEPTION FAMILIES (confirmed at j=10,11,12 - the j=11 discovery
persists at j=12 with the w-congruence alternating by j parity):
  Ones rows (n odd):  w = n (mod 4) [j=12; j=11: n+2], 2k+w = 2j+5-2[n=3 mod 4];
  Zeros rows (n even): w = n (mod 4) [j=12], 2k+w = 2j+4-2[n=0 mod 4];
  C rows: value = stable value c, w = n+2 (mod 4) at j=12;
  SAT(B(n)) rows at (n,w)=(3,5),(7,13),(11,21)  (n=3 mod 4, w=2n-1) - same as j=11;
  SAT(2j+4)=SAT(28) echo rows at (2,26),(3,27),(6,26),(7,27),(10,26),(11,27)
    (n=2,3 mod 4 cycle, w=2j+2/2j+3) - the full 6-point family returns (at j=11
    only the n=3 mod 4 half appeared as SAT, the even-w half was Ones(1,0));
  SAT(2j+2)=SAT(26) rows at (4,24),(8,24) (n=0 mod 4, w=2j).

(A) w <= 0 or w in {2,3,4,6,7,8,10,11,12,14,15,16,18,19,20,22,23,24,26,27} ["SAT law"]:
      T = SAT(B(n)) = 2[R odd] if R < B(n) else [n even]
(B) w in {1,5,9,13,17,21,25}  ["special 1 mod 4", w = 1+4i, i=0..6]:
      n even: T = 1
      n odd:  T = Ones(n+13-4i, 0)
(E) n even (n = j mod 2 -> Zeros type, ODD w), w >= 29, w odd:
      odd w, 29 <= w <= n+13: T = 0 (y<=n-15) / 2 (y=n-14) / 1 (y>=n-13)   [Zeros(n-14,1)]
      w = n+15:              T = 0 (y<=n-17) / 2 (y=n-16) / 1 (y>=n-15)   [Zeros(n-16,1)]
      w = n+17:              T = 0 (y<=n-19) / 2 (y=n-18) / 1 (y>=n-17)   [Zeros(n-18,1)]
      w = n+19:              T = 0 (y<=n-21) / 2 (y=n-20) / 1 (y>=n-19)   [Zeros(n-20,1)]
      w = n+21:              T = 0 (y<=n-23) / 2 (y=n-22) / 1 (y>=n-21)  [Zeros(n-22,1)]
      w = n+23:              T = 0 (y<=n-25) / 2 (y=n-24) / 1 (y>=n-23)  [Zeros(n-24,1)]
      w = n+25:              T = 0 (y<=n-27) / 2 (y=n-26) / 1 (y>=n-25)  [Zeros(n-26,1)]
      otherwise (odd w > n+25, even w >= 28): T = 1
(F) n odd (n !≡ j(2) -> Ones type, EVEN w), w >= 28, w even:
      even w, 28 <= w <= n+13: T = 1 (y<=n-15) / 2 (y=n-14) / 0 (y>=n-13)   [Ones(n-14,0)]
      w = n+15:               T = 1 (y<=n-17) / 2 (y=n-16) / 0 (y>=n-15)   [Ones(n-16,0)]
      w = n+17:               T = 1 (y<=n-19) / 2 (y=n-18) / 0 (y>=n-17)   [Ones(n-18,0)]
      w = n+19:               T = 1 (y<=n-21) / 2 (y=n-20) / 0 (y>=n-19)   [Ones(n-20,0)]
      w = n+21:               T = 1 (y<=n-23) / 2 (y=n-22) / 0 (y>=n-21)  [Ones(n-22,0)]
      w = n+23:               T = 1 (y<=n-25) / 2 (y=n-24) / 0 (y>=n-23)  [Ones(n-24,0)]
      w = n+25:               T = 1 (y<=n-27) / 2 (y=n-26) / 0 (y>=n-25)  [Ones(n-26,0)]
      otherwise (even w > n+25, odd w >= 29): T = 0

Degenerate Ones/Zeros with negative k collapse to the constant tail and
reproduce the small-n constants. Base R=0: falls in (A) SAT with R=0 < B(n)
-> 0 = H(0,X,z). Consistent.

Meta-conjecture checks at j=12 (tower (n,1^(j+1))):
  B_j(n) = n+j+1+[n=j mod 2] -> n+13+[n even] CONFIRMED;
  SAT band {2,3,4} u ({6..2j+3} minus 1 mod 4) = {2,3,4,6,7,8,10,11,12,14,15,16,18,19,20,22,23,24,26,27} CONFIRMED;
  special w = 1 mod 4 below plateau start (2j+4=28) -> {1,5,9,13,17,21,25} CONFIRMED
  (same set as j=11: 2j+3=27 is 3 mod 4, next 1 mod 4 is 29 >= 28);
  staircase typing n≡j(2) -> Zeros(k,1), n!≡j(2) -> Ones(k,0) CONFIRMED;
  staircase rows sit at w !≡ n (mod 2);
  plateau k = n-2*ceil((j+1)/2) = n-14, from w = 2j+4/2j+5 (28 even / 29 odd)
  up to n+2*floor(j/2)+1 = n+13 CONFIRMED;
  steps floor((j+1)/2) = 6 (n-16..n-26 at w = n+15..n+25) CONFIRMED;
  stabilization w >= n+2j+2 = n+26 CONFIRMED; stable value [n = j mod 2] = [n even] CONFIRMED.
  Exception count T:66 (F:3, G:6, I:13, J:10, L:16, M:23, N:26, P:32, Q:41, R:52, S:55, T:66).

Engine pin 447f639d (git blob 447f639ded0c0a9e3857518bf643b5657862094d).
Finite verification windows only; no 11x11 claim; verdicts untouched.
"""


def T_pred(w, n, y):
    """Fourteen-pile closed form: H(y+w, (n,)+ (1,)*13, y). None if R<0."""
    R = y + w
    if R < 0:
        return None
    c = 1 - n % 2             # [n even] = stable value / SAT tail
    B = n + 13 + c
    # ---- exceptions (machine-classified) ----
    if n == 1 and w == 3:
        return 0                                              # C(0)
    if n == 1 and w == 5:
        return 1 if y <= 11 else (2 if y == 12 else 0)        # Ones(12,0)
    if n == 1 and w == 7:
        return 0                                              # C(0)
    if n == 1 and w == 9:
        return 1 if y <= 9 else (2 if y == 10 else 0)         # Ones(10,0)
    if n == 1 and w == 11:
        return 0                                              # C(0)
    if n == 1 and w == 13:
        return 1 if y <= 7 else (2 if y == 8 else 0)          # Ones(8,0)
    if n == 1 and w == 17:
        return 1 if y <= 5 else (2 if y == 6 else 0)          # Ones(6,0)
    if n == 1 and w == 21:
        return 1 if y <= 3 else (2 if y == 4 else 0)          # Ones(4,0)
    if n == 1 and w == 25:
        return 1 if y <= 1 else (2 if y == 2 else 0)          # Ones(2,0)
    if n == 2 and w == 4:
        return 1                                              # C(1)
    if n == 2 and w == 6:
        return 0 if y <= 10 else (2 if y == 11 else 1)       # Zeros(11,1)
    if n == 2 and w == 8:
        return 1                                              # C(1)
    if n == 2 and w == 10:
        return 0 if y <= 8 else (2 if y == 9 else 1)         # Zeros(9,1)
    if n == 2 and w == 12:
        return 1                                              # C(1)
    if n == 2 and w == 14:
        return 0 if y <= 6 else (2 if y == 7 else 1)         # Zeros(7,1)
    if n == 2 and w == 18:
        return 0 if y <= 4 else (2 if y == 5 else 1)         # Zeros(5,1)
    if n == 2 and w == 22:
        return 0 if y <= 2 else (2 if y == 3 else 1)         # Zeros(3,1)
    if n == 2 and w == 26:
        return 2 * (R % 2) if R < 28 else c                    # SAT(28) = Zeros(1,1)
    if n == 3 and w == 5:
        return 2 * (R % 2) if R < B else c                    # SAT(B(3))
    if n == 3 and w == 7:
        return 1 if y <= 9 else (2 if y == 10 else 0)        # Ones(10,0)
    if n == 3 and w == 9:
        return 0                                              # C(0)
    if n == 3 and w == 11:
        return 1 if y <= 7 else (2 if y == 8 else 0)         # Ones(8,0)
    if n == 3 and w == 13:
        return 0                                              # C(0)
    if n == 3 and w == 15:
        return 1 if y <= 5 else (2 if y == 6 else 0)         # Ones(6,0)
    if n == 3 and w == 17:
        return 0                                              # C(0)
    if n == 3 and w == 19:
        return 1 if y <= 3 else (2 if y == 4 else 0)        # Ones(4,0)
    if n == 3 and w == 23:
        return 1 if y <= 1 else (2 if y == 2 else 0)        # Ones(2,0)
    if n == 3 and w == 27:
        return 2 * (R % 2) if R < 28 else c                    # SAT(28) = Ones(0,0)
    if n == 4 and w == 10:
        return 1                                              # C(1)
    if n == 4 and w == 12:
        return 0 if y <= 6 else (2 if y == 7 else 1)         # Zeros(7,1)
    if n == 4 and w == 14:
        return 1                                              # C(1)
    if n == 4 and w == 16:
        return 0 if y <= 4 else (2 if y == 5 else 1)         # Zeros(5,1)
    if n == 4 and w == 20:
        return 0 if y <= 2 else (2 if y == 3 else 1)         # Zeros(3,1)
    if n == 4 and w == 24:
        return 2 * (R % 2) if R < 26 else c                   # SAT(26) = Zeros(1,1)
    if n == 5 and w == 11:
        return 0                                              # C(0)
    if n == 5 and w == 13:
        return 1 if y <= 7 else (2 if y == 8 else 0)         # Ones(8,0)
    if n == 5 and w == 15:
        return 0                                              # C(0)
    if n == 5 and w == 17:
        return 1 if y <= 5 else (2 if y == 6 else 0)         # Ones(6,0)
    if n == 5 and w == 21:
        return 1 if y <= 3 else (2 if y == 4 else 0)         # Ones(4,0)
    if n == 5 and w == 25:
        return 1 if y <= 1 else (2 if y == 2 else 0)        # Ones(2,0)
    if n == 6 and w == 12:
        return 1                                              # C(1)
    if n == 6 and w == 14:
        return 0 if y <= 6 else (2 if y == 7 else 1)         # Zeros(7,1)
    if n == 6 and w == 16:
        return 1                                              # C(1)
    if n == 6 and w == 18:
        return 0 if y <= 4 else (2 if y == 5 else 1)         # Zeros(5,1)
    if n == 6 and w == 22:
        return 0 if y <= 2 else (2 if y == 3 else 1)         # Zeros(3,1)
    if n == 6 and w == 26:
        return 2 * (R % 2) if R < 28 else c                    # SAT(28)
    if n == 7 and w == 13:
        return 2 * (R % 2) if R < B else c                    # SAT(B(7))
    if n == 7 and w == 15:
        return 1 if y <= 5 else (2 if y == 6 else 0)         # Ones(6,0)
    if n == 7 and w == 17:
        return 0                                              # C(0)
    if n == 7 and w == 19:
        return 1 if y <= 3 else (2 if y == 4 else 0)         # Ones(4,0)
    if n == 7 and w == 21:
        return 0                                              # C(0)
    if n == 7 and w == 23:
        return 1 if y <= 1 else (2 if y == 2 else 0)         # Ones(2,0)
    if n == 7 and w == 27:
        return 2 * (R % 2) if R < 28 else c                    # SAT(28)
    if n == 8 and w == 18:
        return 1                                              # C(1)
    if n == 8 and w == 20:
        return 0 if y <= 2 else (2 if y == 3 else 1)         # Zeros(3,1)
    if n == 8 and w == 24:
        return 2 * (R % 2) if R < 26 else c                   # SAT(26)
    if n == 9 and w == 19:
        return 0                                              # C(0)
    if n == 9 and w == 21:
        return 1 if y <= 3 else (2 if y == 4 else 0)         # Ones(4,0)
    if n == 9 and w == 25:
        return 1 if y <= 1 else (2 if y == 2 else 0)         # Ones(2,0)
    if n == 10 and w == 20:
        return 1                                              # C(1)
    if n == 10 and w == 22:
        return 0 if y <= 2 else (2 if y == 3 else 1)         # Zeros(3,1)
    if n == 10 and w == 26:
        return 2 * (R % 2) if R < 28 else c                   # SAT(28)
    if n == 11 and w == 21:
        return 2 * (R % 2) if R < B else c                    # SAT(B(11))
    if n == 11 and w == 23:
        return 1 if y <= 1 else (2 if y == 2 else 0)         # Ones(2,0)
    if n == 11 and w == 25:
        return 0                                              # C(0)
    if n == 11 and w == 27:
        return 2 * (R % 2) if R < 28 else c                    # SAT(28)
    # (A) SAT region
    if w <= 0 or w in (2, 3, 4, 6, 7, 8, 10, 11, 12, 14, 15, 16, 18, 19, 20, 22, 23, 24, 26, 27):
        return 2 * (R % 2) if R < B else c
    # (B) special w = 1 mod 4
    if w in (1, 5, 9, 13, 17, 21, 25):
        if n % 2 == 0:
            return 1
        k = n + 13 - 4 * ((w - 1) // 4)     # n+13, n+9, n+5, n+1, n-3, n-7, n-11
        if y <= k - 1:
            return 1
        if y == k:
            return 2
        return 0                           # degenerate k<0 -> constant 0
    # (E) n even: Zeros type on odd w
    if n % 2 == 0:
        if w >= 29 and w % 2 == 1:
            if w <= n + 13:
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
            if w == n + 25:
                if y <= n - 27:
                    return 0
                if y == n - 26:
                    return 2
                return 1
        return 1
    # (F) n odd: Ones type on even w
    else:
        if w >= 28 and w % 2 == 0:
            if w <= n + 13:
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
            if w == n + 25:
                if y <= n - 27:
                    return 1
                if y == n - 26:
                    return 2
                return 0
        return 0


def T_path(w, n, y):
    """T_pred with decision-path trace. Returns (value, path)."""
    R = y + w
    if R < 0:
        return None, ("R<0",)
    c = 1 - n % 2
    B = n + 13 + c
    exc = {(1, 3): "C0", (1, 5): "O12", (1, 7): "C0", (1, 9): "O10",
           (1, 11): "C0", (1, 13): "O8", (1, 17): "O6", (1, 21): "O4",
           (1, 25): "O2",
           (2, 4): "C1", (2, 6): "Z11", (2, 8): "C1", (2, 10): "Z9",
           (2, 12): "C1", (2, 14): "Z7", (2, 18): "Z5", (2, 22): "Z3",
           (2, 26): "SAT28",
           (3, 5): "SATB", (3, 7): "O10", (3, 9): "C0", (3, 11): "O8",
           (3, 13): "C0", (3, 15): "O6", (3, 17): "C0", (3, 19): "O4",
           (3, 23): "O2", (3, 27): "SAT28",
           (4, 10): "C1", (4, 12): "Z7", (4, 14): "C1", (4, 16): "Z5",
           (4, 20): "Z3", (4, 24): "SAT26",
           (5, 11): "C0", (5, 13): "O8", (5, 15): "C0", (5, 17): "O6",
           (5, 21): "O4", (5, 25): "O2",
           (6, 12): "C1", (6, 14): "Z7", (6, 16): "C1", (6, 18): "Z5",
           (6, 22): "Z3", (6, 26): "SAT28",
           (7, 13): "SATB", (7, 15): "O6", (7, 17): "C0", (7, 19): "O4",
           (7, 21): "C0", (7, 23): "O2", (7, 27): "SAT28",
           (8, 18): "C1", (8, 20): "Z3", (8, 24): "SAT26",
           (9, 19): "C0", (9, 21): "O4", (9, 25): "O2",
           (10, 20): "C1", (10, 22): "Z3", (10, 26): "SAT28",
           (11, 21): "SATB", (11, 23): "O2", (11, 25): "C0", (11, 27): "SAT28"}
    if (n, w) in exc:
        return T_pred(w, n, y), ("X", exc[(n, w)])
    if w <= 0 or w in (2, 3, 4, 6, 7, 8, 10, 11, 12, 14, 15, 16, 18, 19, 20, 22, 23, 24, 26, 27):
        if R < B:
            return 2 * (R % 2), ("A", "ramp")
        return c, ("A", "tail")
    if w in (1, 5, 9, 13, 17, 21, 25):
        if n % 2 == 0:
            return 1, ("B", "even")
        k = n + 13 - 4 * ((w - 1) // 4)
        if y <= k - 1:
            return 1, ("B", "odd", "y<k")
        if y == k:
            return 2, ("B", "odd", "y=k")
        return 0, ("B", "odd", "y>k")
    if n % 2 == 0:
        if w >= 29 and w % 2 == 1:
            if w <= n + 13:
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
            if w == n + 25:
                if y <= n - 27:
                    return 0, ("E", "Z26", "y<=n-27")
                if y == n - 26:
                    return 2, ("E", "Z26", "y=n-26")
                return 1, ("E", "Z26", "y>=n-25")
        return 1, ("E", "else",)
    else:
        if w >= 28 and w % 2 == 0:
            if w <= n + 13:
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
            if w == n + 25:
                if y <= n - 27:
                    return 1, ("F", "O26", "y<=n-27")
                if y == n - 26:
                    return 2, ("F", "O26", "y=n-26")
                return 0, ("F", "O26", "y>=n-25")
        return 0, ("F", "else",)
