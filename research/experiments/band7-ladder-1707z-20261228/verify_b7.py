#!/usr/bin/env python3
"""verify_b7.py - fail-closed verifier for Theorem B7 (band-7, z = R-7).

Engine: engine.py (pin 952fcdae) + law_b6.py (pin 00a7a461, Theorem B6).
Checks (all must report bad=0 / OK for PASS):
  V1   B7 census         s<=SMAX, all in-domain R (edges R<=6 included),
                        fall-through detection
  V2   edge cells        R=1..6 explicit (in-domain guard R<=s)
  V3a  independent law   separate transcription of PROOF-B7 (own B5/B4 class
                        tables + own B6 type conditions + own B7 conditions),
                        agreement with law_b7 over ALL compositions s<=20,
                        plus exactly-one-type check
  V3b  profile census    complete 2880-profile enumeration: S1-S4 violations,
                        exactly-one condition, representative engine agreement
  TAMPER               11 perturbations; every one must produce bad>0.
                        (Note: in the ORDERED implementation c0 -> c1 -> else-2p,
                        all four c2 conditions are provably redundant given
                        S1-S4 - when c2 is reached, each holds automatically -
                        so c2-side tampers are no-ops; the unordered statement
                        is guarded by V3a/V3b instead. c1-drop-1notT is used
                        as t3.)
"""
import sys, hashlib, types
sys.path.insert(0, '.')
from engine import H, partitions
from law_b7 import law_b7, b5kind
from law_b6 import b6type, achildren, law_b6

SMAX = 16
U20 = 20
FAIL = []

# ---------------- independent transcription (PROOF-B7.md sections 1/4) ----------------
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
    if body == (3,): return "V2"        # C9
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
def i_conds(X):
    """B7 conditions (c0, c1, c2) - independent transcription."""
    T = set(i_t6(Y) for Y in i_children(X))
    r1 = X.count(1)
    if r1 >= 1:
        lst = list(X); lst.remove(1)
        bk = i_b5kind(tuple(lst))
        bV1 = bk == "V1"; bV0 = bk == "V0"
    else:
        bV1 = False; bV0 = False
    c0 = (T <= {1}) and (r1 == 0 or bV1)
    c1 = (1 not in T) and (r1 == 0 or not bV1)
    c2 = (2 in T) and (0 not in T) and (r1 == 0 or not bV0) and (1 in T or (r1 >= 1 and bV1))
    return c0, c1, c2
def i_law_b7(R, X):
    X = tuple(sorted(X, reverse=True))
    if R == 1: return 1
    if R == 2: return 0
    if R == 3: return 1
    if R == 4: return 0
    r1 = X.count(1)
    if R == 5:
        return 0 if r1 == len(X) else 1
    if R == 6:
        opts = set()
        for Y in i_children(X):
            # B6 @ R'=5 mex formula, independently: A val = 1 iff child-of-child all-ones; B val = 1 iff b4 in W1
            o = set()
            for Z in i_children(Y):
                o.add(1 if Z.count(1) == len(Z) else 0)
            if Y.count(1) >= 1:
                lst = list(Y); lst.remove(1)
                o.add(1 if i_b4kind(tuple(lst)) in ("M1", "M2") else 0)
            g = 0
            while g in o: g += 1
            opts.add(g)
        if r1 >= 1:
            lst = list(X); lst.remove(1)
            opts.add({"V1": 1, "V0": 0, "V2": 2}[i_b5kind(tuple(lst))])
        g = 0
        while g in opts: g += 1
        return g
    c0, c1, c2 = i_conds(X)
    if c0: return 0
    if c1: return 1
    if c2: return 2 * (R % 2)
    return -1

# ---------------- V1: census ----------------
def census(smax, label):
    bad = 0; total = 0; fell = 0; first = []
    for s in range(1, smax + 1):
        for X in partitions(s):
            for R in range(1, s + 1):
                total += 1
                try:
                    lv = law_b7(R, X)
                except AssertionError:
                    fell += 1
                    if len(first) < 5: first.append(f"    FALL s={s} X={X} R={R}")
                    continue
                v = H(R, X, R - 7)
                if v != lv:
                    bad += 1
                    if len(first) < 5: first.append(f"    s={s} X={X} R={R} z={R-7} engine={v} law={lv}")
    status = "PASS" if bad == 0 and fell == 0 else "FAIL"
    print(f"[{label}] band-7 census s<={smax}: {total} cells, bad={bad}, fall-through={fell} -> {status}")
    for f in first: print(f)
    if status == "FAIL": FAIL.append(label)
    return total

