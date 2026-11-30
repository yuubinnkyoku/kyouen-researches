"""Build AUDIT.md and audit.json for the K1472 / K1473 consistency audit.

All verdicts are machine-counted here; quotes are verbatim substrings of the
audited item versions (K1472 569C4D8E..., K1473 843B0B3B...).
"""
from __future__ import annotations

import hashlib
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))

K1472 = "research/knowledge/items/K1472-constant-intersection-spectrum.md"
K1473 = "research/knowledge/items/K1473-w35-two-ovoid.md"
K1472_SHA = "569C4D8E900376502962C998760280B0AF5BD2BEDE943EAB03ABC3FC390FB9C6"
K1473_SHA_START = "A8ACBEBB48B3E42AA9FADCD261BB5470C17605CF8D5782D032554AE55F7A1766"
K1473_SHA_MID = "843B0B3B815DDB06E0D13A84467A671F9C02460F329A1FEEE52B26E5CC60A6E0"
K1473_SHA_END = "BF8EA9B0407163E5933AA9C15EC9FBD00BB313C32B67006B341DE09B6D5F31BE"

MATCH, MISMATCH, UNVER = "MATCH", "MISMATCH", "UNVERIFIABLE"

# (id, item, line(s), quote, assertion, verdict, severity, evidence)
CLAIMS = [
    # ---------------- K1472: front matter / artifacts ----------------
    ("K1472-01", "K1472", "L14", "|S| <= s·b/r、等号は全ブロックがちょうど s 点",
     "ceiling lemma form", MATCH, "info", "K1470; K1472 L83-89"),
    ("K1472-02", "K1472", "L17", "W(3,3) の t=2（432 個のヘミシステム）",
     "432 labelled hemisystems", MATCH, "info",
     "independent_gq/result.json W(3,3) counts.2=432; cis_ranks.json; own GF(2)-kernel count 432"),
    ("K1472-03", "K1472", "L30", "doily・W(3,3)・W(3,5) の rank と余階数（10/25/91、5/15/65）",
     "six rank/corank values", MATCH, "info",
     "independent_gq/result.json: rank_A 10/25/91, corank 5/15/65; own modular ranks agree"),
    ("K1472-04", "K1472", "L36", "小盤 7 種の定値交差集合の完全列挙",
     "7 small boards", MATCH, "info", "output/cis_small_boards.json has 7 boards"),
    ("K1472-05", "K1472", "L48", "W(3,4) の完全な CIS（1, 120, 28,800, 28,800, 120, 1）と rank 51・余階数 34",
     "W(3,4) spectrum + rank/corank", MATCH, "info",
     "independent_w34/result.json (complete DFS); own m=0/1/4/5 = 1/120/120/1; own rank 51, corank 34"),
    ("K1472-06", "K1472", "L51", "4-ovoid（200 点、全 400 直線ちょうど 4 点）… rank 225・余階数 175",
     "W(3,7) 4-ovoid + rank", MATCH, "info",
     "independent_w37/result.json; own rank 225 / corank 175 (mod p and spectral)"),
    ("K1472-07", "K1472", "L54", "3 つの証明（判定条件・設計障害・GQ の余階数）と 7 盤の数値照合（不一致 0）",
     "THEORY.md structure + zero discrepancies", MATCH, "info",
     "independent_theory/THEORY.md §1-§4; theory_check.json discrepancies=[]"),
    ("K1472-08", "K1472", "L57", "W_24 の rank 24（フルランク）と、モーメントによる t=1..7 の排除",
     "W_24 rank and moment exclusion", MATCH, "info",
     "independent_w24/result.json (rank_A 24, counts t=1..7 = 0); own board parse rank 24"),
    ("K1472-09", "K1472", "L60", "W_22 と W_23 の自明スペクトル", MATCH, "info",
     "independent_w2223/result.json; own board ranks 22 / 23"),
    ("K1472-10", "K1472", "L63", "W_11（4-(11,5,1)）・W_12（S(5,6,12)）・AG(3,2)・AG(4,2) の自明スペクトル",
     "four design boards", MATCH, "info",
     "own parse of design-kyouen-witt-20261125/output/board_{w11,w12,ag32,ag42}.txt: 11,66,5; 12,132,6; 8,14,4; 16,140,4 all 2-designs, rank = v"),
    ("K1472-11", "K1472", "L64", "および 19 盤での計算", "19 boards measured", MISMATCH, "major",
     "own table parse: 19 rows but 20 boards (W(3,5) reported at L162/L186 with no row); 13+6=19 rows, 13+5=18 in prose"),
    # ---------------- K1472: evidence line ----------------
    ("K1472-12", "K1472", "L65", "…の 11 盤と M(3)・M(5) が CIS = {0, k}（計 13 盤、すべて 2-設計）",
     "13 trivial boards", MATCH, "info", "table rows 133-145 (13 rows, design=yes)"),
    ("K1472-13", "K1472", "L65", "2-設計でない doily（余階数 5）・W(3,3)（15）・3x3 rook（4）・2x2x2 cube（1）が非自明",
     "enumeration of nontrivial boards", MISMATCH, "major",
     "table has 6 nontrivial rows (doily, W(3,3), 3x3 rook, cube, W(3,4) corank 34, W(3,7) corank 175); W(3,4) omitted"),
    ("K1472-14", "K1472", "L65", "W(3,7) は rank 225・余階数 175 で m=4 を構成済み", MATCH, "info",
     "independent_w37; own rank 225"),
    ("K1472-15", "K1472", "L65", "W(3,3) の余階数 15 は共線グラフの固有値 −4 の重複度に一致", MATCH, "info",
     "independent_gq W(3,3): eigenvalue_minus_k_multiplicity 15; own spectrum 12, 2^24, (-4)^15"),
    # ---------------- K1472: theory ----------------
    ("K1472-16", "K1472", "L78-89", "常に {0, k} ⊆ CIS / K(s) = s·b/r が達成される ⟺ s ∈ CIS(盤)",
     "trivial elements + ceiling equivalence", MATCH, "info", "THEORY.md §1"),
    ("K1472-17", "K1472", "L95-106", "A^T A = (r − λ) I + λ J … 系: 2-設計（λ < r）の CIS は常に {0, k}",
     "2-design obstruction", MATCH, "info",
     "THEORY.md §2; own ranks = v for all 13 2-design rows (rank_mod_p)"),
    ("K1472-18", "K1472", "L102", "固有値 r − λ > 0 と r − λ + λv = rk > 0", "eigenvalue arithmetic",
     MATCH, "info", "r − λ + λv = r + λ(v−1) = r + r(k−1) = rk for 2-designs"),
    ("K1472-19", "K1472", "L108-109", "Steiner 系 S(t,k,v)（t >= 2）、射影平面、アフィン平面、Witt 設計、反転平面、AG(3,2)/AG(4,2)",
     "class of 2-design boards", MATCH, "info", "own λ-constancy + rank=v for all of them"),
    ("K1472-20", "K1472", "L120", "λ_j · C(|S|, j) = b · C(t, j)", "moment equations", MATCH, "info",
     "THEORY.md §2"),
    ("K1472-21", "K1472", "L123-124", "射影平面は q+1 | t から、アフィン平面は 2 点モーメントから t = q",
     "projective/affine plane argument", MATCH, "info",
     "gcd(q+1, q^2+q+1)=1; affine moment verified for q=2,3 (t=q) and parse of AG(2,4), AG(2,5)"),
    ("K1472-22", "K1472", "L125", "j=2 が 66t = 528、j=3 が 32t² − 285t + 232 = 0 を与え、解は t = 0, 8 のみ",
     "W_24 moment equations", MATCH, "info",
     "own derivation: 66t(t−8)=0; 32t²−285t+232=(t−8)(32t−29); independent_w24 moment table"),
    ("K1472-23", "K1472", "L126-127", "j=1 が t=1,2,4,5 を落とし … 77·C(3,2) = 231 ≠ 5·C(11,2) = 275",
     "W_22 moment exclusion", MATCH, "info", "independent_w2223 moment_check (excluded_by moment1/moment2)"),
    # ---------------- K1472: the 19 table rows ----------------
    ("K1472-R01", "K1472", "L133", "| PG(2,2) | 7 | 7 | 3 | yes | 7 | 0 | {0,3} | 1, 1 |", "row", MATCH, "info",
     "own board: v=7,b=7,k=3,rank 7,CIS {0,3}; independent_planes"),
    ("K1472-R02", "K1472", "L134", "| PG(2,3) | 13 | 13 | 4 | yes | 13 | 0 | {0,4} | 1, 1 |", "row", MATCH, "info",
     "own board: 13,13,4,rank 13,{0,4}"),
    ("K1472-R03", "K1472", "L135", "| AG(2,2) | 4 | 6 | 2 | yes | 4 | 0 | {0,2} | 1, 1 |", "row", MATCH, "info",
     "own board: 4,6,2,rank 4,{0,2}"),
    ("K1472-R04", "K1472", "L136", "| AG(2,3) | 9 | 12 | 3 | yes | 9 | 0 | {0,3} | 1, 1 |", "row", MATCH, "info",
     "own board: 9,12,3,rank 9,{0,3}"),
    ("K1472-R05", "K1472", "L137", "| AG(3,2) 4 点 | 8 | 14 | 4 | yes | 8 | 0 | {0,4} | 1, 1 |", "row", MATCH, "info",
     "own board: 8,14,4,rank 8,{0,4}"),
    ("K1472-R06", "K1472", "L138", "| AG(4,2) 4 点 | 16 | 140 | 4 | yes | 16 | 0 | {0,4} | 1, 1 |", "row", MATCH, "info",
     "own board: 16,140,4,rank 16,{0,4}"),
    ("K1472-R07", "K1472", "L139", "| W_11 = 4-(11,5,1) | 11 | 66 | 5 | yes | 11 | 0 | {0,5} | 1, 1 |", "row", MATCH, "info",
     "own parse board_w11.txt: 11,66,5,r=30,λ=12,rank 11"),
    ("K1472-R08", "K1472", "L140", "| W_12 = S(5,6,12) | 12 | 132 | 6 | yes | 12 | 0 | {0,6} | 1, 1 |", "row", MATCH, "info",
     "own parse board_w12.txt: 12,132,6,r=66,λ=30,rank 12"),
    ("K1472-R09", "K1472", "L141", "| W_22 = S(3,6,22) | 22 | 77 | 6 | yes | 22 | 0 | {0,6} | 1, 1 |", "row", MATCH, "info",
     "own parse board_w22.txt: 22,77,6,r=21,λ=5,rank 22"),
    ("K1472-R10", "K1472", "L142", "| W_23 = S(4,7,23) | 23 | 253 | 7 | yes | 23 | 0 | {0,7} | 1, 1 |", "row", MATCH, "info",
     "own parse board_w23.txt: 23,253,7,r=77,λ=21,rank 23"),
    ("K1472-R11", "K1472", "L143", "| W_24 = S(5,8,24) | 24 | 759 | 8 | yes | 24 | 0 | {0,8} | 1, 1 |", "row", MATCH, "info",
     "own parse board_w24.txt: 24,759,8,r=253,λ=77,rank 24"),
    ("K1472-R12", "K1472", "L144", "| M(3) 反転平面 | 10 | 30 | 4 | yes | 10 | 0 | {0,4} | 1, 1 |", "row", MATCH, "info",
     "independent_misc/result.json (v=10,b=30,k=4,r=12,λ2=4,rank 10, spectrum {0,4})"),
    ("K1472-R13", "K1472", "L145", "| M(5) 反転平面 | 26 | 130 | 6 | yes | 26 | 0 | {0,6} | 1, 1 |", "row", MATCH, "info",
     "independent_misc/result.json (26,130,6,r=30,λ2=6,rank 26)"),
    ("K1472-R14", "K1472", "L146", "| doily GQ(2,2) | 15 | 15 | 3 | no | 10 | **5** | {0,1,2,3} | 1, 6, 6, 1 |", "row",
     MATCH, "info", "own enumeration 1,6,6,1; own rank 10; brute force agrees"),
    ("K1472-R15", "K1472", "L147", "| W(3,3) | 40 | 40 | 4 | no | 25 | **15** | {0,2,4} | 1, 432, 1 |", "row", MATCH, "info",
     "own enumeration 1,0,432,0,1; own rank 25; GF(2)-kernel method 432"),
    ("K1472-R16", "K1472", "L148", "| 3x3 rook | 9 | 6 | 3 | no | 5 | **4** | {0,1,2,3} | 1, 6, 6, 1 |", "row", MATCH, "info",
     "own board: rank 5, λ {1:18, 0:18} (not a 2-design), CIS {0,1,2,3} 1,6,6,1"),
    ("K1472-R17", "K1472", "L149", "| 2x2x2 cube（12 面相平面） | 8 | 12 | 4 | no | 7 | **1** | {0,2,4} | 1, 2, 1 |", "row",
     MATCH, "info", "own board: rank 7, λ {3:16, 2:12}, CIS 1,0,2,0,1"),
    ("K1472-R18", "K1472", "L150", "| W(3,4) | 85 | 85 | 5 | no | 51 | **34** | {0,1,2,3,4,5} | 1, 120, 28,800, 28,800, 120, 1 |",
     "row", MATCH, "info",
     "independent_w34 (counts, complete DFS); own rank 51 / corank 34; own m=0/1/4/5 = 1/120/120/1"),
    ("K1472-R19", "K1472", "L151", "| W(3,7)（部分） | 400 | 400 | 8 | no | 225 | **175** | ⊇ {0,4,8} | m=4 を構成 |",
     "row", MISMATCH, "major",
     "rank/corank/build part MATCH (independent_w37; own 225/175) but CIS cell is stale: m=2 and m=6 are published (BLT 2009 Thm 5.1/Cor 5.2; LIT spectrum_W3q.q7.even_family [2,6]; K1473 L90)"),
    ("K1472-24", "K1472", "L153", "CIS が自明な 13 盤はすべて 2-設計。非自明な 5 盤（doily・W(3,3)・3x3 rook・cube・W(3,7)）はすべて 2-設計でない。",
     "trivial/nontrivial split", MISMATCH, "major",
     "own table parse: 13 trivial yes, 6 nontrivial (W(3,4) missing from the list); 13+5=18 != 19"),
    ("K1472-25", "K1472", "L155", "立方体盤（面と対角面の 12 枚）の t=2 はちょうど 2 個で、立方体に内接する 2 個の正四面体",
     "cube t=2 count", MATCH, "info", "own enumeration count 2"),
    ("K1472-26", "K1472", "L156", "AG(3,2) の 14 枚（アフィン平面）に増やすと rank が 7 から 8 に上がり、この 2 個が消えて CIS = {0,4}",
     "cube -> AG(3,2)", MATCH, "info", "own: cube rank 7, AG(3,2) rank 8, t=2 count 0, CIS {0,4}"),
    ("K1472-27", "K1472", "L157", "W(3,3) は t=1 と t=3 が落ちる", MATCH, "info", "own counts t=1:0, t=3:0"),
    ("K1472-28", "K1472", "L160-165", "q の偶奇で CIS の形が決まる … W(3,4) では個数まで完全に決まった（1, 120, 28,800, 28,800, 120, 1、m ↔ 5−m 対称）",
     "parity law + W(3,4) counts", MISMATCH, "major",
     "counts MATCH (independent_w34) but the parity law is an unhedged generalisation: for q=7 m=3,5 are open (independent_lit/lit.json spectrum_W3q.q7.open=[3,5]; BLT Q9.1/Q9.3(a)); verified only for q=2,3,4,5"),
    ("K1472-29", "K1472", "L169-170", "A A^T = A_coll + (q+1)I なので", "rank identity", MISMATCH, "low",
     "THEORY.md proves A^T A = A_coll + (q+1)I; A A^T = A_line + (q+1)I, equal only through a duality (THEORY.md L263-266)"),
    ("K1472-30", "K1472", "L173-174", "余階数(A) = 共線グラフの固有値 −(q+1) の重複度", MATCH, "info",
     "THEORY.md §3; own spectra"),
    ("K1472-31", "K1472", "L176-177", "が成り立ち、閉じた形は ／ が成り立ち、閉じた形は `rank(A) = 1 + q(q+1)²/2`、`余階数 = q(q²+1)/2`。",
     "duplicated fragment + closed forms", MISMATCH, "major",
     "closed forms MATCH for q=2,3,4,5,7 (own check) but the line starts with a duplicated dangling fragment 'が成り立ち、閉じた形は' (text corruption)"),
    ("K1472-32", "K1472", "L178-179", "doily（srg(15,6,1,3)、固有値 6, 1⁹, (−3)⁵）で 5、W(3,3)（srg(40,12,2,4)、固有値 12, 2²⁴, (−4)¹⁵）で 15",
     "spectra and coranks", MATCH, "info", "own spectra: 6,1,-3 mult 1,9,5; 12,2,-4 mult 1,24,15"),
    ("K1472-33", "K1472", "L180", "W(3,3) の 15 次元核が 432 個のヘミシステムを運んでいる", MATCH, "info",
     "own corank 15; 432 hemisystems"),
    ("K1472-34", "K1472", "L185", "本項は 19 盤の計算で確定させた", "19 boards", MISMATCH, "major",
     "same as K1472-11: 20 boards are reported"),
    ("K1472-35", "K1472", "L186", "W(3,5) は CIS = {0,2,3,4,6}（t=1,5 が空）。偶数 m は Bamberg–Law–Penttila 2009 定理 5.1、m=3 は CCE-M 2008 の hemisystem による。",
     "W(3,5) spectrum + attribution", MISMATCH, "major",
     "spectrum MATCH (independent_cisfacts {0,2,3,4,6}; lit.json q5); attribution incomplete: Thm 5.1 gives m=2 only and Cor 5.2 is not cited, yet '偶数 m' is attributed to Thm 5.1 (lit.json C5/C6)"),
    ("K1472-36", "K1472", "L187", "W(3,7) は m=4（200 点）を構成済みで CIS ⊇ {0,4,8}。m=2,3,5,6 は未決。",
     "W(3,7) status", MISMATCH, "major",
     "m=2 and m=6 are resolved (BLT 2009 Thm 5.1 + Cor 5.2; lit.json q7.even_family=[2,6]; K1473 L90 'すべての偶数 m が存在する') so CIS ⊇ {0,2,4,6,8} and only m=3,5 are open"),
    ("K1472-37", "K1472", "L188-189", "175 次元の (−8) 固有空間 … ペナルティ `Σ_L (Σ z_p + 8−2m)²` の最小化（m=4 では最大カット相当）",
     "W(3,7) method", MATCH, "info",
     "independent_w37 spectrum -8 mult 175; penalty equals 4·sum(|L∩S|-m)^2 (constant factor only)"),
    ("K1472-38", "K1472", "L191", "2-設計の障害定理は λ < r を仮定する（自明な設計では λ = r で CIS は {0,k} のまま）",
     "side condition", MATCH, "info", "λ = r forces k = v (complete board), CIS = {0,v}"),
    # ---------------- K1473 ----------------
    ("K1473-01", "K1473", "L3", "W(3,5) に 2-ovoid（52 点、全 156 直線とちょうど 2 点で交わる）を構成 — CIS(W(3,5)) = {0,2,3,4,6}",
     "title", MATCH, "info", "own verification of the stored set; independent_cisfacts"),
    ("K1473-02", "K1473", "L17", "W(3,3) の m=2（一意な m-ovoid）", "uniqueness wording", MISMATCH, "low",
     "W(3,3) has 432 labelled 2-ovoids in one PSp(4,3)-orbit (K1471 L47 '432 個 = 216 相補対 = 1 類'; K1472 L147) — '一意' holds only up to equivalence"),
    ("K1473-03", "K1473", "L20", "GQ の天井補題（|S| <= s(q^2+1)、等号は全直線がちょうど s 点）", MATCH, "info",
     "K1470; s(q^2+1) = s·b/r"),
    ("K1473-04", "K1473", "L24", "Bamberg–Law–Penttila 2009 定理 5.1・系 5.2（奇 q の 2-ovoid）と CCE-M 2008 の整理",
     "BLP attribution", MATCH, "info", "lit.json C5 (Thm 5.1), C6 (Cor 5.2)"),
    ("K1473-05", "K1473", "L27", "直線交差ヒストグラム {2:156}", MATCH, "info", "own verification of w35_ovoid.json"),
    ("K1473-06", "K1473", "L30", "7 が 52 面、12 が 104 面）と内部共線次数 6・誘導グラフ 52 頂点 156 辺", MATCH, "info",
     "own plane histogram {7:52, 12:104}; collinear partner histogram {6:52}"),
    ("K1473-07", "K1473", "L36", "W(3,5) の rank 91・余階数 65 = 固有値 −6 の重複度、t=1 が空、t=2,3,4 に解あり",
     MATCH, "info", "independent_gq; own rank 91 / corank 65"),
    ("K1473-08", "K1473", "L39", "78 点の 3-ovoid（各直線ちょうど 3 点）を MILP で構成した独立実装", MATCH, "info",
     "w33-hemisystem-20261201/independent_q5/result.json (size 78, line check {3:156})"),
    ("K1473-09", "K1473", "L40", "156 点、156 直線、各直線 6 点 … m=2（52 点）と m=4（104 点）", MATCH, "info",
     "own board"),
    ("K1473-10", "K1473", "L41", "t=1 は 1,253 ノードで 0 解 … t=2 は 375,389 ノードで解を 1 個",
     "process numbers", MATCH, "info",
     "w35-2ovoid-20261201/independent_audit/dfs_replication.json (1,253 / 375,389 / 1 solution, 117.3 s); independent_gq t=1 exact 0; note: K1473 itself stores no log of these runs"),
    ("K1473-11", "K1473", "L49", "を構成した（`output/w35_ovoid.json`）", "relative path", MISMATCH, "low",
     "w35-2ovoid-20261201/output/ contains only w35_2ovoid_characterisation.json; the file lives in cis-constant-intersection-20261201/output/w35_ovoid.json (artifact list is correct)"),
    ("K1473-12", "K1473", "L51", "`52 = 2·(5²+1)`（天井 `m(q²+1)` の `m=2`）", MATCH, "info", "arithmetic; own size 52"),
    ("K1473-13", "K1473", "L52", "`{2: 156}`（全直線がちょうど 2 点）", MATCH, "info", "own histogram {2:156}"),
    ("K1473-14", "K1473", "L53", "補集合はサイズ 104 で各直線とちょうど 4 点", MATCH, "info", "own complement {4:156}, size 104"),
    ("K1473-15", "K1473", "L54", "単位伝播つき DFS、375,389 ノード、約 114 秒", MATCH, "info",
     "dfs_replication.json 375,389 nodes / 117.28 s (≈114 s); the exact original timing is not stored"),
    ("K1473-16", "K1473", "L56", "t = 1（サイズ 26 の ovoid）は 1,253 ノードで 0 解", MATCH, "info",
     "dfs_replication.json; independent_cisfacts m=1 exhaustive 0"),
    ("K1473-17", "K1473", "L60", "CIS(W(3,5)) = {0, 2, 3, 4, 6}", MATCH, "info",
     "independent_cisfacts (MILP + exhaustive for m=1,5); lit.json q5"),
    ("K1473-18", "K1473", "L63", "`t=5` は `t=1` の補集合なので空", MATCH, "info", "complement symmetry; independent_cisfacts m=5 infeasible"),
    ("K1473-19", "K1473", "L67-69", "156 平面 … 52 平面が 7 点、104 平面が 12 点 … 52·31 = 1,612 = 52·7 + 104·12",
     MATCH, "info", "own: 156 planes of 31 points, histogram {7:52, 12:104}, sum 1,612"),
    ("K1473-20", "K1473", "L70", "平面 H の根基は 1 点 r で、|S ∩ H| = 7 ⟺ r ∈ S", MATCH, "info",
     "own plane_histogram_by_radical {radical_in_S: {7:52}, radical_not_in_S: {12:104}}"),
    ("K1473-21", "K1473", "L72", "1 + (q+1)(m−1) = 1 + 6·1 = 7、p ∉ S のとき m(q+1) = 12", MATCH, "info",
     "arithmetic + own measurement"),
    ("K1473-22", "K1473", "L73", "q=3 の hemisystem（m=2）では同じ式が {5, 8} を与え、実測と一致する", MATCH, "info",
     "own W(3,3) hemisystem plane histogram {5:20, 8:20}, sum 260 = 20·13"),
    ("K1473-23", "K1473", "L75-77", "各点は S 内にちょうど 6 個の共線相手 … 52 頂点 156 辺・6 正則・三角形なし … 156 本の直線と 156 本の辺の全単射",
     MATCH, "info", "own induced graph: degrees {6:52}, 156 edges, 0 triangles, line->edge bijection"),
    ("K1473-24", "K1473", "L78", "グラフは内周 4・4 閉路 138 個・連結・二部でなく、強正則でもない（非辺の共通隣接数は 0/1/2 が 528/504/138）",
     "4-cycle count", MISMATCH, "major",
     "138 = pairs with two common neighbours = 2 × the standard 4-cycle count 69; K1473 itself uses 69 at L179/L181/L184 and independent_count/result.json documents the two conventions"),
    ("K1473-25", "K1473", "L80-82", "PSp(4,5)（位数 4,680,000）で位数 4 … 軌道サイズ 1,170,000 … Sp(4,5)（位数 9,360,000）では位数 8 … クラス B の固定群は 12、軌道サイズ 780,000",
     MATCH, "info", "independent_verify/result.json; independent_struct/result.json; independent_orbits"),
    ("K1473-26", "K1473", "L87", "この 52 点集合は新発見ではない。", "novelty hedge", MATCH, "info",
     "hedge present; lit.json answers.d_novelty_verdict"),
    ("K1473-27", "K1473", "L89", "q 偶数: 1 <= m <= q のすべてが存在（Cossidente–Culbert–Ebert–Marino 2008。m = q+1 は全体集合で自明）",
     "CCEM attribution", MATCH, "info", "lit.json C3 (explicitly restricted to q even, 1<=m<=q)"),
    ("K1473-28", "K1473", "L90-95", "q 奇数: m = 2 が存在し、したがってすべての偶数 m が存在する（…定理 5.1・系 5.2）… q = 5 では 156 点が 3 個の互いに素な 52 点 2-ovoid に分割される",
     "BLP attribution + q=5 partition", MATCH, "info",
     "lit.json C5/C6; independent_partition/examples.json (AAB, BBB partitions verified by own board rebuild)"),
    ("K1473-29", "K1473", "L92", "その極性となull極性の積による像 `O^{ρσ}`", "text corruption", MISMATCH, "low",
     "'なull極性' is a corrupted token (cf. lit.json C5 'a null polarity')"),
    ("K1473-30", "K1473", "L96-97", "奇数 m のうち (q+1)/2 以外は、m = 1 と m = q … を除いて未解決（…問い 9.3(a)）",
     MATCH, "info", "lit.json C11/C13/C14"),
    ("K1473-31", "K1473", "L100-101", "平面交差が 2 値で {7,12}、各点の内部共線次数 6、誘導グラフ 52 頂点 156 辺・三角形なし",
     MATCH, "info", "own verification"),
    ("K1473-32", "K1473", "L102", "系 5.2 が予言する「3 個の互いに素な 2-ovoid への分割」は次段の確認課題とする",
     "stale statement", MISMATCH, "major",
     "contradicted by L133-135 of the same file, which now exhibit the S1/S2/S3 partition (independent_partition/examples.json)"),
    ("K1473-33", "K1473", "L108-110", "集合的固定群の位数は 8（射影で 4）… |Sp(4,5)| = 5^4·(5^2−1)·(5^4−1) = 9,360,000、射影で 4,680,000",
     MATCH, "info", "independent_struct stage_e; independent_orbits"),
    ("K1473-34", "K1473", "L109", "軌道サイズは `25,920/8` ではなく 1,170,000", "stale number", MISMATCH, "low",
     "25,920 = |PSp(4,3)| (K1471 L47) and appears in no w35 artifact; the naive check would be 9,360,000/8 = 1,170,000"),
    ("K1473-35", "K1473", "L111-114", "2,420 通りの完成 … 1 個は保存した 2-ovoid の軌道に入り、4 個は入らない … 固定群の位数は 12（軌道サイズ 780,000）… 少なくとも 2 個の Sp(4,5) 軌道",
     MATCH, "info", "independent_struct/result.json (completions 2420, same/other orbit, 12 & 780,000)"),
    ("K1473-36", "K1473", "L115-116", "共通隣接数の分布が {0:684, 1:504, 2:138} 対 {0:720, 1:432, 2:174}",
     MATCH, "info", "own induced-graph histogram for the stored set; independent_struct new2"),
    ("K1473-37", "K1473", "L121-122", "26 本の互いに交わらない直線で全 156 点を覆うものが ちょうど 300 個",
     MATCH, "info", "independent_struct/stage_spread.json (census 300); w35-2ovoid-class output/w35_spreads.json"),
    ("K1473-38", "K1473", "L124-125", "27 点・45 本の 3 点直線 … infeasible。order (4,2) も infeasible、(5,5) は feasible",
     MATCH, "info", "independent_struct stage_e (c) + stage_extra"),
    ("K1473-39", "K1473", "L126-128", "2 次元部分空間は 806 個で、156 個が等方、650 個が非等方。非等方 2-空間は 6 点 … {0:88, 1:168, 2:138, 3:168, 4:88}",
     MATCH, "info", "own: 806 two-spaces, 156 isotropic, 650 non-isotropic, 6 points each, histogram identical"),
    ("K1473-40", "K1473", "L129", "CIS(W(3,5)) = {0,2,3,4,6} は独立実装（MILP と完全 DFS）でも再確認された",
     MATCH, "info", "independent_cisfacts/result.json"),
    ("K1473-41", "K1473", "L133-135", "S1, S2, S3 は互いに素で全 156 点を覆う（各 {2:156}）", MATCH, "info",
     "own rebuild: each of S1,S2,S3 a 2-ovoid, pairwise disjoint, union 156"),
    ("K1473-42", "K1473", "L136-138", "S1, S2 = {0:684, 1:504, 2:138}、S3 = {0:780, 1:312, 2:234}", MATCH, "info",
     "independent_partition/examples.json"),
    ("K1473-43", "K1473", "L139-140", "S1 に互いに素な 2-ovoid はちょうど 4 個、クラス B の 2-ovoid には 54 個。分割の型も (A,A,B) と (B,B,B)",
     MATCH, "info", "independent_partition/complete_count.json (4) and complete_count_from_classB.json (54); examples.json"),
    ("K1473-44", "K1473", "L141-145", "520 個の 3 点共線 … 24,700 = 52·C(7,3) + 104·C(12,3) … 21,580 + 6·520 = 24,700",
     MATCH, "info", "own: 520 collinear triples over all 806 lines; Σ C(|S∩π|,3) = 24,700; non-collinear 22,100−520 = 21,580"),
    ("K1473-45", "K1473", "L147-153", "10,880,977 ノード、98 秒 … 3 × 1,650,000 = 4,950,000 … 17,930 集合",
     MATCH, "info", "independent_count/result.json (nodes 10,880,977; total_count 1,650,000; total_2ovoids_implied 4,950,000; 17,930 = 17,930)"),
    ("K1473-46", "K1473", "L155", "1326 対のうち共線 156 対は常に 0", MATCH, "info", "C(52,2)=1326; 156 edges"),
    ("K1473-47", "K1473", "L157-163", "5-class table: 130,000/390,000 … 90,000/270,000", MATCH, "info",
     "independent_count/result.json invariant_histogram (5 classes); sums 1,650,000 and 4,950,000"),
    ("K1473-48", "K1473", "L165-167", "既知の 2 軌道のサイズ 1,170,000 と 780,000 の和にちょうど一致", MATCH, "info",
     "1,170,000 + 780,000 = 1,950,000"),
    ("K1473-49", "K1473", "L168", "文献には 2-ovoid の全数も分類も見当たらないので、この数え上げが本項の新しい寄与である",
     "only novelty claim (enumeration)", MATCH, "note",
     "hedged by the literature search; lit.json not_found includes 'classification/enumeration of the 2-ovoids of W(3,5)' and answers.d lists it as possibly novel"),
    ("K1473-50", "K1473", "L173-175", "6 個の明示的な 2-ovoid … 9 個のシンプレクティック生成元 … |PSp(4,5)| = 4,680,000",
     MATCH, "info", "independent_orbits/result.json"),
    ("K1473-51", "K1473", "L177-181", "| 保存 + new1 | … | 69 | 8 | 8 / 4 | 1,170,000 | ／ | new2 | … | 87 | 12 | 12 / 6 | 780,000 |",
     "orbit table", MATCH, "info",
     "independent_orbits/result.json (four_cycles 69; distinct_eigenvalues 38 / 34; orbit sizes) + independent_struct"),
    ("K1473-52", "K1473", "L183-185", "同じ 4 閉路数 69 … |Aut(Γ)|（8 対 12）と隣接スペクトル（相異なる固有値 38 個 対 34 個）",
     MATCH, "info", "independent_orbits result.json distinct_eigenvalues 38 and 34, four_cycles 69"),
    ("K1473-53", "K1473", "L186-190", "分布 {0:684, …} の全数 1,950,000 は 1,170,000 + 780,000 に … {0:720, …} の 1,170,000 も 780,000 + 390,000 に … 少なくとも 5 軌道",
     MATCH, "info", "arithmetic consistent; independent_count class totals; independent_orbits"),
    ("K1473-54", "K1473", "L211-213", "`W(3,7)` の 2-ovoid（100 点、全 400 直線ちょうど 2 点）… 128 シード中 93 成功、中央値 105,641 ステップ … 100·9 + 300·16 = 5,700 = 100·57",
     MATCH, "info", "independent_w37_m2/result.json (size 100, 128/93, median 105,641, 5,700 = 100*57)"),
    ("K1473-55", "K1473", "L217-218", "t = 3 の全数 … は未確定（探索は下限のみ）。／ m = 2 の全数・軌道分解は未計算。",
     "limits section", MISMATCH, "major",
     "contradicts L147-190 of the same file, which compute the exact total 4,950,000 and the orbit decomposition"),
    ("K1473-56", "K1473", "L219", "BLP 2009 の系 5.2 が予言する「3 個の互いに素な 2-ovoid への分割」の明示的確認は未了",
     "limits section", MISMATCH, "major",
     "contradicts L133-135, which exhibit the explicit S1/S2/S3 partition"),
    ("K1473-57", "K1473", "L174", "9 個のシンプレクティック生成元による完全な軌道 BFS",
     "number of group generators used", UNVER, "low",
     "independent_orbits/result.json records the resulting group order 4,680,000 and the orbits but not the generator count; independent_struct used a 10-element generating set, so '9' is unsupported by any stored artifact"),
    ("K1473-58", "K1473", "L192-216", "N = 4,950,000 … 1 点 … N/3 = 1,650,000 … 共線対 … N/15 = 330,000 … 非共線対 … 594,000 … 130,000 と 234,000 は下界 … DPLL で 30M ノード",
     "point/pair incidence table", MATCH, "info",
     "arithmetic all consistent (52/156 = 1/3, 156/2340 = 1/15, 1170/9750 = 0.12, N = 4,950,000); the 130,000 / 234,000 lower bounds are exactly independent_count2/result.json case_collinear/case_noncollinear counts; C(156,2)=12,090 and 12,090−2,340 = 9,750 verified"),
]

