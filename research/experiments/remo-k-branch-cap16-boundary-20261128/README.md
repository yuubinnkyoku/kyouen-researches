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

宣言は K1346 を暫定予約したが既に使用済みのため、統合時に次の空き番号へ
再採番する（AGENTS.md の再採番規約）。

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
