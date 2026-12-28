#!/usr/bin/env python3
"""verify_b8.py - fail-closed verifier for Theorem B8 (band-8, z = R-8).

Engine: engine.py (pin 952fcdae) + law_b6.py (pin 00a7a461, Theorem B6)
        + law_b7.py (pin 320d12ed, Theorem B7).
Checks (all must report bad=0 / OK for PASS):
  V1   B8 census         s<=SMAX, all in-domain R (edges R<=7 included)
  V2   edge cells        R=1..7 explicit (in-domain guard R<=s),
                        X-independence of R=1..5
  V3a  independent law   separate transcription of PROOF-B8 (own B5/B4 kind
                        tables + own t6 + own t7 + own B6@5/@6, B7@5/@6 edge
                        formulas + own B8 conditions), agreement with law_b8
                        over ALL compositions s<=20, plus c0/c1 exclusivity
  V3b  profile census    complete 25200-profile enumeration: U1-U3
                        violations, c0/c1 exclusivity, cap-stretch
                        (features(X) == features(rep(pi8(X))) s<=20),
                        R=7 no-3, representative engine agreement
  TAMPER               12 perturbations; every one must produce bad>0.
                        (Note: given U2, c1's third condition (r1==0 or
                        b!=1) is redundant - when b==1 and r1>=1, c1's
                        (a0 or b==0) reduces to a0, and a0 with b==1 is
                        excluded by U2. A c1-drop-b!=1 tamper is therefore a
                        no-op; t4 uses b==0 -> b==2 instead. Similarly a
                        c1-drop-not-a1 tamper is a no-op given U1/U3.)
"""
import sys, hashlib, types
sys.path.insert(0, '.')
from engine import H, partitions
from law_b8 import law_b8, b7type
from law_b6 import b6type, achildren, law_b6
from law_b7 import b5kind, law_b7

SMAX = 16
U20 = 20
FAIL = []

# ---------------- independent transcription (PROOF-B8.md sections 1-4) ----------------
def i_b5kind(Y):
    ones = Y.count(1)
    if ones == len(Y): return "V1"      # C1
    if ones == 0:
        if min(Y) >= 3: return "V1"    # C2
        if max(Y) == 2: return "V0"     # C3
        return "V2"                     # C4
    if ones == 1:
        if 2 not in Y: return "V0"      # C5
        if Y == (2, 2, 1): return "V0"  # C6
        return "V2"                     # C7
    body = Y[:len(Y) - ones]
    if body == (2, 2): return "V2"      # C8
    if body == (3,): return "V2"       # C9
    return "V1"                          # C10 (2,1^r) / C11
def i_b4kind(B):
    if not B: return "NONE"
    ones = B.count(1)
    if ones == 0: return "E" if 2 not in B else "X"
    if ones == len(B): return "A"
    if ones == 1: return "M1"
    if all(t in (1, 2) for t in B) and B.count(2) == 1: return "M2"
    return "M3"
def i_children(X):
    out = []
    for x in set(X):
        if x >= 2:
            lst = list(X)
            lst[X.index(x)] = x - 1
            out.append(tuple(sorted(lst, reverse=True)))
    return out
def i_t6(Y):
    """Independent B6 type (PROOF-B6.md 4) - 0, 1 or 2."""
    A = i_children(Y)
    r1 = Y.count(1)
    kinds = [i_b5kind(Z) for Z in A]
    aV1 = all(k == "V1" for k in kinds)
    aV0 = any(k == "V0" for k in kinds)
    aNotV1 = any(k != "V1" for k in kinds)
    bW1 = bE = False
    if r1 >= 1:
        lst = list(Y); lst.remove(1)
        bk = i_b4kind(tuple(lst))
        bW1 = bk in ("M1", "M2"); bE = bk == "E"
    if aV1 and (r1 == 0 or bW1): return 0
    if aNotV1 and (r1 == 0 or not bW1) and (aV0 or (r1 >= 1 and bE)): return 1
    return 2
