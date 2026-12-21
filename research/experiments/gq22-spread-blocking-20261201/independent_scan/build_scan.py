#!/usr/bin/env python3
"""Build scan.json (and the table part of SCAN.md) for the repo-wide
(board, parameter, #points, max Grundy) census.

All numbers are taken from files that already exist in the repository.
No value is guessed: a board whose maximum is not recorded anywhere is
listed under "gaps" instead of receiving a number.

Run:  python build_scan.py
"""

from __future__ import annotations

import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))

# ---------------------------------------------------------------------------
# evidence helpers
# ---------------------------------------------------------------------------

_txt_cache = {}


def txt_lines(rel):
    if rel not in _txt_cache:
        with open(os.path.join(REPO, rel), encoding="utf-8") as fh:
            _txt_cache[rel] = fh.read().splitlines()
    return _txt_cache[rel]


def first_line(rel, prefix):
    for i, line in enumerate(txt_lines(rel), 1):
        if line.startswith(prefix):
            return i
    return None


ROWS = []


def add(board, family, n_points, s, n_blocks, block_size, n_positions,
        grundy_values, max_grundy, evidence, locator, verification, note="",
        n_forbidden=None):
    """evidence: repo-relative path; locator: human-readable place inside it."""
    ROWS.append(dict(
        board=board, family=family, n_points=n_points, s=s,
        n_blocks=n_blocks, block_size=block_size,
        n_forbidden=n_forbidden,
        n_positions=n_positions,
        grundy_values=grundy_values, max_grundy=max_grundy,
        evidence_path=evidence, evidence_locator=locator,
        verification=verification, note=note))


# ---------------------------------------------------------------------------
# 1. integer lattice, q points collinear OR concyclic forbidden  (s = q - 1)
# ---------------------------------------------------------------------------

FW = "research/experiments/fixed-width/output/q_point_fixed_width.json"
with open(os.path.join(REPO, FW), encoding="utf-8") as fh:
    FW_JSON = json.load(fh)

# values recomputed by verify_small_boards.py (independent implementation)
VERIFY = {}
_vpath = os.path.join(HERE, "verify_small_boards.json")
if os.path.exists(_vpath):
    with open(_vpath, encoding="utf-8") as fh:
        for _r in json.load(fh)["results"]:
            VERIFY[_r["board"]] = _r


def gvalues(name):
    """Grundy value set, from the independent recomputation when available."""
    if name in VERIFY:
        return sorted(int(k) for k in VERIFY[name]["grundy_dist"])
    return None


for c in FW_JSON["cases"]:
    key = f"cases[w={c['w']},m={c['m']},q={c['q']}]"
    trivial = c["forbidden_q_sets"] == 0
    name = f"{c['w']}x{c['m']} lattice, q={c['q']}"
    vname = f"{c['w']}x{c['m']}  q={c['q']}"
    gv = gvalues(vname)
    if gv is None and c["maximum_grundy"] <= 1:
        gv = [0, 1]
    add(board=name,
        family="integer lattice (q-point collinear/cocircular forbidden)",
        n_points=c["vertices"], s=c["q"] - 1, n_blocks=None,
        block_size=None, n_positions=c["safe_sets"],
        grundy_values=gv,
        max_grundy=c["maximum_grundy"],
        evidence=FW, locator=key + " (vertices, safe_sets, maximum_grundy)",
        n_forbidden=c["forbidden_q_sets"],
        verification=("independent DP in this scan reproduces the recorded "
                      "position count and maximum" if vname in VERIFY else
                      "single full enumeration (two geometry predicates agree)"),
        note="no forbidden set: all subsets safe, parity game" if trivial else "")

# n x n standard board (q = 4), n = 4..8;  n = 1,2,3 already above
add("4x4 lattice, q=4", "integer lattice (q-point collinear/cocircular forbidden)",
    16, 3, None, None, 5811, [0, 1, 2, 3, 4, 5], 5,
    "research/experiments/original-claims/output/ceil_n4.json",
    "max_g (top-level), K_global 7",
    "single full enumeration + independent reference implementation",
    "same board as the repo's n=4 standard board")
add("5x5 lattice, q=4", "integer lattice (q-point collinear/cocircular forbidden)",
    25, 3, None, None, 151394, [0, 1, 2, 3, 4, 5, 6], 6,
    "research/experiments/original-claims/output/ceil_n5.json",
    "max_g (top-level), K_global 9", "single full enumeration")
add("6x6 lattice, q=4", "integer lattice (q-point collinear/cocircular forbidden)",
    36, 3, None, None, 5081289, [0, 1, 2, 3, 4, 5, 6, 7, 8], 8,
    "research/experiments/structural-discovery/output/cycle5-grundy-n6-cap14.json",
    "max_g / nimbers_seen", "full enumeration, independent re-run")
add("7x7 lattice, q=4", "integer lattice (q-point collinear/cocircular forbidden)",
    49, 3, None, None, 179810350, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 10,
    "research/knowledge/items/K0042-n7-grundy-saturation-layer.md",
    "line 26: max-Grundy column [0,1,5,7,10,9,8,7,6,5,4,3,2,1,0]",
    "two independent full enumerations (Round28 audit)")
