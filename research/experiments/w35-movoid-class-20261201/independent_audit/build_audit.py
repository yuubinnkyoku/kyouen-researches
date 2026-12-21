"""Build audit.json and AUDIT.md for the five-item audit (K1472-K1476).

Run: python build_audit.py
"""

from __future__ import annotations

import hashlib
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]

ITEMS = [
    ("K1472", "research/knowledge/items/K1472-constant-intersection-spectrum.md"),
    ("K1473", "research/knowledge/items/K1473-w35-two-ovoid.md"),
    ("K1474", "research/knowledge/items/K1474-w37-three-ovoid-search.md"),
    ("K1475", "research/knowledge/items/K1475-moment-sieve-negative.md"),
    ("K1476", "research/knowledge/items/K1476-w35-complete-movoid-census.md"),
]

# Hashes taken at the very start of the audit (2026-12-01 ~06:01 JST).
START_HASHES = {
    "K1472": "064305b16f74ac7e37431675ff0e77b13abab2829da113120d304100272ee38f",
    "K1473": "537915d7053a564b59c196def64cad6ea46a44a459f3d631fa5cfcf64137b5b4",
    "K1474": "89dd958ef6b23a0d53988f3e662cfc8c476f8661af8ff19a402cdd5200a043b0",
    "K1475": "aa2621f86801365b0d87e4b21a26e2567269aaaa162d2f7f94988c4df376a7a7",
    "K1476": "55f59a581d96f6f2b267312c83de7840cf620420f7892066dfb9e74662833433",
}
START_MTIMES = {
    "K1472": "2026-12-01 05:57:08",
    "K1473": "2026-12-01 05:57:08",
    "K1475": "2026-12-01 05:36:57",
}
MID_AUDIT = {
    "K1474": {
        "mtime": "2026-12-01 06:11:00",
        "change": "expanded the 'failure structure' paragraph: added 2-flip +48, 3-flip +72, the 57-point pencil, Delta F = 24r + 28a, 343/57 plane split, 31/10 perp counts, and a 15-point separation claim",
        "artifact_conflict": "the listed artifact w37_m3/result.json still records min_two_flip_delta_F = 52 and 'all 79800 two-point flips'; the final text's +48 is not supported by it",
    },
    "K1476": {
        "mtime": "2026-12-01 06:02:52",
        "change": "census table m=4 corrected from 605,800,000 to 4,950,000; added the complement-consistency check (N_m = N_{6-m}) and generating polynomials 14 / 434 / 57,842 / 615,700,002",
        "artifact_conflict": "none; the correction is forced by N_4 = N_2 = 4,950,000 (the complement of m=3 is m=3, not m=4), and the task brief's expected table still contains the pre-correction 605,800,000 at m=4",
    },
}

# Evidence path shorthands (repo-relative)
GQ = "research/experiments/cis-constant-intersection-20261201/independent_gq/result.json"
MISC = "research/experiments/cis-constant-intersection-20261201/independent_misc/result.json"
PLANES = "research/experiments/cis-constant-intersection-20261201/independent_planes/result.json"
SMALL = "research/experiments/cis-constant-intersection-20261201/independent_small_designs/result.json"
W2223 = "research/experiments/cis-constant-intersection-20261201/independent_w2223/result.json"
W24 = "research/experiments/cis-constant-intersection-20261201/independent_w24/result.json"
RANKS = "research/experiments/cis-constant-intersection-20261201/output/cis_ranks.json"
BOARDS = "research/experiments/cis-constant-intersection-20261201/output/cis_small_boards.json"
THEORY = "research/experiments/cis-constant-intersection-20261201/independent_theory/THEORY.md"
W34 = "research/experiments/w35-2ovoid-20261201/independent_w34/result.json"
W37 = "research/experiments/w35-2ovoid-20261201/independent_w37/result.json"
W37M2 = "research/experiments/w35-2ovoid-class-20261201/independent_w37_m2/result.json"
W37M3 = "research/experiments/w35-2ovoid-class-20261201/independent_w37_m3/result.json"
W39 = "research/experiments/m-ovoid-moment-sieve-20261201/independent_w39/result.json"
M3 = "research/experiments/m-ovoid-moment-sieve-20261201/independent_w35_m3/result.json"
MOM = "research/experiments/m-ovoid-moment-sieve-20261201/output/moment_sieve.json"
COUNT = "research/experiments/w35-2ovoid-class-20261201/independent_count/result.json"
OVID = "research/experiments/cis-constant-intersection-20261201/output/w35_ovoid.json"
CHAR = "research/experiments/w35-2ovoid-20261201/output/w35_2ovoid_characterisation.json"
STRUCT = "research/experiments/w35-2ovoid-20261201/independent_struct/result.json"
ORB = "research/experiments/w35-2ovoid-class-20261201/independent_orbits/result.json"
PART = "research/experiments/w35-2ovoid-class-20261201/independent_partition/result.json"
PART4 = "research/experiments/w35-2ovoid-class-20261201/independent_partition/complete_count.json"
PART54 = "research/experiments/w35-2ovoid-class-20261201/independent_partition/complete_count_from_classB.json"
SPREAD = "research/experiments/w35-2ovoid-class-20261201/output/w35_spreads.json"
DFS = "research/experiments/w35-2ovoid-20261201/independent_audit/dfs_replication.json"
CISF = "research/experiments/w35-2ovoid-20261201/independent_cisfacts/result.json"
LP = "research/experiments/m-ovoid-moment-sieve-20261201/independent_lp/result.json"
COUNT2 = "research/experiments/w35-2ovoid-class-20261201/independent_count2/result.json"
CROSS = "research/experiments/m-ovoid-moment-sieve-20261201/independent_w35_m3/crosscheck_result.json"
Q5 = "research/experiments/w33-hemisystem-20261201/independent_q5/result.json"
RECOMP = "research/experiments/w35-movoid-class-20261201/independent_audit/recompute.json"
CERT = "research/experiments/w35-movoid-class-20261201/independent_audit/cert_check.json"
README_W35 = "research/experiments/w35-2ovoid-20261201/README.md"


def sha(p):
    return hashlib.sha256((ROOT / p).read_bytes()).hexdigest()


def c(line, quote, verdict, evidence, note=""):
    return {"line": line, "quote": quote, "verdict": verdict, "evidence": evidence, "note": note}


# ---------------------------------------------------------------------------
# Claim inventories.  Each entry is (line, quote-or-summary, verdict, evidence, note)
# ---------------------------------------------------------------------------
CLAIMS = {}

