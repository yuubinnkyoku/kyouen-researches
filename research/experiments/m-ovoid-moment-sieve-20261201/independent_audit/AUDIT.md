# Independent audit — K1472 / K1473 / K1474

Audited 2026-12-01 (Asia/Tokyo). Scope: the three knowledge items in `research/knowledge/items/`, their tables and prose, their listed artifacts, and the certificates in the three experiment directories. No git command was run; no pre-existing file was modified. Every file created by this audit lives in `research/experiments/m-ovoid-moment-sieve-20261201/independent_audit/`.

## 1. Snapshots

| item | SHA-256 start | bytes/lines start | SHA-256 end | bytes/lines end | changed |
|---|---|---:|---|---:|---|
| K1472 | `560F5BC795F8F9F31646DEECC5814F5C5C338C6CED1B2C6F8F73DC6F5D813055` | 11801 / 190 | `560F5BC795F8F9F31646DEECC5814F5C5C338C6CED1B2C6F8F73DC6F5D813055` | 11801 / 190 | no |
| K1473 | `A8B99F7D675F082F37255CBAA3F051399029EF9AF086FDAB10D3165C59A89332` | 15164 / 221 | `ED164E3979CBBCC82D4B128F586C074600E9AFC6DD77FD9F372B4D0D305EBCF9` | 15898 / 228 | YES |
| K1474 | `C9A07E78C432FFD37FB099DD40F826896333EB19F0244851FB0785E0CC1EE37E` | 5701 / 97 | `19B61ECA7166CD8602518575C578CD5BEECAF8D1FADA513F73395995D11C93AC` | 6681 / 112 | YES |

**K1473 changed during the audit.** Changed three times during the audit. First (mtime 20:36:57Z, 15852 bytes, 228 lines): +7 lines / +688 bytes — L75-L76 (BLP 2009 §4 direction is cited; the converse is explicitly not claimed) and L172-L176 (classicality of the 52-point (7,12) set: De Finis 1986, Innamorati–Zuanni 2018, [52,4,40]_5, and an unread Bouyukliev et al. DCC 41 (2006) risk note). Second (mtime 20:44:11Z, 15868 bytes, 228 lines): the L83-L84 clarification '（`Z/2 × Z/2`。`Sp(4,5)` では 8）' and the replacement of the stale L228 3-split sentence with the K1476 total claim '3-ovoid（78 点）の全数 605,800,000 ...'. Third (mtime 20:46:44Z, 15898 bytes, 228 lines): L105 rewritten from '次段の確認課題とする' to '本項で明示的に確認済み（下の「分類」節）', fixing the last stale 3-split statement. The L225 't=3 未確定' still contradicts the new L228.

**K1474 changed during the audit.** Changed during the audit (mtime 20:44:11Z, 6681 bytes, 112 lines): +15 lines / +980 bytes, adding the whole '## W(3,9) への拡張（同じ結論）' section at L90-L103 (820 points/lines, 128 seeds x 6,000,000 = 768,000,000 tabu steps, best F=80, controls, near-miss structure) and shifting the limits section to L105-L112. The exact 851,125,312 step count at L64 is unchanged and still wrong.

Observed hash chains (start → later snapshots → final):

- K1473: `A8B99F7D675F082F37255CBAA3F051399029EF9AF086FDAB10D3165C59A89332` → `6F2E25DC178BD01D9CC09586A92C7E8B32CD024B0DB9866AE75F88A63984FB13` → `35297DFA173E771860908C884FE93C475B3261A0E0ED117CECD37777ECA5ECDC` → `ED164E3979CBBCC82D4B128F586C074600E9AFC6DD77FD9F372B4D0D305EBCF9`
- K1474: `C9A07E78C432FFD37FB099DD40F826896333EB19F0244851FB0785E0CC1EE37E` → `19B61ECA7166CD8602518575C578CD5BEECAF8D1FADA513F73395995D11C93AC`

K1472 was unchanged throughout. K1473 changed three times (05:36, 05:44 and 05:46 JST) and K1474 changed once (05:44 JST); all verdicts below refer to the final hashes. New passages are marked `present_at_start: false` in `audit.json` (K1473-26/27/68–72, K1474-34–45). Three of the four current MISMATCH claims were present at the start; K1473-84 became a mismatch mid-audit when the L228 replacement left L225 stale. The two stale 3-split statements (old L102/L221) were fixed during the audit and are recorded as R1/R2.

## 2. Verdict summary

- claims checked: **184** (MATCH 174, MISMATCH 4, UNVERIFIABLE 6)
- mismatches: **4** (K1472-20, K1472-22, K1473-84, K1474-08)
- unverifiable: **6** (K1473-16, -17, -18, -42, -71, -76)
- internal consistency: **FAIL**
- independent recomputation: **PASS** for every requested value; one artifact arithmetic check FAILs against K1474's exact step count
- YAML: **PASS** (0 schema errors; 4 warnings for K1473, 1 for K1474)

## 3. Mismatches (exact quotes)

### M1 — K1472 L64 / L129 / L184 (major)

> および 20 盤での計算。 ／ ## 20 盤の実測 ／ 本項は 20 盤の計算で確定させた

Table has 19 rows; W(3,5) has no row. Either the table is missing a row or the count must be 19.

### M2 — K1472 L153 (major)

> 非自明な 6 盤（doily・W(3,3)・W(3,4)・W(3,5)・3x3 rook・cube・W(3,7)）はすべて 2-設計でない。

The parenthetical enumerates 7 names; '6 盤' matches the table's 6 nontrivial rows only if W(3,5) is removed.

### M3 — K1473 L225 (major)

> `t = 3` の全数（何個の 3-ovoid があるか）は未確定（探索は下限のみ）。

Contradicted by L228, added in the second mid-audit edit: '3-ovoid（78 点）の全数 605,800,000 ... （K1476 で全数のみ確定）'. K1476 and independent_w35_m3/result.json give the exact total 302,900,000 through a point -> 605,800,000. The edit fixed the old stale 3-split at L228 but left L225 stale; only the orbit decomposition remains uncomputed.

### M4 — K1474 L64 (major)

> **272 シード・851,125,312 ステップ、すべて `F = 32` で停止。`F = 0` は 0 回。**

The two m=3 campaigns sum to 851,004,608 steps; 851,125,312 is 120,704 too high and does not add up with the 985,125,312 total and the 134,120,704 m=5 count.

### Resolved during the audit

- **R1 K1473 L105 (start snapshot old L102)** — was: > 系 5.2 が予言する「3 個の互いに素な 2-ovoid への分割」は次段の確認課題とする。  
  now: > 系 5.2 が予言する「3 個の互いに素な 2-ovoid への分割」は本項で明示的に確認済み（下の「分類」節）。  
  Fixed in the third edit (ED164E, 05:46 JST). It was a MISMATCH finding (then labelled M3) in the start and mid snapshots; the body L136-L138 already exhibited the partition.
- **R2 K1473 L228 (start snapshot old L221)** — was: > BLP 2009 の系 5.2 が予言する「3 個の互いに素な 2-ovoid への分割」の明示的確認は未了。  
  now: > 3-ovoid（78 点）の全数 605,800,000 とその軌道分解は未計算（K1476 で全数のみ確定）。  
  Replaced in the second edit (35297D, 05:44 JST) by the K1476 total claim. The replacement is supported by K1476, but the edit left L225 stale (now M3).

## 4. Unverifiable claims

| id | item | loc | quote | why |
|---|---|---|---|---|
| U1 | K1473 | L41 / L54 / L56 | 1,253 ノード / 375,389 ノード / 約 114 秒 | Narrative-only in w35-2ovoid-20261201/README.md; no machine-readable node/time record; independent implementations report different counts. |
| U2 | K1473 | L112 | 軌道サイズは `25,920/8` ではなく **1,170,000** | 25,920 is \|PSp(4,3)\| (a W(3,3) quantity); no W(3,5) artifact; the 1,170,000 half is correct. |
| U3 | K1473 | L197-L198 | （1,170,000 / 780,000 / 780,000 / 390,000 / …） | 390,000 is the residual mass of the {0:732,...} class, not a certified single orbit; 'at least 5 orbits' still follows. |
| U4 | K1473 | L175-L176 | Bouyukliev–Fack–Willems–Winne, DCC 41 (2006) の GF(5) 表が `[52,4,40]_5` の同値類を数えている可能性（未読） | Explicitly unread speculation; cannot be verified without the paper. |

