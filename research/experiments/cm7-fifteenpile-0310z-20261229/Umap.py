#!/usr/bin/env python3
"""Umap.py - CONJECTURED COMPLETE CLOSED FORM for the fifteen-pile family
U_w(n,y) = H(y+w, (n,1,1,1,1,1,1,1,1,1,1,1,1,1,1), y), diagonal coords w = R - z
(K3748 candidate). j=13 step of the reference-row tower: (n,1^{j+1}), j=13.

Engine semantics (pin 447f639d) for X = (n,1^14):
  - stone removal from pile n (n>=2): child (n-1,1^14) at (R-1, z) -> U_{w-1}(n-1, y)
  - removal of a 1-pile:             child (n,1^13) at (R-1, z+1) -> T_{w-2}(n, y+1)
    (T = K3747 fourteen-pile closed form, proved)
  - z-hand (y>=1):                   1 ^ U_w(n, y-1)

COMPLETE MAP (observed n<=22, -4<=w<=66, y<=150; to be proved by saturated
finite case verification + strong induction on R):

Let c = n mod 2 (= [n odd] = stable value, j=13 odd), B(n) = n + 14 + c,
R = y + w. SAT(B') denotes 2[R odd] if R < B' else c.

EXCEPTIONS (76 small-n breaks, all n<=15; machine-classified, no eyeballing):
  (1,3):Z14  (1,7):Z12  (1,11):Z10  (1,15):Z8  (1,19):Z6  (1,23):Z4  (1,27):Z2
  (2,4):O13  (2,6):C0  (2,8):O11  (2,10):C0  (2,12):O9  (2,14):C0  (2,16):O7
  (2,17):C0  (2,20):O5  (2,24):O3  (2,28):O1
  (3,5):SATB  (3,7):C1  (3,9):Z10  (3,11):C1  (3,13):Z8  (3,15):C1  (3,17):Z6
  (3,21):Z4  (3,25):Z2  (3,29):Z0
  (4,10):O9  (4,12):C0  (4,14):O7  (4,16):C0  (4,18):O5  (4,22):O3  (4,26):O1
  (5,11):Z10  (5,15):Z8  (5,19):Z6  (5,23):Z4  (5,27):Z2
  (6,12):O9  (6,14):C0  (6,16):O7  (6,18):C0  (6,20):O5  (6,21):C0  (6,24):O3
  (6,28):O1
  (7,13):SATB  (7,15):C1  (7,17):Z6  (7,19):C1  (7,21):Z4  (7,25):Z2  (7,29):Z0
  (8,18):O5  (8,20):C0  (8,22):O3  (8,26):O1
  (9,19):Z6  (9,23):Z4  (9,27):Z2
  (10,20):O5  (10,22):C0  (10,24):O3  (10,25):C0  (10,28):O1
  (11,21):SATB  (11,23):C1  (11,25):Z2  (11,29):Z0
  (12,26):O1
  (13,27):Z2
  (14,28):O1  (14,29):C0
  (15,29):SATB      [= Zeros(0,1); SAT(B(15))=SAT(30) ramp is visible: 29 < 30]

QUASI-LINEAR EXCEPTION FAMILY (confirmed at j=10,11,12,13 - unified law):
  Ones/Zeros rows: w = n + 2*[j odd] (mod 4),
    2k+w = 2j+4+[n odd]-2[n=0,3 mod 4],
    w_start = smallest w in the residue class with w >= 2n+[j even],
    w <= 2j+3  (j=13: w<=29; the k=0 endpoint at w=2j+3 appears for
    n=3 mod 4 as Z0/SAT(2j+4), truncated at k=2 for n=1 mod 4);
  C rows: value = stable value c, w = n (mod 4) [j odd; j even: n+2],
    2n+1 <= w <= n+2*ceil((j+1)/2)-2  (j=13: w <= n+12);
  SAT(B(n)) rows at (n,w) = (3,5),(7,13),(11,21),(15,29)  (n=3 mod 4, w=2n-1,
    visible while 2n-1 < B(n), i.e. n <= 15 at j=13);
  special-w k=0 breaks at (2,17),(6,21),(10,25),(14,29) (n=2 mod 4, w=n+15):
    the (B) law would give Ones(0,0) but the value is the degenerate
    staircase step Ones(n-16,0) = C(c) = 0.

(A) w <= 0 or w in {2,3,4,6,7,8,10,11,12,14,15,16,18,19,20,22,23,24,26,27,28}
    ["SAT law", band {2,3,4} u ({6..2j+3} minus 1 mod 4)]:
      U = SAT(B(n))
(B) w in {1,5,9,13,17,21,25,29}  ["special 1 mod 4", w = 1+4i, i=0..7]:
      n odd:  U = 1                        [C(1)]
      n even: U = Ones(n+14-4i, 0)         [k = n+14, n+10, n+6, n+2, n-2, n-6, n-10, n-14]
(E) n odd (n = j mod 2 -> Zeros type, EVEN w), w >= 30, w even:
      even w, 30 <= w <= n+13: U = 0 (y<=n-15) / 2 (y=n-14) / 1 (y>=n-13)   [Zeros(n-14,1)]
      w = n+15/17/19/21/23/25/27: Zeros(n-16/-18/-20/-22/-24/-26/-28, 1)
      otherwise: U = 1  (= c)
(F) n even (n !≡ j mod 2 -> Ones type, ODD w), w >= 31, w odd:
      odd w, 31 <= w <= n+13: U = 1 (y<=n-15) / 2 (y=n-14) / 0 (y>=n-13)    [Ones(n-14,0)]
      w = n+15/17/19/21/23/25/27: Ones(n-16/-18/-20/-22/-24/-26/-28, 0)
      otherwise: U = 0  (= c)

Degenerate Ones/Zeros with negative k collapse to the constant tail.
Base R=0: falls in (A) SAT with R=0 < B(n) -> 0 = H(0,X,z).

Meta-conjecture checks at j=13 (tower (n,1^(j+1))):
  B_j(n) = n+j+1+[n=j mod 2] -> n+14+[n odd] CONFIRMED;
  SAT band {2,3,4} u ({6..2j+3} minus 1 mod 4) = {2,..,28} minus 1 mod 4 CONFIRMED;
  special w = 1 mod 4 below 2j+4=30 -> {1,5,9,13,17,21,25,29} CONFIRMED
  (2j+3=29 is 1 mod 4: special w reaches 2j+3 for the first time since j=5;
  at w=29 the special value C(1)/Ones-family endpoint coincides with the
  SAT(2j+4)=SAT(30) echo for n=3 mod 4);
  staircase typing n≡j(2) -> Zeros(k,1), n!≡j(2) -> Ones(k,0) CONFIRMED;
  staircase rows sit at w !≡ n (mod 2);
  plateau k = n-2*ceil((j+1)/2) = n-14, from w = 2j+4/2j+5 (30 even / 31 odd)
  up to n+2*floor(j/2)+1 = n+13 CONFIRMED;
  steps floor((j+1)/2) = 7 (n-16..n-28 at w = n+15..n+27) CONFIRMED;
  stabilization w >= n+2j+2 = n+28; stable value [n = j mod 2] = [n odd].
  Exception count U:76 (F:3, G:6, I:13, J:10, L:16, M:23, N:26, P:32, Q:41,
  R:52, S:55, T:66, U:76).

Engine pin 447f639d (git blob 447f639ded0c0a9e3857518bf643b5657862094d).
Finite verification windows only; no 11x11 claim; verdicts untouched.
"""


