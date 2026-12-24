#!/usr/bin/env python3
"""K3224 direct-sum cyclic classification — verifier.

THEOREM (proved in K3224; this script is the finite computed check):
  For n_1..n_j >= 2, the direct sum E_{n1} ⊕ ... ⊕ E_{nj}
  (length N = sum n_i, dim = sum(n_i - 1)) is permutation-equivalent
  to a cyclic code  iff  n_1 = ... = n_j.
  (<=) K3221's residue-class relabel (generator x^j + 1).
  (=>) weight-2 words are exactly the within-block pairs, so the blocks
       are the connected components of the weight-2 graph; Aut preserves
       weight, hence the block partition; a full N-cycle would induce a
       transitive permutation on the blocks, forcing all blocks equal.

Computed checks:
  * component recovery: weight-2 graph components == blocks (all cases);
  * Aut full enumeration for small lengths, |Aut| vs the predicted
    product of symmetric groups (with equal-size block swaps), and the
    count of full N-cycles:
      (3,5)   len 8: unequal -> expect 0 full 8-cycles, Aut = S_3 x S_5 (720)
      (2,4)   len 6: unequal -> expect 0 full 6-cycles, Aut = S_2 x S_4 (48)
      (2,3)   len 5: unequal -> expect 0 full 5-cycles, Aut = S_2 x S_3 (12)
      (2,2,4) len 8: unequal -> expect 0 full 8-cycles,
              Aut = (S_2 x S_2) rt S_2 (block swap) x S_4 ( = 8 * 24 = 192)
      (3,3)   len 6: EQUAL -> positive control: K3221 relabel is cyclic
              (gen x^2+1); expect full 6-cycles in Aut > 0
      (2,2)   len 4: EQUAL -> positive control (gen x^2+1), full 4-cycles
  * K3221 relabel verification for the equal cases (shift invariance
    under t = k*p + b, and membership of the shifted words).

Deterministic pure Python 3, no external data, no kit imports.
"""

import itertools
import json

OUT_JSON = "/home/user/work/direct_sum_cyclic.json"
OUT_LOG = "/home/user/work/direct_sum_cyclic.log"

log_lines = []


def log(s):
    print(s)
    log_lines.append(s)


def pc(x):
    return bin(x).count("1")


def even_words(m):
    return [w for w in range(1 << m) if pc(w) % 2 == 0]


def build_direct_sum(blocks, order="block"):
    """words of E_{n1} ⊕ ... ⊕ E_{nj}; order='block' -> concatenation,
    order='k3221' -> residue-class relabel t = k*p + b (k = #blocks)."""
    k = len(blocks)
    ews = [even_words(n) for n in blocks]
    N = sum(blocks)
    words = set()
    for combo in itertools.product(*ews):
        if order == "block":
            w = 0
            off = 0
            for r in range(k):
                w |= combo[r] << off
                off += blocks[r]
        else:
            # residue-class relabel: t = k*o + p (block p = {t: t mod k = p});
            # shift t -> t+1 maps block p to block p+1 as a SET and E_n is
            # invariant under all coordinate permutations within a block
            w = 0
            for p in range(k):
                for o in range(blocks[p]):
                    if (combo[p] >> o) & 1:
                        w |= 1 << (k * o + p)
        words.add(w)
    return words


def weight2_components(words, N):
    """connected components of the graph on N points with edges = support
    pairs of weight-2 words."""
    adj = [set() for _ in range(N)]
    for w in words:
        if pc(w) == 2:
            i = (w & -w).bit_length() - 1
            j = (w ^ (1 << i)).bit_length() - 1
            adj[i].add(j)
            adj[j].add(i)
    seen = set()
    comps = []
    for s in range(N):
        if s in seen:
            continue
        stack = [s]
        comp = set()
        while stack:
            x = stack.pop()
            if x in comp:
                continue
            comp.add(x)
            stack.extend(adj[x] - comp)
        seen |= comp
        comps.append(sorted(comp))
    return comps


def aut_full_cycles(words, N):
    """complete Aut enumeration; returns (aut, n_full_cycles)."""
    order = sorted(words, key=lambda w: (pc(w), w))
    wset = words
    aut = []
    nfull = 0
    for perm in itertools.permutations(range(N)):
        ok = True
        for w in order:
            nw = 0
            for src in range(N):
                if (w >> src) & 1:
                    nw |= 1 << perm[src]
            if nw not in wset:
                ok = False
                break
        if ok:
            aut.append(perm)
            # full cycle?
            seen = {0}
            x = perm[0]
            while x != 0:
                seen.add(x)
                x = perm[x]
            if len(seen) == N:
                nfull += 1
    return aut, nfull


