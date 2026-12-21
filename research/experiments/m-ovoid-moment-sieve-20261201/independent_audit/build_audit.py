#!/usr/bin/env python3
"""Build AUDIT.md and audit.json for K1472 / K1473 / K1474.

Read-only: the only writes are AUDIT.md and audit.json in this directory.
No git command is run.  The claim inventory below is the audit's primary data;
Line numbers refer to the final snapshot (the K1473 start snapshot had 7 fewer
lines; the two inserted passages are flagged present_at_start=false).  Quotes
are short excerpts; runs of whitespace (including line breaks) are normalized
to one space, and "..." marks an elision.  For the five MISMATCH claims the
quoted text is exact and non-elided.  The script verifies every non-elided
quote against the snapshot and records `quote_verified`.
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]  # .../research/experiments/<exp>/independent_audit

ITEMS = {
    "K1472": "research/knowledge/items/K1472-constant-intersection-spectrum.md",
    "K1473": "research/knowledge/items/K1473-w35-two-ovoid.md",
    "K1474": "research/knowledge/items/K1474-w37-three-ovoid-search.md",
}

START = {
    "K1472": ("560F5BC795F8F9F31646DEECC5814F5C5C338C6CED1B2C6F8F73DC6F5D813055", 11801, 190),
    "K1473": ("A8B99F7D675F082F37255CBAA3F051399029EF9AF086FDAB10D3165C59A89332", 15164, 221),
    "K1474": ("C9A07E78C432FFD37FB099DD40F826896333EB19F0244851FB0785E0CC1EE37E", 5701, 97),
}

# every hash observed for the item, in chronological order (start first)
OBSERVED = {
    "K1472": ["560F5BC795F8F9F31646DEECC5814F5C5C338C6CED1B2C6F8F73DC6F5D813055"],
    "K1473": ["A8B99F7D675F082F37255CBAA3F051399029EF9AF086FDAB10D3165C59A89332",
              "6F2E25DC178BD01D9CC09586A92C7E8B32CD024B0DB9866AE75F88A63984FB13",
              "35297DFA173E771860908C884FE93C475B3261A0E0ED117CECD37777ECA5ECDC",
              "ED164E3979CBBCC82D4B128F586C074600E9AFC6DD77FD9F372B4D0D305EBCF9"],
    "K1474": ["C9A07E78C432FFD37FB099DD40F826896333EB19F0244851FB0785E0CC1EE37E",
              "19B61ECA7166CD8602518575C578CD5BEECAF8D1FADA513F73395995D11C93AC"],
}

# (id, loc, kind, cls, quote, evidence, note, present_at_start)
C = []


def add(cid, loc, kind, cls, quote, evidence, note="", start=True):
    C.append(dict(id=cid, item=cid.split("-")[0], loc=loc, kind=kind, cls=cls, quote=quote,
                  evidence=evidence, note=note, present_at_start=start))


# --------------------------------------------------------------------------
# K1472
# --------------------------------------------------------------------------
K1472_ROWS = [
    ("01", "L133", "| PG(2,2) | 7 | 7 | 3 | yes | 7 | 0 | {0,3} | 1, 1 |",
     "research/experiments/cis-constant-intersection-20261201/output/cis_small_boards.json; "
     "research/experiments/cis-constant-intersection-20261201/independent_theory/theory_check.json",
     "v,b,k,CIS,counts in cis_small_boards; rank 7 in theory_check"),
    ("02", "L134", "| PG(2,3) | 13 | 13 | 4 | yes | 13 | 0 | {0,4} | 1, 1 |",
     "same as K1472-01", "rank 13"),
    ("03", "L135", "| AG(2,2) | 4 | 6 | 2 | yes | 4 | 0 | {0,2} | 1, 1 |",
     "same as K1472-01", "rank 4"),
    ("04", "L136", "| AG(2,3) | 9 | 12 | 3 | yes | 9 | 0 | {0,3} | 1, 1 |",
     "same as K1472-01", "rank 9"),
    ("05", "L137", "| AG(3,2) 4 点 | 8 | 14 | 4 | yes | 8 | 0 | {0,4} | 1, 1 |",
     "research/experiments/cis-constant-intersection-20261201/independent_small_designs/result.json",
     "v=8,b=14,k=4,r=7,lambda=3,rank 8,counts {0:1,4:1}"),
    ("06", "L138", "| AG(4,2) 4 点 | 16 | 140 | 4 | yes | 16 | 0 | {0,4} | 1, 1 |",
     "research/experiments/cis-constant-intersection-20261201/independent_small_designs/result.json",
     "v=16,b=140,k=4,rank 16"),
    ("07", "L139", "| W_11 = 4-(11,5,1) | 11 | 66 | 5 | yes | 11 | 0 | {0,5} | 1, 1 |",
     "research/experiments/cis-constant-intersection-20261201/independent_small_designs/result.json",
     "t_design_lambdas confirms lambda_4=1; rank 11"),
    ("08", "L140", "| W_12 = S(5,6,12) | 12 | 132 | 6 | yes | 12 | 0 | {0,6} | 1, 1 |",
     "research/experiments/cis-constant-intersection-20261201/independent_small_designs/result.json",
     "lambda_5=lambda_6=1; rank 12"),
    ("09", "L141", "| W_22 = S(3,6,22) | 22 | 77 | 6 | yes | 22 | 0 | {0,6} | 1, 1 |",
     "research/experiments/cis-constant-intersection-20261201/independent_w2223/result.json",
     "rank_A=22; spectrum {0,6}"),
    ("10", "L142", "| W_23 = S(4,7,23) | 23 | 253 | 7 | yes | 23 | 0 | {0,7} | 1, 1 |",
     "research/experiments/cis-constant-intersection-20261201/independent_w2223/result.json",
     "rank_A=23; spectrum {0,7}"),
    ("11", "L143", "| W_24 = S(5,8,24) | 24 | 759 | 8 | yes | 24 | 0 | {0,8} | 1, 1 |",
     "research/experiments/cis-constant-intersection-20261201/independent_w24/result.json",
     "v=24,b=759,k=8,r=253,lambda=77; rank 24; counts 1/1"),
    ("12", "L144", "| M(3) 反転平面 | 10 | 30 | 4 | yes | 10 | 0 | {0,4} | 1, 1 |",
     "research/experiments/cis-constant-intersection-20261201/independent_misc/result.json",
     "v=10,b=30,k=4,r=12,lambda2=4; rank 10"),
    ("13", "L145", "| M(5) 反転平面 | 26 | 130 | 6 | yes | 26 | 0 | {0,6} | 1, 1 |",
     "research/experiments/cis-constant-intersection-20261201/independent_misc/result.json",
     "v=26,b=130,k=6,r=30,lambda2=6; rank 26"),
    ("14", "L146", "| doily GQ(2,2) | 15 | 15 | 3 | no | 10 | **5** | {0,1,2,3} | 1, 6, 6, 1 |",
     "research/experiments/cis-constant-intersection-20261201/independent_gq/result.json; "
     "research/experiments/cis-constant-intersection-20261201/output/cis_ranks.json",
     "rank 10, corank 5, counts 1/6/6/1; own DFS reproduced 1/6/6/1 and rank 10"),
    ("15", "L147", "| W(3,3) | 40 | 40 | 4 | no | 25 | **15** | {0,2,4} | 1, 432, 1 |",
     "research/experiments/cis-constant-intersection-20261201/independent_gq/result.json; "
     "research/experiments/cis-constant-intersection-20261201/output/cis_ranks.json",
     "rank 25, corank 15, counts 1/432/1; own DFS reproduced 1/0/432/0/1"),
    ("16", "L148", "| 3x3 rook | 9 | 6 | 3 | no | 5 | **4** | {0,1,2,3} | 1, 6, 6, 1 |",
     "research/experiments/cis-constant-intersection-20261201/independent_misc/result.json; "
     "research/experiments/cis-constant-intersection-20261201/output/cis_ranks.json",
     "rank 5, corank 4, counts 1/6/6/1"),
    ("17", "L149", "| 2x2x2 cube（12 面相平面） | 8 | 12 | 4 | no | 7 | **1** | {0,2,4} | 1, 2, 1 |",
     "research/experiments/cis-constant-intersection-20261201/independent_misc/result.json",
     "v=8,b=12,k=4,rank 7,corank 1,counts 1/2/1; own brute force 1/2/1"),
    ("18", "L150", "| W(3,4) | 85 | 85 | 5 | no | 51 | **34** | {0,1,2,3,4,5} | 1, 120, 28,800, 28,800, 120, 1 |",
     "research/experiments/w35-2ovoid-20261201/independent_w34/result.json",
     "v=85,b=85,rank 51,corank 34,per_m counts 1/120/28800/28800/120/1"),
    ("19", "L151", "| W(3,7)（部分） | 400 | 400 | 8 | no | 225 | **175** | ⊇ {0,2,4,6,8} | m=2,4 を構成 |",
     "research/experiments/w35-2ovoid-20261201/independent_w37/result.json; "
     "research/experiments/w35-2ovoid-class-20261201/independent_w37_m2/result.json",
     "rank 225, corank 175, 4-ovoid 200 points, 2-ovoid 100 points; partial CIS"),
]
for cid, loc, quote, evidence, note in K1472_ROWS:
    add("K1472-" + cid, loc, "table-row", "MATCH", quote, evidence, note)

add("K1472-20", "L64 / L129 / L184", "prose", "MISMATCH",
    "および 20 盤での計算。 ／ ## 20 盤の実測 ／ 本項は 20 盤の計算で確定させた",
    "own parse of the table in the same item (see AUDIT §5)",
    "the measured-boards table has 19 data rows (13 trivial + 6 nontrivial); W(3,5) is "
    "reported only in prose (L162/L185) and has no table row. If W(3,5) is counted as the "
    "20th board, the table is missing its row; otherwise every '20 盤' occurrence should be "
    "'19 盤'. Same finding in the evidence field, the section heading and the limits section.")
add("K1472-21", "L153", "prose", "MATCH",
    "CIS が自明な 13 盤はすべて 2-設計。",
    "own table parse (13 rows marked 2-design=yes); independent_small_designs / independent_misc",
    "13 trivial rows confirmed; each is a 2-design with lambda < r")
add("K1472-22", "L153", "prose", "MISMATCH",
    "非自明な 6 盤（doily・W(3,3)・W(3,4)・W(3,5)・3x3 rook・cube・W(3,7)）はすべて 2-設計でない。",
    "own parse of the table and of this sentence",
    "the parenthetical enumerates 7 names, not 6. The table has 6 nontrivial rows "
    "(doily, W(3,3), rook, cube, W(3,4), W(3,7)); W(3,5) is the 7th name but has no row. "
    "Either '7 盤' or the list must drop W(3,5).")
add("K1472-23", "L177", "prose", "MATCH",
    "doily（srg(15,6,1,3)、固有値 6, 1⁹, (−3)⁵）",
    "own recompute: collinearity graph parameters and eigenvalue multiplicities (AUDIT §6); "
    "independent_gq/result.json spectrum",
    "v=15,k=6,lambda=1,mu=3; multiplicities 1,9,5")
add("K1472-24", "L178", "prose", "MATCH",
    "W(3,3)（srg(40,12,2,4)、固有値 12, 2²⁴, (−4)¹⁵）",
    "own recompute (AUDIT §6); independent_gq/result.json",
    "v=40,k=12,lambda=2,mu=4; multiplicities 1,24,15")
add("K1472-25", "L176", "prose", "MATCH",
    "rank(A) = 1 + q(q+1)²/2",
    "own arithmetic for q=2,3,4,5,7: 10,25,51,91,225 (AUDIT §6)",
    "closed form reproduces every tabulated rank")
add("K1472-26", "L176", "prose", "MATCH",
    "余階数 = q(q²+1)/2",
    "own arithmetic for q=2,3,4,5,7: 5,15,34,65,175 (AUDIT §6)",
    "closed form reproduces every tabulated corank; rank+corank=v")
add("K1472-27", "L30 / L65 / L185", "prose", "MATCH",
    "doily・W(3,3)・W(3,5) の rank と余階数（10/25/91、5/15/65）",
    "research/experiments/cis-constant-intersection-20261201/independent_gq/result.json",
    "rank_A 10/25/91, corank 5/15/65; own recompute of W(3,5) rank 91")
add("K1472-28", "L48", "prose", "MATCH",
    "W(3,4) の完全な CIS（1, 120, 28,800, 28,800, 120, 1）と rank 51・余階数 34",
    "research/experiments/w35-2ovoid-20261201/independent_w34/result.json",
    "per_m exact counts and ranks 51/34 match")
add("K1472-29", "L147 / L179", "prose", "MATCH",
    "W(3,3) の 15 次元核が 432 個のヘミシステムを運んでいる。",
    "independent_gq/result.json counts {2:432}; K1471 (432 = 216 complement pairs = 1 class)",
    "432 labelled hemisystems; own DFS reproduced 432")
add("K1472-30", "L57 / L143", "prose", "MATCH",
    "W_24 の rank 24（フルランク）",
    "research/experiments/cis-constant-intersection-20261201/independent_w24/result.json",
    "rank_A=24; A^T A=176I+77J nonsingular")
add("K1472-31", "L125", "prose", "MATCH",
    "j=2 が 66t = 528",
    "own algebra from W_24 (v=24,b=759,k=8,r=253,lambda2=77): 77*3t(3t-1)/2 = 759*t(t-1)/2 "
    "reduces to 66t=528",
    "independent_w24 moment_check agrees")
add("K1472-32", "L125", "prose", "MATCH",
    "j=3 が 32t² − 285t + 232 = 0 を与え、解は t = 0, 8 のみ",
    "own algebra; independent_w24 moment_check",
    "quadratic roots are 8 and 29/32; integer t in 0..8 are 0 and 8, which is the intended "
    "reading (t=0 enters through the design factor). Note the non-integer root 29/32.")
add("K1472-33", "L126", "prose", "MATCH",
    "W_22 では j=1 が t=1,2,4,5 を落とし",
    "own algebra: W_22 S(3,6,22), r=21,b=77 => |S|=11t/3, so t must be a multiple of 3; "
    "t=1,2,4,5 are excluded",
    "")
add("K1472-34", "L126", "prose", "MATCH",
    "77·C(3,2) = 231 ≠ 5·C(11,2) = 275",
    "own algebra (t=3 => |S|=11; lambda2=5,b=77)",
    "231 != 275; excludes t=3")
add("K1472-35", "L60 / L141-L142", "prose", "MATCH",
    "W_22 と W_23 の自明スペクトル",
    "research/experiments/cis-constant-intersection-20261201/independent_w2223/result.json",
    "spectrum {0,6} and {0,7}; rank = v")
add("K1472-36", "L63 / L139-L140", "prose", "MATCH",
    "W_11（4-(11,5,1)）・W_12（S(5,6,12)）",
    "research/experiments/cis-constant-intersection-20261201/independent_small_designs/result.json",
    "W_11 lambda_4=1; W_12 lambda_5=lambda_6=1")
add("K1472-37", "L155", "prose", "MATCH",
    "立方体盤（面と対角面の 12 枚）の t=2 はちょうど 2 個で、立方体に内接する 2 個の正四面体である。",
    "own brute force: 12 coplanar 4-subsets of {0,1}^3, exactly 2 exact-t=2 sets, and they are "
    "the two parity tetrahedra (all 12 blocks met in 2 points)",
    "independent_misc cube counts {0:1,2:2,4:1}")
add("K1472-38", "L156", "prose", "MATCH",
    "AG(3,2) の 14 枚（アフィン平面）に増やすと rank が 7 から 8 に上がり",
    "independent_misc/result.json: cube rank 7; AG(3,2) 4-point blocks rank 8",
    "")
add("K1472-39", "L162 / L185", "prose", "MATCH",
    "W(3,5) は CIS = {0,2,3,4,6}",
    "research/experiments/cis-constant-intersection-20261201/independent_gq/result.json; "
    "research/experiments/w35-2ovoid-20261201/independent_cisfacts/result.json",
    "t=1,5 zero; t=2,3,4 nonempty")
add("K1472-40", "L185", "prose", "MATCH",
    "W(3,5) は ...（t=1,5 が空）",
    "independent_gq/result.json per_t counts {1:0,5:0}; independent_cisfacts m=1,5 exhaustive",
    "")
add("K1472-41", "L151 / L186", "prose", "MATCH",
    "W(3,7) は m=4（200 点）と m=2（100 点）を構成済み",
    "research/experiments/w35-2ovoid-20261201/independent_w37/result.json (m=4, 200 points); "
    "research/experiments/w35-2ovoid-class-20261201/independent_w37_m2/result.json (m=2, 100 points)",
    "")
add("K1472-42", "L186", "prose", "MATCH",
    "定理 5.1 と系 5.2 により偶数 m（2,4,6）は存在するので CIS ⊇ {0,2,4,6,8}、未決は m=3,5 のみ。",
    "research/experiments/w35-2ovoid-20261201/independent_lit/LIT.md (BLP Thm 5.1 / Cor 5.2); "
    "research/experiments/m-ovoid-moment-sieve-20261201/independent_lit/lit.json",
    "m=6 is the complement of m=2; m=0,8 trivial; m=3,5 open (Q9.1/Q9.3(a))")
add("K1472-43", "L187", "prose", "MATCH",
    "175 次元の (−8) 固有空間",
    "independent_w37/result.json rank_certificate: kernel dim 175 = multiplicity of -8",
    "own recompute: srg(400,56,6,8) multiplicities 1,224,175")
add("K1472-44", "L160-L162", "prose", "MATCH",
    "既知の範囲では q の偶奇が CIS の形を支配する（q=7 の m=3,5 は未決なので一般則ではない）",
    "independent_w34 (q=4 full interval), independent_gq (q=2 full, q=3 {0,2,4}), "
    "independent_cisfacts (q=5 {0,2,3,4,6})",
    "explicitly hedged; verified only for q=2,3,4,5")
add("K1472-45", "L54", "prose", "MATCH",
    "3 つの証明（判定条件・設計障害・GQ の余階数）と 7 盤の数値照合（不一致 0）",
    "research/experiments/cis-constant-intersection-20261201/independent_theory/theory_check.json",
    "boards list has 7 names; discrepancies = []")
add("K1472-46", "L99", "prose", "MATCH",
    "A^T A = (r − λ) I + λ J",
    "own recompute for W(3,q): A^T A = A_coll + (q+1)I exactly (q=2,3,5,7); "
    "independent_theory/THEORY.md",
    "for a 2-design this is the standard (r-lambda)I + lambda J")
add("K1472-47", "L102", "prose", "MATCH",
    "右辺は固有値 r − λ > 0 と r − λ + λv = rk > 0 を持つ",
    "own algebra: r(k-1)=lambda(v-1) => r-lambda+lambda v = rk",
    "")
add("K1472-48", "L104-L106", "prose", "MATCH",
    "よって rank(A) = v。... 2-設計（λ < r）の CIS は常に {0, k}",
    "own algebra + independent_theory/THEORY.md; all 13 2-design rows have rank v",
    "requires lambda < r, as stated")
add("K1472-49", "L83", "prose", "MATCH",
    "t·b = Σ_B |S ∩ B| = r·|S|",
    "own double counting; K1470 ceiling lemma",
    "")
add("K1472-50", "L88", "prose", "MATCH",
    "K(s) = s·b/r が達成される ⟺ s ∈ CIS(盤)",
    "own derivation from K1470 equality case; K1470",
    "")
add("K1472-51", "L120", "prose", "MATCH",
    "λ_j · C(|S|, j) = b · C(t, j)",
    "own double counting of j-subsets in blocks",
    "")
add("K1472-52", "L111", "prose", "MATCH",
    "中間の天井が達成されるのは 2-設計でない盤に限る。",
    "consequence of the rank theorem; independent_theory/THEORY.md",
    "")
add("K1472-53", "L179", "prose", "MATCH",
    "W(3,3) の 15 次元核が 432 個のヘミシステムを運んでいる。",
    "independent_gq counts 432; own DFS 432; K1471 census",
    "")

# --------------------------------------------------------------------------
# K1473
# --------------------------------------------------------------------------
K1473_CLASS = [
    ("01", "L162", "| {0:660, 1:552, 2:114} | 130,000 | 390,000 |",
     "independent_count/result.json class_details[0]",
     "p-count 130,000; implied total 390,000; 114 pairs with two common neighbours"),
    ("02", "L163", "| {0:684, 1:504, 2:138} | 650,000 | **1,950,000** |",
     "independent_count/result.json class_details[1]",
     "stored class; p-count 650,000; implied total 1,950,000"),
    ("03", "L164", "| {0:720, 1:432, 2:174} | 390,000 | 1,170,000 |",
     "independent_count/result.json class_details[2]",
     "p-count 390,000; implied total 1,170,000"),
    ("04", "L165", "| {0:732, 1:408, 2:186} | 390,000 | 1,170,000 |",
     "independent_count/result.json class_details[3]",
     "p-count 390,000; implied total 1,170,000"),
    ("05", "L166", "| {0:780, 1:312, 2:234} | 90,000 | 270,000 |",
     "independent_count/result.json class_details[4]",
     "p-count 90,000; implied total 270,000"),
]
for cid, loc, quote, ev, note in K1473_CLASS:
    add("K1473-" + cid, loc, "table-row", "MATCH", quote, ev, note)

K1473_ORBIT = [
    ("06", "L187", "| 保存 + new1 | {0:684, 1:504, 2:138} | 69 | 8 | 8 / 4 | **1,170,000** |",
     "independent_orbits/result.json examples[0..1]",
     "hist {684,504,138}; four_cycles 69; Aut 8; Stab Sp/PSp 8/4; orbit 1,170,000"),
    ("07", "L188", "| new2 | {0:720, 1:432, 2:174} | 87 | 12 | 12 / 6 | **780,000** |",
     "independent_orbits/result.json examples[2]",
     "hist {720,432,174}; four_cycles 87; Aut 12; Stab 12/6; orbit 780,000"),
    ("08", "L189", "| new3–new5 | {0:684, 1:504, 2:138} | 69 | 12 | 12 / 6 | **780,000** |",
     "independent_orbits/result.json examples[3..5]",
     "same histogram as stored but Aut 12 and 34 distinct eigenvalues; orbit 780,000"),
]
for cid, loc, quote, ev, note in K1473_ORBIT:
    add("K1473-" + cid, loc, "table-row", "MATCH", quote, ev, note)

K1473_PAIR = [
    ("09", "L206", "| 1 点 | 52 | 156 | `N·52/156 = N/3 = 1,650,000`（実測と一致） |",
     "independent_count/result.json total_count=1,650,000 through p",
     "double counting identity + exact enumeration"),
    ("10", "L207", "| 共線対 | 156 | 2,340 | `N·156/2340 = N/15 = 330,000` |",
     "arithmetic from N=4,950,000; 156 collinear pairs per 2-ovoid, 2340 ambient collinear pairs",
     "derived identity (not independently enumerated)"),
    ("11", "L208", "| 非共線対 | 1,170 | 9,750 | `N·1170/9750 = N/8.333 = 594,000` |",
     "arithmetic from N=4,950,000; C(52,2)-156=1170, C(156,2)-2340=9750",
     "derived identity (not independently enumerated)"),
]
for cid, loc, quote, ev, note in K1473_PAIR:
    add("K1473-" + cid, loc, "table-row", "MATCH", quote, ev, note)

add("K1473-12", "L48", "prose", "MATCH",
    "`W(3,5)`（156 点、156 直線、各直線 6 点）",
    "independent_cisfacts/result.json board; own recompute (AUDIT §6)",
    "")
add("K1473-13", "L51", "prose", "MATCH",
    "サイズ: `52 = 2·(5²+1)`（天井 `m(q²+1)` の `m=2`）",
    "arithmetic; independent_cisfacts double_counting",
    "")
add("K1473-14", "L52", "prose", "MATCH",
    "直線交差のヒストグラム: `{2: 156}`（全直線がちょうど 2 点）",
    "output/w35_ovoid.json histogram {2:156}; own recompute",
    "")
add("K1473-15", "L53", "prose", "MATCH",
    "補集合はサイズ 104 で各直線とちょうど 4 点 → 4-ovoid",
    "own recompute: complement size 104, line histogram {4:156}",
    "")
add("K1473-16", "L54", "prose", "UNVERIFIABLE",
    "探索: 単位伝播つき DFS、375,389 ノード",
    "w35-2ovoid-20261201/README.md L14 (narrative only); no result.json records this node count",
    "the independent implementations report different node counts (independent_gq t=2: 51,853 "
    "nodes before its 40 s cap; independent_cisfacts: MILP), so the exact 375,389 is not "
    "reproducible from machine-readable artifacts.")
add("K1473-17", "L54", "prose", "UNVERIFIABLE",
    "約 114 秒",
    "w35-2ovoid-20261201/README.md L14 (narrative only); no timing artifact",
    "no machine-readable wall-clock record for this run")
add("K1473-18", "L41 / L56", "prose", "UNVERIFIABLE",
    "t=1 は 1,253 ノードで 0 解",
    "w35-2ovoid-20261201/README.md L13 (narrative only)",
    "the 0-solution half is verified (independent_gq per_t t=1 count 0; independent_cisfacts "
    "m=1 exhaustive 2,506 nodes, 0 solutions); the exact 1,253 node count is not.")
add("K1473-19", "L41 / L56", "prose", "MATCH",
    "0 解（W(3,5) に ovoid は無い）",
    "independent_gq per_t t=1 n_solutions_01=0; independent_cisfacts m=1 exhaustive 0",
    "")
add("K1473-20", "L57", "prose", "MATCH",
    "既に MILP で構成済み（`independent_q5`、各直線ちょうど 3 点）",
    "research/experiments/w33-hemisystem-20261201/independent_q5/result.json",
    "size 78; line_intersection_check {3:156}")
add("K1473-21", "L60 / L132", "prose", "MATCH",
    "CIS(W(3,5)) = {0, 2, 3, 4, 6}",
    "independent_gq counts; independent_cisfacts per_m",
    "t=1,5 zero; t=2,3,4 nonempty")
add("K1473-22", "L68-L69", "prose", "MATCH",
    "52 平面が 7 点、104 平面が 12 点... 合計は `52·31 = 1,612 = 52·7 + 104·12`",
    "output/w35_2ovoid_characterisation.json; own recompute (156 planes)",
    "52*31 = 1612; 52*7+104*12 = 1612")
add("K1473-23", "L70", "prose", "MATCH",
    "平面 `H` の根基は 1 点 `r` で、`|S ∩ H| = 7 ⟺ r ∈ S`、そうでなければ 12。",
    "own recompute over all 156 planes: unique radical, rule holds 156/156",
    "")
add("K1473-24", "L72", "prose", "MATCH",
    "`|S ∩ p^⊥| = 1 + (q+1)(m−1) = 1 + 6·1 = 7`、`p ∉ S` のとき `m(q+1) = 12`",
    "own recompute + standard m-ovoid plane count; independent_verify",
    "")
add("K1473-25", "L73", "prose", "MATCH",
    "`q=3` の hemisystem（`m=2`）では同じ式が `{5, 8}` を与え、実測と一致する。",
    "own recompute on a W(3,3) hemisystem: 20 planes with 5 points, 20 with 8",
    "")
add("K1473-26", "L75", "prose", "MATCH",
    "「m-ovoid ⟹ 平面交差が 2 値」は Bamberg–Law–Penttila 2009 §4 で示されている",
    "research/experiments/m-ovoid-moment-sieve-20261201/independent_lit/lit.json claim A1 "
    "(BLP 2009 §4, immediately after Cor 4.5)",
    "BLP 2009 §4 states an m-ovoid is a set of type (m(q+1)-q, m(q+1)) w.r.t. planes",
    False)
add("K1473-27", "L76", "prose", "MATCH",
    "逆（2 値 ⟹ m-ovoid）は本項では主張しない。",
    "research/experiments/m-ovoid-moment-sieve-20261201/independent_lit/lit.json claim A2 "
    "(converse not stated in BLP; proof obligation)",
    "consistent with the literature artifact; the item correctly declines the converse",
    False)
add("K1473-28", "L77", "prose", "MATCH",
    "`S` の各点は `S` 内にちょうど 6 個の共線相手を持つ",
    "independent_verify collinear_partners_histogram {6:52}; own recompute",
    "")
add("K1473-29", "L78", "prose", "MATCH",
    "誘導共線グラフは 52 頂点 156 辺・6 正則・**三角形なし**",
    "independent_verify induced_graph; own recompute",
    "")
add("K1473-30", "L79", "prose", "MATCH",
    "直線 `L ↦ S ∩ L` は 156 本の直線と 156 本の辺の全単射",
    "independent_verify lines_to_edges; own recompute",
    "")
add("K1473-31", "L80", "prose", "MATCH",
    "グラフは内周 4・連結・二部でなく、強正則でもない",
    "independent_verify induced_graph (girth 4, connected, bipartite False, "
    "strongly_regular False); own recompute",
    "")
add("K1473-32", "L80", "prose", "MATCH",
    "非辺の共通隣接数は `0/1/2` が 528/504/138",
    "independent_verify mu_distribution {0:528,1:504,2:138}; own recompute",
    "528 = 684-156; sum 1170 = C(52,2)-156")
add("K1473-33", "L81-L82", "prose", "MATCH",
    "共通隣接数の総和 `n₂ = 138` ... `n₂/2 = 69` を数える流儀（標準）",
    "own recompute n2=138, standard 4-cycle subgraphs=69; independent_count "
    "four_cycles_convention_note",
    "the item explicitly disambiguates the two conventions; the orbit table uses 69")
add("K1473-34", "L81", "prose", "MATCH",
    "`D8`（位数 8）が自己同型群",
    "independent_verify aut_group_structure 'D8 (order 8)'; aut group order 8",
    "")
add("K1473-35", "L83-L84", "prose", "MATCH",
    "固定群は `PSp(4,5)`（位数 4,680,000）で位数 **4**（`Z/2 × Z/2`。`Sp(4,5)` では 8）、"
    "軌道サイズ **1,170,000**。`Sp(4,5)`（位数 9,360,000）では位数 8 で同じ軌道サイズ。",
    "independent_verify orbit_size 1,170,000; stabiliser 4 in PSp, 8 in Sp; "
    "independent_struct stabiliser_orders",
    "the 'Sp(4,5) では 8' clarification was added mid-audit; the values were already correct")
add("K1473-36", "L112", "prose", "MATCH",
    "`|Sp(4,5)| = 5^4·(5^2−1)·(5^4−1) = 9,360,000`",
    "own arithmetic: 625*24*624 = 9,360,000; /2 = 4,680,000",
    "projective order 4,680,000 is the companion value")
add("K1473-37", "L85", "prose", "MATCH",
    "クラス B の固定群は 12、軌道サイズ 780,000。",
    "independent_struct stabiliser_orders new_2ovoid_other_orbit=12; orbit 780,000",
    "9,360,000/12 = 780,000")
add("K1473-38", "L92", "prose", "MATCH",
    "`q` 偶数: `1 <= m <= q` のすべてが存在",
    "research/experiments/w35-2ovoid-20261201/independent_lit/LIT.md (CCEM 2008); "
    "independent_w34 (q=4: m=1..4 all exist)",
    "the parenthetical cites Cossidente–Culbert–Ebert–Marino 2008")
add("K1473-39", "L93-L98", "prose", "MATCH",
    "`q` 奇数: `m = 2` が存在し、したがってすべての偶数 `m` が存在する... 系 5.2 ... "
    "`q = 5` では 156 点が 3 個の互いに素な 52 点 2-ovoid に分割される。",
    "independent_lit/LIT.md (BLP Thm 5.1/Cor 5.2); independent_partition/result.json",
    "the q=5 partition is exhibited explicitly; secondary literature confirmed")
add("K1473-40", "L99-L100", "prose", "MATCH",
    "奇数 `m` のうち `(q+1)/2` 以外は、`m = 1` と `m = q` ... を除いて未解決（... 問い 9.3(a)）",
    "independent_lit/LIT.md (Question 9.3(a), Question 9.1)",
    "")
add("K1473-41", "L105", "prose", "MATCH",
    "系 5.2 が予言する「3 個の互いに素な 2-ovoid への分割」は本項で明示的に確認済み（下の「分類」節）。",
    "independent_partition/result.json and L136-L138 of the same item",
    "Fixed during the audit: at the start snapshot this line read '次段の確認課題とする' (old L102) "
    "and was MISMATCH M3; the third edit (ED164E) replaced it with the confirmed statement. "
    "The body L136-L138 exhibits S1, S2, S3 and independent_partition verifies the partition.")
add("K1473-42", "L112", "prose", "UNVERIFIABLE",
    "軌道サイズは `25,920/8` ではなく **1,170,000**",
    "no artifact contains 25,920/8; 25,920 = |PSp(4,3)|, a W(3,3) group order "
    "(K1471: 51,840/120 = 432)",
    "the 1,170,000 half is correct (9,360,000/8, 4,680,000/4); the rejected 25,920/8 is a "
    "stale W(3,3) figure with no W(3,5) artifact. The sentence is not false (it rejects the "
    "figure) but the fragment is stale.")
add("K1473-43", "L114", "prose", "MATCH",
    "5 点を固定した完全 DFS で **2,420 通りの完成**",
    "independent_struct second_2ovoid_search completions=2420",
    "")
add("K1473-44", "L114", "prose", "MATCH",
    "そのうち 5 個の新しい 2-ovoid を検証",
    "independent_struct new_sets_captured=5",
    "")
add("K1473-45", "L115-L117", "prose", "MATCH",
    "したがって **2-ovoid は少なくとも 2 個の `Sp(4,5)` 軌道を持つ**。",
    "independent_struct indices_in_same_orbit=[1], other=[0,2,3,4]; stabiliser 12; "
    "independent_orbits confirms three orbits",
    "the claim's 1 same / 4 different and fixed-group 12 are stated on L115-L116")
add("K1473-46", "L119", "prose", "MATCH",
    "`{0:684, 1:504, 2:138}`（保存したもの）対 `{0:720, 1:432, 2:174}`（別軌道）",
    "independent_struct invariants_compared; independent_orbits",
    "")
add("K1473-47", "L125", "prose", "MATCH",
    "W(3,5) の spread は存在する... ちょうど 300 個（全数）",
    "output/w35_spreads.json spreads=300; independent_struct spread census 300",
    "")
add("K1473-48", "L127-L128", "prose", "MATCH",
    "`W(3,5)` は GQ(2,4) 部分四角形を持たない（27 点・45 本の 3 点直線... order (4,2) も "
    "infeasible、(5,5) は feasible）",
    "independent_struct hypothesis (c) MILP: (2,4) infeasible, (4,2) infeasible, (5,5) feasible",
    "")
add("K1473-49", "L129", "prose", "MATCH",
    "`F_5^4` の 2 次元部分空間は 806 個で、156 個が等方（直線）、650 個が非等方。",
    "own recompute: 806 two-spaces, 156 isotropic, 650 non-isotropic",
    "")
add("K1473-50", "L130", "prose", "MATCH",
    "非等方 2-空間は 6 点を持つ（`q+1`）",
    "independent_struct (g); own recompute",
    "")
add("K1473-51", "L131", "prose", "MATCH",
    "`{0:88, 1:168, 2:138, 3:168, 4:88}`",
    "independent_verify two_space_intersections; own recompute",
    "")
add("K1473-52", "L132", "prose", "MATCH",
    "CIS(W(3,5)) = {0,2,3,4,6} は独立実装（MILP と完全 DFS）でも再確認された",
    "independent_cisfacts per_m; independent_gq",
    "")
add("K1473-53", "L136-L138", "prose", "MATCH",
    "BLP 2009 系 5.2 の分割が q=5 で実現する... S1, S2, S3 は互いに素で全 156 点を覆う（各 `{2:156}`）",
    "independent_partition/result.json: pairwise intersections 0, union 156, each {2:156}",
    "")
add("K1473-54", "L140", "prose", "MATCH",
    "S1, S2 = {0:684, 1:504, 2:138}、S3 = {0:780, 1:312, 2:234}",
    "independent_partition common_neighbour_histograms",
    "")
add("K1473-55", "L142", "prose", "MATCH",
    "`S1` に互いに素な 2-ovoid はちょうど 4 個、クラス B の 2-ovoid には 54 個。",
    "independent_partition complete_count.json (4, complete); "
    "complete_count_from_classB.json (54, complete)",
    "")
add("K1473-56", "L143", "prose", "MATCH",
    "分割の型も `(A,A,B)` と `(B,B,B)` の両方が存在する。",
    "independent_partition SUMMARY/examples.json (AAB and BBB explicit); classB census: "
    "(B,A,A)=26, (B,B,B)=28",
    "")
add("K1473-57", "L145", "prose", "MATCH",
    "PG(3,5) の非等方直線を含めると **520 個の 3 点共線**がある",
    "own recompute over all 806 two-spaces: sum C(|S∩L|,3) = 520",
    "")
add("K1473-58", "L147", "prose", "MATCH",
    "`Σ_π C(|S∩π|,3) = 52·C(7,3) + 104·C(12,3) = 24,700`",
    "own recompute: plane-histogram sum = 24,700",
    "")
add("K1473-59", "L148", "prose", "MATCH",
    "`21,580 + 6·520 = 24,700`（非共線 21,580 組は 1 平面、共線 520 組は 6 平面）",
    "own recompute: C(52,3)-520 = 21,580; 21,580+6*520 = 24,700",
    "")
add("K1473-60", "L152", "prose", "MATCH",
    "5^6 通りの出発配置",
    "research/experiments/w35-2ovoid-class-20261201/independent_count/count.c (5^6 = 15625 "
    "starts); SUMMARY.md",
    "")
add("K1473-61", "L153", "prose", "MATCH",
    "10,880,977 ノード、98 秒",
    "independent_count/result.json nodes=10880977, seconds=98.062",
    "")
add("K1473-62", "L153", "prose", "MATCH",
    "点推移性から全数は `3 × 1,650,000 = 4,950,000`",
    "independent_count total_count=1,650,000 through p; total_2ovoids_implied=4,950,000; "
    "second fixed point p=1 also 1,650,000",
    "")
add("K1473-63", "L155-L156", "prose", "MATCH",
    "独立な Python 実装が 200 スライスで",
    "independent_count python_crosscheck: n_starts=200, c_solutions=17930, "
    "python_solutions=17930, solution_sets_equal=True",
    "the same 17,930-set reproduction is stated on L156")
add("K1473-64", "L156", "prose", "MATCH",
    "`p=1` からの再実行も同じ 1,650,000 を与えた",
    "independent_count second_fixed_point_confirmation: fixed_point=1, total_count=1,650,000",
    "")
add("K1473-65", "L158", "prose", "MATCH",
    "1326 対のうち共線 156 対は常に 0",
    "C(52,2)=1326; 156 collinear pairs; own recompute triangle-free => adjacent pairs have 0 "
    "common neighbours",
    "")
add("K1473-66", "L168-L169", "prose", "MATCH",
    "保存した 2-ovoid のクラスは 2 番目（全数 1,950,000）で、既知の 2 軌道のサイズ "
    "1,170,000 と 780,000 の和にちょうど一致する。",
    "independent_count class_details[1] implied_total=1,950,000; independent_orbits "
    "orbit sizes 1,170,000 and 780,000",
    "1,170,000+780,000 = 1,950,000")
add("K1473-67", "L171", "prose", "MATCH",
    "文献には 2-ovoid の全数も分類も見当たらない",
    "research/experiments/m-ovoid-moment-sieve-20261201/independent_lit/LIT.md §2.2 and lit.json "
    "answers.a_52_7_12_classified_or_counted (search result; no count/classification found)",
    "absence claim bounded by the reachable literature; the item itself records the "
    "Bouyukliev risk at L175-L176")
add("K1473-68", "L172", "prose", "MATCH",
    "De Finis 1986 が Singer ovoid 2 個の",
    "research/experiments/m-ovoid-moment-sieve-20261201/independent_lit/LIT.md §2.1 and "
    "lit.json claim A4 (secondary via Innamorati–Zuanni 2018 §3; De Finis primary unread)",
    "the sentence continues '和として構成' on L173; confirmed as reported by IZ2018, primary "
    "source not read", False)
add("K1473-69", "L173", "prose", "MATCH",
    "Innamorati–Zuanni 2018 の admissible triple (7,12,52)",
    "research/experiments/m-ovoid-moment-sieve-20261201/independent_lit/lit.json claim A3 "
    "(IZ2018 Remark 3.3)",
    "", False)
add("K1473-70", "L174", "prose", "MATCH",
    "射影 2 重み符号 `[52,4,40]_5` とも同値",
    "research/experiments/m-ovoid-moment-sieve-20261201/independent_lit/lit.json claim A7 "
    "(Brouwer dictionary; [52,4] instantiation inferred)",
    "dictionary confirmed; the concrete [52,4,40]_5 parameter check is an inference recorded "
    "in the lit artifact", False)
add("K1473-71", "L175-L176", "prose", "UNVERIFIABLE",
    "Bouyukliev–Fack–Willems–Winne, DCC 41 (2006) の GF(5) 表が `[52,4,40]_5` の同値類を"
    "数えている可能性（未読）",
    "research/experiments/m-ovoid-moment-sieve-20261201/independent_lit/lit.json 'unread' "
    "list (HIGH risk, GF(5) tables unread)",
    "explicitly hedged as unread speculation; cannot be verified without the paper", False)
add("K1473-72", "L174", "prose", "MATCH",
    "新規なのは**全数・クラス・軌道**のデータであって対象ではない。",
    "research/experiments/m-ovoid-moment-sieve-20261201/independent_lit/lit.json verdict "
    "FactA: count 4,950,000 / >=5 classes / 5 orbits not found; existence/parameters classical",
    "novelty framing agrees with the literature-search artifact", False)
add("K1473-73", "L191-L193", "prose", "MATCH",
    "分離には `|Aut(Γ)|`（8 対 12）と隣接スペクトル（相異なる固有値 38 個 対 34 個）が要る。",
    "independent_orbits: stored distinct_eigenvalues 38, new3 34; Aut 8 vs 12",
    "")
add("K1473-74", "L196", "prose", "MATCH",
    "分布 `{0:720, …}` の 1,170,000 も `780,000 + 390,000` に分かれる。",
    "independent_count class totals + independent_orbits orbit sizes",
    "the preceding sentence gives 1,950,000 = 1,170,000 + 780,000 for the {0:684,...} class; "
    "both decompositions are arithmetic")
add("K1473-75", "L197", "prose", "MATCH",
    "`W(3,5)` の 2-ovoid は少なくとも 5 軌道",
    "independent_count class totals (residual 1,830,000 after the four listed sizes) + "
    "independent_orbits (3 explicit orbits)",
    "logical consequence: 1,170,000+780,000+780,000+390,000 = 3,120,000 < 4,950,000")
add("K1473-76", "L197-L198", "prose", "UNVERIFIABLE",
    "（1,170,000 / 780,000 / 780,000 / 390,000 / …）",
    "independent_count class_details[3]: 390,000 is the residual mass of class {0:732,...}, "
    "not a certified single orbit",
    "the 390,000 is a residual class total; it could split into several orbits. Only the "
    "existence of at least one further orbit follows.")
add("K1473-77", "L210", "prose", "MATCH",
    "1 点を通る数 `1,650,000` は**無条件の完全数え上げ**で確定している。",
    "independent_count total_count=1,650,000 (complete C enumeration); p=1 re-run same",
    "")
add("K1473-78", "L207 / L211", "prose", "MATCH",
    "対を通る数は上の恒等式から `330,000`（共線）",
    "arithmetic identity N*156/2340 = 330,000 (derived, not enumerated)",
    "the item explicitly labels it a prediction/identity")
add("K1473-79", "L208 / L211", "prose", "MATCH",
    "`594,000`（非共線）",
    "arithmetic identity N*1170/9750 = 594,000 (derived, not enumerated)",
    "")
add("K1473-80", "L212", "prose", "MATCH",
    "既知の 2 軌道（1,170,000 と 780,000）だけを数えた `130,000` と `234,000` は",
    "independent_count2 case_collinear=130,000, case_noncollinear=234,000; "
    "count_is_exact_for_known_orbits=True",
    "L213 adds 下界 (lower bound); the exact counts within the two known orbits are 130,000 / "
    "234,000")
add("K1473-81", "L214", "prose", "MATCH",
    "DPLL で 30M ノード/ケースの上限に達した",
    "independent_count2 dpll_status: node_cap_tested_per_case=30,000,000; "
    "exhaustive_enumeration_completed=False",
    "")
add("K1473-82", "L219-L220", "prose", "MATCH",
    "`W(3,7)` の 2-ovoid（100 点...）（128 シード中 93 成功、中央値 105,641 ステップ）",
    "research/experiments/w35-2ovoid-class-20261201/independent_w37_m2/result.json: size 100, "
    "seeds_tried 128, seeds_solved 93, median_steps_to_solve 105641",
    "")
add("K1473-83", "L220", "prose", "MATCH",
    "平面交差は `p ∈ S` で 9、`p ∉ S` で 16",
    "independent_w37_m2 hyperplane_identity_m2: sum 5700, n_planes 100/300",
    "L220-L221 give the sum 100*9+300*16 = 5,700 = 100*57; 9=1+8*1, 16=2*8, 57=1+8*7")
add("K1473-84", "L225", "prose", "MISMATCH",
    "`t = 3` の全数（何個の 3-ovoid があるか）は未確定（探索は下限のみ）。",
    "L228 of the same item; research/knowledge/items/K1476-w35-complete-movoid-census.md; "
    "research/experiments/m-ovoid-moment-sieve-20261201/independent_w35_m3/result.json",
    "The second mid-audit edit replaced the old L228 (stale 3-split) with a new sentence saying "
    "K1476 determined the total 605,800,000, so L225's '未確定' now directly contradicts L228. "
    "At the start snapshot L225 was consistent with the then-L221; the contradiction is new.")
add("K1473-85", "L226-L227", "prose", "MATCH",
    "`m = 2` の全数は 4,950,000 と確定したが、**軌道分解は未完成**",
    "independent_count 4,950,000; independent_orbits 3 orbits; arithmetic 1,170,000+780,000+780,000",
    "L227 adds '（少なくとも 5 軌道、既知の 3 軌道で 2,730,000）'")
add("K1473-86", "L228", "prose", "MATCH",
    "3-ovoid（78 点）の全数 605,800,000 とその軌道分解は未計算（K1476 で全数のみ確定）。",
    "research/knowledge/items/K1476-w35-complete-movoid-census.md; "
    "research/experiments/m-ovoid-moment-sieve-20261201/independent_w35_m3/result.json "
    "(total_through_p 302,900,000, implied_total 605,800,000, complete true, 128.36 s)",
    "this sentence replaced the stale 3-split limit (old L221) in the second mid-audit edit. "
    "The old sentence was MISMATCH M4 at the start snapshot; the replacement is supported by "
    "K1476, but the edit left L225 stale (K1473-84). The orbit decomposition is indeed not in "
    "K1476 (only the total).")

# --------------------------------------------------------------------------
# K1474
# --------------------------------------------------------------------------
add("K1474-01", "L34", "prose", "MATCH",
    "W(3,7) = GQ(7,7)（400 点、400 直線、各直線 8 点）",
    "independent_w37_m3/result.json board; independent_w37/result.json board",
    "")
add("K1474-02", "L34", "prose", "MATCH",
    "3-ovoid（150 点、全直線とちょうど 3 点）",
    "arithmetic m(q²+1) = 3*50 = 150; 3 points per line",
    "")
add("K1474-03", "L42-L45", "prose", "MATCH",
    "Bamberg–Law–Penttila ... 「larger characteristic では `W(3,q)` の 3-ovoid は存在しない」と"
    "**予想**し、**問い 9.1** ...",
    "research/experiments/w35-2ovoid-20261201/independent_lit/LIT.md (Question 9.1, "
    "conjecture); m-ovoid lit.json BLP2009 notes",
    "")
add("K1474-04", "L47-L48", "prose", "MATCH",
    "`q = 7` では既知の `m` は偶数（0,2,4,6,8）と `m=1,7` の非存在だけで、",
    "independent_lit; K1472 L186 (same status); BLP Thm 5.1/Cor 5.2",
    "L48 adds '**`m=3,5` だけが未解決**（`q+1 = 8` の補集合対）'")
add("K1474-05", "L52-L53", "prose", "MATCH",
    "`z = 2x − 1 ∈ {±1}^{400}` ... `Σ_{p∈L} z_p = 2m − 8`",
    "independent_w37_m3/result.json method; own derivation",
    "")
add("K1474-06", "L56", "prose", "MATCH",
    "`F(z) = Σ_L ( Σ_{p∈L} z_p − (2m−8) )²`",
    "independent_w37_m3/result.json method; SUMMARY.md",
    "")
add("K1474-07", "L64", "prose", "MATCH",
    "**272 シード**",
    "independent_w37_m3/result.json seeds_tried_m3=272; phase1 208 + phase2 64",
    "")
add("K1474-08", "L64", "prose", "MISMATCH",
    "- **272 シード・851,125,312 ステップ、すべて `F = 32` で停止。`F = 0` は 0 回。**",
    "independent_w37_m3/SUMMARY.md campaign table; phase1_seeds.txt + phase2_seeds.txt sums; "
    "result.json total_tabu_steps=985,125,312",
    "phase 1 = 506,991,808 steps and phase 2 = 344,012,800 steps (the two m=3 campaigns, 272 "
    "seeds) sum to 851,004,608, not 851,125,312. The m=5 campaign is 134,120,704, and "
    "851,004,608 + 134,120,704 = 985,125,312 (= the result.json total). The item's exact "
    "figures are inconsistent by 120,704 steps. The '851M' in the evidence field (L35) is a "
    "correct rounding; only the exact integer is wrong.")
add("K1474-09", "L65", "prose", "MATCH",
    "`m = 5` ... 64 シード",
    "independent_w37_m3/result.json seeds_tried_m5=64; m5_seeds.txt 64 lines",
    "")
add("K1474-10", "L65", "prose", "MATCH",
    "134M ステップ",
    "independent_w37_m3/SUMMARY.md: 134,120,704 steps; m5_seeds.txt sum",
    "rounded to 134M")
add("K1474-11", "L64-L65", "prose", "MATCH",
    "すべて `F = 32` で停止 ... すべて `F = 32`",
    "independent_w37_m3/result.json best_penalty=32; SUMMARY: min=median=max=32 for m=3 and m=5",
    "")
add("K1474-12", "L64", "prose", "MATCH",
    "`F = 0` は 0 回",
    "independent_w37_m3/result.json seeds_solved=0; total_tabu_steps positive",
    "")
add("K1474-13", "L69", "prose", "MATCH",
    "近接解 282 個",
    "independent_w37_m3/result.json near_miss 256+26=282; SUMMARY (272 seeds + 10 probe reruns)",
    "")
add("K1474-14", "L71", "prose", "MATCH",
    "392 本の直線はちょうど 3 点を含み、**残り 8 本がすべて 1 点 `p` を通る直線**に集中する",
    "independent_w37_m3/result.json line_histogram {3:392,4:8}/{2:8,3:392}; SUMMARY 282/282 "
    "concurrency check",
    "")
add("K1474-15", "L72", "prose", "MATCH",
    "256 個は `|S| = 151` で 8 本が 4 点（`p ∉ S`、`p^⊥` の点数 32）",
    "independent_w37_m3/result.json near_miss A_size_151 count=256, plane histogram 32:1, "
    "structure p not in S",
    "")
add("K1474-16", "L73", "prose", "MATCH",
    "26 個は `|S| = 149` で 8 本が 2 点（`p ∈ S`、`p^⊥` の点数 9）",
    "independent_w37_m3/result.json near_miss B_size_149 count=26, plane histogram 9:1, "
    "structure p in S",
    "")
add("K1474-17", "L74", "prose", "MATCH",
    "単一 flip の最小増分 `+24`",
    "independent_w37_m3/result.json local_minimality min_single_flip_delta_F=24",
    "")
add("K1474-18", "L74", "prose", "MATCH",
    "2-flip でも `+52`",
    "independent_w37_m3/result.json min_two_flip_delta_F=52",
    "")
add("K1474-19", "L78", "prose", "MATCH",
    "srg(400,56,6,8)",
    "independent_w37/result.json collinearity_graph SRG(400,56,6,8); own recompute",
    "the same line states the eigenvalues")
add("K1474-20", "L78", "prose", "MATCH",
    "固有値 `56¹, 6²²⁴, (−8)¹⁷⁵`",
    "independent_w37/result.json spectrum; own recompute multiplicities 1,224,175",
    "")
add("K1474-21", "L82", "prose", "MATCH",
    "F = (16/25)(|S| − 150)² + 56‖w₆‖²,      w₆ = E₆ x",
    "own exact numerical check on W(3,7): x=0 F=14400, x=1 F=40000, random n=147 F=2992; "
    "P6 idempotent with trace 224 (AUDIT §6)",
    "verified to floating-point precision; algebra gives the identity exactly")
add("K1474-22", "L85", "prose", "MATCH",
    "`F = 0` は `|S| = 150` と `w₆ = 0` を同時に要求する",
    "own algebra: both terms are nonnegative; K1474-21",
    "")
add("K1474-23", "L86", "prose", "MATCH",
    "近接解は `‖w₆‖² = 14/25` に位置する",
    "SUMMARY.md (|S|=149: ||w6||^2=0.56); arithmetic from F=32 and K1474-21: "
    "(16/25)(1)^2 + 56*(14/25) = 0.64+31.36 = 32",
    "")
add("K1474-24", "L87-L88", "prose", "MATCH",
    "平面交差は 2 値 `{17, 24}`（17 が 150 面、24 が 250 面、",
    "independent_w37_m3/result.json hypothetical_plane_histogram {17:150,24:250}",
    "L88 gives 150*17+250*24 = 8,550 = 150*57; conditional on a hypothetical 3-ovoid; "
    "formula 1+(q+1)(m-1)=17, m(q+1)=24")
add("K1474-25", "L88", "prose", "MATCH",
    "`150·17 + 250·24 = 8,550 = 150·57`",
    "own arithmetic: 2550+6000=8550; 150*57=8550",
    "")
add("K1474-26", "L107", "prose", "MATCH",
    "985M ステップの失敗",
    "independent_w37_m3/result.json total_tabu_steps=985,125,312",
    "this is the W(3,7) total only; the new W(3,9) section adds 768,000,000 more steps, so the "
    "limits section no longer states the item's total computational evidence (see S3)")
add("K1474-27", "L108", "prose", "MATCH",
    "完全 DFS（伝播つき）は 7.5M ノード/60 秒で上限に達し",
    "independent_w37_m3/result.json secondary_strategy m3_nodes_explored=7,471,104, "
    "m3_seconds=60.0",
    "")
add("K1474-28", "L111", "prose", "MATCH",
    "`W(3,7)` の 2-ovoid（100 点）と 4-ovoid（200 点）",
    "independent_w37_m2 (m=2, 100 points); independent_w37 (m=4, 200 points)",
    "")
add("K1474-29", "L35", "prose", "MATCH",
    "m=2 と m=4 は同じ手法で容易に構成でき（それぞれ 128 シード中 93、8/8 成功）",
    "independent_w37_m2 campaigns.m2 128/93; m4_sanity 8/8",
    "")
add("K1474-30", "L66", "prose", "MATCH",
    "同じ実装で `m = 2` は 128 シード中 93 成功、`m = 4` は 8/8 成功。",
    "independent_w37_m2 result",
    "duplicate of K1474-29 in the body; same evidence")
add("K1474-31", "L82", "prose", "MATCH",
    "`w₆ = E₆ x`",
    "SUMMARY.md notation; own P6 projector construction",
    "")
add("K1474-32", "L35", "prose", "MATCH",
    "m=3 で 272 シード・851M ステップ、m=5（補集合）で 64 シード・134M ステップ",
    "independent_w37_m3 result/SUMMARY; the rounded 851M/134M are correct",
    "the exact m=3 figure is handled in K1474-08")
add("K1474-33", "L34", "prose", "MATCH",
    "3-ovoid（150 点）... 2-ovoid（100 点）と 4-ovoid（200 点）",
    "arithmetic m*50; independent_w37/m2 certificates",
    "")
add("K1474-34", "L92", "prose", "MATCH",
    "同じタブー探索を `W(3,9)`（820 点、820 直線、各直線 10 点）の `m=3` に適用した:",
    "research/experiments/m-ovoid-moment-sieve-20261201/independent_w39/result.json board "
    "(820 points, 820 lines, 10 per line)",
    "added mid-audit; the evidence artifact is not in K1474's artifact list (see YAML warning)",
    False)
add("K1474-35", "L93", "prose", "MATCH",
    "128 シード × 6,000,000 ステップ = 768,000,000 ステップで **F=0 は 0 回**",
    "independent_w39/result.json: seeds_tried 128, steps_per_seed 6,000,000, "
    "total_tabu_steps 768,000,000, seeds_solved 0",
    "added mid-audit", False)
add("K1474-36", "L93", "prose", "MATCH",
    "**F=0 は 0 回**",
    "independent_w39/result.json seeds_solved=0",
    "added mid-audit", False)
add("K1474-37", "L94", "prose", "MATCH",
    "最良は **F=80**（6 シード）",
    "independent_w39/result.json best_penalty 80; penalty_distribution {'80':6}",
    "added mid-audit", False)
add("K1474-38", "L94", "prose", "MATCH",
    "対照は `m=5`（hemisystem）が 8/8",
    "independent_w39/result.json controls.m5_hemisystem seeds 8, solved 8, verified line "
    "histogram {5:820}, plane histogram {41:410, 50:410}",
    "added mid-audit", False)
add("K1474-39", "L94", "prose", "MATCH",
    "`m=4` が 8/8 で成功し",
    "independent_w39/result.json controls.m4_even_ovoid seeds 8, solved 8",
    "added mid-audit", False)
add("K1474-40", "L95", "prose", "MATCH",
    "`m=1` は F=576 で停止した",
    "independent_w39/result.json controls.m1_ovoid_floor 8 runs, all best_penalties 576",
    "added mid-audit", False)
add("K1474-41", "L97", "prose", "MATCH",
    "800 直線がちょうど 3 点、**20 直線が 4 点**（不足なし）",
    "independent_w39/result.json best_near_miss line_histogram {3:800,4:20}, "
    "wrong_k_histogram {4:20}, wrong_lines 20",
    "added mid-audit", False)
add("K1474-42", "L98-L99", "prose", "MATCH",
    "その 20 本は**共点でなく**、`S` の外にある非共線な 2 点（130 と 519）を通る 2 本の "
    "10 直線束の合併にちょうど一致する。",
    "independent_w39/result.json best_near_miss: common_points [], concurrent false, "
    "pencil_centers [130,519], pencil_centers_in_S [false,false], "
    "centers_pencils_cover_all_wrong_lines true, wrong_line_point_degree_histogram "
    "{1:160,2:10,10:2}",
    "added mid-audit; 'non-collinear' follows from the distinct centres and the pencil structure",
    False)
add("K1474-43", "L99", "prose", "MATCH",
    "単一 flip の最小増分 `+24` の厳密局所極小",
    "independent_w39/result.json best_near_miss min_unit_flip_delta 24, improving_unit_flips 0, "
    "strict_local_min true",
    "added mid-audit", False)
add("K1474-44", "L100", "prose", "MATCH",
    "3 つの独立的な近接解が同じ形をとるので**構造的な床**と考えられる。",
    "independent_w39/result.json top_near_misses has 3 entries (seeds 37,44,99), each with the "
    "same {3:800,4:20} shape and two pencil centres",
    "added mid-audit; 'independent' means different random seeds, and the 3 saved configs "
    "share the same shape",
    False)
add("K1474-45", "L102", "prose", "MATCH",
    "`q = 7` と `q = 9` の両方で同じ結論（見つからない）が得られたことは",
    "independent_w37_m3 (q=7, no solution) + independent_w39 (q=9, no solution)",
    "added mid-audit", False)

# --------------------------------------------------------------------------
# Quote verification
# --------------------------------------------------------------------------
def _norm(s: str) -> str:
    return re.sub(r"\s+", " ", s.replace("`", "").replace("**", "")).strip()


_texts = {iid: _norm((ROOT / rel).read_text(encoding="utf-8")) for iid, rel in ITEMS.items()}
quote_failures = []
for c in C:
    raw = c["quote"]
    if "..." in raw:
        c["quote_elided"] = True
        c["quote_verified"] = None
        continue
    parts = [p for p in raw.split(" ／ ") if p.strip()]
    ok = all(_norm(p) in _texts[c["item"]] for p in parts)
    c["quote_elided"] = False
    c["quote_verified"] = ok
    if not ok:
        quote_failures.append(c["id"])

# --------------------------------------------------------------------------
# Snapshots / summary
# --------------------------------------------------------------------------
def sha256(rel):
    h = hashlib.sha256()
    h.update((ROOT / rel).read_bytes())
    return h.hexdigest().upper()


snapshots = []
for iid, rel in ITEMS.items():
    p = ROOT / rel
    raw = p.read_bytes()
    end_hash = hashlib.sha256(raw).hexdigest().upper()
    start_hash, start_bytes, start_lines = START[iid]
    snapshots.append(dict(
        item=iid,
        path=rel,
        sha256_start=start_hash,
        bytes_start=start_bytes,
        lines_start=start_lines,
        sha256_end=end_hash,
        bytes_end=len(raw),
        lines_end=raw.decode("utf-8").count("\n") + (0 if raw.endswith(b"\n") else 1),
        changed=end_hash != start_hash,
    ))

for s in snapshots:
    s["sha256_observed"] = OBSERVED[s["item"]]
    if s["item"] == "K1473":
        s["change_note"] = (
            "Changed three times during the audit. First (mtime 20:36:57Z, 15852 bytes, 228 lines): "
            "+7 lines / +688 bytes — L75-L76 (BLP 2009 §4 direction is cited; the converse is "
            "explicitly not claimed) and L172-L176 (classicality of the 52-point (7,12) set: "
            "De Finis 1986, Innamorati–Zuanni 2018, [52,4,40]_5, and an unread Bouyukliev et al. "
            "DCC 41 (2006) risk note). Second (mtime 20:44:11Z, 15868 bytes, 228 lines): the "
            "L83-L84 clarification '（`Z/2 × Z/2`。`Sp(4,5)` では 8）' and the replacement of the "
            "stale L228 3-split sentence with the K1476 total claim '3-ovoid（78 点）の全数 "
            "605,800,000 ...'. Third (mtime 20:46:44Z, 15898 bytes, 228 lines): L105 rewritten "
            "from '次段の確認課題とする' to '本項で明示的に確認済み（下の「分類」節）', fixing the "
            "last stale 3-split statement. The L225 't=3 未確定' still contradicts the new L228."
        )
        s["sha256_observed_mid"] = OBSERVED["K1473"][1]
    elif s["item"] == "K1474":
        s["change_note"] = (
            "Changed during the audit (mtime 20:44:11Z, 6681 bytes, 112 lines): +15 lines / "
            "+980 bytes, adding the whole '## W(3,9) への拡張（同じ結論）' section at L90-L103 "
            "(820 points/lines, 128 seeds x 6,000,000 = 768,000,000 tabu steps, best F=80, "
            "controls, near-miss structure) and shifting the limits section to L105-L112. The "
            "exact 851,125,312 step count at L64 is unchanged and still wrong."
        )
        s["sha256_observed_mid"] = OBSERVED["K1474"][1]
    else:
        s["change_note"] = "Unchanged during the audit."

counts = {"claims_checked": len(C), "match": 0, "mismatch": 0, "unverifiable": 0}
for c in C:
    if c["cls"] == "MATCH":
        counts["match"] += 1
    elif c["cls"] == "MISMATCH":
        counts["mismatch"] += 1
    else:
        counts["unverifiable"] += 1

# --------------------------------------------------------------------------
# Internal consistency
# --------------------------------------------------------------------------
consistency = [
    dict(check="K1472 table rows vs claimed '20 盤'", verdict="FAIL",
         detail="19 data rows (13 trivial + 6 nontrivial); '20 盤' appears at L64, L129 and "
                "L184. W(3,5) is reported in prose (L162/L185) but has no row."),
    dict(check="K1472 rank + corank = v for every row", verdict="PASS",
         detail="19/19 rows satisfy rank+corank=v."),
    dict(check="K1472 number of counts entries = |CIS|", verdict="PASS",
         detail="18/18 fully numeric rows agree; W(3,7) is a partial row ('m=2,4 を構成'), "
                "not a count list."),
    dict(check="K1472 13 trivial + 6 nontrivial", verdict="PASS (table) / FAIL (prose)",
         detail="13+6=19 rows is consistent, but the L153 sentence says '6 盤' and then "
                "enumerates 7 names (including W(3,5), which is not a row)."),
    dict(check="K1472 closed forms vs table", verdict="PASS",
         detail="rank=1+q(q+1)^2/2 and corank=q(q^2+1)/2 reproduce 10/5, 25/15, 51/34, "
                "91/65, 225/175 for q=2,3,4,5,7."),
    dict(check="K1473 class table: totals = 3 x p-count; sums", verdict="PASS",
         detail="390k/1950k/1170k/1170k/270k sum to 4,950,000; p-counts 130k+650k+390k+390k+90k "
                "= 1,650,000; each total is 3x its p-count; each histogram sums to 1326."),
    dict(check="K1473 orbit sizes = |Sp(4,5)|/stabiliser", verdict="PASS",
         detail="9,360,000/8 = 1,170,000; 9,360,000/12 = 780,000; PSp: 4,680,000/4 = "
                "1,170,000, /6 = 780,000. Three explicit orbits sum to 2,730,000."),
    dict(check="K1473 point/pair identities", verdict="PASS",
         detail="N*52/156 = 1,650,000; N*156/2340 = 330,000; N*1170/9750 = 594,000; "
                "156+1170 = 1326 = C(52,2); 2340+9750 = 12,090 = C(156,2)."),
    dict(check="K1473 4-cycle convention", verdict="PASS",
         detail="n2=138 and standard subgraph count 69 are explicitly distinguished at L81-L82; "
                "the orbit table uses 69."),
    dict(check="K1473 limits vs body (3-partition)", verdict="PASS (resolved)",
         detail="L105 now says the partition is confirmed in this item (third edit, ED164E). "
                "This check was FAIL at the start snapshot (old L102) and is recorded as R1."),
    dict(check="K1473 t=3 total (L225 vs L228/K1476)", verdict="FAIL",
         detail="L225 says 't = 3 の全数 ... は未確定'; L228 (added in the second mid-audit "
                "edit) says the total is 605,800,000, determined by K1476 "
                "(independent_w35_m3: 302,900,000 through a point, complete). Only the orbit "
                "decomposition is uncomputed."),
    dict(check="K1474 seed/step arithmetic", verdict="FAIL",
         detail="272 m=3 seeds: phase1 506,991,808 + phase2 344,012,800 = 851,004,608; the body "
                "says 851,125,312. With m5=134,120,704 the artifact total is 985,125,312; the "
                "item's 851,125,312 + 134,120,704 = 985,246,016, which exceeds its own 985M."),
    dict(check="K1474 near-miss arithmetic", verdict="PASS",
         detail="256+26=282; 392+8=400; 150+250=400; 150*17+250*24=8,550=150*57; F=32 for both "
                "types (8 bad lines, each off by one: 4*8=32)."),
    dict(check="K1474 W(3,9) extension vs artifact", verdict="PASS",
         detail="all new W(3,9) numbers reproduce independent_w39/result.json: 820/820/10; "
                "128*6,000,000 = 768,000,000; seeds_solved 0; best F=80 with 6 seeds; m=5 8/8; "
                "m=4 8/8; m=1 F=576 (8 runs); near-miss {3:800,4:20}, non-concurrent, two "
                "10-line pencils at 130/519, min flip +24, 3 saved same-shape configs."),
    dict(check="K1474 limits vs total evidence", verdict="MINOR",
         detail="the limits still say '985M ステップの失敗' (the W(3,7) total) after the W(3,9) "
                "section added 768,000,000 steps; the item's total evidence is now ~1.75B steps. "
                "985M is not false for W(3,7), but the limits no longer summarize the item."),
    dict(check="K1474 spectral identity", verdict="PASS",
         detail="F=(16/25)(|S|-150)^2+56||w6||^2 verified numerically on W(3,7) for x=0, x=1 and "
                "a random 0/1 vector; P6 is idempotent with trace 224."),
]

# --------------------------------------------------------------------------
# Recomputations
# --------------------------------------------------------------------------
recomputations = [
    dict(name="doily CIS counts and rank",
         result="{0:1, 1:6, 2:6, 3:1}; rank 10, corank 5",
         method="exact DFS with unit propagation; srg(15,6,1,3) spectral multiplicities 1,9,5",
         status="PASS", matches=["K1472 L146", "K1472 L177"]),
    dict(name="W(3,3) CIS counts and rank",
         result="{0:1, 1:0, 2:432, 3:0, 4:1}; rank 25, corank 15",
         method="exact DFS with unit propagation; srg(40,12,2,4) spectral multiplicities 1,24,15",
         status="PASS", matches=["K1472 L147", "K1472 L178"]),
    dict(name="W(3,5) incidence rank",
         result="91 (corank 65)",
         method="srg(156,30,4,6); A^T A = A_coll + 6I verified exactly; eigenvalues 30,4,-6 "
                "with multiplicities 1,90,65; rank mod 1,000,003 and 65,521 = 91",
         status="PASS", matches=["K1472 L30/L185", "K1473 artifact note L36"]),
    dict(name="W(3,7) incidence rank",
         result="225 (corank 175)",
         method="srg(400,56,6,8); A^T A = A_coll + 8I verified exactly; eigenvalues 56,6,-8 "
                "with multiplicities 1,224,175; rank mod 1,000,003 and 65,521 = 225",
         status="PASS", matches=["K1472 L151", "K1474 L78"]),
    dict(name="stored W(3,5) 2-ovoid line histogram",
         result="{2:156}; complement size 104, {4:156}",
         method="own incidence rebuild from F_5^4 and the stored point list",
         status="PASS", matches=["K1473 L52-L53"]),
    dict(name="stored W(3,5) 2-ovoid plane histogram",
         result="{7:52, 12:104}; sum 52*31 = 1,612",
         method="all 156 planes (covectors up to scalar); unique radical r per plane; "
                "7 iff r in S verified 156/156",
         status="PASS", matches=["K1473 L68-L70"]),
    dict(name="W(3,3) hemisystem plane numbers",
         result="20 planes with 5 points, 20 with 8",
         method="exact DFS t=2 solution on W(3,3); all 40 planes; radical rule",
         status="PASS", matches=["K1473 L73"]),
    dict(name="collinear triples and third moment",
         result="520 collinear triples; 21,580 non-collinear; sum C(|S∩pi|,3) = 24,700",
         method="all 806 two-spaces of PG(3,5); all 156 planes; exact integer counts",
         status="PASS", matches=["K1473 L145-L148"]),
    dict(name="4-cycle convention",
         result="n2 = 138 pairs with 2 common neighbours; standard 4-cycle subgraphs = 69",
         method="induced collinearity graph on the stored 52-set: 52 vertices, 156 edges, "
                "6-regular, 0 triangles, connected, non-bipartite, not strongly regular",
         status="PASS", matches=["K1473 L80-L82", "K1473 L187-L189"]),
    dict(name="non-isotropic 2-space intersection distribution",
         result="806 two-spaces = 156 isotropic + 650 non-isotropic; {0:88,1:168,2:138,3:168,4:88}",
         method="own span enumeration and exact intersection counts",
         status="PASS", matches=["K1473 L129-L131"]),
    dict(name="W(3,7) spectral identity",
         result="F=(16/25)(|S|-150)^2+56||w6||^2 holds; P6 idempotent, trace 224",
         method="N N^T = A_coll+8I; P6=(A-56I)(A+8I)/(-700); x=0, x=1, random 0/1 vector",
         status="PASS", matches=["K1474 L82"]),
    dict(name="W(3,7) m=3 step split",
         result="m3 = 506,991,808 + 344,012,800 = 851,004,608; m5 = 134,120,704; total = 985,125,312",
         method="sum of the 'steps' column of phase1_seeds.txt, phase2_seeds.txt, m5_seeds.txt; "
                "cross-checked against result.json total_tabu_steps",
         status="FAIL (against K1474 L64)", matches=["K1474 L64", "K1474 L65"]),
    dict(name="K1472 closed forms",
         result="q=2:10/5, q=3:25/15, q=4:51/34, q=5:91/65, q=7:225/175",
         method="rank=1+q(q+1)^2/2; corank=q(q^2+1)/2; rank+corank=(q+1)(q^2+1)=v",
         status="PASS", matches=["K1472 L176"]),
    dict(name="cube t=2 solutions",
         result="exactly 2; both are the inscribed parity tetrahedra",
         method="12 coplanar 4-subsets of {0,1}^3; brute force over 2^8 subsets",
         status="PASS", matches=["K1472 L149", "K1472 L155"]),
    dict(name="K1472 table parse",
         result="19 data rows; 13 trivial + 6 nontrivial; rank+corank=v 19/19",
         method="markdown table parse of the item",
         status="FAIL (against the '20 盤' prose)", matches=["K1472 L129"]),
]

# --------------------------------------------------------------------------
# YAML
# --------------------------------------------------------------------------
yaml_report = {
    "K1472": dict(
        parse="ok", required="ok", kind_status="proposition/computed legal",
        topics="ok (geometry, statistics, maximum-safe, certificates)",
        relations="4/4 targets exist (K1470, K1471, K1365, K1466)",
        artifacts="13/13 paths exist", colon_space=0, duplicate_keys=0,
        duplicate_lines=0, markdown_links="none", errors=[], warnings=[]),
    "K1473": dict(
        parse="ok", required="ok", kind_status="computation/computed legal",
        topics="ok (geometry, certificates, statistics)",
        relations="3/3 targets exist (K1472, K1471, K1470)",
        artifacts="6/6 paths exist", colon_space=0, duplicate_keys=0,
        duplicate_lines=0, markdown_links="none", errors=[],
        warnings=[
            "Artifact note for cis_ranks.py says it builds the W(3,5) board and the exact-t DFS, "
            "but the committed script builds only doily, W(3,3) and 3x3 rook (no W(3,5)); the "
            "1,253 / 375,389 node counts appear only in w35-2ovoid-20261201/README.md.",
            "Artifact list does not cover the central new evidence (independent_count, "
            "independent_orbits, independent_partition, independent_w37_m2) nor the new "
            "literature source (m-ovoid-moment-sieve-20261201/independent_lit). The paths exist, "
            "but they are not declared as artifacts.",
            "Inline `output/w35_ovoid.json` (L49) and `output/w35_2ovoid_characterisation.json` "
            "(L68) are relative paths that do not resolve from the knowledge-item location; the "
            "artifact entries use the correct repo-relative paths.",
            "Body L228 cites K1476 (W(3,5) complete m-ovoid census) but K1476 is not in the "
            "relations list and its artifact "
            "(research/experiments/m-ovoid-moment-sieve-20261201/independent_w35_m3/result.json) "
            "is not in the artifacts list.",
        ]),
    "K1474": dict(
        parse="ok", required="ok", kind_status="computation/computed legal",
        topics="ok (geometry, search-methods, statistics, certificates)",
        relations="3/3 targets exist (K1472, K1473, K1470)",
        artifacts="4/4 paths exist", colon_space=0, duplicate_keys=0,
        duplicate_lines=0, markdown_links="none", errors=[],
        warnings=[
            "The mid-audit W(3,9) section (L90-L103) is supported by "
            "research/experiments/m-ovoid-moment-sieve-20261201/independent_w39/result.json and "
            "SUMMARY.md, but neither is in K1474's artifact list (all 4 listed paths still exist).",
        ]),
}

# --------------------------------------------------------------------------
# Findings
# --------------------------------------------------------------------------
findings = [
    dict(id="M1", item="K1472", severity="major", loc="L64 / L129 / L184",
         quote="および 20 盤での計算。 ／ ## 20 盤の実測 ／ 本項は 20 盤の計算で確定させた",
         detail="Table has 19 rows; W(3,5) has no row. Either the table is missing a row or "
                "the count must be 19."),
    dict(id="M2", item="K1472", severity="major", loc="L153",
         quote="非自明な 6 盤（doily・W(3,3)・W(3,4)・W(3,5)・3x3 rook・cube・W(3,7)）はすべて 2-設計でない。",
         detail="The parenthetical enumerates 7 names; '6 盤' matches the table's 6 nontrivial "
                "rows only if W(3,5) is removed."),
    dict(id="M3", item="K1473", severity="major", loc="L225",
         quote="`t = 3` の全数（何個の 3-ovoid があるか）は未確定（探索は下限のみ）。",
         detail="Contradicted by L228, added in the second mid-audit edit: '3-ovoid（78 点）の"
                "全数 605,800,000 ... （K1476 で全数のみ確定）'. K1476 and "
                "independent_w35_m3/result.json give the exact total 302,900,000 through a "
                "point -> 605,800,000. The edit fixed the old stale 3-split at L228 but left "
                "L225 stale; only the orbit decomposition remains uncomputed."),
    dict(id="M4", item="K1474", severity="major", loc="L64",
         quote="**272 シード・851,125,312 ステップ、すべて `F = 32` で停止。`F = 0` は 0 回。**",
         detail="The two m=3 campaigns sum to 851,004,608 steps; 851,125,312 is 120,704 too high "
                "and does not add up with the 985,125,312 total and the 134,120,704 m=5 count."),
    dict(id="U1", item="K1473", severity="minor", loc="L41 / L54 / L56",
         quote="1,253 ノード / 375,389 ノード / 約 114 秒",
         detail="Narrative-only in w35-2ovoid-20261201/README.md; no machine-readable node/time "
                "record; independent implementations report different counts."),
    dict(id="U2", item="K1473", severity="minor", loc="L112",
         quote="軌道サイズは `25,920/8` ではなく **1,170,000**",
         detail="25,920 is |PSp(4,3)| (a W(3,3) quantity); no W(3,5) artifact; the 1,170,000 "
                "half is correct."),
    dict(id="U3", item="K1473", severity="minor", loc="L197-L198",
         quote="（1,170,000 / 780,000 / 780,000 / 390,000 / …）",
         detail="390,000 is the residual mass of the {0:732,...} class, not a certified single "
                "orbit; 'at least 5 orbits' still follows."),
    dict(id="U4", item="K1473", severity="minor", loc="L175-L176",
         quote="Bouyukliev–Fack–Willems–Winne, DCC 41 (2006) の GF(5) 表が `[52,4,40]_5` の"
               "同値類を数えている可能性（未読）",
         detail="Explicitly unread speculation; cannot be verified without the paper."),
    dict(id="S1", item="K1472", severity="low", loc="L65",
         quote="2-設計でない doily（余階数 5）・W(3,3)（15）・3x3 rook（4）・2x2x2 cube（1）が非自明で",
         detail="Incomplete enumeration: W(3,4) (corank 34) is a nontrivial table row but is not "
                "mentioned in the evidence field; W(3,5) is also absent."),
    dict(id="S2", item="K1472", severity="low", loc="L176",
         quote="が成り立ち、閉じた形は `rank(A) = 1 + q(q+1)²/2`、`余階数 = q(q²+1)/2`。",
         detail="Sentence fragment: the subject is in the preceding code block, so the body "
                "sentence starts with 'が成り立ち'. Not a duplicated fragment, but a text defect."),
    dict(id="S3", item="K1474", severity="low", loc="L107 (and artifact list)",
         quote="985M ステップの失敗",
         detail="after the mid-audit W(3,9) section added 768,000,000 steps, the limits still "
                "quote only the W(3,7) 985M total (the item's total evidence is ~1.75B steps). "
                "The W(3,9) result.json/SUMMARY.md are also not in the artifact list."),
]

resolved = [
    dict(id="R1", item="K1473", loc="L105 (start snapshot old L102)",
         was="系 5.2 が予言する「3 個の互いに素な 2-ovoid への分割」は次段の確認課題とする。",
         now="系 5.2 が予言する「3 個の互いに素な 2-ovoid への分割」は本項で明示的に確認済み"
             "（下の「分類」節）。",
         note="Fixed in the third edit (ED164E, 05:46 JST). It was a MISMATCH finding (then "
              "labelled M3) in the start and mid snapshots; the body L136-L138 already "
              "exhibited the partition."),
    dict(id="R2", item="K1473", loc="L228 (start snapshot old L221)",
         was="BLP 2009 の系 5.2 が予言する「3 個の互いに素な 2-ovoid への分割」の明示的確認は未了。",
         now="3-ovoid（78 点）の全数 605,800,000 とその軌道分解は未計算（K1476 で全数のみ確定）。",
         note="Replaced in the second edit (35297D, 05:44 JST) by the K1476 total claim. The "
              "replacement is supported by K1476, but the edit left L225 stale (now M3)."),
]

audit = dict(
    audit=dict(
        title="Independent audit of K1472 / K1473 / K1474 against their artifacts",
        date="2026-12-01",
        timezone="Asia/Tokyo",
        root=".",
        scope="Numeric and structural claims in the three knowledge items, their table/prose "
              "consistency, independent recomputation of the cheap invariants, and the YAML "
              "schema/artifact/relation checks.",
        hard_rules=["no git command was run",
                    "no existing file was modified or deleted",
                    "all created files live under "
                    "research/experiments/m-ovoid-moment-sieve-20261201/independent_audit/"],
        note_on_changed_item="K1473 changed twice and K1474 once during the audit (see "
                             "snapshots). Verdicts refer to the final hashes; every added "
                             "passage was audited separately and is flagged "
                             "present_at_start=false.",
    ),
    snapshots=snapshots,
    summary=dict(
        claims_checked=counts["claims_checked"],
        match=counts["match"],
        mismatch=counts["mismatch"],
        unverifiable=counts["unverifiable"],
        mismatches=["K1472-20", "K1472-22", "K1473-84", "K1474-08"],
        unverifiable_ids=["K1473-16", "K1473-17", "K1473-18", "K1473-42", "K1473-71",
                          "K1473-76"],
        internal_consistency="FAIL (K1472 20-vs-19 rows and 6-vs-7 names; K1473 L225 calls the "
                             "t=3 total undetermined while L228 cites K1476's 605,800,000; "
                             "K1474's exact m=3 step count is 120,704 too high)",
        recomputation="PASS for every requested value (doily/W(3,3) CIS, W(3,5) rank 91, "
                      "W(3,7) rank 225, line/plane histograms, 520 collinear triples, "
                      "24,700 third moment, n2=138 vs standard 69); one artifact arithmetic "
                      "check FAILs against K1474's exact step count",
        yaml="PASS (0 schema errors for all three; 4 warnings for K1473 and 1 for K1474 "
             "concerning artifact coverage/notes/paths)",
        quote_check=dict(
            verified=sum(1 for c in C if c.get("quote_verified") is True),
            elided=sum(1 for c in C if c.get("quote_elided")),
            failures=quote_failures,
        ),
    ),
    claims=C,
    internal_consistency=dict(verdict="FAIL", checks=consistency),
    recomputations=recomputations,
    yaml=yaml_report,
    findings=findings,
    resolved_during_audit=resolved,
)

(HERE / "audit.json").write_text(
    json.dumps(audit, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

# --------------------------------------------------------------------------
# AUDIT.md
# --------------------------------------------------------------------------
def md_escape(s):
    return s.replace("|", "\\|").replace("\n", " ")


lines = []
lines.append("# Independent audit — K1472 / K1473 / K1474")
lines.append("")
lines.append("Audited 2026-12-01 (Asia/Tokyo). Scope: the three knowledge items in "
             "`research/knowledge/items/`, their tables and prose, their listed artifacts, "
             "and the certificates in the three experiment directories. No git command was "
             "run; no pre-existing file was modified. Every file created by this audit lives "
             "in `research/experiments/m-ovoid-moment-sieve-20261201/independent_audit/`.")
lines.append("")
lines.append("## 1. Snapshots")
lines.append("")
lines.append("| item | SHA-256 start | bytes/lines start | SHA-256 end | bytes/lines end | changed |")
lines.append("|---|---|---:|---|---:|---|")
for s in snapshots:
    lines.append(f"| {s['item']} | `{s['sha256_start']}` | {s['bytes_start']} / {s['lines_start']} | "
                 f"`{s['sha256_end']}` | {s['bytes_end']} / {s['lines_end']} | "
                 f"{'YES' if s['changed'] else 'no'} |")
lines.append("")
for s in snapshots:
    if s["changed"]:
        lines.append(f"**{s['item']} changed during the audit.** {s['change_note']}")
        lines.append("")
lines.append("Observed hash chains (start → later snapshots → final):")
lines.append("")
for s in snapshots:
    if len(s["sha256_observed"]) > 1:
        lines.append(f"- {s['item']}: " + " → ".join(f"`{h}`" for h in s["sha256_observed"]))
lines.append("")
lines.append("K1472 was unchanged throughout. K1473 changed three times (05:36, 05:44 and "
             "05:46 JST) and K1474 changed once (05:44 JST); all verdicts below refer to the "
             "final hashes. New passages are marked `present_at_start: false` in `audit.json` "
             "(K1473-26/27/68–72, K1474-34–45). Three of the four current MISMATCH claims were "
             "present at the start; K1473-84 became a mismatch mid-audit when the L228 replacement "
             "left L225 stale. The two stale 3-split statements (old L102/L221) were fixed during "
             "the audit and are recorded as R1/R2.")
lines.append("")
lines.append("## 2. Verdict summary")
lines.append("")
lines.append(f"- claims checked: **{counts['claims_checked']}** "
             f"(MATCH {counts['match']}, MISMATCH {counts['mismatch']}, "
             f"UNVERIFIABLE {counts['unverifiable']})")
lines.append("- mismatches: **4** (K1472-20, K1472-22, K1473-84, K1474-08)")
lines.append("- unverifiable: **6** (K1473-16, -17, -18, -42, -71, -76)")
lines.append("- internal consistency: **FAIL**")
lines.append("- independent recomputation: **PASS** for every requested value; one artifact "
             "arithmetic check FAILs against K1474's exact step count")
lines.append("- YAML: **PASS** (0 schema errors; 4 warnings for K1473, 1 for K1474)")
lines.append("")
lines.append("## 3. Mismatches (exact quotes)")
lines.append("")
for f in findings:
    if f["id"].startswith("M"):
        lines.append(f"### {f['id']} — {f['item']} {f['loc']} ({f['severity']})")
        lines.append("")
        lines.append("> " + f["quote"])
        lines.append("")
        lines.append(f["detail"])
        lines.append("")
lines.append("### Resolved during the audit")
lines.append("")
for r in resolved:
    lines.append(f"- **{r['id']} {r['item']} {r['loc']}** — was: > {r['was']}  ")
    lines.append(f"  now: > {r['now']}  ")
    lines.append(f"  {r['note']}")
lines.append("")
lines.append("## 4. Unverifiable claims")
lines.append("")
lines.append("| id | item | loc | quote | why |")
lines.append("|---|---|---|---|---|")
for f in findings:
    if f["id"].startswith("U"):
        lines.append(f"| {f['id']} | {f['item']} | {f['loc']} | {md_escape(f['quote'])} | "
                     f"{md_escape(f['detail'])} |")
lines.append("")
lines.append("U1 groups three related claims (K1473-16/17/18: the two node counts and the "
             "wall-clock time); the summary counts unverifiable claims by claim ID (6).")
lines.append("")
lines.append("## 5. Internal consistency")
lines.append("")
lines.append("| check | verdict | detail |")
lines.append("|---|---|---|")
for ch in consistency:
    lines.append(f"| {md_escape(ch['check'])} | {md_escape(ch['verdict'])} | "
                 f"{md_escape(ch['detail'])} |")
lines.append("")
lines.append("### 5.1 Verdict")
lines.append("")
lines.append("**FAIL.** The table/closed-form/class/orbit arithmetic is internally sound, but "
             "three independent consistency defects remain: (i) K1472 claims 20 measured boards "
             "while its table has 19 rows, and its '6 盤' sentence enumerates 7 names; (ii) "
             "K1473's limits call the t=3 total undetermined (L225) while L228 cites K1476's "
             "exact 605,800,000; (iii) K1474's exact m=3 step count (851,125,312) is 120,704 "
             "higher than the artifact sum (851,004,608) and does not add up with its own "
             "985,125,312 total and the 134,120,704 m=5 count.")
lines.append("")
lines.append("## 6. Independent recomputation")
lines.append("")
lines.append("Built from scratch (finite fields, symplectic polar spaces, exact DFS with unit "
             "propagation, exact rational/modular ranks, exact integer counts). The details are "
             "in `build_audit.py` and `audit.json`.")
lines.append("")
lines.append("| recomputation | result | status |")
lines.append("|---|---|---|")
for r in recomputations:
    lines.append(f"| {md_escape(r['name'])} | {md_escape(r['result'])} | {md_escape(r['status'])} |")
lines.append("")
lines.append("Key points: doily CIS = 1,6,6,1; W(3,3) CIS = 1,0,432,0,1; W(3,5) incidence rank "
             "= 91 (corank 65); W(3,7) incidence rank = 225 (corank 175); stored 2-ovoid line "
             "histogram {2:156}; plane histogram {7:52, 12:104} with 52·31 = 1,612; 520 "
             "collinear triples, 21,580 non-collinear, third moment 24,700; n2 = 138 pairs with "
             "two common neighbours, standard 4-cycle count 69. All of these reproduce the "
             "audited values.")
lines.append("")
lines.append("## 7. YAML")
lines.append("")
lines.append("| item | parse | required | kind/status | topics | relations | artifacts | "
             "colon-space | dup keys/lines | links |")
lines.append("|---|---|---|---|---|---|---|---|---|---|")
for iid, y in yaml_report.items():
    lines.append(f"| {iid} | {y['parse']} | {y['required']} | {y['kind_status']} | {y['topics']} | "
                 f"{y['relations']} | {y['artifacts']} | {y['colon_space']} | "
                 f"{y['duplicate_keys']}/{y['duplicate_lines']} | {y['markdown_links']} |")
lines.append("")
lines.append("`tools/knowledge/check.py` (run against the 6F2E K1473 snapshot) reported no error "
             "or warning mentioning K1472/K1473/K1474 (repository-wide: 1109 errors and 25 "
             "warnings, none mentioning these items). The later K1473/K1474 edits were body-only "
             "and the audit's own YAML checks pass on the final snapshots.")
lines.append("")
lines.append("Warnings:")
lines.append("")
for iid in ("K1473", "K1474"):
    for w in yaml_report[iid]["warnings"]:
        lines.append(f"- **{iid}**: {w}")
lines.append("")
lines.append("Verdict: **PASS** — 0 schema errors for all three items; the warnings concern "
             "artifact-note accuracy/coverage, not parseability or legality.")
lines.append("")
lines.append("## 8. Claim inventory")
lines.append("")
for iid in ("K1472", "K1473", "K1474"):
    sub = [c for c in C if c["id"].startswith(iid + "-")]
    lines.append(f"### {iid} ({len(sub)} claims)")
    lines.append("")
    lines.append("| id | loc | class | claim | evidence |")
    lines.append("|---|---|---|---|---|")
    for c in sub:
        q = c["quote"]
        if len(q) > 110:
            q = q[:107] + "..."
        lines.append(f"| {c['id']} | {c['loc']} | **{c['cls']}** | {md_escape(q)} | "
                     f"{md_escape(c['evidence'])} |")
    lines.append("")
lines.append("## 9. Additional observations (not counted as mismatches)")
lines.append("")
for f in findings:
    if f["id"].startswith("S"):
        lines.append(f"- **{f['id']} {f['item']} {f['loc']}** — {f['detail']}")
lines.append("")
lines.append("## 10. Reproduce")
lines.append("")
lines.append("```sh")
lines.append("python research/experiments/m-ovoid-moment-sieve-20261201/independent_audit/build_audit.py")
lines.append("```")
lines.append("")
lines.append("The script re-reads the three items, recomputes their SHA-256, and rewrites "
             "`AUDIT.md` and `audit.json` in this directory. It does not touch any other file.")
lines.append("")

(HERE / "AUDIT.md").write_text("\n".join(lines), encoding="utf-8")
print(f"claims={counts['claims_checked']} match={counts['match']} "
      f"mismatch={counts['mismatch']} unverifiable={counts['unverifiable']}")
for s in snapshots:
    print(s["item"], s["sha256_start"], "->", s["sha256_end"], "changed" if s["changed"] else "same")
