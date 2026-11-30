"""Validate a dumped set of C solutions: genuine 2-ovoids and their histograms."""

import sys
from collections import Counter

import board as bd


def main():
    dumpfile = sys.argv[1] if len(sys.argv) > 1 else "solutions_slice_c.txt"
    board = bd.build_board("lex_asc")
    bd.validate(board)
    sols = []
    with open(dumpfile) as f:
        for line in f:
            line = line.strip()
            if line:
                mask = int(line, 16)
                sols.append(tuple(i for i in range(156) if (mask >> i) & 1))
    print("dump size:", len(sols), "distinct:", len(set(sols)))
    hist = Counter()
    bad = 0
    bad_example = None
    for S in sols:
        lc = bd.line_counts(board, S)
        if len(S) != 52 or any(c != 2 for c in lc):
            bad += 1
            if bad_example is None:
                bad_example = (S, Counter(lc))
            continue
        h = bd.common_neighbour_histogram(board, S)
        hist[bd.hist_key(h)] += 1
    print("invalid:", bad)
    if bad_example:
        print("bad example:", bad_example)
    print("classes:")
    for key, n in sorted(hist.items()):
        h = {int(kv.split(":")[0]): int(kv.split(":")[1]) for kv in key.split(",")}
        print("  ", key, n, "four_cycles:", bd.four_cycles_from_hist(h))


if __name__ == "__main__":
    main()