def i_t7(X):
    """Independent B7 type (PROOF-B7.md 4) - 0, 1 or 2."""
    T = set(i_t6(Y) for Y in i_children(X))
    r1 = X.count(1)
    if r1 >= 1:
        lst = list(X); lst.remove(1)
        bk = i_b5kind(tuple(lst))
        bV1 = bk == "V1"; bV0 = bk == "V0"
    else:
        bV1 = False; bV0 = False
    if T <= {1} and (r1 == 0 or bV1): return 0
    if 1 not in T and (r1 == 0 or not bV1): return 1
    if 2 in T and 0 not in T and (r1 == 0 or not bV0) and (1 in T or (r1 >= 1 and bV1)): return 2
    raise AssertionError("i_t7 fall-through")
def i_b6_at5(Y):
    """Independent B6 @ R'=5 mex formula."""
    o = set()
    for Z in i_children(Y):
        o.add(1 if Z.count(1) == len(Z) else 0)
    if Y.count(1) >= 1:
        lst = list(Y); lst.remove(1)
        o.add(1 if i_b4kind(tuple(lst)) in ("M1", "M2") else 0)
    g = 0
    while g in o: g += 1
    return g
def i_b6_at6(Y):
    """Independent B6 @ R'=6: value = t6 if t6 in {0,1} else 2*(6%2)=0."""
    t = i_t6(Y)
    return t if t != 2 else 0
def i_b7_at5(Y):
    """Independent B7 @ R'=5: 0 iff all-ones else 1."""
    return 0 if Y.count(1) == len(Y) else 1
def i_b7_at6(Y):
    """Independent B7 @ R'=6 mex formula (PROOF-B7.md 3)."""
    opts = set(i_b6_at5(Z) for Z in i_children(Y))
    if Y.count(1) >= 1:
        lst = list(Y); lst.remove(1)
        opts.add({"V1": 1, "V0": 0, "V2": 2}[i_b5kind(tuple(lst))])
    g = 0
    while g in opts: g += 1
    return g
def i_conds(X):
    """B8 conditions (c0, c1) - independent transcription (c2 = else)."""
    T7 = set(i_t7(Y) for Y in i_children(X))
    r1 = X.count(1)
    a0 = 0 in T7; a1 = 1 in T7; a2 = 2 in T7
    if r1 >= 1:
        lst = list(X); lst.remove(1)
        b = i_t6(tuple(lst))
    else:
        b = None
    c0 = (not a0) and (not a2) and (r1 == 0 or b == 1)
    c1 = (not a1) and (a0 or (r1 >= 1 and b == 0)) and (r1 == 0 or b != 1)
    return c0, c1
def i_law_b8(R, X):
    X = tuple(sorted(X, reverse=True))
    if R == 1: return 1
    if R == 2: return 0
    if R == 3: return 1
    if R == 4: return 0
    if R == 5: return 1
    r1 = X.count(1)
    if R == 6:
        opts = set(i_b7_at5(Y) for Y in i_children(X))
        if r1 >= 1:
            lst = list(X); lst.remove(1)
            opts.add(i_b6_at5(tuple(lst)))
        g = 0
        while g in opts: g += 1
        return g
    if R == 7:
        opts = set(i_b7_at6(Y) for Y in i_children(X))
        if r1 >= 1:
            lst = list(X); lst.remove(1)
            opts.add(i_b6_at6(tuple(lst)))
        g = 0
        while g in opts: g += 1
        return g
    c0, c1 = i_conds(X)
    if c0: return 0
    if c1: return 1
    return 2 * (R % 2)

# ---------------- V1: census ----------------
def census(smax, label):
    bad = 0; total = 0; first = []
    for s in range(1, smax + 1):
        for X in partitions(s):
            for R in range(1, s + 1):
                total += 1
                lv = law_b8(R, X)
                v = H(R, X, R - 8)
                if v != lv:
                    bad += 1
                    if len(first) < 5: first.append(f"    s={s} X={X} R={R} z={R-8} engine={v} law={lv}")
    status = "PASS" if bad == 0 else "FAIL"
    print(f"[{label}] band-8 census s<={smax}: {total} cells, bad={bad} -> {status}")
    for f in first: print(f)
    if status == "FAIL": FAIL.append(label)
    return total

