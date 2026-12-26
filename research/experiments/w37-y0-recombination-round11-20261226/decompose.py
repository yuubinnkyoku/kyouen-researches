"""Decompose every genuine non-complement OR-full pair P,Q into connected
components of the line-intersection graph on P xor Q, test the forced-Y0
hybrid condition, and build + exactly verify any valid hybrid H.

Condition: for each component K of P xor Q, let
  pY(K) = #(Y0 lines in (P\\Q) cap K), qY(K) = #(Y0 lines in (Q\\P) cap K).
A forced hybrid containing Y0 exists iff no component has pY(K)>0 and qY(K)>0:
  - toggle components with qY>0 (replace P-only side by Q-only side),
  - keep P-side for components with pY>0,
  - components with pY=qY=0 are free (we first keep P-side; optionally enumerate).
H = P xor (union of toggled components) is verified exactly: 200 lines, every
point load 4, Y0 subset H.  Then R = H \\ Y0 is a 100-line 2-cover disjoint
from Y0 (every point load 2), i.e. an exact fixed-Y0 solution.

Independent implementation (DSU over points); read-only on tracked files.
"""
from __future__ import annotations
import gzip, json, time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = HERE / "output"
GEOM = ROOT / "research/experiments/w37-m4-local-round6-20261226/geometry.json"
Y0P = ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json"


def loads_of(mask, lines):
    ld = [0] * 400
    x = mask
    while x:
        b = x & -x
        l = b.bit_length() - 1
        for p in lines[l]:
            ld[p] += 1
        x ^= b
    return ld