INTERNAL = {
    "table_rows_vs_stated_19": {
        "table_rows": 19, "stated": 19, "verdict": "MATCH",
        "note": "19 parsed rows, but W(3,5) is reported at L162/L186 with no row -> 20 boards measured in total (see findings F2)"},
    "rank_plus_corank_eq_v": {"rows": 19, "failures": 0, "verdict": "MATCH",
                              "detail": "every row satisfies rank + corank = v"},
    "trivial_nontrivial_split": {"trivial_rows": 13, "nontrivial_rows": 6,
                                 "stated_trivial": 13, "stated_nontrivial": 5,
                                 "verdict": "MISMATCH",
                                 "detail": "13 + 5 = 18 != 19 and W(3,4) is missing from the list"},
    "closed_forms": {
        "formula": "rank = 1 + q(q+1)^2/2, corank = q(q^2+1)/2",
        "checked": {"2": [10, 5, 15], "3": [25, 15, 40], "4": [51, 34, 85],
                    "5": [91, 65, 156], "7": [225, 175, 400]},
        "rank_plus_corank_equals_v": True, "match_table": True, "verdict": "MATCH"},
    "W34_counts": {"values": [1, 120, 28800, 28800, 120, 1], "verdict": "MATCH",
                   "evidence": "independent_w34 (complete DFS, fix-point cross-check, complement symmetry); own counts for m=0,1,4,5"},
    "W35_spectrum": {"values": [0, 2, 3, 4, 6], "verdict": "MATCH",
                     "evidence": "independent_cisfacts (MILP + exhaustive m=1,5); lit.json q5"},
    "K1473_orbit_numbers": {
        "stabiliser_Psp": 4, "stabiliser_Sp": 8, "orbit": 1170000,
        "second_orbit_stabiliser": 12, "second_orbit_size": 780000,
        "group_orders": {"Sp": 9360000, "PSp": 4680000},
        "verdict": "MATCH",
        "arithmetic": "9360000/8 = 1170000; 9360000/12 = 780000; 4680000/4 = 1170000"},
    "four_cycle_convention": {"values": {"n2_pairs": 138, "standard_4_cycles": 69},
                              "verdict": "MISMATCH",
                              "detail": "the same item uses 138 (L78) and 69 (L179/181/184) for the same graph"},
    "stale_sections": {"verdict": "MISMATCH",
                       "detail": "K1473 L102/L217-219 still declare the 3-partition and the m=2 total as undone although L133-190 provide them"},
}

