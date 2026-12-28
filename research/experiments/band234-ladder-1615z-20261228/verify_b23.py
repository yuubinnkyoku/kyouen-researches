#!/usr/bin/env python3
"""verify_b23.py - fail-closed verifier for Theorem B2 / B3 / B4 / Lemma SIG.

Engine: engine.py (pin 952fcdae, raw recursion, no shortcuts) - the same blob as
all 1600z-lane kits (dstab / twos-chain / threes-chain / grand-maxtoken /
grand-unified / antiov-closure).

Checks (all must report bad=0 / OK for PASS):
  V1  B2 census        s<=SMAX, all in-domain R
  V2  B3 census        s<=SMAX, all in-domain R
  V5  B4 census        s<=SMAX, all in-domain R
  V3  SIG consistency  k=2..6, s<=12: every (k,R,sig_k) group has a single value
  V4  cap probes       same-sig pairs must agree; the recorded different-sig pair must differ
  V6  OFFSET-0 cells   K3547 OFFSET-0 R=s cells agree (with the two boundary cells
                      H(1,(1),-1)=1 and H(2,(2),-1)=0 made explicit)
  TAMPER              8 perturbations of the laws/engine; every one must produce bad>0
"""
import sys, hashlib
sys.path.insert(0, '.')
from engine import H, partitions

SMAX = 16
FAIL = []

def has1(X): return 1 in X
def hasge2(X): return any(x >= 2 for x in X)

# ---------------- laws ----------------
def law_b2(R, X):
    if R == 1: return 1
    return 2 * (R % 2) if has1(X) else 0

def law_b3(R, X):
    if R == 1: return 1
    if R == 2: return 0
    if has1(X):
        return 2 * (R % 2) if hasge2(X) else 0
    return 1

def law_b4(R, X):
    if R == 1: return 1
    if R == 2: return 0
    if R == 3: return 1
    r1 = sum(1 for x in X if x == 1)
    if not has1(X):
        return 2 * (R % 2) if 2 in X else 0
    if not hasge2(X):  # all-ones
        return 2 * (R % 2)
    # mixed
    if r1 == 1: return 1
    if all(x in (1, 2) for x in X) and X.count(2) == 1: return 1  # (2,1^r) r>=2
    return 2 * (R % 2)

# ---------------- censuses ----------------
def census(k, law, smax, label):
    bad = 0; total = 0; first = []
    for s in range(1, smax + 1):
        for X in partitions(s):
            for R in range(1, s + 1):
                v = H(R, X, R - k)
                lv = law(R, X)
                total += 1
                if v != lv:
                    bad += 1
                    if len(first) < 5: first.append(f"    s={s} X={X} R={R} z={R-k} engine={v} law={lv}")
    status = "PASS" if bad == 0 else "FAIL"
    print(f"[{label}] band-{k} census s<={smax}: {total} cells, bad={bad} -> {status}")
    for f in first: print(f)
    if bad: FAIL.append(label)
    return total

