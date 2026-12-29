#!/usr/bin/env python3
"""emit_xmap.py - generate Xmap.py (eighteen-pile family closed form, j=16)
from the K3749 unified law + generic clauses. All exception values are
generated mechanically from the law formulas and engine-asserted (no hand
transcription). Law at j=16 (j even):
  FAM:   w ≡ n (mod 4), 2n+1 <= w <= min(35, s), s = 36+[n odd]-2[n≡0,3(4)],
         k = (s-w)/2, Zeros(k,1) if n even else Ones(k,0)
  CROW:  w ≡ n+2 (mod 4), w >= 2n, C([n even]); visible iff generic differs
  SATB:  n≡3(4), w=2n-1 < B(n)=n+17+[n even] -> SAT(B(n))
  STEP0: none at j even (k=0 special rows n≡3(4), w=n+18 are CROW rows)
"""
from engine import H
from find_xexc import generic_val, zrow, orow

J = 16


def fam_k(n, w):
    odd = n % 2
    ind = 1 if n % 4 in (0, 3) else 0
    s = 2 * J + 4 + odd - 2 * ind
    if (s - w) % 2 != 0:
        return None
    k = (s - w) // 2
    return k if k >= 0 else None


def generic_differs(n, w, c):
    for y in range(0, 60):
        R = y + w
        if R < 0:
            continue
        if generic_val(w, n, y) != c:
            return True
    return False


def law_table():
    exc = {}
    for n in range(1, J + 2):
        if 2 * n + 1 > 2 * J + 3:
            break
        for w in range(2 * n + 1, 2 * J + 4):
            if w % 4 != n % 4:
                continue
            k = fam_k(n, w)
            if k is not None:
                exc[(n, w)] = ("FAM", k)
    for n in range(3, J + 2, 4):
        B = n + J + 1 + (1 - n % 2)
        w = 2 * n - 1
        if w < B:
            exc[(n, w)] = ("SATB", B)
    for n in range(1, J + 8):
        c = 1 - n % 2
        lo = 2 * n
        if lo > 4 * J + 8:
            break
        for w in range(lo, 4 * J + 9):
            if w % 4 != (n + 2) % 4:
                continue
            if (n, w) in exc:
                continue
            if generic_differs(n, w, c):
                exc[(n, w)] = ("CROW", None)
    return exc


def main():
    exc = law_table()
    counts = {}
    for (n, w), (typ, _) in exc.items():
        counts[typ] = counts.get(typ, 0) + 1
    print("law table:", counts, "total", len(exc))
    assert counts == {"FAM": 72, "CROW": 36, "SATB": 4}, counts

    lines = []
    exc_dict_lines = []
    for (n, w), (typ, param) in sorted(exc.items()):
        c = 1 - n % 2
        B = n + J + 1 + c
        row = [H(y + w, (n,) + (1,) * 17, y) for y in range(0, 60)]
        if typ == "FAM":
            k = param
            if n % 2 == 0:  # Zeros(k,1)
                if k < 0:
                    pred = [1] * 60
                    form = f"return 1{'':<44}# degenerate Z({k})"
                    tag = "C1"
                elif k == 0:
                    pred = [2] + [1] * 59
                    form = "return 2 if y == 0 else 1" + " " * 21 + "# Z(0,1)"
                    tag = "Z0"
                else:
                    pred = [0] * k + [2] + [1] * (59 - k)
                    form = (f"return 0 if y <= {k-1} else (2 if y == {k} else 1)"
                            f"{'':<2}# Z({k},1)")
                    tag = f"Z{k}"
            else:  # Ones(k,0)
                if k < 0:
                    pred = [0] * 60
                    form = f"return 0{'':<44}# degenerate O({k})"
                    tag = "C0"
                elif k == 0:
                    pred = [2] + [0] * 59
                    form = "return 2 if y == 0 else 0" + " " * 21 + "# O(0,0)"
                    tag = "O0"
                else:
                    pred = [1] * k + [2] + [0] * (59 - k)
                    form = (f"return 1 if y <= {k-1} else (2 if y == {k} else 0)"
                            f"{'':<2}# O({k},0)")
                    tag = f"O{k}"
        elif typ == "CROW":
            pred = [c] * 60
            form = f"return {c}{'':<45}# C({c})"
            tag = f"C{c}"
        elif typ == "SATB":
            pred = [(2 * ((y + w) % 2) if y + w < param else c) for y in range(60)]
            form = ("return 2 * (R %% 2) if R < B else c"
                    "                    # SAT(B(%d))" % n)
            tag = "SATB"
        else:
            raise SystemExit("no STEP0 at j even")
        assert row == pred, (n, w, typ, row[:8], pred[:8])
        lines.append("    if n == %d and w == %d:\n        %s\n" % (n, w, form))
        exc_dict_lines.append('    (%d, %d): "%s",' % (n, w, tag))
        H.cache_clear()
    print("all %d exception rows engine-asserted" % len(exc))

    body = (HEADER + "".join(lines) + CLAUSES + "_EXC = {\n"
            + "\n".join(exc_dict_lines) + "\n}\n")
    with open("Xmap.py", "w") as f:
        f.write(body)
    print("written Xmap.py (%d bytes)" % len(body))