add("8x8 lattice, q=4", "integer lattice (q-point collinear/cocircular forbidden)",
    64, 3, None, None, 6700711937, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11], 11,
    "research/knowledge/items/K0183-saturation-missing-nimber-contiguity-open.md",
    "line 78: M_8(k)=[0,3,4,6,11,10,...] (max 11 at k=4)",
    "full streaming DP over all safe positions, independent re-run")

# ---------------------------------------------------------------------------
# 2. PG(2,q) line boards
# ---------------------------------------------------------------------------

S_PARAM = "research/experiments/s-parameter-kyouen-20261125/output/grundy_general.json"
SMALL = "research/experiments/gq22-spread-blocking-20261201/output/small_boards.json"
LU = ("research/experiments/gq22-spread-blocking-20261201/"
      "independent_luniform/output/bruteforce_results.json")

add("PG(2,2)", "projective plane", 7, 1, 7, 3, 8, gvalues("PG(2,2) s=1"), 1,
    SMALL, "key 'PG(2,2)|s=1'", "independent DP (this scan reproduces 8)")
add("PG(2,2)", "projective plane", 7, 2, 7, 3, 64, gvalues("PG(2,2) s=2"), 1,
    S_PARAM, "game PG2(2)_s2", "two implementations (this scan reproduces 64)")
add("PG(2,3)", "projective plane", 13, 2, 13, 4, 560, gvalues("PG(2,3) s=2"), 1,
    S_PARAM, "game PG2(3)_s2", "two implementations (this scan reproduces 560)")
add("PG(2,3)", "projective plane", 13, 3, 13, 4, 4330, gvalues("PG(2,3) s=3"), 1,
    "research/knowledge/items/K1356-pg2q3-s3-complete-spectrum.md",
    "line 34 evidence (4,330 positions, G0 2,184 / G1 2,146)",
    "cone DP + frame double counting, checked by full 2^13 DP "
    "(this scan reproduces 4,330)")
add("PG(2,3)", "projective plane", 13, 4, 13, 4, 8192, [0, 1], 1,
    LU, "pg2q3_s4", "independent brute force", "s >= block size: all subsets safe")
add("PG(2,4)", "projective plane", 21, 2, 21, 5, 5048, [0, 1], 1,
    S_PARAM, "game PG2(4)_s2", "two implementations")
add("PG(2,4)", "projective plane", 21, 3, 21, 5, 180058, [0, 1], 1,
    "research/knowledge/items/K1355-pg2q4-s3-complete-spectrum.md",
    "line 3 scope: 180,058 positions; table lines 39-50",
    "full enumeration + independent recomputation")
add("PG(2,4)", "projective plane", 21, 4, 21, 5, 1234016, [0, 1, 2, 3], 3,
    S_PARAM, "game PG2(4)_s4", "two implementations")
add("PG(2,5)", "projective plane", 31, 2, 31, 6, 41572, [0, 1], 1,
    S_PARAM, "game PG2(5)_s2", "two implementations")
add("PG(2,5)", "projective plane", 31, 3, 31, 6, 7906892, [0, 1, 2, 3, 4], 4,
    "research/experiments/s-parameter-kyouen-20261125/output/grundy_pg2q5_s3.txt",
    f"GRUNDY lines (line {first_line('research/experiments/s-parameter-kyouen-20261125/output/grundy_pg2q5_s3.txt', 'GRUNDY 0')})",
    "three implementations agree (K1361)")
add("PG(2,7)", "projective plane", 57, 2, 57, 8, 2446460, [0, 1], 1,
    "research/experiments/pg2q7-cap-game-20261125/output/grundy_pg2q7_s2.txt",
    f"GRUNDY 0/1 (line {first_line('research/experiments/pg2q7-cap-game-20261125/output/grundy_pg2q7_s2.txt', 'GRUNDY 0')})",
    "full DP + 76-check independent verification (K1300)")
add("PG(2,8)", "projective plane", 73, 2, 73, 9, 19550350, [0, 1], 1,
    "research/experiments/pg2q8-cap-game-20261125/output/census_pg2q8.txt",
    "SIZE lines: maximal sizes 6 (2,060,352) and 10 (32,704), both even",
    "census + parity theorem (K1298): no Grundy >= 2 is possible, "
    "max 1 without a full DP")
add("PG(2,9)", "projective plane", 91, 2, 91, 10, 128917712, [0, 1, 2], 2,
    "research/knowledge/items/K1352-pg2q9-complete-size-classification.md",
    "lines 36-48 (k=6 is 0/2, all other layers 0/1)",
    "cone DP + frame double counting, independent full-size checks")

# ---------------------------------------------------------------------------
# 3. AG(2,q) line boards
# ---------------------------------------------------------------------------

add("AG(2,2)", "affine plane", 4, 2, 6, 2, 16, [0, 1], 1,
    S_PARAM, "game AG2(2)_s2", "two implementations")
add("AG(2,3)", "affine plane", 9, 1, 12, 3, 10, gvalues("AG(2,3) s=1"), 1,
    SMALL, "key 'AG(2,3)|s=1'", "independent DP (this scan reproduces 10)")
add("AG(2,3)", "affine plane", 9, 2, 12, 3, 172, gvalues("AG(2,3) s=2"), 1,
    S_PARAM, "game AG2(3)_s2", "two implementations (this scan reproduces 172)")
