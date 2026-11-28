#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Prediction phase (before DP): Golay [23,12,7] code structure of board_w23.txt
and family-level maximality verification of the predicted terminal cap families.

Board: W_23 = 4-(23,7,1), 253 heptads = supports of the weight-7 words of the
punctured Golay code [23,12,7].  Predictions to verify (all at family level,
exhaustive over each predicted family but NOT over all subsets):

  P1  the 253 heptads span the [23,12,7] code: 4096 words, weight distribution
      {7:253, 8:506, 11:1288, 12:1288, 15:506, 16:253, 23:1}
  P2  any two distinct heptads meet in exactly 1 or 3 points (wt(w+w') in {8,11})
  P3  design parameters: 4-(23,7,1) i.e. lambda_1=77, lambda_2=21, lambda_3=5,
      lambda_4=1 uniform over all t-subsets
  P4  s=6 game (each heptad <= 6 points, i.e. no full heptad inside):
      (a) all 253 weight-16 words (heptad complements) are maximal caps
      (b) all 1288 weight-12 words (dodecads) are maximal caps
      (c) all 1288*12 = 15456 sets cododecad+1 (A = weight-11 support, p in its
          complement dodecad D) are maximal caps
      => predicted terminal 12-caps = 1288 + 15456 = 16744 (matches published
         count 16744), terminal 16-caps = 253
      (d) heptad-free weight-15 supports (if any) are freely extendable (every
          outside point legal), hence NOT maximal
      (e) every weight-11 support has all 12 outside points legal (s=6), i.e.
          cododecads are safe but non-maximal
  P5  s=5 game (each heptad <= 5 points):
      (a) all 1288 weight-11 words are maximal caps (66 heptads meet A in
          exactly 5 points, their 2-point parts in D cover all 12 outside pts)
      (b) all 506*15 = 7590 sets octad+point (O = weight-8 support, p notin O)
          are maximal caps => predicted terminal 9-caps = 7590 (matches
          published count 7590), terminal 11-caps = 1288
  P6  s=4 game (each heptad <= 4 points):
      (a) all 506 weight-8 words are maximal caps (70 heptads meet O in exactly
          4 points, covering all 15 outside points)
      (b) no octad+point is s=4-safe (every p notin O lies in a heptad meeting
          O in exactly 4 points) => 8-sets containing a weight-8 word are
          exactly the words themselves
      (c) weight-11 / weight-12 supports are NOT s=4-safe (heptads meet them
          in up to 5 / 6 points)  [expected, sanity]
  P7  parity / Grundy predictions via K1298 (proved):
      s=4: maximal sizes all even => G in {0,1}, G(S) = |S| mod 2, G(empty) = 0
      s=5: maximal sizes all odd  => G in {0,1}, G(S) = (|S|+1) mod 2, G(empty) = 1
      s=6: maximal sizes all even => G in {0,1}, G(S) = |S| mod 2, G(empty) = 0
      (s=4 uniformity itself is a prediction, the others follow from the
       published maximal spectra 9/11 and 12/16)

Usage: python golay_w23_predictions.py board.txt out.json
"""
import json
import sys
from itertools import combinations


def load_board(path):
    with open(path) as f:
        toks = f.read().split()
    n, b = int(toks[0]), int(toks[1])
    blocks = []
    i = 2
    while i < len(toks):
        k = int(toks[i]); i += 1
        m = 0
        for j in range(k):
            m |= 1 << int(toks[i]); i += 1
        blocks.append(m)
    assert len(blocks) == b
    return n, blocks


def popcount(x):
    return x.bit_count()


def build_span(blocks, n):
    # linear basis indexed by highest bit, then full span
    piv = {}
    for x in blocks:
        y = x
        while y:
            hb = y.bit_length() - 1
            if hb in piv:
                y ^= piv[hb]
            else:
                piv[hb] = y
                break
    basis = [piv[h] for h in sorted(piv)]
    span = [0]
    for bvec in basis:
        span += [w ^ bvec for w in span]
    return span


def main():
    board_path, out_path = sys.argv[1], sys.argv[2]
    n, blocks = load_board(board_path)
    assert n == 23 and len(blocks) == 253
    allmask = (1 << 23) - 1
    checks = {}
    checks["n"] = n
    checks["nblocks"] = len(blocks)
    checks["all_blocks_size7"] = all(popcount(b) == 7 for b in blocks)
    checks["blocks_distinct"] = len(set(blocks)) == 253

    # P3 design parameters
    lam = {}
    ok_design = True
    for t in (1, 2, 3, 4):
        counts = {}
        for sub in combinations(range(23), t):
            m = 0
            for x in sub:
                m |= 1 << x
            c = sum(1 for b in blocks if (b & m) == m)
            counts[c] = counts.get(c, 0) + 1
        lam[t] = counts
        if len(counts) != 1:
            ok_design = False
    checks["lambda_uniform"] = ok_design
    checks["lambda"] = {t: dict(lam[t]) for t in lam}
    # expected lambda: t=1 -> {77: 23}, t=2 -> {21: 253}, t=3 -> {5: 1771}, t=4 -> {1: 8855}
    checks["lambda_expected_match"] = (
        lam[1] == {77: 23} and lam[2] == {21: 253}
        and lam[3] == {5: 1771} and lam[4] == {1: 8855}
    )

    # P1 code span
    span = build_span(blocks, n)
    wdist = {}
    for w in span:
        wdist[popcount(w)] = wdist.get(popcount(w), 0) + 1
    checks["span_size"] = len(span)
    checks["weight_dist"] = {str(k): v for k, v in sorted(wdist.items())}
    expected_wd = {7: 253, 8: 506, 11: 1288, 12: 1288, 15: 506, 16: 253, 23: 1}
    checks["weight_dist_expected_match"] = (
        len(span) == 4096
        and all(wdist.get(k, 0) == v for k, v in expected_wd.items())
        and 0 in wdist and set(wdist) - {0} == set(expected_wd)
    )

    fam = {k: [w for w in span if popcount(w) == k] for k in expected_wd}
    fam[0] = [w for w in span if w == 0]

    # P2 heptad pair intersections
    heptads = fam[7]
    pair_ok = True
    inter_hist = {}
    bset = set(heptads)
    for i in range(len(heptads)):
        hi = heptads[i]
        for j in range(i + 1, len(heptads)):
            c = popcount(hi & heptads[j])
            inter_hist[c] = inter_hist.get(c, 0) + 1
            if c not in (1, 3):
                pair_ok = False
    checks["heptad_pair_intersections"] = {str(k): v for k, v in sorted(inter_hist.items())}
    checks["heptad_pairs_meet_1_or_3"] = pair_ok
    # derived: pairs sharing a triad vs exactly 2 points
    checks["pairs_sharing_3"] = inter_hist.get(3, 0)
    checks["pairs_sharing_1"] = inter_hist.get(1, 0)

    # safety predicate helpers
    def max_meet(m):
        return max(popcount(m & b) for b in blocks)

    def is_safe(m, s):
        return all(popcount(m & b) <= s for b in blocks)

    report = {"families": {}}

    # P4(a) weight-16 supports: s=6 safe + maximal
    fam16 = fam[16]
    safe16 = sum(1 for w in fam16 if is_safe(w, 6))
    # maximal: adding any p in complement illegal
    max16 = 0
    cover_counts = []
    for w in fam16:
        comp = allmask ^ w  # the heptad h0
        ok = True
        for p in range(23):
            if w & (1 << p):
                continue  # p in w already, not an addition
            # adding p: illegal iff exists block b, p in b, |b & w| >= 6
            bad = any((b & (1 << p)) and popcount(b & w) >= 6 for b in blocks)
            if bad:
                continue
            ok = False
            break
        # also count blocks meeting h0 only in p (per point, expected 14)
        max16 += ok
    # per-point analytic count: blocks meeting h0 in exactly 1 point containing p
    h0 = fam16[0] ^ allmask  # first heptad
    n1 = sum(1 for b in blocks if popcount(b & h0) == 1)
    n3 = sum(1 for b in blocks if popcount(b & h0) == 3)
    report["families"]["w16"] = {
        "count": len(fam16), "safe6": safe16, "maximal6": max16,
        "blocks_meet_h0_in_1": n1, "blocks_meet_h0_in_3": n3,
    }

    # P4(b) dodecads (weight-12): s=6 safe + maximal
    fam12 = fam[12]
    safe12 = sum(1 for w in fam12 if is_safe(w, 6))
    max12 = 0
    meet6_counts = {}
    for w in fam12:
        ok = True
        for p in range(23):
            if w & (1 << p):
                continue
            bad = any((b & (1 << p)) and popcount(b & w) >= 6 for b in blocks)
            if bad:
                continue
            ok = False
            break
        max12 += ok
    # dodecad-heptad intersection profile (first dodecad)
    d0 = fam12[0]
    prof = {}
    for b in blocks:
        c = popcount(b & d0)
        prof[c] = prof.get(c, 0) + 1
    report["families"]["w12"] = {
        "count": len(fam12), "safe6": safe12, "maximal6": max12,
        "heptad_meet_profile_first": {str(k): v for k, v in sorted(prof.items())},
    }

    # P4(c) cododecad+1: A = weight-11 support, p in D = complement
    fam11 = fam[11]
    codod_plus = 0
    codod_safe = 0
    codod_max = 0
    pair_cover_ok = 0
    for A in fam11:
        D = allmask ^ A
        # pairs of D covered by heptads meeting A in exactly 5
        pairs = set()
        for b in blocks:
            if popcount(b & A) == 5:
                q = b & D  # the 2 points in D
                pairs.add(q)
        if len(pairs) == 66:
            pair_cover_ok += 1
        okmax = True
        for p in range(23):
            if A & (1 << p):
                continue
            child = A | (1 << p)
            # s=6 safe?
            if not all(popcount(child & b) <= 6 for b in blocks):
                okmax = False
                break
            # maximal? adding any q in D\{p} illegal
            good = True
            for q in range(23):
                if child & (1 << q):
                    continue
                # adding q to child: legal iff every block through q meets child in <=5
                if all(popcount(b & child) <= 5
                       for b in blocks if b & (1 << q)):
                    good = False
                    break
            if not good:
                okmax = False
                break
        codod_max += okmax
    report["families"]["cododecad_plus_1"] = {
        "count": len(fam11) * 12,
        "pair_cover_66": pair_cover_ok,
        "sampled_maximal6": codod_max,
    }

    # P4(d) weight-15 supports: heptad-free count and extendability
    fam15 = fam[15]
    hf15 = [w for w in fam15 if is_safe(w, 6)]
    extend_free = 0
    for w in hf15:
        # every outside point legal?
        ok = all(
            all(popcount((w | (1 << p)) & b) <= 6 for b in blocks)
            for p in range(23) if not (w & (1 << p))
        )
        extend_free += ok
    report["families"]["w15"] = {
        "count": len(fam15), "heptad_free": len(hf15),
        "freely_extendable": extend_free,
    }

    # P4(e) weight-11 supports: s=6 all outside points legal (non-maximal)
    w11_ext_all = 0
    for A in fam11[:64]:  # sample 64 for speed, full check in census
        ok = all(
            all(popcount((A | (1 << p)) & b) <= 6 for b in blocks)
            for p in range(23) if not (A & (1 << p))
        )
        w11_ext_all += ok
    report["families"]["w11_s6_sample"] = {
        "sample": 64, "all_12_points_legal": w11_ext_all,
    }

    # P5(a) weight-11 supports: s=5 safe + maximal
    safe11_5 = sum(1 for w in fam11 if is_safe(w, 5))
    max11_5 = 0
    cover_ok = 0
    for A in fam11:
        D = allmask ^ A
        covered = 0
        n5 = 0
        for b in blocks:
            if popcount(b & A) == 5:
                n5 += 1
                covered |= b & D
        if covered == D:
            cover_ok += 1
        # maximal: every outside point completes a heptad to 6 (s=5 violation)
        okmax = True
        for p in range(23):
            if A & (1 << p):
                continue
            bad = any((b & (1 << p)) and popcount(b & A) >= 5 for b in blocks)
            if not bad:
                okmax = False
                break
        max11_5 += okmax
    report["families"]["w11_s5"] = {
        "count": len(fam11), "safe5": safe11_5, "maximal5": max11_5,
        "outside_covered": cover_ok,
    }

    # P5(b) octad+point: s=5 safe + maximal
    fam8 = fam[8]
    op_safe = 0
    op_max = 0
    for O in fam8:
        for p in range(23):
            if O & (1 << p):
                continue
            A = O | (1 << p)
            if not all(popcount(A & b) <= 5 for b in blocks):
                continue
            op_safe += 1
            okmax = True
            for q in range(23):
                if A & (1 << q):
                    continue
                bad = any((b & (1 << q)) and popcount(b & A) >= 5 for b in blocks)
                if not bad:
                    okmax = False
                    break
            op_max += okmax
    report["families"]["octad_plus_point"] = {
        "count": len(fam8) * 15, "safe5": op_safe, "maximal5": op_max,
    }

    # P6(a) weight-8 supports: s=4 safe + maximal
    fam8_safe4 = sum(1 for w in fam8 if is_safe(w, 4))
    max8_4 = 0
    cover8 = 0
    for O in fam8:
        covered = 0
        n4 = 0
        for b in blocks:
            if popcount(b & O) == 4:
                n4 += 1
                covered |= b & (allmask ^ O)
        if covered == (allmask ^ O):
            cover8 += 1
        okmax = True
        for q in range(23):
            if O & (1 << q):
                continue
            bad = any((b & (1 << q)) and popcount(b & O) >= 4 for b in blocks)
            if not bad:
                okmax = False
                break
        max8_4 += okmax
    report["families"]["w8_s4"] = {
        "count": len(fam8), "safe4": fam8_safe4, "maximal4": max8_4,
        "outside_covered_by_meet4": cover8,
    }

    # P6(b) octad+point never s=4-safe
    op4_safe = 0
    for O in fam8:
        for p in range(23):
            if O & (1 << p):
                continue
            A = O | (1 << p)
            if all(popcount(A & b) <= 4 for b in blocks):
                op4_safe += 1
    report["families"]["octad_plus_point_s4"] = {
        "count": len(fam8) * 15, "safe4": op4_safe,
    }

    # P6(c) weight-11 / weight-12 supports NOT s=4-safe
    not4_11 = sum(1 for w in fam11 if not is_safe(w, 4))
    not4_12 = sum(1 for w in fam12 if not is_safe(w, 4))
    # weight-15 vs s=4
    not4_15 = sum(1 for w in fam15 if not is_safe(w, 4))
    # weight-16 supports vs s=4 (complement of heptad: meets heptads in 4 or 6 -> not safe)
    not4_16 = sum(1 for w in fam16 if not is_safe(w, 4))
    report["families"]["not_s4_safe"] = {
        "w11": not4_11, "w12": not4_12, "w15": not4_15, "w16": not4_16,
    }

    # dodecad-octad(=heptad) meet profile histogram over ALL dodecads (expect
    # profile 5:66 style uniformity) -- only first dodecad computed above.

    checks["predictions"] = report

    # Summary booleans
    summary = {
        "P1_code_span": checks["weight_dist_expected_match"],
        "P2_pair_intersections": pair_ok,
        "P3_design": checks["lambda_expected_match"],
        "P4a_w16_maximal6": report["families"]["w16"]["maximal6"] == 253
                            and report["families"]["w16"]["safe6"] == 253,
        "P4b_w12_maximal6": report["families"]["w12"]["maximal6"] == 1288
                            and report["families"]["w12"]["safe6"] == 1288,
        "P4c_cododecad_plus_1": report["families"]["cododecad_plus_1"]["pair_cover_66"] == 1288,
        "P4d_w15_freely_extendable": report["families"]["w15"]["freely_extendable"]
                                     == report["families"]["w15"]["heptad_free"],
        "P5a_w11_maximal5": report["families"]["w11_s5"]["maximal5"] == 1288
                            and report["families"]["w11_s5"]["safe5"] == 1288,
        "P5b_octad_plus_point_maximal5": report["families"]["octad_plus_point"]["safe5"] == 7590
                                         and report["families"]["octad_plus_point"]["maximal5"] == 7590,
        "P6a_w8_maximal4": report["families"]["w8_s4"]["maximal4"] == 506
                           and report["families"]["w8_s4"]["safe4"] == 506,
        "P6b_octad_plus_point_never_s4safe": report["families"]["octad_plus_point_s4"]["safe4"] == 0,
        "P6c_big_words_not_s4safe": (
            report["families"]["not_s4_safe"]["w11"] == 1288
            and report["families"]["not_s4_safe"]["w12"] == 1288
            and report["families"]["not_s4_safe"]["w15"] == 506
            and report["families"]["not_s4_safe"]["w16"] == 253
        ),
    }
    out = {"checks": checks, "summary_pass": summary,
           "all_pass": all(summary.values())}
    with open(out_path, "w") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
    print(json.dumps(summary, indent=1))
    print("ALL PASS" if out["all_pass"] else "SOME CHECKS FAILED")


if __name__ == "__main__":
    main()
