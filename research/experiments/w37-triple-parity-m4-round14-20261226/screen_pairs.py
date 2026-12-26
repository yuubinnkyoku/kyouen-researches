"""Exhaustive screening of all pairs of explicit trivial-stabilizer m4 covers.

For m4 covers A,B of W(3,7) (200 of 400 isotropic lines, every point on 4),
r_p = |A_p & B_p| at each of 400 points.  Necessary condition for the
triple-parity construction H = A xor B xor C (C another m4 cover satisfying
|C & E_p| = r_p - 1 on the agreement set E_p): r_p in {1,2,3} for every p.
(r=0: E_p empty so |C&E_p|>=0 > r_p-1=-1; r=4: E_p = all lines through p so
|C&E_p| must equal 4, not r_p-1=3.)

Inputs: four tracked jsonl.gz census files (read-only). Outputs: results/.
"""
from __future__ import annotations

import gzip
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
WPLANE_DIR = ROOT / "research/experiments/w37-3ovoid-plane-20261205"
sys.path.insert(0, str(WPLANE_DIR))
import wplane  # noqa: E402

SOURCES = [
    ("round9_asym164", "research/experiments/w37-asymmetric-m4-census-round10-20261226/results/asymmetric_164_masks.jsonl.gz", 164),
    ("gen2_trivial1646", "research/experiments/w37-asymmetric-gen2-census-round11-20261226/trivial_gen2_aut.jsonl.gz", 1646),
    ("new236_trivial136", "research/experiments/w37-asymmetric-new236-round12-20261226/trivial_new236_aut.jsonl.gz", 136),
    ("r10only82_trivial16", "research/experiments/w37-asymmetric-new236-round12-20261226/r10only82/trivial_r10only82_aut.jsonl.gz", 16),
]
RES = HERE / "results"
RES.mkdir(exist_ok=True)


def geometry():
    g = wplane.build(7)
    lines = [tuple(sorted(L)) for L in g["iso_lines"]]
    assert len(lines) == 400 and all(len(L) == 8 for L in lines)
    pt_lines = [[] for _ in range(400)]
    for li, L in enumerate(lines):
        for p in L:
            pt_lines[p].append(li)
    assert all(len(v) == 8 for v in pt_lines)
    # sanity: wplane's own lines_through agrees
    assert [tuple(v) for v in g["lines_through"]] == [tuple(v) for v in pt_lines]
    return lines, pt_lines


