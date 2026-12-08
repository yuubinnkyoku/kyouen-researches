"""Driver: interaction algebra and swap rigidity of cap families.

Deterministic, exact integer output only.  Run from this directory:
    uv run --locked python run.py
"""

import json
import os
import sys

import exchange as E

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")

BOARDS = {}


def board(name):
    if name in BOARDS:
        return BOARDS[name]
    if name == "doily":
        b = E.doily()
    elif name == "H(3,4)":
        b = E.herm_board()
    elif name == "GQ(2,4)":
        # the line side of H(3,4): vertices are the 27 lines, adjacent if they meet
        h = E.herm_board()
        b = {"name": "GQ(2,4)", "n": len(h["lines"]), "adj": h["ladj"],
             "ladj": None, "lines": None}
    elif name == "W(3,4)":
        b = E.symp_board(4)
    elif name == "W(3,3)":
        b = E.symp_board(3)
    else:
        raise KeyError(name)
    BOARDS[name] = b
    return b


# (board, cap size) -> the strata that are computed
STRATA = [
    ("doily", 3), ("doily", 5),
    ("H(3,4)", 5), ("H(3,4)", 7), ("H(3,4)", 9),
    ("GQ(2,4)", 5), ("GQ(2,4)", 6),
    ("W(3,4)", 5), ("W(3,4)", 17),
    # out of sample: W(3,3) was not used to form the distance law, and its
    # 7-caps are the maximum caps by K1824's mu(3) = 7
    ("W(3,3)", 7),
]

TRIPLE_LIMIT = 300      # strata up to this size get the full p^l_ij census
SAMPLE_CAPS = 50        # larger strata get a deterministic subsample
EXACT_DIAM = 500        # components larger than this get a lower bound


def class_masks(M, N, classes, rows):
    """For each of the first `rows` caps and class i, the bitmask of caps at
    relation i from that cap.  `rows` bounds the O(rows*N) big-integer work."""
    idx = {c: t for t, c in enumerate(classes)}
    d = len(classes)
    out = [[0] * d for _ in range(rows)]
    for a in range(rows):
        row = a * N
        seen = out[a]
        for b in range(N):
            if a == b:
                continue
            seen[idx[M[row + b]]] |= 1 << b
    return out


def refine(masks, M, sample=None):
    """How much structure does intersection size see?

    For every ordered pair (a, b) at a fixed intersection size l, record the
    vector of counts

        v[i][j] = #{c : |a cap c| = i, |b cap c| = j}

    over the other caps c.  If that vector is the same for every pair at class
    l, then the intersection numbers p^l_ij are well defined and the family is
    a coherent configuration with respect to intersection size.  If a class
    carries several distinct vectors then intersection size alone is a
    coarsening: the pairs at that class fall into more than one orbit, and no
    argument that knows only intersection numbers can tell those pairs apart.

    `sample` restricts to pairs starting at the first `sample` caps, which makes
    the result a lower bound on the refinement; it is flagged when used.
    """
    N = len(masks)
    classes = sorted({M[i * N + j] for i in range(N) for j in range(N)
                      if i != j})
    d = len(classes)
    hi = N if sample is None else min(N, sample)
    cmask = class_masks(M, N, classes, hi)

    # Sampling restricts BOTH ends of a pair to the sample: the vector needs
    # the mask of b as well as of a, so a one-sided sample would index past the
    # masks that were built.
    fibres = {l: {} for l in classes}
    checked = 0
    for a in range(hi):
        rowa = a * N
        for b in range(hi):
            if a == b:
                continue
            l = M[rowa + b]
            excl = ~((1 << a) | (1 << b))
            vec = []
            for i in range(d):
                si = cmask[a][i]
                for j in range(d):
                    vec.append((si & cmask[b][j] & excl).bit_count())
            key = tuple(vec)
            fibres[l][key] = fibres[l].get(key, 0) + 1
            checked += 1

    is_scheme = all(len(f) == 1 for f in fibres.values())
    scale = 1
    out = {
        "classes": classes,
        "is_scheme": is_scheme,
        "sampled": sample is not None,
        "pairs_checked": checked,
        "fibres": {str(l): [[list(k), v * scale]
                            for k, v in sorted(f.items())]
                   for l, f in fibres.items()},
    }
    if is_scheme:
        table = {l: list(fibres[l].keys())[0] for l in classes}
        mats, polys = {}, {}
        for i, ci in enumerate(classes):
            mat = [[table[classes[l]][i * d + j] for j in range(d)]
                   for l in range(d)]
            mats[str(ci)] = mat
            polys[str(ci)] = E.char_poly(mat)
        out["p"] = {str(l): list(table[l]) for l in classes}
        out["matrices"] = mats
        out["char_polys"] = polys
    return out


