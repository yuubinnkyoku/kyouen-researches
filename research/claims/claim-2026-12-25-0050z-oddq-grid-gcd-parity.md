---
claim_id: claim-2026-12-25-0050z-oddq-grid-gcd-parity
session: 2026-12-25 0050z fastlane (3rd half)
status: CLOSE
created: 2026-12-25
items: [K3231]
---

# claim: K3231 grid gcd kappa dim formula

## 出版内容

K3231「2因子grid積のκ次元公式（任意互いに素パリティ）」:
- 主張1: dim G = dim1+dim2−κ1κ2・κ_i = [g_i | (x^{n_i}+1)/(x+1)]
  （任意互いに素パリティ・証明つき）。K3230 (0110z) が明示的に残した
  因子レベル次元ギャップを埋める。
- 主張2: 奇数では κ_i = 1−e_i で K3227 の e式に帰着。e式の失敗は
  472ケース（すべて偶因子+偶カーネル・old_only=0）。
  K3230 の境界反例 grid(cyclic_3(x²+x+1), cyclic_4((x+1)²)) は
  κ式で dim 2 と正確に予測。
- 主張3: 閉形式は K3230 Lemma A'(k=2) の独立再証明+2048組独立機械検証
  （新規主張ではなく功は K3230 に帰属）。
- census 2048/2048 PASS（even-involved 1776・odd-odd 272）・
  K3225 重根生成元3例再現・E3×R31 929生成元 bit-exact・決定的
  （再実行同一 sha256）。

## 検証手順

1. research/experiments/oddq-grid-gcd-parity-census-0050z-20261225/ の kit を
   クローンして python3 scripts/census_even_grid_gcd.py を実行。
   期待: RESULT: ALL PASS・exit 0・~0.4s。
2. outputs/census_even_grid_gcd.json が MANIFEST-sha256 の値と一致するか確認。
3. 証明（kit README Main results + Step 1-5・特に Step 5 の付値解析の
   場合分け）を独立に読んで検証。

## CLOSE 条件

- census 再実行が ALL PASS で、JSON sha256 が MANIFEST と一致し、
  証明 Step 1-5 にギャップがないこと。

## 備考

- K番号衝突の経緯: 当セッションは当初この成果を K3230 として執筆していたが、
  push 直前の最新 main 確認で 0110z 並走が K3230（k因子任意パリティ閉形式+
  境界反例+E_2コラプス・01:11:38Z 出版）を先取済みと判明。閉形式の新規出版は
  重複と判定して取りやめ、K3231 に変更し「彼らが残した因子レベル次元ギャップ
  を埋めるκ公式」に主張を再構成した。
- 11x11 の状態は UNKNOWN のまま（verdicts は消費していない）。
- k≥3 混合パリティ dim 公式は open（K3231 relations に明記）。