RECOMP = {
    "a_doily_and_W33": {
        "doily": {"cis_counts": {"0": 1, "1": 6, "2": 6, "3": 1},
                  "bruteforce_agrees": True, "rank": 10},
        "W33": {"cis_counts": {"0": 1, "1": 0, "2": 432, "3": 0, "4": 1},
                "cross_check": "GF(2)-kernel enumeration of all 2^15 vectors: 432, all sizes 20",
                "rank": 25}},
    "b_ranks": {
        "W(3,4)": {"v": 85, "rank_mod_p": 51, "corank": 34,
                   "spectral_multiplicity_of_minus_5": 34, "rank_from_spectrum": 51},
        "W(3,5)": {"v": 156, "rank_mod_p": 91, "corank": 65, "multiplicity_of_minus_6": 65},
        "W(3,7)": {"v": 400, "rank_mod_p": 225, "corank": 175,
                   "spectral_multiplicity_of_minus_8": 175, "rank_from_spectrum": 225},
        "note": "two moduli (1,000,003 and 998,244,353) and the spectrum of A_coll give the same values"},
    "c_w35_stored_2ovoid": {
        "size": 52, "line_histogram": {"2": 156}, "complement_size": 104,
        "complement_line_histogram": {"4": 156},
        "planes": {"total": 156, "points_per_plane": 31, "histogram": {"7": 52, "12": 104},
                   "by_radical": {"radical_in_S": {"7": 52}, "radical_not_in_S": {"12": 104}},
                   "sum_of_intersections": 1612, "52_times_31": 1612},
        "two_spaces": {"total": 806, "isotropic": 156, "nonisotropic": 650,
                       "nonisotropic_intersection_histogram": {"0": 88, "1": 168, "2": 138,
                                                              "3": 168, "4": 88}},
        "collinear_triples_over_all_806_lines": 520,
        "triple_plane_identity": {"sum_planes_C_3": 24700,
                                  "C(52,3) + 5*520": 24700,
                                  "noncollinear_triples": 21580}},
    "d_induced_graph": {
        "vertices": 52, "edges": 156, "degree_histogram": {"6": 52}, "regular": True,
        "triangles": 0, "girth": 4,
        "n2_pairs_with_two_common_neighbours": 138, "standard_4_cycles": 69,
        "common_neighbour_all_pairs": {"0": 684, "1": 504, "2": 138},
        "common_neighbour_non_edges": {"0": 528, "1": 504, "2": 138},
        "connected": True, "bipartite": False,
        "line_edge_bijection": {"lines": 156, "distinct_edges": 156, "ok": True}},
    "extra": {
        "W(3,4)_m_counts_own": {"0": 1, "1": 120, "4": 120, "5": 1,
                                "2_and_3": "cited from independent_w34 (28,800 each); own enumerator needs >10 min"},
        "partition_verified": {"AAB": True, "BBB": True},
        "small_boards": {"PG(2,2)": [1, 0, 0, 1], "PG(2,3)": [1, 0, 0, 0, 1],
                         "AG(2,2)": [1, 0, 1], "AG(2,3)": [1, 0, 0, 1],
                         "AG(3,2)": [1, 0, 0, 0, 1], "AG(4,2)": [1, 0, 0, 0, 1],
                         "3x3 rook": [1, 6, 6, 1], "cube": [1, 0, 2, 0, 1],
                         "witt_boards_2_designs": True},
    },
}