def layers(M, N, k, minsep):
    """Components and diameters of the d-swap graphs.

    The d-swap graph is the union of the relations R_j with j >= k - d, so the
    smallest d at which it has any edge is the minimum separation.  The loop
    runs to that depth and stops as soon as the family is connected, so the
    reported depths are exactly the ones that decide the exchange distance.
    """
    out = []
    # Search two depths past the minimum separation, so that a family which is
    # still disconnected at its own minimum separation is reported as such
    # with a real exchange distance rather than being truncated at minsep.
    stop = min(max(minsep, 1) + 2, k - 1)
    for d in range(1, stop + 1):
        floor = k - d
        if floor <= 0:
            break
        nbrs = E.layer_graph(M, N, floor)
        comps = E.components(nbrs)
        diams = E.diameters(nbrs, exact_limit=EXACT_DIAM)
        out.append({
            "d": d,
            "floor": floor,
            "edges": sum(len(s) for s in nbrs) // 2,
            "components": len(comps),
            "largest": len(comps[0]) if comps else 0,
            "connected": len(comps) == 1,
            "diameters": diams,
        })
        if len(comps) == 1:
            break
    return out


def stratum(board_name, k):
    b = board(board_name)
    adj, n = b["adj"], b["n"]
    masks, info = E.maximal_caps(adj, n, k)
    N = len(masks)

    for m in masks:
        assert E.is_cap(adj, m), "enumerated mask is not a cap"
        assert E.is_maximal(adj, n, m), "enumerated mask is not maximal"

    M = E.intersection_table(masks)
    profs = E.profiles(masks, M)
    summary = E.profile_summary(profs)
    regular = len(summary) == 1

    nbrs, swapinfo = E.exchange_graph(adj, n, masks)
    comps = E.components(nbrs)
    edges = sum(len(s) for s in nbrs) // 2
    val = sorted({len(s) for s in nbrs})

    # Summing each cap's own count at intersection k-1 is valid whether or not
    # the profile is uniform, so the edge identity is a real check everywhere.
    # Using N * profile[k-1] // 2 instead would report a spurious disagreement
    # on the one stratum whose profile varies.
    predicted_edges = sum(p.get(k - 1, 0) for p in profs) // 2

    # The separation is a property of the table, not of profile uniformity:
    # a stratum whose profile varies still has a well defined maximum
    # intersection, hence a well defined minimum separation.
    classes = sorted({M[i * N + j] for i in range(N) for j in range(N)
                      if i != j})
    minsep = k - max(classes)
    out = {
        "board": board_name,
        "board_points": n,
        "k": k,
        "caps": N,
        "enum_nodes": info["nodes"],
        "profile_regular": regular,
        "profiles": summary,
        "classes": classes,
        "min_separation": minsep,
        "exchange": {
            "valency_set": val,
            "edges": edges,
            "swaps": swapinfo["swaps"],
            "escaped": swapinfo["escaped"],
            "components": len(comps),
            "component_sizes": [len(c) for c in comps][:8],
            "diameters": E.diameters(nbrs, exact_limit=EXACT_DIAM),
        },
        "edge_identity": {
            "from_profile": predicted_edges,
            "from_graph": edges,
            "agree": predicted_edges == edges,
            "swap_identity": 2 * edges + swapinfo["escaped"]
            == swapinfo["swaps"],
        },
        "layers": layers(M, N, k, minsep or 1),
    }
    out["refine"] = refine(
        masks, M, sample=None if N <= TRIPLE_LIMIT else SAMPLE_CAPS)
    out["fibre_counts"] = {l: len(f) for l, f in out["refine"]["fibres"].items()}
    return out, masks


def main():
    os.makedirs(OUT, exist_ok=True)
    results = []
    by_board = {}
    for name, k in STRATA:
        rec, masks = stratum(name, k)
        by_board.setdefault(name, {})[k] = masks
        results.append(rec)
        lay = ["d%d:%d/%d" % (L["d"], L["components"], L["largest"])
               for L in rec["layers"]]
        print("%-8s k=%2d caps=%6d val=%s minsep=%s fibres=%s layers=%s"
              % (name, k, rec["caps"], rec["exchange"]["valency_set"],
                 rec["min_separation"], rec["fibre_counts"], " ".join(lay)),
              flush=True)

    flags = []
    for name, sizes in by_board.items():
        small = sorted(sizes)
        for a in small:
            for b in small:
                if a >= b:
                    continue
                counts = E.flag_counts(sorted(sizes[a]), sorted(sizes[b]))
                flags.append({
                    "board": name, "small": a, "large": b,
                    "distinct_counts": sorted(set(counts)),
                    "min": min(counts), "max": max(counts),
                    "total_flags": sum(counts),
                })

    payload = {"strata": results, "flags": flags}
    path = os.path.join(OUT, "exchange.json")
    with open(path, "w", newline="\n") as fh:
        json.dump(payload, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("wrote", path)


if __name__ == "__main__":
    sys.exit(main())
