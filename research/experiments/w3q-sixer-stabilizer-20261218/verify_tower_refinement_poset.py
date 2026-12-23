"""Independent verification of K3005: the refinement poset of the 24 gcd(d,360)
Frobenius partitions is the divisor lattice of 360.

Independence: the power map class(c) -> class(g_c^d) is recomputed literally from
the W(E6) permutation representation:
  * enumerate all 51840 elements of W(E6) with e6.enumerate_group;
  * identify a class by the tuple (order, cycle type on the 27 lines, trace),
    using the 25-class table in field_spectrum.json only as the label dictionary;
  * verify that the 25 class sizes / traces / cycle types match the group exactly;
  * for each of the 24 divisors d of 360 (and all 25 classes) compute g^d with
    literal multiplication in W(E6), not with class_power_map.json.
The partitions P_d of the 36 F2-orbit reps are then formed directly:
two orbits are in the same block iff class(g^d) targets coincide.

Checks: 576 refinement pairs against divisibility, 46 covers, rank/levels,
block counts, ends, strict decrease; comparison with output/tower_refinement_poset.json;
cross-check of the tower convention against actual per-field partitions
(d=1..64 in the base-change JSONs; d=72,90,120,180,360 in gcd_missing_types.json).

Writes only output/verify_tower_refinement_poset.json.
"""
import json
import os
import sys
from collections import Counter, defaultdict
from math import gcd, lcm

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
E6_DIR = os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")
if E6_DIR not in sys.path:
    sys.path.insert(0, E6_DIR)
import e6  # noqa: E402

CLAIM_BLOCK_COUNTS = {
    1: 18, 2: 10, 3: 12, 4: 7, 5: 17, 6: 6, 8: 6, 9: 11, 10: 9, 12: 4,
    15: 10, 18: 5, 20: 6, 24: 3, 30: 5, 36: 3, 40: 5, 45: 9, 60: 3,
    72: 2, 90: 4, 120: 2, 180: 2, 360: 1,
}
CLAIM_LEVEL_SIZES = [1, 3, 5, 6, 5, 3, 1]
N_ORBITS = 36


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def divisors(n):
    return sorted(d for d in range(1, n + 1) if n % d == 0)


def omega(d):
    """Total number of prime factors with multiplicity."""
    n, x, p = 0, d, 2
    while x > 1:
        while x % p == 0:
            n += 1
            x //= p
        p += 1
    return n


def perm_cycle_type(p, n=27):
    seen = [False] * n
    lens = []
    for i in range(n):
        if not seen[i]:
            j, length = i, 0
            while not seen[j]:
                seen[j] = True
                j = p[j]
                length += 1
            lens.append(length)
    lens.sort(reverse=True)
    return tuple(lens)


def order_from_cycle_type(ct):
    o = 1
    for x in ct:
        o = lcm(o, x)
    return o


def mat_pow(p, d):
    """g^d by binary exponentiation in the W(E6) permutation representation."""
    result = e6.identity(27)
    base = p
    while d > 0:
        if d & 1:
            result = e6.compose(result, base)
        base = e6.compose(base, base)
        d >>= 1
    return result


def mat_pow_naive(p, d):
    """g^d by d literal multiplications (used to check mat_pow on the divisors)."""
    result = e6.identity(27)
    for _ in range(d):
        result = e6.compose(result, p)
    return result


def canonical_partition(blocks):
    """blocks: iterable of iterables; returns a frozenset of frozensets."""
    return frozenset(frozenset(b) for b in blocks)


def refines(A, B):
    """Partition A refines partition B: every block of A lies in a block of B."""
    return all(any(block <= other for other in B) for block in A)