# ---------------- V2: explicit edge cells ----------------
def edge_cells():
    bad = 0; total = 0
    for s in range(1, SMAX + 1):
        for X in partitions(s):
            for R in (1, 2, 3, 4, 5, 6, 7):
                if R > s: continue
                total += 1
                if H(R, X, R - 8) != law_b8(R, X):
                    bad += 1
                    print(f"    edge s={s} X={X} R={R} eng={H(R, X, R - 8)} law={law_b8(R, X)}")
    indep_bad = 0
    for s in range(2, SMAX + 1):
        for R, want in ((1, {1}), (2, {0}), (3, {1}), (4, {0}), (5, {1})):
            if R > s: continue
            vals = {H(R, X, R - 8) for X in partitions(s)}
            if vals != want: indep_bad += 1
    status = "PASS" if (bad == 0 and indep_bad == 0) else "FAIL"
    print(f"[V2] edge cells R<=7 (in-domain) s<={SMAX}: {total} cells bad={bad}; X-independence rows bad={indep_bad} -> {status}")
    if status == "FAIL": FAIL.append("V2")

# ---------------- V3a: independent law over all compositions ----------------
def independent_law(smax):
    disagree = 0; both = 0; total = 0; first = []
    for s in range(1, smax + 1):
        for X in partitions(s):
            total += 1
            c0, c1 = i_conds(X)
            if c0 and c1:
                both += 1
                if len(first) < 5: first.append(f"    BOTH s={s} X={X}")
            for R in range(1, s + 1):
                if i_law_b8(R, X) != law_b8(R, X):
                    disagree += 1
                    if len(first) < 5: first.append(f"    DISAGREE s={s} X={X} R={R}")
                    break
    status = "PASS" if disagree == 0 and both == 0 else "FAIL"
    print(f"[V3a] independent law s<={smax}: {total} compositions, c0c1-both={both}, law-vs-independent disagree={disagree} -> {status}")
    for f in first: print(f)
    if status == "FAIL": FAIL.append("V3a")

# ---------------- V3b: 25200-profile complete enumeration ----------------
def feats(X):
    T7 = tuple(sorted(set(b7type(Y) for Y in achildren(X))))
    r1 = sum(1 for x in X if x == 1)
    if r1 >= 1:
        lst = list(X); lst.remove(1)
        b = b6type(tuple(lst))
    else:
        b = -1
    return (T7, b, r1 >= 1)
def rep_of(X):
    from collections import Counter
    cnt = Counter(X)
    parts = [1]*min(cnt.get(1, 0), 5) + [2]*min(cnt.get(2, 0), 6) + \
            [3]*min(cnt.get(3, 0), 4) + [4]*min(cnt.get(4, 0), 4) + \
            [5]*min(cnt.get(5, 0), 3) + [6]*min(cnt.get(6, 0), 2) + \
            ([7] if any(x >= 7 for x in X) else [])
    return tuple(sorted(parts, reverse=True))
