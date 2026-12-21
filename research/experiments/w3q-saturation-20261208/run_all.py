"""Deterministic driver for the smallest-saturated-partial-ovoid round.

Writes output/saturation.json (byte-stable: sorted keys, fixed seeds, no wall
clock).  Every number is recomputed from coordinates.

    python run_all.py            # about 40 s
    W3Q_LONG=1 python run_all.py # also decides the line side at k = 9, about 3.5 min

The line-side probe at k = 9 costs 4.0M nodes and is behind the flag so that
the default run stays short; the shipped JSON was produced with W3Q_LONG=1.
"""

import hashlib
import json
import os
import sys

import geom
import sat

SEED_GREEDY = 20261208
N_GREEDY = 300
SEED_SHRINK = 12
N_SHRINK = 1500
NODE_CAP = 300_000
LINE_NODE_CAP = 4_200_000
LONG = os.environ.get("W3Q_LONG") == "1"
HERE = os.path.dirname(os.path.abspath(__file__))


def line_graph(q, pts):
    """The dual board: vertices are the lines, adjacent iff they meet."""
    lines = geom.isotropic_lines(q, pts)
    n = len(lines)
    adj = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            if lines[i] & lines[j]:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    return adj, n


def counting_floor(adj, n):
    deg = bin(adj[0]).count("1")
    k = 1
    while k * deg < n - k:
        k += 1
    return k


def witness_report(q, adj, n, masks):
    """Independent verification of a witness plus the profile identity."""
    rows = []
    for mask in masks:
        counts = sat.profile(adj, n, mask)
        rows.append(
            {
                "points": sorted(i for i in range(n) if (mask >> i) & 1),
                "size": mask.bit_count(),
                "is_cap": sat.is_cap(adj, mask),
                "is_maximal": sat.is_maximal(adj, n, mask),
                "profile": counts[1: q + 3],
                "profile_identity": sat.profile_identity(q, mask.bit_count(), counts),
            }
        )
    assert all(r["is_cap"] and r["is_maximal"] for r in rows), "bad witness"
    assert all(r["profile_identity"]["ok"] for r in rows), "profile identity failed"
    return rows


def hyperplane_census(q, pts, adj, target):
    """Does any hyperplane contain a cap of size `target`?

    A cap lies in its own span, so a cap of size >= target spans the whole
    space exactly when no hyperplane contains one.  Asking each hyperplane
    for a cap of size exactly `target` is bounded by the number of caps of
    size < target; asking for the cap number of every hyperplane would
    enumerate all of its caps and is not affordable.
    """
    funcs = sorted({geom.normalize(v, q) for v in
                    [(a, b, c, d) for a in range(q) for b in range(q)
                     for c in range(q) for d in range(q) if any((a, b, c, d))]})
    hits = 0
    for f in funcs:
        H = [i for i, p in enumerate(pts)
             if sum(f[k] * p[k] for k in range(4)) % q == 0]
        pos = {v: j for j, v in enumerate(H)}
        sub = [0] * len(H)
        for j, v in enumerate(H):
            for w in H:
                if w != v and (adj[v] >> w) & 1:
                    sub[j] |= 1 << pos[w]
        if sat.caps_of_size(sub, len(H), target):
            hits += 1
    return {
        "hyperplanes": len(funcs),
        "target": target,
        "hyperplanes_with_target_cap": hits,
        "max_cap_in_hyperplane": target - 1 if hits == 0 else "at least %d" % target,
    }


def decide_sweep(adj, n, lo, hi, node_cap):
    """Existence decisions from the fail-first search (verdicts, no counts)."""
    out = {}
    for k in range(lo, hi + 1):
        r = sat.find_independent_dominating(adj, n, k, node_cap=node_cap)
        verdict = {"found": "exists", "none": "none", "budget": "undecided"}
        out[str(k)] = {
            "verdict": verdict[r["status"]],
            "nodes": r["nodes"],
            "witness": r["witness"],
        }
    return out


def exact_sweep(adj, n, lo, hi, node_cap, keep=1):
    out = {}
    for k in range(lo, hi + 1):
        r = sat.enumerate_maximal_caps(adj, n, k, fix0=True, node_cap=node_cap,
                                       keep=keep)
        if r["exhausted"]:
            verdict = "none" if r["count_fixed"] == 0 else "exists"
        else:
            verdict = "exists" if r["count_fixed"] else "undecided"
        out[str(k)] = {
            "verdict": verdict,
            "count_fixed0": r["count_fixed"],
            "count_all": r["count_all"] if r["exhausted"] else None,
            "nodes": r["nodes"],
            "exhausted": r["exhausted"],
            "sample": r["samples"][0] if r["samples"] else None,
        }
    return out