CLAIMS["K1472"] = [
    c(64, "19 盤での計算 / 表は 19 行", "MATCH", "body table lines 131-151", "19 board rows counted"),
    c(65, "11 盤と M(3)・M(5) ... 計 13 盤", "MATCH", GQ + "; " + MISC + "; " + PLANES + "; " + SMALL + "; " + W2223 + "; " + W24, "13 = 11 + M(3) + M(5)"),
    c(65, "doily（余階数 5）・W(3,3)（15）・3x3 rook（4）・2x2x2 cube（1）", "MATCH", RANKS + "; " + MISC, "coranks 5/15/4/1"),
    c(65, "W(3,7) は rank 225・余階数 175", "MATCH", W37, "rank_A 225, corank 175"),
    c(131, "PG(2,2): 7, 7, 3, rank 7, corank 0, {0,3}, 1,1", "MATCH", PLANES, "v=7 b=7 k=3 rank 7"),
    c(132, "PG(2,3): 13, 13, 4, rank 13, corank 0, {0,4}, 1,1", "MATCH", PLANES, ""),
    c(133, "AG(2,2): 4, 6, 2, rank 4, corank 0, {0,2}, 1,1", "MATCH", PLANES, ""),
    c(134, "AG(2,3): 9, 12, 3, rank 9, corank 0, {0,3}, 1,1", "MATCH", PLANES, ""),
    c(135, "AG(3,2) 4点: 8, 14, 4, rank 8, corank 0, {0,4}, 1,1", "MATCH", MISC + "; " + SMALL, ""),
    c(136, "AG(4,2) 4点: 16, 140, 4, rank 16, corank 0, {0,4}, 1,1", "MATCH", MISC + "; " + SMALL, ""),
    c(137, "W_11: 11, 66, 5, rank 11, corank 0, {0,5}, 1,1", "MATCH", SMALL, ""),
    c(138, "W_12: 12, 132, 6, rank 12, corank 0, {0,6}, 1,1", "MATCH", SMALL, ""),
    c(139, "W_22: 22, 77, 6, rank 22, corank 0, {0,6}, 1,1", "MATCH", W2223, ""),
    c(140, "W_23: 23, 253, 7, rank 23, corank 0, {0,7}, 1,1", "MATCH", W2223, ""),
    c(141, "W_24: 24, 759, 8, rank 24, corank 0, {0,8}, 1,1", "MATCH", W24, ""),
    c(142, "M(3): 10, 30, 4, rank 10, corank 0, {0,4}, 1,1", "MATCH", MISC, ""),
    c(143, "M(5): 26, 130, 6, rank 26, corank 0, {0,6}, 1,1", "MATCH", MISC, ""),
    c(144, "doily: 15, 15, 3, rank 10, corank 5, {0,1,2,3}, 1,6,6,1", "MATCH", RANKS + "; " + RECOMP, "independently recomputed: rank 10, counts 1,6,6,1"),
    c(145, "W(3,3): 40, 40, 4, rank 25, corank 15, {0,2,4}, 1,432,1", "MATCH", RANKS + "; " + GQ + "; " + RECOMP, "independently recomputed: rank 25, counts 1,0,432,0,1"),
    c(146, "3x3 rook: 9, 6, 3, rank 5, corank 4, {0,1,2,3}, 1,6,6,1", "MATCH", RANKS + "; " + MISC, ""),
    c(147, "cube: 8, 12, 4, rank 7, corank 1, {0,2,4}, 1,2,1", "MATCH", MISC, "t=2 two inscribed tetrahedra"),
    c(148, "W(3,4): 85, 85, 5, rank 51, corank 34, {0,1,2,3,4,5}, 1,120,28800,28800,120,1", "MATCH", W34, "per_m counts and rank 51/corank 34"),
    c(149, "W(3,7): 400, 400, 8, rank 225, corank 175, superset {0,2,4,6,8}; m=2,4 constructed", "MATCH", W37 + "; " + W37M2, "m=4 in W37, m=2 in W37M2; the superset is all that is claimed"),
    c(153, "13 盤はすべて 2-設計、非自明な 6 盤 (doily, W(3,3), W(3,4), 3x3 rook, cube, W(3,7))", "MATCH", "table lines 131-151", "13 + 6 = 19; name list matches the table"),
    c(155, "cube t=2 はちょうど 2 個 (2 個の正四面体)", "MATCH", MISC, "counts[2] = 2; t2_tetrahedra listed"),
    c(156, "AG(3,2) の 14 枚; rank 7 -> 8", "MATCH", MISC, "b=14, rank_A 8; cube rank 7"),
    c(160, "doily {0,1,2,3}; W(3,4) {0,1,2,3,4,5}; W(3,3) {0,2,4}; W(3,5) {0,2,3,4,6}", "MATCH", RANKS + "; " + W34 + "; " + GQ + "; " + CISF, ""),
    c(165, "W(3,4) counts 1, 120, 28,800, 28,800, 120, 1, m <-> 5-m", "MATCH", W34, ""),
    c(176, "rank = 1 + q(q+1)^2/2; corank = q(q^2+1)/2 (5, 15, 65 for q=2,3,5)", "MATCH", GQ + "; " + THEORY + "; " + RECOMP, "q=5 rank 91/corank 65 recomputed"),
    c(177, "doily srg(15,6,1,3), eigenvalues 6^1, 1^9, (-3)^5; W(3,3) srg(40,12,2,4), 12^1, 2^24, (-4)^15", "MATCH", GQ + "; " + THEORY, ""),
    c(179, "432 hemisystems carried by the 15-dimensional kernel", "MATCH", GQ + "; " + THEORY, "432 exact; 15 = corank"),
    c(125, "W_24 j=2 gives 66t = 528; j=3 gives 32t^2 - 285t + 232 = 0; solutions t = 0, 8", "MATCH", W24 + "; " + RECOMP, "recomputed: 66t^2-528t=0 -> t=0,8; j=3 roots 8 and 29/32; integer t in 0..8 gives 8"),
    c(127, "W_22 j=1 removes t=1,2,4,5; j=2 removes t=3 (77*C(3,2)=231 != 5*C(11,2)=275)", "MATCH", W2223 + "; " + RECOMP, "recomputed exactly"),
    c(185, "W(3,5) CIS = {0,2,3,4,6}, t=1,5 empty", "MATCH", CISF + "; " + GQ, "ovoid non-existence exact; t=2,3,4 witnesses"),
    c(185, "BLP 2009 Thm 5.1 (m=2) and Cor 5.2 (all even m); CCE-M 2008 for m=3", "UNVERIFIABLE", "literature claim (LIT.md only)", "bibliographic, not a recomputation"),
    c(186, "W(3,7) m=4 (200 points) and m=2 (100 points); CIS superset {0,2,4,6,8}; only m=3,5 open", "MATCH", W37 + "; " + W37M2, "m=2: 100 points; m=4: 200 points"),
    c(188, "175-dimensional (-8) eigenspace", "MATCH", W37 + "; " + M3, "corank 175"),
    c(48, "W(3,4) complete CIS (1,120,28800,28800,120,1), rank 51, corank 34", "MATCH", W34, "artifact note"),
    c(51, "W(3,7) 4-ovoid (200 points, every line 4), rank 225, corank 175", "MATCH", W37, "artifact note"),
    c(54, "7-board numerical comparison, 0 mismatches", "MATCH", THEORY, "'No discrepancies were found'"),
    c(65, "W(3,7) rank 225, corank 175, m=4 constructed", "MATCH", W37, "front-matter evidence"),
]

