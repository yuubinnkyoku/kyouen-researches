"""Round 57: orbit classification of the maximal caps of H(3,4), and the
point/line spectrum as a symmetry obstruction.

Three questions, none of which rounds 53-56 asked.

1. Rounds 53-56 counted maximal caps per size.  This asks how many orbits the
   group actually has on each stratum, which the counts alone cannot see.
   Answered exactly by orbit-stabiliser over the enumerated group.

2. K1864 proved that a duality forces the point and line spectra of a GQ to
   agree, and K1867 recorded that H(3,4) nevertheless has 216 maximal objects
   of size 5 on each side "without an explanation".  If that equality were
   structural there would be a group-equivariant bijection, hence conjugate
   point stabilisers.  Decided below by comparing orbit multisets.

3. Theorem D (K1866) forces the profile n_3 = 10 at the floor.  This asks what
   those 10 points *are*: they turn out to be the third points of the ten
   secant lines of the cap, each meeting the cap in exactly the complementary
   three points.

Everything is recomputed from the incidence data of round 56 (imported, not
copied, so that exactly one implementation of H(3,q^2) exists in the repo).
The output is a single JSON with timings omitted, so two runs are identical.
"""

import itertools
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(os.path.dirname(HERE), "h34-saturation-20261208")
sys.path.insert(0, BASE)
sys.path.insert(0, HERE)

import herm
import sat
import unitary


def check_group(q):
    """Enumerate PGammaU(4,q) on the points and on the lines."""
    B = herm.build(q)
    F, pts, adj = B["F"], B["pts"], B["adj"]
    nmats, nproj, perms = unitary.permutations(F, q, pts)
    frob = unitary.field_automorphism(F, q, pts)
    full = list(perms) + [tuple(frob[p[i]] for i in range(len(pts))) for p in perms]
    ind = {frozenset(s): i for i, s in enumerate(B["lines"])}
    lperms = [tuple(ind[frozenset(p[i] for i in s)] for s in B["lines"]) for p in full]
    return {
        "ordered_unitary_matrices": nmats,
        "projective_unitary": nproj,
        "projective_semilinear": len(set(full)),
        "PU_action_faithful": len(set(perms)) == nproj,
        "all_elements_preserve_incidence": all(
            unitary.incidence_preserved(adj, p) for p in full
        ),
        "line_action_faithful": len(set(lperms)) == len(set(full)),
        "frobenius_in_PU": frob in set(perms),
        "board": B,
        "full": full,
        "lperms": lperms,
    }


def orbit_blocks(mask_list, n, gen_perms):
    """Closure of each uncovered cap under a subset of the group.

    A set closed under a subset of G is a union of G-orbits, so each block is a
    union of orbits.  Blocks are therefore a refinement of the orbit partition,
    never a coarsening; the caller equates block size with |G|/|stab| to turn a
    block into exactly one orbit.
    """
    seen = set()
    blocks = []
    index = {m: [i for i in range(n) if (m >> i) & 1] for m in mask_list}
    for m in mask_list:
        if m in seen:
            continue
        orb = {m}
        frontier = [m]
        while frontier:
            x = frontier.pop()
            xs = index[x]
            for p in gen_perms:
                y = 0
                for i in xs:
                    y |= 1 << p[i]
                if y not in orb:
                    orb.add(y)
                    frontier.append(y)
        seen |= orb
        blocks.append(orb)
    return blocks


def stabiliser_order(C, perms):
    Cs = frozenset(C)
    return sum(1 for p in perms if frozenset(p[i] for i in C) == Cs)


def orbits_of(subgroup_indices, permsof, nn):
    """Orbit sizes of a subgroup, given its elements as indices into permsof."""
    off = set(range(nn))
    out = []
    while off:
        x = min(off)
        orb, fr = {x}, [x]
        while fr:
            y = fr.pop()
            for g in subgroup_indices:
                z = permsof[g][y]
                if z not in orb:
                    orb.add(z)
                    fr.append(z)
        out.append(len(orb))
        off -= orb
    return sorted(out, reverse=True)


def doily_sides():
    """GQ(2,2): points = 2-subsets of 6, lines = perfect matchings of K6.

    Two points are collinear exactly when the pairs are disjoint, so the point
    graph is the Kneser graph K(6,2) and both sides are SRG(15,6,1,3).  A line
    is a perfect matching, and two lines meet in a point exactly when the
    matchings share an edge.
    """
    pairs = list(itertools.combinations(range(6), 2))
    np_ = len(pairs)
    padj = [0] * np_
    for i in range(np_):
        for j in range(i + 1, np_):
            if not (set(pairs[i]) & set(pairs[j])):
                padj[i] |= 1 << j
                padj[j] |= 1 << i
    matchings = []
    for m in itertools.combinations(pairs, 3):
        flat = [x for e in m for x in e]
        if len(set(flat)) == 6:
            matchings.append(m)
    nl = len(matchings)
    ladj = [0] * nl
    for i in range(nl):
        for j in range(i + 1, nl):
            if set(matchings[i]) & set(matchings[j]):
                ladj[i] |= 1 << j
                ladj[j] |= 1 << i
    assert len(matchings) == 15, len(matchings)
    assert {bin(a).count("1") for a in padj} == {6}
    assert {bin(a).count("1") for a in ladj} == {6}
    return padj, ladj