def main():
    t0 = time.time()
    geo = json.load(open(GEOM))
    lines = [tuple(L) for L in geo["lines"]]
    pt_lines = [[] for _ in range(400)]
    for l, L in enumerate(lines):
        for p in L:
            pt_lines[p].append(l)
    y0_lines = json.load(open(Y0P))["solution"]
    y0 = 0
    for l in y0_lines:
        y0 |= 1 << l
    # load masks
    tags, masks = [], []
    with gzip.open(OUT / "all_masks_hex.txt.gz", "rt") as f:
        for line in f:
            tag, ov, hx = line.split()
            tags.append(tag)
            masks.append(int(hx, 16))
    allset = set(masks)

    pairs = [json.loads(x) for x in gzip.open(OUT / "or_full_noncomp_pairs.jsonl.gz", "rt")]
    assert len(pairs) == 73, len(pairs)
    results = []
    hybrids_valid = []
    for idx, pr in enumerate(pairs):
        i, j = pr["i"], pr["j"]
        P, Q = masks[i], masks[j]
        assert (P | Q) & y0 == y0, "not OR-full"
        assert P & Q, "complement"
        sym = P ^ Q
        # DSU over 400 lines
        parent = list(range(400))

        def find(a):
            while parent[a] != a:
                parent[a] = parent[parent[a]]
                a = parent[a]
            return a

        def union(a, b):
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[rb] = ra

        for p in range(400):
            ls = [l for l in pt_lines[p] if (sym >> l) & 1]
            # balance at each point is guaranteed for m4 covers
            for a in range(1, len(ls)):
                union(ls[0], ls[a])
        groups = {}
        x = sym
        while x:
            b = x & -x
            l = b.bit_length() - 1
            groups.setdefault(find(l), 0)
            groups[find(l)] |= b
            x ^= b
        comps = []
        for root, cmask in groups.items():
            left = cmask & P          # P\Q lines of this component
            right = cmask & Q         # Q\P lines of this component
            # exact equal point-incidence check on the component
            ld_l, ld_r = [0] * 400, [0] * 400
            xx = left
            while xx:
                b = xx & -xx
                for p in lines[b.bit_length() - 1]:
                    ld_l[p] += 1
                xx ^= b
            xx = right
            while xx:
                b = xx & -xx
                for p in lines[b.bit_length() - 1]:
                    ld_r[p] += 1
                xx ^= b
            balanced = ld_l == ld_r
            pY_mask = left & y0
            qY_mask = right & y0
            pY = pY_mask.bit_count()
            qY = qY_mask.bit_count()
            comps.append(dict(
                size_left=left.bit_count(), size_right=right.bit_count(),
                balanced=balanced,
                pY=pY, qY=qY, mixed=(pY > 0 and qY > 0),
                pY_mask_hex=f"{pY_mask:x}", qY_mask_hex=f"{qY_mask:x}",
                left_mask_hex=f"{left:x}", right_mask_hex=f"{right:x}",
            ))
        comps.sort(key=lambda c: (-(c["size_left"] + c["size_right"]), c["left_mask_hex"]))
        assert all(c["balanced"] for c in comps), "component not balanced"
        assert sum(c["size_left"] for c in comps) == sum(c["size_right"] for c in comps) == (P & ~Q).bit_count()
        mixed = [c for c in comps if c["mixed"]]
        pY_only = [c for c in comps if c["pY"] > 0 and c["qY"] == 0]
        qY_only = [c for c in comps if c["qY"] > 0 and c["pY"] == 0]
        free = [c for c in comps if c["pY"] == 0 and c["qY"] == 0]
        # sanity: every Y0 line in P\Q or Q\P accounted for
        assert sum(c["pY"] for c in comps) == (y0 & P & ~Q).bit_count()
        assert sum(c["qY"] for c in comps) == (y0 & Q & ~P).bit_count()
        rec = dict(pair_index=idx, i=i, j=j, ti=pr["ti"], tj=pr["tj"], ov_i=pr["ov_i"], ov_j=pr["ov_j"],
                   inter=pr["inter"], sym=pr["sym"], n_components=len(comps),
                   components=comps, mixed_components=len(mixed),
                   pY_only_components=len(pY_only), qY_only_components=len(qY_only),
                   free_components=len(free),
                   mixed_pY_lines=sum(c["pY"] for c in mixed), mixed_qY_lines=sum(c["qY"] for c in mixed))
        if not mixed:
            # forced hybrid: start from P, toggle every component with qY>0
            H = P
            for c in qY_only:
                # toggle = remove left P lines, add right Q lines
                cmask = int(c["left_mask_hex"], 16) | int(c["right_mask_hex"], 16)
                H ^= cmask
            # optional: enumerate free component toggles to look for all hybrids (bounded)
            free_masks = [int(c["left_mask_hex"], 16) | int(c["right_mask_hex"], 16) for c in free]
            cand_variants = [(H, "keepP_on_free")]
            if len(free_masks) <= 10:
                for bits in range(1, 1 << len(free_masks)):
                    Hv = H
                    for k, fm in enumerate(free_masks):
                        if (bits >> k) & 1:
                            Hv ^= fm
                    cand_variants.append((Hv, f"free_toggle_mask_{bits}"))
            valid_variants = []
            for Hv, desc in cand_variants:
                ld = loads_of(Hv, lines)
                ok200 = Hv.bit_count() == 200
                ok4 = set(ld) == {4} and ld.count(4) == 400
                contains = (Hv & y0) == y0
                R = Hv & ~y0 if contains else 0
                rloads = loads_of(R, lines) if contains else []
                okR = contains and R.bit_count() == 100 and set(rloads) == {2} and rloads.count(2) == 400
                info = dict(desc=desc, H_hex=f"{Hv:x}", lines200=ok200, loads4=ok4,
                            contains_Y0=contains, residual_lines=R.bit_count(),
                            residual_loads2=okR, H_in_catalog=(Hv in allset),
                            complement_in_catalog=((((1 << 400) - 1) ^ Hv) in allset))
                if ok200 and ok4 and contains and okR:
                    valid_variants.append(info)
            rec["hybrid_valid"] = bool(valid_variants)
            rec["hybrids_tried"] = len(cand_variants)
            rec["valid_hybrids"] = valid_variants
            if valid_variants:
                best = valid_variants[0]
                Hv = int(best["H_hex"], 16)
                R = Hv & ~y0
                hybrids_valid.append(dict(pair_index=idx, ti=pr["ti"], tj=pr["tj"], i=i, j=j,
                                          H_hex=best["H_hex"], H_in_catalog=best["H_in_catalog"],
                                          residual_hex=f"{R:x}", residual_lines=R.bit_count(),
                                          n_valid_variants=len(valid_variants)))
                with open(OUT / "WITNESS_fixed_y0_solution.json", "w") as f:
                    json.dump(dict(kind="fixed_Y0_m4_hybrid_witness", y0_source=Y0P.name,
                                   pair=dict(tags=[pr["ti"], pr["tj"]], indices=[i, j], masks=[f"{P:x}", f"{Q:x}"]),
                                   hybrid_mask_hex=best["H_hex"], hybrid_lines200=True, loads4=True,
                                   contains_Y0=True, H_in_catalog=best["H_in_catalog"],
                                   residual_2cover_mask_hex=f"{R:x}", residual_lines=R.bit_count(),
                                   residual_every_point_load2=True,
                                   residual_lines_list=[l for l in range(400) if (R >> l) & 1],
                                   note="H is an m4 line cover containing Y0; R=H\\Y0 is a 100-line m2 cover disjoint from Y0, so Y0 U R is a fixed-Y0 m4 solution."), f, indent=1)
        else:
            rec["hybrid_valid"] = False
        results.append(rec)
        print(f"[{idx:2d}] {pr['ti']}-{pr['tj']} i={i} j={j} ov=({pr['ov_i']},{pr['ov_j']}) inter={pr['inter']} sym={pr['sym']} "
              f"comps={len(comps)} sizes={[(c['size_left'], c['size_right']) for c in comps]} "
              f"pY_only={len(pY_only)} qY_only={len(qY_only)} free={len(free)} mixed={len(mixed)} "
              f"mixedY=(pY {sum(c['pY'] for c in mixed)}, qY {sum(c['qY'] for c in mixed)}) "
              f"hybrid_valid={rec['hybrid_valid']}", flush=True)

    nvalid = sum(1 for r in results if r["hybrid_valid"])
    print(f"\nDECOMP SUMMARY: pairs={len(results)} hybrid_valid={nvalid} all_mixed={sum(1 for r in results if r['mixed_components']==r['n_components'])} wall={time.time()-t0:.2f}", flush=True)
    bycat = {}
    for r in results:
        k = f"{min(r['ti'], r['tj'], key='kgrn'.index)}-{max(r['ti'], r['tj'], key='kgrn'.index)}"
        d = bycat.setdefault(k, Counter())
        d["pairs"] += 1
        d["hybrid_valid"] += int(r["hybrid_valid"])
        d["all_mixed"] += int(r["mixed_components"] == r["n_components"])
        d["max_comp_left"] = max(d.get("max_comp_left", 0), max(c["size_left"] for c in r["components"]))
        d["min_ncomp"] = min(d.get("min_ncomp", 10**9), r["n_components"])
        d["max_ncomp"] = max(d.get("max_ncomp", 0), r["n_components"])
    for k, v in bycat.items():
        print(" ", k, dict(v), flush=True)
    summary = dict(experiment="round11 y0-recomb pair decomposition + forced-Y0 hybrid test",
                   pairs=len(results), hybrid_valid=nvalid,
                   all_components_mixed_pairs=sum(1 for r in results if r["mixed_components"] == r["n_components"]),
                   any_mixed_pairs=sum(1 for r in results if r["mixed_components"] > 0),
                   by_category={k: dict(v) for k, v in bycat.items()},
                   component_stats=dict(
                       total_components=sum(r["n_components"] for r in results),
                       min_components=min(r["n_components"] for r in results),
                       max_components=max(r["n_components"] for r in results),
                       ncomp_hist={str(k): v for k, v in sorted(Counter(r["n_components"] for r in results).items())},
                       mixed_hist={str(k): v for k, v in sorted(Counter(r["mixed_components"] for r in results).items())},
                       pYonly_hist={str(k): v for k, v in sorted(Counter(r["pY_only_components"] for r in results).items())},
                       qYonly_hist={str(k): v for k, v in sorted(Counter(r["qY_only_components"] for r in results).items())},
                       free_hist={str(k): v for k, v in sorted(Counter(r["free_components"] for r in results).items())},
                   ),
                   hybrids_valid=hybrids_valid,
                   seconds=round(time.time() - t0, 2))
    (OUT / "decompose_summary.json").write_text(json.dumps(summary, indent=1))
    with gzip.open(OUT / "decompose_results.jsonl.gz", "wt") as f:
        for r in results:
            f.write(json.dumps(r) + "\n")
    print("decompose DONE", round(time.time() - t0, 2), flush=True)


if __name__ == "__main__":
    main()
