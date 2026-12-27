#!/usr/bin/env python3
"""Find stabilizer words for round36 seeds by exact meet-in-the-middle.

For generator i, let x_i = t_i^{-1}(seed). Any word w with w(seed)=x_i gives
h = t_i w in Stab(seed). Exact forward words of length k from seed and exact
backward words of length k ending at x_i are enumerated; every intersection
state yields h. All masks are 400-bit ints.
"""
from __future__ import annotations
import json
import sys
import time
from collections import defaultdict
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
ROOT = BASE.parents[1]
EXP = ROOT / "research" / "experiments"
GENS = np.fromfile(BASE / "run" / "out" / "generators_5x400.u16", dtype="<u2").reshape(5, 400).astype(int)
GEN = [list(map(int, GENS[g])) for g in range(5)]
INV = [[0] * 400 for _ in range(5)]
for g in range(5):
    for l in range(400):
        INV[g][GEN[g][l]] = l
APPLY = [GEN, INV]


def apply_mask(m, perm):
    out = 0
    x = m
    while x:
        b = x & -x
        l = b.bit_length() - 1
        x ^= b
        out |= 1 << perm[l]
    return out


def apply_gen(m, g):
    return apply_mask(m, GEN[g])


def apply_inv(m, g):
    return apply_mask(m, INV[g])


def enumerate_words(start, depth, backward=False):
    """Return dict state -> shortest word (tuple) of length <= depth."""
    visited = {start: ()}
    frontier = [start]
    for _ in range(depth):
        nxt = []
        for s in frontier:
            w = visited[s]
            for g in range(5):
                y = apply_inv(s, g) if backward else apply_gen(s, g)
                if y not in visited:
                    visited[y] = ((g,) + w) if backward else (w + (g,))
                    nxt.append(y)
        frontier = nxt
    return visited


def compose_word_on_lines(word):
    p = list(range(400))
    for g in word:
        gg = GEN[g]
        p = [gg[p[l]] for l in range(400)]
    return p


def check_mask(m, lines):
    loads = [0] * 400
    x = m
    cnt = 0
    while x:
        b = x & -x
        l = b.bit_length() - 1
        x ^= b
        cnt += 1
        for pp in lines[l]:
            loads[pp] += 1
    return cnt == 100 and min(loads) == 2 and max(loads) == 2


def orbit_perm_order(h):
    ident = list(range(400))
    p = h[:]
    k = 1
    while p != ident:
        p = [h[p[l]] for l in range(400)]
        k += 1
        if k > 1000:
            return -1
    return k


def analyze_label(label, seed, lines, depth=6, max_report=12):
    """Collect nontrivial stabilizer elements h=t_i w for one seed."""
    t0 = time.time()
    results = {}
    all_elems = {}
    F = enumerate_words(seed, depth, backward=False)
    for i in range(5):
        x = apply_inv(seed, i)
        if x == seed:
            results[i] = {"x_equals_seed": True}
            continue
        B = enumerate_words(x, depth, backward=True)
        common = [m for m in F if m in B]
        elems = {}
        trivial = 0
        for m in common:
            u = F[m]
            v = B[m]
            w = u + v
            h = compose_word_on_lines(w + (i,))
            if h == list(range(400)):
                trivial += 1
                continue
            assert apply_mask(seed, h) == seed
            order = orbit_perm_order(h)
            key = tuple(h)
            if key not in elems:
                elems[key] = {"order": order, "word_len": len(w) + 1,
                              "word": list(w + (i,)),
                              "first_split": [list(u), list(v)]}
            all_elems.setdefault(key, elems[key])
        # order histogram
        hist = {}
        for e in elems.values():
            hist[str(e["order"])] = hist.get(str(e["order"]), 0) + 1
        results[i] = {"x_hex": f"{x:0100x}", "F_size": len(F), "B_size": len(B),
                      "intersections": len(common), "trivial_skipped": trivial,
                      "distinct_nontrivial_elements": len(elems),
                      "order_hist": hist,
                      "word_len_hist": {str(L): sum(1 for e in elems.values() if e["word_len"] == L)
                                        for L in sorted({e["word_len"] for e in elems.values()})},
                      "examples": list(elems.values())[:max_report]}
    # summarize all distinct elements
    hist = {}
    for e in all_elems.values():
        hist[str(e["order"])] = hist.get(str(e["order"]), 0) + 1
    # pair products for small number of elements (check closure type)
    keys = list(all_elems)
    orders = [all_elems[k]["order"] for k in keys]
    prod = {}
    for a in range(len(keys)):
        for b in range(a + 1, len(keys)):
            ha = list(keys[a]); hb = list(keys[b])
            # product ha then hb
            p = [hb[ha[l]] for l in range(400)]
            ordp = orbit_perm_order(p)
            prod[f"{a},{b}"] = {"order": ordp, "is_member": tuple(p) in all_elems}
    res = {"label": label, "seed_hex": f"{seed:0100x}", "depth_each_side": depth,
           "generator_results": {str(i): results[i] for i in range(5)},
           "all_distinct_nontrivial": len(all_elems),
           "all_order_hist": hist,
           "all_elements": [
               {"index": idx, "order": all_elems[k]["order"], "word_len": all_elems[k]["word_len"],
                "word": all_elems[k]["word"], "perm_sha256": __import__("hashlib").sha256(
                    np.array(all_elems[k].get("perm", list(k)), dtype="<u2").tobytes()
                ).hexdigest() if False else None,
                "first_split": all_elems[k]["first_split"]}
               for idx, k in enumerate(keys)],
           "pair_products": prod,
           "seconds": round(time.time() - t0, 3)}
    return res, keys


def main():
    sys.path.insert(0, str(EXP / "w37-global-spreads-round30-20261227"))
    from geom30 import build  # noqa: E402
    geo = build()
    lines = geo["lines"]
    oa = json.loads((BASE / "out" / "outer_apply.json").read_text())
    depth = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    labels = sys.argv[2].split(",") if len(sys.argv) > 2 else ["O4_K3550A1", "O6_lit12"]
    all_out = {}
    for label in labels:
        seed = int(oa["seed_images"][label]["seed_hex"], 16)
        assert check_mask(seed, lines)
        res, keys = analyze_label(label, seed, lines, depth=depth)
        # Store full h permutations compactly as 400 uint16 per distinct element
        arr = np.array([list(k) for k in keys], dtype="<u2")
        np.save(BASE / "out" / f"stab_perms_{label}_d{depth}.npy", arr)
        all_out[label] = res
        print(label, "distinct", res["all_distinct_nontrivial"], "order_hist", res["all_order_hist"],
              "seconds", res["seconds"])
        for i in range(5):
            r = res["generator_results"][str(i)]
            if "order_hist" in r:
                print("  gen", i, "F", r["F_size"], "B", r["B_size"], "inter", r["intersections"],
                      "trivial", r["trivial_skipped"], "distinct", r["distinct_nontrivial_elements"],
                      "orders", r["order_hist"], "lens", r["word_len_hist"])
        print("  pair product orders:", {k: v["order"] for k, v in res["pair_products"].items()})
    tag = "_".join(labels)
    (BASE / "out" / f"stab_words_{tag}_d{depth}.json").write_text(json.dumps(all_out, indent=1) + "\n")


if __name__ == "__main__":
    main()