def main():
    out = {
        "meta": {
            "round": 53,
            "topic": "smallest saturated partial ovoid (independent domination) of W(3,q)",
            "seeds": {"greedy": SEED_GREEDY, "shrink": SEED_SHRINK},
            "node_caps": {"point": NODE_CAP, "line": LINE_NODE_CAP, "long": LONG},
            "source_sha256": {},
        },
        "boards": {},
    }
    for name in ("sat.py", "geom.py", "run_all.py"):
        with open(os.path.join(HERE, name), "rb") as fh:
            out["meta"]["source_sha256"][name] = hashlib.sha256(fh.read()).hexdigest()

    # ---- q = 2, 3: exhaustive saturation spectrum on both sides ------------
    for q in (2, 3):
        info, adj = geom.validate(q)
        n = info["n"]
        spec = sat.saturation_spectrum(adj, n)
        ladj, ln = line_graph(q, geom.points(q))
        lspec = sat.saturation_spectrum(ladj, ln)
        out["boards"][str(q)] = {
            "v": n,
            "srg": {"k": info["degree"], "lambda": info["lambda_set"],
                    "mu": info["mu_set"]},
            "models_agree": info["models_agree"],
            "point_spectrum": {str(k): len(v) for k, v in sorted(spec.items())},
            "point_minimum": min(spec),
            "point_minimum_witnesses": witness_report(q, adj, n, spec[min(spec)][:3]),
            "point_maximum": max(spec),
            "maximum_witness_profile": witness_report(q, adj, n, spec[max(spec)][:1]),
            "point_counting_floor": counting_floor(adj, n),
            "line_v": ln,
            "line_spectrum": {str(k): len(v) for k, v in sorted(lspec.items())},
            "line_minimum": min(lspec),
            "line_counting_floor": counting_floor(ladj, ln),
            "minimal_stratum": sat.minimal_stratum(q),
        }

    # ---- q = 5 -------------------------------------------------------------
    q = 5
    info, adj = geom.validate(q)
    n = info["n"]
    pts = geom.points(q)
    ladj, ln = line_graph(q, pts)

    rng = sat.Xor(SEED_GREEDY)
    hist = {}
    first = {}
    for _ in range(N_GREEDY):
        m = sat.greedy_maximal(adj, n, rng)
        size = m.bit_count()
        hist[size] = hist.get(size, 0) + 1
        first.setdefault(size, m)

    lrng = sat.Xor(SEED_GREEDY)
    lhist = {}
    lfirst = {}
    for _ in range(N_GREEDY):
        m = sat.greedy_maximal(ladj, ln, lrng)
        size = m.bit_count()
        lhist[size] = lhist.get(size, 0) + 1
        lfirst.setdefault(size, m)

    shrink = sat.shrink_multi(adj, n, N_SHRINK, SEED_SHRINK)
    lshrink = sat.shrink_multi(ladj, ln, N_SHRINK, SEED_SHRINK)

    point_exact = exact_sweep(adj, n, q + 1, 18, NODE_CAP)
    line_exact = decide_sweep(ladj, ln, q + 1, 9 if LONG else 8, LINE_NODE_CAP)

    out["boards"]["5"] = {
        "v": n,
        "srg": {"k": info["degree"], "lambda": info["lambda_set"],
                "mu": info["mu_set"]},
        "models_agree": info["models_agree"],
        "minimal_stratum": sat.minimal_stratum(q),
        "point_counting_floor": counting_floor(adj, n),
        "point_greedy_histogram": {str(k): v for k, v in sorted(hist.items())},
        "point_greedy_witnesses": witness_report(
            q, adj, n, [first[k] for k in sorted(first)]),
        "point_shrink_sizes": sorted(shrink),
        "point_shrink_witness": witness_report(q, adj, n, [shrink[min(shrink)]]),
        "point_exact": point_exact,
        "line_v": ln,
        "line_counting_floor": counting_floor(ladj, ln),
        "line_greedy_histogram": {str(k): v for k, v in sorted(lhist.items())},
        "line_greedy_witnesses": witness_report(
            q, ladj, ln, [lfirst[k] for k in sorted(lfirst)]),
        "line_shrink_sizes": sorted(lshrink),
        "line_shrink_witness": witness_report(q, ladj, ln,
                                              [lshrink[min(lshrink)]]),
        "line_exact": line_exact,
        "hyperplane_census": hyperplane_census(q, pts, adj, q + 2),
    }

    path = os.path.join(HERE, "output", "saturation.json")
    blob = json.dumps(out, sort_keys=True, indent=1, ensure_ascii=True)
    with open(path, "wb") as fh:
        fh.write(blob.encode("utf-8") + b"\n")
    print("wrote", path, len(blob) + 1, "bytes")
    print("sha256", hashlib.sha256(blob.encode("utf-8") + b"\n").hexdigest())
    return out


if __name__ == "__main__":
    main()
    sys.exit(0)
