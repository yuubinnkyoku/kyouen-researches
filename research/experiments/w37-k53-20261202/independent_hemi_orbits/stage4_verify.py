"""Stage 4: parse the frame-search hits, verify every witness, and assemble the
equivalence table under both the full collineation group PGSp(4,7) (order
276,595,200) and its index-2 subgroup PSp(4,7) = image of Sp(4,7) (order
138,297,600).

The frame enumeration is a bijection onto PGSp up to the scalar -1 (two frames
per projective element), and the two frames of one element carry the same
multiplier lam = B(E1,F1) modulo squares.  Hence
    frames with lam in {1,2,4} (squares)  <->  elements of PSp
    lam in {3,5,6} (non-squares)          <->  the other coset of PGSp/PSp.

Writes: equivalence.json, witnesses.json, stage4.log
"""
from __future__ import annotations

import json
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
SQ = {1, 2, 4}


def cols(nums):
    return [nums[4 * j:4 * j + 4] for j in range(4)]


def perm_of(nums):
    c = cols(nums)
    p = []
    for v in pts:
        img = [(v[0] * c[0][i] + v[1] * c[1][i] + v[2] * c[2][i] + v[3] * c[3][i]) % 7
               for i in range(4)]
        p.append(idx[W.canon(tuple(img))])
    return tuple(p)


def lam_of(nums):
    c = cols(nums)
    return W.bform(tuple(c[0]), tuple(c[1])) % 7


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
        return "image != target"
    return "OK"


table = {}       # (si,ti) -> dict(frames, psp_frames, verified)
witnesses = {}
for si in range(6):
    path = HERE / ("hits_S%d.txt" % si)
    if not path.exists():
        say("S%d: MISSING hits file" % si)
        continue
    rows = {}
    for ln in path.read_text().splitlines():
        v = [int(x) for x in ln.split()]
        rows.setdefault(v[0], []).append(v[1:])
    say("")
    say("S = %s" % names[si])
    for ti in range(6):
        got = rows.get(ti, [])
        rec = {"frames": len(got), "psp_frames": 0, "pgsp_frames": 0, "verified": 0}
        for nums in got:
            p = perm_of(nums)
            st = check(p, si, ti)
            if st != "OK":
                say("   !! frame failed: %s" % st)
                continue
            rec["verified"] += 1
            sq = lam_of(nums) in SQ
            rec["psp_frames" if sq else "pgsp_frames"] += 1
            key = "%s->%s" % (names[si], names[ti])
            if key not in witnesses:
                witnesses[key] = {
                    "from": names[si], "to": names[ti],
                    "matrix_columns_E1F1E2F2": nums,
                    "lambda": lam_of(nums),
                    "in_PSp": sq,
                    "in_PGSp_only": not sq,
                    "perm": list(p),
                }
        table[(si, ti)] = rec
        if got:
            say("  -> %-8s frames=%2d  verified=%2d  (PSp %d / PGSp-only %d)"
                % (names[ti], rec["frames"], rec["verified"],
                   rec["psp_frames"], rec["pgsp_frames"]))

# ------------------------------------------------------------------ summary
say("")
say("=== Orbit/equivalence summary ===")
say("frames per projective element = 2 (lifts +-g); lam is well defined mod squares")
for label, key in (("PGSp(4,7)", "pgsp_frames"), ("PSp(4,7)", "psp_frames")):
    say("")
    say("-- under %s (order %s)" % (label, 276595200 if label.startswith("PG") else 138297600))
    order = 276595200 if label.startswith("PG") else 138297600
    for si in range(6):
        diag = table[(si, si)][key] // 2
        say("   |Stab(%s)| = %d -> orbit size %d" % (names[si], diag, order // diag if diag else -1))
    adj = {(i, j) for (i, j), r in table.items() if r[key] > 0}
    seen, classes = set(), []
    for i in range(6):
        if i in seen:
            continue
        cl = sorted({j for j in range(6) if (i, j) in adj or (j, i) in adj} | {i})
        seen |= set(cl)
        classes.append(cl)
    say("   classes: %s  -> %d orbits represented"
        % ([[names[j] for j in cl] for cl in classes], len(classes)))

out = {
    "group_PGSp_order": 276595200,
    "group_PSp_order": 138297600,
    "note": ("complete enumeration: 400*2058*48*7 = 276595200 frames = |Sp(4,7)|; "
             "each projective collineation occurs exactly twice (g and -g); "
             "lam = B(E1,F1) is a square iff the element lies in PSp"),
    "names": names,
    "table": {"%d,%d" % k: v for k, v in table.items()},
    "witnesses_verified": len(witnesses),
}
(HERE / "equivalence.json").write_text(json.dumps(out, indent=1))
(HERE / "witnesses.json").write_text(json.dumps(witnesses, indent=1))
(HERE / "stage4.log").write_text("\n".join(log) + "\n")
say("")
say("wrote equivalence.json (%d verified witnesses)" % len(witnesses))
