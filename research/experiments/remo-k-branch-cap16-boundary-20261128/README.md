# 3枝REMO cap16 r=3 size boundary（2026-11-28）— 宣言 `7a1008623` の実行（キット事前準備）

## Status

- 宣言 `7a1008623`（2026-11-27、publish-then-execute・wave A）の実行。
  K0886 の限界節が登録する次の検証課題「枝サイズ≥16 は未走査。16≡1 (mod 3) で、
  これまで未観察の剰余での新キー族の出現は次の検証課題」に着手する。
- 本dirは機材の byte-clone 事前準備まで完了。正準プロファイル列挙
 （direct_constrained(16) 系譜）・sweep 2 走（byte-identical 受入条件）・
  D_14⊂D_15⊂D_16 部分列再現・キー census・fail-closed 検証器機械変換・
  tamper 電池は後続ラウンドで実行する。

## 機材（byte-clone、sha256 は MANIFEST-sha256.txt）

- `scripts/mask_engine_fast.js`: cap15 kit（`remo-k-branch-cap15-boundary-20261116`）
  の出版 blob と byte 同一（K0876 系譜・改変なし）。
- `scripts/pack_records.py`: 同 kit から byte clone（packed 出版形式の部分分割）。
- `scripts/verify_cap15_REFERENCE.py`: cap15 検証器の byte clone（**改変禁止の
  参照用**）。cap16 検証器はこれからの機械変換で派生させる
  （K0883→K0886 の変換先例に従い、変換 script 込みで再現可能に）。

## 再現・実行形式（cap15 report.md からの引き継ぎ）

- sweep: `node mask_engine_fast.js profs.json 3 out.jsonl`
  （profs.json = 正準 cap≤16 列挙。検証器内蔵 `direct_constrained(16)` と
  byte 単位で同一の profile 列を生成すること）。
- cap15 実績: 189,864 プロファイル 814.3s。cap16 はこれより大きい。
- 受入条件は宣言 `7a1008623` の 5 条件（sweep 2 走 byte-identical、
  K0886/K0883 出版レコードの部分列全件再現、cap15 キー数 3,060・非坍縮
  110 キー再現、fail-closed 検証器 + tamper 電池、有限完全列挙の事実のみ）。

## 暫定 K 番号

宣言は K1346 を暫定予約したが既に使用済みのため、次の空き番号へ再採番する
（AGENTS.md の再採番規約）。作業中に K1381（origin/main・w22-s4-game）、
K1382・K1383（並行レーン）が使用されたため、本レーンは **K1384** を
仮番号として使用する。統合時に衝突があれば再採番する。

## scope

multiplayer REMO 有限センサス。標準 11×11 空盤・全 closure class は
全時点 UNKNOWN・verdict 不消費・順位決定性は扱わない・r≥4 は対象外。

## 実行結果（2026-11-29、sweep 段階）

- 正準プロファイル列挙: **285,252**（direct_constrained(16)、Burnside
  fix=(1,624,314, 28,770, 444)、(1,624,314 + 3×28,770 + 2×444)/6 = 285,252
  と一致）。
- sweep 2 走（`node mask_engine_fast.js profs16.json 3 out_sweepN.jsonl`）:
  285,252 レコードずつ、sha256 **`3db0ebb4…`** で **byte-identical PASS**
  （受入条件 1）。
- packing: `pack_records_cap16.py` で [i, sv, fl, states] 形式 5,079,025 B、
  joined sha256 `7fe1ea79…`、**6 部分分割**（各 47,542 レコード・約 800KB、
  cap15 の 3 部分約 1.07MB の pushable サイズ慣例を踏襲）。
- 部分列再現（受入条件 2 の予備検証）: `check_subsequence_cap15.py` —
  K0886 出版 cap15 レコード 189,864 件が cap16 正準列挙の順序保存部分列
  として全件出現、**(sv, fl, states) 不一致 0**
  （`output/subsequence_check.json`）。cap15 検証器の direct_constrained(15)
  を byte-clone から使用。
- CNF/profs は再生成可能（非出版、size policy）。

残り（wave 5）: キー (sorted sizes, γ) センサス、cap14 レコードの D_14 部分列
全件再現の形式検証込み実装、fail-closed 検証器の機械変換、tamper 電池、
K 項目（暫定 K1346 は使用済みのため再採番）。

## 実行結果（2026-11-29、検証・受入段階 = wave 5）

### 検証器の機械変換

- `scripts/verify_remo_k_branch_cap16_boundary.py`（29機械チェック +
  3 live チェック・stdlibのみ・決定的）は `scripts/verify_cap15_REFERENCE.py`
  （K0886 検証器の byte clone・改変禁止の参照用・sha256ピン）から
  `scripts/transform_cap15_to_cap16.py` により機械変換で派生した
  （shaピン入力 + アンカーassert付き置換群。`--check` で再生成が
  byte 同一であることを確認。ゲーム機構・列挙・Burnside・mask twin は
  K0886/K0883 系譜の verbatim）。
- 定数は `scripts/measure_cap16_constants.py` がコミット済みレコードから
  測定し `output/measure_cap16_constants.json` に記録した値を埋め込む。