def profile_census():
    real = 0; uBad = {"U1": 0, "U2": 0, "U3": 0, "EX": 0, "R7": 0}
    engBad = 0; engCells = 0
    first = []
    for a in range(6):
        for b2 in range(7):
            for c in range(5):
                for d in range(5):
                    for e in range(4):
                        for f in range(3):
                            for g in (0, 1):
                                parts = [1]*a + [2]*b2 + [3]*c + [4]*d + [5]*e + [6]*f + ([7] if g else [])
                                if not parts: continue
                                X = tuple(sorted(parts, reverse=True))
                                real += 1
                                r1 = a
                                T7 = set(b7type(Y) for Y in achildren(X))
                                if r1 >= 1:
                                    lst = list(X); lst.remove(1)
                                    bt = b6type(tuple(lst))
                                else:
                                    bt = -1
                                if 0 in T7 and 1 in T7: uBad["U1"] += 1; first.append(f"    U1 {X}")
                                if 0 in T7 and r1 >= 1 and bt == 1: uBad["U2"] += 1; first.append(f"    U2 {X}")
                                if 1 in T7 and r1 >= 1 and bt == 0: uBad["U3"] += 1; first.append(f"    U3 {X}")
                                a0 = 0 in T7; a1 = 1 in T7; a2 = 2 in T7
                                c0 = (not a0) and (not a2) and (r1 == 0 or bt == 1)
                                c1 = (not a1) and (a0 or (r1 >= 1 and bt == 0)) and (r1 == 0 or bt != 1)
                                if c0 and c1: uBad["EX"] += 1; first.append(f"    EX {X}")
                                # R=7 no-3 (edge value-set bound)
                                opts7 = set(law_b7(6, Y) for Y in achildren(X))
                                if r1 >= 1:
                                    lst = list(X); lst.remove(1)
                                    opts7.add(law_b6(6, tuple(lst)))
                                if 0 in opts7 and 1 in opts7 and 2 in opts7:
                                    uBad["R7"] += 1; first.append(f"    R7 {X}")
                                s = sum(X)
                                if s <= 26:
                                    for R in range(8, min(s, 14) + 1):
                                        engCells += 1
                                        if H(R, X, R - 8) != law_b8(R, X):
                                            engBad += 1
                                            if len(first) < 8: first.append(f"    ENG {X} R={R}")
                                    H.cache_clear()   # bound memo across 25k reps
    # cap-stretch: features(X) == features(rep(pi8(X))) for all compositions s<=20
    stretch_bad = 0; stretch_tot = 0
    for s in range(1, U20 + 1):
        for X in partitions(s):
            stretch_tot += 1
            if feats(X) != feats(rep_of(X)):
                stretch_bad += 1
                if stretch_bad <= 5: first.append(f"    STRETCH s={s} X={X}")
    status = "PASS" if all(v == 0 for v in uBad.values()) and engBad == 0 and stretch_bad == 0 else "FAIL"
    print(f"[V3b] profile census: {real} realizable profiles, U/EX/R7-violations={uBad}, engine cells={engCells} bad={engBad}, cap-stretch s<={U20}: {stretch_tot} comps bad={stretch_bad} -> {status}")
    for f in first[:8]: print(f)
    if status == "FAIL": FAIL.append("V3b")

# ---------------- TAMPER ----------------
def tampered_law(which):
    def tlaw(R, X):
        if R == 1: return 1
        if R == 2: return 0
        if R == 3: return 0 if which == "t8" else 1
        if R == 4: return 0
        if R == 5: return 0 if which == "t5" else 1
        r1 = sum(1 for x in X if x == 1)
        if R == 6:
            opts = set(law_b7(5, Y) for Y in achildren(X))
            if r1 >= 1:
                lst = list(X); lst.remove(1)
                opts.add(0 if which == "t6" else law_b6(5, tuple(lst)))
            g = 0
            while g in opts: g += 1
            return g
        if R == 7:
            opts = set(law_b7(6, Y) for Y in achildren(X))
            if r1 >= 1:
                lst = list(X); lst.remove(1)
                opts.add(0 if which == "t7" else law_b6(6, tuple(lst)))
            g = 0
            while g in opts: g += 1
            return g
        T7 = set(b7type(Y) for Y in achildren(X))
        if which == "t10":
            T7 = set(1 if t == 0 else t for t in T7)
        a0 = 0 in T7; a1 = 1 in T7; a2 = 2 in T7
        if r1 >= 1:
            lst = list(X); lst.remove(1)
            b = b6type(tuple(lst))
        else:
            b = None
        c0 = (not a0) and (not a2) and (r1 == 0 or b == 1)
        if which == "t1": c0 = (not a0) and (not a2)              # drop B condition
        if which == "t2": c0 = (not a0) and (not a2) and (r1 == 0 or b == 2)  # b=1 -> b=2
        if which == "t9b": c0 = (not a2) and (r1 == 0 or b == 1)  # drop not-a0
        c1 = (not a1) and (a0 or (r1 >= 1 and b == 0)) and (r1 == 0 or b != 1)
        if which == "t3": c1 = (not a1) and (r1 == 0 or b != 1)   # drop (a0 or b=0)
        if which == "t4": c1 = (not a1) and (a0 or (r1 >= 1 and b == 2)) and (r1 == 0 or b != 1)  # b=0 -> b=2
        if c0: return 0
        if c1: return 1
        return 2 if which == "t9" else 2 * (R % 2)
    return tlaw