U1 groups three related claims (K1473-16/17/18: the two node counts and the wall-clock time); the summary counts unverifiable claims by claim ID (6).

## 5. Internal consistency

| check | verdict | detail |
|---|---|---|
| K1472 table rows vs claimed '20 盤' | FAIL | 19 data rows (13 trivial + 6 nontrivial); '20 盤' appears at L64, L129 and L184. W(3,5) is reported in prose (L162/L185) but has no row. |
| K1472 rank + corank = v for every row | PASS | 19/19 rows satisfy rank+corank=v. |
| K1472 number of counts entries = \|CIS\| | PASS | 18/18 fully numeric rows agree; W(3,7) is a partial row ('m=2,4 を構成'), not a count list. |
| K1472 13 trivial + 6 nontrivial | PASS (table) / FAIL (prose) | 13+6=19 rows is consistent, but the L153 sentence says '6 盤' and then enumerates 7 names (including W(3,5), which is not a row). |
| K1472 closed forms vs table | PASS | rank=1+q(q+1)^2/2 and corank=q(q^2+1)/2 reproduce 10/5, 25/15, 51/34, 91/65, 225/175 for q=2,3,4,5,7. |
| K1473 class table: totals = 3 x p-count; sums | PASS | 390k/1950k/1170k/1170k/270k sum to 4,950,000; p-counts 130k+650k+390k+390k+90k = 1,650,000; each total is 3x its p-count; each histogram sums to 1326. |
| K1473 orbit sizes = \|Sp(4,5)\|/stabiliser | PASS | 9,360,000/8 = 1,170,000; 9,360,000/12 = 780,000; PSp: 4,680,000/4 = 1,170,000, /6 = 780,000. Three explicit orbits sum to 2,730,000. |
| K1473 point/pair identities | PASS | N*52/156 = 1,650,000; N*156/2340 = 330,000; N*1170/9750 = 594,000; 156+1170 = 1326 = C(52,2); 2340+9750 = 12,090 = C(156,2). |
| K1473 4-cycle convention | PASS | n2=138 and standard subgraph count 69 are explicitly distinguished at L81-L82; the orbit table uses 69. |
| K1473 limits vs body (3-partition) | PASS (resolved) | L105 now says the partition is confirmed in this item (third edit, ED164E). This check was FAIL at the start snapshot (old L102) and is recorded as R1. |
| K1473 t=3 total (L225 vs L228/K1476) | FAIL | L225 says 't = 3 の全数 ... は未確定'; L228 (added in the second mid-audit edit) says the total is 605,800,000, determined by K1476 (independent_w35_m3: 302,900,000 through a point, complete). Only the orbit decomposition is uncomputed. |
| K1474 seed/step arithmetic | FAIL | 272 m=3 seeds: phase1 506,991,808 + phase2 344,012,800 = 851,004,608; the body says 851,125,312. With m5=134,120,704 the artifact total is 985,125,312; the item's 851,125,312 + 134,120,704 = 985,246,016, which exceeds its own 985M. |
| K1474 near-miss arithmetic | PASS | 256+26=282; 392+8=400; 150+250=400; 150*17+250*24=8,550=150*57; F=32 for both types (8 bad lines, each off by one: 4*8=32). |
| K1474 W(3,9) extension vs artifact | PASS | all new W(3,9) numbers reproduce independent_w39/result.json: 820/820/10; 128*6,000,000 = 768,000,000; seeds_solved 0; best F=80 with 6 seeds; m=5 8/8; m=4 8/8; m=1 F=576 (8 runs); near-miss {3:800,4:20}, non-concurrent, two 10-line pencils at 130/519, min flip +24, 3 saved same-shape configs. |
| K1474 limits vs total evidence | MINOR | the limits still say '985M ステップの失敗' (the W(3,7) total) after the W(3,9) section added 768,000,000 steps; the item's total evidence is now ~1.75B steps. 985M is not false for W(3,7), but the limits no longer summarize the item. |
| K1474 spectral identity | PASS | F=(16/25)(\|S\|-150)^2+56\|\|w6\|\|^2 verified numerically on W(3,7) for x=0, x=1 and a random 0/1 vector; P6 is idempotent with trace 224. |

### 5.1 Verdict

**FAIL.** The table/closed-form/class/orbit arithmetic is internally sound, but three independent consistency defects remain: (i) K1472 claims 20 measured boards while its table has 19 rows, and its '6 盤' sentence enumerates 7 names; (ii) K1473's limits call the t=3 total undetermined (L225) while L228 cites K1476's exact 605,800,000; (iii) K1474's exact m=3 step count (851,125,312) is 120,704 higher than the artifact sum (851,004,608) and does not add up with its own 985,125,312 total and the 134,120,704 m=5 count.

## 6. Independent recomputation

Built from scratch (finite fields, symplectic polar spaces, exact DFS with unit propagation, exact rational/modular ranks, exact integer counts). The details are in `build_audit.py` and `audit.json`.

| recomputation | result | status |
|---|---|---|
| doily CIS counts and rank | {0:1, 1:6, 2:6, 3:1}; rank 10, corank 5 | PASS |
| W(3,3) CIS counts and rank | {0:1, 1:0, 2:432, 3:0, 4:1}; rank 25, corank 15 | PASS |
| W(3,5) incidence rank | 91 (corank 65) | PASS |
| W(3,7) incidence rank | 225 (corank 175) | PASS |
| stored W(3,5) 2-ovoid line histogram | {2:156}; complement size 104, {4:156} | PASS |
| stored W(3,5) 2-ovoid plane histogram | {7:52, 12:104}; sum 52*31 = 1,612 | PASS |
| W(3,3) hemisystem plane numbers | 20 planes with 5 points, 20 with 8 | PASS |
| collinear triples and third moment | 520 collinear triples; 21,580 non-collinear; sum C(\|S∩pi\|,3) = 24,700 | PASS |
| 4-cycle convention | n2 = 138 pairs with 2 common neighbours; standard 4-cycle subgraphs = 69 | PASS |
| non-isotropic 2-space intersection distribution | 806 two-spaces = 156 isotropic + 650 non-isotropic; {0:88,1:168,2:138,3:168,4:88} | PASS |
| W(3,7) spectral identity | F=(16/25)(\|S\|-150)^2+56\|\|w6\|\|^2 holds; P6 idempotent, trace 224 | PASS |
| W(3,7) m=3 step split | m3 = 506,991,808 + 344,012,800 = 851,004,608; m5 = 134,120,704; total = 985,125,312 | FAIL (against K1474 L64) |
| K1472 closed forms | q=2:10/5, q=3:25/15, q=4:51/34, q=5:91/65, q=7:225/175 | PASS |
| cube t=2 solutions | exactly 2; both are the inscribed parity tetrahedra | PASS |
| K1472 table parse | 19 data rows; 13 trivial + 6 nontrivial; rank+corank=v 19/19 | FAIL (against the '20 盤' prose) |

Key points: doily CIS = 1,6,6,1; W(3,3) CIS = 1,0,432,0,1; W(3,5) incidence rank = 91 (corank 65); W(3,7) incidence rank = 225 (corank 175); stored 2-ovoid line histogram {2:156}; plane histogram {7:52, 12:104} with 52·31 = 1,612; 520 collinear triples, 21,580 non-collinear, third moment 24,700; n2 = 138 pairs with two common neighbours, standard 4-cycle count 69. All of these reproduce the audited values.

## 7. YAML