# ---------------- V3: SIG consistency ----------------
def sig(k, X):
    r1 = sum(1 for x in X if x == 1)
    counts = tuple(X.count(j) for j in range(2, max(2, k - 1)))
    hasge = 1 if any(x >= k - 1 for x in X) else 0
    return (min(r1, k // 2), counts, hasge)

def sig_consistency(kmax, smax):
    from collections import defaultdict
    bad = 0; groups = 0; cells = 0; first = []
    for k in range(2, kmax + 1):
        table = defaultdict(set)
        for s in range(1, smax + 1):
            for X in partitions(s):
                sx = sig(k, X)
                for R in range(1, s + 1):
                    table[(R, sx)].add(H(R, X, R - k))
                    cells += 1
        for key, vals in table.items():
            groups += 1
            if len(vals) > 1:
                bad += 1
                if len(first) < 5: first.append(f"    k={k} key={key} vals={sorted(vals)}")
    status = "PASS" if bad == 0 else "FAIL"
    print(f"[V3] SIG consistency k=2..{kmax} s<={smax}: {cells} cells, {groups} groups, inconsistent={bad} -> {status}")
    for f in first: print(f)
    if bad: FAIL.append("V3")
    return cells

# ---------------- V4: cap probes ----------------
def cap_probes():
    pairs = [
        (4, (1, 1, 1, 7), (1, 1, 7), True),
        (4, (1, 1, 1, 1, 9), (1, 1, 9), True),
        (5, (1, 1, 1, 1, 9), (1, 1, 9), True),
        (6, (1, 1, 1, 9), (1, 1, 1, 1, 9), True),
        (6, (1, 1, 9), (1, 1, 1, 9), False),  # sig differs: must differ somewhere
    ]
    allok = True
    for k, A, B, expect_same in pairs:
        same_sig = sig(k, A) == sig(k, B)
        diffs = 0; checked = 0
        for R in range(1, min(sum(A), sum(B)) + 1):
            if H(R, A, R - k) != H(R, B, R - k): diffs += 1
            checked += 1
        ok = (same_sig == expect_same) and ((diffs == 0) == expect_same)
        if not ok: allok = False
        print(f"[V4] k={k} A={A} B={B} same_sig={same_sig} checked={checked} diffs={diffs} -> {'OK' if ok else 'BAD'}")
    if not allok: FAIL.append("V4")

# ---------------- V6: OFFSET-0 (K3547) R=s cells ----------------
def offset0_cells():
    # K3547 OFFSET-0: H(s,X,s-2)=0 (1-free)/2(s%2) (has-1); H(s,X,s-3)=1 (1-free, s>=3)/
    #   2(s%2) (has-1 non-all-ones)/0 (all-ones s>=2). Boundary cells per B2/B3:
    #   H(1,(1),-1)=1 (s=1: no C move), H(2,(2),-1)=0 (K3547 note "[2]@2 row -1 -> 0").
    bad = 0; total = 0
    for s in range(1, SMAX + 1):
        for X in partitions(s):
            v2 = H(s, X, s - 2)
            e2 = law_b2(s, X)  # R=s instance of B2 (proved): boundary s=1 -> 1
            total += 1
            if v2 != e2:
                bad += 1; print(f"    OFFSET0 d2 s={s} X={X} eng={v2} exp={e2}")
            if s >= 2:
                v3 = H(s, X, s - 3)
                e3 = law_b3(s, X)  # R=s instance of B3 (proved)
                total += 1
                if v3 != e3:
                    bad += 1; print(f"    OFFSET0 d3 s={s} X={X} eng={v3} exp={e3}")
    # cross-check the K3547 plain formulas away from the boundary
    plain_bad = 0
    for s in range(3, SMAX + 1):
        for X in partitions(s):
            if H(s, X, s - 2) != (0 if not has1(X) else 2 * (s % 2)): plain_bad += 1
            if H(s, X, s - 3) != (1 if not has1(X) else (2 * (s % 2) if hasge2(X) else 0)): plain_bad += 1
    b1 = H(1, (1,), -1); b2c = H(2, (2,), -1)
    ok_bound = (b1 == 1 and b2c == 0)
    status = "PASS" if (bad == 0 and plain_bad == 0 and ok_bound) else "FAIL"
    print(f"[V6] OFFSET-0 (K3547) R=s cells s<={SMAX}: {total} cells, bad={bad}; "
          f"plain-formula window s>=3 bad={plain_bad}; boundary H(1,(1),-1)={b1} H(2,(2),-1)={b2c} -> {status}")
    if status == "FAIL": FAIL.append("V6")

# ---------------- TAMPER ----------------
def tamper():
    def t1(R, X):  # B2 has-1 branch inverted parity
        if R == 1: return 1
        return 2 * (1 - R % 2) if has1(X) else 0
    def t2(R, X):  # B2 1-free branch -> 1
        if R == 1: return 1
        return 2 * (R % 2) if has1(X) else 1
    def t3(R, X):  # B3 all-ones branch -> 1
        if R == 1: return 1
        if R == 2: return 0
        if has1(X): return 2 * (R % 2) if hasge2(X) else 1
        return 1
    def t4(R, X):  # B3 mixed R-odd value 1 instead of 2
        if R == 1: return 1
        if R == 2: return 0
        if has1(X): return (1 if R % 2 else 0) if hasge2(X) else 0
        return 1
    def t5(R, X):  # B2 base R=2 -> 1
        if R == 1: return 1
        if R == 2: return 1
        return 2 * (R % 2) if has1(X) else 0
    def t6(R, X):  # B4 (2,1^r) exception removed
        v = law_b4(R, X)
        if R >= 4 and has1(X) and hasge2(X) and all(x in (1, 2) for x in X) and X.count(2) == 1:
            return 2 * (R % 2)
        return v
    def t7(R, X):  # B4 r1=0 has2 branch -> 0
        if R <= 3: return law_b4(R, X)
        if not has1(X): return 0
        return law_b4(R, X)
    def t8(R, X):  # B4 base R=3 -> 0
        if R == 3: return 0
        return law_b4(R, X)
    import types
    src = open("engine.py").read().replace("opts.add(1 ^ H(R - 1, X, z - 1))",
                                           "opts.add(H(R - 1, X, z - 1))")
    mod = types.ModuleType("engine_t9"); exec(compile(src, "engine_t9", "exec"), mod.__dict__)
    def count_bad(law, k, smax=12, eng=H):
        bad = 0
        for s in range(1, smax + 1):
            for X in partitions(s):
                for R in range(1, s + 1):
                    if eng(R, X, R - k) != law(R, X): bad += 1
        return bad
    for name, law, k in [("t1 B2-parity-flip", t1, 2), ("t2 B2-1free=1", t2, 2),
                          ("t3 B3-allones=1", t3, 3), ("t4 B3-mixedodd=1", t4, 3),
                          ("t5 B2-R2base=1", t5, 2), ("t6 B4-drop-(2,1^r)exc", t6, 4),
                          ("t7 B4-r1=0-has2=0", t7, 4), ("t8 B4-R3base=0", t8, 4)]:
        b = count_bad(law, k)
        det = "DETECTED" if b > 0 else "MISSED"
        print(f"[TAMPER] {name}: bad={b} -> {det}")
        if b == 0: FAIL.append(f"TAMPER {name}")
    b = count_bad(law_b2, 2, eng=mod.H)
    det = "DETECTED" if b > 0 else "MISSED"
    print(f"[TAMPER] t9 engine-C-noXOR: bad={b} -> {det}")
    if b == 0: FAIL.append("TAMPER t9")

def main():
    eng_sha = hashlib.sha256(open("engine.py", "rb").read()).hexdigest()
    print(f"engine.py sha256 = {eng_sha}")
    assert eng_sha == "952fcdae9f1969326d0be261e4ceb8dfef21f2ae578ef74257ab838dc89f8248", "engine pin mismatch"
    print("[PIN] engine.py = 952fcdae... OK (same blob as dstab/twos-chain/threes-chain/grand-maxtoken/grand-unified/antiov kits)")
    t1c = census(2, law_b2, SMAX, "V1")
    t2c = census(3, law_b3, SMAX, "V2")
    t5c = census(4, law_b4, SMAX, "V5")
    t3c = sig_consistency(6, 12)
    cap_probes()
    offset0_cells()
    tamper()
    print()
    if FAIL:
        print(f"RESULT: FAIL ({FAIL})")
        sys.exit(1)
    print(f"RESULT: ALL PASS (V1 {t1c} + V2 {t2c} + V5 {t5c} theorem census cells, "
          f"V3 {t3c} SIG cells in 2,426 groups, V4 cap probes, V6 OFFSET-0, TAMPER 9/9)")

if __name__ == "__main__":
    main()
