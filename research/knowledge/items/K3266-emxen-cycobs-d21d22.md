---
id: K3266-emxen-cycobs-d21d22
kind: theorem-package
status: proved
topics: oddq, code, cyclic-code, product-code, weight-enumerator, polynomial-factorization, equal-degree-factorization, cyclotomic, trace-split, invariant, classification, gcd, complete-sweep, coverage-check, weight-2-words, negative-result
aliases: [A2-LEM weight-2 criterion via proper divisors, E_3xE_21 not cyclic 168 candidates, E_10xE_14 not cyclic 47 candidates, E_12xE_12 not cyclic 23 candidates, E_9xE_15 not cyclic 15 candidates, E_4xE_20 not cyclic, E_6xE_18 not cyclic, E_8xE_16 not cyclic repeat-root, gcd>1 boundary cyclic iff min=2 within dim 22, Phi_63 six-factor EDF, LEM-W2 false lemma retracted]
relations:
  - type: resolves-open
    target: K3265
    note: "K3265 open_questions「dim ≥ 21 のケース（(4,20)・(6,18)・(8,16)・(10,14)・(12,12) など）」を解決: dim 21/22 の全 7 ケース（(3,21)・(4,20)・(6,18)・(8,16)・(9,15)・(10,14)・(12,12)）を掃引してすべて非 cyclic と確定（全 264 候補・制限なし・重量分布全比較）。gcd>1 掃引が dim ≤ 22（43 ケース）に拡張。K3265 の 36 ケースの候補数は本キットの derive-from-scratch FAC から 36/36 再現（独立アンカー）。"
  - type: related
    target: K3263
    note: "CYC-OBS/DIM-OBS（K3263 の全称手法）の dim 21/22 への適用。(3,21) は N=63（squarefree）で候補 168 と最多・全候補の Gray-code 全語列挙（2^22 語/候補）で W 不一致。(8,16) は N=128 = 2^7 で候補 (x+1)^107 のみ（repeat-root）。K3263 の (4,4) 候補 (x+1)^11 と (3,3) 候補 Φ_9 が A2-LEM 検証の代表ペアとして再登場。"
  - type: related
    target: K3225
    note: "境界の有限陈述を更新: gcd > 1 ∧ dim ≤ 22 で「cyclic ⟺ min(m,n) = 2」（⟸ K3225 全称定理・⟹ 43 ケース掃引）。"
  - type: related
    target: K3267
    note: "本項目の open_questions「残る未掃引: dim 23 の 7 ケースと dim 24 の (13,13)」を K3267 が部分解決: dim 23 の軽い 5 ケース（39 候補・W 全比較）と dim 24 の (13,13)（候補不在・DIM-OBS）を掃引して非 cyclic と確定。gcd>1 掃引が dim ≤ 22 + dim 24 + dim 23 の 5/7（49/51 ケース）に拡張。残る (6,20)（176 候補）・(12,14)（393 候補）の候補数と全候補 A_2 = 0 は K3267 で記録済み。A2-LEM は K3267 の全候補判定に使用。"
  - type: related
    target: K3268
    note: "本項目の open_questions「残る未掃引: dim 23 の (6,20)（176 候補）・(12,14)（393 候補）の W 比較」を K3268 が解決（全 569 候補の W 不一致で両ケース非 cyclic・gcd>1 掃引が dim ≤ 24 で 51/51 完結）。あわせて open「A2-LEM の一般化（A_w 判定の多項式割り算版）は未開拓」を K3268 の A34-LEM（w = 3, 4・ペア和ハッシュ O(N^2)・A_2 = 0 全 578 符号で全語列挙と完全一致）が解決。"
artifacts:
  - research/experiments/emxen-cycobs-d21d22-1300z-20261225/README.md
  - research/experiments/emxen-cycobs-d21d22-1300z-20261225/scripts/emxen_cycobs_d21d22_verify.py
  - research/experiments/emxen-cycobs-d21d22-1300z-20261225/outputs/emxen_cycobs_d21d22_verify.json
  - research/experiments/emxen-cycobs-d21d22-1300z-20261225/outputs/emxen_cycobs_d21d22_verify.log
open_questions: "「m,n ≥ 3 ∧ gcd(m,n) > 1 ⟹ 非 cyclic」の全称証明（dim ≤ 24 で 51/51 ケースまで計算証拠・一般論なし・K3268 で掃引完結）。A2-LEM の一般化は K3268 の A34-LEM が w = 3, 4 を解決（w ≥ 5 は未開拓）。|Aut(E_4×E_6)| の完全同定（K3256 から継続）。"
date: 2026-12-25
session: 2026-12-25 1300z fastlane
---

# 積符号の非 cyclic 掃引の dim ≤ 22 拡張: A2-LEM・dim 21/22 の 7 ケース・264 候補全比較（K3265 open の解決）

（K番号について: K3266 は出版前に search_commits で空き確認。）

## 主張