| item | parse | required | kind/status | topics | relations | artifacts | colon-space | dup keys/lines | links |
|---|---|---|---|---|---|---|---|---|---|
| K1472 | ok | ok | proposition/computed legal | ok (geometry, statistics, maximum-safe, certificates) | 4/4 targets exist (K1470, K1471, K1365, K1466) | 13/13 paths exist | 0 | 0/0 | none |
| K1473 | ok | ok | computation/computed legal | ok (geometry, certificates, statistics) | 3/3 targets exist (K1472, K1471, K1470) | 6/6 paths exist | 0 | 0/0 | none |
| K1474 | ok | ok | computation/computed legal | ok (geometry, search-methods, statistics, certificates) | 3/3 targets exist (K1472, K1473, K1470) | 4/4 paths exist | 0 | 0/0 | none |

`tools/knowledge/check.py` (run against the 6F2E K1473 snapshot) reported no error or warning mentioning K1472/K1473/K1474 (repository-wide: 1109 errors and 25 warnings, none mentioning these items). The later K1473/K1474 edits were body-only and the audit's own YAML checks pass on the final snapshots.

Warnings:

- **K1473**: Artifact note for cis_ranks.py says it builds the W(3,5) board and the exact-t DFS, but the committed script builds only doily, W(3,3) and 3x3 rook (no W(3,5)); the 1,253 / 375,389 node counts appear only in w35-2ovoid-20261201/README.md.
- **K1473**: Artifact list does not cover the central new evidence (independent_count, independent_orbits, independent_partition, independent_w37_m2) nor the new literature source (m-ovoid-moment-sieve-20261201/independent_lit). The paths exist, but they are not declared as artifacts.
- **K1473**: Inline `output/w35_ovoid.json` (L49) and `output/w35_2ovoid_characterisation.json` (L68) are relative paths that do not resolve from the knowledge-item location; the artifact entries use the correct repo-relative paths.
- **K1473**: Body L228 cites K1476 (W(3,5) complete m-ovoid census) but K1476 is not in the relations list and its artifact (research/experiments/m-ovoid-moment-sieve-20261201/independent_w35_m3/result.json) is not in the artifacts list.
- **K1474**: The mid-audit W(3,9) section (L90-L103) is supported by research/experiments/m-ovoid-moment-sieve-20261201/independent_w39/result.json and SUMMARY.md, but neither is in K1474's artifact list (all 4 listed paths still exist).

Verdict: **PASS** — 0 schema errors for all three items; the warnings concern artifact-note accuracy/coverage, not parseability or legality.

## 8. Claim inventory

### K1472 (53 claims)

