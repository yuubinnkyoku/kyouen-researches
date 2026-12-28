#!/usr/bin/env python3
"""verify_b5.py - fail-closed verifier for Theorem B5 (band-5, z = R-5).

Engine: engine.py (pin 952fcdae, raw recursion, no shortcuts) - the same blob as
all 1600z-lane kits and the band234-ladder kit (K3662).

Checks (all must report bad=0 / OK for PASS):
  V1  B5 census        s<=SMAX, all in-domain R (edges R<=4 included)
  V2  edge cells       R=1,2,3 X-independent; R=4 all-ones split - explicit
  V3  SIG consistency  k=5, s<=12: every (R,sig_5) group has a single value
  V4  class probes     same-class pairs agree; different-class pairs differ
  TAMPER               8 perturbations of the law + 1 engine perturbation;
                      every one must produce bad>0
"""
import sys, hashlib
sys.path.insert(0, '.')
from engine import H, partitions

SMAX = 16
FAIL = []

# ---------------- law (Theorem B5) ----------------
def law_b5(R, X):
    if R == 1:
        return 1
    if R == 2:
        return 0
    if R == 3:
        return 1
    if R == 4:
        return 1 if all(x == 1 for x in X) else 0
    p = R % 2
    r1 = sum(1 for x in X if x == 1)
    if r1 == 0:
        if all(x >= 3 for x in X):
            return 1                      # C2
        if all(x == 2 for x in X):
            return 0                      # C3 (c2 >= 3 whenever cells exist)
        return 2 * p                      # C4
    if r1 == 1:
        if not any(x == 2 for x in X):
            return 0                      # C5
        if X == (2, 2, 1):
            return 0                      # C6
        return 2 * p                      # C7
    rest = X[:-r1] if X[-r1:] == (1,) * r1 else None
    if rest == (2, 2):
        return 2 * p                      # C8 (2,2,1^r)
    if rest == (3,):
        return 2 * p                      # C9 (3,1^r)
    return 1                              # C10 (2,1^r) / C11 others / all-ones

# ---------------- V1: census ----------------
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

# ---------------- V2: explicit edge cells ----------------
def edge_cells():
    bad = 0; total = 0
    for s in range(1, SMAX + 1):
        for X in partitions(s):
            for R in (1, 2, 3, 4):
                if R > s:
                    continue  # out of domain: theorem claims 1 <= R <= s only
                total += 1
                if H(R, X, R - 5) != law_b5(R, X):
                    bad += 1; print(f"    edge s={s} X={X} R={R} eng={H(R, X, R - 5)} law={law_b5(R, X)}")
    # X-independence of R=1,2,3 across each fixed s (in-domain cells only)
    indep_bad = 0
    for s in range(2, SMAX + 1):
        for R in (1, 2, 3):
            if R > s:
                continue
            vals = {H(R, X, R - 5) for X in partitions(s)}
            want = {1} if R in (1, 3) else {0}
            if vals != want:
                indep_bad += 1
    status = "PASS" if (bad == 0 and indep_bad == 0) else "FAIL"
    print(f"[V2] edge cells R<=4 (in-domain) s<={SMAX}: {total} cells bad={bad}; X-independence rows bad={indep_bad} -> {status}")
    if status == "FAIL": FAIL.append("V2")

# ---------------- V3: SIG consistency (k=5) ----------------
def sig5(X):
    r1 = sum(1 for x in X if x == 1)
    return (min(r1, 2), X.count(2), X.count(3), 1 if any(x >= 4 for x in X) else 0)

def sig_consistency(smax):
    from collections import defaultdict
    bad = 0; groups = 0; cells = 0; first = []
    table = defaultdict(set)
    for s in range(1, smax + 1):
        for X in partitions(s):
            sx = sig5(X)
            for R in range(1, s + 1):
                table[(R, sx)].add(H(R, X, R - 5))
                cells += 1
    for key, vals in table.items():
        groups += 1
        if len(vals) > 1:
            bad += 1
            if len(first) < 5: first.append(f"    key={key} vals={sorted(vals)}")
    status = "PASS" if bad == 0 else "FAIL"
    print(f"[V3] SIG(5) consistency s<={smax}: {cells} cells, {groups} groups, inconsistent={bad} -> {status}")
    for f in first: print(f)
    if bad: FAIL.append("V3")

