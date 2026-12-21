# 2026-12-10 s11: e2-samefield-structure second-host re-exec (0515z)

lane: 長期レーン (n11)・sandbox 第二ホスト (repo checkout なし)
対象キット: `research/experiments/e2-samefield-structure-20261209` (K1948)
結果: **完全再現** (3 出力とも 2 走・出版ログ byte-identical)

## 概要

K1948 (同一場ペア完全走査・Φ 構成・τ 相互逆性・単項対応写像・d1 保存定理・
quartet 双線形 τ 積恒等式) の機械検証キットを、長期レーンの sandbox 第二ホストで
再実行した。ゼロ転写 fetch (キット 5 ファイル sha256 ピン 5/5 直接一致・
git blob gate 7/7・入力 1m 分岐表は K1944 +LF 則で一致) の後、3 出力を各 2 走:

- same_field_pairs.js × 1m 表 (65 分岐): run1 == run2 == 出版 byte-identical
  (182623fd…, 8,908 B)。同一場ペア 9・d1 保存 38/38。
- same_field_pairs.js × 16m 表 (110 分岐): run1 == run2 == 出版 byte-identical
  (a6fc4f84…, 13,068 B)。**同一場ペアちょうど 14 (全て D 比ちょうど 9・pos-neg)**・
  Φ 構成 49 neg 分岐・τ(lo)·τ(hi)=−1/3。
- quartet_products.js: run1 == run2 == 出版 byte-identical (77784aab…, 2,390 B,
  TOTAL_BAD=0)。Q1/Q2 の w_neg=−den(τ(A₁))·num(τ(B₂)) 等の双線形恒等式全 OK。

## 意義

- K1948 の全機械検証が第二ホストで独立に成立。主張の変更なし
  (quartet 恒等式は機械検証された観察のまま・導出証明は次回課題)。
- これで e2-* 未再実行キットは残り 8 件
  (bigunit-pairverify・branch-orbit-closure・collision-census・partner-spectrum・
  quartet-partner-orbits・quartet-unitorbit・span111-branch-orbits・unit-law-span-lucas)。

## エピステミック状態

- 11×11 空盤は **UNKNOWN** のまま。verdicts 不消費・WIN/LOSS 裁定は chain owner のみ。
- check.py / build.py 未実行 (repo checkout なし・慣例開示)・mount 到達不可
  (scheduled task 実行)。
