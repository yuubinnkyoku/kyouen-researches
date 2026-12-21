# K1472 / K1473 current-version consistency audit

Audited at 2026-12-01 05:05 (Asia/Tokyo). Scope: the knowledge items
K1472 (research/knowledge/items/K1472-constant-intersection-spectrum.md) and
K1473 (research/knowledge/items/K1473-w35-two-ovoid.md), the listed certificates and
literature bundles. No git command was run and no pre-existing file was touched; every file
created by this audit lives in this directory.

## 1. Snapshots

| file | SHA-256 | bytes | lines |
|---|---|---:|---:|
| K1472 | `569C4D8E900376502962C998760280B0AF5BD2BEDE943EAB03ABC3FC390FB9C6` | 11578 | 191 |
| K1473 (start, 04:30) | `A8ACBEBB48B3E42AA9FADCD261BB5470C17605CF8D5782D032554AE55F7A1766` | 9085 | 134 |
| K1473 (mid, 04:47) | `843B0B3B815DDB06E0D13A84467A671F9C02460F329A1FEEE52B26E5CC60A6E0` | 13733 | 202 |
| K1473 (final) | `BF8EA9B0407163E5933AA9C15EC9FBD00BB313C32B67006B341DE09B6D5F31BE` | 14777 | 221 |

K1473 was rewritten twice while the audit ran: the 04:30 snapshot (A8ACBEBB..., 9085 bytes, 134 lines) was replaced at 04:47 by 843B0B3B... (13733 bytes, 202 lines) with new sections at L131-202, and again by BF8EA9B0... (14777 bytes, 181 non-blank lines / 221 lines) which adds the point/pair counting table around L192-216. All K1473 verdicts below refer to the final snapshot BF8EA9B0...; the line numbers of the W(3,7) and 限界 paragraphs are the ones of that snapshot. In the 04:30 version the count/orbit/partition/W(3,7) sections did not exist, so F9-F15 and the positive verdicts on those sections apply only to the later versions. K1472 was unchanged throughout (569C4D8E...).

## 2. Verdict summary

- claims checked: **115** (MATCH 96, MISMATCH 18, UNVERIFIABLE 1)
- internal consistency: **FAIL (split 13/5, 19-vs-20 boards, 4-cycle convention, stale K1473 limits)**
- independent recomputation: **PASS (all four requested recomputations reproduce the audited values)**
- literature: **K1473 PASS; K1472 attribution incomplete (Thm 5.1 without Cor 5.2); no unhedged novelty claim**
- YAML: **PASS for both items (0 errors); K1473 artifact coverage of the new sections missing**

MISMATCH ids: K1472-11, K1472-13, K1472-R19, K1472-24, K1472-28, K1472-29, K1472-31, K1472-34, K1472-35, K1472-36, K1473-02, K1473-11, K1473-24, K1473-29, K1473-32, K1473-34, K1473-55, K1473-56

## 3. Findings (mismatches with exact quotes)

- **F1 [major] K1472 L153** — 13 + 5 = 18 != 19 rows; W(3,4) missing from the 'nontrivial 5' list
- **F2 [major] K1472 L64/L185** — '19 盤' but 20 boards are measured (W(3,5) has no table row)
- **F3 [major] K1472 L65** — nontrivial enumeration omits W(3,4)
- **F4 [major] K1472 L186** — BLP attribution: Thm 5.1 only, Cor 5.2 missing, 'all even m' attributed to Thm 5.1
- **F5 [major] K1472 L187 (+L151)** — W(3,7): 'm=2,3,5,6 は未決' is stale; m=2,6 are published, so CIS ⊇ {0,2,4,6,8}
- **F6 [major] K1472 L160-165** — 'q の偶奇で CIS の形が決まる' is an unhedged generalisation contradicted by the open odd m for q=7
- **F7 [major] K1472 L176-177** — duplicated dangling fragment 'が成り立ち、閉じた形は'
- **F8 [low] K1472 L169-170** — A A^T = A_coll + (q+1)I; the proved identity is A^T A (duality needed for A A^T)
- **F9 [major] K1473 L78 vs L179-184** — 4-cycle count 138 vs 69 (n2 vs standard convention) inside one item
- **F10 [major] K1473 L102, L217-219** — limits/stale text contradict the new body (3-partition, total 4,950,000, orbits)
- **F11 [low] K1473 L109** — stale '`25,920/8`' (no artifact; |PSp(4,3)|, not a W(3,5) quantity)
- **F12 [low] K1473 L92** — corrupted token 'なull極性'
- **F13 [low] K1473 L17** — '一意な m-ovoid' vs 432 labelled hemisystems (true only up to equivalence)
- **F14 [low] K1473 L49** — `output/w35_ovoid.json` does not resolve in K1473's own experiment directory
- **F15 [low] K1473 artifacts** — no artifact entry for the new counting/orbit/partition/W(3,7) evidence