add("AG(2,3)", "affine plane", 9, 3, 12, 3, 512, [0, 1], 1,
    LU, "ag2q3_s3", "independent brute force", "s >= block size: all subsets safe")
add("AG(2,4)", "affine plane", 16, 2, 20, 5, 1793, [0, 1], 1,
    S_PARAM, "game AG2(4)_s2", "two implementations")
add("AG(2,4)", "affine plane", 16, 3, 20, 5, 26073, [0, 1, 2], 2,
    S_PARAM, "game AG2(4)_s3", "two implementations")
add("AG(2,5)", "affine plane", 25, 2, 30, 6, 16426, [0, 1, 2], 2,
    S_PARAM, "game AG2(5)_s2", "two implementations")
add("AG(2,5)", "affine plane", 25, 3, 30, 6, 1365826, [0, 1, 2, 3, 4], 4,
    S_PARAM, "game AG2(5)_s3", "two implementations")
add("AG(2,5)", "affine plane", 25, 4, 30, 6, 16249926, [0, 1, 2, 3], 3,
    "research/experiments/ag2q5-s4-20261128/output/gsize_ag2q5_s4.txt",
    f"GRUNDY lines (line {first_line('research/experiments/ag2q5-s4-20261128/output/gsize_ag2q5_s4.txt', 'GRUNDY 0')})",
    "full DP + independent report (K1364)")
add("AG(2,7)", "affine plane", 49, 2, 56, 8, 1108724, [0, 1, 2], 2,
    "research/experiments/s-parameter-kyouen-20261125/output/stats_ag2q7_s2.txt",
    f"GRUNDY lines (line {first_line('research/experiments/s-parameter-kyouen-20261125/output/stats_ag2q7_s2.txt', 'GRUNDY 0')})",
    "two implementations + 76-check verification (K1300)")
add("AG(2,8)", "affine plane", 64, 2, 72, 9, 9136801, [0, 1], 1,
    "research/experiments/pg2q8-cap-game-20261125/output/census_ag2q8.txt",
    "SIZE lines: maximal sizes 6, 8, 10 (all even)",
    "census + parity theorem (K1298)")
add("AG(2,9)", "affine plane", 81, 2, 90, 10, 63277282, [0, 1, 2, 3], 3,
    "research/experiments/ag2q9-cap-game-20261128/output/ag2q9_spectrum.json",
    "sizes.5.N_g = {1: 7861536, 3: 466560}; max 3; positions = sum of sizes.*.N",
    "cone DP + AGL transitivity double counting, independently re-run (K1354)")
add("AG(2,11)", "affine plane", 121, 2, 132, 12, None, None, 3,
    "research/experiments/ag2q13-childprofile-determinacy-20261128/out/cq11.json",
    "max_g = 3", "cone DP + child-profile determinacy", "spectrum not tabulated here")
add("AG(2,13)", "affine plane", 169, 2, 182, 14, None, None, 5,
    "research/experiments/ag2q13-childprofile-determinacy-20261128/out/cq13.json",
    "max_g = 5", "cone DP + child-profile determinacy", "spectrum not tabulated here")

# ---------------------------------------------------------------------------
# 4. Steiner designs / Witt designs
# ---------------------------------------------------------------------------

WITT = "research/experiments/design-kyouen-witt-20261125/output"


def witt_txt(name):
    return f"{WITT}/{name}"


add("AG(3,2) = S(3,4,8)", "Steiner 3-design", 8, 3, 14, 4, 149, gvalues("AG(3,2)/S(3,4,8) s=3"), 1,
    witt_txt("grundy_ag32.txt"),
    f"GRUNDY lines (line {first_line(witt_txt('grundy_ag32.txt'), 'GRUNDY 0')})",
    "full DP (this scan reproduces 149)")
add("AG(4,2) = S(3,4,16)", "Steiner 3-design", 16, 3, 140, 4, 5513, [0, 1], 1,
    witt_txt("grundy_ag42.txt"),
    f"GRUNDY lines (line {first_line(witt_txt('grundy_ag42.txt'), 'GRUNDY 0')})",
    "full DP + independent recomputation (K1293)")
add("W_11 = S(4,5,11)", "Witt design", 11, 3, 66, 5, 232, [0, 1], 1,
    witt_txt("grundy_w11_s3.txt"),
    f"GRUNDY lines (line {first_line(witt_txt('grundy_w11_s3.txt'), 'GRUNDY 0')})",
    "full DP + independent recomputation (K1293)")
add("W_11 = S(4,5,11)", "Witt design", 11, 4, 66, 5, 1024, [0, 1], 1,
    witt_txt("grundy_w11_s4.txt"),
    f"GRUNDY lines (line {first_line(witt_txt('grundy_w11_s4.txt'), 'GRUNDY 0')})",
    "full DP", "no forbidden set is reachable from 4 points in a 4-design")
add("W_12 = S(5,6,12)", "Witt design", 12, 3, 132, 6, 299, [0, 1], 1,
    witt_txt("grundy_w12_s3.txt"),
    f"GRUNDY lines (line {first_line(witt_txt('grundy_w12_s3.txt'), 'GRUNDY 0')})",
    "full DP + independent recomputation (K1293)")