LITERATURE = {
    "blp_2009": {
        "required": "Theorem 5.1 + Corollary 5.2 stated as the source for m=2 when q is odd",
        "K1473": {"status": "PASS", "where": "L24, L90-95",
                  "evidence": "independent_lit/lit.json claims C5 (Thm 5.1) and C6 (Cor 5.2)"},
        "K1472": {"status": "FAIL", "where": "L186",
                  "quote": "偶数 m は Bamberg–Law–Penttila 2009 定理 5.1",
                  "why": "Theorem 5.1 constructs m=2 only; 'all even m' is Corollary 5.2, which K1472 never cites"}},
    "ccem_2008": {
        "required": "attribution limited to 1<=m<=q for q even",
        "K1473": {"status": "PASS", "where": "L89",
                  "quote": "q 偶数: 1 <= m <= q のすべてが存在（Cossidente–Culbert–Ebert–Marino 2008。m = q+1 は全体集合で自明）"},
        "K1472": {"status": "PARTIAL", "where": "L186",
                  "quote": "m=3 は CCE-M 2008 の hemisystem による",
                  "why": "the even-q limitation is respected but CCEM is invoked for the odd-q hemisystem (m=3, q=5); lit.json C1/C2 support that (q+1)/2-ovoids for odd q, so the citation is substantively right yet outside the literal 1<=m<=q/q-even scope; the q=5 instance is an inference (LIT C4: CCEM full text unread)"}},
    "novelty": {"status": "PASS",
                "detail": "K1473 has an explicit 'not new' section (L84-102) plus the enumeration-only claim at L168 hedged by the literature search; K1472 makes no novelty claim; no unhedged novelty claim about the 2-ovoid remains"},
}