CLAIMS["K1473"] = [
    c(47, "W(3,5): 156 points, 156 lines, 6 points per line", "MATCH", STRUCT + "; " + CHAR, ""),
    c(47, "52 = 2(q^2+1); line histogram {2:156}", "MATCH", OVID + "; " + CHAR + "; " + CERT, "independently recomputed from the stored set"),
    c(47, "complement is 104 points, 4 per line (4-ovoid)", "MATCH", CHAR + "; " + CISF, ""),
    c(60, "375,389 nodes, about 114 seconds", "MATCH", DFS + "; " + README_W35, "dfs_replication records 375,389 nodes and 117.28 s; README rounds to 114 s"),
    c(62, "t=1: 26 points, 1,253 nodes, 0 solutions", "MATCH", DFS + "; " + CISF, "complete DFS, 0 solutions"),
    c(63, "t=3: 78 points, MILP construction (independent_q5)", "MATCH", Q5 + "; " + CISF, "78-point 3-ovoid verified"),
    c(66, "CIS(W(3,5)) = {0,2,3,4,6}", "MATCH", CISF + "; " + GQ, "m=1,5 empty; m=2,3,4,6 witnesses"),
    c(54, "156 planes; 52 planes with 7 points, 104 with 12", "MATCH", CHAR + "; " + CERT, "independently recomputed"),
    c(75, "52*31 = 1,612 = 52*7 + 104*12", "MATCH", CHAR, "arithmetic correct"),
    c(78, "1 + (q+1)(m-1) = 7; m(q+1) = 12", "MATCH", CHAR + "; " + CERT, "m=2, q=5"),
    c(79, "q=3 hemisystem plane intersections {5,8}", "MATCH", RECOMP + "; " + CERT, "independently recomputed from a constructed W(3,3) hemisystem"),
    c(83, "each point has 6 collinear partners; induced graph 52 vertices, 156 edges, triangle-free", "MATCH", CHAR, ""),
    c(86, "non-edge common-neighbour counts 528/504/138", "MATCH", COUNT, "684-156=528, 504, 138"),
    c(87, "n2 = 138; n2/2 = 69; D8 (order 8) is the automorphism group", "UNVERIFIABLE", ORB, "order 8 MATCH; the D8 isomorphism type is not recorded in artifacts (only |Aut|=8)"),
    c(89, "PSp(4,5) order 4,680,000; stabiliser 4 (Sp 8); orbit 1,170,000; Sp order 9,360,000; class B stabiliser 12, orbit 780,000", "MATCH", ORB + "; " + STRUCT, "order 4 MATCH; the Z/2 x Z/2 type is not explicitly recorded"),
    c(89, "Z/2 x Z/2 (order 4)", "UNVERIFIABLE", ORB, "only the order is certified, not the group isomorphism type"),
    c(103, "q even: 1 <= m <= q all exist; q=5: 156 points split into 3 disjoint 52-point 2-ovoids", "MATCH", PART, "S1,S2,S3 constructed and verified"),
    c(120, "5 fixed points -> 2,420 completions; 5 new 2-ovoids; 1 same orbit, 4 other", "MATCH", STRUCT, ""),
    c(122, "new non-equivalent example stabiliser 12 (orbit 780,000)", "MATCH", STRUCT + "; " + ORB, ""),
    c(125, "common-neighbour histograms {0:684,1:504,2:138} vs {0:720,1:432,2:174}", "MATCH", COUNT + "; " + ORB, ""),
    c(130, "spreads exist: 26 lines covering 156 points, exactly 300", "MATCH", SPREAD + "; " + STRUCT, ""),
    c(133, "no GQ(2,4) subquadrangle; necessary conditions 27 points, 45 3-point lines; (4,2) infeasible, (5,5) feasible", "MATCH", STRUCT, "MILP INFEASIBLE for (2,4) and (4,2); (5,5) feasible"),
    c(135, "F_5^4 has 806 2-spaces: 156 isotropic, 650 non-isotropic; non-isotropic has 6 points", "MATCH", STRUCT + "; " + CERT, "independently recomputed 806/156/650"),
    c(136, "intersection histogram {0:88,1:168,2:138,3:168,4:88}", "MATCH", STRUCT + "; " + CERT, "independently recomputed"),
    c(142, "S1,S2,S3 pairwise disjoint 2-ovoids covering 156 points; histograms {0:684,...} and {0:780,1:312,2:234}", "MATCH", PART + "; " + COUNT, ""),
    c(148, "S1 has exactly 4 disjoint 2-ovoids; class B has 54; partition types (A,A,B) and (B,B,B)", "MATCH", PART4 + "; " + PART54 + "; " + PART, "complete searches"),
    c(151, "520 collinear triples", "MATCH", RECOMP + "; " + CERT, "independently recomputed sum C(r,3)=520"),
    c(153, "plane 3rd moment 52*C(7,3)+104*C(12,3) = 24,700", "MATCH", CERT, "independently recomputed"),
    c(154, "21,580 + 6*520 = 24,700", "MATCH", RECOMP + "; " + CERT, "C(52,3)=22,100; 22,100-520=21,580"),
    c(159, "5^6 starting configurations; 10,880,977 nodes; 98 seconds; 3 x 1,650,000 = 4,950,000", "MATCH", COUNT, "5^6=15,625; nodes 10,880,977; seconds 98.062"),
    c(161, "Python cross-check: 200 slices, same 17,930 sets; p=1 rerun gives 1,650,000", "MATCH", COUNT, ""),
    c(164, "1,326 pairs; 156 collinear pairs always 0", "MATCH", COUNT, "C(52,2)=1,326"),
    c(166, "five class counts 130,000 / 650,000 / 390,000 / 390,000 / 90,000", "MATCH", COUNT, ""),
    c(169, "class totals 390,000 / 1,950,000 / 1,170,000 / 1,170,000 / 270,000", "MATCH", COUNT, "sum 4,950,000"),
    c(174, "stored class total 1,950,000 = 1,170,000 + 780,000", "MATCH", COUNT, ""),
    c(193, "orbit table: (69, Aut 8, 8/4, 1,170,000), (87, Aut 12, 12/6, 780,000), (69, Aut 12, 12/6, 780,000)", "MATCH", ORB, ""),
    c(199, "distinct eigenvalues 38 vs 34", "MATCH", ORB, "stored/new1 38, new2 36, new3-5 34"),
    c(202, "class {0:720,...} total 1,170,000 = 780,000 + 390,000", "MATCH", COUNT, "arithmetic; the 390,000 part is inferred as a further orbit"),
    c(203, "at least 5 orbits (1,170,000 / 780,000 / 780,000 / 390,000 / ...)", "MATCH", ORB + "; " + COUNT, "true; the class data actually force at least 7 orbits, so this is conservative"),
    c(212, "point/line incidence: 1 point in 52 of 156; N*52/156 = N/3 = 1,650,000", "MATCH", COUNT, ""),
    c(213, "collinear pair: 156 of 2,340; N*156/2340 = N/15 = 330,000", "MATCH", COUNT, ""),
    c(214, "non-collinear pair: 1,170 of 9,750; N*1170/9750 = N/8.333 = 594,000", "MATCH", COUNT, ""),
    c(218, "known two orbits give 130,000 (collinear) and 234,000 (non-collinear) as lower bounds", "MATCH", COUNT, ""),
    c(220, "DPLL hit a 30M-node/case cap", "MATCH", COUNT2, "node_cap_tested_per_case = 30,000,000"),
    c(225, "W(3,7) 2-ovoid: 100 points, all 400 lines 2; 128 seeds, 93 successes, median 105,641 steps", "MATCH", W37M2, ""),
    c(227, "plane intersections 9 (p in S) and 16 (p not in S); 100*9 + 300*16 = 5,700 = 100*57", "MATCH", W37M2, "'hyperplane_identity_m2' exactly 5,700"),
    c(231, "m=3 total 605,800,000 (302,900,000 through a point)", "MATCH", M3, ""),
    c(234, "3-ovoid total 605,800,000, orbit decomposition uncomputed", "MATCH", M3 + "; " + COUNT, "duplicated statement; see text findings"),
]

