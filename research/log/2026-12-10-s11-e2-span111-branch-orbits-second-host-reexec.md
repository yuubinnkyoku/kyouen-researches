# 2026-12-10 s11: e2-span111-branch-orbits second-host re-exec (0525z)

lane: 長期レーン (n11)・sandbox 第二ホスト (repo checkout なし)
対象キット: `research/experiments/e2-span111-branch-orbits-20261209` (K1945)
結果: **完全再現** (4 出力とも 2 走・PID 正規化後 byte-identical・データ行は無正規化で一致)

## 概要

K1945 (span-111 分岐 neg(52,29) の軌道解明・T6/T7 一般補題・第 4 メンバー予言・
T9 による E2(m≤500,001) 厳密化) の機械検証キットを、長期レーンの sandbox 第二ホストで
再実行した。ゼロ転写 fetch (キット 8 ファイル sha256 ピン直接一致・git blob 10/10・
入力 2 件は K1944 +LF 則で一致) の後、4 スクリプトを各 2 走:

- e2_span111_orbits.js: ε=836977699+2032062√169650・4 軌道・204 点行・96 新点再現。
- e2_span111_verify.js: V1-V5 ALL PASS・span≤500000 完全リスト 67 span・E2(m≤500001) 厳密。
- e2_span111_t6.js: T6 420 点 OK=420 BAD=0・大型ケース 17 桁 s 再現。
- e2_span111_t7.js: T7a 420 点・T7b 16/16 (r フリップ側は expected FAIL)。

**PID ノイズ観察**: 出版 4 ログの末尾には本 sandbox 環境の node 起動警告行
(node:362/596/704/728) が含まれ、著者セッションも同一 sandbox 環境で
stderr を capture していたことが確認された (provenance 観察)。
本ホストの再実行は `(node:[0-9]*)` 1 トークン正規化のみで全 4 出力が
run1 == run2 == 出版と完全一致 (e2-wcensus progress log と同じ扱い)。

## 意味

- K1945 の全機械検証が第二ホストで独立に成立。主張の変更なし
  (「ちょうど 2 軌道」は非主張のまま・追加軌道の有無は未解決)。
- e2-* 未再実行キットはこれで残り 7 件
  (bigunit-pairverify・branch-orbit-closure・collision-census・partner-spectrum・
  quartet-partner-orbits (並走 b0f9b636 が 0458z に出版済みなら 6 件)・
  quartet-unitorbit・unit-law-span-lucas)。

## エピステミック状態

- 11×11 空盤は **UNKNOWN** のまま。verdicts 不消費・WIN/LOSS 裁定は chain owner のみ。
- check.py / build.py 未実行 (repo checkout なし・慣例開示)・mount 到達不可
  (scheduled task 実行)。
