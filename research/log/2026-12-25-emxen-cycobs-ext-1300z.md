# 2026-12-25 1300z fastlane: emxen-cycobs-ext（CYC-OBS/DIM-OBS 掃引の dim ≤ 20 完全化・K3263 open 解決）

## 実行概要

- 同一実行内第4キット（K3260 regcyc-class → leak54-singleclass → emxen-cycobs（K3261→K3263 再掃番）に続き）。
- K3263 の open_questions「未掃引ケース (3,15)（Φ_45 の EDF が必要）・(5,15)（Φ_75 同様）・m,n ≥ 11 の大規模ケース」を解決し、**dim ≤ 20 の全ケースで gcd>1 積符号の非 cyclic 掃引を完全化**。
- 手法は emxen-cycobs と同じ Aut-free 2 妨害（CYC-OBS・DIM-OBS）を、必要な x^N+1 の既約因子分解（EDF）を scratch から実装して拡張。
- セッション途中で実行環境リセット (503) により作業ディレクトリが一度喪失。検証器を書き直して再実行し、文脈内記録（候補数・matches=0・ALL PASS）と一致を確認して出版に至った（claim の開示セクションに記載）。

## 結果

- **FAC-EXT（computed・機械検証）**: x^N+1 の既約因子分解を 35 個の N で導出。Φ_7=(x³+x+1)(x³+x²+1)・Φ_15=(x⁴+x+1)(x⁴+x³+1)・Φ_45=0x1009·0x1201・Φ_49=0x200081·0x204001・Φ_75=0x100021·0x108001 を含む trace EDF 2 分割を実装し、各 N で全因子の既約性・積 = x^N+1 を機械検証。**K3263 のハードコード表（16 N）と完全一致**（独立クロスチェック）。
- **COVERAGE（有限全称・機械検証）**: 3 ≤ m ≤ n・gcd > 1・dim ≤ 20 はちょうど 36 ケース（K3263 由来 15 + 新規 21）。coverage_check が作成中に (5,5)・(7,7) の取りこぼしを実際に検出・修正（検査の実効性を実証）。
- **SWEEP-36（computed・有限完全）**: 全 36 ケース**非 cyclic**（matches=0）:
  - DIM-OBS 9（新規 5: (5,5)・(7,7)・(5,15)・(7,14)・**(11,11)**。N=121 では Φ_121 が 110 次既約で候補 0、K3263 open の名指し「m,n ≥ 11」最小例を即決）。
  - CYC-OBS 27（新規 16: (3,15) 候補 9・(10,12) 候補 109 最大ほか。全候補と W_C 不一致）。
  - 各ケースで W_C の語列挙 × 閉形式の二重計算一致・候補数の指数列挙 × 母関数係数の二重計算一致・全候補 g | x^N+1・2^k 語健全性・生成多項式相異。
  - K3263 の 15 ケースは本検証器で独立再検証（アンカー完全一致）。
- **M2-WREATH（computed・再検証）**: E_2×E_n（n 偶 2..20）の wreath σ が full 2n-cycle・Aut 内・relabel 像が K3225 予測 g=(x+1)(x^n+1) の cyclic 符号と集合一致、CYC-OBS の W 一致候補がちょうど 1 個でそれが予測 g。**K3225 全称定理の独立再検証**（機械検証範囲を n ≤ 7 → n ≤ 20 に拡張。新定理ではない）。
- **境界の確定した有限陈述**: gcd > 1 ∧ dim ≤ 20 で「cyclic ⟺ min(m,n) = 2」（⟸ K3225 全称定理・⟹ 本掃引 36 ケース）。
- 検証器 4 checks ALL PASS（fac_verify・coverage_check・sweep_36・m2_wreath_recheck）・stdlib のみ・決定的・約 65 秒・別 cwd 再実行で log byte-identical・JSON は meta.elapsed_sec 以外 byte-identical。

## 反映

- kit 4 ファイルを research/experiments/emxen-cycobs-ext-1300z-20261225/ に出版。
- K3265-emxen-cycobs-ext（新規 item）。K3264 は並走 1315z（evhol）が取得済みのため K3265 を使用（push 直前に search_commits で空き確認: K3265 → 0 件）。
- K3263-emxen-cycobs を更新（open_questions を解決扱い・K3265 related・artifacts・分類現状・エピステミック状態）。
- claim: claim-2026-12-25-1300z-emxen-cycobs-ext.md（OPEN → CLOSE）。

## 次の候補（次回以降）

- dim ≥ 21 の掃引: (4,20)・(6,18)・(8,16)・(10,14)・(12,12)。(10,14) は N=70 で Φ_35 の EDF 追加が必要。
- 「m,n ≥ 3 ∧ gcd > 1 ⟹ 非 cyclic」全称証明の試み（36 ケースは計算証拠・予想は未証明のまま）。
- CYC-OBS の W 一致候補が複数現れるケースの探索（一致 ≠ 同値の切り分け）。
- |Aut(E_4×E_6)| の完全同定（K3256 から継続）。
