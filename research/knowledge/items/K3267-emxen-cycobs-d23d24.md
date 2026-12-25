---
id: K3267-emxen-cycobs-d23d24
kind: theorem-package
status: proved
topics: oddq, code, cyclic-code, product-code, weight-enumerator, polynomial-factorization, cyclotomic, classification, gcd, complete-sweep, coverage-check, negative-result, dim-24-complete
aliases: [E_4xE_22 not cyclic, E_5xE_20 not cyclic, E_8xE_18 not cyclic 25 candidates, E_10xE_15 not cyclic 6 candidates, E_10xE_16 not cyclic 6 candidates, E_13xE_13 not cyclic no candidate exists, Phi_169 irreducible degree 156, dim 24 gcd>1 sweep complete, dim 23 five of seven swept, E_6xE_20 deferred 176 candidates, E_12xE_14 deferred 393 candidates]
relations:
  - type: resolves-open
    target: K3266
    note: "K3266 open_questions「残る未掃引: dim 23 の 7 ケースと dim 24 の (13,13)」を解決: dim 23 の軽い 5 ケース（(4,22)・(5,20)・(8,18)・(10,15)・(10,16)・全 39 候補の W 全比較）と dim 24 の (13,13)（候補不在・DIM-OBS）を掃引して非 cyclic と確定。gcd>1 掃引が dim ≤ 22 + dim 24 + dim 23 の 5/7 に拡張（49/51 ケース）。残る (6,20)（176 候補）・(12,14)（393 候補）は候補数と全候補 A_2 = 0 を本キットで記録済み・W 比較は次回レーン。"
  - type: related
    target: K3266
    note: "A2-LEM（K3266 の全称補題）を本キットの全候補に適用し、掃引 5 ケース・繰越 2 ケースの全候補が A_2 = 0 であることを判定（W_C の A_2 = 0 と同じなので A_2 では排除できず W 全比較が必要だったことの記録も兼ねる）。K3266 の 7 ケースの候補数は本キットの derive-from-scratch FAC から 7/7 再現（独立アンカー）。"
  - type: related
    target: K3263
    note: "DIM-OBS（候補不在による即決着・K3263 の全称手法）の (13,13) への適用。N=169 は奇数で mult=1、x^169+1 = (x+1)·Φ_13·Φ_169（次数 1, 12, 156・全既約・Φ_169 は ord_169(2) = 156 により 156 次既約）で deg g = 145 が因子次数構成から作れない。K3265 の N 奇数ケース（(3,3)・(5,5)・(7,7)・(9,9)・(11,11)・(5,10)・(5,15)・(7,14)・(3,9) の候補 0）と同じ仕組み。"
  - type: related
    target: K3225
    note: "境界の有限陈述を更新: gcd > 1 ∧ (dim ≤ 22 ∨ dim = 24) で「cyclic ⟺ min(m,n) = 2」（⟸ K3225 全称定理・⟹ 44 ケース掃引）。dim 24 の gcd>1 掃引が完結（(13,13) のみ）。"
  - type: related
    target: K3268
    note: "本項目の open_questions「残る未掃引: dim 23 の (6,20)（176 候補）・(12,14)（393 候補）の W 比較」を K3268 が解決（全 569 候補の W 不一致で両ケース非 cyclic・gcd>1 掃引が dim ≤ 24 で 51/51 完結）。あわせて open「A2-LEM の一般化（A_w 判定の多項式割り算版）は未開拓」を K3268 の A34-LEM（w = 3, 4・ペア和ハッシュ O(N^2)）が解決。本項目が記録した候補数 176/393 と全候補 A_2 = 0 は K3268 で二重路で再現。"
artifacts:
  - research/experiments/emxen-cycobs-d23d24-1400z-20261225/README.md
  - research/experiments/emxen-cycobs-d23d24-1400z-20261225/scripts/emxen_cycobs_d23d24_verify.py
  - research/experiments/emxen-cycobs-d23d24-1400z-20261225/outputs/emxen_cycobs_d23d24_verify.json
  - research/experiments/emxen-cycobs-d23d24-1400z-20261225/outputs/emxen_cycobs_d23d24_verify.log
open_questions: "「m,n ≥ 3 ∧ gcd(m,n) > 1 ⟹ 非 cyclic」の全称証明（dim ≤ 24 で 51/51 ケースまで計算証拠・一般論なし・K3268 で掃引完結）。A2-LEM の一般化は K3268 の A34-LEM が w = 3, 4 を解決（w ≥ 5 は未開拓）。|Aut(E_4×E_6)| の完全同定（K3256 から継続）。"
date: 2026-12-25
session: 2026-12-25 1400z fastlane
---

# 積符号の非 cyclic 掃引の dim 23 軽 5 ケース + dim 24 完結: (13,13) は候補不在（K3266 open の部分解決）

（K番号について: K3267 は出版前に search_commits で空き確認。）

## 主張