def U_pred(w, n, y):
    """Fifteen-pile closed form: H(y+w, (n,)+ (1,)*14, y). None if R<0."""
    R = y + w
    if R < 0:
        return None
    c = n % 2                    # [n odd] = stable value / SAT tail (j=13)
    B = n + 14 + c
    # ---- exceptions (machine-classified) ----
    if n == 1 and w == 3:
        return 0 if y <= 13 else (2 if y == 14 else 1)        # Zeros(14,1)
    if n == 1 and w == 7:
        return 0 if y <= 11 else (2 if y == 12 else 1)        # Zeros(12,1)
    if n == 1 and w == 11:
        return 0 if y <= 9 else (2 if y == 10 else 1)         # Zeros(10,1)
    if n == 1 and w == 15:
        return 0 if y <= 7 else (2 if y == 8 else 1)         # Zeros(8,1)
    if n == 1 and w == 19:
        return 0 if y <= 5 else (2 if y == 6 else 1)         # Zeros(6,1)
    if n == 1 and w == 23:
        return 0 if y <= 3 else (2 if y == 4 else 1)         # Zeros(4,1)
    if n == 1 and w == 27:
        return 0 if y <= 1 else (2 if y == 2 else 1)         # Zeros(2,1)
    if n == 2 and w == 4:
        return 1 if y <= 12 else (2 if y == 13 else 0)       # Ones(13,0)
    if n == 2 and w == 6:
        return 0                                              # C(0)
    if n == 2 and w == 8:
        return 1 if y <= 10 else (2 if y == 11 else 0)       # Ones(11,0)
    if n == 2 and w == 10:
        return 0                                              # C(0)
    if n == 2 and w == 12:
        return 1 if y <= 8 else (2 if y == 9 else 0)         # Ones(9,0)
    if n == 2 and w == 14:
        return 0                                              # C(0)
    if n == 2 and w == 16:
        return 1 if y <= 6 else (2 if y == 7 else 0)         # Ones(7,0)
    if n == 2 and w == 17:
        return 0                                              # C(0) = Ones(-14,0)
    if n == 2 and w == 20:
        return 1 if y <= 4 else (2 if y == 5 else 0)         # Ones(5,0)
    if n == 2 and w == 24:
        return 1 if y <= 2 else (2 if y == 3 else 0)         # Ones(3,0)
    if n == 2 and w == 28:
        return 1 if y <= 0 else (2 if y == 1 else 0)         # Ones(1,0)
    if n == 3 and w == 5:
        return 2 * (R % 2) if R < B else c                    # SAT(B(3))
    if n == 3 and w == 7:
        return 1                                              # C(1)
    if n == 3 and w == 9:
        return 0 if y <= 9 else (2 if y == 10 else 1)        # Zeros(10,1)
    if n == 3 and w == 11:
        return 1                                              # C(1)
    if n == 3 and w == 13:
        return 0 if y <= 7 else (2 if y == 8 else 1)         # Zeros(8,1)
    if n == 3 and w == 15:
        return 1                                              # C(1)
    if n == 3 and w == 17:
        return 0 if y <= 5 else (2 if y == 6 else 1)         # Zeros(6,1)
    if n == 3 and w == 21:
        return 0 if y <= 3 else (2 if y == 4 else 1)         # Zeros(4,1)
    if n == 3 and w == 25:
        return 0 if y <= 1 else (2 if y == 2 else 1)         # Zeros(2,1)
    if n == 3 and w == 29:
        return 2 if y == 0 else 1                            # Zeros(0,1)
    if n == 4 and w == 10:
        return 1 if y <= 8 else (2 if y == 9 else 0)         # Ones(9,0)
    if n == 4 and w == 12:
        return 0                                              # C(0)
    if n == 4 and w == 14:
        return 1 if y <= 6 else (2 if y == 7 else 0)         # Ones(7,0)
    if n == 4 and w == 16:
        return 0                                              # C(0)
    if n == 4 and w == 18:
        return 1 if y <= 4 else (2 if y == 5 else 0)         # Ones(5,0)
    if n == 4 and w == 22:
        return 1 if y <= 2 else (2 if y == 3 else 0)         # Ones(3,0)
    if n == 4 and w == 26:
        return 1 if y <= 0 else (2 if y == 1 else 0)         # Ones(1,0)
    if n == 5 and w == 11:
        return 0 if y <= 9 else (2 if y == 10 else 1)        # Zeros(10,1)
    if n == 5 and w == 15:
        return 0 if y <= 7 else (2 if y == 8 else 1)         # Zeros(8,1)
    if n == 5 and w == 19:
        return 0 if y <= 5 else (2 if y == 6 else 1)         # Zeros(6,1)
    if n == 5 and w == 23:
        return 0 if y <= 3 else (2 if y == 4 else 1)         # Zeros(4,1)
    if n == 5 and w == 27:
        return 0 if y <= 1 else (2 if y == 2 else 1)         # Zeros(2,1)
    if n == 6 and w == 12:
        return 1 if y <= 8 else (2 if y == 9 else 0)         # Ones(9,0)
    if n == 6 and w == 14:
        return 0                                              # C(0)
    if n == 6 and w == 16:
        return 1 if y <= 6 else (2 if y == 7 else 0)         # Ones(7,0)
    if n == 6 and w == 18:
        return 0                                              # C(0)
    if n == 6 and w == 20:
        return 1 if y <= 4 else (2 if y == 5 else 0)         # Ones(5,0)
    if n == 6 and w == 21:
        return 0                                              # C(0) = Ones(-10,0)
    if n == 6 and w == 24:
        return 1 if y <= 2 else (2 if y == 3 else 0)         # Ones(3,0)
    if n == 6 and w == 28:
        return 1 if y <= 0 else (2 if y == 1 else 0)         # Ones(1,0)
    if n == 7 and w == 13:
        return 2 * (R % 2) if R < B else c                    # SAT(B(7))
    if n == 7 and w == 15:
        return 1                                              # C(1)
    if n == 7 and w == 17:
        return 0 if y <= 5 else (2 if y == 6 else 1)         # Zeros(6,1)
    if n == 7 and w == 19:
        return 1                                              # C(1)
    if n == 7 and w == 21:
        return 0 if y <= 3 else (2 if y == 4 else 1)         # Zeros(4,1)
    if n == 7 and w == 25:
        return 0 if y <= 1 else (2 if y == 2 else 1)         # Zeros(2,1)
    if n == 7 and w == 29:
        return 2 if y == 0 else 1                            # Zeros(0,1)
    if n == 8 and w == 18:
        return 1 if y <= 4 else (2 if y == 5 else 0)         # Ones(5,0)
    if n == 8 and w == 20:
        return 0                                              # C(0)
    if n == 8 and w == 22:
        return 1 if y <= 2 else (2 if y == 3 else 0)         # Ones(3,0)
    if n == 8 and w == 26:
        return 1 if y <= 0 else (2 if y == 1 else 0)         # Ones(1,0)
    if n == 9 and w == 19:
        return 0 if y <= 5 else (2 if y == 6 else 1)         # Zeros(6,1)
    if n == 9 and w == 23:
        return 0 if y <= 3 else (2 if y == 4 else 1)         # Zeros(4,1)
    if n == 9 and w == 27:
        return 0 if y <= 1 else (2 if y == 2 else 1)         # Zeros(2,1)
    if n == 10 and w == 20:
        return 1 if y <= 4 else (2 if y == 5 else 0)         # Ones(5,0)
    if n == 10 and w == 22:
        return 0                                              # C(0)
    if n == 10 and w == 24:
        return 1 if y <= 2 else (2 if y == 3 else 0)         # Ones(3,0)
    if n == 10 and w == 25:
        return 0                                              # C(0) = Ones(-6,0)
    if n == 10 and w == 28:
        return 1 if y <= 0 else (2 if y == 1 else 0)         # Ones(1,0)
    if n == 11 and w == 21:
        return 2 * (R % 2) if R < B else c                    # SAT(B(11))
    if n == 11 and w == 23:
        return 1                                              # C(1)
    if n == 11 and w == 25:
        return 0 if y <= 1 else (2 if y == 2 else 1)         # Zeros(2,1)
    if n == 11 and w == 29:
        return 2 if y == 0 else 1                            # Zeros(0,1)
    if n == 12 and w == 26:
        return 1 if y <= 0 else (2 if y == 1 else 0)         # Ones(1,0)
    if n == 13 and w == 27:
        return 0 if y <= 1 else (2 if y == 2 else 1)         # Zeros(2,1)
    if n == 14 and w == 28:
        return 1 if y <= 0 else (2 if y == 1 else 0)         # Ones(1,0)
    if n == 14 and w == 29:
        return 0                                              # C(0) = Ones(-2,0)
    if n == 15 and w == 29:
        return 2 * (R % 2) if R < B else c                    # SAT(B(15)) = SAT(30)
    # (A) SAT region
    if w <= 0 or w in (2, 3, 4, 6, 7, 8, 10, 11, 12, 14, 15, 16, 18, 19, 20,
                       22, 23, 24, 26, 27, 28):
        return 2 * (R % 2) if R < B else c
    # (B) special w = 1 mod 4
    if w in (1, 5, 9, 13, 17, 21, 25, 29):
        if n % 2 == 1:
            return 1
        k = n + 14 - 4 * ((w - 1) // 4)     # n+14, n+10, ..., n-14
        if y <= k - 1:
            return 1
        if y == k:
            return 2
        return 0                            # degenerate k<0 -> constant 0
    # (E) n odd: Zeros type on even w
    if n % 2 == 1:
        if w >= 30 and w % 2 == 0:
            if w <= n + 13:
                if y <= n - 15:
                    return 0
                if y == n - 14:
                    return 2
                return 1
            for s in range(7):               # w = n+15 .. n+27 step 2
                if w == n + 15 + 2 * s:
                    k = n - 16 - 2 * s
                    if y <= k - 1:
                        return 0
                    if y == k:
                        return 2
                    return 1
        return 1                            # otherwise = c
    # (F) n even: Ones type on odd w
    else:
        if w >= 31 and w % 2 == 1:
            if w <= n + 13:
                if y <= n - 15:
                    return 1
                if y == n - 14:
                    return 2
                return 0
            for s in range(7):               # w = n+15 .. n+27 step 2
                if w == n + 15 + 2 * s:
                    k = n - 16 - 2 * s
                    if y <= k - 1:
                        return 1
                    if y == k:
                        return 2
                    return 0
        return 0                            # otherwise = c


def U_path(w, n, y):
    """U_pred with decision-path trace. Returns (value, path)."""
    R = y + w
    if R < 0:
        return None, ("R<0",)
    c = n % 2
    B = n + 14 + c
    exc = {(1, 3): "Z14", (1, 7): "Z12", (1, 11): "Z10", (1, 15): "Z8",
           (1, 19): "Z6", (1, 23): "Z4", (1, 27): "Z2",
           (2, 4): "O13", (2, 6): "C0", (2, 8): "O11", (2, 10): "C0",
           (2, 12): "O9", (2, 14): "C0", (2, 16): "O7", (2, 17): "C0",
           (2, 20): "O5", (2, 24): "O3", (2, 28): "O1",
           (3, 5): "SATB", (3, 7): "C1", (3, 9): "Z10", (3, 11): "C1",
           (3, 13): "Z8", (3, 15): "C1", (3, 17): "Z6", (3, 21): "Z4",
           (3, 25): "Z2", (3, 29): "Z0",
           (4, 10): "O9", (4, 12): "C0", (4, 14): "O7", (4, 16): "C0",
           (4, 18): "O5", (4, 22): "O3", (4, 26): "O1",
           (5, 11): "Z10", (5, 15): "Z8", (5, 19): "Z6", (5, 23): "Z4",
           (5, 27): "Z2",
           (6, 12): "O9", (6, 14): "C0", (6, 16): "O7", (6, 18): "C0",
           (6, 20): "O5", (6, 21): "C0", (6, 24): "O3", (6, 28): "O1",
           (7, 13): "SATB", (7, 15): "C1", (7, 17): "Z6", (7, 19): "C1",
           (7, 21): "Z4", (7, 25): "Z2", (7, 29): "Z0",
           (8, 18): "O5", (8, 20): "C0", (8, 22): "O3", (8, 26): "O1",
           (9, 19): "Z6", (9, 23): "Z4", (9, 27): "Z2",
           (10, 20): "O5", (10, 22): "C0", (10, 24): "O3", (10, 25): "C0",
           (10, 28): "O1",
           (11, 21): "SATB", (11, 23): "C1", (11, 25): "Z2", (11, 29): "Z0",
           (12, 26): "O1", (13, 27): "Z2",
           (14, 28): "O1", (14, 29): "C0", (15, 29): "SATB"}
    if (n, w) in exc:
        return U_pred(w, n, y), ("X", exc[(n, w)])
    if w <= 0 or w in (2, 3, 4, 6, 7, 8, 10, 11, 12, 14, 15, 16, 18, 19, 20,
                       22, 23, 24, 26, 27, 28):
        if R < B:
            return 2 * (R % 2), ("A", "ramp")
        return c, ("A", "tail")
    if w in (1, 5, 9, 13, 17, 21, 25, 29):
        if n % 2 == 1:
            return 1, ("B", "odd")
        k = n + 14 - 4 * ((w - 1) // 4)
        if y <= k - 1:
            return 1, ("B", "even", "y<k")
        if y == k:
            return 2, ("B", "even", "y=k")
        return 0, ("B", "even", "y>k")
    if n % 2 == 1:
        if w >= 30 and w % 2 == 0:
            if w <= n + 13:
                if y <= n - 15:
                    return 0, ("E", "Z14", "y<=n-15")
                if y == n - 14:
                    return 2, ("E", "Z14", "y=n-14")
                return 1, ("E", "Z14", "y>=n-13")
            for s in range(7):
                if w == n + 15 + 2 * s:
                    k = n - 16 - 2 * s
                    if y <= k - 1:
                        return 0, ("E", "Z%d" % (16 + 2 * s), "y<=k-1")
                    if y == k:
                        return 2, ("E", "Z%d" % (16 + 2 * s), "y=k")
                    return 1, ("E", "Z%d" % (16 + 2 * s), "y>=k+1")
        return 1, ("E", "else",)
    else:
        if w >= 31 and w % 2 == 1:
            if w <= n + 13:
                if y <= n - 15:
                    return 1, ("F", "O14", "y<=n-15")
                if y == n - 14:
                    return 2, ("F", "O14", "y=n-14")
                return 0, ("F", "O14", "y>=n-13")
            for s in range(7):
                if w == n + 15 + 2 * s:
                    k = n - 16 - 2 * s
                    if y <= k - 1:
                        return 1, ("F", "O%d" % (16 + 2 * s), "y<=k-1")
                    if y == k:
                        return 2, ("F", "O%d" % (16 + 2 * s), "y=k")
                    return 0, ("F", "O%d" % (16 + 2 * s), "y>=k+1")
        return 0, ("F", "else",)