# ---------------- V4: class probes ----------------
def class_probes():
    probes = [
        ((2, 1, 1, 1), (2, 1, 1, 1, 1, 1), True,  "C10 (2,1^r) family same class"),
        ((2, 2, 1, 1), (2, 2, 1, 1, 1), True,     "C8 (2,2,1^r) family same class"),
        ((3, 1, 1), (3, 1, 1, 1), True,           "C9 (3,1^r) family same class"),
        ((2, 2, 1, 1), (3, 1, 1), True,           "C8 vs C9 both 2p"),
        ((2, 2, 2), (2, 2, 2, 2), True,            "C3 2^c2 family same class"),
        ((2, 2, 1), (2, 2, 2, 1), False,           "C6 (2,2,1)=0 vs C7 (2,2,2,1)=2p"),
        ((2, 2, 1), (2, 2, 1, 1), False,            "C6 (2,2,1)=0 vs C8 (2,2,1,1)=2p"),
    ]
    allok = True
    for A, B, expect_same, label in probes:
        diffs = 0; checked = 0
        for R in range(1, min(sum(A), sum(B)) + 1):
            if H(R, A, R - 5) != H(R, B, R - 5): diffs += 1
            checked += 1
        ok = (diffs == 0) == expect_same
        if not ok: allok = False
        print(f"[V4] {label}: A={A} B={B} checked={checked} diffs={diffs} expect_same={expect_same} -> {'OK' if ok else 'BAD'}")
    if not allok: FAIL.append("V4")

# ---------------- TAMPER ----------------
def tamper():
    def t1(R, X):  # C3 2^c2 -> 1
        v = law_b5(R, X)
        if R >= 5 and all(x == 2 for x in X): return 1
        return v
    def t2(R, X):  # C6 (2,2,1) exception removed
        v = law_b5(R, X)
        if R >= 5 and X == (2, 2, 1): return 2 * (R % 2)
        return v
    def t3(R, X):  # C8 (2,2,1^r) -> 1
        v = law_b5(R, X)
        if R >= 5 and X.count(2) == 2 and len(X) >= 4 and set(X) <= {1, 2}: return 1
        return v
    def t4(R, X):  # C9 (3,1^r) -> 1
        v = law_b5(R, X)
        if R >= 5 and X[0] == 3 and set(X[1:]) <= {1} and len(X) >= 3: return 1
        return v
    def t5(R, X):  # C10 (2,1^r) -> 2p
        v = law_b5(R, X)
        if R >= 5 and X[0] == 2 and set(X[1:]) <= {1} and len(X) >= 4: return 2 * (R % 2)
        return v
    def t6(R, X):  # R=4 edge all-ones -> 0
        if R == 4: return 0
        return law_b5(R, X)
    def t7(R, X):  # R=3 edge -> 0
        if R == 3: return 0
        return law_b5(R, X)
    def t8(R, X):  # C2 all>=3 -> 0
        v = law_b5(R, X)
        if R >= 5 and all(x >= 3 for x in X): return 0
        return v
    import types
    src = open("engine.py").read().replace("opts.add(1 ^ H(R - 1, X, z - 1))",
                                           "opts.add(H(R - 1, X, z - 1))")
    mod = types.ModuleType("engine_t9"); exec(compile(src, "engine_t9", "exec"), mod.__dict__)
    def count_bad(law, k=5, smax=12, eng=H):
        bad = 0
        for s in range(1, smax + 1):
            for X in partitions(s):
                for R in range(1, s + 1):
                    if eng(R, X, R - k) != law(R, X): bad += 1
        return bad
    for name, law in [("t1 C3-2^c2=1", t1), ("t2 C6-exc-removed", t2),
                      ("t3 C8-(2,2,1^r)=1", t3), ("t4 C9-(3,1^r)=1", t4),
                      ("t5 C10-(2,1^r)=2p", t5), ("t6 R4-allones=0", t6),
                      ("t7 R3-edge=0", t7), ("t8 C2-all>=3=0", t8)]:
        b = count_bad(law)
        det = "DETECTED" if b > 0 else "MISSED"
        print(f"[TAMPER] {name}: bad={b} -> {det}")
        if b == 0: FAIL.append(f"TAMPER {name}")
    b = count_bad(law_b5, eng=mod.H)
    det = "DETECTED" if b > 0 else "MISSED"
    print(f"[TAMPER] t9 engine-C-noXOR: bad={b} -> {det}")
    if b == 0: FAIL.append("TAMPER t9")

def main():
    eng_sha = hashlib.sha256(open("engine.py", "rb").read()).hexdigest()
    print(f"engine.py sha256 = {eng_sha}")
    assert eng_sha == "952fcdae9f1969326d0be261e4ceb8dfef21f2ae578ef74257ab838dc89f8248", "engine pin mismatch"
    print("[PIN] engine.py = 952fcdae... OK (same blob as band234-ladder / dstab / twos-chain / threes-chain / grand-maxtoken / grand-unified / antiov kits)")
    t1c = census(5, law_b5, SMAX, "V1")
    edge_cells()
    sig_consistency(12)
    class_probes()
    tamper()
    print()
    if FAIL:
        print(f"RESULT: FAIL ({FAIL})")
        sys.exit(1)
    print(f"RESULT: ALL PASS (V1 {t1c} theorem census cells, V2 edges, V3 SIG(5), V4 class probes, TAMPER 9/9)")

if __name__ == "__main__":
    main()
