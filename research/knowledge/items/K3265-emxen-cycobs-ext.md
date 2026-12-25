---
id: K3265-emxen-cycobs-ext
kind: theorem-package
status: proved
topics: oddq, code, cyclic-code, product-code, weight-enumerator, polynomial-factorization, equal-degree-factorization, cyclotomic, trace-split, invariant, classification, gcd, complete-sweep, coverage-check
aliases: [emxen-cycobs extension dim<=20 complete sweep, EDF trace split Phi7 Phi15 Phi45 Phi49 Phi75, E_5xE_5 not cyclic, E_7xE_7 not cyclic, E_3xE_15 not cyclic, E_5xE_15 not cyclic, E_7xE_14 not cyclic, E_11xE_11 not cyclic DIM-OBS, E_10xE_12 not cyclic 109 candidates, gcd>1 boundary cyclic iff min=2 within dim 20, K3225 wreath theorem independent recheck n<=20]
relations:
  - type: resolves-open
    target: K3263
    note: "K3263 open_questions「未掃引ケース (3,15)（Φ_45 の EDF が必要）・(5,15)（Φ_75 同様）・m,n ≥ 11 の大規模ケース」を解決: trace EDF（Φ_7・Φ_15・Φ_45・Φ_49・Φ_75 の決定的 2 分割）を実装し、dim ≤ 20 の全ケース（K3263 の 15 + 新規 21 = 36）を掃引してすべて非 cyclic と確定。(3,15) は CYC-OBS 候補 9・(5,15) は DIM-OBS 候補 0・(11,11)（m,n ≥ 11 の最小例・N=121・Φ_121 は 110 次既約）は DIM-OBS 候補 0。K3263 の 15 ケースも本キットの検証器で独立再検証（derive-from-scratch 因子分解が K3263 ハードコード表と完全一致・候補数・重量分布アンカー一致）。"
  - type: related
    target: K3225
    note: "K3225 の全称定理「E_2×E_n は全 n で cyclic（n 偶なら g = (x+1)(x^n+1)）」を独立パイプラインで再検証: n 偶 2..20 で wreath σ が full 2n-cycle・σ(C) = C・relabel 像が予測 g の cyclic 符号と集合一致、かつ CYC-OBS 候補中の W 一致がちょうど 1 個でそれが予測 g。機械検証範囲を n ≤ 7（K3225）から n ≤ 20 に拡大。新定理ではなく再検証。"
  - type: related
    target: K3254
    note: "K3254 の積 cyclic 分類の gcd > 1 側を dim ≤ 20 で完全化: 36 ケースすべて非 cyclic（m,n ≥ 3）+ K3225 の m=2 全称定理（cyclic）により、gcd > 1 ∧ dim ≤ 20 で「cyclic ⟺ min(m,n) = 2」が確定。"
  - type: related
    target: K3266
    note: "本項目の open_questions「dim ≥ 21 のケース」は K3266（emxen-cycobs-d21d22）で解決: dim 21/22 の 7 ケース（(3,21)・(4,20)・(6,18)・(8,16)・(9,15)・(10,14)・(12,12)）が全 264 候補との W 比較で非 cyclic と確定し、掃引が dim ≤ 22（43 ケース）に拡張。A2-LEM（A_2 > 0 ⟺ ∃ e | N, e < N: g | x^e+1）も K3266 で確立。本項目の 36 ケースの候補数は K3266 検証器の derive-from-scratch FAC から 36/36 再現（独立アンカー）。"
artifacts:
  - research/experiments/emxen-cycobs-ext-1300z-20261225/README.md
  - research/experiments/emxen-cycobs-ext-1300z-20261225/scripts/emxen_cycobs_ext_verify.py
  - research/experiments/emxen-cycobs-ext-1300z-20261225/outputs/emxen_cycobs_ext_verify.json
  - research/experiments/emxen-cycobs-ext-1300z-20261225/outputs/emxen_cycobs_ext_verify.log
  - research/experiments/emxen-cycobs-d21d22-1300z-20261225/README.md
  - research/experiments/emxen-cycobs-d21d22-1300z-20261225/scripts/emxen_cycobs_d21d22_verify.py
  - research/experiments/emxen-cycobs-d21d22-1300z-20261225/outputs/emxen_cycobs_d21d22_verify.json
  - research/experiments/emxen-cycobs-d21d22-1300z-20261225/outputs/emxen_cycobs_d21d22_verify.log
open_questions: "「m,n ≥ 3 ∧ gcd(m,n) > 1 ⟹ 非 cyclic」の全称証明（dim ≤ 22 の全 43 ケースまで計算証拠が揃い・K3266 で掃引完了。一般論なし。CYC-OBS の一般化には W_{E_m×E_n} と repeated-root cyclic 符号の重量枚挙子の一般比較が必要）。残る未掃引: dim ≥ 23 のケース（dim 23 は (4,22)・(6,20)・(8,18)・(10,16)・(12,14)・(5,20)・(10,15)・dim 24 は (13,13) のみ・(13,13) は N=169 で Φ_13/Φ_169 の EDF が必要）。CYC-OBS が inconclusive になるケース（候補の重量枚挙子が一致するが非同値）の探索。|Aut(E_4×E_6)| の完全同定（K3256 から継続・G_6 = 4,423,680 は下界）。"
date: 2026-12-25
session: 2026-12-25 1300z fastlane
---

# E_m×E_n 積符号の非 cyclic 掃引の dim ≤ 20 完全化: EDF 因子分解・21 新ケース・K3225 wreath 定理の独立再検証（K3263 open の解決）

（K番号について: K3264 は並走 1315z（evhol）が取得済みだったため
（search_commits で確認・当方の出版前）、本項目は **K3265** として
出版（K3265 は search_commits で空き確認済み）。）