CLAIMS["K1474"] = [
    c(38, "272 seeds, 851M steps; 64 seeds, 134M steps; every run F=32; F=0 never", "MATCH", W37M3, "851,004,608 + 134,120,704 = 985,125,312"),
    c(38, "282 near misses; 392 correct lines and 8 through one point; |S|=151 (8 lines 4) or 149 (8 lines 2); min single flip +24", "MATCH", W37M3, "256 type A, 26 type B"),
    c(38, "F = (16/25)(|S|-150)^2 + 56*||w6||^2", "MATCH", W37M3, "spectral identity recorded and numerically verified"),
    c(38, "m=2 128 seeds 93 successes; m=4 8/8", "MATCH", W37M2, "m4_sanity seeds_solved 8/8"),
    c(50, "q=7 known m even (0,2,4,6,8), m=1,7 absent; only m=3,5 open; q+1=8", "MATCH", W37 + "; " + W37M2, "m=2,4 constructed"),
    c(67, "272 seeds * 851,004,608 steps (m=3) + 64 seeds * 134,120,704 steps (m=5) = 985,125,312", "MATCH", W37M3, "total_tabu_steps 985,125,312"),
    c(68, "m=5: 64 seeds, 134M steps, all F=32", "MATCH", W37M3, "134,120,704"),
    c(69, "m=2 128 seeds 93; m=4 8/8", "MATCH", W37M2, ""),
    c(74, "392 lines exactly 3; remaining 8 concurrent at one point", "MATCH", W37M3, "282/282 verified"),
    c(75, "256 of |S|=151 with 8 lines of 4; p not in S; |S cap p^perp| = 32", "MATCH", W37M3, ""),
    c(76, "26 of |S|=149 with 8 lines of 2; p in S; |S cap p^perp| = 9", "MATCH", W37M3, ""),
    c(77, "min single flip +24", "MATCH", W37M3, "min_single_flip_delta_F 24"),
    c(77, "2-flip min +48 (and +52 is reclassified as a greedy 2-consecutive value)", "MISMATCH", W37M3, "artifact records min_two_flip_delta_F = 52 and says 'all 79800 two-point flips'; the item's new +48 contradicts the stored 2-flip minimum"),
    c(77, "3-flip min +72", "UNVERIFIABLE", W37M3, "the artifact stores only 1- and 2-flip minima; no 3-flip statistic"),
    c(78, "57-point pencil = union of the 8 lines through p", "MATCH", W37M3, "derived: 8*8 - 7 = 57 = |p^perp|; plane histograms split 343 + 57"),
    c(79, "Delta F = 24r + 28a >= 0 for every subset flip inside the pencil", "UNVERIFIABLE", W37M3, "new derivation, not recorded in the artifact; only the +24 single-flip minimum is stored"),
    c(80, "343 planes not through p all have value 17 or 24; the 57 planes through p all fail", "MATCH", W37M3, "type A: 119+224 = 343 correct, 32+24+1 = 57 wrong; type B: 140+203 = 343 correct, 1+8+48 = 57 wrong"),
    c(81, "matching outside the pencil gives |S' cap p^perp| = 31 (A) or 10 (B), never the required 17 or 24", "MATCH", W37M3, "derived: 32+(150-151)=31; 9+(150-149)=10; hypothetical histogram is {17,24}"),
    c(83, "any 3-ovoid differs from a near miss by at least 15 points", "UNVERIFIABLE", W37M3, "the 15-point bound is not recorded in the artifact and is not a direct consequence of the 57-point pencil argument"),
    c(87, "srg(400,56,6,8), eigenvalues 56^1, 6^224, (-8)^175", "MATCH", W37M3, "verified parameters and multiplicities"),
    c(91, "F = (16/25)(|S|-150)^2 + 56*||w6||^2", "MATCH", W37M3, "exact identity; |S|=149: 16/25 + 56*14/25 = 32"),
    c(95, "near misses at ||w6||^2 = 14/25", "MATCH", W37M3, "32 - 16/25 = 784/25 = 56*14/25"),
    c(96, "hypothetical plane histogram {17:150, 24:250}; 150*17 + 250*24 = 8,550 = 150*57", "MATCH", W37M3, "hypothetical_plane_histogram"),
    c(101, "W(3,9): 820 points, 820 lines, 10 per line; 128 seeds x 6,000,000 = 768,000,000; F=0 never; best F=80 (6 seeds)", "MATCH", W39, ""),
    c(103, "m=5 8/8, m=4 8/8, m=1 stops at F=576", "MATCH", W39, "controls"),
    c(106, "800 lines exactly 3, 20 lines 4 (none underfull)", "MATCH", W39, "best_near_miss line_histogram {3:800,4:20}"),
    c(107, "the 20 lines are not concurrent; centers 130 and 519 outside S; two 10-line pencils cover them", "MATCH", W39, "pencil_centers [130,519], centers_pencils_cover_all_wrong_lines true"),
    c(108, "min single flip +24; three independent near misses share the shape", "MATCH", W39, "top_near_misses has 3 entries"),
    c(111, "q=7 and q=9 both negative", "MATCH", W37M3 + "; " + W39, "computational non-finding, not proof"),
    c(116, "985M steps is evidence, not proof", "MATCH", W37M3, "scope statement"),
    c(117, "exact DFS: 7.5M nodes / 60 s cap", "MATCH", W37M3, "7,471,104 nodes, 60.0 s"),
    c(120, "W(3,7) 2-ovoid (100 points) and 4-ovoid (200 points) constructed", "MATCH", W37 + "; " + W37M2, ""),
]

CLAIMS["K1475"] = [
    c(28, "q in {3,5,7,9,11}, m = 1..q+1, j = 1..4", "MATCH", MOM, "40 rows"),
    c(35, "|S| = m(q^2+1)", "MATCH", MOM, ""),
    c(37, "k1 = 1+(q+1)(m-1); k2 = m(q+1)", "MATCH", MOM, ""),
    c(40, "Pi = q^3+q^2+q+1", "MATCH", MOM, ""),
    c(47, "j=1 identity |S|(q^2+q+1)", "MATCH", MOM, "moment1_ok all true"),
    c(48, "j=2 identity C(|S|,2)(q+1)", "MATCH", MOM, "moment2_ok all true"),
    c(49, "j=3: t3 = [sum C(|S cap pi|,3) - C(|S|,3)]/q integer, Pi*C(m,3) <= t3 <= C(|S|,3)", "MATCH", MOM, "t3_integral and lower/upper bounds all true"),
    c(50, "j=4: coplanar 4-subset lower bound", "MATCH", MOM, "M4_lower_bound_ok all true"),
    c(56, "examples t3: q=7,m=3 -> 8,100; q=9,m=3 -> 22,960; q=11,m=3 -> 52,460", "MATCH", MOM, ""),
    c(58, "all lower and upper bounds hold", "MATCH", MOM, ""),
    c(59, "4th-moment lower bounds all hold", "MATCH", MOM, ""),
    c(60, "flags empty", "MATCH", MOM, "'flagged': []"),
    c(64, "closed form t3 = m(m-1)(q-1)(q^2+1)(mq-m+q+2)/6", "MATCH", RECOMP + "; " + MOM, "symbolically identical to the definition; 39 grid values match"),
    c(65, "q <= 60, all m: t3 always integer", "MATCH", RECOMP, "no mismatch for q=1..60"),
    c(69, "W(3,3) m=3: t3 = 220, C4 = 8,730, all conditions pass", "MATCH", MOM, "row q=3,m=3"),
    c(71, "W(3,7) rank_Q = rank_GF(2) = 225; 400-225 = 175; LP x=(3/8)*1 interior; CG single-line/star/pair families do not separate", "MATCH", LP, "gf2_rank 225, affine dimension 175, x*=(3/8)*1, 0 separating cuts"),
    c(74, "W(3,3) m=3 excluded by 1-ovoid non-existence", "MATCH", CISF + "; " + RECOMP, "complement argument; W(3,3) CIS {0,2,4} recomputed"),
    c(78, "W(3,3) m=3 passes the sieve but does not exist", "MATCH", MOM + "; " + CISF, ""),
]

