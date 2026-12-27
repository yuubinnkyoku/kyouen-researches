# y=23 C11r相当・第三実装(ボトムアップDP) census 記録

## 概要

2026-12-26 long-lane セッション（y=23 preflight 出版後の継続チャンク実行。
takeover 宣言は full machine を「ネイティブ正本または後続チャンク実行」と定義）で、
C11r相当の第三実装 census チェックを実行した。**宣言の機械算出予想 430,080 点に
厳密一致・不一致0・全ゲート PASS。**

- 検証器: research/experiments/vertical-fiber-two-token-y23-universal-proof-20261226/verify_y23_c11r_dp.js
- **K1258 は status: observed のまま。11×11 空盤は UNKNOWN 不変。**

## 実装と結果

- 第三実装はアルゴリズムクラスが独立: R 層を前進埋めするボトムアップDP
  （再帰なし・各状態の選択肢は完全計算済みの R−1 層のみから読む）。
  preflight のトップダウンメモ化再帰2実装とは別系統。
  ゲーム意味論は verify_tail_corollary.js（K3487）と同一。
- 箱: a=0..70, b=0..23, z=0..82, R=0..174（24,750,600 状態・2bit パック約6.2MB）。
- C11r グリッド: z=0..79, x=23..70, R=0..x+z+25（行数 3,840・点数 430,080・
  いずれも宣言予想と厳密一致・fail-closed ゲート PASS）。
- 結果: cand23 との不一致 0（430,080点）。merge 帰結 71,808点 bad 0
  （C11 範囲 71,247 + 新R=x+z+25線 561）。tail 帰結 7,680点 bad 0
  （R=x+z+24 と x+z+25 の両線・新線 3,840点を含む）。

## 誠実な位置づけ

- 本チェックは第三実装によるアルゴリズムクラス独立性の追加照合であり、
  出版 census_rows.py 構造の台帳消費（C11r 本体）ではない。full machine の
  残作業として census_rows.py 台帳照合が残る。
- C11r 本体も含めた14チェック完了・3回 byte-identical・fail-closed 改ざん電池
  合格までは K1258 の昇格を行わない（宣言の条件変更なし）。