1. **SWEEP-D23-LIGHT（computed・有限完全）**: dim 23 の軽い 5 ケース
   （3 ≤ m ≤ n・gcd > 1・dim = 23 のうち (6,20)・(12,14) 以外）の
   **全 39 候補（制限なし）**について候補符号の重量分布
   （Gray-code 全語列挙・2^23 語/候補）を計算し、
   **すべて W_C と不一致（matches = 0）→ 5 ケースすべて非 cyclic**:
   - (4,22) N=88・候補 1・(5,20) N=100・候補 1・(8,18) N=144・候補 25・
     (10,15) N=150・候補 6・(10,16) N=160・候補 6
   - 各ケース: W_C は語列挙（mask 構成・bit_count）× 閉形式
     wt = m|v|+n|u|−2|u||v| の二重計算一致・候補数は指数列挙 ×
     母関数係数の二重計算一致・W_C の A_2 = 0・全候補 g | x^N+1・
     生成多項式相異・全候補 A_2 = 0（A2-LEM・K3266）。
2. **D24-1313（computed・有限完全・W 列挙不要）**: dim 24 の
   gcd>1 ケースは **(13,13) のみ**（coverage 列挙で機械検証）。
   N = 169 は奇数で mult = 1、x^169+1 = (x+1)·Φ_13·Φ_169
   （次数 1, 12, 156・**すべて既約**・Φ_169 は ord_169(2) = 156 により
   **156 次既約**）の因子次数構成で
   **deg g = 169−24 = 145 が作れない**（j0·1 + j1·12 + j2·156・
   j ∈ {0,1} の到達可能次数は {0,1,12,13,156,157,168,169} で
   145 を含まない）。候補数 0 を指数列挙 × 母関数係数の二重路で
   検証 → **(13,13) は候補不在（DIM-OBS）により非 cyclic**。
   W_C の全語列挙（2^24 語）は不要。
3. **COVERAGE（有限全称・機械検証）**: 3 ≤ m ≤ n・gcd > 1・dim ≤ 24 は
   ちょうど **51 ケース**（K3265 の 36 + K3266 の 7 + dim 23 の 7 +
   dim 24 の 1）。dim 23 は 7 ケース（本項目で 5 掃引・2 繰越）・
   dim 24 は 1 ケース（(13,13)・本項目で掃引完了）。
4. **境界の確定した有限陈述（更新）**: gcd > 1 ∧ (dim ≤ 22 ∨ dim = 24) で
   **cyclic ⟺ min(m,n) = 2**（⟸ K3225 全称定理・⟹ 44 ケース掃引）。
   **dim 24 の gcd>1 掃引が完結**（残る未掃引は dim 23 の
   (6,20)・(12,14) のみ）。
5. **HEAVY-DEFER（記録）**: dim 23 の残り 2 ケースは
   (6,20) N=120・**候補 176**・(12,14) N=168・**候補 393**
   （候補数は指数列挙 × 母関数係数の二重一致・全候補 A_2 = 0 を
   A2-LEM で検証済み）。W 比較は 569 候補 × 2^23 語で重く次回レーン
   に繰越。
6. **FAC（computed・機械検証）**: x^N+1 の既約因子分解を 14 N
   （新規 5: 88, 150, 160, 168, 169 + K3266 JSON hex 照合 9:
   63, 80, 100, 108, 120, 128, 135, 140, 144）で scratch から導出。
   K3266 JSON の factors_hex 表と 9 N 全一致（独立クロスチェック）。
7. **K3266-CANDS（独立アンカー）**: K3266 の 7 ケースの候補数が
   本項目の derive-from-scratch FAC から 7/7 再現。

## 探索の副産物（手計算の訂正）

(13,13) は当初「候補 1 = (x+1)·Φ_13（deg 13・e = 13 で A_2 > 0）に
より A2-LEM 即排除」と手計算したが、これは mult の見落とし
（N = 169 は奇数で mult = 1・指数 j1 ≤ 1）による誤りで、正しくは
**候補 0**（deg 145 は到達不能）。結論は同じ非 cyclic だが根拠は
A2-LEM ではなく DIM-OBS。検証器は到達可能次数集合の列挙で
この点を機械検証する（手計算の二重チェックとして機能した例）。

## 検証（computed・有限完全・決定的）

単一ファイル検証器（stdlib のみ・決定的・約 81 秒・別 cwd 再実行で
log byte-identical・JSON は meta.elapsed_sec 以外 byte-identical）が
**6 checks ALL PASS**:
- **fac_verify**: 14 N・derive-from-scratch・K3266 hex 表照合・
  Φ_13/Φ_169 の既約性（156 次）。
- **coverage_check**: dim ≤ 24 境界 = 51 ケース表・dim 24 = {(13,13)}。
- **d24_1313**: (13,13) 候補 0（二重路）・到達可能次数集合に 145 なし。
- **sweep_d23_light**: 5 ケース・39 候補全比較。
- **heavy_defer**: (6,20) 176・(12,14) 393・全候補 A_2 = 0。
- **k3266_cands_recheck**: 7 ケースの候補数再現 7/7。

## エピステミック状態

- 6 個の「非 cyclic」判定（dim 23 の 5 + (13,13)）は証明済み
  （CYC-OBS / DIM-OBS の有限完全適用）。
- 「m,n ≥ 3 ∧ gcd > 1 ⟹ 非 cyclic」の全称予想は**未証明のまま**
  （dim ≤ 24 で 49/51 ケースまで計算証拠・残る 2 ケースは次回）。
- 11×11 空盤の勝敗 UNKNOWN は不変・verdicts は不消費。
