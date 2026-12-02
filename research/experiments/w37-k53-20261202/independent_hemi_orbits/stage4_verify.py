"""Stage 4: parse the frame-search hits, turn each matrix into a permutation of
the 400 points, and VERIFY it: bijection, every board line maps onto a board
line, and S maps exactly onto the claimed target.  Then assemble the equivalence
table and the stabiliser orders.

Writes: equivalence.json, witnesses.json, stage4.log
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import w37lib as W

HERE = Path(__file__).resolve().parent
log = []


def say(s):
    print(s)
    log.append(s)


pts, idx = W.build_points()
board = [frozenset(L) for L in W.load_board_lines()]
board_set = set(board)
sets = W.load_four_ovoids()
names = [s[0] for s in sets]
masks = [W.mask_of(S) for _, S in sets]


def perm_of_matrix(nums):
    M = [nums[0:4], nums[4:8], nums[8:12], nums[12:16]]
    p = []
    for v in pts:
        img = [sum(M[i][j] * v[j] for j in range(4)) % 7 for i in range(4)]
        p.append(idx[W.canon(tuple(img))])
    return tuple(p)


def check(p, si, ti):
    if len(set(p)) != 400:
        return "not a bijection"
    for L in board:
        if frozenset(p[x] for x in L) not in board_set:
            return "not a collineation"
    img = 0
    for q in sets[si][1]:
        img |= 1 << p[q]
    if img != masks[ti]:
        return "does not map S onto T"
    return "OK"


table = {}
stab = {}
witness = {}
for si in range(6):
    path = HERE / ("hits_S%d.txt" % si)
    if not path.exists():
        say("S%d: no hits file" % si)
        continue
    rows = {}
    for ln in path.read_text().splitlines():
        v = [int(x) for x in ln.split()]
        rows.setdefault(v[0], []).append(v[1:])
    say("")
    say("S = %s" % names[si])
    for ti in range(6):
        got = rows.get(ti, [])
        if not got:
            table[(si, ti)] = 0
            say("  -> %-8s : 0 frames" % names[ti])
            continue
        n_ok = 0
        verdict = None
        for nums in got:
            p = perm_of_matrix(nums)
            st = check(p, si, ti)
            if st == "OK":
                n_ok += 1
                if (si, ti) not in witness:
                    witness[(si, ti)] = {"matrix": nums, "perm": list(p)}
            verdict = st
        table[(si, ti)] = len(got)
        if si == ti:
            stab[si] = len(got) // 2
        say("  -> %-8s : %4d frames, %d verified (%s)"
            % (names[ti], len(got), n_ok, verdict))

say("")
say("stabiliser orders (frames/2, the enumeration is 2-to-1 onto PSp):")
order = 138297600
for si in range(6):
    if si in stab:
        say("  |Stab(%s)| = %d   -> orbit size %d"
            % (names[si], stab[si], order // stab[si]))

# equivalence classes among the six
say("")
adj = {(i, j) for (i, j), n in table.items() if n > 0}
classes = []
seen = set()
for i in range(6):
    if i in seen:
        continue
    cl = [j for j in range(6) if (i, j) in adj or (j, i) in adj or j == i]
    cl = sorted(set(cl) | {i})
    seen |= set(cl)
    classes.append(cl)
say("classes among the six: %s" % [[names[j] for j in cl] for cl in classes])
say("number of PSp(4,7)-orbits represented: %d" % len(classes))

out = {
    "group_order_PSp47": order,
    "note_frames": "400*2058*48*7 = 276595200 = |Sp(4,7)|; the map frame -> projective element is exactly 2-to-1",
    "names": names,
    "frames_table": {"%d,%d" % k: v for k, v in table.items()},
    "stab_orders": {names[i]: stab[i] for i in stab},
    "orbit_sizes": {names[i]: order // stab[i] for i in stab},
    "classes": [[names[j] for j in cl] for cl in classes],
    "n_classes": len(classes),
}
(HERE / "equivalence.json").write_text(json.dumps(out, indent=1))
(HERE / "witnesses.json").write_text(json.dumps(
    {"%s->%s" % (names[i], names[j]): v for (i, j), v in witness.items()}, indent=0))
(HERE / "stage4.log").write_text("\n".join(log) + "\n")
