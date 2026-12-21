# 2026-11-29 3枝REMO cap17 境界 単一オーナー宣言 (publish-then-execute)

## Status

- 宣言時 HEAD: `db49265c4`（K1384 完了コミット）。着手前に最新 main を取得済み。
- 本宣言より先の cap17 測定は 1 件も実行していない。事前に実施したのは
  器材確認のみ（下記）。

## 対象

- K1384 の限界節が登録する次の検証課題: **枝サイズ ≥ 17 は未走査。
  17 ≡ 2 (mod 3) は 8・14 と同剰余で、新キー族の再開有無は次の検証課題**。
- 本宣言: 3枝REMO・r=3・枝サイズ ≤ 17 の正準プロファイル完全列挙
 （direct_constrained(17)、Burnside 予測照合）＋決定的 mask エンジン sweep
  2 走（byte-identical）＋キー (sorted sizes, γ) センサス（一様決定 /
  一様非決定 / mixed）の測定・出版。
- 判定は有限完全列挙の事実のみ（全称昇格なし）。「サイズ 16 で新キーなし」
  の K1384 を反例可能な系列観察として扱う（H14→H15 で 52→110 と増えた
  先例があり、17 での再開・不在のどちらも知見）。

## 機材

- `mask_engine_fast.js` / `pack_records.py`: cap15/cap16 kit 出版 byte clone
  （改変なし）。`verify_remo_k_branch_cap16_boundary.py`（sha 07a0b5a4…）を
  **改変禁止 REFERENCE** とし、cap17 検証器は機械変換（変換 script 込みで
  再現可能・`--check` で再生成 byte 同一）で派生させる。
- 正準列挙は cap16 検証器系譜の `direct_constrained(17)`、Burnside
  fix(17) 予測との一致を機械検証。
- CNF/profs は再生成可能（非出版・size policy）。生 sweep・packed 部分・
  records・meta・監査 json を出版。

## 事前較正（宣言前実施・測定なし）

- cap16 検証器が出版済み cap16 レコードに対して AUDIT PASSED + LIVE OK
  （K1384 の監査 a6527a6c… と同一結果の再実行）。
- cap15→cap16 機械変換の `--check` が byte 同一再生成を確認
 （K1384 出版物の通り）。cap17 測定値は一切未取得。

## 較正（事前登録・宣言後実行）

- 陽性対照: K1384 出版 cap16 レコード 285,252 件を D_16 部分列位置で
  全件再現（sv/fl/states 一致）＋ D_15⊂D_16⊂D_17 合成連鎖の機械検証。
- cap16 センサス（3,876 = 513 + 3,253 + 110・非坍縮 110 キー）の D_17 内
  完全再現。

## 受入条件

1. sweep 2 走 byte-identical（r=3）。
2. K1384 cap16 レコード 285,252 件の D_16 部分列位置全件再現＋合成連鎖
  （D_14⊂D_15⊂D_16⊂D_17）機械検証。
3. cap16 センサス 8 項目の完全再現。
4. fail-closed 検証器 + tamper 電池（cap16 の 8 ケース电池の cap17 版＋
  必要に応じた追加）fail-closed。
5. 主張は有限完全列挙の事実のみ・順位決定性は扱わない・r≥4 は触及しない。

## 暫定 K 番号

K1387（main 採番確認は着手時に再実施・衝突時は AGENTS.md に従い再採番）。

## Not claimed

- 個別観察の全称昇格なし。標準 11×11 空盤・二石 root・全 closure class は
  全時点 UNKNOWN・verdict 不消費。multiplayer REMO 有限センサスであり
  標準盤には一切触れない。