# ---------------- V2: explicit edge cells ----------------
def edge_cells():
    bad = 0; total = 0
    for s in range(1, SMAX + 1):
        for X in partitions(s):
            for R in (1, 2, 3, 4, 5, 6):
                if R > s: continue
                total += 1
                if H(R, X, R - 7) != law_b7(R, X):
                    bad += 1
                    print(f"    edge s={s} X={X} R={R} eng={H(R, X, R - 7)} law={law_b7(R, X)}")
    indep_bad = 0
    for s in range(2, SMAX + 1):
        for R, want in ((1, {1}), (2, {0}), (3, {1}), (4, {0})):
            if R > s: continue
            vals = {H(R, X, R - 7) for X in partitions(s)}
            if vals != want: indep_bad += 1
    status = "PASS" if (bad == 0 and indep_bad == 0) else "FAIL"
    print(f"[V2] edge cells R<=6 (in-domain) s<={SMAX}: {total} cells bad={bad}; X-independence rows bad={indep_bad} -> {status}")
    if status == "FAIL": FAIL.append("V2")

# ---------------- V3a: independent law over all compositions ----------------
def independent_law(smax):
    bad = 0; disagree = 0; notone = 0; total = 0; first = []
    for s in range(1, smax + 1):
        for X in partitions(s):
            total += 1
            c0, c1, c2 = i_conds(X)
            if c0 + c1 + c2 != 1:
                notone += 1
                if len(first) < 5: first.append(f"    NOTONE s={s} X={X} c=({c0},{c1},{c2})")
            for R in range(1, s + 1):
                if i_law_b7(R, X) != law_b7(R, X):
                    disagree += 1
                    if len(first) < 5: first.append(f"    DISAGREE s={s} X={X} R={R}")
                    break
    status = "PASS" if bad == 0 and disagree == 0 and notone == 0 else "FAIL"
    print(f"[V3a] independent law s<={smax}: {total} compositions, not-exactly-one={notone}, law-vs-independent disagree={disagree} -> {status}")
    for f in first: print(f)
    if status == "FAIL": FAIL.append("V3a")

# ---------------- V3b: 2880-profile complete enumeration ----------------
def profile_census():
    real = 0; sBad = {"S1": 0, "S2": 0, "S3": 0, "S4": 0, "EX": 0}; engBad = 0; engCells = 0
    first = []
    for a in range(5):
        for b in range(6):
            for c in range(4):
                for d in range(4):
                    for e in range(3):
                        for f in (0, 1):
                            parts = [1]*a + [2]*b + [3]*c + [4]*d + [5]*e + ([6] if f else [])
                            if not parts: continue
                            X = tuple(sorted(parts, reverse=True))
                            real += 1
                            r1 = a
                            T = set(b6type(Y) for Y in achildren(X))
                            if r1 >= 1:
                                lst = list(X); lst.remove(1)
                                bk = b5kind(tuple(lst))
                                bV1 = bk == "V1"; bV0 = bk == "V0"
                            else:
                                bV1 = False; bV0 = False
                            if 0 in T and 1 in T: sBad["S1"] += 1; first.append(f"    S1 {X}")
                            if 0 in T and r1 >= 1 and bV1: sBad["S2"] += 1; first.append(f"    S2 {X}")
                            if T == {1} and r1 >= 1 and not bV1: sBad["S3"] += 1; first.append(f"    S3 {X}")
                            if 1 in T and 2 in T and bV0: sBad["S4"] += 1; first.append(f"    S4 {X}")
                            c0 = T <= {1} and (r1 == 0 or bV1)
                            c1 = (1 not in T) and (r1 == 0 or not bV1)
                            c2 = (2 in T) and (0 not in T) and (r1 == 0 or not bV0) and (1 in T or (r1 >= 1 and bV1))
                            if c0 + c1 + c2 != 1: sBad["EX"] += 1; first.append(f"    EX {X} T={sorted(T)}")
                            s = sum(X)
                            for R in range(7, min(s, 14) + 1):
                                engCells += 1
                                if H(R, X, R - 7) != law_b7(R, X):
                                    engBad += 1
                                    if len(first) < 8: first.append(f"    ENG {X} R={R}")
    status = "PASS" if all(v == 0 for v in sBad.values()) and engBad == 0 else "FAIL"
    print(f"[V3b] profile census: {real} realizable profiles, S-violations={sBad}, engine cells={engCells} bad={engBad} -> {status}")
    for f in first[:8]: print(f)
    if status == "FAIL": FAIL.append("V3b")

