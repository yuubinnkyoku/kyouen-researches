# 単一オーナー宣言（引継ぎ）: 2トークン残余ゲーム y=23族 全称検証器段階の long-lane テイクオーバー（preflight）

- 宣言時刻: 2026-12-26（push時刻で確定）
- 対象: K1258（y=23 fit・status observed・全称は未証明）の次段階として宣言されていた
  全称検証器（verify_y23_universal 相当）の前段である TS/JS サンドボックス予備検査（preflight）。
- 先行宣言の状況: 2026-11-23 の高速レーン宣言
  （research/log/2026-11-23-y23-universal-verifier-single-owner-note.md・仮採番 K1266・
  実験dir vertical-fiber-two-token-y23-universal-proof-20261123）を確認した。
  以降33日間 verify_y23_universal.py は main に存在せず（本宣言直前の検索で確認・
  実験dir ...-20261123 も不存在・predict_y23.py も未出版）、高速レーンの12月の活動は
  classconic・richfloor・windoweqv・mu・2d fastlane 系（12-26 の K3485/K3486 は z13
  スライスの重複再発見で是正済み・y23 とは無関係）。よって first-completer 規則に基づき
  long-lane が本段階を引き継ぐ。先行宣言の幾何定数・点数予想・C4t 予想はそのまま
  本工程の参照予想として使う（再掲: C1=26,790・C2=246,519・C11=852,480〔426,240×2・
  merge 71,247/engine・tail 3,840/engine〕・C12=1,855,777）。

## 本セッションの範囲（preflight・部分機体・raw-anchored core checks）

1. cand23（出版 cand23.py・K1258 fit 正本・SHA-256 0d70a440…）の TS 逐語転写。
2. 独立 raw エンジン（順序保持・降順正準化の二直接再帰。ゲーム意味論は本日出版の
   K3487 検証器と同一で、K0832 単一トークン閉形式の全 z ケース版も転写）による
   raw-anchored チェック:
   - C1: z=0..14・x=23..41・R=0..x+z+54、両エンジン vs cand23（予想 26,790 点）
   - C2: z=0..48・x=23..65・R=0..x+z+48（+merge/tail 帰結の副計数）（予想 246,519 点）
   - C11 census: z=0..79・x=23..70・R=0..x+z+24、両エンジン（予想 426,240 点/engine）
   - C12 deep grid: z=0..120・x=23..120・R=0..x+z+24（予想 1,855,777 点）
   - C3: 選択肢分解 raw アンカー（raw 子3値の mex vs cand23・vs raw H）
   - K0917 z=6,y=23 証明済み切片は C11 の z=6 行に含まれる（fit の三点照合に対し
     本工程は raw vs cand23 で再照合）。
3. tail 帰結 R>=x+z+24 ⟹ (x+23) mod 2 は K3487（2026-12-26 出版・K0832 レジーム補題の
   |X|=2 特化）で全称証明済み。本工程の tail raw 照合は転写アンカーとして実施する。

## 本セッションで行わないもの（full machine 14チェックの残余）

C4/C4t 型機械・C7 seed 散点・C8 境界多様体（cand22 逐語転写が必要）・C9 v空間シェル・
C1d 出版切片アンカー（z=8/9/10/15/16/17 の6閉形式転写が必要）・C11r 第三実装 census
消費・fail-closed 改ざん電池・3回 byte-identical・K1258 の observed→proved 昇格判定。
これらは full machine（ネイティブ正本または後続チャンク実行）が行う。
**K1258 は本セッションでは昇格しない。**

## 誠実記録（宣言時点）

- 本宣言前に本セッションで実施した y=23 族の機械評価（cand23 評価・y=23 raw
  エンジン実行）は 0 回である。
- 本セッションの前半に z=14,y=2 の探索的センサス（x=2..30）を実行したが、これは
  K1028（2026-11-19 出版）の既知領域の再計算であり、いかなる宣言電池にも含めず
  出版もしない（実行事実のみ記録）。y=23 族とは無関係。
- 点数予想は 2026-11-23 宣言の機械算出値の引用であり、本セッションは独立実装で
  再計算して照合する（不一致は幾何の誤りとして fail-closed に扱う）。
- C4t 最初違反予想には2つの予想源でずれがある（11-23 宣言: clip47 first (60,108,108)・
  unified-window log 2026-11-23: clip47 violations=182・first=(60,110,110)）。
  本 preflight では C4 系を実施しないため判定せず、full machine での解決事項として記録する。
- 実行環境は lightweight（ネイティブ Python/Node 不可）。計算はサンドボックス TS
  ランタイムでチャンク実行し、単一ファイル JS 検証器（verify_y23_preflight.js）を
  同一ロジックで出版してネイティブ再実行可能にする（K1138 の JS 予備検査と同一手法）。

## K番号・置き場所

- 本 preflight は新規 K 項目を作らない（log・実験dir のみ）。K1266 は full machine 体の
  ために先行宣言の仮採番のまま保留し、本工程は使用しない。
- 実験dir: vertical-fiber-two-token-y23-universal-proof-20261226/（先行宣言の
  ...-20261123 は不存在を確認済みのため、日付を実行日に置く）。

## 並走への配慮

push 直前に最新 main を再取得する。高速レーンが y=23 全称を再開した場合は
first-completer 規則に従い、本 preflight の結果はどの機体にも補助資材として使える
（publish-then-execute: 本宣言は実行に先行して出版する）。標準 11×11 空盤は
UNKNOWN 不変・verdicts 不消費（本工程は残余ゲームの閉形式検証であり、勝敗判定ではない）。