def is_full_cycle(p, N):
    seen = {0}
    x = p[0]
    while x != 0:
        seen.add(x)
        x = p[x]
    return len(seen) == N


def check_case(blocks, expect_equal):
    k = len(blocks)
    N = sum(blocks)
    dim = sum(n - 1 for n in blocks)
    words = build_direct_sum(blocks, order="block")
    res = {"blocks": list(blocks), "N": N, "dim": dim,
           "n_words": len(words), "injective": len(words) == (1 << dim)}

    # component recovery (key step of the proof)
    comps = weight2_components(words, N)
    # expected blocks in 'block' order: consecutive ranges
    exp = []
    off = 0
    for n in blocks:
        exp.append(list(range(off, off + n)))
        off += n
    res["components_equal_blocks"] = (comps == exp)

    aut, nfull = aut_full_cycles(words, N)
    res["aut_size"] = len(aut)
    res["full_cycles"] = nfull
    res["cyclic_equivalent"] = nfull > 0

    # predicted Aut size: product over size-classes of (n!)*(multiplicity!)
    from collections import Counter
    cnt = Counter(blocks)
    pred = 1
    for size, mult in cnt.items():
        pred *= 1
        for _ in range(mult):
            pred *= 1
        # (n!)^mult * mult!
        f = 1
        for i in range(2, size + 1):
            f *= i
        pred *= (f ** mult)
        g = 1
        for i in range(2, mult + 1):
            g *= i
        pred *= g
    res["aut_size_predicted"] = pred
    res["aut_size_matches_prediction"] = (len(aut) == pred)

    if expect_equal:
        # K3221 relabel: t = k*p + b must make it shift-invariant
        w2 = build_direct_sum(blocks, order="k3221")
        assert len(w2) == len(words)
        mask = (1 << N) - 1
        res["k3221_shift_invariant"] = all(
            (((w << 1) & mask) | (w >> (N - 1))) in w2 for w in w2)
        # and the two orderings are the same code up to relabel:
        # (both are the direct sum; word sets differ by the position map)
        res["k3221_word_count"] = len(w2)
    return res


def main():
    results = {"theorem": ("E_{n1} ⊕ ... ⊕ E_{nj} (n_i >= 2) is permutation-"
                           "equivalent to a cyclic code iff n_1 = ... = n_j. "
                           "(<=) K3221 relabel; (=>) weight-2 graph components "
                           "= blocks, Aut preserves blocks, full N-cycle induces "
                           "transitive block action -> all blocks equal.")}

    cases = [
        ((3, 5), False),
        ((2, 4), False),
        ((2, 3), False),
        ((2, 2, 4), False),
        ((3, 3), True),
        ((2, 2), True),
    ]
    for blocks, expect_equal in cases:
        r = check_case(blocks, expect_equal)
        tag = "EQUAL" if expect_equal else "unequal"
        log(f"E{'+'.join(map(str, blocks))} [{tag}] N={r['N']} dim={r['dim']} "
            f"components==blocks: {r['components_equal_blocks']} "
            f"|Aut|={r['aut_size']} (pred {r['aut_size_predicted']}, "
            f"match {r['aut_size_matches_prediction']}) "
            f"full {r['N']}-cycles={r['full_cycles']} "
            f"cyclic_equiv={r['cyclic_equivalent']}"
            + (f" K3221 shift={r['k3221_shift_invariant']}" if expect_equal else ""))
        results[f"case_{'+'.join(map(str, blocks))}"] = r

    # consistency with the theorem
    ok = True
    for blocks, expect_equal in cases:
        r = results[f"case_{'+'.join(map(str, blocks))}"]
        if expect_equal:
            ok = ok and r["cyclic_equivalent"] and r.get("k3221_shift_invariant") \
                 and r["components_equal_blocks"]
        else:
            ok = ok and (not r["cyclic_equivalent"]) and r["components_equal_blocks"] \
                 and r["aut_size_matches_prediction"]
    log("ALL OK" if ok else "FAILURES PRESENT")
    results["all_ok"] = bool(ok)

    with open(OUT_JSON, "w") as f:
        json.dump(results, f, indent=1)
    with open(OUT_LOG, "w") as f:
        f.write("\n".join(log_lines) + "\n")
    log(f"-> {OUT_JSON}")


if __name__ == "__main__":
    main()