### 3.1 K1472

- **K1472-11** (L64) MISMATCH — 19 boards measured
  > および 19 盤での計算
  evidence: own table parse: 19 rows but 20 boards (W(3,5) reported at L162/L186 with no row); 13+6=19 rows, 13+5=18 in prose
- **K1472-13** (L65) MISMATCH — enumeration of nontrivial boards
  > 2-設計でない doily（余階数 5）・W(3,3)（15）・3x3 rook（4）・2x2x2 cube（1）が非自明
  evidence: table has 6 nontrivial rows (doily, W(3,3), 3x3 rook, cube, W(3,4) corank 34, W(3,7) corank 175); W(3,4) omitted
- **K1472-R19** (L151) MISMATCH — row
  > | W(3,7)（部分） | 400 | 400 | 8 | no | 225 | **175** | ⊇ {0,4,8} | m=4 を構成 |
  evidence: rank/corank/build part MATCH (independent_w37; own 225/175) but CIS cell is stale: m=2 and m=6 are published (BLT 2009 Thm 5.1/Cor 5.2; LIT spectrum_W3q.q7.even_family [2,6]; K1473 L90)
- **K1472-24** (L153) MISMATCH — trivial/nontrivial split
  > CIS が自明な 13 盤はすべて 2-設計。非自明な 5 盤（doily・W(3,3)・3x3 rook・cube・W(3,7)）はすべて 2-設計でない。
  evidence: own table parse: 13 trivial yes, 6 nontrivial (W(3,4) missing from the list); 13+5=18 != 19
- **K1472-28** (L160-165) MISMATCH — parity law + W(3,4) counts
  > q の偶奇で CIS の形が決まる … W(3,4) では個数まで完全に決まった（1, 120, 28,800, 28,800, 120, 1、m ↔ 5−m 対称）
  evidence: counts MATCH (independent_w34) but the parity law is an unhedged generalisation: for q=7 m=3,5 are open (independent_lit/lit.json spectrum_W3q.q7.open=[3,5]; BLT Q9.1/Q9.3(a)); verified only for q=2,3,4,5
- **K1472-29** (L169-170) MISMATCH — rank identity
  > A A^T = A_coll + (q+1)I なので
  evidence: THEORY.md proves A^T A = A_coll + (q+1)I; A A^T = A_line + (q+1)I, equal only through a duality (THEORY.md L263-266)
- **K1472-31** (L176-177) MISMATCH — duplicated fragment + closed forms
  > が成り立ち、閉じた形は ／ が成り立ち、閉じた形は `rank(A) = 1 + q(q+1)²/2`、`余階数 = q(q²+1)/2`。
  evidence: closed forms MATCH for q=2,3,4,5,7 (own check) but the line starts with a duplicated dangling fragment 'が成り立ち、閉じた形は' (text corruption)
- **K1472-34** (L185) MISMATCH — 19 boards
  > 本項は 19 盤の計算で確定させた
  evidence: same as K1472-11: 20 boards are reported