YAML = {
    "checker": "own checker (s20_yaml.py) + repo checker tools/knowledge/check.py filtered to the two items",
    "K1472": {"front_matter_parses": True, "required_fields": True, "kind_status_legal": True,
              "topics_in_vocabulary": True, "relations_ok": True, "artifacts_exist": "13/13",
              "unquoted_colon_space": 0, "broken_links": 0, "dangling_section_refs": 0,
              "repo_checker_errors": 0},
    "K1473": {"front_matter_parses": True, "required_fields": True, "kind_status_legal": True,
              "topics_in_vocabulary": True, "relations_ok": True, "artifacts_exist": "6/6",
              "unquoted_colon_space": 0, "broken_links": 0, "dangling_section_refs": 0,
              "repo_checker_errors": 0,
              "coverage_gap": "the new sections (count/orbits/partition/W(3,7) 2-ovoid) are backed by independent_count, independent_count2, independent_orbits, independent_partition, independent_w37_m2/m3 and output/w35_spreads.json, but none of these is listed in the artifacts field"},
}

FINDINGS = [
    ("F1", "K1472 L153", "major", "13 + 5 = 18 != 19 rows; W(3,4) missing from the 'nontrivial 5' list"),
    ("F2", "K1472 L64/L185", "major", "'19 盤' but 20 boards are measured (W(3,5) has no table row)"),
    ("F3", "K1472 L65", "major", "nontrivial enumeration omits W(3,4)"),
    ("F4", "K1472 L186", "major", "BLP attribution: Thm 5.1 only, Cor 5.2 missing, 'all even m' attributed to Thm 5.1"),
    ("F5", "K1472 L187 (+L151)", "major", "W(3,7): 'm=2,3,5,6 は未決' is stale; m=2,6 are published, so CIS ⊇ {0,2,4,6,8}"),
    ("F6", "K1472 L160-165", "major", "'q の偶奇で CIS の形が決まる' is an unhedged generalisation contradicted by the open odd m for q=7"),
    ("F7", "K1472 L176-177", "major", "duplicated dangling fragment 'が成り立ち、閉じた形は'"),
    ("F8", "K1472 L169-170", "low", "A A^T = A_coll + (q+1)I; the proved identity is A^T A (duality needed for A A^T)"),
    ("F9", "K1473 L78 vs L179-184", "major", "4-cycle count 138 vs 69 (n2 vs standard convention) inside one item"),
    ("F10", "K1473 L102, L217-219", "major", "limits/stale text contradict the new body (3-partition, total 4,950,000, orbits)"),
    ("F11", "K1473 L109", "low", "stale '`25,920/8`' (no artifact; |PSp(4,3)|, not a W(3,5) quantity)"),
    ("F12", "K1473 L92", "low", "corrupted token 'なull極性'"),
    ("F13", "K1473 L17", "low", "'一意な m-ovoid' vs 432 labelled hemisystems (true only up to equivalence)"),
    ("F14", "K1473 L49", "low", "`output/w35_ovoid.json` does not resolve in K1473's own experiment directory"),
    ("F15", "K1473 artifacts", "low", "no artifact entry for the new counting/orbit/partition/W(3,7) evidence"),
]