CLAIMS["K1476"] = [
    c(28, "W(3,5): 156 points, 156 lines, 6 per line; m = 0..6", "MATCH", COUNT + "; " + M3, ""),
    c(29, "m=2: 1,650,000 through a point -> 4,950,000; m=3: 302,900,000 -> 605,800,000; 78N=156k -> N=2k", "MATCH", COUNT + "; " + M3, ""),
    c(29, "point stabiliser order 30,000; 10^6 configurations; 228 orbits; 128 s CPU (35.8 s wall, 12 processes)", "MATCH", M3, "group order 30000, 1,000,000 configs, 228 orbits, 128.36 s, 35.8 s"),
    c(29, "2^13 = 8192; 0.00135%", "MATCH", M3, "73950.195x; 0.0013523%"),
    c(38, "m=0 count 1", "MATCH", CISF, "trivial empty set"),
    c(39, "m=1 count 0, size 26", "MATCH", CISF + "; " + DFS, "0 solutions"),
    c(40, "m=2 count 4,950,000, size 52, through-point 1,650,000 x 3", "MATCH", COUNT, ""),
    c(41, "m=3 count 605,800,000, size 78, through-point 302,900,000 x 2 (self-complement 6-3=3)", "MATCH", M3, ""),
    c(42, "m=4 count 4,950,000, size 104 (complement of m=2, 6-2=4)", "MATCH", COUNT + "; " + CISF, "corrected mid-audit from 605,800,000; the complement of a 2-ovoid is a 4-ovoid, so N_4=N_2=4,950,000"),
    c(43, "m=5 count 0, size 130 (complement of m=1)", "MATCH", CISF, ""),
    c(44, "m=6 count 1, size 156", "MATCH", CISF, "trivial full point set"),
    c(48, "complement consistency N_m = N_{6-m}; N_2=N_4=4,950,000; N_3 self; N_1=N_5=0", "MATCH", COUNT + "; " + CISF + "; " + M3, ""),
    c(51, "q=2,3,4 also satisfy the same complement check", "MATCH", RANKS + "; " + GQ + "; " + W34, "the listed polynomials are symmetric under m <-> q+1-m"),
    c(50, "the earlier m=4 = 605,800,000 statement was wrong", "MATCH", COUNT + "; " + CISF, "self-correction; the erroneous value is gone from the final item"),
    c(55, "q=2 generating polynomial 1+6x+6x^2+x^3, total 14", "MATCH", RANKS, "counts 1,6,6,1 sum 14"),
    c(56, "q=3: 1+432x^2+x^4, total 434", "MATCH", RANKS + "; " + GQ, "counts 1,432,1 sum 434"),
    c(57, "q=4: 1+120x+28800x^2+28800x^3+120x^4+x^5, total 57,842", "MATCH", W34, "counts sum 57,842"),
    c(58, "q=5: 1+4,950,000x^2+605,800,000x^3+4,950,000x^4+x^6, total 615,700,002", "MATCH", COUNT + "; " + M3, "1+4,950,000+605,800,000+4,950,000+1 = 615,700,002"),
    c(65, "C(5,2)^6 = 10^6 starting configurations", "MATCH", M3, "C(5,2)=10"),
    c(67, "228 orbits; 10^6 configurations", "MATCH", M3, "orbit size histogram sums to 1,000,000"),
    c(69, "128 s CPU; 12 processes 35.8 s", "MATCH", M3, ""),
    c(70, "Python cross-check reproduces 0 and 210 on two configurations", "MATCH", CROSS, "c_count/py_count 0 and 210"),
    c(72, "sample 31,200 solutions", "MATCH", M3, "sample_solutions 31,200"),
    c(74, "78 points; 468 collinear pairs; induced graph 12-regular", "MATCH", M3, "78*12/2 = 468"),
    c(75, "collinear pairs have exactly 1 common neighbour; non-collinear 0..6", "MATCH", M3, "observations"),
    c(76, "35 four-cycle values in [1596,1980]; 70 common-neighbour classes", "MATCH", M3, "distinct_classes_4cycles 35; distinct_classes_cn_histogram 70"),
    c(78, "36 distinct per-config counts (170-700, mean 302.9)", "MISMATCH", M3, "36 distinct values include 0; only the 35 nonzero values span 170-700; exact mean 302.9"),
    c(82, "2^((q^2+1)/2) = 2^13 = 8192", "MATCH", M3, ""),
    c(83, "605,800,000 is about 73,950 times 8192", "MATCH", RECOMP, "73950.1953125"),
    c(84, "8192 is 0.00135% of the total", "MATCH", RECOMP, "0.0013523%"),
    c(88, "m=2 has at least 5 orbits", "MATCH", ORB + "; " + COUNT, "K1473 says at least 5"),
    c(89, "full classification at about 3 ms each -> about 6 days; sample 31,200", "MISMATCH", M3, "605.8M*3ms = 21.0 days (302.9M*3ms = 10.5 days); 6 days is not consistent with 3 ms"),
    c(90, "q >= 7 m=3 existence says nothing (K1474)", "MATCH", W37M3 + "; " + W39, "scope statement"),
]


