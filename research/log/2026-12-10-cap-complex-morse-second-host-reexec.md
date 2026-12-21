# 2026-12-10 cap-complex morse (round 65) second-host re-execution (0335z)

長期レーン（n11）セッションによる cross-lane 第二ホスト再実行。round-65 キット
`research/experiments/cap-complex-morse-20261210`（K1990/K1991: discrete Morse
certificate による homotopy type の証明、doily Δ ≅ ∨₁₀S²・M ≅ ∨₁₀S¹、および
GQ(2,4)/W(3,3)/H(3,4) の 6 非完全行の Morse 数上界）を、出版 blob のみから
独立に再現した。これで cap-complex レーンの再実行 backlog（round-64〜68）は
全項目が第二ホスト検証済みになった。

## 経緯

- 03:26Z: 本セッションが round-64 dual 再実行キットを出版（7d28adef）。
  round-66 (morse-compression, 8716bd81)・round-67 (cup-products, ab2b096b)・
  round-68 (max-cap homology-manifold, 60339263) は既に他セッション再実行済みで、
  round-65 morse が backlog の最後の残り。
- 03:29Z: main HEAD 再取得（7d28adef のまま・morse 再実行の並走出版なし・
  パス空きを確認）後、依存閉包 11 ファイル
  （morse → capcomplex → extension → exchange → gfext/herm/sat）を
  import 行検査で確定しゼロ転写 fetch。git blob SHA-1 ゲート 11/11 MATCH
  （6 依存ファイルは同セッションの dual 再実行で stage・pin 済みの同一
  sibling レイアウトから再検証、SHA 完全一致）。

## 結果: 完全再現

- `python3 run.py --write` x2: exit 0（約 16.5s / 16.8s）・stderr 空・
  アーティファクト `output/morse.json` は run1 == run2 == 出版 blob が
  byte-identical（sha256 cb8d87870b482490c3aff72db5f7b73d1d01e371689811794b8e767b9738c59c、
  round-65 README ビンと一致）。
- stdout も run1 == run2 が完全一致（sha256 行・wrote 行を含む 10 行）。
  出版 round-65 キットは run.log を同梱しないため stdout の出版比較は
  run1-vs-run2 のみ（出版側はアーティファクト比較で担保）。
- 決定論の由来: morse.py はすべての random.Random を明示 seed
  （certificate rng_seed=7 と rng_seed+1、permutation_crosscheck seed=0）で
  初期化しており、ホスト間 byte-identity は期待どおり確認された。
- `python3 -m unittest test_morse` x2: 31/31 OK（wall-clock 行のみ相違）。
- 再現された主要数値: doily Δ crit (1,0,10,0,0) perfect・doily M crit
  (1,10,0,0,0) perfect（K1990 の wedge 証明）、GQ(2,4)/M 196 vs beta_3=190
  を含む 6 非完全行の crit ベクトル（K1991 上界）はすべて出版値と一致。
  validate・acyclic・Morse 不等式・Euler 恒等式・wedge_condition の
  全 in-run ゲートが再現。

## エピステミック状態

- 11×11 空盤は **UNKNOWN** のまま。verdicts 不消費・WIN/LOSS 裁定は chain owner のみ。
- 本キットは K1990/K1991 の主張を一切変更せず、独立検証可能性を強化するのみ。
- check.py / build.py 未実行（repo checkout なし・慣例開示）。mount 到達不可。

## キット

`research/experiments/cap-complex-morse-second-host-reexec-0335z-20261210/`
（README・session-log・MANIFEST-sha256・output/run1+run2・verify/determinism-check・
verify/staging-pins）。出版は file read → push_files のゼロ転写経路・
push 前最新 main 再取得・push 後 fetch-back 検証。

## 次回

- cap-complex レーンの第二ホスト再実行 backlog は完了。以降は新しい round の
  キットが出版された時点で再評価。
- b735ab3f reclaim 完了キット（~04:10-04:30Z 見込み）を list_commits で確認し、
  出版されていれば 1193dfdb の事前登録プロトコル（R1-R9）で cross-read。
- 11779 は LANE11426_DONE + cross-read 後（queue order 厳守）。
- 13 件の forward-dup 義務・chain owner 採用裁定待ち（r2182/r7695, r7784,
  9001 closeout）は従来どおり。