def main():
    t0 = time.time()
    lines, pt_lines = geometry()
    covers = []
    manifest = {"sources": [], "caveat": "trivial-stabilizer/asymmetric = trivial Aut of colored incidence and line graph per tracked census"}
    seen = {}
    duplicates = []
    for name, rel, expected in SOURCES:
        path = ROOT / rel
        rows = []
        with gzip.open(path, "rt", encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    rows.append(json.loads(line))
        assert len(rows) == expected, (name, len(rows), expected)
        src = {"name": name, "path": rel, "rows": len(rows), "keys": sorted(rows[0].keys())}
        for r in rows:
            hx = r["mask_hex"]
            mask = int(hx, 16)
            assert mask.bit_length() <= 400
            ls = [i for i in range(400) if (mask >> i) & 1]
            assert len(ls) == 200, (name, len(ls))
            assert ls == sorted(r["lines"]), (name, "mask/lines mismatch")
            assert len(set(r["lines"])) == 200
            loads = np.zeros(400, dtype=np.int16)
            for l in ls:
                for p in lines[l]:
                    loads[p] += 1
            assert np.all(loads == 4), (name, np.unique(loads))
            # masks are compared by exact integer value; also keep first source label
            if mask in seen:
                duplicates.append({"mask_hex": hx, "first": seen[mask], "again": name})
                continue
            seen[mask] = name
            covers.append({"mask": mask, "hex": hx, "lines": ls, "source": name})
        manifest["sources"].append(src)
        print(name, len(rows), "loaded", flush=True)
    N = len(covers)
    manifest["total_rows"] = sum(s["rows"] for s in manifest["sources"])
    manifest["unique_masks"] = N
    manifest["duplicate_rows"] = duplicates
    assert all(c["mask"].bit_length() > 0 for c in covers)
    # canonical digest: XOR-fold sha256 of little-endian 400-bit masks
    h = hashlib.sha256()
    for mv in sorted(c["mask"] for c in covers):
        h.update(mv.to_bytes(50, "little"))
    manifest["sorted_masks_sha256"] = h.hexdigest()
    print("unique covers", N, "duplicates", len(duplicates), flush=True)

    # m[i,p] = 8-bit local incidence pattern of cover i at point p
    m = np.zeros((N, 400), dtype=np.uint8)
    for p in range(400):
        for k, l in enumerate(pt_lines[p]):
            # covers selecting line l
            col = np.zeros(N, dtype=np.uint8)
            for i, c in enumerate(covers):
                if (c["mask"] >> l) & 1:
                    col[i] = 1
            m[:, p] |= col << k
    # validate every cover's per-point masks have popcount4
    POP = np.array([bin(i).count("1") for i in range(256)], dtype=np.uint8)
    assert np.all(POP[m] == 4)

    pair_total = N * (N - 1) // 2
    valid_pairs = []
    eligible_r = {}
    agg_bad = np.zeros(401, dtype=np.int64)
    cnt_invalid = 0
    cnt_bad0_only = 0
    cnt_bad4_only = 0
    cnt_both = 0
    cnt_has0 = 0
    cnt_has4 = 0
    r_histogram_monotone = {"r0_seen": 0, "r4_seen": 0}
    t1 = time.time()
    for i in range(N - 1):
        r = POP[m[i + 1:] & m[i]]  # rows correspond to j=i+1..N-1
        # r[k,p] = popcount(m[i+1+k,p] & m[i,p])
        bad0 = (r == 0)
        bad4 = (r == 4)
        any0 = bad0.any(axis=1)
        any4 = bad4.any(axis=1)
        invalid = any0 | any4
        nbad = (bad0 | bad4).sum(axis=1)
        agg_bad += np.bincount(nbad, minlength=401)
        cnt_invalid += int(invalid.sum())
        has0 = any0 & ~any4
        has4 = any4 & ~any0
        both = any0 & any4
        cnt_bad0_only += int((has0 & invalid).sum())
        cnt_bad4_only += int((has4 & invalid).sum())
        cnt_both += int(both.sum())
        cnt_has0 += int(any0.sum())
        cnt_has4 += int(any4.sum())
        good = np.nonzero(~invalid)[0]
        for k in good:
            j = i + 1 + int(k)
            rr = r[k].astype(int).tolist()
            valid_pairs.append({"i": i, "j": j, "r_p": rr})
            eligible_r[json.dumps(rr)] = eligible_r.get(json.dumps(rr), 0) + 1
    t2 = time.time()
    print("pair_total", pair_total, "valid_pairs", len(valid_pairs), "invalid", cnt_invalid, flush=True)
    print("invalid reasons: r0_only", cnt_bad0_only, "r4_only", cnt_bad4_only, "both", cnt_both, "has0", cnt_has0, "has4", cnt_has4, flush=True)
    print("elapsed screening", round(t2 - t1, 2), "s", flush=True)
    out = {
        "pair_total": pair_total,
        "eligible_pairs": len(valid_pairs),
        "invalid_pairs": cnt_invalid,
        "invalid_reason_counts": {
            "only_r0": cnt_bad0_only,
            "only_r4": cnt_bad4_only,
            "both_r0_and_r4": cnt_both,
            "has_r0": cnt_has0,
            "has_r4": cnt_has4,
        },
        "bad_point_count_histogram": {str(k): int(v) for k, v in enumerate(agg_bad) if v},
        "eligible_r_multiset": list(eligible_r.items()),
        "elapsed_screen_s": round(t2 - t1, 3),
    }
    for v in valid_pairs:
        v["A_hex"] = covers[v["i"]]["hex"]
        v["B_hex"] = covers[v["j"]]["hex"]
        v["A_source"] = covers[v["i"]]["source"]
        v["B_source"] = covers[v["j"]]["source"]
    with open(RES / "eligible_pairs.json", "w", encoding="utf-8") as f:
        json.dump({"pairs": valid_pairs}, f)
    summary = {"manifest": manifest, "screening": out}
    with open(RES / "screen_summary.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=1)
    with open(RES / "unique_1962_masks.txt", "w", encoding="utf-8") as f:
        for i, c in enumerate(covers):
            f.write(f"{i}\t{c['source']}\t{c['hex']}\n")
    print(json.dumps(out)[:2000])
    print("total elapsed", round(time.time() - t0, 2), "s")


if __name__ == "__main__":
    main()