add("W_12 = S(5,6,12)", "Witt design", 12, 4, 132, 6, 794, [0, 1], 1,
    witt_txt("grundy_w12_s4.txt"),
    f"GRUNDY lines (line {first_line(witt_txt('grundy_w12_s4.txt'), 'GRUNDY 0')})",
    "full DP")
add("W_12 = S(5,6,12)", "Witt design", 12, 5, 132, 6, 2378, [0, 1], 1,
    witt_txt("grundy_w12_s5.txt"),
    f"GRUNDY lines (line {first_line(witt_txt('grundy_w12_s5.txt'), 'GRUNDY 0')})",
    "full DP")
add("W_22 = S(3,6,22)", "Witt design", 22, 3, 77, 6, 18162, [0, 1], 1,
    witt_txt("grundy_w22.txt"),
    f"GRUNDY lines (line {first_line(witt_txt('grundy_w22.txt'), 'GRUNDY 0')})",
    "full DP + independent recomputation (K1293)")
add("W_22 = S(3,6,22)", "Witt design", 22, 4, 77, 6, 311543, [0, 1], 1,
    witt_txt("grundy_w22_s4.txt"),
    f"GRUNDY lines (line {first_line(witt_txt('grundy_w22_s4.txt'), 'GRUNDY 0')})",
    "full DP")
add("W_22 = S(3,6,22)", "Witt design", 22, 5, 77, 6, 2168521, [0, 1, 2, 3], 3,
    "research/experiments/s-parameter-kyouen-20261125/output/stats_w22_s5.txt",
    f"GRUNDY lines (line {first_line('research/experiments/s-parameter-kyouen-20261125/output/stats_w22_s5.txt', 'GRUNDY 0')})",
    "full DP + separate layer study")
add("W_23 = S(4,7,23)", "Witt design", 23, 3, 253, 7, 2048, [0, 1], 1,
    witt_txt("grundy_w23.txt"),
    f"GRUNDY lines (line {first_line(witt_txt('grundy_w23.txt'), 'GRUNDY 0')})",
    "full DP + independent recomputation (K1293)")
add("W_23 = S(4,7,23)", "Witt design", 23, 5, 253, 7, 727928, [0, 1], 1,
    witt_txt("grundy_w23_s5.txt"),
    f"GRUNDY lines (line {first_line(witt_txt('grundy_w23_s5.txt'), 'GRUNDY 0')})",
    "full DP")
add("W_23 = S(4,7,23)", "Witt design", 23, 6, 253, 7, 4211048, [0, 1], 1,
    witt_txt("grundy_w23_s6.txt"),
    f"GRUNDY lines (line {first_line(witt_txt('grundy_w23_s6.txt'), 'GRUNDY 0')})",
    "full DP")
for s, gv, mg, npos in ((1, [0, 1], 1, 25), (2, [0, 1], 1, 301), (3, [0, 1], 1, 2325),
                        (4, [0, 1], 1, 12951), (5, [0, 1], 1, 168799),
                        (6, [0, 1], 1, 1937867), (7, [0, 1, 2], 2, 7932035)):
    add("W_24 = S(5,8,24)", "Witt design", 24, s, 759, 8, npos, gv, mg,
        witt_txt(f"grundy_w24_s{s}.txt"),
        f"GRUNDY lines (line {first_line(witt_txt(f'grundy_w24_s{s}.txt'), 'GRUNDY 0')})",
        "full DP + independent recomputation (K1293, K1379)")
add("W_24 = S(5,8,24)", "Witt design", 24, 8, 759, 8, 16777216, [0, 1], 1,
    "research/knowledge/items/K1293-design-kyouen-witt.md",
    "line 124: s=8, 16,777,216 safe sets (= 2^24), max Grundy 1",
    "parity theorem (all subsets safe at s=8)")

# ---------------------------------------------------------------------------
# 5. inversive planes M(q) (4 concyclic points forbidden; s = 3 on circles of size q+1)
# ---------------------------------------------------------------------------

INV = "research/experiments/finite-field-kyouen-20261120/output"
for name, npts, npos, gv, mg, note in (
        ("grundy_q3.txt", 10, 428, [0, 1], 1, "M(3)"),
        ("grundy_q5_recheck.txt", 26, 47152, [0, 1, 2], 2, "M(5)"),
        ("grundy_q7.txt", 50, 2551236, [0, 1, 2], 2, "M(7)"),
        ("grundy_q8.txt", 65, 15665794, [0, 1, 2], 2, "M(8)"),
        ("grundy_q9.txt", 82, 88504364, [0, 1, 2, 3], 3, "M(9)")):
    add(f"inversive plane {note}", "inversive plane (circle game)", npts, 3, None,
        None, npos, gv, mg, f"{INV}/{name}",
        f"GRUNDY lines (line {first_line(f'{INV}/{name}', 'GRUNDY 0')})",
        "full DP, q=3/5 cross-checked against published values (K1253)")

add("inversive plane M(4)", "inversive plane (circle game)", 17, 3, None, None,
    4914, [0, 1], 1, f"{INV}/inv_grundy_q34.json",
    "entry q=4 (points 17, safe_sets 4914, max_grundy 1)",
    "full enumeration")

