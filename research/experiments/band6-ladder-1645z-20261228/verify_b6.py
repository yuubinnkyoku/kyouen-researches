#!/usr/bin/env python3
"""verify_b6.py - fail-closed verifier for Theorem B6 (band-6, z = R-6).

Engine: engine.py (pin 952fcdae, raw recursion, no shortcuts) - the same blob as
all 1600z-lane kits, the band234-ladder kit (K3662) and the band5-ladder kit (K3663).

Checks (all must report bad=0 / OK for PASS):
  V1   B6 census         s<=SMAX, all in-domain R (edges R<=5 included),
                        fall-through detection (b6type must never return -1)
  V2   edge cells        R=1..4 X-independence (1,0,1,0); R=5 mex formula
                        vs engine, explicit (in-domain guard R<=s)
  V3a  type uniqueness   over ALL compositions s<=20: exactly one of
                        c0/c1/c2 holds (mechanical check of PROOF 4.1),
                        and independent condition transcription agrees
                        with law_b6.b6type
  V3b  profile census    all 360 prof6 profiles: representative composition,
                        engine agreement for all in-domain R>=6, plus
                        cap-stretch variants (PROF caps) same type
  TAMPER               11 perturbations; every one must produce bad>0.
                        (Note 1: dropping c2's all-A-not-in-V0 clause from the
                        ORDERED implementation is a provable no-op - whenever
                        aV0 holds, c1 fires first by (F2)/(F3) - so it is not
                        a usable tamper; the clause is kept in law_b6.py to
                        mirror the unordered statement of the theorem.
                        Note 2: moving C10 out of V1 is also a value-level
                        no-op at every s: the only type flip is X=(2,2,1,1),
                        whose single in-domain R>=6 is the even R=6 where
                        T=0 and T=2p coincide. C11 is used instead.)
"""
import sys, hashlib, types
sys.path.insert(0, '.')
from engine import H, partitions
from law_b6 import law_b6, b6type, b5class, b5class_allones, b4class, V0, V1, W1, E

SMAX = 16
U20 = 20
FAIL = []

# ---------------- independent transcription of the type conditions ----------------
def typeconds(X):
    """Independent re-implementation of c0/c1/c2 from PROOF-B6.md 4.
    Returns (c0, c1, c2). Deliberately written differently from law_b6."""
    ones = [x for x in X if x == 1]
    r1 = len(ones)
    # A children: decrement ONE occurrence of each distinct part >= 2
    A = []
    for x in set(X):
        if x >= 2:
            lst = list(X)
            lst[X.index(x)] = x - 1
            A.append(tuple(sorted(lst, reverse=True)))
    def cls5(Y):  # B5 class label incl. all-ones as C1
        if all(y == 1 for y in Y):
            return "C1"
        return b5class(Y)
    inV1 = [cls5(Y) in (V1 | {"C1"}) for Y in A]
    inV0 = [cls5(Y) in V0 for Y in A]
    aV1 = all(inV1); aNotV1 = not all(inV1); aV0 = any(inV0)
    if r1 >= 1:
        rest = tuple(sorted([y for y in X if y != 1], reverse=True))
        # X\1: remove ONE 1
        lst = list(X)
        lst.remove(1)
        bcls = b4class(tuple(lst))
        bW1 = bcls in W1; bE = bcls in E
    else:
        bW1 = False; bE = False
    c0 = aV1 and (r1 == 0 or bW1)
    c1 = aNotV1 and (r1 == 0 or not bW1) and (aV0 or (r1 >= 1 and bE))
    c2 = (aNotV1 or (r1 >= 1 and not bW1)) and (not aV0) and (r1 == 0 or not bE)
    return c0, c1, c2

# ---------------- V1: census ----------------
def census(smax, label):
    bad = 0; total = 0; fell = 0; first = []
    for s in range(1, smax + 1):
        for X in partitions(s):
            for R in range(1, s + 1):
                if R >= 6 and b6type(X) < 0:
                    fell += 1
                    if len(first) < 5: first.append(f"    FALL s={s} X={X}")
                v = H(R, X, R - 6)
                lv = law_b6(R, X)
                total += 1
                if v != lv:
                    bad += 1
                    if len(first) < 5: first.append(f"    s={s} X={X} R={R} z={R-6} engine={v} law={lv}")
    status = "PASS" if bad == 0 and fell == 0 else "FAIL"
    print(f"[{label}] band-6 census s<={smax}: {total} cells, bad={bad}, fall-through={fell} -> {status}")
    for f in first: print(f)
    if status == "FAIL": FAIL.append(label)
    return total