def tamper():
    def count_bad(law, smax=12, eng=None):
        eng = eng or H
        bad = 0
        for s in range(1, smax + 1):
            for X in partitions(s):
                for R in range(1, s + 1):
                    try:
                        lv = law(R, X)
                    except Exception:
                        lv = -999
                    if eng(R, X, R - 8) != lv: bad += 1
        return bad
    names = [("t1 c0-drop-B", "t1"), ("t2 c0-b1-as-b2", "t2"),
             ("t3 c1-drop-a0orb0", "t3"), ("t4 c1-b0-as-b2", "t4"),
             ("t5 R5=0", "t5"), ("t6 R6-Bval=0", "t6"), ("t7 R7-Bval=0", "t7"),
             ("t8 R3-edge=0", "t8"), ("t9 2-instead-of-2p", "t9"),
             ("t9b c0-drop-not-a0", "t9b"), ("t10 t7-0-as-1", "t10")]
    for label, which in names:
        b = count_bad(tampered_law(which))
        det = "DETECTED" if b > 0 else "MISSED"
        print(f"[TAMPER] {label}: bad={b} -> {det}")
        if b == 0: FAIL.append(f"TAMPER {label}")
    src = open("engine.py").read().replace("opts.add(1 ^ H(R - 1, X, z - 1))",
                                           "opts.add(H(R - 1, X, z - 1))")
    mod = types.ModuleType("engine_t11"); exec(compile(src, "engine_t11", "exec"), mod.__dict__)
    b = count_bad(law_b8, eng=mod.H)
    det = "DETECTED" if b > 0 else "MISSED"
    print(f"[TAMPER] t11 engine-C-noXOR: bad={b} -> {det}")
    if b == 0: FAIL.append("TAMPER t11")

def main():
    eng_sha = hashlib.sha256(open("engine.py", "rb").read()).hexdigest()
    b6_sha = hashlib.sha256(open("law_b6.py", "rb").read()).hexdigest()
    b7_sha = hashlib.sha256(open("law_b7.py", "rb").read()).hexdigest()
    print(f"engine.py sha256 = {eng_sha}")
    print(f"law_b6.py sha256 = {b6_sha}")
    print(f"law_b7.py sha256 = {b7_sha}")
    assert eng_sha == "952fcdae9f1969326d0be261e4ceb8dfef21f2ae578ef74257ab838dc89f8248", "engine pin mismatch"
    assert b6_sha == "00a7a46112611be8fc6eb8e094baeedf72243825ffeaf5629483f851f256c6b5", "law_b6 pin mismatch"
    assert b7_sha == "320d12ed7a74838727ac2eeca6e5c6afaecde155ce5022548a202d6cda26d1de", "law_b7 pin mismatch"
    print("[PIN] engine.py = 952fcdae..., law_b6.py = 00a7a461..., law_b7.py = 320d12ed... OK (band6/band7 kit blobs)")
    t1c = census(SMAX, "V1")
    edge_cells()
    independent_law(U20)
    profile_census()
    tamper()
    print()
    if FAIL:
        print(f"RESULT: FAIL ({FAIL})")
        sys.exit(1)
    print(f"RESULT: ALL PASS (V1 {t1c} census cells, V2 edges, V3a independent law s<={U20}, V3b 25200-profile enumeration + cap-stretch + R7-no3, TAMPER 12/12)")

if __name__ == "__main__":
    main()