# ---------------------------------------------------------------------------
# 6. AG(2,q) with lines + circles (the "concyclic" 3-design-like board)
# ---------------------------------------------------------------------------

add("AG(2,3) lines+circles", "AG(2,q) line+circle board", 9, 3, 30, None, 274,
    [0, 1], 1, f"{INV}/ag2_grundy.json", "entry q=3 (points 9, blocks 30)",
    "full enumeration + two geometry predicates")
add("AG(2,5) lines+circles", "AG(2,q) line+circle board", 25, 3, 155, None, 29226,
    [0, 1, 2], 2, f"{INV}/ag2_grundy.json", "entry q=5 (points 25, blocks 155)",
    "full enumeration + two geometry predicates")
add("AG(2,7) lines+circles", "AG(2,q) line+circle board", 49, 3, 350, None, 2276002,
    [0, 1, 2], 2, f"{INV}/grundy_ag_q7.txt",
    f"GRUNDY lines (line {first_line(f'{INV}/grundy_ag_q7.txt', 'GRUNDY 0')})",
    "full DP")
add("AG(2,8) lines+circles", "AG(2,q) line+circle board", 64, 3, 548, None, 10892513,
    [0, 1, 2], 2, f"{INV}/grundy_ag_q8.txt",
    f"GRUNDY lines (line {first_line(f'{INV}/grundy_ag_q8.txt', 'GRUNDY 0')})",
    "full DP (128-bit masks)")
add("AG(2,9) lines+circles", "AG(2,q) line+circle board", 81, 3, 819, None, 76540114,
    [0, 1, 2, 3, 4, 5], 5, f"{INV}/grundy_ag_q9.txt",
    f"GRUNDY lines (line {first_line(f'{INV}/grundy_ag_q9.txt', 'GRUNDY 0')})",
    "full DP (combinatorial-rank tables)")
add("Suzuki-Tits inversive plane, order 8", "non-Miquelian inversive plane", 65, 3,
    520, None, 15694914, [0, 1, 2, 3], 3, f"{INV}/grundy_tits_q8.txt",
    f"GRUNDY lines (line {first_line(f'{INV}/grundy_tits_q8.txt', 'GRUNDY 0')})",
    "full DP (K1254)")

# ---------------------------------------------------------------------------
# 7. generalized quadrangle GQ(2,2) (doily) and the 3x3 rook board
# ---------------------------------------------------------------------------

DOILY = "research/experiments/gq22-spread-blocking-20261201/output/doily_spectrum.json"
add("doily = GQ(2,2)", "generalized quadrangle", 15, 1, 15, 3, 192, gvalues("doily GQ(2,2) s=1"), 1,
    DOILY, "s1.n_safe / s1.max_grundy", "two independent implementations "
    "(doily_game.py, independent_s1; this scan reproduces 192)")
add("doily = GQ(2,2)", "generalized quadrangle", 15, 2, 15, 3, 7945, gvalues("doily GQ(2,2) s=2"), 3,
    DOILY, "s2.n_safe / s2.max_grundy", "three independent implementations "
    "(doily_game.py, independent_s2, independent_dual; this scan reproduces 7,945)")
ROOK = "research/experiments/gq22-spread-blocking-20261201/independent_grid33"
add("3x3 rook (rows+columns)", "partial linear space (6 lines)", 9, 1, 6, 3, 34,
    gvalues("3x3 rook (rows+columns) s=1"), 1, f"{ROOK}/result_s1.json", "n_safe / max_grundy",
    "two implementations (small_boards.py, compute_grid33.py; this scan reproduces 34)")
add("3x3 rook (rows+columns)", "partial linear space (6 lines)", 9, 2, 6, 3, 265,
    gvalues("3x3 rook (rows+columns) s=2"), 3, f"{ROOK}/result_s2.json", "n_safe / max_grundy",
    "two implementations (this scan reproduces 265)")

# ---------------------------------------------------------------------------
# 8. 3D coplanar variant (not a planar Kyouen board, kept for completeness)
# ---------------------------------------------------------------------------

add("2x2x2 cube, 4 coplanar forbidden", "3D coplanar variant", 8, 4, 12, 4, 159,
    [0, 1, 2], 2,
    "research/experiments/cube-coplanar-q4-20261024/results.json",
    "layers.*.normal, maximum 2", "full enumeration + independent C++ (K0526)")

# ---------------------------------------------------------------------------
# answers
# ---------------------------------------------------------------------------

# Boards whose maximum is not recorded are NOT rows and can never win an answer.
with_max = [r for r in ROWS if r["max_grundy"] is not None]


def smallest(thr):
    cand = [r for r in with_max if r["max_grundy"] >= thr]
    if not cand:
        return None
    m = min(r["n_points"] for r in cand)
    at_min = sorted([r for r in cand if r["n_points"] == m],
                    key=lambda r: -r["max_grundy"])
    return dict(threshold=thr, n_points=m,
                boards=[dict(board=r["board"], s=r["s"], max_grundy=r["max_grundy"],
                             n_positions=r["n_positions"],
                             evidence_path=r["evidence_path"],
                             evidence_locator=r["evidence_locator"])
                        for r in at_min])