# ---------------- V2: explicit edge cells ----------------
def edge_cells():
    bad = 0; total = 0
    for s in range(1, SMAX + 1):
        for X in partitions(s):
            for R in (1, 2, 3, 4, 5):
                if R > s:
                    continue  # out of domain: theorem claims 1 <= R <= s only
                total += 1
                if H(R, X, R - 6) != law_b6(R, X):
                    bad += 1
                    print(f"    edge s={s} X={X} R={R} eng={H(R, X, R - 6)} law={law_b6(R, X)}")
    indep_bad = 0
    for s in range(2, SMAX + 1):
        for R, want in ((1, {1}), (2, {0}), (3, {1}), (4, {0})):
            if R > s: continue
            vals = {H(R, X, R - 6) for X in partitions(s)}
            if vals != want:
                indep_bad += 1
                print(f"    edge-indep s={s} R={R} vals={vals} want={want}")
    status = "PASS" if (bad == 0 and indep_bad == 0) else "FAIL"
    print(f"[V2] edge cells R<=5 (in-domain) s<={SMAX}: {total} cells bad={bad}; X-independence rows bad={indep_bad} -> {status}")
    if status == "FAIL": FAIL.append("V2")

# ---------------- V3a: type uniqueness over ALL compositions ----------------
def type_uniqueness(smax):
    bad = 0; total = 0; disagree = 0; first = []
    for s in range(1, smax + 1):
        for X in partitions(s):
            total += 1
            c0, c1, c2 = typeconds(X)
            n = c0 + c1 + c2
            if n != 1:
                bad += 1
                if len(first) < 5: first.append(f"    s={s} X={X} c=({c0},{c1},{c2})")
            t = b6type(X)
            want = 0 if c0 else (1 if c1 else (2 if c2 else -1))
            if t != want:
                disagree += 1
                if len(first) < 5: first.append(f"    DISAGREE s={s} X={X} b6type={t} conds={want}")
    status = "PASS" if bad == 0 and disagree == 0 else "FAIL"
    print(f"[V3a] type uniqueness s<={smax}: {total} compositions, not-exactly-one={bad}, law-vs-cond disagree={disagree} -> {status}")
    for f in first: print(f)
    if status == "FAIL": FAIL.append("V3a")

# ---------------- V3b: profile census (360 profiles + cap-stretch) ----------------
def profile_census():
    reps = 0; vacuous = 0; bad = 0; stretch_bad = 0; checked_R = 0
    first = []
    for a in range(4):          # min(r1,3)
        for b in range(5):      # min(c2,4)
            for c in range(3):  # min(c3,2)
                for d in range(3):  # min(c4,2)
                    for e in (0, 1):  # eps5
                        parts = [1]*a + [2]*b + [3]*c + [4]*d + ([5] if e else [])
                        if not parts:
                            continue  # empty composition: not realizable
                        X = tuple(sorted(parts, reverse=True))
                        s = sum(X)
                        c0, c1, c2 = typeconds(X)
                        if c0 + c1 + c2 != 1:
                            bad += 1; first.append(f"    prof rep {X} not unique")
                        if s < 6:
                            vacuous += 1
                            continue  # no in-domain R >= 6
                        reps += 1
                        for R in range(6, s + 1):
                            checked_R += 1
                            if H(R, X, R - 6) != law_b6(R, X):
                                bad += 1
                                if len(first) < 5: first.append(f"    prof {X} R={R} eng={H(R, X, R - 6)} law={law_b6(R, X)}")
                        # cap-stretch variants: same type (PROF caps)
                        base_t = b6type(X)
                        variants = []
                        if a == 3: variants.append(tuple(sorted([1]*4 + [2]*b + [3]*c + [4]*d + ([5] if e else []), reverse=True)))
                        if b == 4: variants.append(tuple(sorted([1]*a + [2]*5 + [3]*c + [4]*d + ([5] if e else []), reverse=True)))
                        if c == 2: variants.append(tuple(sorted([1]*a + [2]*b + [3]*3 + [4]*d + ([5] if e else []), reverse=True)))
                        if d == 2: variants.append(tuple(sorted([1]*a + [2]*b + [3]*c + [4]*3 + ([5] if e else []), reverse=True)))
                        if e == 1: variants.append(tuple(sorted([1]*a + [2]*b + [3]*c + [4]*d + [6], reverse=True)))
                        for Vc in variants:
                            if b6type(Vc) != base_t:
                                stretch_bad += 1
                                first.append(f"    stretch {X} -> {Vc} type {base_t} vs {b6type(Vc)}")
                            for R in (6, 7, 8):
                                if R <= sum(Vc) and H(R, Vc, R - 6) != law_b6(R, Vc):
                                    stretch_bad += 1
                                    first.append(f"    stretch {Vc} R={R} eng={H(R, Vc, R-6)} law={law_b6(R, Vc)}")
    status = "PASS" if bad == 0 and stretch_bad == 0 else "FAIL"
    print(f"[V3b] profile census: {reps} realizable reps (s>=6), {vacuous} vacuous (s<6), {checked_R} engine cells, bad={bad}, stretch-bad={stretch_bad} -> {status}")
    for f in first[:10]: print(f)
    if status == "FAIL": FAIL.append("V3b")

