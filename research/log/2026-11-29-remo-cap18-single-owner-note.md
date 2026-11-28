# 2026-11-29 3枝REMO cap18 境界 単一オーナー宣言 (publish-then-execute)

## Status

- 宣言時 HEAD: `7e8e1e9d5`（K1387 完了コミット）。着手前に最新 main を取得済み。
- 本宣言より先の cap18 測定は 1 件も実行していない。事前に実施したのは
  器材確認のみ（K1387 監査 1e9fbeed… の AUDIT PASSED 再実行系譜と
  cap16→cap17 変換 `--check` の再確認）。

## 対象

- K1387 の限界節が登録する次の検証課題: **枝サイズ ≥ 18 は未走査。
  18 ≡ 0 (mod 3) は境界測定のない剰余で、新キー族の再開有無は次の検証課題**。
- 本宣言: 3枝REMO・r=3・枝サイズ ≤ 18 の正準プロファイル完全列挙
 （direct_constrained(18)、Burnside 予測照合）＋決定的 mask エンジン sweep
  2 走（byte-identical・外的中断時は文書化されたセグメント連結性に従う
  再開を許容し prefix byte-identical を検証）＋キー (sorted sizes, γ)
  センサスの測定・出版。
- 文脈: K1384（16≡1 不在）→ K1387（17≡2 不在・H15 の 110 と完全同一）。
  H14→H15 の 52→110 増加先例に対し 16・17 と連続不在。18≡0 は 3 剰余の
  うち唯一境界測定のない剰余（K0876 は r=4,5,6・cap≤12）。

## 機材

- `mask_engine_fast.js` / `pack_records.py`: kit 出版 byte clone（改変なし）。
- `verify_remo_k_branch_cap17_boundary.py`（sha f76fcc45…）を**改変禁止
  REFERENCE** とし、cap18 検証器は機械変換（変換 script 込み再現可能・
  `--check` で再生成 byte 同一）で派生させる。
- CNF/profs は再生成可能（非出版・size policy）。

## 事前較正（宣言前実施・測定なし）

- K1387 監査（1e9fbeed…）の AUDIT PASSED 再実行系譜・cap16→cap17 変換
  `--check` byte 同一の確認。cap18 測定値は一切未取得。

## 較正（事前登録・宣言後実行）

- 陽性対照: K1387 出版 cap17 レコード 419,181 件を D_17 部分列位置で
  全件再現（sv/fl/states 一致）＋ D_15⊂D_16⊂D_17⊂D_18 合成連鎖の機械検証。
- cap17 センサス（4,845 = 648 + 4,087 + 110・非坍縮 110 キー）の D_18 内
  完全再現。

## 受入条件

1. sweep 2 走 byte-identical（r=3、中断再開時は prefix byte-identical 検証）。
2. K1387 cap17 レコード 419,181 件の D_17 部分列位置全件再現＋合成連鎖
 （D_14⊂…⊂D_18）機械検証。
3. cap17 センサス 8 項目の完全再現。
4. fail-closed 検証器 + tamper 電池（cap17 の 10 ケース電池の cap18 版）
  fail-closed。
5. 主張は有限完全列挙の事実のみ・順位決定性は扱わない・r≥4 は触及しない。

## 暫定 K 番号

K1389 以降の空き番号（着手時に main 採番確認・衝突時は AGENTS.md に従い
再採番）。

## Not claimed

- 個別観察の全称昇格なし。標準 11×11 空盤・全 closure class は全時点
  UNKNOWN・verdict 不消費。multiplayer REMO 有限センサスであり標準盤には
  一切触れない。
