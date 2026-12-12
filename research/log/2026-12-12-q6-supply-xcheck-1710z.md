# 2026-12-12 1710Z セッション: K2207 供給表キット第三者検証（XCHECK_Q6SUP OK）+ K2208/K2209 窓計数キット第三者検証（XCHECK_Q6WIN OK）+ 環境リセット復旧 + 復旧チェイン

## 概要

- **1615zレーン出版の three-row q6 supply extend キット（K2207）を第三者検証**し
  `research/experiments/three-row-q6-supply-extend-1615z-thirdparty-xcheck-1710z-20261212/`
  として出版（commit aed107f5・fetch-back 8/8 byte-exact）。
  **XCHECK_Q6SUP verdict: OK（X1〜X5 全軸 PASS・欠陥ゼロ）**。
- 検証中の ~16:56Z に**実行環境がリセット**され、colfull6 (8,14)@24 ジョブ
  （PID 425・~50分CPU・出力未書き出し）・spd840 X3 チェインウェイター
  （PID 4331）・ローカル作業ファイルを全部喪失。全証拠を repo から再取得して
  **リセット後の新コンテナで最初から再生**し、復旧チェインを再起動した。
- 11×11 空盤の勝敗は本セッションでも不変（**UNKNOWN**・verdicts 不消費）。

## 成果 1: K2207 xcheck キット出版（commit aed107f5）

- **X1**: 輸送 pin 5/5（scripts 2・input 1・output 2 が出版 MANIFEST と
  sha256 完全一致）。MANIFEST の README pin は amend 1（adfafd78）で
  stale化していたため、検証レーンが修正出版済み（commit 8a547eec・前半
  セッション）。
- **X2**: 主計算 `q6_supply_extend.js` X=100000 完全再実行（~40秒）が
  出版 100k 出力と **diff 0 バイト・sha256 一致**（N₆(100000) =
  2,479,546,322・S(100000) = 49,616・sanity 96/96 全フィールド）。
- **X3**: 出版交叉検証器 `q6_supply_xcheck.js` X=30000 完全再実行（~5秒）が
  出版出力と **diff 0 バイト**（方法A/方法B一致 11/11）。
- **X4**: 100k/300k 出力間整合（供給14点・trend重複すべて一致）・
  README 主張（S(300000) = 148,694・N₆(300001) = 22,312,833,456）・
  amend 1 算術（C₆fit 0.2479704 vs c*/2 = 0.2479734・差 3.0e-6）。
- **X5（主成果）**: **第2独立 r₂ 実装** `indep_r2_supply.js`（キット内
  q6_supply_xcheck.js とコード共有ゼロ・境界帯を U ∈ [ceil(√(n−x²)), x]
  に締めた独自実装）で:
  - **出版供給表14点すべて再現**（x = 10..100000・R2-INDEP-OK・bad=0）。
  - **S(200000) = 99,212・S(300000) = 148,694 を再現**（76秒・84秒・1コア）。
    S(300000) は方法Aのみに依存していた headline 値で**初の独立算法確認**。
    S(200000) は K2208 窓計数値でもあり、方法A・窓計数・r₂ の**3算法一致**。
  - r₂ 交叉検証範囲を **x ≤ 30000 から x = 3×10⁵ へ10倍拡張**。
- K2207 item に第三者検証セクション・verifier artifact を追記
  （amend 2・commit 900be665・fetch-back byte-exact）。

## 成果 2: K2208/K2209 窓計数キット第三者検証（commit 25c89b82 + item amend be03ae04）

`three-row-q6-window-1e6-1e7-thirdparty-xcheck-1715z-20261212/` 出版
（fetch-back 3/3 byte-exact）。**XCHECK_Q6WIN verdict: OK**:

- **X1 pin 9/9**: K2208（scripts 2・output 4）+ K2209（scripts 1・output 2）が
  出版 MANIFEST と sha256 完全一致。