| id | loc | class | claim | evidence |
|---|---|---|---|---|
| K1472-01 | L133 | **MATCH** | \| PG(2,2) \| 7 \| 7 \| 3 \| yes \| 7 \| 0 \| {0,3} \| 1, 1 \| | research/experiments/cis-constant-intersection-20261201/output/cis_small_boards.json; research/experiments/cis-constant-intersection-20261201/independent_theory/theory_check.json |
| K1472-02 | L134 | **MATCH** | \| PG(2,3) \| 13 \| 13 \| 4 \| yes \| 13 \| 0 \| {0,4} \| 1, 1 \| | same as K1472-01 |
| K1472-03 | L135 | **MATCH** | \| AG(2,2) \| 4 \| 6 \| 2 \| yes \| 4 \| 0 \| {0,2} \| 1, 1 \| | same as K1472-01 |
| K1472-04 | L136 | **MATCH** | \| AG(2,3) \| 9 \| 12 \| 3 \| yes \| 9 \| 0 \| {0,3} \| 1, 1 \| | same as K1472-01 |
| K1472-05 | L137 | **MATCH** | \| AG(3,2) 4 点 \| 8 \| 14 \| 4 \| yes \| 8 \| 0 \| {0,4} \| 1, 1 \| | research/experiments/cis-constant-intersection-20261201/independent_small_designs/result.json |
| K1472-06 | L138 | **MATCH** | \| AG(4,2) 4 点 \| 16 \| 140 \| 4 \| yes \| 16 \| 0 \| {0,4} \| 1, 1 \| | research/experiments/cis-constant-intersection-20261201/independent_small_designs/result.json |
| K1472-07 | L139 | **MATCH** | \| W_11 = 4-(11,5,1) \| 11 \| 66 \| 5 \| yes \| 11 \| 0 \| {0,5} \| 1, 1 \| | research/experiments/cis-constant-intersection-20261201/independent_small_designs/result.json |
| K1472-08 | L140 | **MATCH** | \| W_12 = S(5,6,12) \| 12 \| 132 \| 6 \| yes \| 12 \| 0 \| {0,6} \| 1, 1 \| | research/experiments/cis-constant-intersection-20261201/independent_small_designs/result.json |
| K1472-09 | L141 | **MATCH** | \| W_22 = S(3,6,22) \| 22 \| 77 \| 6 \| yes \| 22 \| 0 \| {0,6} \| 1, 1 \| | research/experiments/cis-constant-intersection-20261201/independent_w2223/result.json |
| K1472-10 | L142 | **MATCH** | \| W_23 = S(4,7,23) \| 23 \| 253 \| 7 \| yes \| 23 \| 0 \| {0,7} \| 1, 1 \| | research/experiments/cis-constant-intersection-20261201/independent_w2223/result.json |
| K1472-11 | L143 | **MATCH** | \| W_24 = S(5,8,24) \| 24 \| 759 \| 8 \| yes \| 24 \| 0 \| {0,8} \| 1, 1 \| | research/experiments/cis-constant-intersection-20261201/independent_w24/result.json |
| K1472-12 | L144 | **MATCH** | \| M(3) 反転平面 \| 10 \| 30 \| 4 \| yes \| 10 \| 0 \| {0,4} \| 1, 1 \| | research/experiments/cis-constant-intersection-20261201/independent_misc/result.json |
| K1472-13 | L145 | **MATCH** | \| M(5) 反転平面 \| 26 \| 130 \| 6 \| yes \| 26 \| 0 \| {0,6} \| 1, 1 \| | research/experiments/cis-constant-intersection-20261201/independent_misc/result.json |
| K1472-14 | L146 | **MATCH** | \| doily GQ(2,2) \| 15 \| 15 \| 3 \| no \| 10 \| **5** \| {0,1,2,3} \| 1, 6, 6, 1 \| | research/experiments/cis-constant-intersection-20261201/independent_gq/result.json; research/experiments/cis-constant-intersection-20261201/output/cis_ranks.json |
| K1472-15 | L147 | **MATCH** | \| W(3,3) \| 40 \| 40 \| 4 \| no \| 25 \| **15** \| {0,2,4} \| 1, 432, 1 \| | research/experiments/cis-constant-intersection-20261201/independent_gq/result.json; research/experiments/cis-constant-intersection-20261201/output/cis_ranks.json |
| K1472-16 | L148 | **MATCH** | \| 3x3 rook \| 9 \| 6 \| 3 \| no \| 5 \| **4** \| {0,1,2,3} \| 1, 6, 6, 1 \| | research/experiments/cis-constant-intersection-20261201/independent_misc/result.json; research/experiments/cis-constant-intersection-20261201/output/cis_ranks.json |
| K1472-17 | L149 | **MATCH** | \| 2x2x2 cube（12 面相平面） \| 8 \| 12 \| 4 \| no \| 7 \| **1** \| {0,2,4} \| 1, 2, 1 \| | research/experiments/cis-constant-intersection-20261201/independent_misc/result.json |
| K1472-18 | L150 | **MATCH** | \| W(3,4) \| 85 \| 85 \| 5 \| no \| 51 \| **34** \| {0,1,2,3,4,5} \| 1, 120, 28,800, 28,800, 120, 1 \| | research/experiments/w35-2ovoid-20261201/independent_w34/result.json |
| K1472-19 | L151 | **MATCH** | \| W(3,7)（部分） \| 400 \| 400 \| 8 \| no \| 225 \| **175** \| ⊇ {0,2,4,6,8} \| m=2,4 を構成 \| | research/experiments/w35-2ovoid-20261201/independent_w37/result.json; research/experiments/w35-2ovoid-class-20261201/independent_w37_m2/result.json |
| K1472-20 | L64 / L129 / L184 | **MISMATCH** | および 20 盤での計算。 ／ ## 20 盤の実測 ／ 本項は 20 盤の計算で確定させた | own parse of the table in the same item (see AUDIT §5) |
| K1472-21 | L153 | **MATCH** | CIS が自明な 13 盤はすべて 2-設計。 | own table parse (13 rows marked 2-design=yes); independent_small_designs / independent_misc |
| K1472-22 | L153 | **MISMATCH** | 非自明な 6 盤（doily・W(3,3)・W(3,4)・W(3,5)・3x3 rook・cube・W(3,7)）はすべて 2-設計でない。 | own parse of the table and of this sentence |
| K1472-23 | L177 | **MATCH** | doily（srg(15,6,1,3)、固有値 6, 1⁹, (−3)⁵） | own recompute: collinearity graph parameters and eigenvalue multiplicities (AUDIT §6); independent_gq/result.json spectrum |
| K1472-24 | L178 | **MATCH** | W(3,3)（srg(40,12,2,4)、固有値 12, 2²⁴, (−4)¹⁵） | own recompute (AUDIT §6); independent_gq/result.json |
| K1472-25 | L176 | **MATCH** | rank(A) = 1 + q(q+1)²/2 | own arithmetic for q=2,3,4,5,7: 10,25,51,91,225 (AUDIT §6) |
| K1472-26 | L176 | **MATCH** | 余階数 = q(q²+1)/2 | own arithmetic for q=2,3,4,5,7: 5,15,34,65,175 (AUDIT §6) |
| K1472-27 | L30 / L65 / L185 | **MATCH** | doily・W(3,3)・W(3,5) の rank と余階数（10/25/91、5/15/65） | research/experiments/cis-constant-intersection-20261201/independent_gq/result.json |
| K1472-28 | L48 | **MATCH** | W(3,4) の完全な CIS（1, 120, 28,800, 28,800, 120, 1）と rank 51・余階数 34 | research/experiments/w35-2ovoid-20261201/independent_w34/result.json |
| K1472-29 | L147 / L179 | **MATCH** | W(3,3) の 15 次元核が 432 個のヘミシステムを運んでいる。 | independent_gq/result.json counts {2:432}; K1471 (432 = 216 complement pairs = 1 class) |
| K1472-30 | L57 / L143 | **MATCH** | W_24 の rank 24（フルランク） | research/experiments/cis-constant-intersection-20261201/independent_w24/result.json |
| K1472-31 | L125 | **MATCH** | j=2 が 66t = 528 | own algebra from W_24 (v=24,b=759,k=8,r=253,lambda2=77): 77*3t(3t-1)/2 = 759*t(t-1)/2 reduces to 66t=528 |
| K1472-32 | L125 | **MATCH** | j=3 が 32t² − 285t + 232 = 0 を与え、解は t = 0, 8 のみ | own algebra; independent_w24 moment_check |
| K1472-33 | L126 | **MATCH** | W_22 では j=1 が t=1,2,4,5 を落とし | own algebra: W_22 S(3,6,22), r=21,b=77 => \|S\|=11t/3, so t must be a multiple of 3; t=1,2,4,5 are excluded |
| K1472-34 | L126 | **MATCH** | 77·C(3,2) = 231 ≠ 5·C(11,2) = 275 | own algebra (t=3 => \|S\|=11; lambda2=5,b=77) |
| K1472-35 | L60 / L141-L142 | **MATCH** | W_22 と W_23 の自明スペクトル | research/experiments/cis-constant-intersection-20261201/independent_w2223/result.json |
| K1472-36 | L63 / L139-L140 | **MATCH** | W_11（4-(11,5,1)）・W_12（S(5,6,12)） | research/experiments/cis-constant-intersection-20261201/independent_small_designs/result.json |
| K1472-37 | L155 | **MATCH** | 立方体盤（面と対角面の 12 枚）の t=2 はちょうど 2 個で、立方体に内接する 2 個の正四面体である。 | own brute force: 12 coplanar 4-subsets of {0,1}^3, exactly 2 exact-t=2 sets, and they are the two parity tetrahedra (all 12 blocks met in 2 points) |
| K1472-38 | L156 | **MATCH** | AG(3,2) の 14 枚（アフィン平面）に増やすと rank が 7 から 8 に上がり | independent_misc/result.json: cube rank 7; AG(3,2) 4-point blocks rank 8 |
| K1472-39 | L162 / L185 | **MATCH** | W(3,5) は CIS = {0,2,3,4,6} | research/experiments/cis-constant-intersection-20261201/independent_gq/result.json; research/experiments/w35-2ovoid-20261201/independent_cisfacts/result.json |
| K1472-40 | L185 | **MATCH** | W(3,5) は ...（t=1,5 が空） | independent_gq/result.json per_t counts {1:0,5:0}; independent_cisfacts m=1,5 exhaustive |
| K1472-41 | L151 / L186 | **MATCH** | W(3,7) は m=4（200 点）と m=2（100 点）を構成済み | research/experiments/w35-2ovoid-20261201/independent_w37/result.json (m=4, 200 points); research/experiments/w35-2ovoid-class-20261201/independent_w37_m2/result.json (m=2, 100 points) |
| K1472-42 | L186 | **MATCH** | 定理 5.1 と系 5.2 により偶数 m（2,4,6）は存在するので CIS ⊇ {0,2,4,6,8}、未決は m=3,5 のみ。 | research/experiments/w35-2ovoid-20261201/independent_lit/LIT.md (BLP Thm 5.1 / Cor 5.2); research/experiments/m-ovoid-moment-sieve-20261201/independent_lit/lit.json |
| K1472-43 | L187 | **MATCH** | 175 次元の (−8) 固有空間 | independent_w37/result.json rank_certificate: kernel dim 175 = multiplicity of -8 |
| K1472-44 | L160-L162 | **MATCH** | 既知の範囲では q の偶奇が CIS の形を支配する（q=7 の m=3,5 は未決なので一般則ではない） | independent_w34 (q=4 full interval), independent_gq (q=2 full, q=3 {0,2,4}), independent_cisfacts (q=5 {0,2,3,4,6}) |
| K1472-45 | L54 | **MATCH** | 3 つの証明（判定条件・設計障害・GQ の余階数）と 7 盤の数値照合（不一致 0） | research/experiments/cis-constant-intersection-20261201/independent_theory/theory_check.json |
| K1472-46 | L99 | **MATCH** | A^T A = (r − λ) I + λ J | own recompute for W(3,q): A^T A = A_coll + (q+1)I exactly (q=2,3,5,7); independent_theory/THEORY.md |
| K1472-47 | L102 | **MATCH** | 右辺は固有値 r − λ > 0 と r − λ + λv = rk > 0 を持つ | own algebra: r(k-1)=lambda(v-1) => r-lambda+lambda v = rk |
| K1472-48 | L104-L106 | **MATCH** | よって rank(A) = v。... 2-設計（λ < r）の CIS は常に {0, k} | own algebra + independent_theory/THEORY.md; all 13 2-design rows have rank v |
| K1472-49 | L83 | **MATCH** | t·b = Σ_B \|S ∩ B\| = r·\|S\| | own double counting; K1470 ceiling lemma |
| K1472-50 | L88 | **MATCH** | K(s) = s·b/r が達成される ⟺ s ∈ CIS(盤) | own derivation from K1470 equality case; K1470 |
| K1472-51 | L120 | **MATCH** | λ_j · C(\|S\|, j) = b · C(t, j) | own double counting of j-subsets in blocks |
| K1472-52 | L111 | **MATCH** | 中間の天井が達成されるのは 2-設計でない盤に限る。 | consequence of the rank theorem; independent_theory/THEORY.md |
| K1472-53 | L179 | **MATCH** | W(3,3) の 15 次元核が 432 個のヘミシステムを運んでいる。 | independent_gq counts 432; own DFS 432; K1471 census |