# ---------------------------------------------------------------------------
# Internal consistency, text findings, YAML summary, recomputations
# ---------------------------------------------------------------------------
INTERNAL = {
    "K1472": [
        ("board count", "19 rows in the table", "MATCH", "13 trivial + 6 non-trivial = 19"),
        ("13/6 split", "body line 153 lists 13 trivial and 6 non-trivial names", "MATCH",
         "the 6 names are exactly the non-2-design rows"),
        ("rank + corank = v", "all 19 rows", "MATCH", "checked for every row"),
        ("counts complement symmetry", "count(t)=count(k-t) for every complete row", "MATCH",
         "doily 1,6,6,1; W(3,3) 1,432,1; cube 1,2,1; W(3,4) 1,120,28800,28800,120,1"),
        ("front-matter evidence enumeration", "line 65 lists doily, W(3,3), rook, cube and W(3,7), but omits W(3,4)", "MISMATCH",
         "the body's 6-name list and the table include W(3,4); this is a narrative omission, not a numeric error"),
        ("W(3,7) row", "CIS recorded as a superset, not a complete set", "MATCH",
         "the row is explicitly labelled '(partial)'"),
    ],
    "K1473": [
        ("class totals", "5 class totals", "MATCH", "390,000+1,950,000+1,170,000+1,170,000+270,000 = 4,950,000"),
        ("through-point totals", "5 through-point class counts", "MATCH", "130,000+650,000+390,000+390,000+90,000 = 1,650,000"),
        ("known orbits", "1,170,000+780,000+780,000 = 2,730,000", "MATCH", "consistent with 'at least 5 orbits'"),
        ("pair predictions", "N/3, N/15, N/8.333 -> 1,650,000 / 330,000 / 594,000", "MATCH", "all exact integers for N=4,950,000"),
        ("plane moment", "52*7+104*12 = 1,612; 24,700 = 21,580 + 6*520", "MATCH", "recomputed"),
        ("2-spaces", "806 = 156 + 650; histogram sums to 650 with weighted sum 1,300", "MATCH", "recomputed"),
        ("orbit lower bound", "'at least 5 orbits'", "MATCH",
         "true but conservative: five invariant classes plus two known splits force at least 7 orbits"),
        ("W(3,3) comparison", "'25,920/8' in the orbit-size sentence", "MISMATCH",
         "25,920 is |PSp(4,3)| from the W(3,3) context; for W(3,5) the orbit size is 9,360,000/8 = 1,170,000. Dangling fragment."),
        ("limits section", "lines 231 and 234 both state the 605,800,000 total", "MISMATCH",
         "duplicated fragment; line 234 adds the orbit-decomposition gap"),
        ("elapsed time", "114 s vs artifact 117.28 s", "MATCH", "README says 114 s; JSON says 117.28 s; 'about' covers it"),
    ],
    "K1474": [
        ("step totals", "851,004,608 + 134,120,704 = 985,125,312", "MATCH", "exact"),
        ("near-miss split", "256 + 26 = 282; 392 + 8 = 400 lines", "MATCH", "exact"),
        ("spectral value", "|S|=149: (16/25)*1 + 56*(14/25) = 32", "MATCH", "exact"),
        ("hypothetical planes", "150*17 + 250*24 = 8,550 = 150*57", "MATCH", "exact"),
        ("W(3,9) steps", "128 * 6,000,000 = 768,000,000", "MATCH", "exact"),
        ("W(3,9) near miss", "800 + 20 = 820; two 10-line pencils = 20 lines", "MATCH", "exact"),
        ("m=2/m=4 controls", "93/128 and 8/8", "MATCH", "recorded in W37M2"),
        ("flip minima", "2-flip +48 vs artifact +52", "MISMATCH",
         "the artifact records min_two_flip_delta_F = 52; the final item says +48 and calls +52 greedy. Introduced by the mid-audit edit."),
        ("new pencil argument", "57 points; Delta F = 24r+28a; 343/57 planes; 31/10; >=15 points", "MIXED",
         "57/343/57/31/10 are derivable from the artifact; the Delta F formula and the 15-point bound are not recorded (UNVERIFIABLE)."),
    ],
    "K1475": [
        ("t3 closed form", "definition vs closed form", "MATCH", "symbolically identical; q<=60 integral"),
        ("example values", "8,100 / 22,960 / 52,460", "MATCH", "match the artifact rows"),
        ("W(3,3) m=3", "220 and 8,730", "MATCH", "artifact row and recomputation"),
        ("rank/LP block", "225 / 175 / (3/8)*1", "MATCH", "independent_lp artifact (not listed in K1475 artifacts)"),
    ],
    "K1476": [
        ("census table", "sizes 26m and counts 1,0,4.95M,605.8M,4.95M,0,1", "MATCH",
         "final version; N_4 = N_2 by complementation. The start version had 605,800,000 at m=4, which was wrong."),
        ("complement consistency", "N_m = N_{6-m}; N_2=N_4, N_3 self, N_1=N_5=0", "MATCH",
         "the added consistency check is correct"),
        ("generating polynomials", "14 / 434 / 57,842 / 615,700,002", "MATCH",
         "each total is the sum of the corresponding census counts"),
        ("double counting", "78N=156k -> N=2k", "MATCH", "k=302,900,000 -> N=605,800,000"),
        ("config count", "C(5,2)^6 = 10^6", "MATCH", "10^6"),
        ("orbit sizes", "228 orbits sum to 1,000,000", "MATCH", "2*300+2*500+4*600+8*1000+8*2000+84*3000+120*6000 = 1,000,000"),
        ("invariant sample", "31,200; 35 types; 70 classes", "MATCH", "result.json"),
        ("per-config counts", "36 types (170-700)", "MISMATCH", "the 36 distinct values include 0; the nonzero 35 are 170-700"),
        ("time estimate", "3 ms -> 6 days", "MISMATCH", "605.8M*3ms = 21.0 days; 302.9M*3ms = 10.5 days"),
        ("8192 comparison", "73,950x; 0.00135%", "MATCH", "73950.1953125; 0.0013523%"),
    ],
}

TEXT_FINDINGS = {
    "K1472": [
        ("garbled table label", "line 149: `| 2x2x2 cube（12 面相平面） |`",
         "'12 面相平面' is not well formed; line 155 describes the board as '面と対角面の 12 枚'."),
        ("front-matter evidence omission", "line 65",
         "the non-trivial enumeration omits W(3,4), which the body's 13/6 list and the table include."),
        ("unquoted colon-space", "none found", "PyYAML parses; raw scan found no extra ': ' in plain scalars."),
        ("dangling sentences", "none found", "all body paragraphs end with complete sentences."),
        ("duplicated fragments", "none accidental", "the 30-char repeated shingles are table rows (e.g. counts)."),
    ],
    "K1473": [
        ("dangling numeric fragment", "line 118: `軌道サイズは `25,920/8` ではなく **1,170,000**`",
         "25,920 is the W(3,3)/PSp(4,3) order from K1471; the W(3,5) computation is 9,360,000/8 = 1,170,000."),
        ("duplicated fragment", "lines 231 and 234",
         "both limits bullets state the m=3 / 3-ovoid total 605,800,000; line 234 adds the orbit-decomposition gap."),
        ("conservative bound", "line 203: `少なくとも 5 軌道`",
         "true, but the five invariant classes plus the two known splits force at least 7 orbits; not an error."),
        ("unquoted colon-space", "none found", ""),
        ("dangling sentences", "none found", ""),
        ("duplicated fragments elsewhere", "none accidental", "repeated 30-char shingles are table rows or deliberate restatements."),
    ],
    "K1474": [
        ("artifact conflict", "line 77: `2-flip の最小 `+48`、3-flip で `+72`。`+52` は貪欲な 2 連続 flip の値`",
         "the listed artifact records min_two_flip_delta_F = 52 for all 79,800 two-point flips; the new +48/+52 distinction is not in the artifact."),
        ("new unrecorded derivation", "lines 79-83: `Delta F = 24r + 28a >= 0` and `15 点以上異なる`",
         "both are new claims introduced by the mid-audit edit; neither is recorded in w37_m3/result.json or SUMMARY.md."),
        ("unquoted colon-space", "none found", ""),
        ("dangling sentences", "none found", ""),
        ("duplicated fragments", "none found", ""),
    ],
    "K1475": [
        ("wrong character variant", "title/headings/body use `筛` (simplified) for `篩`",
         "typographic inconsistency; does not affect meaning."),
        ("garbled parenthetical", "line 70: `それでも 3-ovoid は存在しない（1-ovoid が無いことの補集合）。`",
         "the intended reason is that the complement of a 3-ovoid would be a 1-ovoid; the parenthetical is dangling."),
        ("unquoted colon-space", "none found", ""),
        ("dangling sentences", "none found", ""),
        ("duplicated fragments", "none found", ""),
    ],
    "K1476": [
        ("mid-audit correction", "lines 41-51: m=4 changed from 605,800,000 to 4,950,000 and the correction is documented",
         "the final value is correct: the complement of an m-ovoid is a (6-m)-ovoid, so N_4 = N_2; the earlier 605,800,000 was a complement-pairing error (m=3 is self-complement)."),
        ("unquoted colon-space", "none found", ""),
        ("dangling sentences", "none found", ""),
        ("duplicated fragments", "none found", ""),
    ],
}

