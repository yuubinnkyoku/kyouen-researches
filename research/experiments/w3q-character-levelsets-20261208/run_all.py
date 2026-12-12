"""Driver for the round-50 experiment.

Two questions, both decided by exact computation on W(3,q):

  Q1 (the natural hypothesis).  Give the points of W(3,q) the coordinates of
  F_{q^4} = F_q[x]/(charpoly of a Singer cycle g), so that Singer orbits are
  the cosets of <x> * F_q^* in R^* and the orbit set is R^*/H = Z/d with
  d = 2(q+1) (see charsinger.py).  Every multiplicative character of R^*
  trivial on H is then a character of Z/d, and a character of order n has
  level sets of d/n orbits.  For n = (q+1)/2 the level sets have exactly the
  size and the number of the Singer-invariant 2-ovoids found by the exhaustive
  census of research/experiments/w3q-singer-ladder-20261208.  ARE they the
  2-ovoids?

  Answer, q = 3,5,7: no.  The level sets of every character of every order
  n | (q+1) are checked, so no coset partition of Z/d with fibres of size 4
  can be the 2-ovoid partition.

  Q2 (what the structure actually is).  Blocks of the 2-ovoid partition are
  determined in the discrete-log coordinates, and their shape is reported.

Every 2-ovoid claimed below is re-checked by a second, independent routine
that does not call the model's own intersection counter.

The run is deterministic: no timestamps, no randomness beyond the fixed seed
of the Singer search, sorted keys on output.
"""

import json
import sys

import charsinger as C

# Exhaustive census of 2-ovoids among the C(2(q+1),4) unions of four orbits is
# run only when the expected work stays small.
EXHAUSTIVE_BUDGET = 30_000_000


def popcount(x):
    return x.bit_count() if hasattr(int, "bit_count") else bin(x).count("1")


def ovoid_value_fast(geo, mask):
    val = None
    for lm in geo["line_mask"]:
        c = popcount(mask & lm)
        if val is None:
            val = c
        elif val != c:
            return None
    return val


def independent_ovoid_value(geo, pts):
    """Second implementation: set intersections, no bitmasks, no model helper."""
    chosen = set(pts)
    seen = set()
    for L in geo["lines"]:
        seen.add(len(chosen.intersection(L)))
        if len(seen) > 1:
            return None
    return seen.pop() if seen else 0


