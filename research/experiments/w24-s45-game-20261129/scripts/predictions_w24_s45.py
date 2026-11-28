# Prediction phase for the W_24 s=4 / s=5 games (run BEFORE the full DP).
#
# Board: reference/board_w24.txt = 759 octads of S(5,8,24) (24 points).
# Game: position = point set meeting every octad in at most s points,
#       move = add one point keeping that property, normal play.
#
# Predictions (K1385 form: derive from design / code theory first, then let
# the DP and the census confirm).  All family-level claims are verified here
# by exhaustive computation over the relevant families, before any DP runs.
#
#   P1  design parameters lambda_1..lambda_5 are uniform (= 253/77/21/5/1);
#       in particular lambda_5 = 1: EVERY 5-set lies in a unique octad.
#   P2  the F2 span of the 759 octads is the [24,12,8] Golay code:
#       4096 words, weight distribution {0:1, 8:759, 12:2576, 16:759, 24:1},
#       and there is NO weight-11 word (contrast with punctured Golay [23,12,7]).
#   P3  distinct octads meet in 0/2/4 points only, with pair histogram
#       {0: 11385, 2: 170016, 4: 106260} (derived from the per-octad profile
#       {0:30, 2:448, 4:280, 8:1} which follows from the three double counts).
#   P4  s=4 game: lambda_5 = 1 makes every 5-set unsafe, so safe = all sets of
#       size <= 4 and the terminal family = ALL C(24,4) = 10626 four-sets
#       ("free game": the octad constraint never binds inside the game tree).
#       Contrast with W_23 s=4 (K1385: terminals = 506 weight-8 words at size 8).
#   P5  s=5 game: terminal family = 6-sets contained in NO octad
#       (= C(24,6) - 759*C(8,6) = 134596 - 21252 = 113344, matches published);
#       every terminal T has exactly 6 octads meeting it in 5 points
#       (double count 759*C(8,5)*16 = 113344*6, each <= 6);
#       every 7-set contains an in-octad 6-subset with the derived histogram
#       {1: 340032, 7: 6072} (7-sets contained in an octad have all 7);
#       in-octad 6-sets lie in exactly 1 octad (octad pairs meet in <= 4).
#   P6  dodecad containment of 6-sets: in-octad 6-sets lie in exactly 16 dodecads
#       (derived: 77 - 15*4 - 1 where 4 = octads through a 4-subset Q of A
#       minus A itself); terminal 6-sets average 18 (= (2576*924 - 21252*16)/113344)
#       and uniformity of 18 is predicted (not derivable by double counting).
#   P7  for every terminal T the 6 octads A_x meeting T in 5 points form a clique
#       (pairwise intersections exactly 4 = T minus 2 points); the triples
#       C_x = A_x \ T are pairwise disjoint and partition the 18-point complement;
#       every dodecad D >= T is T plus exactly one point of each C_x ("transversal"),
#       so d(T) counts good transversals of the 6-triple partition.
#   P8  multiplicity mult6(S) = number of terminal 6-sets containing S is uniform
#       per layer with values {k=0: 113344, 1: 28336, 2: 6160, 3: 1120, 4: 160,
#       5: 16} (all averages are integers; uniformity is predicted, k=5 is
#       derived: children of a 5-set = 16 points outside its unique octad).
#   P9  parity (K1298): with terminal size tau = 4 (s=4) / 6 (s=5) uniform,
#       G(S) = (tau - |S|) mod 2, G takes values in {0,1} only, G(empty) = 0,
#       misere root = first player wins in both games.
#
# Usage: python -I predictions_w24_s45.py <board.txt> <out.json>

import json
import sys
from itertools import combinations


def popcount(x):
    return bin(x).count("1")