RECOMPUTATIONS = [
    ("doily GQ(2,2) CIS", "build 15 points / 15 matchings; exact rank over Q; complete DFS",
     "rank 10, corank 5, counts 1,6,6,1", RECOMP),
    ("W(3,3) CIS", "build 40 points / 40 isotropic lines; exact rank over Q; complete DFS",
     "rank 25, corank 15, counts 1,0,432,0,1", RECOMP),
    ("W(3,5) rank", "156x156 incidence; modular rank + N N^T = A + 6I; srg(156,30,4,6) eigenvalues 4^90, (-6)^65",
     "rank 91, corank 65", RECOMP),
    ("t3 closed form", "symbolic difference of the plane-moment definition and m(m-1)(q-1)(q^2+1)(mq-m+q+2)/6",
     "difference = 0; 39 (q,m) values match; q<=60 integral", RECOMP),
    ("t3 example", "q=5,m=2 and q=7,m=3 from definition and closed form", "520 and 8,100 (both identical)", RECOMP),
    ("ratio 605,800,000/8192", "exact rational and decimal", "73950.1953125; 8192 is 0.0013523% of the total", RECOMP),
    ("W(3,5) 2-ovoid certificate", "load output/w35_ovoid.json; recompute line/plane/2-space intersections",
     "52 points, {2:156}; perp planes 52x7 + 104x12; t3=520; M3=24,700; M4=53,300", CERT),
    ("W(3,3) hemisystem planes", "construct a 20-point t=2 set; recompute perp-plane intersections",
     "20 planes of 5 and 20 of 8", CERT),
]