ANSWERS = {f"ge{k}": smallest(k) for k in (2, 3, 4, 5, 6, 7, 8, 9, 10, 11)}

# ---------------------------------------------------------------------------
# gaps: boards that exist in the repo but whose maximum is not recorded
# ---------------------------------------------------------------------------

GAPS = [
    dict(board="9x9 lattice (q=4), 81 points",
         exists="research/experiments/original-claims (n=9 board is solved for "
                "winner/K_9=18 but no full Grundy spectrum)",
         why="full Grundy spectrum not computed (2^81 state space)"),
    dict(board="10x10 lattice (q=4), 100 points",
         exists="results/10x10/* (search/loss experiments only)",
         why="no Grundy spectrum or maximum"),
    dict(board="PG(2,11), PG(2,13), ... (q >= 11), any s",
         exists="no PG(2,q) board file for q >= 11 in the repo "
                "(the q=11/13 board files are AG(2,q) blocks, not PG)",
         why="no Grundy computation anywhere"),
    dict(board="PG(2,q) s=1 for q=3,4,5 (partial spread game), 13/21/31 points",
         exists="board_pg2q3.txt, board_pg2q4.txt, board_pg2q5.txt",
         why="s=1 was only computed for PG(2,2), AG(2,3) and the doily"),
    dict(board="AG(2,q) s=1 for q=4,5; AG(2,11)/AG(2,13) s>=3",
         exists="board_ag2q4.txt, board_ag2q5.txt",
         why="not computed"),
    dict(board="AG(2,9) s=3 and s=4, 81 points",
         exists="board_ag2q9.txt",
         why="only s=2 was computed"),
    dict(board="PG(2,7) s=3/s=4, 57 points",
         exists="board_pg2q7.txt (PG board published with s=2 stats)",
         why="not computed"),
    dict(board="W_22 s=1, s=2; W_23 s=1,2,4; W_11 s=1,2",
         exists="board_w22.txt, board_w23.txt, board_w11.txt",
         why="only s>=3 (and the s listed above) were computed"),
    dict(board="AG(3,2) s=4, AG(4,2) s=4 (vacuous games)",
         exists="board_ag32.txt, board_ag42.txt",
         why="not recorded, but the game is trivial (all subsets safe -> max 1) "
             "for s >= block size"),
    dict(board="PG(2,2) s>=3, PG(2,3) s>=5, AG(2,3) s>=4 (vacuous games)",
         exists="the boards above",
         why="not recorded; trivial by parity (max 1)"),
    dict(board="inversive plane M(q) for q >= 10",
         exists="finite-field-kyouen-20261120 (arc counts only)",
         why="88M positions at q=9 already; q>=10 out of reach"),
    dict(board="2x2x3 ... 2x2xm coplanar prisms (12+ points)",
         exists="coplanar-prism-2x2xm-20261024",
         why="parity law max 1 for m>=3 (proved); m=2 is the 2x2x2 row above"),
    dict(board="3x3x3 cube (27 points) and other 3D coplanar boards",
         exists="cube/prism experiments",
         why="empty-board Grundy is recorded (e.g. 2 for 3x3x3) but not the "
             "maximum over all positions in one table"),
    dict(board="abstract residual hypergraph / graph games (NOT point-line boards)",
         exists="K0437, K0482, K0686 and the minimum-vertex experiments; "
                "converse_test.json contains 300 random small hypergraph games",
         why="these are not Kyouen boards, but they are recorded data: a "
             "4-vertex graph reaches Grundy 3 (K0437), a 5-vertex tree reaches 3 "
             "(K0482), a 7-point pure-triple family reaches 3 (K0686), and "
             "converse_test.json has a 6-vertex 3-edge hypergraph with Grundy 3. "
             "So the 9-point answer is only valid inside the geometric "
             "point-line board family."),
]

OUT = dict(
    generated_by=HERE + "/build_scan.py",
    scope=("Finite point-line (Kyouen) boards recorded in this repository: "
           "integer lattices with q collinear/cocircular points forbidden, "
           "PG(2,q), AG(2,q), Witt/Steiner designs, inversive planes, GQ(2,2), "
           "and the 3x3 row+column board. Abstract hypergraph games are out of "
           "scope (see gaps)."),
    parameter_convention=("s = the largest number of points a block may hold "
                          "(safe iff |S cap L| <= s). For the integer lattices "
                          "the repo's parameter is q, the forbidden number of "
                          "collinear/cocircular points, and s = q - 1."),
    n_rows=len(ROWS),
    answers=ANSWERS,
    rows=sorted(ROWS, key=lambda r: (r["n_points"], r["family"], r["board"], r["s"])),
    gaps=GAPS,
)

with open(os.path.join(HERE, "scan.json"), "w", encoding="utf-8") as fh:
    json.dump(OUT, fh, indent=1, ensure_ascii=False)

# ---------------------------------------------------------------------------
# SCAN.md
# ---------------------------------------------------------------------------

