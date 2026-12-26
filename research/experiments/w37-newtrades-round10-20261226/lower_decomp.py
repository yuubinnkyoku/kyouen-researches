"""Round10 task-42 stage E (sensitivity): extend difference decomposition to all
pairs with 140 <= s <= 149 (a=51..60), beyond the >=150 main scan. Goal: detect
any disconnected difference / component below 24 (smaller trade) or intermediate
component-subset switching to outside-catalog m4 covers. Uses verified decompose.
"""
from __future__ import annotations
import gzip, json, sys, time
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import decompose_high as D  # noqa: E402
FULL = (1 << 400) - 1
LO = 140
HI = 149


def main():
    t0 = time.time()
    known = D.load_list(HERE / "known27480_masks.txt.gz")
    new = D.load_list(HERE / "new1670_masks.txt.gz")
    catalog = set(known) | set(new)
    lines, pt_lines = D.load_geo()
    print("start wall", round(time.time() - t0, 2), flush=True)
    partitions = Counter()
    min_comp_sizes = Counter()
    disconn = []
    outside = {}
    ndone = 0
    for kind in ("new-new", "new-known"):
        for i in range(len(new)):
            m1 = new[i]
            arr = new if kind == "new-new" else known
            start = i + 1 if kind == "new-new" else 0
            for j in range(start, len(arr)):
                m2 = arr[j]
                s = (m1 & m2).bit_count()
                if not (LO <= s <= HI):
                    continue
                ndone += 1
                a, comps, pmask, nmask = D.decompose(m1, m2, lines, pt_lines)
                assert a == 200 - s
                sizes = sorted([c[2] for c in comps], reverse=True)
                partitions[tuple(sizes)] += 1
                min_comp_sizes[min(sizes)] += 1
                if len(comps) > 1 or min(sizes) < 24:
                    d = {"kind": kind, "i": i, "j": j, "s": s, "a": a, "sizes": sizes,
                         "trades": [[f"{pm:x}", f"{nm:x}"] for pm, nm, ca, cb in comps]}
                    k = len(comps)
                    for sub in range(1, (1 << k) - 1):
                        m = m1
                        for t in range(k):
                            if (sub >> t) & 1:
                                m ^= comps[t][0] | comps[t][1]
                        if m != m1 and m != m2 and m not in catalog:
                            outside[m] = {"mask_hex": f"{m:x}", "from": [kind, i, j, s, sub]}
                            d.setdefault("outside_intermediates", []).append(f"{m:x}")
                    disconn.append(d)
                    if len(comps) > 1 or min(sizes) < 24:
                        print("!!! DISCONNECTED/SMALL:", kind, i, j, "s", s, "sizes", sizes, "wall", round(time.time() - t0, 2), flush=True)
                        json.dump(disconn, open(HERE / "lower_disconnected_trades_LIVE.json", "w"), indent=1)
                if ndone % 5000 == 0:
                    print("progress", kind, i, j, "done", ndone, "partitions", dict(partitions), "disconn", len(disconn), "outside", len(outside), "wall", round(time.time() - t0, 2), flush=True)
    print("DONE", ndone, "pairs wall", round(time.time() - t0, 2), flush=True)
    print("partitions:", flush=True)
    for k, v in sorted(partitions.items(), key=lambda kv: (-sum(kv[0]), kv[0])):
        print("  ", k, v, flush=True)
    print("min component size histogram:", dict(sorted(min_comp_sizes.items())), flush=True)
    summary = {"s_range": [LO, HI], "pairs_decomposed": ndone, "partitions": {"+".join(map(str, k)): v for k, v in sorted(partitions.items(), key=lambda kv: (-sum(kv[0]), kv[0]))},
               "min_component_size_hist": {str(k): v for k, v in sorted(min_comp_sizes.items())},
               "disconnected_or_small_pairs": len(disconn), "outside_catalog_intermediates": len(outside), "seconds": round(time.time() - t0, 2)}
    json.dump(summary, open(HERE / "lower_decomp_summary.json", "w"), indent=1)
    json.dump(disconn, open(HERE / "lower_disconnected_trades.json", "w"), indent=1)
    json.dump(list(outside.values()), open(HERE / "lower_outside_intermediates.json", "w"), indent=1)
    print("wall", round(time.time() - t0, 2), flush=True)


if __name__ == "__main__":
    main()
