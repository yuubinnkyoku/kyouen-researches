"""Reproduce every recorded output of this experiment, deterministically.

Writes output/*.json.  Run twice and compare sha256 to confirm byte stability.

Usage:
  python run_all.py
"""

import json
import pathlib

from w37geo import incidence
from cover_search import Search
from q4geo import build, count_covers
from spread_census import enumerate_spreads

OUT = pathlib.Path(__file__).resolve().parent / "output"
OUT.mkdir(exist_ok=True)


def dump(name, obj):
    (OUT / name).write_text(
        json.dumps(obj, indent=1, sort_keys=True) + "\n",
        encoding="utf-8", newline="\n")


def spread_census(q):
    s, spreads, n = enumerate_spreads(q, 6_000_000)
    masks = []
    for sp in spreads:
        m = 0
        for li in sp:
            m |= 1 << li
        masks.append(m)
    hist = {}
    disjoint = 0
    for i in range(len(masks)):
        for j in range(i + 1, len(masks)):
            k = (masks[i] & masks[j]).bit_count()
            hist[k] = hist.get(k, 0) + 1
            if k == 0:
                disjoint += 1
    per_spread = {}
    for k in sorted(hist):
        per_spread[str(k)] = 2 * hist[k] // len(masks) if masks else 0
    a = q * q * (q * q - 1) // 2
    return {
        "q": q,
        "num_points": len(s.points),
        "num_lines": len(s.lines),
        "spread_size": q * q + 1,
        "num_spreads": len(spreads),
        "closed_form_q2(q2-1)/2": a,
        "closed_form_matches": a == len(spreads),
        "exhaustive": not s.aborted,
        "search_nodes": s.nodes,
        "pairs": len(masks) * (len(masks) - 1) // 2,
        "disjoint_pairs": disjoint,
        "intersection_sizes": sorted(hist),
        "intersection_histogram": {str(k): hist[k] for k in sorted(hist)},
        "partners_per_spread": per_spread,
    }


def q_ovoids(q):
    pts, idx, lines = build(q)
    blocks = [set(li for li, ln in enumerate(lines) if p in ln)
              for p in range(len(pts))]
    n, nodes, aborted = count_covers(set(range(len(lines))), blocks, cap=10 ** 7)
    return {"q": q, "num_points": len(pts), "num_lines": len(lines),
            "num_ovoids": n, "nodes": nodes, "aborted": aborted}


def section_census(q):
    pts, idx, lines = build(q)
    seen = set()
    stats = {}
    for a in range(q ** 5):
        v = []
        t = a
        for _ in range(5):
            v.append(t % q)
            t //= q
        if not any(v):
            continue
        for c in v:
            if c:
                inv = pow(c, q - 2, q)
                an = tuple((x * inv) % q for x in v)
                break
        if an in seen:
            continue
        seen.add(an)
        sec = frozenset(i for i, p in enumerate(pts)
                        if sum(an[k] * p[k] for k in range(5)) % q == 0)
        nl = sum(1 for ln in lines if set(ln) <= sec)
        stats["%d_%d" % (len(sec), nl)] = stats.get("%d_%d" % (len(sec), nl), 0) + 1
    return {"q": q, "num_hyperplanes": len(seen),
            "section_types_points_lines": stats,
            "elliptic_sections": stats.get("%d_0" % (q * q + 1), 0)}


def k_covers(q, kmax):
    s = Search(q, 1, 2_000_000)
    out = {}
    for k in range(1, kmax + 1):
        s.k = k
        s.solutions = []
        s.nodes = 0
        s.aborted = False
        n = s.run(cap=200000)
        out["k%d" % k] = {"count": n, "complete": not s.aborted,
                          "nodes": s.nodes}
    return {"q": q, "counts": out}


def main():
    for q in (2, 3, 5, 7):
        dump("spreads_q%d.json" % q, spread_census(q))
    for q in (2, 3, 5):
        dump("q4ovoids_q%d.json" % q, q_ovoids(q))
    dump("sections_q3.json", section_census(3))
    dump("sections_q5.json", section_census(5))
    dump("covers_q3.json", k_covers(3, 3))
    print("wrote", len(list(OUT.glob("*.json"))), "files")


if __name__ == "__main__":
    main()
