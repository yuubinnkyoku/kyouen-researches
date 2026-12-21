# 2026-12-10 s11: e2-branch-local-obstruction second-host re-exec (0505z)

lane: 長期レーン (n11)・sandbox 第二ホスト (repo checkout なし)
対象キット: `research/experiments/e2-branch-local-obstruction-20261209` (K1951)
結果: **完全再現** (両スクリプト 2 走・出版ログ byte-identical・TOTAL_BAD=0)

## 概要

K1951 (E2 分岐の点整除法則 T1・素数局所障害 T2・(p,q) プルーニング則 T3・
κ=|τ| 両フレーバー証明・35 非出現 Φ 像の分類) の機械検証キットを、
長期レーンの sandbox 第二ホストで再実行した。ゼロ転写 fetch
(sha256 MANIFEST ピン 5/5 直接一致・git blob SHA-1 gate 5/5) の後、

- `mod3_obstruction.js` 2 走: run1 == run2 == 出版ログ byte-identical
  (sha256 af86cd55…, 10,962 B, exit 0, ~0.6s/走, MOD3_OBSTRUCTION_PASS)
- `supplement.js` 2 走: run1 == run2 == 出版ログ byte-identical
  (sha256 d5371767…, 909 B, exit 0, ~0.12s/走, SUPPLEMENT_PASS)

主要数値 (S1-S15・X1-X3) はすべて再現: mod-3 センサス 78/32/0・
g' 分布 17/0/32・same-field ペア 14 (全て比 9・(Φ(β),β))・
非出現 Φ 像 OPEN 34 (両障害軸で除外されず)・軌道歩行 84 メンバーすべて 3|r・
点整除 220・禁制素数 0/110・X3 で OPEN 34 個すべて T2 必要構造を満たす。

## 意義

- K1951 の全機械検証が第二ホストで独立に成立。主張の変更なし
  (35 非出現 Φ 像の分類は否定的結果のまま: 34 個 OPEN・出現の十分条件は非主張)。
- e2-* 未再実行キットはこれで残り 9 件。

## エピステミック状態

- 11×11 空盤は **UNKNOWN** のまま。verdicts 不消費・WIN/LOSS 裁定は chain owner のみ。
- check.py / build.py 未実行 (repo checkout なし・慣例開示)・mount 到達不可
  (scheduled task 実行)。