- **K1472-35** (L186) MISMATCH — W(3,5) spectrum + attribution
  > W(3,5) は CIS = {0,2,3,4,6}（t=1,5 が空）。偶数 m は Bamberg–Law–Penttila 2009 定理 5.1、m=3 は CCE-M 2008 の hemisystem による。
  evidence: spectrum MATCH (independent_cisfacts {0,2,3,4,6}; lit.json q5); attribution incomplete: Thm 5.1 gives m=2 only and Cor 5.2 is not cited, yet '偶数 m' is attributed to Thm 5.1 (lit.json C5/C6)
- **K1472-36** (L187) MISMATCH — W(3,7) status
  > W(3,7) は m=4（200 点）を構成済みで CIS ⊇ {0,4,8}。m=2,3,5,6 は未決。
  evidence: m=2 and m=6 are resolved (BLT 2009 Thm 5.1 + Cor 5.2; lit.json q7.even_family=[2,6]; K1473 L90 'すべての偶数 m が存在する') so CIS ⊇ {0,2,4,6,8} and only m=3,5 are open

### 3.2 K1473

- **K1473-02** (L17) MISMATCH — uniqueness wording
  > W(3,3) の m=2（一意な m-ovoid）
  evidence: W(3,3) has 432 labelled 2-ovoids in one PSp(4,3)-orbit (K1471 L47 '432 個 = 216 相補対 = 1 類'; K1472 L147) — '一意' holds only up to equivalence
- **K1473-11** (L49) MISMATCH — relative path
  > を構成した（`output/w35_ovoid.json`）
  evidence: w35-2ovoid-20261201/output/ contains only w35_2ovoid_characterisation.json; the file lives in cis-constant-intersection-20261201/output/w35_ovoid.json (artifact list is correct)
- **K1473-24** (L78) MISMATCH — 4-cycle count
  > グラフは内周 4・4 閉路 138 個・連結・二部でなく、強正則でもない（非辺の共通隣接数は 0/1/2 が 528/504/138）
  evidence: 138 = pairs with two common neighbours = 2 × the standard 4-cycle count 69; K1473 itself uses 69 at L179/L181/L184 and independent_count/result.json documents the two conventions
- **K1473-29** (L92) MISMATCH — text corruption
  > その極性となull極性の積による像 `O^{ρσ}`
  evidence: 'なull極性' is a corrupted token (cf. lit.json C5 'a null polarity')
- **K1473-32** (L102) MISMATCH — stale statement
  > 系 5.2 が予言する「3 個の互いに素な 2-ovoid への分割」は次段の確認課題とする
  evidence: contradicted by L133-135 of the same file, which now exhibit the S1/S2/S3 partition (independent_partition/examples.json)
- **K1473-34** (L109) MISMATCH — stale number
  > 軌道サイズは `25,920/8` ではなく 1,170,000
  evidence: 25,920 = |PSp(4,3)| (K1471 L47) and appears in no w35 artifact; the naive check would be 9,360,000/8 = 1,170,000
- **K1473-55** (L217-218) MISMATCH — limits section
  > t = 3 の全数 … は未確定（探索は下限のみ）。／ m = 2 の全数・軌道分解は未計算。
  evidence: contradicts L147-190 of the same file, which compute the exact total 4,950,000 and the orbit decomposition
- **K1473-56** (L219) MISMATCH — limits section
  > BLP 2009 の系 5.2 が予言する「3 個の互いに素な 2-ovoid への分割」の明示的確認は未了
  evidence: contradicts L133-135, which exhibit the explicit S1/S2/S3 partition

## 4. Internal consistency

