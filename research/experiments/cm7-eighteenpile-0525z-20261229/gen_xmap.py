#!/usr/bin/env python3
"""gen_xmap.py - generate the j=16 law exception table (eighteen-pile family
(n,1^17)) from the K3749 unified law + generic clauses, compare with the
engine-found exception set, and engine-assert every exception row value.

Law at j=16 (j even):
  FAM:   w ≡ n (mod 4), 2n+1 <= w <= min(2j+3=35, s(n,j)),
         s = 2j+4+[n odd]-2[n≡0,3(4)] = 36+[n odd]-2[n≡0,3(4)],
         k = (s-w)/2 >= 0, Zeros(k,1) if n even else Ones(k,0)
  CROW:  w ≡ n+2 (mod 4), w >= 2n, value C([n even]); exception iff the
         generic value differs (empirically: generic_differs over y 0..59)
  SATB:  n≡3(4), w=2n-1 < B(n)=n+17+[n even] -> SAT(B(n))
  STEP0: none at j even (predicted; asserted empty)
"""
from engine import H
from find_xexc import generic_val, zrow, orow, NHI, WLO, WHI, YHI

J = 16


def fam_k(n, w):
    odd = n % 2
    ind = 1 if n % 4 in (0, 3) else 0
    s = 2 * J + 4 + odd - 2 * ind
    if (s - w) % 2 != 0:
        return None
    k = (s - w) // 2
    return k if k >= 0 else None


def law_exceptions():
    exc = {}
    # FAM (j even: residue n mod 4, lower bound 2n+1)
    for n in range(1, J + 2):
        if 2 * n + 1 > 2 * J + 3:
            break
        for w in range(2 * n + 1, 2 * J + 4):
            if w % 4 != n % 4:
                continue
            k = fam_k(n, w)
            if k is not None:
                exc[(n, w)] = ("FAM", k)
    # SATB
    for n in range(3, J + 2, 4):
        B = n + J + 1 + (1 - n % 2)
        w = 2 * n - 1
        if w < B:
            exc[(n, w)] = ("SATB", B)
    # STEP0: none at j even (the k=0 special rows n≡3(4), w=n+18 sit in the
    # CROW residue n+2(4) and are counted as CROW special visible rows)
    return exc


def generic_differs(n, w, c):
    """True if C(c) differs from the generic value at some y in 0..59."""
    for y in range(0, 60):
        R = y + w
        if R < 0:
            continue
        if generic_val(w, n, y) != c:
            return True
    return False


def main():
    exc = law_exceptions()
    counts = {"FAM": 0, "SATB": 0, "STEP0": 0}
    for (n, w), (typ, _) in exc.items():
        counts[typ] = counts.get(typ, 0) + 1
    # CROW (j even: residue n+2 mod 4, lower bound 2n, c=[n even])
    crow = 0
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
                crow += 1
    counts["CROW"] = crow
    print("law exception counts:", counts, "total:", len(exc))
    assert counts["STEP0"] == 0, "STEP0 must be empty at j even"

    # ---- found set (engine vs generic, same window as find_xexc) ----
    found = set()
    for n in range(1, NHI + 1):
        for w in range(WLO, WHI + 1):
            for y in range(0, YHI + 1):
                R = y + w
                if R < 0:
                    continue
                if H(R, (n,) + (1,) * 17, y) != generic_val(w, n, y):
                    found.add((n, w))
                    break
        H.cache_clear()
    print("found exception rows:", len(found))
    law_set = set(exc.keys())
    if found != law_set:
        print("MISSING FROM LAW:", sorted(found - law_set))
        print("LAW BUT NOT FOUND:", sorted(law_set - found))
        raise SystemExit("SET MISMATCH")
    print("law set == found set: EXACT")

    # ---- engine-assert every exception row value (y 0..59, cell level) ----
    bad = 0
    for (n, w), (typ, param) in sorted(exc.items()):
        c = 1 - n % 2
        B = n + J + 1 + c
        for y in range(0, 60):
            R = y + w
            if R < 0:
                continue
            exp = H(R, (n,) + (1,) * 17, y)
            if typ == "FAM":
                k = param
                pv = zrow(k, y) if n % 2 == 0 else orow(k, y)
            elif typ == "CROW":
                pv = c
            elif typ == "SATB":
                pv = 2 * (R % 2) if R < B else c
            else:
                pv = 0
            if exp != pv:
                bad += 1
                if bad <= 10:
                    print("BAD", typ, n, w, y, exp, pv)
        H.cache_clear()
    print("engine-assert of all exception rows: BAD =", bad)
    # print the table
    for (n, w), (typ, param) in sorted(exc.items()):
        print(f"({n},{w}):{typ}" + (f" k={param}" if typ == "FAM" else ""))


if __name__ == "__main__":
    main()