- **X2 主計算3本の完全再実行**（すべて verification allOk=true・exit 0）:
  `q6_window_supply.js 1000000`（749ms）・`q6_window_supply.js 300000`
  （226ms）・`q6_window_supply_1e7.js 10000000`（4,704ms）が出版出力と
  **elapsed_ms 行のみ相違・他 byte-exact**。
  **N₆(10000001) = 24,797,426,738,964・S(10⁷) = 4,959,014**・
  n6_table 18点・窓解析・γ 減衰・C₆_fit（差 −1.7e-7）まで完全再現。
- **X3 eqcheck 3本の再実行**: X=5000・10⁶・10⁷（18.5s）が出版出力と
  **byte-identical**（10⁷ は全 2,479,507 テンプレート・方程式・順序・
  単射違反ゼロの第三者再実行）。
- **3アルゴリズム交叉の完成**: K2207 xcheck の第2独立 r₂ 実装が
  窓計数 s_points と x = 10⁵/2×10⁵/3×10⁵ で一致済みのため、
  供給表プログラム（方法A・窓計数・r₂）は3独立アルゴリズムで
  相互検証された状態にある（S(5×10⁵)/S(10⁶) はチェイン step2 で実行中）。
- K2208・K2209 item に第三者検証セクション追記
  （commit be03ae04・fetch-back 2/2 byte-exact）。

## 環境リセットインシデント（~16:56Z）と復旧

- 前半セッション（1645zログ参照）から稼働中だった:
  - **colfull6 (8,14)@24 ジョブ**（PID 425・15:57:30Z起動・10800s予算・
    CPU ~2,900s到達）→ 強制終了・**出力 JSON 未書き出しで完全喪失**。
  - **spd840 X3 チェインウェイター**（PID 4331・colfull6 終了待ち）→ 喪失。
  - ローカル作業ディレクトリ（kit_q6sup・kit_spd840・kyouen_longterm 等）→ 喪失。
- 復旧（出版済みキットからの即時再構築・前回 1615z インシデントと同一手順）:
  - r₂ 独立実装・キットスクリプト・入力・出版出力を repo から再取得
    （pin 5/5 再確認）し、全検証を新コンテナで再実行して同一数値を確認。
  - **(8,14)@24 の再起動は colfull6 から colfull8（K2211・tree-preserving・
    14/14 battery で nodes/status/witness 全フィールド一致・1.67-2.4x高速）
    に変更**。探索木が保存されるため verdict の等価性は battery で機械担保
    済み。出力は v8s_8x14_24.json（engine フールドに世代記録）。
- **復旧チェイン** `/home/user/chain_1710z.sh`（17:08:07Z起動・setsid）:
  1. spd840 X3: colfull7 (7,13)@21 sym7 rerun + 出版値比較（ms除外）→
     `kit_spd840/run/cf7_7x13_21_sym7_rerun.json` + `x3_verdict.json`
  2. r₂ による S(500000) = 247,910・S(1000000) = 495,760 検証
     （K2208 窓計数値・出力 `kit_q6sup/r2_indep_run_k2208pts.json`）
  3. colfull8 (8,14)@24 sym・10800s予算
     （`kyouen_longterm/work/output/v8s_8x14_24.json`）
  - 結果回収は次回セッション（コンテナ再リセット時は再起動）。

## 並走・番号状況

- **K番号再掃番が発生**（17:06-17:07Z）: colfull8 mirror-slope が
  K2208→**K2211** に再掃番（main先着の K2208 は three-row q6 window 1e6）。
  K2209 = q6 window 1e7。次の空き番号は要再確認。
- K2181追補: 菱形 K7=14 完全証明（105,946,620ノード・他レーン）。
- owner completion kit群（n11-18683・19299・20417-20423）は出版済みに
  切替わっていることを experiments 一覧で確認（詳細検証は未実施）。

## エピステミック状態

- 11×11 空盤: **UNKNOWN**（未解決）。本セッションの成果は数論的供給表の
  第三者検証と運用復旧のみ。
- verdicts 不消費。check.py / build.py 未実行（repo checkout なし・慣例開示）。
- パソコン到達不可（scheduled task 実行）。
- 補題C・系は無条件定理のまま。C₆・c* の存在と値は引き続き未解決
  （Hooley 型等分布予想に依存）。