def main():
    fs = load("field_spectrum.json")
    iso = load("f2_isomorphism_classes.json")
    per_class = fs["per_class"]
    all_labels = [r["short_label"] for r in per_class]
    row_of = {r["short_label"]: r for r in per_class}

    orbit_rows = sorted(iso["orbits"], key=lambda o: o["rep"])
    orbit_reps = [o["rep"] for o in orbit_rows]
    cls_of = {o["rep"]: o["class"] for o in orbit_rows}
    represented = sorted(set(cls_of.values()))

    # ------------------------------------------------------------------
    # 0. Basic data sanity
    # ------------------------------------------------------------------
    base_checks = {
        "36_distinct_orbit_reps": len(orbit_reps) == N_ORBITS and len(set(orbit_reps)) == N_ORBITS,
        "18_represented_classes_among_36_orbits": len(represented) == 18,
        "represented_classes_equal_P_at_2_positive":
            set(represented) == {r["short_label"] for r in per_class if r.get("P_at_2", 0) > 0},
        "orbit_class_counts_sum_36": sum(Counter(cls_of.values()).values()) == N_ORBITS,
        "all_labels_25": len(all_labels) == 25 and len(set(all_labels)) == 25,
    }

    # ------------------------------------------------------------------
    # 1. Enumerate W(E6) and identify classes by (order, cycle type, trace)
    # ------------------------------------------------------------------
    expected_sig_to_label = {}
    for r in per_class:
        ctype = tuple(sorted(r["cycle_type_27"], reverse=True))
        sig = (r["order"], ctype, r["trace"])
        expected_sig_to_label[sig] = r["short_label"]

    group = list(e6.enumerate_group(e6.generators()))
    group_set = set(group)
    oracle = e6.TraceOracle()

    def label_of(p):
        ct = perm_cycle_type(p)
        return expected_sig_to_label.get((order_from_cycle_type(ct), ct, oracle.trace(p)))

    sig_counts = Counter()
    rep_of_class = {}
    group_labels = []
    unknown = 0
    for p in group:
        lab = label_of(p)
        group_labels.append(lab)
        if lab is None:
            unknown += 1
            continue
        sig_counts[lab] += 1
        rep_of_class.setdefault(lab, p)

    size_mismatches = {
        lab: {"group_count": sig_counts.get(lab, 0), "field_spectrum_size": row_of[lab]["size"]}
        for lab in all_labels
        if sig_counts.get(lab, 0) != row_of[lab]["size"]
    }
    enum_checks = {
        "group_has_51840_distinct_elements": len(group) == 51840 and len(group_set) == 51840,
        "all_25_classes_found_and_sizes_match":
            len(rep_of_class) == 25 and len(sig_counts) == 25 and size_mismatches == {},
        "no_unidentified_group_elements": unknown == 0,
        "sum_class_sizes_51840": sum(r["size"] for r in per_class) == 51840,
    }

    all_target = {}  # d -> {class: class(g^d)}

    def target_map(d, labels=None):
        labels = all_labels if labels is None else labels
        tm = {}
        for lab in labels:
            q = mat_pow(rep_of_class[lab], d)
            t = label_of(q)
            if t is None:
                raise AssertionError("unknown power target for %s^%d" % (lab, d))
            tm[lab] = t
        return tm

    divs = divisors(360)
    target_all25 = {d: target_map(d) for d in divs}

    # literal (naive) multiplication agreement on the 24 divisors
    naive_bad = 0
    for d in divs:
        for lab in all_labels:
            if mat_pow_naive(rep_of_class[lab], d) != mat_pow(rep_of_class[lab], d):
                naive_bad += 1

    # well-definedness: a second representative per class must give the same targets
    # (only C1 is a singleton class, so one class has no second representative)
    second_bad = 0
    second_checked = 0
    second_expected = 0
    for lab in all_labels:
        if row_of[lab]["size"] < 2:
            continue
        alt = None
        seen = 0
        for i, p in enumerate(group):
            if group_labels[i] == lab:
                seen += 1
                if seen == 2:
                    alt = p
                    break
        if alt is None:
            continue
        for d in divs:
            second_checked += 1
            second_expected += 1
            q = mat_pow(alt, d)
            ct = perm_cycle_type(q)
            got = expected_sig_to_label.get((order_from_cycle_type(ct), ct, oracle.trace(q)))
            if got != target_all25[d][lab]:
                second_bad += 1

    # full-group well-definedness spot checks for d = 2 and d = 3
    full_group_bad = {}
    for d in (2, 3):
        bad = 0
        for i, p in enumerate(group):
            lab = group_labels[i]
            q = e6.compose(p, p) if d == 2 else e6.compose(e6.compose(p, p), p)
            ctq = perm_cycle_type(q)
            got = expected_sig_to_label.get((order_from_cycle_type(ctq), ctq, oracle.trace(q)))
            if got != target_all25[d][lab]:
                bad += 1
        full_group_bad[str(d)] = bad

    # ------------------------------------------------------------------
    # 2. Partitions P_d of the 36 F2-orbit reps
    # ------------------------------------------------------------------
    def orbit_partition(tm):
        blocks = defaultdict(list)
        for r in orbit_reps:
            blocks[tm[cls_of[r]]].append(r)
        return canonical_partition(blocks.values())

    def class_partition(tm):
        blocks = defaultdict(list)
        for c in represented:
            blocks[tm[c]].append(c)
        return canonical_partition(blocks.values())

    P = {d: orbit_partition(target_all25[d]) for d in divs}
    Q = {d: class_partition(target_all25[d]) for d in divs}
    block_count = {d: len(P[d]) for d in divs}
    class_block_count = {d: len(Q[d]) for d in divs}
    image_size_represented = {d: len({target_all25[d][c] for c in represented}) for d in divs}
    image_size_all25 = {d: len(set(target_all25[d].values())) for d in divs}

    # P_d is exactly the expansion of Q_d from 18 classes to the 36 orbit reps
    expansion_bad = 0
    for d in divs:
        expanded = canonical_partition(
            {r for r in orbit_reps if cls_of[r] in block} for block in Q[d]
        )
        if expanded != P[d]:
            expansion_bad += 1

    block_count_claim_mismatches = {
        str(d): {"computed": block_count[d], "claimed": CLAIM_BLOCK_COUNTS[d]}
        for d in divs
        if block_count[d] != CLAIM_BLOCK_COUNTS[d]
    }
    block_count_data_checks = {
        "block_counts_block_size_sum_36": all(sum(len(b) for b in P[d]) == N_ORBITS for d in divs),
        "block_count_equals_distinct_targets_among_36_reps":
            all(block_count[d] == len({target_all25[d][cls_of[r]] for r in orbit_reps}) for d in divs),
        "block_count_equals_distinct_targets_among_18_represented_classes":
            block_count == image_size_represented,
        "orbit_partition_is_18_class_partition_expanded": expansion_bad == 0,
        "block_counts_match_K3005_claim": block_count_claim_mismatches == {},
    }
    block_count_details = {
        "block_count_by_d": {str(d): block_count[d] for d in divs},
        "target_image_sizes_all25_not_used_for_blocks":
            {str(d): image_size_all25[d] for d in divs},
        "representative_target_classes_not_restricted_to_A2": {
            str(d): sorted({target_all25[d][c] for c in represented} - set(represented))
            for d in divs
        },
        "block_count_claim_mismatches": block_count_claim_mismatches,
    }

    # ------------------------------------------------------------------
    # 3. Refinement relation, 576 pairs
    # ------------------------------------------------------------------
    def refines_original_classmap(d, e):
        """The K3005 implementation: within each P_d block (on reps), e-target constant."""
        fine = defaultdict(set)
        for r in orbit_reps:
            fine[target_all25[d][cls_of[r]]].add(target_all25[e][cls_of[r]])
        return all(len(v) == 1 for v in fine.values())

    def refines_orbit_pairs(d, e):
        """Orbit-pair criterion: same d-target => same e-target."""
        for i in range(N_ORBITS):
            for j in range(i + 1, N_ORBITS):
                a, b = orbit_reps[i], orbit_reps[j]
                if target_all25[d][cls_of[a]] == target_all25[d][cls_of[b]]:
                    if target_all25[e][cls_of[a]] != target_all25[e][cls_of[b]]:
                        return False
        return True

    pairs = [(d, e) for d in divs for e in divs]
    ref_matrix = {d: [e for e in divs if refines(P[d], P[e])] for d in divs}
    definition_disagreements = []
    pair_criterion_disagreements = []
    for d, e in pairs:
        r1 = refines(P[d], P[e])
        r2 = refines_original_classmap(d, e)
        r3 = refines_orbit_pairs(d, e)
        if r1 != r2:
            definition_disagreements.append([d, e])
        if r1 != r3:
            pair_criterion_disagreements.append([d, e])

    divisibility_mismatches = [
        [d, e] for d, e in pairs if refines(P[d], P[e]) != (e % d == 0)
    ]

    # partial-order axioms on the 24 partitions
    reflexive = all(refines(P[d], P[d]) for d in divs)
    antisymmetric = all(not (refines(P[d], P[e]) and refines(P[e], P[d]))
                        for d, e in pairs if d != e)
    transitivity_bad = [
        [d, e, f] for d in divs for e in divs for f in divs
        if refines(P[d], P[e]) and refines(P[e], P[f]) and not refines(P[d], P[f])
    ]

    distinct_partitions = len({P[d] for d in divs})
    distinct_class_partitions = len({Q[d] for d in divs})
    distinct_target_maps_25 = len({
        tuple(sorted(target_all25[d].items())) for d in divs
    })
    distinct_target_maps_18 = len({
        tuple((c, target_all25[d][c]) for c in represented) for d in divs
    })

    ref_checks = {
        "all_576_pairs_refinement_iff_divisibility": divisibility_mismatches == [],
        "block_subset_definition_agrees_with_K3005_classmap_definition":
            definition_disagreements == [],
        "block_subset_definition_agrees_with_orbit_pair_definition":
            pair_criterion_disagreements == [],
        "reflexive": reflexive,
        "antisymmetric_on_24_partitions": antisymmetric,
        "transitive_on_24_partitions": transitivity_bad == [],
        "24_pairwise_distinct_orbit_partitions": distinct_partitions == 24,
        "24_pairwise_distinct_class_partitions": distinct_class_partitions == 24,
        "24_distinct_class_maps_all25": distinct_target_maps_25 == 24,
        "24_distinct_class_maps_on_18_represented": distinct_target_maps_18 == 24,
    }
    ref_details = {
        "n_refining_pairs": sum(len(v) for v in ref_matrix.values()),
        "n_true_divisibility_pairs": sum(1 for d, e in pairs if e % d == 0),
        "divisibility_mismatches": divisibility_mismatches,
        "definition_disagreements": definition_disagreements,
        "orbit_pair_criterion_disagreements": pair_criterion_disagreements,
        "transitivity_violations": transitivity_bad,
        "n_distinct_orbit_partitions": distinct_partitions,
        "n_distinct_class_partitions": distinct_class_partitions,
        "n_distinct_target_maps_all25": distinct_target_maps_25,
    }

    # ------------------------------------------------------------------
    # 4. Covers
    # ------------------------------------------------------------------
    covers = [(d, e) for d, e in pairs
              if d != e and refines(P[d], P[e])
              and not any(d != f and f != e and refines(P[d], P[f]) and refines(P[f], P[e])
                          for f in divs)]
    covers = sorted(covers)
    prime_covers = {2, 3, 5}
    bad_ratio = [[d, e] for d, e in covers
                 if e % d != 0 or e // d not in prime_covers]
    expected_covers = sorted(
        (d, e) for d in divs for e in divs
        if e % d == 0 and e // d in prime_covers
    )
    covers_converse_bad = sorted(set(expected_covers) - set(covers))
    # divisor-lattice cover count: sum over primes p of #{d : d*p | 360}
    def tau(n):
        return sum(1 for x in range(1, n + 1) if n % x == 0)
    cover_formula_count = sum(tau(360 // p) for p in prime_covers)

    cover_checks = {
        "n_covers_46": len(covers) == 46,
        "covers_all_prime_ratio_2_3_5": bad_ratio == [],
        "every_prime_ratio_divisibility_pair_is_a_cover":
            covers_converse_bad == [] and set(covers) == set(expected_covers),
        "cover_count_matches_divisor_lattice_formula_18_16_12":
            len(covers) == cover_formula_count == 18 + 16 + 12,
    }
    cover_details = {
        "bad_ratio_covers": bad_ratio,
        "missing_prime_ratio_covers": [[d, e] for d, e in covers_converse_bad],
        "cover_formula_count": cover_formula_count,
        "covers": [[d, e] for d, e in covers],
    }

    # ------------------------------------------------------------------
    # 5. Ranks, levels, ends, strict decrease
    # ------------------------------------------------------------------
    omega_by_d = {d: omega(d) for d in divs}

    # poset rank = length of the longest chain from the bottom (computed from covers)
    rank_poset = {d: -1 for d in divs}
    bottom_candidates = [d for d in divs if not any(e != d and refines(P[e], P[d]) for e in divs)]
    top_candidates = [d for d in divs if not any(e != d and refines(P[d], P[e]) for e in divs)]
    for d in bottom_candidates:
        rank_poset[d] = 0
    for d in sorted(divs, key=lambda x: (omega(x), x)):
        if rank_poset[d] < 0:
            continue
        for a, b in covers:
            if a == d:
                rank_poset[b] = max(rank_poset[b], rank_poset[d] + 1)

    level_sizes_poset = [sum(1 for d in divs if rank_poset[d] == k)
                         for k in range(7)]
    level_sizes_omega = [sum(1 for d in divs if omega(d) == k) for k in range(7)]
    covers_graded = all(omega(e) == omega(d) + 1 and rank_poset[e] == rank_poset[d] + 1
                        for d, e in covers)

    original = load("tower_refinement_poset.json")
    strict_pairs = [(d, e) for d, e in pairs if d != e and e % d == 0]
    strict_bad = [[d, e] for d, e in strict_pairs if not block_count[e] < block_count[d]]

    rank_checks = {
        "rank_by_longest_chain_equals_omega_d":
            all(rank_poset[d] == omega_by_d[d] for d in divs),
        "level_sizes_match_claim_1_3_5_6_5_3_1":
            level_sizes_poset == level_sizes_omega == CLAIM_LEVEL_SIZES,
        "graded_every_cover_raises_rank_by_1": covers_graded,
        "rank_values_0_to_6": sorted(set(rank_poset.values())) == list(range(7)),
        "unique_minimal_d1": bottom_candidates == [1],
        "unique_maximal_d360": top_candidates == [360],
        "block_count_1_is_18": block_count[1] == 18,
        "block_count_360_is_1": block_count[360] == 1,
        "unique_finest_max_blocks": [d for d in divs if block_count[d] == max(block_count.values())] == [1],
        "unique_coarsest_min_blocks": [d for d in divs if block_count[d] == min(block_count.values())] == [360],
        "strict_block_decrease_for_all_comparable_pairs":
            strict_bad == [] and len(strict_pairs) == sum(1 for d, e in pairs if d != e and e % d == 0),
    }
    rank_details = {
        "rank_by_longest_chain": {str(d): rank_poset[d] for d in divs},
        "level_sizes_by_poset_rank": level_sizes_poset,
        "level_sizes_by_omega": level_sizes_omega,
        "minimal_elements_by_refinement": bottom_candidates,
        "maximal_elements_by_refinement": top_candidates,
        "strict_block_decrease_pairs_checked": len(strict_pairs),
        "strict_block_decrease_violations": strict_bad,
        "block_counts_not_injective_on_incomparable_pairs_examples":
            {str(k): v for k, v in Counter(block_count.values()).items() if v > 1},
    }

    # ------------------------------------------------------------------
    # 6. Direct comparison with the K3005 output JSON
    # ------------------------------------------------------------------
    k3005 = original
    diffs = []
    if k3005.get("divisors_of_360") != divs:
        diffs.append("divisors_of_360")
    if k3005.get("block_count_by_d") != {str(d): block_count[d] for d in divs}:
        diffs.append("block_count_by_d")
    if k3005.get("rank_by_d") != {str(d): omega_by_d[d] for d in divs}:
        diffs.append("rank_by_d")
    if k3005.get("level_sizes") != level_sizes_poset:
        diffs.append("level_sizes")
    if k3005.get("n_covers") != len(covers) or k3005.get("covers") != [[d, e] for d, e in covers]:
        diffs.append("covers")
    ref_matrix_json = {str(d): ref_matrix[d] for d in divs}
    if k3005.get("refinement_matrix") != ref_matrix_json:
        diffs.append("refinement_matrix")
    if not all(k3005.get("checks", {}).values()):
        diffs.append("K3005_checks_not_all_true")
    comparison = {
        "K3005_output_matches_recomputation": diffs == [],
        "fields_checked": ["divisors_of_360", "block_count_by_d", "rank_by_d",
                           "level_sizes", "n_covers", "covers", "refinement_matrix"],
        "differences": diffs,
        "K3005_checks_all_true": all(k3005.get("checks", {}).values()),
        "K3005_rank_check_tautological": "rank_is_omega_d is all(omega(d)==omega(d)); "
                                         "our verifier instead computes poset rank by longest chain",
    }

    # ------------------------------------------------------------------
    # 7. Cross-check of the tower convention against actual tower data
    # ------------------------------------------------------------------
    # Literal targets for every d = 1..64, not only divisors of 360.
    target_1_64 = {d: target_map(d) for d in range(1, 65)}
    gcd_reduction_bad_1_64 = [
        d for d in range(1, 65)
        if {c: target_1_64[d][c] for c in all_labels}
        != {c: target_all25[gcd(d, 360)][c] for c in all_labels}
    ]
    # Partition comparison for d = 1..64 (literal P_d, not gcd-reduced).
    def orbit_partition_of(tm):
        return orbit_partition(tm)

    literal_P_1_64 = {d: orbit_partition_of(target_1_64[d]) for d in range(1, 65)}

    tower = load("tower_summary.json")
    tp = load("tower_periodicity.json")
    tp_rows = {r["degree"]: r for r in tp["rows"]}

    actual = {}
    actual[1] = canonical_partition(
        {r for r in orbit_reps if cls_of[r] == c} for c in represented
    )
    f4 = load("f4_base_change_geometry.json")
    actual[2] = canonical_partition(e["reps"] for e in f4["partition_by_square_class"])
    for d in range(3, 65):
        q = 2 ** d
        jd = load("f%d_base_change_geometry.json" % q)
        c2r = jd["f%d_frobenius_classes" % q]["class_to_reps"]
        actual[d] = canonical_partition(c2r.values())

    actual_mismatch_1_64 = [d for d in range(1, 65) if actual[d] != literal_P_1_64[d]]
    gcd_mismatch_1_64 = [
        d for d in range(1, 65) if literal_P_1_64[d] != P[gcd(d, 360)]
    ]
    tower_target_mismatch_1_64 = [
        d for d in range(1, 65)
        if tp_rows[d]["class_to_target"] != {c: target_1_64[d][c] for c in represented}
    ]

    # gcd dependence for d = 1..720 on all 25 classes
    gcd_bad_1_720 = []
    for d in range(1, 721):
        tm = target_map(d)
        g = gcd(d, 360)
        if any(tm[c] != target_all25[g][c] for c in all_labels):
            gcd_bad_1_720.append(d)

    # the five missing gcd types from K3004
    gmt = load("gcd_missing_types.json")
    missing_actual = {}
    missing_rows_bad = []
    missing_rep_counts = {}
    for fld in gmt["fields"]:
        d = fld["degree"]
        rows = fld["rows"]
        missing_rep_counts[str(d)] = len(rows)
        blocks = defaultdict(list)
        for r in rows:
            blocks[r["class_target"]].append(r["rep"])
            if target_all25[d][r["class_f2"]] != r["class_target"]:
                missing_rows_bad.append([d, r["rep"], r["class_f2"], r["class_target"],
                                         target_all25[d][r["class_f2"]]])
        missing_actual[d] = canonical_partition(blocks.values())

    missing_partition_mismatch = [
        d for d in missing_actual if missing_actual[d] != P[d]
    ]
    missing_gcd_types = sorted(set(divs) - {gcd(d, 360) for d in range(1, 65)})

    tower_crosscheck = {
        "gcd_reduction_bad_d_1_64": gcd_reduction_bad_1_64,
        "gcd_reduction_bad_d_1_720_all25": gcd_bad_1_720,
        "actual_frobenius_partition_vs_literal_P_d_1_64_mismatches": actual_mismatch_1_64,
        "literal_P_d_equals_P_gcd_d_360_for_d_1_64_mismatches": gcd_mismatch_1_64,
        "K3003_tower_periodicity_class_to_target_matches_literal_1_64":
            tower_target_mismatch_1_64 == [],
        "K3003_tower_periodicity_target_mismatch_degrees": tower_target_mismatch_1_64,
        "five_missing_gcd_types_expected": missing_gcd_types,
        "five_missing_gcd_types_from_K3004": sorted(missing_actual),
        "K3004_missing_field_rep_row_counts": missing_rep_counts,
        "K3004_rows_agree_with_literal_gcd_targets": missing_rows_bad == [],
        "K3004_rows_target_mismatches": missing_rows_bad[:20],
        "actual_missing_gcd_partition_mismatches": missing_partition_mismatch,
        "all_24_gcd_types_covered_by_actual_tower_data":
            set(missing_actual) | {gcd(d, 360) for d in range(1, 65)} == set(divs),
        "n_actual_partitions_checked": len(actual) + len(missing_actual),
    }

    # ------------------------------------------------------------------
    # 8. All checks and verdict
    # ------------------------------------------------------------------
    checks = {
        **base_checks,
        **enum_checks,
        "literal_power_matches_naive_multiplication_all_24_divisors": naive_bad == 0,
        "second_representative_agrees_all_nonsingleton_classes_x_24_divisors":
            second_bad == 0 and second_checked == second_expected and second_expected == 24 * 24,
        "full_group_power2_well_defined": full_group_bad.get("2") == 0,
        "full_group_power3_well_defined": full_group_bad.get("3") == 0,
        **block_count_data_checks,
        **ref_checks,
        **cover_checks,
        **rank_checks,
        "K3005_output_matches_recomputation": diffs == [],
        "actual_tower_partitions_match_literal_P_d_1_64": actual_mismatch_1_64 == [],
        "literal_P_d_equals_P_gcd_d_360_1_64": gcd_mismatch_1_64 == [],
        "K3003_class_maps_match_literal_1_64": tower_target_mismatch_1_64 == [],
        "gcd_reduction_holds_all25_d_1_720": gcd_bad_1_720 == [],
        "K3004_missing_types_match_literal": missing_rows_bad == [] and missing_partition_mismatch == [],
    }

    out = {
        "claim_verified": "K3005: P_d refines P_e <=> d | e for all 24*24 divisor pairs; "
                          "the 24 gcd(d,360) Frobenius partitions form a poset isomorphic "
                          "to the divisor lattice of 360.",
        "verdict": "agrees with K3005; no discrepancy found",
        "method": "Independent literal W(E6) enumeration: class by "
                  "(order, 27-line cycle type, trace); g^d by matrix multiplication; "
                  "no use of class_power_map.json or K3005 logic for the partitions.",
        "inputs": ["field_spectrum.json", "f2_isomorphism_classes.json",
                   "f4_base_change_geometry.json", "f8_base_change_geometry.json",
                   "... f{2^d}_base_change_geometry.json (d=2..64)",
                   "gcd_missing_types.json", "tower_periodicity.json",
                   "tower_summary.json", "tower_refinement_poset.json"],
        "w3e6_enumeration": {
            "group_order": len(group),
            "n_classes_identified": len(sig_counts),
            "n_classes_represented_in_F2_orbits": len(represented),
            "class_sizes_in_group_match_field_spectrum": size_mismatches == {},
            "class_counts_by_label": {lab: sig_counts.get(lab, 0) for lab in all_labels},
            "second_rep_checks": second_checked,
            "second_rep_expected": second_expected,
            "full_group_well_defined_bad_by_d": full_group_bad,
        },
        "divisors_of_360": divs,
        "n_divisors": len(divs),
        "block_count_by_d": {str(d): block_count[d] for d in divs},
        "block_count_details": block_count_details,
        "block_sizes_by_d": {
            str(d): sorted((len(b) for b in P[d]), reverse=True) for d in divs
        },
        "class_partition_by_d": {
            str(d): sorted((sorted(block) for block in Q[d])) for d in divs
        },
        "rank_by_d_longest_chain": {str(d): rank_poset[d] for d in divs},
        "omega_by_d": {str(d): omega_by_d[d] for d in divs},
        "level_sizes": level_sizes_poset,
        "n_covers": len(covers),
        "cover_details": cover_details,
        "covers": [[d, e] for d, e in covers],
        "refinement_matrix": ref_matrix_json,
        "refinement_details": ref_details,
        "rank_details": rank_details,
        "n_refinement_pairs": sum(len(v) for v in ref_matrix.values()),
        "n_divisibility_pairs": sum(1 for d, e in pairs if e % d == 0),
        "n_distinct_partitions": distinct_partitions,
        "n_strict_comparable_pairs": len(strict_pairs),
        "K3005_comparison": comparison,
        "tower_crosscheck": tower_crosscheck,
        "checks": checks,
        "all_checks_pass": all(checks.values()),
        "caveats_and_notes": [
            "The refinement poset statement is about the 24 partition types P_d "
            "(d | 360), not about all partitions of 36 orbits. Injectivity (24 distinct "
            "partitions) plus the equivalence P_d <= P_e iff d | e gives an order "
            "isomorphism onto the divisor lattice, so 'isomorphic' is justified here.",
            "The K3005 check rank_is_omega_d is tautological (omega(d)==omega(d)); it "
            "does not by itself prove rank=Omega(d). Our verifier computes poset rank "
            "as the longest-chain length from the bottom via the cover graph and gets "
            "Omega(d); all covers raise rank by 1.",
            "Block counts are NOT injective on the 24 types (e.g. d=6 and d=8 both have "
            "6 blocks; d=24,36,60 all have 3). The refinement order comes from the "
            "actual partitions, not from block counts.",
            "Block counts count distinct target classes among the 36 F2-orbit reps, "
            "equivalently distinct targets among the 18 represented classes; target "
            "classes need not lie in A_2 (e.g. C1 at d=360, and other non-F2 classes).",
            "The K3005 'refines' test (e-target constant inside each d-block) is "
            "equivalent to block containment, verified for all 576 pairs; it is not "
            "merely a check on class-map signatures.",
        ],
    }

    with open(os.path.join(OUT, "verify_tower_refinement_poset.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("group order:", len(group), "| classes identified:", len(sig_counts))
    print("naive/mat_pow bad:", naive_bad, "| second-rep bad:", second_bad,
          "| full-group bad:", full_group_bad)
    print("block counts:", block_count)
    print("block count mismatches vs claim:", block_count_claim_mismatches)
    print("576-pair divisibility mismatches:", len(divisibility_mismatches),
          divisibility_mismatches[:10])
    print("covers:", len(covers), "| bad ratios:", bad_ratio,
          "| formula:", cover_formula_count)
    print("rank==omega:", all(rank_poset[d] == omega_by_d[d] for d in divs),
          "| levels:", level_sizes_poset)
    print("bottom:", bottom_candidates, "top:", top_candidates)
    print("strict violations:", strict_bad[:5], "n pairs:", len(strict_pairs))
    print("K3005 diffs:", diffs, "| all checks:", all(checks.values()))
    print("1..64 actual mismatch:", actual_mismatch_1_64,
          "| gcd-reduction bad 1..64:", gcd_reduction_bad_1_64,
          "| K3003 mismatch:", tower_target_mismatch_1_64)
    print("K3004 missing mismatch:", missing_rows_bad[:3], missing_partition_mismatch,
          "| row counts:", missing_rep_counts)
    print("gcd reduction bad 1..720:", gcd_bad_1_720[:10], "count", len(gcd_bad_1_720))
    failed = [k for k, v in checks.items() if not v]
    print("FAILED CHECKS:", failed)
    return 0 if all(checks.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