| check | result |
|---|---|
| table rows vs stated '19 盤' | 19 rows but 20 boards measured (W(3,5) has no row) — MISMATCH |
| rank + corank = v for every row | 19/19 — MATCH |
| trivial/nontrivial split | 13 trivial (yes) but **6** nontrivial (no); prose says 5 — MISMATCH |
| closed forms for q=2,3,4,5,7 | 10/5, 25/15, 51/34, 91/65, 225/175; rank+corank = v — MATCH |
| W(3,4) counts 1,120,28800,28800,120,1 | MATCH (independent_w34; m=0,1,4,5 recomputed) |
| W(3,5) counts and CIS = {0,2,3,4,6} | MATCH (independent_cisfacts; lit.json q5) |
| K1473 orbit/stabiliser numbers | MATCH (4 in PSp / 8 in Sp / 1,170,000 / 12 / 780,000) |
| 4-cycle convention inside K1473 | 138 (L78) vs 69 (L179-184) — MISMATCH |
| K1473 limits vs body | L102/L200-202 declare undone what L133-190 does — MISMATCH |

## 5. Independent recomputations

Built from scratch (finite fields, symplectic polar space, exact DFS with propagation, modular
and spectral ranks). 

| item | recomputed |
|---|---|
| doily CIS counts | 1, 6, 6, 1 (DFS and brute force agree); rank 10 |
| W(3,3) CIS counts | 1, 0, 432, 0, 1 (DFS); 432 confirmed by GF(2)-kernel enumeration; rank 25 |
| rank(A) W(3,4) | 51 (two moduli) = 85 − mult(−5)=34; rank 51 |
| rank(A) W(3,7) | 225 (two moduli) = 400 − mult(−8)=175 |
| rank(A) W(3,5) | 91, corank 65 = mult(−6) |
| stored 2-ovoid line histogram | {2:156}; complement {4:156} |
| plane histogram | {7:52} on p in S, {12:104} otherwise; sum 1,612 = 52·31 |
| induced graph | 52 vertices, 156 edges, 6-regular, 0 triangles, girth 4, 4-cycles 69 (n2 = 138), connected, not bipartite |
| two-spaces | 806 total, 156 isotropic, 650 non-isotropic (6 points each), intersection {0:88,1:168,2:138,3:168,4:88} |
| collinear triples | 520; Σ C(|S∩π|,3) = 24,700; non-collinear 21,580 |
| (A,A,B)/(B,B,B) partitions | valid 2-ovoids, disjoint, covering 156 |

## 6. Literature

- BLP 2009 (Theorem 5.1, Corollary 5.2) as the source of m=2 for odd q: K1473 PASS (L24,
  L90-95); K1472 FAIL (L186 cites only 定理 5.1 and attaches it to '偶数 m').
- CCE-M 2008 limited to 1<=m<=q for q even: K1473 PASS (L89, exact); K1472 PARTIAL
  (L186 uses CCEM for the odd-q m=3 hemisystem, which lit.json C1/C2 support but which is
  outside the prescribed 1<=m<=q / q-even scope, and which is an inference at q=5).
- No unhedged novelty claim about the 2-ovoid remains: K1473 L84-102 explicitly says the
  52-set is not new; the only novelty sentence (L168) concerns the enumeration and is hedged
  by a literature search (lit.json not_found).

## 7. YAML

| item | parse | required fields | kind/status | topics | relations | artifacts | colon-space | links |
|---|---|---|---|---|---|---|---|---|
| K1472 | ok | ok | proposition/computed ok | ok | K1470, K1471, K1365, K1466 exist | 13/13 exist | 0 | 0 |
| K1473 | ok | ok | computation/computed ok | ok | K1472, K1471, K1470 exist | 6/6 exist | 0 | 0 |

`tools/knowledge/check.py` reports no error or warning for either item (the 1109 repository-wide
errors are all in other files). Open gap: K1473's artifacts field does not cover the new
count/orbit/partition/W(3,7) evidence directories.

## 8. Reproduce

```sh
python s13_verify_counts.py     # CIS counts (doily, W(3,3), W(3,4) m=0/1/4/5, small boards)
python s10_recompute.py         # ranks, W(3,5) histograms, induced graph
python s31_final_checks.py      # triples, partitions, 4-cycle conventions
python s20_yaml.py              # YAML / schema / artifact existence
python s21_table.py             # table arithmetic and closed forms
python s40_build_audit.py       # regenerates audit.json and this file
```