# ---------------- TAMPER ----------------
def tampered_law(which):
    """Return a tampered copy of the B6 law."""
    def tlaw(R, X):
        if R == 1: return 1
        if R == 2: return 0
        if R == 3:
            return 0 if which == "t10" else 1
        if R == 4:
            return 1 if which == "t5" else 0
        if R == 5:
            from law_b6 import achildren
            opts = set()
            for Y in achildren(X):
                opts.add(1 if b5class_allones(Y) else 0)
            r1 = sum(1 for x in X if x == 1)
            if r1 >= 1:
                lst = list(X); lst.remove(1)
                bc = b4class(tuple(lst))
                if which == "t4":
                    opts.add(0)          # B value always 0 (drop W1->1)
                else:
                    opts.add(1 if bc in W1 else 0)
            g = 0
            while g in opts: g += 1
            return g
        # R >= 6: tampered type conditions (ordered c0 -> c1 -> c2, like b6type)
        from law_b6 import achildren
        A = achildren(X)
        r1 = sum(1 for x in X if x == 1)
        def cls5(Y):
            if b5class_allones(Y): return "C1"
            return b5class(Y)
        V1t = (V1 - {"C11"}) if which == "t11" else V1
        V1full = V1t | {"C1"}
        aV1 = all(cls5(Y) in V1full for Y in A)
        V0t = V0 - {"C6"} if which == "t7" else V0
        aV0 = any(cls5(Y) in V0t for Y in A)
        aNotV1 = any(cls5(Y) not in V1full for Y in A)
        bW1 = False; bE = False
        if r1 >= 1:
            lst = list(X); lst.remove(1)
            bc = b4class(tuple(lst))
            W1t = W1 - {"M2"} if which == "t8" else W1
            bW1 = bc in W1t; bE = bc in E
        c0 = aV1 and (r1 == 0 or bW1)
        if which == "t1": c0 = (r1 == 0 or bW1)   # drop all-A-in-V1
        if which == "t3": c0 = aV1                # drop B in W1 requirement
        c1 = aNotV1 and (r1 == 0 or not bW1)
        if which != "t2":                          # keep third condition
            c1 = c1 and (aV0 or (r1 >= 1 and bE))
        c2 = (aNotV1 or (r1 >= 1 and not bW1)) and (r1 == 0 or not bE)
        if c0: return 0
        if c1: return 1
        if c2:
            return 2 if which == "t9" else 2 * (R % 2)    # t9: drop parity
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
                    if eng(R, X, R - 6) != lv: bad += 1
        return bad
    names = [("t1 c0-drop-aV1", "t1"), ("t2 c1-drop-3rd-cond", "t2"),
             ("t3 c0-drop-BW1", "t3"), ("t4 R5-Bval=0", "t4"),
             ("t5 R4-edge=1", "t5"), ("t7 V0-without-C6", "t7"),
             ("t8 W1-without-M2", "t8"), ("t9 2-instead-of-2p", "t9"),
             ("t10 R3-edge=0", "t10"), ("t11 C11-not-in-V1", "t11")]
    for label, which in names:
        b = count_bad(tampered_law(which))
        det = "DETECTED" if b > 0 else "MISSED"
        print(f"[TAMPER] {label}: bad={b} -> {det}")
        if b == 0: FAIL.append(f"TAMPER {label}")
    src = open("engine.py").read().replace("opts.add(1 ^ H(R - 1, X, z - 1))",
                                           "opts.add(H(R - 1, X, z - 1))")
    mod = types.ModuleType("engine_t6"); exec(compile(src, "engine_t6", "exec"), mod.__dict__)
    b = count_bad(law_b6, eng=mod.H)
    det = "DETECTED" if b > 0 else "MISSED"
    print(f"[TAMPER] t6 engine-C-noXOR: bad={b} -> {det}")
    if b == 0: FAIL.append("TAMPER t6")

def main():
    eng_sha = hashlib.sha256(open("engine.py", "rb").read()).hexdigest()
    print(f"engine.py sha256 = {eng_sha}")
    assert eng_sha == "952fcdae9f1969326d0be261e4ceb8dfef21f2ae578ef74257ab838dc89f8248", "engine pin mismatch"
    print("[PIN] engine.py = 952fcdae... OK (same blob as band234-ladder / band5-ladder kits)")
    t1c = census(SMAX, "V1")
    edge_cells()
    type_uniqueness(U20)
    profile_census()
    tamper()
    print()
    if FAIL:
        print(f"RESULT: FAIL ({FAIL})")
        sys.exit(1)
    print(f"RESULT: ALL PASS (V1 {t1c} census cells, V2 edges, V3a uniqueness s<={U20}, V3b profile census, TAMPER 11/11)")

if __name__ == "__main__":
    main()
