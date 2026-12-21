"""Stage 2: explicit Sp(4,7) generators acting on the board, verified as
collineations; group order; and a first pass of short words that move the six
4-ovoids among themselves.

Writes: group.json, stage2.log
"""
from __future__ import annotations

import itertools
import json
import time
from pathlib import Path

import w37lib as W

HERE = Path(__file__).resolve().parent
log = []


def say(s):
    print(s)
    log.append(s)


t0 = time.time()
pts, idx = W.build_points()
board = [frozenset(L) for L in W.load_board_lines()]
board_set = set(board)

gens_raw = W.sp_generators(pts, idx)
say("candidate matrices in Sp(4,7): %d" % len(gens_raw))

# verify: bijection + every board line maps onto a board line
gens = []
for name, M in gens_raw:
    p = W.perm_from_mat(M, pts, idx)
    if len(set(p)) != 400:
        say("  %-16s NOT a bijection" % name)
        continue
    ok = all(frozenset(p[x] for x in L) in board_set for L in board)
    say("  %-22s bijection OK, collineation: %s" % (name, ok))
    if ok:
        gens.append((name, M, p))

say("")
say("kept %d generators: %s" % (len(gens), [g[0] for g in gens]))

# ---------------------------------------------------------------- the sets
sets = W.load_four_ovoids()
masks = {name: W.mask_of(S) for name, S in sets}
names = [s[0] for s in sets]
mask2name = {m: n for n, m in masks.items()}


def apply_perm_to_mask(p, mask):
    out = 0
    m = mask
    while m:
        b = m & -m
        x = b.bit_length() - 1
        out |= 1 << p[x]
        m ^= b
    return out


# first: do the generators themselves (or short words) move a set?
say("")
say("--- images of the six sets under single generators ---")
found = {}
for name, M, p in gens:
    for s in names:
        img = apply_perm_to_mask(p, masks[s])
        tgt = mask2name.get(img, "<new 4-ovoid>")
        if tgt != s:
            found.setdefault((s, tgt), []).append(name)
for k, v in sorted(found.items()):
    say("  %-8s -> %-10s via %s" % (k[0], k[1], v))

say("")
say("--- all words of length <= 2 ---")
words = []
for name, M, p in gens:
    words.append((name, p))
for (n1, M1, p1), (n2, M2, p2) in itertools.product(gens, gens):
    words.append((n1 + "*" + n2, W.compose(p1, p2)))
say("words: %d" % len(words))
hits = {}
for wname, p in words:
    for s in names:
        img = apply_perm_to_mask(p, masks[s])
        tgt = mask2name.get(img)
        if tgt and tgt != s:
            hits.setdefault((s, tgt), []).append(wname)
for k in sorted(hits):
    say("  %-8s -> %-10s via %s" % (k[0], k[1], hits[k][:3]))

# ---------------------------------------------------------------- group order
say("")
try:
    from sympy.combinatorics import Permutation, PermutationGroup

    sp = [Permutation(list(p)) for _, _, p in gens]
    G = PermutationGroup(sp)
    say("sympy PermutationGroup built (%d gens); computing order ..." % len(sp))
    order = G.order()
    say("|G| = %d" % order)
    say("|Sp(4,7)| = 276595200 ; |PSp(4,7)| = |Sp|/2 = %d" % (276595200 // 2))
    say("G equals the full projective image: %s" % (order == 276595200 // 2))
    say("transitive on points: %s" % G.is_transitive())
    say("orbits on points: %s" % ([len(o) for o in G.orbits()]))
    order_info = {"order": int(order), "expected_PSp": 276595200 // 2,
                  "is_full_PSp": order == 276595200 // 2,
                  "transitive": bool(G.is_transitive()),
                  "n_generators": len(sp)}
    (HERE / "group.json").write_text(json.dumps({
        **order_info,
        "generators": [{"name": n, "perm": list(p)} for n, _, p in gens],
    }, indent=1))
except Exception as e:  # pragma: no cover
    say("sympy group computation failed: %r" % (e,))

say("")
say("elapsed %.1fs" % (time.time() - t0))
(HERE / "stage2.log").write_text("\n".join(log) + "\n")