SNAPSHOT_NOTE = (
    "K1473 was rewritten twice while the audit ran: the 04:30 snapshot (A8ACBEBB..., 9085 bytes, "
    "134 lines) was replaced at 04:47 by 843B0B3B... (13733 bytes, 202 lines) with new sections at "
    "L131-202, and again by BF8EA9B0... (14777 bytes, 181 non-blank lines / 221 lines) which adds the "
    "point/pair counting table around L192-216. All K1473 verdicts below refer to the final snapshot "
    "BF8EA9B0...; the line numbers of the W(3,7) and 限界 paragraphs are the ones of that snapshot. "
    "In the 04:30 version the count/orbit/partition/W(3,7) sections did not exist, so F9-F15 and the "
    "positive verdicts on those sections apply only to the later versions. K1472 was unchanged "
    "throughout (569C4D8E...).")


def norm_claims():
    """Tolerate 7-element rows (id, item, line, quote, verdict, severity, evidence)."""
    out = []
    for c in CLAIMS:
        if len(c) == 8:
            out.append(c)
        elif len(c) == 7:
            out.append((c[0], c[1], c[2], c[3], "", c[4], c[5], c[6]))
        else:
            raise ValueError(f"bad claim row {c[0]}: {len(c)} fields")
    return out


def main():
    claims = norm_claims()
    counts = {}
    for c in claims:
        counts[c[5]] = counts.get(c[5], 0) + 1
    summary = {
        "claims_checked": len(claims),
        "match": counts.get(MATCH, 0),
        "mismatch": counts.get(MISMATCH, 0),
        "unverifiable": counts.get(UNVER, 0),
        "mismatch_ids": [c[0] for c in claims if c[5] == MISMATCH],
        "internal_consistency_verdict": "FAIL (split 13/5, 19-vs-20 boards, 4-cycle convention, stale K1473 limits)",
        "recomputations_verdict": "PASS (all four requested recomputations reproduce the audited values)",
        "literature_verdict": "K1473 PASS; K1472 attribution incomplete (Thm 5.1 without Cor 5.2); no unhedged novelty claim",
        "yaml_verdict": "PASS for both items (0 errors); K1473 artifact coverage of the new sections missing",
    }
    out = {
        "audit": {
            "objective": "consistency audit of the current versions of K1472 and K1473",
            "audited_at_local": "2026-12-01T05:05+09:00",
            "files": {
                K1472: {"sha256": K1472_SHA, "bytes": 11578, "lines": 191,
                        "note": "unchanged from the start of the audit"},
                K1473: {"sha256_start": K1473_SHA_START, "bytes_start": 9085, "lines_start": 134,
                        "sha256_mid": K1473_SHA_MID,
                        "sha256_end": K1473_SHA_END, "bytes_end": 14777, "lines_end": 221,
                        "note": SNAPSHOT_NOTE},
            },
            "rules_observed": ["no git command was run",
                               "no pre-existing file was created, modified or deleted",
                               "all created files are under research/experiments/w35-2ovoid-class-20261201/independent_audit/"],
        },
        "summary": summary,
        "claims": [
            {"id": c[0], "item": c[1], "line": c[2], "quote": c[3], "assertion": c[4],
             "verdict": c[5], "severity": c[6], "evidence": c[7]} for c in claims],
        "internal_consistency": INTERNAL,
        "recomputations": RECOMP,
        "literature": LITERATURE,
        "yaml": YAML,
        "findings": [{"id": f[0], "where": f[1], "severity": f[2], "detail": f[3]} for f in FINDINGS],
        "artifacts_of_this_audit": {
            "scripts": ["s09_enum.py", "s10_recompute.py", "s11_w33_diag.py",
                        "s13_verify_counts.py", "s20_yaml.py", "s21_table.py",
                        "s31_final_checks.py", "s40_build_audit.py"],
            "data": ["counts.json", "recompute.json", "table_check.json", "yaml_check.json",
                     "claim_inventory.txt", "artifact_summary.txt", "lit_claims.txt",
                     "repo_checker_full.txt"],
        },
    }
    with open(os.path.join(HERE, "audit.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
    print(json.dumps(summary, ensure_ascii=False, indent=1))

    # ---------------- AUDIT.md ----------------
    L = []
    A = L.append
    A("# K1472 / K1473 current-version consistency audit")
    A("")
    A(f"Audited at 2026-12-01 05:05 (Asia/Tokyo). Scope: the knowledge items")
    A("[K1472](research/knowledge/items/K1472-constant-intersection-spectrum.md) and")
    A("[K1473](research/knowledge/items/K1473-w35-two-ovoid.md), the listed certificates and")
    A("literature bundles. No git command was run and no pre-existing file was touched; every file")
    A("created by this audit lives in this directory.")
    A("")
    A("## 1. Snapshots")
    A("")
    A("| file | SHA-256 | bytes | lines |")
    A("|---|---|---:|---:|")
    A(f"| K1472 | `{K1472_SHA}` | 11578 | 191 |")
    A(f"| K1473 (start, 04:30) | `{K1473_SHA_START}` | 9085 | 134 |")
    A(f"| K1473 (mid, 04:47) | `{K1473_SHA_MID}` | 13733 | 202 |")
    A(f"| K1473 (final) | `{K1473_SHA_END}` | 14777 | 221 |")
    A("")
    A(SNAPSHOT_NOTE)
    A("")
    A("## 2. Verdict summary")
    A("")
    A(f"- claims checked: **{summary['claims_checked']}** "
      f"(MATCH {summary['match']}, MISMATCH {summary['mismatch']}, UNVERIFIABLE {summary['unverifiable']})")
    A(f"- internal consistency: **{summary['internal_consistency_verdict']}**")
    A(f"- independent recomputation: **{summary['recomputations_verdict']}**")
    A(f"- literature: **{summary['literature_verdict']}**")
    A(f"- YAML: **{summary['yaml_verdict']}**")
    A("")
    A("MISMATCH ids: " + ", ".join(summary["mismatch_ids"]))
    A("")
    A("## 3. Findings (mismatches with exact quotes)")
    A("")
    for f in FINDINGS:
        A(f"- **{f[0]} [{f[2]}] {f[1]}** — {f[3]}")
    A("")
    A("### 3.1 K1472")
    A("")
    for c in claims:
        if c[1] == "K1472" and c[5] == MISMATCH:
            A(f"- **{c[0]}** ({c[2]}) MISMATCH — {c[4]}")
            A(f"  > {c[3]}")
            A(f"  evidence: {c[7]}")
    A("")
    A("### 3.2 K1473")
    A("")
    for c in claims:
        if c[1] == "K1473" and c[5] == MISMATCH:
            A(f"- **{c[0]}** ({c[2]}) MISMATCH — {c[4]}")
            A(f"  > {c[3]}")
            A(f"  evidence: {c[7]}")
    A("")
    A("## 4. Internal consistency")
    A("")
    A("| check | result |")
    A("|---|---|")
    A("| table rows vs stated '19 盤' | 19 rows but 20 boards measured (W(3,5) has no row) — MISMATCH |")
    A("| rank + corank = v for every row | 19/19 — MATCH |")
    A("| trivial/nontrivial split | 13 trivial (yes) but **6** nontrivial (no); prose says 5 — MISMATCH |")
    A("| closed forms for q=2,3,4,5,7 | 10/5, 25/15, 51/34, 91/65, 225/175; rank+corank = v — MATCH |")
    A("| W(3,4) counts 1,120,28800,28800,120,1 | MATCH (independent_w34; m=0,1,4,5 recomputed) |")
    A("| W(3,5) counts and CIS = {0,2,3,4,6} | MATCH (independent_cisfacts; lit.json q5) |")
    A("| K1473 orbit/stabiliser numbers | MATCH (4 in PSp / 8 in Sp / 1,170,000 / 12 / 780,000) |")
    A("| 4-cycle convention inside K1473 | 138 (L78) vs 69 (L179-184) — MISMATCH |")
    A("| K1473 limits vs body | L102/L200-202 declare undone what L133-190 does — MISMATCH |")
    A("")
    A("## 5. Independent recomputations")
    A("")
    A("Built from scratch (finite fields, symplectic polar space, exact DFS with propagation, modular")
    A("and spectral ranks). ")
    A("")
    A("| item | recomputed |")
    A("|---|---|")
    A("| doily CIS counts | 1, 6, 6, 1 (DFS and brute force agree); rank 10 |")
    A("| W(3,3) CIS counts | 1, 0, 432, 0, 1 (DFS); 432 confirmed by GF(2)-kernel enumeration; rank 25 |")
    A("| rank(A) W(3,4) | 51 (two moduli) = 85 − mult(−5)=34; rank 51 |")
    A("| rank(A) W(3,7) | 225 (two moduli) = 400 − mult(−8)=175 |")
    A("| rank(A) W(3,5) | 91, corank 65 = mult(−6) |")
    A("| stored 2-ovoid line histogram | {2:156}; complement {4:156} |")
    A("| plane histogram | {7:52} on p in S, {12:104} otherwise; sum 1,612 = 52·31 |")
    A("| induced graph | 52 vertices, 156 edges, 6-regular, 0 triangles, girth 4, 4-cycles 69 (n2 = 138), connected, not bipartite |")
    A("| two-spaces | 806 total, 156 isotropic, 650 non-isotropic (6 points each), intersection {0:88,1:168,2:138,3:168,4:88} |")
    A("| collinear triples | 520; Σ C(|S∩π|,3) = 24,700; non-collinear 21,580 |")
    A("| (A,A,B)/(B,B,B) partitions | valid 2-ovoids, disjoint, covering 156 |")
    A("")
    A("## 6. Literature")
    A("")
    A("- BLP 2009 (Theorem 5.1, Corollary 5.2) as the source of m=2 for odd q: K1473 PASS (L24,")
    A("  L90-95); K1472 FAIL (L186 cites only 定理 5.1 and attaches it to '偶数 m').")
    A("- CCE-M 2008 limited to 1<=m<=q for q even: K1473 PASS (L89, exact); K1472 PARTIAL")
    A("  (L186 uses CCEM for the odd-q m=3 hemisystem, which lit.json C1/C2 support but which is")
    A("  outside the prescribed 1<=m<=q / q-even scope, and which is an inference at q=5).")
    A("- No unhedged novelty claim about the 2-ovoid remains: K1473 L84-102 explicitly says the")
    A("  52-set is not new; the only novelty sentence (L168) concerns the enumeration and is hedged")
    A("  by a literature search (lit.json not_found).")
    A("")
    A("## 7. YAML")
    A("")
    A("| item | parse | required fields | kind/status | topics | relations | artifacts | colon-space | links |")
    A("|---|---|---|---|---|---|---|---|---|")
    A("| K1472 | ok | ok | proposition/computed ok | ok | K1470, K1471, K1365, K1466 exist | 13/13 exist | 0 | 0 |")
    A("| K1473 | ok | ok | computation/computed ok | ok | K1472, K1471, K1470 exist | 6/6 exist | 0 | 0 |")
    A("")
    A("`tools/knowledge/check.py` reports no error or warning for either item (the 1109 repository-wide")
    A("errors are all in other files). Open gap: K1473's artifacts field does not cover the new")
    A("count/orbit/partition/W(3,7) evidence directories.")
    A("")
    A("## 8. Reproduce")
    A("")
    A("```sh")
    A("python s13_verify_counts.py     # CIS counts (doily, W(3,3), W(3,4) m=0/1/4/5, small boards)")
    A("python s10_recompute.py         # ranks, W(3,5) histograms, induced graph")
    A("python s31_final_checks.py      # triples, partitions, 4-cycle conventions")
    A("python s20_yaml.py              # YAML / schema / artifact existence")
    A("python s21_table.py             # table arithmetic and closed forms")
    A("python s40_build_audit.py       # regenerates audit.json and this file")
    A("```")
    with open(os.path.join(HERE, "AUDIT.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(L) + "\n")
    print("WROTE AUDIT.md and audit.json")


if __name__ == "__main__":
    main()