（2026-12-25 同日更新: open_questions の dim ≥ 21 のケースは K3266
emxen-cycobs-d21d22 で解決。dim 21/22 の 7 ケースが全 264 候補との
W 比較で非 cyclic と確定し、掃引は dim ≤ 22（43 ケース）に拡張。
A2-LEM も K3266 で確立。）

## 主張

1. **FAC-EXT（computed・機械検証）**: x^N+1 の既約因子分解を
   35 個の N で検証器内 scratch から導出。Φ_n は x^n+1 = ∏_{d|n} Φ_d
   の剰余なし除法で構成し、φ(d)/ord_d(2) = 2 となる cyclotomic
   （**Φ_7・Φ_15・Φ_45・Φ_49・Φ_75**）は trace
   Σ h^{2^i} (i < d) の決定的探索で 2 分割（EDF）:
   Φ_7 = (x³+x+1)(x³+x²+1)・Φ_15 = (x⁴+x+1)(x⁴+x³+1)・
   Φ_45 = (x¹²+x³+1)(x¹²+x⁹+1)・Φ_49 = (x²¹+x¹⁵+1)(x²¹+x¹⁴+1)・
   Φ_75 = (x²⁰+x⁵+1)(x²⁰+x¹¹+1)。各 N で全因子の既約性
   （x^{2^deg} ≡ x・gcd 条件）と積 = x^N+1 を機械検証。
   **K3263 のハードコード因子分解表（16 N）と完全一致**。
2. **COVERAGE（有限全称・機械検証）**: 3 ≤ m ≤ n・gcd > 1・
   dim ≤ 20 のケースはちょうど 36 個（K3263 の 15 + 本項目の 21）。
   検証器が境界集合の列挙でこの完全性を機械検証
   （本キット作成中に (5,5)・(7,7) の取りこぼしを実際に検出し
   修正した・coverage_check の実効性を実証）。
3. **SWEEP-36（computed・有限完全）**: 全 36 ケースで CYC-OBS /
   DIM-OBS（K3263 の全称手法）を適用し**すべて非 cyclic**:
   - DIM-OBS 9: (3,3)・(3,9)・(5,10)・(9,9) [K3263] +
     **(5,5)**（N=25・次数 {1,4,20} で 17 不可）・**(7,7)**
     （N=49・次数 {1,3,3,21,21} で 37 不可）・**(5,15)**
     （N=75・次数 {1,2,4,4,4,20,20,20} で 57 不可）・**(7,14)**
     （N=98・次数 {1,3,3,21,21} で 79 不可）・**(11,11)**
     （N=121・Φ_121 は 110 次既約・次数 {1,10,110} で 101 不可。
     K3263 open の「m,n ≥ 11」最小例が Aut-free で即決）。
   - CYC-OBS 27: 残り全部。新規では (3,15) 候補 9・(3,18) 1・
     (4,14) 15・(4,16) 1・(4,18) 12・(6,10) 28・(6,12) 10・
     (6,14) 93・(6,15) 30・(6,16) 10・(8,10) 4・(8,12) 9・
     (8,14) 27・(9,12) 4・(10,10) 1・(10,12) **109（最大）**・
     (10,12) を含め全候補の重量枚挙子が W_C と不一致。
   - 各ケース: W_C は語列挙 × 閉形式 wt = m|v|+n|u|−2|u||v| の
     二重計算一致・候補数は指数列挙 × 母関数係数の二重計算一致・
     全候補 g | x^N+1・ちょうど 2^k 語・生成多項式相異。
   - K3263 の 15 ケースは本検証器で独立再検証（候補数・
     重量分布アンカー完全一致）。
4. **M2-WREATH（computed・K3225 全称定理の独立再検証）**:
   E_2×E_n（n 偶 2..20）で wreath σ（列巡回 + 巻き戻し時行切替）が
   full 2n-cycle・σ(C) = C・relabel 像が K3225 予測
   g = (x+1)(x^n+1) の cyclic 符号語集合と**集合一致**、かつ
   CYC-OBS パイプラインの W 一致候補が**ちょうど 1 個**でそれが
   予測 g。K3225 の機械検証範囲（n ≤ 7）を n ≤ 20 に拡大する
   独立再検証（新定理ではない）。
5. **境界の確定した有限陈述**: gcd(m,n) > 1 かつ dim ≤ 20 の全ケースで
   **E_m×E_n が cyclic 同値 ⟺ min(m,n) = 2**。
   ⟸ は K3225 全称定理（無条件）・⟹ は本掃引 36 ケース。
   （2026-12-25 更新: K3266 により dim ≤ 22 の 43 ケースに拡張。）

## 検証（computed・有限完全・決定的）

単一ファイル検証器（stdlib のみ・決定的・約 65 秒・別 cwd 再実行で
log byte-identical・JSON は meta.elapsed_sec 以外 byte-identical）が
**4 checks ALL PASS**: fac_verify（35 N・derive-from-scratch・
K3263 表照合・因子 hex 記録）・coverage_check（境界 = 36 ケース表）・
sweep_36（二重計算・アンカー）・m2_wreath_recheck（n 偶 2..20）。

## エピステミック状態

- 36 個の「非 cyclic」判定はすべて証明済み（全称手法の有限完全適用。
  ヒューリスティックではない）。
- 「m,n ≥ 3 ∧ gcd > 1 ⟹ 非 cyclic」の全称予想は**未証明のまま**
  （36 ケースは計算証拠・一般論なし）。
- m=2 側は K3225 の既存全称定理（本項目は再検証のみ・過大主張しない）。
- 11×11 空盤の勝敗 UNKNOWN は不変・verdicts は不消費。
