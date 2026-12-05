"""q=9: greedily accumulate pairwise disjoint spreads of W(3,9).

Stage 0 seeds the chain with the Singer spread (the unique union of two
orbits of the order-41 Singer cycle that is a spread, see singer_pairs.py).
Each later stage searches, exhaustively within the budget, for a spread
avoiding every line already used.

Usage: python q9_chain.py [seed_mode] [time_limit_per_stage]
   seed_mode: "singer" (default) or "any"
"""
import json
import sys
import time

import geom
import search_spread
import singer_orbits as so
import util


def singer_spread(W):
    F, C = W["F"], W["singer_matrix"]
    line_key = W["line_key"]
    li_index = {k: i for i, k in enumerate(line_key)}

    def lmap(li):
        k = line_key[li]
        return li_index[geom.RREF2(F, geom.mat_vec(F, C, k[0]), geom.mat_vec(F, C, k[1]))]

    lorb = so.orbits(len(line_key), None, lmap)
    found = []
    import itertools
    for i, j in itertools.combinations(range(len(lorb)), 2):
        lids = lorb[i] + lorb[j]
        if geom.is_spread(W, lids):
            found.append((sorted(lids), (i, j)))
    assert len(found) == 1, f"expected exactly one Singer spread, got {len(found)}"
    return found[0]


def main(seed_mode="singer", tlim=240.0, tag=""):
    t0 = time.time()
    W = util.load_W(9)
    masks = search_spread.line_masks(W)
    S = search_spread.SpreadSearch(W, masks)
    chain = []
    provenance = []
    if seed_mode == "singer":
        sp, pair = singer_spread(W)
        assert geom.is_spread(W, sp)
        chain.append(sp)
        provenance.append({"type": "singer_orbits_union", "orbits": list(pair)})
        print(f"seed: Singer spread from orbits {pair}, verified spread, "
              f"size {len(sp)}", flush=True)
    forbidden = set()
    for s in chain:
        forbidden |= set(s)
    stage = 0
    while True:
        stage += 1
        if len(chain) >= 10:
            print("reached 10 = (q^2+1)-many? no: 10 spreads = all 820 lines: stop", flush=True)
            break
        sp, st = S.find(frozenset(forbidden), time_limit=tlim, verbose=True)
        if sp is None:
            print(f"stage {stage}: no further disjoint spread "
                  f"(exhausted={st['exhausted']}, timed_out={st['timed_out']}, "
                  f"nodes={st['nodes']}, {st['seconds']}s)", flush=True)
            break
        assert geom.is_spread(W, sp)
        assert not (set(sp) & forbidden)
        chain.append(sp)
        provenance.append({"type": "search", "stats": st})
        forbidden |= set(sp)
        print(f"stage {stage}: found spread #{len(chain)} (nodes={st['nodes']}, "
              f"{st['seconds']}s)", flush=True)
        if len(forbidden) == len(W["lines"]):
            print("all 820 lines used: partition of the line set into spreads", flush=True)
            break
    out = {
        "q": 9, "seed_mode": seed_mode, "tag": tag,
        "j": len(chain), "spreads": chain, "provenance": provenance,
        "total_seconds": round(time.time() - t0, 1),
    }
    fn = f"output/q9_chain_{seed_mode}{('_' + tag) if tag else ''}.json"
    with open(fn, "w", encoding="utf-8") as fh:
        json.dump(out, fh)
    print(f"j = {len(chain)}; written {fn}", flush=True)
    return out


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "singer"
    tlim = float(sys.argv[2]) if len(sys.argv) > 2 else 240.0
    tag = sys.argv[3] if len(sys.argv) > 3 else ""
    main(mode, tlim, tag)