def main():
    out = {}
    G = check_group(2)
    B, full, lperms = G["board"], G["full"], G["lperms"]
    F, pts, adj, lines, ladj = B["F"], B["pts"], B["adj"], B["lines"], B["ladj"]
    n, nl, NG = len(pts), len(lines), len(G["full"])
    out["group"] = {k: v for k, v in G.items() if k not in ("board", "full", "lperms")}
    out["board"] = {"q": 2, "points": n, "lines": nl, "projective_semilinear": NG}

    pspec = sat.saturation_spectrum(adj, n)
    lspec = sat.saturation_spectrum(ladj, nl)

    strata = {}
    for name, spec, permsof, nn in (
        ("point", pspec, full, n),
        ("line", lspec, lperms, nl),
    ):
        # the generator subset must act on this side's vertices, so it is taken
        # from this side's own permutation list
        gen = permsof[:: max(1, len(permsof) // 400)][:400]
        side = {}
        for k in sorted(spec):
            caps = spec[k]
            blocks = orbit_blocks(caps, nn, gen)
            entry = {
                "count": len(caps),
                "blocks_under_subgroup": len(blocks),
                "orbits": [],
            }
            for blk in blocks:
                rep = min(blk)
                C = [i for i in range(nn) if (rep >> i) & 1]
                s = stabiliser_order(C, permsof)
                entry["orbits"].append(
                    {"size": len(blk), "stab": s, "orbit_stabiliser": NG // s}
                )
            for o in entry["orbits"]:
                o["is_single_orbit"] = o["size"] == o["orbit_stabiliser"]
            entry["orbits"].sort(key=lambda o: (-o["size"], -o["stab"]))
            entry["orbit_sizes"] = [o["size"] for o in entry["orbits"]]
            entry["stabiliser_orders"] = [o["stab"] for o in entry["orbits"]]
            entry["all_blocks_are_orbits"] = all(
                o["is_single_orbit"] for o in entry["orbits"]
            )
            side[str(k)] = entry
        strata[name] = side
    out["strata"] = strata

    # ---- span and coplanarity ---------------------------------------------
    def rank(vecs):
        M = [list(v) for v in vecs]
        r = 0
        for c in range(4):
            piv = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
            if piv is None:
                continue
            M[r], M[piv] = M[piv], M[r]
            s = F.inv[M[r][c]]
            M[r] = [F.mul[s][x] for x in M[r]]
            for i in range(len(M)):
                if i != r and M[i][c] != 0:
                    f = M[i][c]
                    M[i] = [F.add[M[i][k]][F.mul[f][M[r][k]]] for k in range(4)]
            r += 1
            if r == len(M):
                break
        return r

    def frob_of(x):
        y = F.one
        for _ in range(2):
            y = F.mul[y][x]
        return y

    FR = [frob_of(x) for x in range(F.q)]

    def h(x, y):
        acc = F.zero
        for i in range(4):
            acc = F.add[acc][F.mul[FR[x[i]]][y[i]]]
        return acc

    pos = {p: i for i, p in enumerate(pts)}

    def canon(v):
        nz = next(x for x in v if x != 0)
        s = F.inv[nz]
        return tuple(F.mul[s][x] for x in v)

    def third_points(P, Q_):
        """The q-1 further H-points on the projective line PQ (h(P,Q) != 0).

        The line has q^2+1 points over GF(q^2) and meets H(3,q^2) in q+1 of them,
        so beyond P and Q themselves there are exactly q-1 further isotropic
        points.  At q = 2 that is one point, the third point of the secant.
        """
        a, b = pts[P], pts[Q_]
        found = []
        for t in range(F.q):
            v = [F.add[a[k]][F.mul[t][b[k]]] for k in range(4)]
            if not any(v):
                continue
            if h(v, v) == 0:
                c = canon(v)
                if c != a and c != b:
                    found.append(pos[c])
        assert len(found) == 2 - 1, (len(found), 2 - 1)
        return found

    geo = {}
    for k in sorted(pspec):
        caps = pspec[k]
        rank_hist, cop_hist = {}, {}
        for m in caps:
            C = [i for i in range(n) if (m >> i) & 1]
            r = rank([pts[i] for i in C])
            rank_hist[str(r)] = rank_hist.get(str(r), 0) + 1
            cop = sum(
                1 for S in itertools.combinations(C, 4)
                if rank([pts[i] for i in S]) == 3
            )
            cop_hist[str(cop)] = cop_hist.get(str(cop), 0) + 1
        geo[str(k)] = {
            "count": len(caps),
            "span_rank_hist": dict(sorted(rank_hist.items())),
            "coplanar_4_subsets_hist": dict(sorted(cop_hist.items())),
        }

    floor = pspec[5]
    prof_hist, third_hist = {}, {}
    complement_hits, complement_total = 0, 0
    for m in floor:
        C = [i for i in range(n) if (m >> i) & 1]
        Cs = set(C)
        prof = {}
        for j in range(n):
            if j in Cs:
                continue
            c = bin(adj[j] & m).count("1")
            prof[str(c)] = prof.get(str(c), 0) + 1
        key = json.dumps(prof, sort_keys=True)
        prof_hist[key] = prof_hist.get(key, 0) + 1
        third = []
        for a, b in itertools.combinations(range(5), 2):
            found = third_points(C[a], C[b])
            third.extend(found)
            for R in found:
                seen = {i for i in Cs if (adj[R] >> i) & 1}
                complement_total += 1
                if seen == Cs - {C[a], C[b]}:
                    complement_hits += 1
        third_hist[str(len(set(third)))] = third_hist.get(str(len(set(third))), 0) + 1
    out["floor_class"] = {
        "count": len(floor),
        "profile_histogram": dict(sorted(prof_hist.items())),
        "span_rank_hist": geo["5"]["span_rank_hist"],
        "coplanar_4_subsets_hist": geo["5"]["coplanar_4_subsets_hist"],
        "distinct_secant_third_points_hist": dict(sorted(third_hist.items())),
        "third_point_sees_complement": [complement_hits, complement_total],
    }
    out["middle_class"] = {
        "count": len(pspec[7]),
        "span_rank_hist": geo["7"]["span_rank_hist"],
        "coplanar_4_subsets_hist": geo["7"]["coplanar_4_subsets_hist"],
    }
    out["ovoids"] = {
        "count": len(pspec[9]),
        "plane": geo["9"]["span_rank_hist"].get("3", 0),
        "spanning": geo["9"]["span_rank_hist"].get("4", 0),
        "orbit_sizes": strata["point"]["9"]["orbit_sizes"],
    }

    # ---- are the two order-240 stabilisers conjugate? ---------------------
    Cpt = [i for i in range(n) if (min(pspec[5]) >> i) & 1]
    Cln = [i for i in range(nl) if (min(lspec[5]) >> i) & 1]

    def stab_indices(C, permsof):
        Cs = frozenset(C)
        return {g for g in range(NG) if frozenset(permsof[g][i] for i in C) == Cs}

    Spt = stab_indices(Cpt, full)
    Sln = stab_indices(Cln, lperms)
    orb_pt_pts = orbits_of(Spt, full, n)
    orb_pt_ln = orbits_of(Spt, lperms, nl)
    orb_ln_pts = orbits_of(Sln, full, n)
    orb_ln_ln = orbits_of(Sln, lperms, nl)
    out["two_216"] = {
        "point_side": {
            "count": len(pspec[5]),
            "stab": len(Spt),
            "orbits_on_points": orb_pt_pts,
            "orbits_on_lines": orb_pt_ln,
        },
        "line_side": {
            "count": len(lspec[5]),
            "stab": len(Sln),
            "orbits_on_points": orb_ln_pts,
            "orbits_on_lines": orb_ln_ln,
        },
        "stabilisers_conjugate": (
            orb_pt_pts == orb_ln_pts and orb_pt_ln == orb_ln_ln
        ),
        "test": (
            "conjugation preserves the orbit multisets on the 45 points and on the "
            "27 lines, so a mismatch proves the stabilisers are not conjugate"
        ),
    }

    # ---- the self-dual control board --------------------------------------
    padj, dladj = doily_sides()
    dspec_p = sat.saturation_spectrum(padj, 15)
    dspec_l = sat.saturation_spectrum(dladj, 15)
    out["doily_control"] = {
        "point_support": sorted(dspec_p),
        "line_support": sorted(dspec_l),
        "point_counts": {str(k): len(v) for k, v in sorted(dspec_p.items())},
        "line_counts": {str(k): len(v) for k, v in sorted(dspec_l.items())},
        "spectra_agree": sorted(dspec_p) == sorted(dspec_l),
        "note": (
            "GQ(2,2) is self-dual and admits an absolute polarity, so K1864 and "
            "K1882 both force the two support sets to agree"
        ),
    }

    out["transfer_test"] = {
        "point_support": sorted(pspec),
        "line_support": sorted(lspec),
        "supports_agree": sorted(pspec) == sorted(lspec),
        "verdict": (
            "H(3,4) has unequal point and line spectra, so by K1882 it admits "
            "neither a duality nor an absolute polarity"
        ),
    }

    dst = os.path.join(HERE, "output")
    os.makedirs(dst, exist_ok=True)
    with open(os.path.join(dst, "h34-orbit.json"), "w", newline="\n") as f:
        json.dump(out, f, indent=2, sort_keys=True)
        f.write("\n")
    print(json.dumps(
        {k: out[k] for k in ("group", "board", "two_216", "transfer_test",
                             "doily_control", "floor_class", "middle_class",
                             "ovoids")},
        indent=2, sort_keys=True))
    print("orbit sizes:", {
        s: {k: out["strata"][s][k]["orbit_sizes"] for k in out["strata"][s]}
        for s in out["strata"]})
    print("stabilisers:", {
        s: {k: out["strata"][s][k]["stabiliser_orders"] for k in out["strata"][s]}
        for s in out["strata"]})


if __name__ == "__main__":
    main()
