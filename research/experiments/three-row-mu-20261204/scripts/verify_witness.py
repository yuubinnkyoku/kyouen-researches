#!/usr/bin/env python3
"""Independent verification of all minimal witnesses produced by enum_mu3m.js.

For every results/q*_m*_cap*.json, take each recorded minimal witness
(column-major list of occupied rows) and check, from scratch with exact
rational arithmetic and NO circle catalog:
  (1) |S| == mu claimed in the file;
  (2) S is safe: no q cells of S on a common circle or line;
  (3) S is maximal: for every empty cell e, S + e contains q cells on a
      common circle or line.
Exits nonzero on any failure.
"""
import glob
import json
import sys
from itertools import combinations

from brute_mu3m import cells, on_circle_or_line


def subset_unsafe(S, q):
    if len(S) < q:
        return False
    return any(on_circle_or_line(list(c)) for c in combinations(S, q))


def verify_file(path):
    d = json.load(open(path))
    q, m, mu = d["q"], d["m"], d["mu"]
    cs = cells(m)
    pos = {(r, c): i for i, (r, c) in enumerate(cs)}
    bad = 0
    for w in d["minWitnesses"]:
        S = [(r, c) for c, rows in enumerate(w) for r in rows]
        if len(S) != mu:
            bad += 1
            print(f"  BAD size {path}: |S|={len(S)} != mu={mu}")
            continue
        if subset_unsafe(S, q):
            bad += 1
            print(f"  BAD unsafe {path}: {w}")
            continue
        maximal = True
        for (r, c) in cs:
            if r in w[c]:
                continue
            if not subset_unsafe(S + [(r, c)], q):
                maximal = False
                break
        if not maximal:
            bad += 1
            print(f"  BAD not maximal {path}: {w}")
    status = "OK" if bad == 0 else f"{bad} FAILURES"
    print(f"{path}: q={q} m={m} mu={mu} witnesses={len(d['minWitnesses'])} -> {status}")
    return bad


def main():
    total = 0
    files = sorted(glob.glob("results/q*_m*_cap*.json"))
    for f in files:
        total += verify_file(f)
    print(f"\n{len(files)} files, {total} total failures")
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
