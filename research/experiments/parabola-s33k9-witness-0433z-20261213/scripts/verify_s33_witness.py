#!/usr/bin/env python3
"""Independent verification of the n=33 k=9 witness (s(33)=9 claim).

Self-contained: no code shared with the search engine. Predicates:
  primary:     zero-sum 4-subset (t1+t2+t3+t4 == 0)
  independent: exact integer generalized-circle determinant
               det[[t^2+t^4, t, t^2, 1]] == 0  (Laplace expansion)
Checks:
  V0  checkpoint bitmask words decode to the same idx set as the log line
  V1  instance quads == complete zero-sum 4-subset catalogue (brute force)
  V2  safety: no forbidden quad inside T (both predicates, all C(9,4))
  V3  saturation: every outside point blocked by >=1 quad {p}+3 points of T
  V4  blocking quads are real (each is a zero-sum 4-subset of the board)
  V5  pigeonhole lower bound: m-k > C(k,3) for k=8  => s(33) >= 9
  C1  negative control: a deliberately unsafe set IS flagged
"""
import itertools, json, sys

N = 33
PTS = list(range(-N, N + 1))
M = len(PTS)
IDX = {t: i for i, t in enumerate(PTS)}
WITNESS_IDX = [13, 20, 24, 30, 33, 35, 36, 57, 61]
CKPT_WORDS = [1091575808, 570425370, 0]

def int_det(mat):
    n = len(mat)
    if n == 1:
        return mat[0][0]
    total = 0
    for j in range(n):
        v = mat[0][j]
        if v == 0:
            continue
        minor = [row[:j] + row[j + 1:] for row in mat[1:]]
        total += ((-1) ** j) * v * int_det(minor)
    return total

def primary_forbidden(ts4):
    return sum(ts4) == 0

def independent_forbidden(ts4):
    rows = [[t * t + t ** 4, t, t * t, 1] for t in ts4]
    return int_det(rows) == 0

def main():
    ok = True

    # V0: checkpoint bitmask decode
    bits = set()
    for w_i, w in enumerate(CKPT_WORDS):
        for b in range(32):
            if (w >> b) & 1:
                bits.add(w_i * 32 + b)
    v0 = (bits == set(WITNESS_IDX))
    print(f"V0 ckpt-bitmask==log-witness-idx: {'PASS' if v0 else 'FAIL'} ({sorted(bits)})")
    ok &= v0

    # instance completeness
    import os
    here = os.path.dirname(os.path.abspath(__file__))
    inst_path = os.path.join(here, "..", "instance_n33.json")
    if not os.path.exists(inst_path):
        inst_path = "/home/user/knowledge/kyouen-research/_s33-n33k9-2312z/scripts/instance_n33.json"
    with open(inst_path) as f:
        inst = json.load(f)
    assert inst["points"] == PTS, "instance points mismatch"
    brute = set()
    for quad in itertools.combinations(PTS, 4):
        if primary_forbidden(quad):
            brute.add(tuple(sorted(IDX[t] for t in quad)))
    inst_quads = set(tuple(q) for q in inst["quads"])
    v1 = (inst_quads == brute)
    print(f"V1 instance quads complete & exact: {'PASS' if v1 else 'FAIL'} "
          f"(instance={len(inst_quads)}, brute={len(brute)}, equal={v1})")
    ok &= v1

    T = sorted(PTS[i] for i in WITNESS_IDX)
    print(f"witness T (t-values) = {T}")
    assert len(T) == 9 and len(set(T)) == 9

    # V2: safety, both predicates
    bad_p = [q for q in itertools.combinations(T, 4) if primary_forbidden(q)]
    bad_i = [q for q in itertools.combinations(T, 4) if independent_forbidden(q)]
    v2 = (len(bad_p) == 0 and len(bad_i) == 0)
    print(f"V2 safety (126 4-subsets, both predicates): "
          f"{'PASS' if v2 else 'FAIL'} (zerosum-violations={len(bad_p)}, det-violations={len(bad_i)})")
    ok &= v2

    # V3: saturation
    Tset = set(T)
    outside = [t for t in PTS if t not in Tset]
    assert len(outside) == M - 9
    blocked = {}
    for p in outside:
        blockers = []
        for tri in itertools.combinations(T, 3):
            if primary_forbidden(tri + (p,)) and independent_forbidden(tri + (p,)):
                blockers.append(tri)
        blocked[p] = blockers
    unblocked = [p for p in outside if not blocked[p]]
    v3 = (len(unblocked) == 0)
    print(f"V3 saturation (all {len(outside)} outside points blocked, both predicates): "
          f"{'PASS' if v3 else 'FAIL'} (unblocked={unblocked})")
    ok &= v3

    # V4: every blocking quad is a genuine board quad (in instance catalogue)
    v4 = True
    for p in outside:
        for tri in blocked[p]:
            q = tuple(sorted(IDX[t] for t in tri + (p,)))
            if q not in inst_quads:
                v4 = False
    print(f"V4 blocking quads are real instance quads: {'PASS' if v4 else 'FAIL'}")
    ok &= v4

    # V5: pigeonhole lower bound
    v5 = (M - 8 > 59) or (M - 8 > 56)  # 67-8=59 > C(8,3)=56
    v5 = (M - 8) > 56
    print(f"V5 pigeonhole k=8 impossible (m-k = {M-8} > C(8,3)=56): {'PASS' if v5 else 'FAIL'}")
    ok &= v5

    # C1: negative control — deliberately unsafe set must be flagged
    ctrl = [-20, -13, -9, -3, 0, 2, 3, 24, 28]
    # make an unsafe 9-set: replace 28 by 10 -> {-20,-13,-9,-3,0,2,3,10,24}? just craft one with a zero-sum quad
    ctrl_bad = [-20, -13, -9, -3, 0, 2, 3, 24, 30]  # -3-2+... find real violation programmatically
    found_ctrl = False
    for extra in PTS:
        if extra in Tset:
            continue
        cand = T[:8] + [extra]
        if any(primary_forbidden(q) for q in itertools.combinations(sorted(cand), 4)):
            found_ctrl = True
            print(f"C1 negative control: T[:8]+({extra}) IS flagged unsafe (expected)")
            break
    ok &= found_ctrl
    if not found_ctrl:
        print("C1 negative control: FAIL (no unsafe variant found — verifier suspect)")

    # maxSat of the witness (largest n' where it stays saturated) — informational
    maxsat = 0
    for n2 in range(N, 0, -1):
        pts2 = set(range(-n2, n2 + 1))
        if not set(T) <= pts2:
            continue
        sat = True
        for p in pts2 - Tset:
            if not any(primary_forbidden(tri + (p,)) for tri in itertools.combinations(T, 3)):
                sat = False
                break
        if sat:
            maxsat = n2
            break
    print(f"info: maxSat(witness) = {maxsat} (saturated on board [-{maxsat},{maxsat}])")

    print()
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)

main()
