"""Probe: how large are the two H(3,4) Sylow-2 rows, and what does one degree cost?

Round 89 skipped these two rows because its Smith form was run on the full chain matrix
with transform tracking.  Round 94 needs to know whether the block-level cost -- the
relation matrix inside the modulus model -- is small enough that the missing integral
types can simply be computed, because round 94 has just proved that no coefficient
technique can supply them (see ``obstruct.py``).
"""

import importlib.util
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
R91 = os.path.join(EXP, "w3q-cylinder-les-20261211")
R89 = os.path.join(EXP, "w3q-coinvariant-integral-20261211")


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


module91 = load("round91_cone", os.path.join(R91, "run.py"))
integral = load("round89_integral", os.path.join(R89, "integral.py"))


def build(board, side, prime):
    group = module91.C82.board_group(board)
    elements, n = group["elements"], group["n"]
    levels, point_levels = module91.M65.board_complexes(board)
    level_list = levels if side == "delta" else point_levels
    found = module91.T.sylow_subgroup(elements, n, prime)
    gens = module91.T.generators_for(found["elements"], n)
    return module91.B.blocks(level_list, gens)


def main():
    board = sys.argv[1] if len(sys.argv) > 1 else "H(3,4)"
    side = sys.argv[2] if len(sys.argv) > 2 else "delta"
    prime = int(sys.argv[3]) if len(sys.argv) > 3 else 2
    clock = time.time()
    record = build(board, side, prime)
    print("%s/%s/Sylow%d built in %.1fs" % (board, side, prime, time.time() - clock))
    live, dead = record["live_counts"], record["dead_counts"]
    print("live_counts =", live)
    print("dead_counts =", dead)
    count, diffs = integral.chain_matrices(record)
    print("chain counts =", count)
    degrees = len(count)
    for k in range(degrees):
        clock = time.time()
        above = live[k - 1] if k else 0
        ga = integral.cycle_lattice(diffs[k], above, count[k])
        generators = []
        for j in range(dead[k]):
            column = [0] * count[k]
            column[live[k] + j] = 2
            generators.append(column)
        if k + 1 < degrees:
            for column in integral.columns(diffs[k + 1]):
                generators.append(list(column))
        gb = integral.transpose(generators) if generators else integral.zero(count[k], 0)
        solved = integral.solve(ga, gb)
        print("  k=%d chains=%d cycles=%d relations=%d setup=%.1fs"
              % (k, count[k], len(ga[0]), len(gb[0]), time.time() - clock), flush=True)
        clock = time.time()
        s, _u, _v = integral.smith(solved)
        diag = [value for value in integral.diagonal(s) if value > 1]
        free = len(ga[0]) - integral.rank_from_smith(s)
        print("  k=%d smith=%.1fs free=%d factors=%s"
              % (k, time.time() - clock, free, diag), flush=True)


if __name__ == "__main__":
    main()
