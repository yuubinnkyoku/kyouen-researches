"""Generate relabelled copies of the complement graphs (search order only).

The greedy colouring bound depends on vertex order, so different orders give
different search trees.  A permutation is applied to the vertex labels and the
map is saved as JSON so that any witness can be translated back.
"""
from __future__ import annotations

import json
import random
import sys


def load(path):
    with open(path, encoding="utf-8") as f:
        n, m = map(int, f.readline().split())
        ed = [tuple(int(x) for x in ln.split()) for ln in f if ln.strip()]
    assert len(ed) == m, (len(ed), m)
    return n, ed


def save(path, n, ed):
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"{n} {len(ed)}\n")
        for a, b in ed:
            f.write(f"{a} {b}\n")


def relabel(ed, perm):
    """new label of old vertex v is perm[v]  (a bijection)."""
    return [(perm[a], perm[b]) for a, b in ed]


def main():
    chart = json.load(open("chart_q7.json", encoding="utf-8"))
    out = {}
    for tag, key in (("G294", "G294"), ("G252", "G252")):
        n, ed = load(f"{tag}q7.txt")
        recs = chart[key]
        assert len(recs) == n
        # fibre-grouped order: by (u2, u1, t)
        order = sorted(range(n), key=lambda i: (recs[i]["u"][1], recs[i]["u"][0], recs[i]["t"]))
        perm_fib = [0] * n
        for new, old in enumerate(order):
            perm_fib[old] = new
        save(f"{tag}q7_fib.txt", n, relabel(ed, perm_fib))
        out[f"{tag}_fib"] = {"file": f"{tag}q7_fib.txt", "perm": perm_fib}
        for s in (11, 23):
            rnd = list(range(n))
            random.Random(s).shuffle(rnd)
            save(f"{tag}q7_r{s}.txt", n, relabel(ed, rnd))
            out[f"{tag}_r{s}"] = {"file": f"{tag}q7_r{s}.txt", "perm": rnd}
        print(tag, "n =", n, "variants written", flush=True)
    with open("perms_q7.json", "w", encoding="utf-8") as f:
        json.dump(out, f)


if __name__ == "__main__":
    sys.exit(main())