- live check L2 のストライド較正は `scripts/probe_live_stride.py`
  （stride 32 を維持 → D_16 の 8,915 サンプル）。

### センサス（受入条件 3・5）

- キー数 **3,876** = 一様決定 **513** + 一様非決定 **3,253** + mixed **110**。
- **mixed は定理H15の110キーと完全一致 — サイズ16境界で新キー族は出現しない**。
  16≡1 (mod 3) は初の未観察の剰余だったが、新キー世代は15で止まった
  （有限完全列挙の事実・全称主張ではない）。サイズ16枝を含む **816キーは
  すべて坍縮**（mixed の枝サイズ構造は {8,9,14,15} のまま不変）。
- cap15 センサス（3,060キー・一様決定399・一様非決定2,551・mixed 110・
  状態総数1,545,731,088・最大120,202）が D_16 内（最大枝サイズ<16）で
  完全再現。
- 最大状態数 **190,106**（状態総数 **3,336,543,435**）。

### 部分列連鎖と交差照合（受入条件 2）

- **D_14⊂D_15⊂D_16 の順序保存部分列連鎖を位置合成で機械検証**:
  D_14 の123,272位置が D_15 経由で D_16 に完全合成（合成不一致0）。
- K0886 出版 cap15 レコード **189,864件** を D_15 部分列位置で全件再現、
  K0883 出版 cap14 レコード **123,272件** を D_14 部分列位置で全件再現
  （いずれも sv/fl/states 不一致 **0**・per-part shaピン + joined shaピン）。
- K0886 監査JSON（sha256ピン）の110キー mixed_partition と完全一致
  （H15キーの分割は完全不変）。K0876（22キー分割）・K0883（52キー分割）
  監査とも照合済み。

### FL補題・剰余レンズ

- 補題FL（可能第1敗者 == {C_i mod 3}）は**全 285,252 プロファイルで違反0**
  （cap15 検証器は mixed キーのプロファイルのみ計上していたのに対し、
  cap16 検証器は全域で検査。注記に明記）。
- 剰余類計数（3,876キー）: 1剰余651・2剰余2,550・3剰余675。
  1剰余・3剰余はすべて坍縮、2剰余の非坍縮は110のみ（全部剰余対{0,2}）。
  「非坍縮⇒2剰余{0,2}」必要条件観察はサイズ16でも無反例。

### live チェック・tamper 電池・再現性

- live: cap≤7 全域 **2,048 verdicts** で verbatim == mask twin ==
  committed JS records、stride 32 層化サンプル **8,915 verdicts**、
  K0862 出版 **44 witness** を verbatim エンジンで再検証
  （committed records とも突合）。
- tamper 電池 `scripts/tamper_battery_cap16.py`: レコード改変（part byte
  flip・states改変+再ピン・順序入替+再ピン）・検証器改変（RECORDS_EXPECTED
  定数・K0886 joined shaピン・census 比較論理）・交差アーティファクト改変
  （cap15 part byte flip・cap15 監査JSON）の **8ケースがすべて fail-closed**
  （`output/tamper_battery.json`。クリーン対照は本dirの無改変フル実行）。
- assemble 二重実行で監査JSON **byte 同一**。別プロセス再生成でもコミット済み
  監査（sha256 **`a6527a6c…`**・LF）と byte 一致。監査書き出しは
  `newline=""`（LF固定）で committed-file 照合は CRLF→LF 正規化許容
  （cap15 系譜の text モード書き出しは Windows 実行で CRLF 監査を残し
  次回照合が必ず失敗する潜在バグのため・詳細は completion log）。
- 監査入力の読み取りは CRLF 許容の二段sha照合（raw → CRLF→LF 正規化）。
  ピンはコミット済み LF blob の sha256。`.gitattributes` が `.jsonl` を
  eol=lf 指定していないため autocrlf=true の Windows checkout では
  `.jsonl` part が CRLF 化するが、正規化は行指向ファイルに対して無損失で
  監査バイトは環境非依存（読み取りモードは stdout に記録・監査には含めない）。

### K 項目

- **K1384**（仮番号。作業中に K1381・K1382・K1383 が並行レーンに使用された
  ため次の空き番号を使用。統合時に衝突再採番）:
  `research/knowledge/items/K1384-remo-k-branch-cap16-boundary.md`。
  完了記録: `research/log/2026-11-29-remo-cap16-completion.md`。

### 再現

```sh
cd research/experiments/remo-k-branch-cap16-boundary-20261128
python3 scripts/verify_remo_k_branch_cap16_boundary.py
# -> AUDIT PASSED + LIVE OK x3（2回実行で監査JSON byte同一）
python3 scripts/transform_cap15_to_cap16.py --check   # 変換の再現確認
python3 scripts/tamper_battery_cap16.py               # tamper 電池（約50分）
```

スイープレコードの再生成は `node scripts/mask_engine_fast.js profs16.json 3 out.jsonl`
（profs16.json = 正準 cap≤16 列挙。検証器内蔵 direct_constrained(16) と
byte 単位で同一の profile 列を生成すること）。