def analyse(q, seed=20261208):
    model = C.build_model(q, seed=seed)
    geo = model["geo"]
    d = model["d"]
    coset = model["coset"]
    orbits = C.singer_orbits(geo, model["A"], q)
    n_orb = len(orbits)
    assert n_orb == d, "orbit count %d != index %d" % (n_orb, d)
    orbit_coset = [next(iter({coset[p] for p in o})) for o in orbits]
    assert len(set(orbit_coset)) == d, "orbit -> coset is not injective"

    orbit_of = [None] * geo["num_points"]
    for oi, o in enumerate(orbits):
        for p in o:
            orbit_of[p] = oi

    def points_of_orbits(ois):
        out = []
        for oi in ois:
            out.extend(orbits[oi])
        return out

    rec = {
        "q": q,
        "num_points": geo["num_points"],
        "num_lines": geo["num_lines"],
        "num_points_expected": (q + 1) * (q * q + 1),
        "singer_order_T": model["T"],
        "charpoly_coeffs_low_to_high": list(model["f"]),
        "ring_units": model["N"],
        "index_d": d,
        "h_order_x_times_Fqstar": (model["T"] * (q - 1)) // 2,
        "point_orbits": n_orb,
        "orbit_size": len(orbits[0]),
        "orbit_size_expected": (q * q + 1) // 2,
        "orbit_to_coset": orbit_coset,
    }

    # ---------------------------------------------------------------- Q1
    sweep = []
    for n in [e for e in range(1, q + 2) if (q + 1) % e == 0]:
        m = (q + 1) // n
        for c in [u for u in range(n) if _gcd(u, n) == 1]:
            vals = []
            for k in range(n):
                pts = [p for p in range(geo["num_points"]) if (c * coset[p]) % n == k]
                vals.append(ovoid_value_fast(geo, C.mask_of(pts)))
            sweep.append(
                {
                    "n": n,
                    "m_if_uniform": m,
                    "c": c,
                    "orbits_per_level": d // n,
                    "level_values": vals,
                    "all_level_sets_are_m_ovoids": all(v == m for v in vals),
                }
            )
    rec["character_sweep"] = sweep
    half = (q + 1) // 2
    n_half_ok = [
        s for s in sweep if s["n"] == half and s["all_level_sets_are_m_ovoids"]
    ]
    rec["character_hypothesis"] = {
        "n": half,
        "orbits_per_level": d // half,
        "points_per_level": (d // half) * ((q * q + 1) // 2),
        "count_of_level_sets": half,
        "any_character_of_this_order_works": len(n_half_ok) > 0,
        "refuted": len(n_half_ok) == 0,
    }

    if q % 2 == 0:
        # even q: one Singer orbit is already an ovoid, so the 2-ovoid
        # analysis does not apply; the character sweep is the calibration.
        rec["even_q_note"] = (
            "q even: |H| = q^2+1 and d = q+1, a Singer orbit has q^2+1 points "
            "and is an elliptic ovoid (Sastry-Shukla 2020; Abdukhalikov-Ball-Ho-Popatia 2025)"
        )
        rec["fibres"] = None
        rec["blocks"] = None
        rec["independent_recheck"] = None
        rec["norm_identification"] = None
        return rec

    # fibre = {i, i+(q+1)} in the coset coordinates of Z/d
    def fibre_coset(i):
        return i % (q + 1)

    fibre_of_coset = {i: fibre_coset(i) for i in range(d)}
    fibres = {}
    for oi in range(n_orb):
        fibres.setdefault(fibre_of_coset[orbit_coset[oi]], []).append(oi)
    assert len(fibres) == q + 1, "expected q+1 fibres"
    fibre_sizes = sorted(len(v) for v in fibres.values())

    # line-intersection profile of every fibre: a fibre has q^2+1 points, so the
    # average count is 1 per line, and it is an ovoid only if the profile is {1}
    fibre_profile = {}
    for key in sorted(fibres):
        mask = C.mask_of(points_of_orbits(fibres[key]))
        hist = {}
        for lm in geo["line_mask"]:
            c = popcount(mask & lm)
            hist[c] = hist.get(c, 0) + 1
        fibre_profile[str(key)] = {str(k): hist[k] for k in sorted(hist)}

    # ---------------------------------------------------------------- Q2
    # (a) every union of two fibres that happens to be a 2-ovoid: cheap for all q
    fibre_masks = {s: C.mask_of(points_of_orbits(v)) for s, v in fibres.items()}
    keys = sorted(fibres)
    pair_blocks = []
    for i in range(len(keys)):
        for j in range(i + 1, len(keys)):
            m = fibre_masks[keys[i]] | fibre_masks[keys[j]]
            if ovoid_value_fast(geo, m) == 2:
                pair_blocks.append((keys[i], keys[j]))
    covered = sorted(x for p in pair_blocks for x in p)
    constants = sorted({(a + b) % (q + 1) for a, b in pair_blocks})
    pairing = {
        "fibre_pairs": [list(p) for p in sorted(pair_blocks)],
        "num_pairs": len(pair_blocks),
        "expected_num_pairs": half,
        "is_perfect_matching": covered == keys,
        "reflection_constants": constants,
        "reflection_is_single_constant": len(constants) == 1,
        "reflection_constant": constants[0] if len(constants) == 1 else None,
        "reflection_fixed_point_free": all(c % 2 == 1 for c in constants),
    }

    # (b) exhaustive over all C(2(q+1),4) unions of four orbits, when affordable
    n_unions = 1
    for i in range(4):
        n_unions = n_unions * (n_orb - i) // (i + 1)
    work = n_unions * geo["num_lines"]
    exhaustive = None
    if work <= EXHAUSTIVE_BUDGET:
        found = [tuple(sorted(b)) for b in C.all_blocks_of_size(orbits, 4, geo, 2)]
        as_fibres = []
        uniform_two_fibres = True
        for b in found:
            ss = sorted({fibre_of_coset[orbit_coset[oi]] for oi in b})
            if len(ss) != 2 or len(b) != 4:
                uniform_two_fibres = False
            as_fibres.append(tuple(ss))
        exhaustive = {
            "num_unions_tested": n_unions,
            "num_2_ovoids": len(found),
            "num_2_ovoids_expected_from_K1822": half,
            "every_2_ovoid_is_two_fibres": uniform_two_fibres,
            "matches_fibre_pair_search": sorted(as_fibres) == sorted(pair_blocks),
        }

    # (c) independent recomputation of the constant intersection count
    claimed = [points_of_orbits([oi for oi in range(n_orb)
                                 if fibre_of_coset[orbit_coset[oi]] in pair])
               for pair in pair_blocks]
    recheck = [independent_ovoid_value(geo, pts) for pts in claimed]

    rec["blocks"] = {
        "fibre_pair_search": pairing,
        "exhaustive_four_orbit_census": exhaustive,
        "exhaustive_skipped_because": None
        if exhaustive is not None
        else "would need %d line tests" % work,
    }
    rec["independent_recheck"] = {
        "what": "constant line-intersection count of each union of two paired "
        "fibres, recomputed with set intersection",
        "values": recheck,
        "all_are_2_ovoids": all(v == 2 for v in recheck),
    }
    # ---- identification of the fibres as norm classes -------------------
    # Nm(p) = p^(q^2+1) lies in the subfield F_{q^2}; the fibres should be the
    # cosets of K = Nm^{-1}(F_q^*), i.e. two points share a fibre iff
    # Nm(p)/Nm(p') is a constant, i.e. lies in F_q^*.
    R = model["R"]
    N = model["N"]
    nm2 = q * q + 1

    def inv(r):
        return R.pow(r, N - 1)

    def norm(r):
        return R.pow(r, nm2)

    def is_constant(r):
        return r[1] % q == 0 and r[2] % q == 0 and r[3] % q == 0 and r[0] % q != 0

    # one ring representative per orbit
    rep = {}
    for r in R.elements():
        if r == (0, 0, 0, 0):
            continue
        pt = geo["point_index"][C.G.normalize(model["phi"](r), q)]
        oi = orbit_of[pt]
        rep.setdefault(oi, r)
    assert len(rep) == n_orb, "no representative for every orbit"

    same_fibre_by_norm = True
    diff_fibre_by_norm = True
    for oi in range(n_orb):
        for oj in range(oi + 1, n_orb):
            ratio = norm(R.mul(rep[oi], inv(rep[oj])))
            same_fibre = fibre_coset(orbit_coset[oi]) == fibre_coset(orbit_coset[oj])
            if same_fibre != is_constant(ratio):
                if same_fibre:
                    same_fibre_by_norm = False
                else:
                    diff_fibre_by_norm = False
    # norms of representatives, one per fibre
    fibre_norm_representatives = {}
    for oi in range(n_orb):
        fibre_norm_representatives.setdefault(fibre_coset(orbit_coset[oi]), oi)
    rec["norm_identification"] = {
        "claim": "fibres are the cosets of K = {p : Nm_{F_q^4/F_q^2}(p) in F_q^*}",
        "same_fibre_iff_norm_ratio_in_F_q": same_fibre_by_norm,
        "different_fibres_never_norm_ratio_in_F_q": diff_fibre_by_norm,
        "fibre_count": len(fibre_norm_representatives),
        "expected_q_plus_1": q + 1,
        "index_of_K": q + 1,
        "max_line_intersection_per_fibre": max(
            int(k) for prof in fibre_profile.values() for k in prof
        ),
        "all_fibres_are_caps": all(
            max(int(k) for k in prof) <= 2 for prof in fibre_profile.values()
        ),
        "all_fibres_have_ovoid_size": all(
            sum(1 for p in range(geo["num_points"]) if orbit_of[p] in fibres[f])
            == q * q + 1
            for f in fibres
        ),
    }

    rec["fibres"] = {
        "modulus": q + 1,
        "count": len(fibres),
        "sizes": fibre_sizes,
        "points_per_fibre": (q * q + 1),
        "line_profile": fibre_profile,
        "any_fibre_is_ovoid": any(set(map(int, fibre_profile[str(s)].keys())) == {1} for s in fibres),
    }
    return rec


def _gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def main(argv):
    qs = [int(a) for a in argv[1:]] or [3, 5, 7, 11, 13]
    out = [analyse(q) for q in qs]
    print(json.dumps(out, indent=1, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
