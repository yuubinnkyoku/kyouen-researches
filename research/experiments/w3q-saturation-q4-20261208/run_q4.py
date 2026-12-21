"""The saturation spectrum of W(3,q) at q = 4, on both sides.

Rounds 50-53 built the extremal theory of saturated (maximal) partial ovoids of
W(3,q).  Round 53 proved the floor: every maximal cap has size >= q+1, equality
holds exactly for the q+1 points of a non-degenerate 2-space, and that happens
q^2(q^2+1) times.  Its spectrum table stopped at the prime boards q = 2, 3, 5,
because geom.py canonicalises points with pow(c, q-2, q), which is a modular
inverse only when q is prime.  This driver uses a real GF(p^m) (copied from
w3q-both-sides-spectrum-20261206/gfext.py) so that q = 4 is reachable, and it
never assumes the geometry: every board is built twice and the SRG parameters
are asserted for both sides.

Two independent facts make q = 4 the sharp board to test.

1.  K1831 predicts the minimum stratum exactly: |C| = q+1 for a maximal cap iff
    C is the point set of a non-degenerate 2-space, and there are q^2(q^2+1) of
    those.  At q = 4 that is 272, a number the census must reproduce.

2.  For q even, Q(4,q) is isomorphic to W(3,q).  The line side of W(3,q) is, by
    duality, the point side of Q(4,q), so at q = 4 the two sides must have the
    *same* spectrum including multiplicities.  At q = 3 they differ
    ({4,7} vs {5,8,10}, K1832), which is what makes this a test of the geometry
    rather than a tautology.

Calibration is not optional here: the same driver recomputes the q = 2 and q = 3
spectra, which K1832 fixed independently with a different geometry module, and
the q = 2 line side, which must agree with its point side.
"""

import json
import os
import sys
import time

import gfext
import sat

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")

FIELDS = {
    2: lambda: gfext.GF(2, 1, [0, 1]),
    3: lambda: gfext.GF(3, 1, [0, 1]),
    4: lambda: gfext.GF(2, 2, [1, 1, 1]),        # x^2 + x + 1 over F_2
}


def bilin(F, x, y):
    t1 = F.mul[x[0]][y[1]]
    t2 = F.mul[x[1]][y[0]]
    t3 = F.mul[x[2]][y[3]]
    t4 = F.mul[x[3]][y[2]]
    return F.sub(F.add[t1][t3], F.add[t2][t4])


def srg_report(adj):
    n = len(adj)
    deg = sorted({adj[i].bit_count() for i in range(n)})
    lam, mu = set(), set()
    for u in range(n):
        for v in range(u + 1, n):
            c = (adj[u] & adj[v]).bit_count()
            (lam if (adj[u] >> v) & 1 else mu).add(c)
    return {"n": n, "degrees": deg, "lambda": sorted(lam), "mu": sorted(mu)}


def board(q):
    """Points, lines, point adjacency and line adjacency of W(3,q) over GF(q)."""
    F = FIELDS[q]()
    assert F.is_field(), q
    pts, lines, N = gfext.build(F)

    # Model A: adjacent iff the alternating form vanishes.
    adjA = [0] * len(pts)
    for i, p in enumerate(pts):
        for j in range(i + 1, len(pts)):
            if bilin(F, p, pts[j]) == 0:
                adjA[i] |= 1 << j
                adjA[j] |= 1 << i

    # Model B: adjacent iff a common totally isotropic line contains both.
    adjB = [0] * len(pts)
    for s in lines:
        idx = sorted(s)
        for i in idx:
            for j in idx:
                if i != j:
                    adjB[i] |= 1 << j
    assert adjA == adjB, "the two models disagree at q=%d" % q

    srg = srg_report(adjA)
    assert srg == {"n": (q + 1) * (q * q + 1), "degrees": [q * q + q],
                   "lambda": [q - 1], "mu": [q + 1]}, srg

    # Line side: vertices are lines of W(3,q), adjacent iff they meet.
    nl = len(lines)
    sets = [set(s) for s in lines]
    lad = [0] * nl
    for i in range(nl):
        for j in range(i + 1, nl):
            if sets[i] & sets[j]:
                lad[i] |= 1 << j
                lad[j] |= 1 << i
    lsrg = srg_report(lad)
    assert lsrg["n"] == (q + 1) * (q * q + 1), lsrg
    assert lsrg["degrees"] == [q * q + q], lsrg
    assert lsrg["lambda"] == [q - 1], lsrg
    assert lsrg["mu"] == [q + 1], lsrg

    return {"q": q, "F": F, "pts": pts, "lines": lines,
            "point_adj": adjA, "line_adj": lad,
            "point_srg": srg, "line_srg": lsrg}