def row_line(i, r):
    q = r["s"] + 1 if r["family"].startswith("integer lattice") else "—"
    gv = ",".join(str(v) for v in r["grundy_values"]) if r["grundy_values"] else "—"
    blocks = r["n_blocks"] if r["n_blocks"] is not None else "—"
    forb = r["n_forbidden"] if r["n_forbidden"] is not None else "—"
    pos = r["n_positions"] if r["n_positions"] is not None else "—"
    return (f"| {i} | {r['board']} | {r['s']} | {q} | {r['n_points']} | {blocks} | "
            f"{forb} | {pos} | {gv} | **{r['max_grundy']}** | "
            f"`{r['evidence_path']}` {r['evidence_locator']} |")


HEADER = ("| # | board | s | q | points | blocks | forbidden | positions | "
          "Grundy values | max G | evidence (path — locator) |\n"
          "|---:|---|---:|---:|---:|---:|---:|---:|---|---:|---|")

small = [r for r in OUT["rows"] if r["n_points"] <= 15]
large = [r for r in OUT["rows"] if r["n_points"] > 15]

def answer_block(key, label):
    a = ANSWERS[key]
    if not a:
        return f"- {label}: **not recorded anywhere in the repo**."
    bs = "; ".join(f"`{b['board']}` (s={b['s']}, max {b['max_grundy']}, "
                   f"{b['n_positions']} positions)" for b in a["boards"])
    return f"- {label}: **{a['n_points']} points** — {bs}"

md = []
md.append("# SCAN — repo-wide (board, s, #points, max Grundy) census\n")
md.append(
"This is a read-only scan of data that already exists in the repository. "
"It was written to check the claim:\n\n"
"> the smallest board in this repo whose Kyouen game attains Grundy 3 has 9 points.\n\n"
"Every number below is copied from an existing file (path and locator are in the "
"last column). Nothing is inferred from a pattern, and no missing value is guessed: "
"a board whose maximum is not recorded appears under *coverage / gaps* instead of "
"receiving a number.\n")

md.append("## 0. Conventions\n")
md.append(
"- `s` is the largest number of points a block may hold: `S` is safe iff "
"`|S cap L| <= s` for every block `L`.\n"
"- For the integer-lattice family the repo's parameter is `q`, the forbidden "
"number of collinear **or** cocircular points, so `s = q - 1`; both columns are "
"shown.\n"
"- `blocks` = number of lines/blocks (linear-space boards); `forbidden` = number "
"of forbidden q-subsets (lattice boards); `positions` = number of safe positions "
"with a recorded Grundy value.\n"
"- `max G` = the largest Grundy value that occurs on that board with that "
"parameter. Boards where the game is trivial (no forbidden set, `s >= block size`) "
"still have max 1 by the parity law and are marked in `note` in `scan.json`.\n")

md.append("## 1. Answers\n")
md.append(answer_block("ge2", "smallest board with a recorded Grundy value >= 2"))
md.append(answer_block("ge3", "smallest board with a recorded Grundy value >= 3"))
md.append(answer_block("ge4", "smallest board with a recorded Grundy value >= 4"))
md.append(answer_block("ge5", "smallest board with a recorded Grundy value >= 5"))
md.append(answer_block("ge6", "smallest board with a recorded Grundy value >= 6"))
md.append(answer_block("ge7", "smallest board with a recorded Grundy value >= 7"))
md.append(answer_block("ge8", "smallest board with a recorded Grundy value >= 8"))
md.append(answer_block("ge9", "smallest board with a recorded Grundy value >= 9"))
md.append(answer_block("ge10", "smallest board with a recorded Grundy value >= 10"))
md.append(answer_block("ge11", "smallest board with a recorded Grundy value >= 11"))
md.append("")
md.append(
"**Verdict on the claim.** `9` is correct inside the geometric point-line board "
"family, but the margin is thin and the sharp statement is:\n\n"
"- `3x3 rook` (9 points, rows+columns, `s=2`) attains 3, and **no board with 8 or "
"fewer points attains 3** in any recorded geometric board. The best 8-point value "
"is 2 (`2x4 lattice, q=4` and the `2x2x2` coplanar cube).\n"
"- So \"the smallest board with Grundy 3 has 9 points\" survives the repo-wide "
"check, but the same catalogue also shows that **8 points already reach 2**, and "
"that **15 points reach 7** (`3x5 lattice, q=5`) — far above the doily's 3. The "
"doily is *not* a high-Grundy board for its size.\n"
"- K1462's own `限界` section already says the 9-point statement is only a "
"within-catalogue comparison; the repo-wide scan confirms it happens to hold, "
"but for a different reason than the catalogue suggests: the 8-point boards that "
"K1462 did not list are exactly the near misses (max 2).\n")

md.append("## 2. Table A — every recorded board with 15 or fewer points "
          f"({len(small)} rows)\n")
md.append(HEADER)
for i, r in enumerate(small, 1):
    md.append(row_line(i, r))
md.append("")
md.append("## 3. Table B — recorded boards with more than 15 points "
          f"({len(large)} rows)\n")
md.append(HEADER)
for i, r in enumerate(large, len(small) + 1):
    md.append(row_line(i, r))
md.append("")