# ---------------- TAMPER ----------------
def tampered_law(which):
    def tlaw(R, X):
        if R == 1: return 1
        if R == 2: return 0
        if R == 3: return 0 if which == "t7" else 1
        if R == 4: return 0
        r1 = sum(1 for x in X if x == 1)
        if R == 5:
            if all(x == 1 for x in X):
                return 1 if which == "t4" else 0
            return 1
        if R == 6:
            opts = set()
            for Y in achildren(X):
                opts.add(law_b6(5, Y))
            if r1 >= 1:
                lst = list(X); lst.remove(1)
                opts.add(0 if which == "t5" else {"V1": 1, "V0": 0, "V2": 2}[b5kind(tuple(lst))])
            g = 0
            while g in opts: g += 1
            return g
        T = set(b6type(Y) for Y in achildren(X))
        if which == "t11":
            T = set(1 if t == 0 else t for t in T)
        if r1 >= 1:
            lst = list(X); lst.remove(1)
            bk = b5kind(tuple(lst))
            if which == "t8" and bk == "V1" and all(t == 1 for t in lst):
                bk = "V0"     # all-ones B misclassed as V0
            bV1 = bk == "V1"; bV0 = bk == "V0"
        else:
            bV1 = False; bV0 = False
        c0 = (T <= {1}) and (r1 == 0 or bV1)
        if which == "t1": c0 = (0 not in T) and (r1 == 0 or bV1)   # loosen T condition
        if which == "t10": c0 = (r1 == 0 or bV1)                   # drop T condition
        c1 = (1 not in T) and (r1 == 0 or not bV1)
        if which == "t2": c1 = (1 not in T)                         # drop B condition
        if which == "t3": c1 = (r1 == 0 or not bV1)                  # drop 1-not-in-T
        c2 = (2 in T) and (0 not in T) and (r1 == 0 or not bV0) and (1 in T or (r1 >= 1 and bV1))
        if c0: return 0
        if c1: return 1
        if c2: return 2 if which == "t9" else 2 * (R % 2)
        return -1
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
                    if eng(R, X, R - 7) != lv: bad += 1
        return bad
    names = [("t1 c0-T-loosened", "t1"), ("t2 c1-drop-B", "t2"),
             ("t3 c1-drop-1notT", "t3"), ("t4 R5-allones=1", "t4"),
             ("t5 R6-Bval=0", "t5"), ("t7 R3-edge=0", "t7"),
             ("t8 allonesB-as-V0", "t8"), ("t9 2-instead-of-2p", "t9"),
             ("t10 c0-drop-T", "t10"), ("t11 t6-0-as-1", "t11")]
    for label, which in names:
        b = count_bad(tampered_law(which))
        det = "DETECTED" if b > 0 else "MISSED"
        print(f"[TAMPER] {label}: bad={b} -> {det}")
        if b == 0: FAIL.append(f"TAMPER {label}")
    src = open("engine.py").read().replace("opts.add(1 ^ H(R - 1, X, z - 1))",
                                           "opts.add(H(R - 1, X, z - 1))")
    mod = types.ModuleType("engine_t6"); exec(compile(src, "engine_t6", "exec"), mod.__dict__)
    b = count_bad(law_b7, eng=mod.H)
    det = "DETECTED" if b > 0 else "MISSED"
    print(f"[TAMPER] t6 engine-C-noXOR: bad={b} -> {det}")
    if b == 0: FAIL.append("TAMPER t6")

def main():
    eng_sha = hashlib.sha256(open("engine.py", "rb").read()).hexdigest()
    b6_sha = hashlib.sha256(open("law_b6.py", "rb").read()).hexdigest()
    print(f"engine.py sha256 = {eng_sha}")
    print(f"law_b6.py sha256 = {b6_sha}")
    assert eng_sha == "952fcdae9f1969326d0be261e4ceb8dfef21f2ae578ef74257ab838dc89f8248", "engine pin mismatch"
    assert b6_sha == "00a7a46112611be8fc6eb8e094baeedf72243825ffeaf5629483f851f256c6b5", "law_b6 pin mismatch"
    print("[PIN] engine.py = 952fcdae..., law_b6.py = 00a7a461... OK (band6-ladder kit blobs)")
    t1c = census(SMAX, "V1")
    edge_cells()
    independent_law(U20)
    profile_census()
    tamper()
    print()
    if FAIL:
        print(f"RESULT: FAIL ({FAIL})")
        sys.exit(1)
    print(f"RESULT: ALL PASS (V1 {t1c} census cells, V2 edges, V3a independent law s<={U20}, V3b 2880-profile enumeration, TAMPER 11/11)")

if __name__ == "__main__":
    main()