def census(adj, n, kmin, kmax, node_cap, q=0, keep=6, with_profile=False,
           nfull=0):
    """Count maximal caps of each size; verify the kept witnesses by hand.

    With with_profile the profile n_t is tabulated for *every* enumerated cap,
    not just the kept witnesses.  The pinned-vertex search loses nothing here:
    the group is transitive on points, so every orbit of caps contains a cap
    through the pinned vertex and the set of profiles seen is complete.
    """
    rows = {}
    for k in range(kmin, kmax + 1):
        t0 = time.time()
        tally = {}
        hook = None
        if with_profile:
            def hook(mask, _tally=tally):
                key = tuple(sat.profile(adj, nfull, mask)[:nfull + 1])
                _tally[key] = _tally.get(key, 0) + 1
        r = sat.enumerate_maximal_caps(adj, n, k, fix0=True,
                                       node_cap=node_cap, keep=keep,
                                       on_cap=hook)
        nfix = r["count_fixed"]
        row = {"count_fixed": nfix, "count_all": r["count_all"],
               "nodes": r["nodes"], "exhausted": bool(r["exhausted"])}
        if r["exhausted"]:
            assert nfix * n % k == 0, (k, nfix, n)
            assert nfix * n // k == r["count_all"], (k, nfix, n)
            row["witnesses"] = []
            for idx in r["samples"]:
                mask = 0
                for i in idx:
                    mask |= 1 << i
                assert mask.bit_count() == k, (k, idx)
                assert sat.is_cap(adj, mask), (k, idx)
                assert sat.is_maximal(adj, n, mask), (k, idx)
                row["witnesses"].append(sorted(idx))
            assert len(row["witnesses"]) == min(keep, nfix), (
                k, len(row["witnesses"]), nfix)
        if with_profile and r["exhausted"]:
            assert sum(tally.values()) == nfix, (k, sum(tally.values()), nfix)
            row["profiles"] = {",".join(str(x) for x in prof): cnt
                               for prof, cnt in sorted(tally.items())}
            row["profile_classes"] = len(tally)
            # The three moment identities hold for every maximal cap, so they
            # are checked on all of them, not on a sample.
            deg = adj[0].bit_count()
            for prof in tally:
                assert sum(prof) == n - k, (k, prof)
                assert sum(t * prof[t] for t in range(len(prof))) == k * deg, (
                    k, prof)
                assert sum(t * (t - 1) // 2 * prof[t]
                           for t in range(len(prof))) == (
                               k * (k - 1) // 2 * (q + 1)), (k, prof)
        rows[int(k)] = row
    return rows


def span_dim(F, pts, idx):
    """Dimension over GF(q) of the span of the given points."""
    rows = [list(pts[i]) for i in idx]
    dim = 0
    for col in range(4):
        piv = None
        for r in range(dim, len(rows)):
            if rows[r][col] != 0:
                piv = r
                break
        if piv is None:
            continue
        rows[dim], rows[piv] = rows[piv], rows[dim]
        inv = F.inv[rows[dim][col]]
        rows[dim] = [F.mul[inv][x] for x in rows[dim]]
        for r in range(len(rows)):
            if r != dim and rows[r][col] != 0:
                f = rows[r][col]
                rows[r] = [F.sub(rows[r][c], F.mul[f][rows[dim][c]])
                           for c in range(4)]
        dim += 1
        if dim == 4:
            break
    return dim


def run_board(q, node_cap=30_000_000):
    t0 = time.time()
    B = board(q)
    n = len(B["pts"])
    res = {
        "q": q,
        "v": n,
        "point_srg": B["point_srg"],
        "line_srg": B["line_srg"],
        "point_census": census(B["point_adj"], n, q, q * q + 2, node_cap, q=q,
                               with_profile=True, nfull=n),
        "line_census": census(B["line_adj"], n, q, q * q + 2, node_cap, q=q),
    }

    def spectrum(key):
        return {str(k): r["count_all"] for k, r in res[key].items()
                if r["exhausted"] and r["count_all"]}

    res["point_spectrum"] = spectrum("point_census")
    res["line_spectrum"] = spectrum("line_census")
    res["sides_agree"] = res["point_spectrum"] == res["line_spectrum"]

    # K1831 on the minimum stratum.
    pt = {int(k): v for k, v in res["point_spectrum"].items()}
    res["floor"] = q + 1
    res["floor_predicted_count"] = q * q * (q * q + 1)
    res["floor_count"] = pt.get(q + 1, 0)
    res["floor_ok"] = res["floor_count"] == res["floor_predicted_count"]

    # Geometric identification of the floor stratum, over GF(q) itself.
    floor = res["point_census"].get(q + 1, {}).get("witnesses") or []
    dims = [span_dim(B["F"], B["pts"], idx) for idx in floor]
    res["floor_span_dims"] = dims
    res["floor_span_ok"] = bool(dims) and set(dims) == {2}

    res["profile_classes"] = {k: row.get("profile_classes", 0)
                              for k, row in res["point_census"].items()}

    # Self-duality at even q forces #spreads = #ovoids; K1820 gives q^2(q^2-1)/2.
    res["k1820_spread_formula"] = q * q * (q * q - 1) // 2
    res["spreads_found"] = res["line_spectrum"].get(str(q * q + 1))
    res["ovoids_found"] = res["point_spectrum"].get(str(q * q + 1))
    # K1820 counts spreads of W(3,q) = maximal partial spreads of size q^2+1,
    # i.e. the top of the line-side spectrum.  The ovoid end is a separate
    # question: at odd q no ovoid exists, which is why only the spread end is
    # asserted against the formula.
    res["k1820_ok"] = res["spreads_found"] == res["k1820_spread_formula"]

    res["max_cap_size"] = max(pt) if pt else None
    res["total_maximal"] = sum(pt.values())
    res["all_sizes_odd"] = all(k % 2 == 1 for k in pt)
    res["missing_below_max"] = [k for k in range(q + 1, (max(pt) if pt else q) + 1)
                                if k not in pt]
    return res


def main():
    os.makedirs(OUT, exist_ok=True)
    todo = [int(x) for x in sys.argv[1:]] or [2, 3, 4]
    assert set(todo) <= {2, 3, 4}, todo
    for q in todo:
        res = run_board(q)
        path = os.path.join(OUT, "q%d.json" % q)
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(res, fh, sort_keys=True, indent=2)
            fh.write("\n")
        print("q=%d v=%d point=%s line=%s agree=%s all_odd=%s floor=%d/%d "
              "span=%s missing=%s total=%d k1820=%s shapes=%s" % (
                  q, res["v"], res["point_spectrum"], res["line_spectrum"],
                  res["sides_agree"], res["all_sizes_odd"],
                  res["floor_count"], res["floor_predicted_count"],
                  res["floor_span_ok"], res["missing_below_max"],
                  res["total_maximal"], res["k1820_ok"],
                  res["profile_classes"]), flush=True)


if __name__ == "__main__":
    main()