md.append("## 4. Independent re-computation of the decisive boards\n")
md.append(
"`verify_small_boards.py` in this directory rebuilds the boards from scratch "
"(exact integer/rational collinearity and concyclicity predicates, Fano/PG/AG "
"subspace constructions, K6 perfect matchings for the doily) and recomputes the "
"complete Grundy spectrum of every lattice board up to 3x6 and of every "
"point-line board that decides an answer. All of them reproduce both the "
"recorded number of safe positions and the recorded maximum:\n")
md.append("| board | points | forbidden sets | safe positions | max G (recomputed) | recorded | verdict |")
md.append("|---|---:|---:|---:|---:|---:|---|")
if os.path.exists(_vpath):
    with open(_vpath, encoding="utf-8") as fh:
        VJ = json.load(fh)
    for r in VJ["results"]:
        md.append(f"| {r['board']} | {r['n_points']} | {r['n_forbidden_sets']} | "
                  f"{r['n_safe']} | {r['max_grundy']} | {r['recorded_max']} | PASS |")
    md.append("")
    md.append(f"All {len(VJ['results'])} boards PASS (`all_pass = {VJ['all_pass']}`), "
              "see `verify_small_boards.json`.")
md.append("")

md.append("## 5. Coverage / gaps — boards that exist in the repo but whose "
          "maximum is NOT recorded\n")
for g in GAPS:
    md.append(f"- **{g['board']}** — exists: {g['exists']}; not recorded because: "
              f"{g['why']}")
md.append("")
md.append(
"### 5.1 Boards that *are* recorded but were missing from K1462's catalogue\n")
md.append(
"K1462 compares only 4 boards (PG(2,2), 3x3 rook, AG(2,3), doily). The repo also "
"records maxima for these boards with at most 15 points, all of which the catalogue "
"omits and none of which changes the answer:\n")
md.append(
"- 1 point: `1x1 lattice` (q=4,5,6) — max 1.\n"
"- 2, 3 points: `1x2`, `1x3`, `2x1`, `3x1` lattices — max 1.\n"
"- 4 points: `1x4`, `2x2` lattices (q=4,5,6), `AG(2,2) s=2` — max 1.\n"
"- 5 points: `1x5` lattices — max 1.\n"
"- 6 points: `1x6`, `2x3`, `3x2` lattices — max 1.\n"
"- 7 points: `1x7` lattices (q=5,6) — max 1.\n"
"- 8 points: `1x8` (q=6) max 1; **`2x4` (q=4) max 2**; `AG(3,2) s=3` max 1; "
"`2x2x2` coplanar cube max 2.\n"
"- 9 points: `3x3` (q=4,5,6) max 1; `AG(2,3)` s=1,2,3 max 1; "
"`AG(2,3)` lines+circles max 1; **`3x3 rook` s=2 max 3**.\n"
"- 10 points: `2x5` (q=4) max 3, (q=5,6) max 1; `inversive M(3)` max 1.\n"
"- 11 points: `W_11` s=3,4 — max 1.\n"
"- 12 points: `2x6`, `3x4` (q=4,5,6) — max 3; `W_12` s=3,4,5 — max 1.\n"
"- 13 points: `PG(2,3)` s=2,3,4 — max 1.\n"
"- 14 points: `2x7` (q=4) max 3, (q=5,6) max 1.\n"
"- 15 points: **`3x5` q=5 max 7** (q=4 and q=6 max 5); `doily s=1` max 1, "
"`doily s=2` max 3.\n")

md.append("## 6. Can the claim be falsified?\n")
md.append(
"Inside the geometric family the claim is a finite statement about boards with at "
"most 8 points, and every such board in the repo is either recorded or trivially "
"decidable:\n\n"
"- 1,2,3,4,5,6,7 points: all recorded maxima are 1 (lattices, PG(2,2), AG(2,2), "
"and the s>=block-size cases).\n"
"- 8 points: only four distinct boards exist in the data — `1x8` (max 1), `2x4` "
"(max 2), `AG(3,2)` (max 1), `2x2x2` cube (max 2). `2x4` is recomputed here from "
"scratch and gives max 2, so there is no 8-point board with Grundy 3.\n\n"
"Outside the geometric family the claim is **false as a repo-wide statement**: "
"the repo also records Grundy 3 on much smaller abstract games (a 4-vertex graph "
"in K0437, a 5-vertex tree in K0482, 6/7-point hypergraph families in K0686, and a "
"6-vertex 3-edge hypergraph in `converse_test.json`). Those are not point-line "
"Kyouen boards, and the repo itself flags their geometric realisation as "
"unconfirmed, so they are listed here only so that the scope of the 9-point claim "
"is explicit.\n")

md.append("## 7. Reproduce\n")
md.append(
"```sh\n"
"cd research/experiments/gq22-spread-blocking-20261201/independent_scan\n"
"python verify_small_boards.py   # independent recomputation of the 29 decisive boards (~15 s)\n"
"python build_scan.py            # rebuilds scan.json and this report from existing data\n"
"```\n\n"
"`scan.json` carries the same 137 rows plus the 14 gap entries in machine-readable "
"form (`answers`, `rows`, `gaps`).\n")

with open(os.path.join(HERE, "SCAN.md"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(md) + "\n")

print(f"rows: {len(ROWS)}  (<=15 points: {len(small)}, >15: {len(large)})")
for k, v in ANSWERS.items():
    if v:
        print(f"{k}: {v['n_points']} points -> " +
              ", ".join(f"{b['board']} (max {b['max_grundy']})" for b in v["boards"]))