### K1473 (86 claims)

| id | loc | class | claim | evidence |
|---|---|---|---|---|
| K1473-01 | L162 | **MATCH** | \| {0:660, 1:552, 2:114} \| 130,000 \| 390,000 \| | independent_count/result.json class_details[0] |
| K1473-02 | L163 | **MATCH** | \| {0:684, 1:504, 2:138} \| 650,000 \| **1,950,000** \| | independent_count/result.json class_details[1] |
| K1473-03 | L164 | **MATCH** | \| {0:720, 1:432, 2:174} \| 390,000 \| 1,170,000 \| | independent_count/result.json class_details[2] |
| K1473-04 | L165 | **MATCH** | \| {0:732, 1:408, 2:186} \| 390,000 \| 1,170,000 \| | independent_count/result.json class_details[3] |
| K1473-05 | L166 | **MATCH** | \| {0:780, 1:312, 2:234} \| 90,000 \| 270,000 \| | independent_count/result.json class_details[4] |
| K1473-06 | L187 | **MATCH** | \| 保存 + new1 \| {0:684, 1:504, 2:138} \| 69 \| 8 \| 8 / 4 \| **1,170,000** \| | independent_orbits/result.json examples[0..1] |
| K1473-07 | L188 | **MATCH** | \| new2 \| {0:720, 1:432, 2:174} \| 87 \| 12 \| 12 / 6 \| **780,000** \| | independent_orbits/result.json examples[2] |
| K1473-08 | L189 | **MATCH** | \| new3–new5 \| {0:684, 1:504, 2:138} \| 69 \| 12 \| 12 / 6 \| **780,000** \| | independent_orbits/result.json examples[3..5] |
| K1473-09 | L206 | **MATCH** | \| 1 点 \| 52 \| 156 \| `N·52/156 = N/3 = 1,650,000`（実測と一致） \| | independent_count/result.json total_count=1,650,000 through p |
| K1473-10 | L207 | **MATCH** | \| 共線対 \| 156 \| 2,340 \| `N·156/2340 = N/15 = 330,000` \| | arithmetic from N=4,950,000; 156 collinear pairs per 2-ovoid, 2340 ambient collinear pairs |
| K1473-11 | L208 | **MATCH** | \| 非共線対 \| 1,170 \| 9,750 \| `N·1170/9750 = N/8.333 = 594,000` \| | arithmetic from N=4,950,000; C(52,2)-156=1170, C(156,2)-2340=9750 |
| K1473-12 | L48 | **MATCH** | `W(3,5)`（156 点、156 直線、各直線 6 点） | independent_cisfacts/result.json board; own recompute (AUDIT §6) |
| K1473-13 | L51 | **MATCH** | サイズ: `52 = 2·(5²+1)`（天井 `m(q²+1)` の `m=2`） | arithmetic; independent_cisfacts double_counting |
| K1473-14 | L52 | **MATCH** | 直線交差のヒストグラム: `{2: 156}`（全直線がちょうど 2 点） | output/w35_ovoid.json histogram {2:156}; own recompute |
| K1473-15 | L53 | **MATCH** | 補集合はサイズ 104 で各直線とちょうど 4 点 → 4-ovoid | own recompute: complement size 104, line histogram {4:156} |
| K1473-16 | L54 | **UNVERIFIABLE** | 探索: 単位伝播つき DFS、375,389 ノード | w35-2ovoid-20261201/README.md L14 (narrative only); no result.json records this node count |
| K1473-17 | L54 | **UNVERIFIABLE** | 約 114 秒 | w35-2ovoid-20261201/README.md L14 (narrative only); no timing artifact |
| K1473-18 | L41 / L56 | **UNVERIFIABLE** | t=1 は 1,253 ノードで 0 解 | w35-2ovoid-20261201/README.md L13 (narrative only) |
| K1473-19 | L41 / L56 | **MATCH** | 0 解（W(3,5) に ovoid は無い） | independent_gq per_t t=1 n_solutions_01=0; independent_cisfacts m=1 exhaustive 0 |
| K1473-20 | L57 | **MATCH** | 既に MILP で構成済み（`independent_q5`、各直線ちょうど 3 点） | research/experiments/w33-hemisystem-20261201/independent_q5/result.json |
| K1473-21 | L60 / L132 | **MATCH** | CIS(W(3,5)) = {0, 2, 3, 4, 6} | independent_gq counts; independent_cisfacts per_m |
| K1473-22 | L68-L69 | **MATCH** | 52 平面が 7 点、104 平面が 12 点... 合計は `52·31 = 1,612 = 52·7 + 104·12` | output/w35_2ovoid_characterisation.json; own recompute (156 planes) |
| K1473-23 | L70 | **MATCH** | 平面 `H` の根基は 1 点 `r` で、`\|S ∩ H\| = 7 ⟺ r ∈ S`、そうでなければ 12。 | own recompute over all 156 planes: unique radical, rule holds 156/156 |
| K1473-24 | L72 | **MATCH** | `\|S ∩ p^⊥\| = 1 + (q+1)(m−1) = 1 + 6·1 = 7`、`p ∉ S` のとき `m(q+1) = 12` | own recompute + standard m-ovoid plane count; independent_verify |
| K1473-25 | L73 | **MATCH** | `q=3` の hemisystem（`m=2`）では同じ式が `{5, 8}` を与え、実測と一致する。 | own recompute on a W(3,3) hemisystem: 20 planes with 5 points, 20 with 8 |
| K1473-26 | L75 | **MATCH** | 「m-ovoid ⟹ 平面交差が 2 値」は Bamberg–Law–Penttila 2009 §4 で示されている | research/experiments/m-ovoid-moment-sieve-20261201/independent_lit/lit.json claim A1 (BLP 2009 §4, immediately after Cor 4.5) |
| K1473-27 | L76 | **MATCH** | 逆（2 値 ⟹ m-ovoid）は本項では主張しない。 | research/experiments/m-ovoid-moment-sieve-20261201/independent_lit/lit.json claim A2 (converse not stated in BLP; proof obligation) |
| K1473-28 | L77 | **MATCH** | `S` の各点は `S` 内にちょうど 6 個の共線相手を持つ | independent_verify collinear_partners_histogram {6:52}; own recompute |
| K1473-29 | L78 | **MATCH** | 誘導共線グラフは 52 頂点 156 辺・6 正則・**三角形なし** | independent_verify induced_graph; own recompute |
| K1473-30 | L79 | **MATCH** | 直線 `L ↦ S ∩ L` は 156 本の直線と 156 本の辺の全単射 | independent_verify lines_to_edges; own recompute |
| K1473-31 | L80 | **MATCH** | グラフは内周 4・連結・二部でなく、強正則でもない | independent_verify induced_graph (girth 4, connected, bipartite False, strongly_regular False); own recompute |
| K1473-32 | L80 | **MATCH** | 非辺の共通隣接数は `0/1/2` が 528/504/138 | independent_verify mu_distribution {0:528,1:504,2:138}; own recompute |
| K1473-33 | L81-L82 | **MATCH** | 共通隣接数の総和 `n₂ = 138` ... `n₂/2 = 69` を数える流儀（標準） | own recompute n2=138, standard 4-cycle subgraphs=69; independent_count four_cycles_convention_note |
| K1473-34 | L81 | **MATCH** | `D8`（位数 8）が自己同型群 | independent_verify aut_group_structure 'D8 (order 8)'; aut group order 8 |
| K1473-35 | L83-L84 | **MATCH** | 固定群は `PSp(4,5)`（位数 4,680,000）で位数 **4**（`Z/2 × Z/2`。`Sp(4,5)` では 8）、軌道サイズ **1,170,000**。`Sp(4,5)`（位数 9,360,0... | independent_verify orbit_size 1,170,000; stabiliser 4 in PSp, 8 in Sp; independent_struct stabiliser_orders |
| K1473-36 | L112 | **MATCH** | `\|Sp(4,5)\| = 5^4·(5^2−1)·(5^4−1) = 9,360,000` | own arithmetic: 625*24*624 = 9,360,000; /2 = 4,680,000 |
| K1473-37 | L85 | **MATCH** | クラス B の固定群は 12、軌道サイズ 780,000。 | independent_struct stabiliser_orders new_2ovoid_other_orbit=12; orbit 780,000 |
| K1473-38 | L92 | **MATCH** | `q` 偶数: `1 <= m <= q` のすべてが存在 | research/experiments/w35-2ovoid-20261201/independent_lit/LIT.md (CCEM 2008); independent_w34 (q=4: m=1..4 all exist) |
| K1473-39 | L93-L98 | **MATCH** | `q` 奇数: `m = 2` が存在し、したがってすべての偶数 `m` が存在する... 系 5.2 ... `q = 5` では 156 点が 3 個の互いに素な 52 点 2-ovoid に分割される。 | independent_lit/LIT.md (BLP Thm 5.1/Cor 5.2); independent_partition/result.json |
| K1473-40 | L99-L100 | **MATCH** | 奇数 `m` のうち `(q+1)/2` 以外は、`m = 1` と `m = q` ... を除いて未解決（... 問い 9.3(a)） | independent_lit/LIT.md (Question 9.3(a), Question 9.1) |
| K1473-41 | L105 | **MATCH** | 系 5.2 が予言する「3 個の互いに素な 2-ovoid への分割」は本項で明示的に確認済み（下の「分類」節）。 | independent_partition/result.json and L136-L138 of the same item |
| K1473-42 | L112 | **UNVERIFIABLE** | 軌道サイズは `25,920/8` ではなく **1,170,000** | no artifact contains 25,920/8; 25,920 = \|PSp(4,3)\|, a W(3,3) group order (K1471: 51,840/120 = 432) |
| K1473-43 | L114 | **MATCH** | 5 点を固定した完全 DFS で **2,420 通りの完成** | independent_struct second_2ovoid_search completions=2420 |
| K1473-44 | L114 | **MATCH** | そのうち 5 個の新しい 2-ovoid を検証 | independent_struct new_sets_captured=5 |
| K1473-45 | L115-L117 | **MATCH** | したがって **2-ovoid は少なくとも 2 個の `Sp(4,5)` 軌道を持つ**。 | independent_struct indices_in_same_orbit=[1], other=[0,2,3,4]; stabiliser 12; independent_orbits confirms three orbits |
| K1473-46 | L119 | **MATCH** | `{0:684, 1:504, 2:138}`（保存したもの）対 `{0:720, 1:432, 2:174}`（別軌道） | independent_struct invariants_compared; independent_orbits |
| K1473-47 | L125 | **MATCH** | W(3,5) の spread は存在する... ちょうど 300 個（全数） | output/w35_spreads.json spreads=300; independent_struct spread census 300 |
| K1473-48 | L127-L128 | **MATCH** | `W(3,5)` は GQ(2,4) 部分四角形を持たない（27 点・45 本の 3 点直線... order (4,2) も infeasible、(5,5) は feasible） | independent_struct hypothesis (c) MILP: (2,4) infeasible, (4,2) infeasible, (5,5) feasible |
| K1473-49 | L129 | **MATCH** | `F_5^4` の 2 次元部分空間は 806 個で、156 個が等方（直線）、650 個が非等方。 | own recompute: 806 two-spaces, 156 isotropic, 650 non-isotropic |
| K1473-50 | L130 | **MATCH** | 非等方 2-空間は 6 点を持つ（`q+1`） | independent_struct (g); own recompute |
| K1473-51 | L131 | **MATCH** | `{0:88, 1:168, 2:138, 3:168, 4:88}` | independent_verify two_space_intersections; own recompute |
| K1473-52 | L132 | **MATCH** | CIS(W(3,5)) = {0,2,3,4,6} は独立実装（MILP と完全 DFS）でも再確認された | independent_cisfacts per_m; independent_gq |
| K1473-53 | L136-L138 | **MATCH** | BLP 2009 系 5.2 の分割が q=5 で実現する... S1, S2, S3 は互いに素で全 156 点を覆う（各 `{2:156}`） | independent_partition/result.json: pairwise intersections 0, union 156, each {2:156} |
| K1473-54 | L140 | **MATCH** | S1, S2 = {0:684, 1:504, 2:138}、S3 = {0:780, 1:312, 2:234} | independent_partition common_neighbour_histograms |
| K1473-55 | L142 | **MATCH** | `S1` に互いに素な 2-ovoid はちょうど 4 個、クラス B の 2-ovoid には 54 個。 | independent_partition complete_count.json (4, complete); complete_count_from_classB.json (54, complete) |
| K1473-56 | L143 | **MATCH** | 分割の型も `(A,A,B)` と `(B,B,B)` の両方が存在する。 | independent_partition SUMMARY/examples.json (AAB and BBB explicit); classB census: (B,A,A)=26, (B,B,B)=28 |
| K1473-57 | L145 | **MATCH** | PG(3,5) の非等方直線を含めると **520 個の 3 点共線**がある | own recompute over all 806 two-spaces: sum C(\|S∩L\|,3) = 520 |
| K1473-58 | L147 | **MATCH** | `Σ_π C(\|S∩π\|,3) = 52·C(7,3) + 104·C(12,3) = 24,700` | own recompute: plane-histogram sum = 24,700 |
| K1473-59 | L148 | **MATCH** | `21,580 + 6·520 = 24,700`（非共線 21,580 組は 1 平面、共線 520 組は 6 平面） | own recompute: C(52,3)-520 = 21,580; 21,580+6*520 = 24,700 |
| K1473-60 | L152 | **MATCH** | 5^6 通りの出発配置 | research/experiments/w35-2ovoid-class-20261201/independent_count/count.c (5^6 = 15625 starts); SUMMARY.md |
| K1473-61 | L153 | **MATCH** | 10,880,977 ノード、98 秒 | independent_count/result.json nodes=10880977, seconds=98.062 |
| K1473-62 | L153 | **MATCH** | 点推移性から全数は `3 × 1,650,000 = 4,950,000` | independent_count total_count=1,650,000 through p; total_2ovoids_implied=4,950,000; second fixed point p=1 also 1,650,000 |
| K1473-63 | L155-L156 | **MATCH** | 独立な Python 実装が 200 スライスで | independent_count python_crosscheck: n_starts=200, c_solutions=17930, python_solutions=17930, solution_sets_equal=True |
| K1473-64 | L156 | **MATCH** | `p=1` からの再実行も同じ 1,650,000 を与えた | independent_count second_fixed_point_confirmation: fixed_point=1, total_count=1,650,000 |
| K1473-65 | L158 | **MATCH** | 1326 対のうち共線 156 対は常に 0 | C(52,2)=1326; 156 collinear pairs; own recompute triangle-free => adjacent pairs have 0 common neighbours |
| K1473-66 | L168-L169 | **MATCH** | 保存した 2-ovoid のクラスは 2 番目（全数 1,950,000）で、既知の 2 軌道のサイズ 1,170,000 と 780,000 の和にちょうど一致する。 | independent_count class_details[1] implied_total=1,950,000; independent_orbits orbit sizes 1,170,000 and 780,000 |
| K1473-67 | L171 | **MATCH** | 文献には 2-ovoid の全数も分類も見当たらない | research/experiments/m-ovoid-moment-sieve-20261201/independent_lit/LIT.md §2.2 and lit.json answers.a_52_7_12_classified_or_counted (search result; no count/classification found) |
| K1473-68 | L172 | **MATCH** | De Finis 1986 が Singer ovoid 2 個の | research/experiments/m-ovoid-moment-sieve-20261201/independent_lit/LIT.md §2.1 and lit.json claim A4 (secondary via Innamorati–Zuanni 2018 §3; De Finis primary unread) |
| K1473-69 | L173 | **MATCH** | Innamorati–Zuanni 2018 の admissible triple (7,12,52) | research/experiments/m-ovoid-moment-sieve-20261201/independent_lit/lit.json claim A3 (IZ2018 Remark 3.3) |
| K1473-70 | L174 | **MATCH** | 射影 2 重み符号 `[52,4,40]_5` とも同値 | research/experiments/m-ovoid-moment-sieve-20261201/independent_lit/lit.json claim A7 (Brouwer dictionary; [52,4] instantiation inferred) |
| K1473-71 | L175-L176 | **UNVERIFIABLE** | Bouyukliev–Fack–Willems–Winne, DCC 41 (2006) の GF(5) 表が `[52,4,40]_5` の同値類を数えている可能性（未読） | research/experiments/m-ovoid-moment-sieve-20261201/independent_lit/lit.json 'unread' list (HIGH risk, GF(5) tables unread) |
| K1473-72 | L174 | **MATCH** | 新規なのは**全数・クラス・軌道**のデータであって対象ではない。 | research/experiments/m-ovoid-moment-sieve-20261201/independent_lit/lit.json verdict FactA: count 4,950,000 / >=5 classes / 5 orbits not found; existence/parameters classical |
| K1473-73 | L191-L193 | **MATCH** | 分離には `\|Aut(Γ)\|`（8 対 12）と隣接スペクトル（相異なる固有値 38 個 対 34 個）が要る。 | independent_orbits: stored distinct_eigenvalues 38, new3 34; Aut 8 vs 12 |
| K1473-74 | L196 | **MATCH** | 分布 `{0:720, …}` の 1,170,000 も `780,000 + 390,000` に分かれる。 | independent_count class totals + independent_orbits orbit sizes |
| K1473-75 | L197 | **MATCH** | `W(3,5)` の 2-ovoid は少なくとも 5 軌道 | independent_count class totals (residual 1,830,000 after the four listed sizes) + independent_orbits (3 explicit orbits) |
| K1473-76 | L197-L198 | **UNVERIFIABLE** | （1,170,000 / 780,000 / 780,000 / 390,000 / …） | independent_count class_details[3]: 390,000 is the residual mass of class {0:732,...}, not a certified single orbit |
| K1473-77 | L210 | **MATCH** | 1 点を通る数 `1,650,000` は**無条件の完全数え上げ**で確定している。 | independent_count total_count=1,650,000 (complete C enumeration); p=1 re-run same |
| K1473-78 | L207 / L211 | **MATCH** | 対を通る数は上の恒等式から `330,000`（共線） | arithmetic identity N*156/2340 = 330,000 (derived, not enumerated) |
| K1473-79 | L208 / L211 | **MATCH** | `594,000`（非共線） | arithmetic identity N*1170/9750 = 594,000 (derived, not enumerated) |
| K1473-80 | L212 | **MATCH** | 既知の 2 軌道（1,170,000 と 780,000）だけを数えた `130,000` と `234,000` は | independent_count2 case_collinear=130,000, case_noncollinear=234,000; count_is_exact_for_known_orbits=True |
| K1473-81 | L214 | **MATCH** | DPLL で 30M ノード/ケースの上限に達した | independent_count2 dpll_status: node_cap_tested_per_case=30,000,000; exhaustive_enumeration_completed=False |
| K1473-82 | L219-L220 | **MATCH** | `W(3,7)` の 2-ovoid（100 点...）（128 シード中 93 成功、中央値 105,641 ステップ） | research/experiments/w35-2ovoid-class-20261201/independent_w37_m2/result.json: size 100, seeds_tried 128, seeds_solved 93, median_steps_to_solve 105641 |
| K1473-83 | L220 | **MATCH** | 平面交差は `p ∈ S` で 9、`p ∉ S` で 16 | independent_w37_m2 hyperplane_identity_m2: sum 5700, n_planes 100/300 |
| K1473-84 | L225 | **MISMATCH** | `t = 3` の全数（何個の 3-ovoid があるか）は未確定（探索は下限のみ）。 | L228 of the same item; research/knowledge/items/K1476-w35-complete-movoid-census.md; research/experiments/m-ovoid-moment-sieve-20261201/independent_w35_m3/result.json |
| K1473-85 | L226-L227 | **MATCH** | `m = 2` の全数は 4,950,000 と確定したが、**軌道分解は未完成** | independent_count 4,950,000; independent_orbits 3 orbits; arithmetic 1,170,000+780,000+780,000 |
| K1473-86 | L228 | **MATCH** | 3-ovoid（78 点）の全数 605,800,000 とその軌道分解は未計算（K1476 で全数のみ確定）。 | research/knowledge/items/K1476-w35-complete-movoid-census.md; research/experiments/m-ovoid-moment-sieve-20261201/independent_w35_m3/result.json (total_through_p 302,900,000, implied_total 605,800,000, complete true, 128.36 s) |