1. **A2-LEM（全称・初等・証明つき）**: g | x^N+1 なる cyclic 候補について
   **A_2(⟨g⟩) > 0 ⟺ ∃ e | N, 1 ≤ e < N: g | x^e+1**。
   証明: ⟨g⟩ の重量 2 語は c = x^i(1+x^d)（1 ≤ d ≤ N−1）型
   （c の位置 i, j の差 d = j−i mod N）。c ∈ ⟨g⟩ ⟺ g | c
   （g | x^N+1 = x^N−1 よりイデアル (g, x^N−1) = (g)）。
   g | x^i(x^d+1) ⟺ g | x^d+1（x は g と素: x ∤ x^N+1）。
   g | x^d+1 と g | x^N−1 より
   g | gcd(x^d+1, x^N−1) = x^gcd(d,N)+1（F_2・gcd 多項式の標準恒等式）。
   e := gcd(d,N) は N の約数で、d ∈ [1, N−1] より e < N。
   逆: e | N・e < N・g | x^e+1 なら x^i(x^e+1) ∈ ⟨g⟩（重量 2）。■
   系: W_C(E_m×E_n)（m,n ≥ 3）は A_2 = 0（最小重量 ≥ 4）なので、
   A_2 > 0 の候補は重量枚挙子比較なしで排除できる。
2. **SWEEP-D21-22（computed・有限完全）**: dim 21/22 の 7 ケース
   （3 ≤ m ≤ n・gcd > 1・21 ≤ dim ≤ 22 の全ケース）の
   **全 264 候補（制限なし）**について候補符号の重量分布
   （Gray-code 全語列挙・2^21〜2^22 語/候補）を計算し、
   **すべて W_C と不一致（matches = 0）→ 7 ケースすべて非 cyclic**:
   - (3,21) N=63・候補 **168**（最多・squarefree・全候補 A_2 = 0）
   - (10,14) N=140・候補 47・(12,12) N=144・候補 23・
     (9,15) N=135・候補 15・(6,18) N=108・候補 6・
     (4,20) N=80・候補 4・(8,16) N=128・候補 1（(x+1)^107・repeat-root）
   - 各ケース: W_C は語列挙（mask 構成・bit_count）× 閉形式
     wt = m|v|+n|u|−2|u||v| の二重計算一致・候補数は指数列挙 ×
     母関数係数の二重計算一致・W_C の A_2 = 0・最小重量 ≥ 4・
     全候補 g | x^N+1・生成多項式相異。
3. **COVERAGE（有限全称・機械検証）**: 3 ≤ m ≤ n・gcd > 1・dim ≤ 22 は
   ちょうど **43 ケース**（K3265 の 36 + 本項目の 7）。
4. **境界の確定した有限陈述（更新）**: gcd > 1 ∧ dim ≤ 22 で
   **cyclic ⟺ min(m,n) = 2**（⟸ K3225 全称定理・⟹ 43 ケース掃引）。
5. **FAC（computed・機械検証）**: x^N+1 の既約因子分解を 40 N
   （K3265 の 35 + 新規 5: 63, 128, 135, 140, 144）で scratch から導出。
   EDF を一般化（trace による反復分割・**Φ_63 の 6 分割**を含む）。
   K3265 JSON の factors_hex 表と 35 N 全一致。
6. **K3265-CANDS（独立アンカー）**: K3265 の 36 ケースの候補数が
   本項目の derive-from-scratch FAC から 36/36 再現。

## 訂正の記録（ネガティブ結果・再発見防止）

本キット作成中に「**(x+1) | g ⟹ ⟨g⟩ に重量 2 語あり**（LEM-W2）」
という候補削減補題を一旦立て、(4,20) 等が「候補 0 で即決着」と
見積もった。しかし多項式除算の直接検査で**この補題は偽**と判明:
g の (x+1) 以外の既約因子 f は x^i(x+1) を割れない（f の根は
1 でなく x でもない）ため、g | x^i(x+1) は (x+1) | g だけでは
成り立たない（反例: g = (x+1)(x²+x+1)・N = 3 など一般に f を含む g）。
候補削減の主張は撤回し、**全 264 候補の重量分布比較**を実施した。
結論（7 ケース非 cyclic）は変わらないが、証明の道筋は
「候補削減」ではなく「全候補との W 不一致」にある。
正しい候補の A_2 判定は A2-LEM（上記）。

## 検証（computed・有限完全・決定的）

単一ファイル検証器（stdlib のみ・決定的・約 3 分・別 cwd 再実行で
log byte-identical・JSON は meta.elapsed_sec 以外 byte-identical）が
**5 checks ALL PASS**:
- **fac_verify**: 40 N・derive-from-scratch・K3265 hex 表照合。
- **coverage_check**: 境界 = 43 ケース表（36 + 7）。
- **a2lem_check**: A2-LEM の両方向の代表 (N,g) ペア 6 種で
  a2_positive 判定と全語列挙 A_2 の一致
  （(x+1)^4@N=12・(x+1)^8@N=16・(x+1)^11@N=16（K3263 (4,4) 候補）・
  x^3+1@N=9・Φ_9@N=9（K3263 (3,3) 候補）・x^2+1@N=10）。
- **sweep_d21_22**: 7 ケース・264 候補全比較。
- **k3265_cands_recheck**: 36 ケースの候補数再現 36/36。

## エピステミック状態

- A2-LEM は全称・初等（上記の証明・検証器 docstring にも同一内容）。
- 7 個の「非 cyclic」判定は証明済み（CYC-OBS の有限完全適用）。
- 「m,n ≥ 3 ∧ gcd > 1 ⟹ 非 cyclic」の全称予想は**未証明のまま**
  （dim ≤ 22 の 43 ケースは計算証拠・K3267 により dim ≤ 24 で
  49/51 ケースまで拡張）。
- LEM-W2（廃案）は偽の補題として記録。
- 11×11 空盤の勝敗 UNKNOWN は不変・verdicts は不消費。
