#!/usr/bin/env python3
"""Step 1: validate the 186 covers and decompose P-N for all 17205 unordered pairs.

For D1,D2 valid 2-covers: P=D1\\D2, N=D2\\D1; bipartite intersection graph with
edge when the two lines meet. BFS using 400-bit line-intersection bitsets.
Each component is checked balanced (#P_c == #N_c). Outputs pairs_summary.jsonl.gz
and prints k / partition histograms.
"""
from __future__ import annotations
import gzip, json, time
from collections import Counter, defaultdict
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hyb_common as HC


def components(P, N, adj):
    """Return list of (pcount, ncount, Pmask_c, Nmask_c); BFS by bitset frontiers."""
    todo = P | N
    seen = 0
    out = []
    while todo & ~seen:
        b = (todo & ~seen) & -(todo & ~seen)
        start = b.bit_length() - 1
        seen |= b
        if (P >> start) & 1:
            cP, cN = b, 0
            frontierP, frontierN = b, 0
        else:
            cP, cN = 0, b
            frontierP, frontierN = 0, b
        # alternate frontier expansion: P-side vertices only meet N-side ones.
        while frontierP or frontierN:
            nxtN = 0   # N-side vertices discovered from P frontier
            f = frontierP
            while f:
                nb = f & -f
                v = nb.bit_length() - 1
                f ^= nb
                nxtN |= adj[v] & N & ~seen
            nxtP = 0   # P-side vertices discovered from N frontier
            f = frontierN
            while f:
                nb = f & -f
                v = nb.bit_length() - 1
                f ^= nb
                nxtP |= adj[v] & P & ~seen
            seen |= nxtP | nxtN
            cP |= nxtP
            cN |= nxtN
            frontierP, frontierN = nxtP, nxtN
        out.append((cP.bit_count(), cN.bit_count(), cP, cN))
    return out


def main():
    t0 = time.time()
    lines = HC.geometry()
    adj, pt_lines = HC.build_adj(lines)
    y0mask = HC.y0_mask()
    covers = HC.load_covers()
    # ---- validate inputs independently from geometry ----
    for r in covers:
        m = r["mask"]
        ok, detail = HC.validate_mask(m, lines)
        assert ok, (r["idx"], detail)
        assert sum(1 << l for l in r["H"]) == m
        assert sum(1 << l for l in r["S"]) == m
        assert (m & y0mask).bit_count() == r["overlap_Y0"]
        hist = HC.profile(m, lines, adj)
        assert HC.label_of(hist) == r["profile_label"], (r["idx"], hist, r["profile_label"])
    print("186/186 covers re-validated from geometry: 100 distinct lines, loads {2:400}, masks match H/S, "
          "overlapY0 matches, skew profile matches. profile labels:", dict(Counter(r["profile_label"] for r in covers)), flush=True)

    cov_by_hex = {r["hex"]: r["idx"] for r in covers}
    k_hist = Counter()
    part_hist = Counter()
    partsize_hist = Counter()
    psize_hist = Counter()
    label_pair_hist = Counter()
    multisets = defaultdict(list)          # multiset of component (p,n) sizes -> pair ids
    records = []
    balanced_all = True
    n_pairs = 0
    for i in range(len(covers)):
        D1 = covers[i]["mask"]
        for j in range(i + 1, len(covers)):
            D2 = covers[j]["mask"]
            P = D1 & ~D2
            N = D2 & ~D1
            assert P.bit_count() == N.bit_count()
            ps = P.bit_count()
            comps = components(P, N, adj)
            assert sum(c[0] for c in comps) == ps and sum(c[1] for c in comps) == ps
            k = len(comps)
            balanced = all(a == b for a, b, _, _ in comps)
            if not balanced:
                balanced_all = False
            csizes = sorted((a for a, b, _, _ in comps))
            # partition of |P| into component P-side sizes (sorted canonical)
            part = tuple(csizes)
            k_hist[k] += 1
            part_hist[part] += 1
            for a, b, _, _ in comps:
                partsize_hist[a] += 1
            psize_hist[ps] += 1
            label_pair_hist[tuple(sorted((covers[i]["profile_label"], covers[j]["profile_label"])))] += 1
            multisets[tuple(sorted((a, b) for a, b, _, _ in comps))].append((i, j))
            records.append(dict(i=i, j=j, ps=ps, k=k, balanced=balanced,
                                parts=list(part),
                                comps=[dict(p=a, n=b, Pm=format(cP, "0100x"), Nm=format(cN, "0100x"))
                                       for a, b, cP, cN in comps]))
            n_pairs += 1
    elapsed = time.time() - t0
    assert n_pairs == 17205
    print(f"pairs={n_pairs} elapsed={elapsed:.2f}s all_balanced={balanced_all}")
    print("|P| (=|N|) histogram:", dict(sorted(psize_hist.items())))
    print("k component-count histogram:", dict(sorted(k_hist.items())))
    print("component P-size histogram (over all components):", dict(sorted(partsize_hist.items())))
    print("pair profile labels:", dict(sorted(label_pair_hist.items())))
    print("distinct component-size multisets:", len(multisets))
    print("top multisets (count, k, sorted (p_c,n_c)):")
    for ms, pairs in sorted(multisets.items(), key=lambda kv: -len(kv[1]))[:40]:
        print(f"  {len(pairs):5d}  k={len(ms):3d}  {ms}")
    # size partition histogram for k>=2 only
    multi = Counter()
    for r in records:
        if r["k"] >= 2:
            multi[tuple(r["parts"])] += 1
    print("k>=2 pairs:", sum(multi.values()), "distinct Partitions(|P|):", len(multi))
    for part, cnt in sorted(multi.items(), key=lambda kv: (-kv[1], kv[0]))[:30]:
        print(f"  {cnt:5d}  k={len(part):2d}  {part}")

    out = HERE / "pairs_summary.jsonl.gz"
    with gzip.open(out, "wt", encoding="utf-8") as f:
        for r in records:
            ri = covers[r["i"]]; rj = covers[r["j"]]
            r["cidi"] = ri["cid"]; r["cidj"] = rj["cid"]
            r["labi"] = ri["profile_label"]; r["labj"] = rj["profile_label"]
            f.write(json.dumps(r, separators=(",", ":")) + "\n")
    summary = dict(n_covers=186, n_pairs=n_pairs, all_balanced=balanced_all,
                   psize_hist={str(k): v for k, v in sorted(psize_hist.items())},
                   k_hist={str(k): v for k, v in sorted(k_hist.items())},
                   partsize_hist={str(k): v for k, v in sorted(partsize_hist.items())},
                   label_pair_hist={"|".join(k): v for k, v in sorted(label_pair_hist.items())},
                   multiset_count=len(multisets),
                   k_ge2_pairs=sum(multi.values()),
                   k_ge2_partitions={",".join(map(str, k)): v for k, v in sorted(multi.items())},
                   selection={str(k): (sum(len(v) for kk, v in multi.items() if kk == k)) for k in sorted(set(len(p) for p in multi))},
                   elapsed_s=round(elapsed, 2))
    (HERE / "pairs_summary_stats.json").write_text(json.dumps(summary, indent=1) + "\n")
    print("wrote", out.name, out.stat().st_size, "bytes", flush=True)


if __name__ == "__main__":
    main()