HEADER = '''#!/usr/bin/env python3
"""Xmap.py - CONJECTURED COMPLETE CLOSED FORM for the eighteen-pile family
X_w(n,y) = H(y+w, (n,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1), y), diagonal coords
w = R - z (K3755 candidate). j=16 step of the reference-row tower:
(n,1^{j+1}), j=16.

Engine semantics (pin 447f639d) for X = (n,1^17):
  - stone removal from pile n (n>=2): child (n-1,1^17) at (R-1, z) -> X_{w-1}(n-1, y)
  - removal of a 1-pile:             child (n,1^16) at (R-1, z+1) -> W_{w-2}(n, y+1)
    (W = K3752 seventeen-pile closed form, proved)
  - z-hand (y>=1):                   1 ^ X_w(n, y-1)

COMPLETE MAP (observed n<=23, -4<=w<=72, y<=100; to be proved by saturated
finite case verification + strong induction on R):

Let c = 1 - n mod 2 (= [n even] = stable value, j=16 even), B(n) = n + 17 + c,
R = y + w. SAT(B') denotes 2[R odd] if R < B' else c.

EXCEPTIONS (112 small-n breaks, all n<=15; machine-classified from the
K3749 unified law FAM/CROW/SATB/STEP0 - no STEP0 rows at j even, as predicted;
generated by emit_xmap.py, every row engine-asserted):
  FAM 72 rows: w = n (mod 4) [j even], 2n+1 <= w <= 35,
    2k+w = 36+[n odd]-2[n=0,3 mod 4], Zeros(k,1) (n even) / Ones(k,0) (n odd);
  CROW 36 rows: w = n+2 (mod 4) [j even], w >= 2n, constant C([n even])
    (visible-ramp SAT-band rows and non-degenerate special-w rows only,
    including the k=0 special rows n=3 mod 4, w=n+18);
  SATB 4 rows: (3,5),(7,13),(11,21),(15,29): n=3 mod 4, w=2n-1 < B(n) -> SAT(B(n));
  STEP0 0 rows: j even -> the (B) k=0 special rows sit in the CROW residue
    (n+2 = 1 mod 4 for n=3 mod 4) and are CROW C(0) rows, not (B) breaks.

(A) w <= 0 or w in {2,3,4,6,7,8,10,11,12,14,15,16,18,19,20,22,23,24,26,27,28,
    30,31,32,34,35} ["SAT law", band {2,3,4} u ({6..2j+3=35} minus 1 mod 4)]:
      X = SAT(B(n))
(B) w in {1,5,9,13,17,21,25,29,33}  ["special 1 mod 4", w = 1+4i, i=0..8]:
      n even: X = 1                        [C(1)]
      n odd:  X = Ones(n+17-4i, 0)         [k = n+17, n+13, ..., n-15]
(E) n even (n = j mod 2 -> Zeros type, ODD w), w >= 37, w odd:
      odd w, 37 <= w <= n+17: X = 0 (y<=n-19) / 2 (y=n-18) / 1 (y>=n-17)  [Zeros(n-18,1)]
      w = n+19/21/23/25/27/29/31/33: Zeros(n-20/-22/-24/-26/-28/-30/-32/-34, 1)
      otherwise: X = 1  (= c)
(F) n odd (n !≡ j mod 2 -> Ones type, EVEN w), w >= 36, w even:
      even w, 36 <= w <= n+17: X = 1 (y<=n-19) / 2 (y=n-18) / 0 (y>=n-17)  [Ones(n-18,0)]
      w = n+19/21/23/25/27/29/31/33: Ones(n-20/-22/-24/-26/-28/-30/-32/-34, 0)
      otherwise: X = 0  (= c)

Degenerate Ones/Zeros with negative k collapse to the constant tail.
Base R=0: falls in (A) SAT with R=0 < B(n) -> 0 = H(0,X,z).

Meta-conjecture checks at j=16 (tower (n,1^(j+1))):
  B_j(n) = n+j+1+[n=j mod 2] -> n+17+[n even];
  SAT band {2,3,4} u ({6..2j+3} minus 1 mod 4) = {2,..,35} minus 1 mod 4
  (2j+3=35 is 3 mod 4 -> band, j even as per the parity rule);
  special w = 1 mod 4 below 2j+4=36 -> {1,5,9,13,17,21,25,29,33} (9 elements,
  same set as j=15 - the third j in a row where the special set is unchanged);
  staircase typing n≡j(2) -> Zeros(k,1), n!≡j(2) -> Ones(k,0) CONFIRMED;
  staircase rows sit at w !≡ n (mod 2);
  plateau k = n-2*ceil((j+1)/2) = n-18, from w = 2j+5 = 37 (odd; n even)
  up to n+2*floor(j/2)+1 = n+17;
  steps floor((j+1)/2) = 8 (n-20..n-34 at w = n+19..n+33);
  stabilization w >= n+2j+2 = n+34; stable value [n = j mod 2] = [n even].
  Exception count X:112 - exactly the K3749 law prediction
  (72 FAM + 36 CROW + 4 SATB + 0 STEP0) AND exactly the K3754 quasipolynomial
  count(16) = 16*(3*16+8)/8 = 112: the closed-form prediction is confirmed
  at its first untested point.

Engine pin 447f639d (git blob 447f639ded0c0a9e3857518bf643b5657862094d).
Finite verification windows only; no 11x11 claim; verdicts untouched.
"""


def X_pred(w, n, y):
    """Eighteen-pile closed form: H(y+w, (n,)+ (1,)*17, y). None if R<0."""
    R = y + w
    if R < 0:
        return None
    c = 1 - n % 2             # [n even] = stable value / SAT tail (j=16)
    B = n + 17 + c
    # ---- exceptions (machine-generated from the K3749 unified law) ----
'''

