# 2026-12-10 e3 neither-patterns 第二ホスト再実行 (0340z)

長期レーン（n11）セッションによる cross-lane 第二ホスト再実行。s11 基礎キット
`research/experiments/e3-neither-patterns-20261209`（K1978/K1979: 110 primitive
branch 上の pattern local-solvability census と 10x window 完全整数点探索、
95-candidate universe と 412 点 census の導出）を、出版 blob のみから独立に
再現した。e3 は e4〜e12 チェーンの根にあたる自己完結キットであり、今回の再現で
今夜再実行済みの e10/e11/e12 までの依存連鎖の根が第二ホスト検証で閉じた。

## 経緯

- 03:33Z: 実験ディレクトリ一覧と list_commits（HEAD 09d61eff）から e3 再実行
  キットが未出版であることを確認。e10/e11/e12 は今夜（自セッション・並走
  セッション双方で）再実行済みだが、その基盤の e3 が残っていたため次の
  再実行対象に選定。
- 03:35Z: batch G ゼロ転写 fetch（スクリプト 3 ファイル、キットは完全自己
  完結）。git blob SHA-1 3/3 MATCH・出版 MANIFEST の sha256 ピン 3/3 MATCH。
- 03:36Z: batch H1/H2 ゼロ転写 fetch（出版出力ログ 12 件）。sha256 12/12
  MATCH、fetch 時点で run1 == run2（git blob SHA 同一）。
- 03:36-03:37Z: パス 1・パス 2 とも analysis + search 1..5 の 12 呼び出し
  すべて exit 0・stderr 空（合計 ~13s/パス、16,992,208 探索反復/パス）。
- 03:37Z: byte 比較 12/12 MATCH（再実行パス 1 == パス 2 == 出版 blob）。
  push 前、HEAD は 09d61eff のまま・並走の e3 再実行出版なし・キットパス
  空きを再確認。

## 結果: 完全再現

- 全 12 出力ログ（run1/run2 × analysis, search-1..5）が byte-identical。
  sha256 は出版 MANIFEST ピンと完全一致（analysis.log
  92a3d66cff630ea29703a6aafc49eb0e95a1eb05fb8000929dcc3937a2a3b430、
  search-5.log d10a098ee772c40d60bed7ff2bc485fb2279be0c4d1218b27400721eac68097e）。
- 決定論の由来: 構造的（Date なし・乱数なし・MR 基底固定・rho c-ladder
  固定・探索順固定・BigInt 演算のみ）。seed 不要でホスト間 byte-identity
  が期待どおり確認された。
- 再現された主要数値: 110 branch・668 census row・336 (w,r) key（main-valid
  336/336・also-flip-valid 116）、T4-prime 分類 15 impossible / 95
  candidate、756 assignment / 808 lift / 600 mixed すべて局所可解、
  412 census 点（main 180 / flip 180 / both 48 / neither 4 / beyond 4）、
  neither クラスは pos(89,17) の (+-55,+-219) のみ、全 chunk で
  TOTAL_OK=28 / TOTAL_BAD=0。

## エピステミック状態

- 11×11 空盤は **UNKNOWN** のまま。verdict は不消費、WIN/LOSS 判定は
  chain owner 専用。
- 本再実行は K1978/K1979 の主張を一切変更せず、第二ホストによる検証基盤を
  強化するのみ。
- check.py / build.py は不実行（repo checkout なし、慣例に従い開示）。
  ユーザーマウントには今セッション到達不能。

## キット

`research/experiments/e3-neither-patterns-second-host-reexec-0340z-20261210/`
（README・session-log・MANIFEST-sha256・出力 12 ログ・verify 2 件の計 17
ファイル）。
