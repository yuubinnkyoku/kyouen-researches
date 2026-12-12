# 2026-12-12 1620Z セッション: embedgen fix 1556z キットの第三者検証（XCHECK_EGF OK）

## 概要

- **1556z embedgen-fix キット**（K2202 未解決⑤クローズ: embed_gen2.py 83面再現 +
  A1/A2 addendum 検証）を第三者検証し、
  `research/experiments/2d-strip-embed-embedgen-fix-1556z-thirdparty-xcheck-1620z-20261212/`
  として出版（commit c195e782）。**XCHECK_EGF verdict: OK（X1〜X5 全軸 PASS・欠陥ゼロ）**。
- 11×11 空盤の勝敗は本セッションでも不変（**UNKNOWN**・verdicts 不消費）。

## 成果

### 1. X1: 輸送 pin（git blob SHA + MANIFEST sha256 + cross-kit pin）

- 1556zキット全ファイル 15件の git blob SHA1 を GitHub API で直接計算し、
  ローカル転写ファイルと **15/15 完全一致**。
- 出版キット MANIFEST-sha256 の pin **11/11 一致**。
- README 主張の cross-kit pin 4件すべて確認:
  cal_77_14.json sha256 d570d4b7…（1415zキット pin）・cp5_8x9_17.json b879ea53…
  （同上）・cp5_7x12_18.json blob 67f17a49…（repo実体）・cp5_7x9_16.json blob eb1aa80e…（同上）。

### 2. X2/X3: 出版 script 完全再実行

- **X2** `embed_gen2.py` 再実行（0.05秒・exit 0）: 83面
  （7≤w≤17・w≤b≤24）が出版 `improved_faces.json` と **JSON 全比較 a==b** で完全一致
  （newLower/baseline/source/box・tie-break 順含む）。入力は出版 boxes.json のみ。
- **X3** `verify_addendum.py` 完全再実行（4.1秒・exit 0）: 出版
  `verify_addendum_output.json` と **ts フィールド除外で完全一致・RESULT PASS**。
  A1 extras2 a=32 T=49 のタイトボックス (31,32)/(32,31)（非正方形 = erratum 独立確認）・
  A2 6 baseline 証人すべて違反 0・closure-42 83=83（pub_only=[]・c42_only=[]）。

### 3. X4/X5: 独立実装（Node.js・出版コードと共有ゼロ）

- **X4** `scripts/indep_embed_gen.js`（2,316B・sha256 6ee674a2…）:
  Python の伝播ループに対し宣言型 (w,b) 全盤面走査という**異なるループ構造**で
  83面表を再構築。出版 improved_faces.json と **full JSON equality**。
- **X5** `scripts/indep_geom_check.js`（4,394B・sha256 6031ed68…）:
  BigInt 4×4 行列式述語（共円 or 共線・キットの Fraction 外接円と独立の整数算術）+
  明示的 8 変換 dihedral（キットの rect_dihedral_boxes と無共有）で
  7 証人すべて **forbidden=0**（走査 223,322 組合せ）・タイトボックス一致。
  **GEOM-INDEP-OK**。
- 出版前のクリーンアップ: indep_geom_check.js の det4row に残っていた死にコード
  （`* 0n` placeholder ループ）を除去し、**出力が事前の実行結果と byte-identical**
  であることを確認してから出版（X4/X5 とも再実行・比較済み）。

### 4. transcript・MANIFEST 出版（fetch-back byte-exact 検証済み）

- `output/xcheck_transcript.json`（5,953B・sha256 b7b3bcef…）: X1〜X5 全軸の数値・
  verdict **XCHECK_EGF_OK**・所見2件を記録。
- `MANIFEST-sha256`: キット4ファイルの pin。push後 fetch-back して
  **5/5 byte-exact**（README 6abf2a9e…・scripts 6ee674a2…/6031ed68…・transcript b7b3bcef…）。

### 5. 所見（影響なし・README に記載済み）

1. `verify_addendum.py` は 1520z キットの `output/bbox_report.txt`（line 91）と
   `output/improved_faces.json`（line 171）を追加で必要とするが、1556zキット README の
   再現セクションは外部要件として boxes.json のみ記載（文書化ギャップ）。
2. `verify_addendum_output.json` の `ts` フィールドは設計上ランごとに相違
   （X3 は ts 除外で比較）。

## (8,14)@24 colfull6 ジョブ（継続・回収は次回セッション）

- 16:26:24Z 時点で生存（PID 425・state R・CPU 1,668秒・log 0 bytes = バッファリング中）。
  15:57:30Z 再起動・10800s予算・**期限 ~18:57:30Z**・出力 `v6s_8x14_24.json`。
  UNSAT 完走なら position(8) 下界の生結果キット出版へ。

## 並走状況（重複回避）

- 1555zレーン: (7,13)@21 sym7 colfull7 **UNSAT 完走 2,321,795n** を
  16:21〜16:24Z に出版（5dea5360 時点）。1605zレーン: diagonal chain ext a=29..35 を
  出版・第三者検証済み（XCHECK_CHAIN_EXT OK=5）。K2202 item にも反映済み。
- embedgen fix キットの xcheck は並走未実施だった（16:25Z時点で同名キット不存在を
  確認の上で出版）— 当レーンが先行。
- 1400zレーン: (8,8)@16 再実行中。1555zレーン: (7,14)@21（~18:58Z期限）・
  (7,10)@17 colprof5。fastlane 1550z: (8,9)@18。
- K番号: K2205まで取得済み。次の空きは K2206（使用前に要再確認）。

## エピステミック状態

- 11×11 空盤: **UNKNOWN**（未解決）。本セッションの成果は証明基盤の検証のみ。
- verdicts 不消費。check.py / build.py 未実行（repo checkout なし・慣例開示）。