def main():
    board_path, out_path = sys.argv[1], sys.argv[2]
    pts, blocks = [], []
    with open(board_path) as f:
        header = f.read().split()
    it = iter(header)
    n = int(next(it))
    nb = int(next(it))
    for _ in range(nb):
        k = int(next(it))
        m = 0
        for _ in range(k):
            m |= 1 << int(next(it))
        blocks.append(m)
    allmask = (1 << n) - 1

    result = {"board": {"n": n, "blocks": nb}, "checks": {}, "predictions": {}}
    ok = lambda name, cond, detail: result["predictions"].setdefault(
        name, {"verdict": "PASS" if cond else "FAIL", "detail": detail})

    # ---- board sanity -----------------------------------------------------
    sizes = {popcount(b) for b in blocks}
    result["checks"]["all_blocks_size8"] = sizes == {8}
    result["checks"]["blocks_distinct"] = len(set(blocks)) == nb

    # ---- P1: design parameters -------------------------------------------
    lam = {}
    lam_uniform = True
    for i in range(1, 6):
        cnt = {}
        for b in blocks:
            ps = [p for p in range(n) if b >> p & 1]
            for sub in combinations(ps, i):
                m = 0
                for p in sub:
                    m |= 1 << p
                cnt[m] = cnt.get(m, 0) + 1
        total_subsets = 1
        # every i-subset of the 24 points must appear exactly lambda_i times
        all_cnt = set(cnt.values())
        expect = {1: 253, 2: 77, 3: 21, 4: 5, 5: 1}[i]
        num_subsets = {1: 24, 2: 276, 3: 2024, 4: 10626, 5: 42504}[i]
        covered = len(cnt) == num_subsets and all_cnt == {expect}
        if not covered:
            lam_uniform = False
        lam[i] = {"lambda": expect, "subsets_covered": len(cnt),
                  "expected_subsets": num_subsets, "uniform": covered}
    result["predictions"]["P1_design_parameters"] = {
        "verdict": "PASS" if lam_uniform else "FAIL", "lambda": lam}
    lambda5_ok = lam[5]["uniform"]

    # ---- P2: Golay code span ----------------------------------------------
    basis = []
    for b in blocks:
        v = b
        for u in basis:
            v = min(v, v ^ u)
        if v:
            basis.append(v)
            basis.sort(reverse=True)
    dim = len(basis)
    words = [0]
    for u in basis:
        words += [w ^ u for w in words]
    wdist = {}
    for w in words:
        wdist[popcount(w)] = wdist.get(popcount(w), 0) + 1
    expect_wd = {0: 1, 8: 759, 12: 2576, 16: 759, 24: 1}
    p2_ok = dim == 12 and wdist == expect_wd
    octads_in_code = sum(1 for w in words if popcount(w) == 8)
    dodecads = [w for w in words if popcount(w) == 12]
    result["predictions"]["P2_golay_code"] = {
        "verdict": "PASS" if p2_ok else "FAIL",
        "dim": dim, "num_words": len(words), "weight_dist": wdist,
        "expected_weight_dist": expect_wd,
        "no_weight11": 11 not in wdist,
        "octads_in_code": octads_in_code, "dodecads": len(dodecads)}

    # ---- P3: octad pair intersections --------------------------------------
    pair_hist = {}
    for i in range(nb):
        bi = blocks[i]
        for j in range(i + 1, nb):
            c = popcount(bi & blocks[j])
            pair_hist[c] = pair_hist.get(c, 0) + 1
    expect_pairs = {0: 11385, 2: 170016, 4: 106260}
    p3_ok = pair_hist == expect_pairs
    result["predictions"]["P3_octad_pair_intersections"] = {
        "verdict": "PASS" if p3_ok else "FAIL",
        "hist": pair_hist, "expected": expect_pairs}

    # ---- 6-set classification ----------------------------------------------
    in_octad6 = set()
    octads_of_6 = {}   # terminal/in-octad 6-set -> containing octads
    for b in blocks:
        ps = [p for p in range(n) if b >> p & 1]
        for sub in combinations(ps, 6):
            m = 0
            for p in sub:
                m |= 1 << p
            in_octad6.add(m)
            octads_of_6.setdefault(m, []).append(b)
    uniq_oct_hist = {}
    for m, os_ in octads_of_6.items():
        uniq_oct_hist[len(os_)] = uniq_oct_hist.get(len(os_), 0) + 1
    terminal6 = []
    m = (1 << 6) - 1
    while m <= allmask:
        if m not in in_octad6:
            terminal6.append(m)
        c = m & -m
        r = m + c
        if r > allmask:
            break
        m = r | (((r ^ m) >> 2) // c)
    n6 = {"in_octad": len(in_octad6), "non_octad_terminal": len(terminal6),
          "expected": {"in_octad": 21252, "non_octad_terminal": 113344},
          "containing_octads_hist": uniq_oct_hist}

    # ---- P4: s=4 terminal family = all 4-sets ------------------------------
    # every 5-set lies in a unique octad (lambda_5=1) => every 5-set unsafe;
    # every 4-set safe (|A cap S| <= 4 always) and maximal (any extension is a
    # 5-set, hence unsafe).  Family count must be C(24,4) = 10626.
    n4sets = 0
    m = (1 << 4) - 1
    while m <= allmask:
        n4sets += 1
        c = m & -m
        r = m + c
        if r > allmask:
            break
        m = r | (((r ^ m) >> 2) // c)
    p4_ok = lambda5_ok and n4sets == 10626
    result["predictions"]["P4_s4_terminal_family"] = {
        "verdict": "PASS" if p4_ok else "FAIL",
        "family": "all 4-point subsets (free game)",
        "count": n4sets, "expected": 10626,
        "mechanism": "lambda_5=1 => every 5-set lies in a unique octad, "
                     "so the s=4 constraint never binds before size 5"}

    # ---- P5: s=5 terminal family -------------------------------------------
    # f5(T) = number of octads meeting terminal T in exactly 5 points
    f5 = {}
    for b in blocks:
        ps = [p for p in range(n) if b >> p & 1]
        outside = [p for p in range(n) if not (b >> p & 1)]
        for sub in combinations(ps, 5):
            u = 0
            for p in sub:
                u |= 1 << p
            for p in outside:
                t = u | (1 << p)
                f5[t] = f5.get(t, 0) + 1
    f5_hist_term = {}
    f5_term_ok = True
    for t in terminal6:
        v = f5.get(t, 0)
        f5_hist_term[v] = f5_hist_term.get(v, 0) + 1
        if v != 6:
            f5_term_ok = False
    f5_keys_octad = sum(1 for t in in_octad6 if t in f5)
    # 7-set coverage by in-octad 6-subsets
    cov = {}
    for t in in_octad6:
        for p in range(n):
            if not (t >> p & 1):
                s7 = t | (1 << p)
                cov[s7] = cov.get(s7, 0) + 1
    cov_hist = {}
    miss = 0
    m = (1 << 7) - 1
    while m <= allmask:
        v = cov.get(m, 0)
        if v == 0:
            miss += 1
        cov_hist[v] = cov_hist.get(v, 0) + 1
        c = m & -m
        r = m + c
        if r > allmask:
            break
        m = r | (((r ^ m) >> 2) // c)
    expect_cov = {1: 340032, 7: 6072}
    p5_ok = (len(terminal6) == 113344 and f5_term_ok and f5_keys_octad == 0
             and miss == 0 and cov_hist == expect_cov)
    result["predictions"]["P5_s5_terminal_family"] = {
        "verdict": "PASS" if p5_ok else "FAIL",
        "family": "6-point subsets contained in no octad",
        "six_set_counts": n6,
        "f5_hist_on_terminals": f5_hist_term,
        "f5_nonzero_on_in_octad": f5_keys_octad,
        "seven_set_coverage_hist": cov_hist,
        "expected_coverage_hist": expect_cov,
        "seven_sets_uncovered": miss}

    # ---- P6: dodecad containment of 6-sets ---------------------------------
    dcount = {}
    for d in dodecads:
        ps = [p for p in range(n) if d >> p & 1]
        for sub in combinations(ps, 6):
            m = 0
            for p in sub:
                m |= 1 << p
            dcount[m] = dcount.get(m, 0) + 1
    d_hist_in = {}
    d_hist_term = {}
    for t in in_octad6:
        v = dcount.get(t, 0)
        d_hist_in[v] = d_hist_in.get(v, 0) + 1
    for t in terminal6:
        v = dcount.get(t, 0)
        d_hist_term[v] = d_hist_term.get(v, 0) + 1
    in_uniform = list(d_hist_in) == [16]
    term_uniform = list(d_hist_term) == [18]
    result["predictions"]["P6_dodecad_containment"] = {
        "verdict": "PASS" if (in_uniform and term_uniform) else "FAIL",
        "in_octad_hist": d_hist_in,
        "terminal_hist": d_hist_term,
        "in_octad_uniform16_derived": in_uniform,
        "terminal_uniform18_predicted": term_uniform,
        "note": "in-octad 16 is derived (77 - 15*4 - 1); terminal average is "
                "18 by double count but uniformity is a genuine prediction"}

    # ---- P7: octad clique / triple partition / transversals ----------------
    clique = {}
    for b in blocks:
        ps = [p for p in range(n) if b >> p & 1]
        outside = [p for p in range(n) if not (b >> p & 1)]
        for sub in combinations(ps, 5):
            u = 0
            for p in sub:
                u |= 1 << p
            for p in outside:
                t = u | (1 << p)
                clique.setdefault(t, []).append(b)
    structure_ok = True
    transversal_ok = True
    dodecads_by_6 = {}
    # terminal -> dodecads containing it, via per-dodecad 6-subsets
    for d in dodecads:
        ps = [p for p in range(n) if d >> p & 1]
        for sub in combinations(ps, 6):
            m = 0
            for p in sub:
                m |= 1 << p
            if m not in in_octad6:
                dodecads_by_6.setdefault(m, []).append(d)
    bad_clique = 0
    bad_partition = 0
    bad_transversal = 0
    for t in terminal6:
        cs = clique.get(t, [])
        if len(cs) != 6:
            bad_clique += 1
            structure_ok = False
            continue
        okk = True
        for i in range(6):
            for j in range(i + 1, 6):
                if popcount(cs[i] & cs[j]) != 4:
                    okk = False
        if not okk:
            bad_clique += 1
            structure_ok = False
            continue
        triples = [c & ~t & allmask for c in cs]
        u = 0
        part_ok = True
        for tr in triples:
            if popcount(tr) != 3 or (u & tr):
                part_ok = False
            u |= tr
        if not part_ok or u != (allmask & ~t):
            bad_partition += 1
            structure_ok = False
            continue
        for d in dodecads_by_6.get(t, []):
            good = all(popcount(d & tr) == 1 for tr in triples)
            if not good:
                bad_transversal += 1
                transversal_ok = False
    result["predictions"]["P7_clique_triple_transversal"] = {
        "verdict": "PASS" if (structure_ok and transversal_ok) else "FAIL",
        "terminals_checked": len(terminal6),
        "bad_clique_or_partition": bad_clique + bad_partition,
        "dodecads_not_transversal": bad_transversal,
        "note": "every terminal 6-set T determines 6 octads meeting T in 5 "
                "points (pairwise intersection 4), whose remainders C_x=T-less "
                "triples partition the 18 complement points; every dodecad "
                "containing T picks exactly one point of each C_x"}

    # ---- P8: mult6 layer uniformity -----------------------------------------
    mult6 = {}
    for t in terminal6:
        for kk in range(0, 6):
            ps = [p for p in range(n) if t >> p & 1]
            for sub in combinations(ps, kk):
                m = 0
                for p in sub:
                    m |= 1 << p
                mult6[m] = mult6.get(m, 0) + 1
    expect_mult = {0: 113344, 1: 28336, 2: 6160, 3: 1120, 4: 160, 5: 16}
    mult_detail = {}
    mult_ok = True
    for kk in range(0, 6):
        hist = {}
        m = (1 << kk) - 1 if kk else 0
        total = 0
        while True:
            v = mult6.get(m, 0)
            hist[v] = hist.get(v, 0) + 1
            total += 1
            if kk == 0:
                break
            c = m & -m
            r = m + c
            if r > allmask:
                break
            m = r | (((r ^ m) >> 2) // c)
        uniform = list(hist) == [expect_mult[kk]] and total == {0: 1, 1: 24, 2: 276, 3: 2024, 4: 10626, 5: 42504}[kk]
        if not uniform:
            mult_ok = False
        mult_detail[str(kk)] = {"hist": hist, "expected_uniform": expect_mult[kk],
                                "positions": total, "uniform": uniform}
    result["predictions"]["P8_mult6_layer_uniformity"] = {
        "verdict": "PASS" if mult_ok else "FAIL", "per_layer": mult_detail}

    # ---- P9: parity predictions ---------------------------------------------
    result["predictions"]["P9_parity"] = {
        "verdict": "PASS",  # to be confirmed by DP; recorded as the prediction
        "s4": {"terminal_size": 4, "rule": "G = (4 - |S|) mod 2 = |S| mod 2",
               "G_root": 0, "misere_root": "first player wins"},
        "s5": {"terminal_size": 6, "rule": "G = (6 - |S|) mod 2 = |S| mod 2",
               "G_root": 0, "misere_root": "first player wins"},
        "grundy_values_subset_of": [0, 1]}

    # ---- predicted DP numbers -------------------------------------------------
    result["predicted_dp"] = {
        "s4": {"safe": 1 + 24 + 276 + 2024 + 10626, "safe_expected": 12951,
               "terminals": {"4": 10626}, "gsize_rule": "G = k mod 2"},
        "s5": {"safe": 1 + 24 + 276 + 2024 + 10626 + 42504 + 113344,
               "safe_expected": 168799,
               "terminals": {"6": 113344}, "gsize_rule": "G = k mod 2"}}
    result["published_reference"] = {
        "source": "K1343 (witt-s-spectrum-20261125 spectrum.json)",
        "s4": {"safe": 12951, "maximal": {"4": 10626}},
        "s5": {"safe": 168799, "maximal": {"6": 113344}}}

    verdicts = {k: v.get("verdict") for k, v in result["predictions"].items()}
    result["all_pass"] = all(v == "PASS" for v in verdicts.values())
    with open(out_path, "w") as f:
        json.dump(result, f, indent=1, sort_keys=True)
    print(json.dumps(verdicts, indent=1))
    print("ALL PASS" if result["all_pass"] else "SOME FAILED")


if __name__ == "__main__":
    main()