CLAUSES = '''    # (A) SAT region
    if w <= 0 or w in (2, 3, 4, 6, 7, 8, 10, 11, 12, 14, 15, 16, 18, 19, 20,
                      22, 23, 24, 26, 27, 28, 30, 31, 32, 34, 35):
        return 2 * (R % 2) if R < B else c
    # (B) special w = 1 mod 4
    if w in (1, 5, 9, 13, 17, 21, 25, 29, 33):
        if n % 2 == 0:
            return 1
        k = n + 17 - 4 * ((w - 1) // 4)     # n+17, n+13, ..., n-15
        if k < 0:
            return 0
        if y <= k - 1:
            return 1
        if y == k:
            return 2
        return 0
    # (E) n even: Zeros type on odd w
    if n % 2 == 0:
        if w >= 37 and w % 2 == 1:
            if w <= n + 17:
                if y <= n - 19:
                    return 0
                if y == n - 18:
                    return 2
                return 1
            for s in range(8):               # w = n+19 .. n+33 step 2
                if w == n + 19 + 2 * s:
                    k = n - 20 - 2 * s
                    if k < 0:
                        return 1
                    if y <= k - 1:
                        return 0
                    if y == k:
                        return 2
                    return 1
        return 1                            # otherwise = c
    # (F) n odd: Ones type on even w
    else:
        if w >= 36 and w % 2 == 0:
            if w <= n + 17:
                if y <= n - 19:
                    return 1
                if y == n - 18:
                    return 2
                return 0
            for s in range(8):               # w = n+19 .. n+33 step 2
                if w == n + 19 + 2 * s:
                    k = n - 20 - 2 * s
                    if k < 0:
                        return 0
                    if y <= k - 1:
                        return 1
                    if y == k:
                        return 2
                    return 0
        return 0                            # otherwise = c


def X_path(w, n, y):
    """X_pred with decision-path trace. Returns (value, path)."""
    R = y + w
    if R < 0:
        return None, ("R<0",)
    c = 1 - n % 2
    B = n + 17 + c
    pv = X_pred(w, n, y)
    if w <= 0 or w in (2, 3, 4, 6, 7, 8, 10, 11, 12, 14, 15, 16, 18, 19, 20,
                       22, 23, 24, 26, 27, 28, 30, 31, 32, 34, 35):
        if (n, w) in _EXC:
            return pv, ("X", _EXC[(n, w)])
        return pv, ("A", "ramp" if R < B else "tail")
    if w in (1, 5, 9, 13, 17, 21, 25, 29, 33):
        if (n, w) in _EXC:
            return pv, ("X", _EXC[(n, w)])
        if n % 2 == 0:
            return pv, ("B", "even")
        return pv, ("B", "odd")
    if n % 2 == 0:
        if w >= 37 and w % 2 == 1:
            if w <= n + 17:
                return pv, ("E", "Z18", "plateau")
            for s in range(8):
                if w == n + 19 + 2 * s:
                    return pv, ("E", "Z%d" % (20 + 2 * s), "stair")
        return pv, ("E", "else",)
    else:
        if w >= 36 and w % 2 == 0:
            if w <= n + 17:
                return pv, ("F", "O18", "plateau")
            for s in range(8):
                if w == n + 19 + 2 * s:
                    return pv, ("F", "O%d" % (20 + 2 * s), "stair")
        return pv, ("F", "else",)


'''

if __name__ == "__main__":
    main()