### K1474 (45 claims)

| id | loc | class | claim | evidence |
|---|---|---|---|---|
| K1474-01 | L34 | **MATCH** | W(3,7) = GQ(7,7)（400 点、400 直線、各直線 8 点） | independent_w37_m3/result.json board; independent_w37/result.json board |
| K1474-02 | L34 | **MATCH** | 3-ovoid（150 点、全直線とちょうど 3 点） | arithmetic m(q²+1) = 3*50 = 150; 3 points per line |
| K1474-03 | L42-L45 | **MATCH** | Bamberg–Law–Penttila ... 「larger characteristic では `W(3,q)` の 3-ovoid は存在しない」と**予想**し、**問い 9.1** ... | research/experiments/w35-2ovoid-20261201/independent_lit/LIT.md (Question 9.1, conjecture); m-ovoid lit.json BLP2009 notes |
| K1474-04 | L47-L48 | **MATCH** | `q = 7` では既知の `m` は偶数（0,2,4,6,8）と `m=1,7` の非存在だけで、 | independent_lit; K1472 L186 (same status); BLP Thm 5.1/Cor 5.2 |
| K1474-05 | L52-L53 | **MATCH** | `z = 2x − 1 ∈ {±1}^{400}` ... `Σ_{p∈L} z_p = 2m − 8` | independent_w37_m3/result.json method; own derivation |
| K1474-06 | L56 | **MATCH** | `F(z) = Σ_L ( Σ_{p∈L} z_p − (2m−8) )²` | independent_w37_m3/result.json method; SUMMARY.md |
| K1474-07 | L64 | **MATCH** | **272 シード** | independent_w37_m3/result.json seeds_tried_m3=272; phase1 208 + phase2 64 |
| K1474-08 | L64 | **MISMATCH** | - **272 シード・851,125,312 ステップ、すべて `F = 32` で停止。`F = 0` は 0 回。** | independent_w37_m3/SUMMARY.md campaign table; phase1_seeds.txt + phase2_seeds.txt sums; result.json total_tabu_steps=985,125,312 |
| K1474-09 | L65 | **MATCH** | `m = 5` ... 64 シード | independent_w37_m3/result.json seeds_tried_m5=64; m5_seeds.txt 64 lines |
| K1474-10 | L65 | **MATCH** | 134M ステップ | independent_w37_m3/SUMMARY.md: 134,120,704 steps; m5_seeds.txt sum |
| K1474-11 | L64-L65 | **MATCH** | すべて `F = 32` で停止 ... すべて `F = 32` | independent_w37_m3/result.json best_penalty=32; SUMMARY: min=median=max=32 for m=3 and m=5 |
| K1474-12 | L64 | **MATCH** | `F = 0` は 0 回 | independent_w37_m3/result.json seeds_solved=0; total_tabu_steps positive |
| K1474-13 | L69 | **MATCH** | 近接解 282 個 | independent_w37_m3/result.json near_miss 256+26=282; SUMMARY (272 seeds + 10 probe reruns) |
| K1474-14 | L71 | **MATCH** | 392 本の直線はちょうど 3 点を含み、**残り 8 本がすべて 1 点 `p` を通る直線**に集中する | independent_w37_m3/result.json line_histogram {3:392,4:8}/{2:8,3:392}; SUMMARY 282/282 concurrency check |
| K1474-15 | L72 | **MATCH** | 256 個は `\|S\| = 151` で 8 本が 4 点（`p ∉ S`、`p^⊥` の点数 32） | independent_w37_m3/result.json near_miss A_size_151 count=256, plane histogram 32:1, structure p not in S |
| K1474-16 | L73 | **MATCH** | 26 個は `\|S\| = 149` で 8 本が 2 点（`p ∈ S`、`p^⊥` の点数 9） | independent_w37_m3/result.json near_miss B_size_149 count=26, plane histogram 9:1, structure p in S |
| K1474-17 | L74 | **MATCH** | 単一 flip の最小増分 `+24` | independent_w37_m3/result.json local_minimality min_single_flip_delta_F=24 |
| K1474-18 | L74 | **MATCH** | 2-flip でも `+52` | independent_w37_m3/result.json min_two_flip_delta_F=52 |
| K1474-19 | L78 | **MATCH** | srg(400,56,6,8) | independent_w37/result.json collinearity_graph SRG(400,56,6,8); own recompute |
| K1474-20 | L78 | **MATCH** | 固有値 `56¹, 6²²⁴, (−8)¹⁷⁵` | independent_w37/result.json spectrum; own recompute multiplicities 1,224,175 |
| K1474-21 | L82 | **MATCH** | F = (16/25)(\|S\| − 150)² + 56‖w₆‖²,      w₆ = E₆ x | own exact numerical check on W(3,7): x=0 F=14400, x=1 F=40000, random n=147 F=2992; P6 idempotent with trace 224 (AUDIT §6) |
| K1474-22 | L85 | **MATCH** | `F = 0` は `\|S\| = 150` と `w₆ = 0` を同時に要求する | own algebra: both terms are nonnegative; K1474-21 |
| K1474-23 | L86 | **MATCH** | 近接解は `‖w₆‖² = 14/25` に位置する | SUMMARY.md (\|S\|=149: \|\|w6\|\|^2=0.56); arithmetic from F=32 and K1474-21: (16/25)(1)^2 + 56*(14/25) = 0.64+31.36 = 32 |
| K1474-24 | L87-L88 | **MATCH** | 平面交差は 2 値 `{17, 24}`（17 が 150 面、24 が 250 面、 | independent_w37_m3/result.json hypothetical_plane_histogram {17:150,24:250} |
| K1474-25 | L88 | **MATCH** | `150·17 + 250·24 = 8,550 = 150·57` | own arithmetic: 2550+6000=8550; 150*57=8550 |
| K1474-26 | L107 | **MATCH** | 985M ステップの失敗 | independent_w37_m3/result.json total_tabu_steps=985,125,312 |
| K1474-27 | L108 | **MATCH** | 完全 DFS（伝播つき）は 7.5M ノード/60 秒で上限に達し | independent_w37_m3/result.json secondary_strategy m3_nodes_explored=7,471,104, m3_seconds=60.0 |
| K1474-28 | L111 | **MATCH** | `W(3,7)` の 2-ovoid（100 点）と 4-ovoid（200 点） | independent_w37_m2 (m=2, 100 points); independent_w37 (m=4, 200 points) |
| K1474-29 | L35 | **MATCH** | m=2 と m=4 は同じ手法で容易に構成でき（それぞれ 128 シード中 93、8/8 成功） | independent_w37_m2 campaigns.m2 128/93; m4_sanity 8/8 |
| K1474-30 | L66 | **MATCH** | 同じ実装で `m = 2` は 128 シード中 93 成功、`m = 4` は 8/8 成功。 | independent_w37_m2 result |
| K1474-31 | L82 | **MATCH** | `w₆ = E₆ x` | SUMMARY.md notation; own P6 projector construction |
| K1474-32 | L35 | **MATCH** | m=3 で 272 シード・851M ステップ、m=5（補集合）で 64 シード・134M ステップ | independent_w37_m3 result/SUMMARY; the rounded 851M/134M are correct |
| K1474-33 | L34 | **MATCH** | 3-ovoid（150 点）... 2-ovoid（100 点）と 4-ovoid（200 点） | arithmetic m*50; independent_w37/m2 certificates |
| K1474-34 | L92 | **MATCH** | 同じタブー探索を `W(3,9)`（820 点、820 直線、各直線 10 点）の `m=3` に適用した: | research/experiments/m-ovoid-moment-sieve-20261201/independent_w39/result.json board (820 points, 820 lines, 10 per line) |
| K1474-35 | L93 | **MATCH** | 128 シード × 6,000,000 ステップ = 768,000,000 ステップで **F=0 は 0 回** | independent_w39/result.json: seeds_tried 128, steps_per_seed 6,000,000, total_tabu_steps 768,000,000, seeds_solved 0 |
| K1474-36 | L93 | **MATCH** | **F=0 は 0 回** | independent_w39/result.json seeds_solved=0 |
| K1474-37 | L94 | **MATCH** | 最良は **F=80**（6 シード） | independent_w39/result.json best_penalty 80; penalty_distribution {'80':6} |
| K1474-38 | L94 | **MATCH** | 対照は `m=5`（hemisystem）が 8/8 | independent_w39/result.json controls.m5_hemisystem seeds 8, solved 8, verified line histogram {5:820}, plane histogram {41:410, 50:410} |
| K1474-39 | L94 | **MATCH** | `m=4` が 8/8 で成功し | independent_w39/result.json controls.m4_even_ovoid seeds 8, solved 8 |
| K1474-40 | L95 | **MATCH** | `m=1` は F=576 で停止した | independent_w39/result.json controls.m1_ovoid_floor 8 runs, all best_penalties 576 |
| K1474-41 | L97 | **MATCH** | 800 直線がちょうど 3 点、**20 直線が 4 点**（不足なし） | independent_w39/result.json best_near_miss line_histogram {3:800,4:20}, wrong_k_histogram {4:20}, wrong_lines 20 |
| K1474-42 | L98-L99 | **MATCH** | その 20 本は**共点でなく**、`S` の外にある非共線な 2 点（130 と 519）を通る 2 本の 10 直線束の合併にちょうど一致する。 | independent_w39/result.json best_near_miss: common_points [], concurrent false, pencil_centers [130,519], pencil_centers_in_S [false,false], centers_pencils_cover_all_wrong_lines true, wrong_line_point_degree_histogram {1:160,2:10,10:2} |
| K1474-43 | L99 | **MATCH** | 単一 flip の最小増分 `+24` の厳密局所極小 | independent_w39/result.json best_near_miss min_unit_flip_delta 24, improving_unit_flips 0, strict_local_min true |
| K1474-44 | L100 | **MATCH** | 3 つの独立的な近接解が同じ形をとるので**構造的な床**と考えられる。 | independent_w39/result.json top_near_misses has 3 entries (seeds 37,44,99), each with the same {3:800,4:20} shape and two pencil centres |
| K1474-45 | L102 | **MATCH** | `q = 7` と `q = 9` の両方で同じ結論（見つからない）が得られたことは | independent_w37_m3 (q=7, no solution) + independent_w39 (q=9, no solution) |

## 9. Additional observations (not counted as mismatches)

- **S1 K1472 L65** — Incomplete enumeration: W(3,4) (corank 34) is a nontrivial table row but is not mentioned in the evidence field; W(3,5) is also absent.
- **S2 K1472 L176** — Sentence fragment: the subject is in the preceding code block, so the body sentence starts with 'が成り立ち'. Not a duplicated fragment, but a text defect.
- **S3 K1474 L107 (and artifact list)** — after the mid-audit W(3,9) section added 768,000,000 steps, the limits still quote only the W(3,7) 985M total (the item's total evidence is ~1.75B steps). The W(3,9) result.json/SUMMARY.md are also not in the artifact list.

## 10. Reproduce

```sh
python research/experiments/m-ovoid-moment-sieve-20261201/independent_audit/build_audit.py
```

The script re-reads the three items, recomputes their SHA-256, and rewrites `AUDIT.md` and `audit.json` in this directory. It does not touch any other file.
