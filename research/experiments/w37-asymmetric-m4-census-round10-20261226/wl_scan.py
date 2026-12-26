"""Scan all 1670 round9 new m4 masks with exact verification + 1-WL refinement.

For each mask:
  * verify exact m4 cover (200 lines, point loads {4:400})
  * build the 200-vertex line-collinearity graph (2400 edges, 24-regular, triangles=1600)
  * run deterministic 1-WL color refinement from the trivial all-equal coloring.
If the stable coloring is discrete (200 distinct colors), that is a complete
short certificate that Aut(G) = {id}: every automorphism preserves each WL color
class by induction, and all classes are singletons.

Outputs results/wl_scan.jsonl (one row per mask, canonical member first).
"""
from __future__ import annotations

import gzip
import hashlib
import json
import sys
import time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import common  # noqa: E402

OUT = HERE / "results"
OUT.mkdir(exist_ok=True)


def triangle_count(adj):
    n = len(adj)
    tri = 0
    for i in range(n):
        ai = adj[i]
        for j in range(i + 1, n):
            if (ai >> j) & 1:
                tri += (ai & adj[j]).bit_count()
    return tri // 3


def main():
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else None
    t0 = time.time()
    lines, pt_lines = common.geometry()
    print("geometry built", round(time.time() - t0, 3), flush=True)
    with gzip.open(common.ROUND9 / "output/new_covers_canonical835.jsonl.gz", "rt") as f:
        recs = [json.loads(line) for line in f]
    assert len(recs) == 835
    rows = []
    tasks = []
    for r in recs:
        for which, hx, ov in (("canonical", r["canonical_hex"], r["overlap_Y0"]),
                              ("complement", r["complement_hex"], r["complement_overlap_Y0"])):
            tasks.append((r["pair_id"], which, hx, ov, r["hist_profile_class_id"],
                          r["line_graph"]["skew_profile_class_id"]))
    if limit is not None:
        tasks = tasks[:limit]
    t1 = time.time()
    for idx, (pair_id, which, hx, ov, class_id, skew_class_id) in enumerate(tasks):
        m = int(hx, 16)
        assert m.bit_length() <= 400 and (m >> 400) == 0
        ls, adj = common.check_cover(m, lines, pt_lines, want_adj=True)
        tri = triangle_count(adj)
        assert tri == 1600, (hx, tri)
        colors, rounds, _ = common.wl_refine(adj)
        cells = Counter(colors)
        discrete = len(cells) == 200
        row = {
            "order": idx,
            "pair_id": pair_id,
            "member": which,
            "mask_hex": hex(m),
            "mask_sha256_little_endian": "sha256:" + hashlib.sha256(m.to_bytes(50, "little")).hexdigest(),
            "hist_profile_class_id": class_id,
            "skew_profile_class_id": skew_class_id,
            "overlap_Y0": ov,
            "edges": 2400, "degree": 24, "triangles": tri,
            "wl_rounds": rounds,
            "wl_num_colors": len(cells),
            "wl_discrete": discrete,
            "wl_cell_size_hist": {str(k): v for k, v in sorted(Counter(cells.values()).items())},
            "wl_colors": colors,
        }
        rows.append(row)
        if (idx + 1) % 100 == 0:
            print(f"{idx+1}/{len(tasks)} elapsed {time.time()-t1:.1f}s", flush=True)
    with open(OUT / "wl_scan.jsonl", "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    disc = sum(r["wl_discrete"] for r in rows)
    print(f"DONE {len(rows)} masks in {time.time()-t1:.1f}s; WL-discrete (trivial Aut certified): {disc}; non-discrete: {len(rows)-disc}")
    print("WL color counts among non-discrete:", sorted(Counter(r["wl_num_colors"] for r in rows if not r["wl_discrete"]).items()))
    print("rounds hist:", sorted(Counter(r["wl_rounds"] for r in rows).items()))
    # per-class discrete counts
    per = {}
    for r in rows:
        key = r["hist_profile_class_id"]
        d = per.setdefault(key, [0, 0])
        d[0] += 1
        d[1] += 1 if r["wl_discrete"] else 0
    print("per profile class (total, wl_discrete):")
    for k in sorted(per):
        print(k, per[k], end="; ")
    print()


if __name__ == "__main__":
    main()