def main():
    end = {p: sha(p) for _, p in ITEMS}
    start = {p: START_HASHES[k] for k, p in ITEMS}
    changed = [p for p in start if start[p] != end[p]]
    changed_items = [k for k, p in ITEMS if start[p] != end[p]]

    yaml_check = json.loads((HERE / "yaml_check.json").read_text(encoding="utf-8"))
    recompute = json.loads((HERE / "recompute.json").read_text(encoding="utf-8"))
    cert = json.loads((HERE / "cert_check.json").read_text(encoding="utf-8"))

    counts = Counter()
    for item_claims in CLAIMS.values():
        for cl in item_claims:
            counts[cl["verdict"]] += 1

    audit = {
        "audit": {
            "title": "Independent audit of K1472-K1476",
            "date": "2026-12-01",
            "auditor": "independent_audit subagent",
            "repo": "C:/Users/yuubi/ghq/github.com/yuubinnkyoku/kyouen-researches",
            "scope": "five knowledge items vs. result.json/SUMMARY.md artifacts under the four named experiments",
            "method": "SHA-256 snapshot, claim extraction, artifact checks, symbolic/independent recomputation, YAML schema checks, cross-item contradiction scan",
            "snapshot_start": start,
            "snapshot_end": end,
            "mid_audit_change": bool(changed),
            "changed_files": changed,
            "changed_items": changed_items,
            "mid_audit_details": MID_AUDIT,
            "git_commands_run": False,
            "files_outside_audit_dir_modified_by_audit": False,
            "external_changes_detected": changed_items,
        },
        "summary": {
            "items": len(ITEMS),
            "claims_checked": sum(counts.values()),
            "MATCH": counts["MATCH"],
            "MISMATCH": counts["MISMATCH"],
            "UNVERIFIABLE": counts["UNVERIFIABLE"],
            "mismatches": [
                {
                    "item": "K1474",
                    "line": 77,
                    "quote": "すべて**厳密な局所極小**（単一 flip の最小増分 `+24`、2-flip の最小 `+48`、3-flip で `+72`。`+52` は貪欲な 2 連続 flip の値）。",
                    "why": "the listed artifact w37_m3/result.json records min_two_flip_delta_F = 52 and its comment says 'every saved near-miss is a strict local minimum for all 400 single flips and all 79800 two-point flips'. The final item's 2-flip minimum of +48 and its reclassification of +52 as a greedy 2-consecutive value conflict with the stored 2-flip minimum.",
                    "evidence": W37M3,
                },
                {
                    "item": "K1476",
                    "line": 78,
                    "quote": "出発配置ごとの解数は 36 種類（170〜700、平均 302.9）。",
                    "why": "the artifact has 36 distinct values including 0; only the 35 nonzero values span 170-700. Exact mean 302.9 is correct.",
                    "evidence": M3,
                },
                {
                    "item": "K1476",
                    "line": 89,
                    "quote": "全数分類は 1 個あたり約 3 ms として約 6 日。",
                    "why": "605,800,000 * 3 ms = 1,817,400 s = 21.0 days; even the through-point 302,900,000 * 3 ms = 10.5 days. 6 days would require about 0.86 ms per solution (full census).",
                    "evidence": M3,
                },
            ],
            "task_brief_note": "The task brief asks for the K1476 census table (1, 0, 4,950,000, 605,800,000, 605,800,000, 0, 1). That is the pre-change (start) version. The final item has m=4 = 4,950,000, which is the mathematically correct complement value N_4 = N_2; see mid_audit_details.K1476.",
            "yaml": {p: ("PASS" if yaml_check[p]["ok"] else "FAIL") for _, p in ITEMS},
        },
        "items": {},
        "recomputations": {
            "results": recompute,
            "certificate_check": cert,
            "table": [
                {"check": a, "method": b, "result": d, "evidence": e}
                for a, b, d, e in RECOMPUTATIONS
            ],
        },
        "cross_item_contradictions": {
            "status": "none found",
            "checks": [
                "K1472/K1474 both leave W(3,7) m=3,5 open; no later item determines them.",
                "K1472's W(3,5) CIS {0,2,3,4,6} is confirmed (not contradicted) by K1473/K1476.",
                "K1473's 'orbit decomposition incomplete' is confirmed by K1476 ('at least 5 orbits' / uncomputed).",
                "K1473's m=3 total 605,800,000 is confirmed by K1476.",
                "K1475's 'W(3,3) m=3 passes the sieve but does not exist' agrees with K1472's CIS {0,2,4}.",
                "K1476's 'q>=7 says nothing' agrees with K1474's negative search (not a proof).",
            ],
            "stale_unresolved_terms": [
                {"item": "K1472", "line": 160, "term": "未決 (W(3,7) m=3,5)", "still_valid": True},
                {"item": "K1472", "line": 186, "term": "未決 (m=3,5)", "still_valid": True},
                {"item": "K1473", "line": 232, "term": "未完成 (m=2 orbit decomposition)", "still_valid": True},
                {"item": "K1474", "line": 51, "term": "未解決 (m=3,5)", "still_valid": True},
                {"item": "K1476", "line": 88, "term": "未計算 (m=3 orbit decomposition)", "still_valid": True},
            ],
        },
        "yaml_checks": yaml_check,
    }

    for name, path in ITEMS:
        audit["items"][name] = {
            "path": path,
            "sha256_start": start[path],
            "sha256_end": end[path],
            "changed": start[path] != end[path],
            "claims": CLAIMS[name],
            "internal_consistency": [
                {"check": a, "detail": b, "verdict": c, "note": d} for a, b, c, d in INTERNAL[name]
            ],
            "text_findings": [
                {"issue": a, "location": b, "detail": d} for a, b, d in TEXT_FINDINGS[name]
            ],
        }

    (HERE / "audit.json").write_text(json.dumps(audit, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

    # ------------------------------------------------------------------ MD
    md = []
    md.append("# Independent audit of K1472–K1476")
    md.append("")
    md.append("Date: 2026-12-01. Auditor: independent subagent. No git commands were run; "
              "no file outside `research/experiments/w35-movoid-class-20261201/independent_audit/` was written.")
    md.append("")
    md.append("## 1. Snapshot (SHA-256)")
    md.append("")
    md.append("| item | SHA-256 at start | SHA-256 at end | changed | mtime (end) |")
    md.append("|---|---|---|---|---|")
    for name, path in ITEMS:
        mtime = MID_AUDIT.get(name, {}).get("mtime", START_MTIMES.get(name, "(unchanged)"))
        md.append(f"| {name} | `{start[path]}` | `{end[path]}` | {'YES' if start[path] != end[path] else 'no'} | {mtime} |")
    md.append("")
    md.append(f"Mid-audit change: **{'YES' if changed else 'none'}** ({', '.join(changed_items) if changed_items else '—'}).")
    md.append("")
    for name in changed_items:
        info = MID_AUDIT[name]
        md.append(f"- **{name}** (mtime {info['mtime']}): {info['change']}. Artifact interaction: {info['artifact_conflict']}")
    if changed:
        md.append("")
        md.append(f"Task-brief note: {audit['summary']['task_brief_note']}")
    md.append("")
    md.append("## 2. Summary")
    md.append("")
    md.append(f"- Numeric claims checked: **{sum(counts.values())}**")
    md.append(f"- MATCH: **{counts['MATCH']}**")
    md.append(f"- MISMATCH: **{counts['MISMATCH']}**")
    md.append(f"- UNVERIFIABLE: **{counts['UNVERIFIABLE']}**")
    md.append("- YAML/schema: **PASS for all five items** (required fields, kind/status, artifact existence, relation targets, no unquoted colon-space)")
    md.append("- Cross-item contradictions: **none found**")
    md.append("")
    md.append("## 3. Mismatches (exact quotes)")
    md.append("")
    for m in audit["summary"]["mismatches"]:
        md.append(f"### {m['item']} line {m['line']}")
        md.append("")
        md.append(f"> {m['quote']}")
        md.append("")
        md.append(m["why"])
        md.append("")
        md.append(f"Evidence: `{m['evidence']}`")
        md.append("")
    md.append("## 4. Claims by item")
    md.append("")
    for name, _ in ITEMS:
        md.append(f"### {name}")
        md.append("")
        md.append("| # | line | claim (quoted/summarised) | verdict | evidence / note |")
        md.append("|---:|---:|---|---|---|")
        for i, cl in enumerate(CLAIMS[name], 1):
            q = cl["quote"].replace("|", "\\|")
            ev = cl["evidence"].replace("|", "\\|")
            note = cl["note"].replace("|", "\\|")
            md.append(f"| {i} | {cl['line']} | {q} | {cl['verdict']} | {ev}{(' — ' + note) if note else ''} |")
        md.append("")
    md.append("## 5. Internal consistency")
    md.append("")
    for name, _ in ITEMS:
        md.append(f"### {name}")
        md.append("")
        md.append("| check | detail | verdict | note |")
        md.append("|---|---|---|---|")
        for row in audit["items"][name]["internal_consistency"]:
            md.append(f"| {row['check']} | {row['detail']} | {row['verdict']} | {row['note']} |")
        md.append("")
    md.append("## 6. Independent recomputations")
    md.append("")
    md.append("| check | method | result | evidence |")
    md.append("|---|---|---|---|")
    for a, b, d, e in RECOMPUTATIONS:
        md.append(f"| {a} | {b} | {d} | `{e}` |")
    md.append("")
    md.append("Key raw values:")
    md.append("")
    md.append("```")
    md.append("doily: rank 10, corank 5, CIS counts [1, 6, 6, 1]")
    md.append("W(3,3): rank 25, corank 15, CIS counts [1, 0, 432, 0, 1]")
    md.append("W(3,5): rank mod 1000003 = 91, rank mod 2147483647 = 91, "
              "NN^T = A + 6I, srg(156,30,4,6), multiplicities 4^90, (-6)^65 -> rank 91")
    md.append("t3: symbolic difference 0; q=5,m=2 -> 520 (closed and definition); "
              "q=7,m=3 -> 8100 (closed and definition); q<=60 all integral")
    md.append("ratio: 605800000/8192 = 73950.1953125 = 9465625/128; 8192/total = 0.0013523%")
    md.append("2-ovoid: 52 points, line histogram {2:156}, perp planes 52x7 + 104x12, "
              "t3 = 520, M3 = 24700, M4 = 53300")
    md.append("W(3,3) hemisystem: 20 points, 40 lines x2, perp planes 20x5 + 20x8")
    md.append("```")
    md.append("")
    md.append("## 7. YAML / text verdict")
    md.append("")
    md.append("All five items parse as YAML and satisfy the schema: required fields present; "
              "`kind`/`status` in the allowed pairs; every artifact path exists as a repo-relative file; "
              "every relation target K-number has an item file; no unquoted colon-space was found.")
    md.append("")
    md.append("Text findings (non-blocking):")
    md.append("")
    for name, _ in ITEMS:
        for f in audit["items"][name]["text_findings"]:
            md.append(f"- **{name}** — {f['issue']}: {f['location']}. {f['detail']}")
    md.append("")
    md.append("## 8. Cross-item contradictions")
    md.append("")
    md.append(audit["cross_item_contradictions"]["status"] + ".")
    md.append("")
    for x in audit["cross_item_contradictions"]["checks"]:
        md.append(f"- {x}")
    md.append("")
    md.append("`未確定`/`未計算` scan: the following remain genuinely unresolved in later items, so none is stale:")
    md.append("")
    for x in audit["cross_item_contradictions"]["stale_unresolved_terms"]:
        md.append(f"- {x['item']} line {x['line']}: {x['term']} (still valid: {x['still_valid']})")
    md.append("")
    md.append("## 9. Limitations")
    md.append("")
    md.append("- The audit verifies claims against the recorded artifacts; it does not re-run the 605,800,000-case "
              "enumeration or the 985M-step searches.")
    md.append("- K1473's 114 s and K1476's 35.8 s wall times are accepted as recorded; the JSON also records 117.28 s "
              "for the same DFS replication.")
    md.append("- The 'D8' and 'Z/2 x Z/2' group isomorphism types are recorded only as orders in the artifacts, hence "
              "UNVERIFIABLE at the type level.")
    md.append("- The two substantive numeric mismatches are the K1474 2-flip minimum (+48 vs the artifact's 52) and the "
              "K1476 3 ms -> 6 days estimate (21.0 days at 3 ms); the K1476 36-type range omission is bookkeeping.")
    md.append("- K1474 and K1476 changed during the audit. The audit uses the final versions for the claim tables and "
              "records the start hashes and the changes; the K1476 m=4 correction makes the final census table differ "
              "from the table stated in the task brief (see sections 1 and 2).")
    md.append("")

    (HERE / "AUDIT.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    print(json.dumps(audit["summary"], indent=1, ensure_ascii=False))
    print("wrote", HERE / "audit.json")
    print("wrote", HERE / "AUDIT.md")


if __name__ == "__main__":
    main()
