"""Stage 1: rebuild W(3,7), verify the board, verify the six 4-ovoids, and
recompute the line-profile invariants (n_j, K_t) and the induced-graph spectrum.

Writes: geometry.json, six_sets.json, stage1.log
"""
from __future__ import annotations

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
say("points: %d, first 5 = %s, last = %s" % (len(pts), pts[:5], pts[-1]))

board = W.load_board_lines()
iso_rebuilt, noniso = W.build_all_lines(pts, idx)
iso_set = set(iso_rebuilt)
say("lines of PG(3,7): %d iso + %d non-iso = %d"
    % (len(iso_rebuilt), len(noniso), len(iso_rebuilt) + len(noniso)))

board_set = set(board)
say("board file: %d lines" % len(board))
say("rebuilt isotropic lines == board file (as sets): %s" % (board_set == iso_set))
diff = board_set.symmetric_difference(iso_set)
if diff:
    say("  symmetric difference: %d lines" % len(diff))
    for L in list(diff)[:4]:
        say("   %s" % (sorted(L),))

# GQ(7,7) axioms on the board
from collections import Counter

pt_lines = [[] for _ in range(W.NPOINTS)]
for li, L in enumerate(board):
    for p in L:
        pt_lines[p].append(li)
say("points per line: %s ; lines per point: %s"
    % (sorted({len(L) for L in board}), sorted({len(x) for x in pt_lines})))
pairs = Counter()
for L in board:
    for a, b in __import__("itertools").combinations(sorted(L), 2):
        pairs[(a, b)] += 1
say("max multiplicity of a point pair on a line: %d" % max(pairs.values()))

# collinearity graph sanity: srg(400,56,6,8)
coll = [[j for j in W_ for W_ in ()]] if False else None
bmasks = [W.mask_of(L) for L in board]
iso_masks = bmasks
noniso_masks = [W.mask_of(L) for L in noniso]

# ---------------------------------------------------------------- six sets
sets = W.load_four_ovoids()
say("")
say("six 4-ovoids loaded: %s" % ([s[0] for s in sets]))
info = []
for name, S in sets:
    m = W.mask_of(S)
    h = W.isotropic_hist(m, iso_masks)
    nj = W.noniso_profile(m, noniso_masks)
    rec = {
        "id": name, "size": len(S), "mask": m,
        "iso_hist": {j: v for j, v in enumerate(h) if v},
        "is_4ovoid": h[4] == 400,
        "nj": nj,
        "K3": W.Kt(nj, 3), "K4": W.Kt(nj, 4), "K5": W.Kt(nj, 5),
        "pool": None, "points": S,
    }
    info.append(rec)
    say("%-8s size=%3d hist=%s K3=%5d K4=%5d K5=%5d nj=%s"
        % (name, len(S), rec["iso_hist"], rec["K3"], rec["K4"], rec["K5"], nj))

# complement bookkeeping
say("")
for i in range(6):
    for j in range(i + 1, 6):
        if set(info[i]["points"]) == set(range(400)) - set(info[j]["points"]):
            say("complement pair: %s <-> %s" % (info[i]["id"], info[j]["id"]))

# ------------------------------------------------- induced graph spectra
try:
    import numpy as np

    def spectrum(mask):
        verts = [p for p in range(400) if (mask >> p) & 1]
        pos = {p: i for i, p in enumerate(verts)}
        A = np.zeros((len(verts), len(verts)))
        for p in verts:
            v = w37_coll[p]
            for q in v:
                if (mask >> q) & 1:
                    A[pos[p], pos[q]] = 1
        ev = np.linalg.eigvalsh(A)
        return [round(float(x), 6) for x in ev]

    # collinearity from the form (independent of the board file)
    w37_coll = [[j for j in range(400) if j != i and W.bform(pts[i], pts[j]) == 0]
                for i in range(400)]
    say("")
    say("collinearity degrees: %s" % sorted({len(c) for c in w37_coll}))
    for rec in info:
        ev = spectrum(rec["mask"])
        rec["spectrum"] = ev
        rec["spectrum_key"] = sorted(set(ev))
        say("%-8s spectrum distinct values: %s" % (rec["id"], [round(x, 4) for x in sorted(set(ev))]))
    groups = {}
    for rec in info:
        groups.setdefault(tuple(rec["spectrum_key"]), []).append(rec["id"])
    say("spectrum classes: %s" % list(groups.values()))
except ImportError:
    say("numpy unavailable; spectrum skipped")

say("")
say("elapsed %.1fs" % (time.time() - t0))

(HERE / "stage1.log").write_text("\n".join(log) + "\n")
(HERE / "geometry.json").write_text(json.dumps({
    "points": len(pts),
    "lines_iso": len(iso_rebuilt),
    "lines_noniso": len(noniso),
    "board_matches_rebuild": board_set == iso_set,
    "board_file": str(W.BOARD_FILE if W.BOARD_FILE.exists() else W.BOARD_FILE_ALT),
    "points_per_line": sorted({len(L) for L in board}),
    "lines_per_point": sorted({len(x) for x in pt_lines}),
    "max_pair_multiplicity": max(pairs.values()),
}, indent=1))
(HERE / "six_sets.json").write_text(json.dumps({
    "sets": [{k: v for k, v in r.items() if k != "mask"} for r in info]
}, indent=1))
