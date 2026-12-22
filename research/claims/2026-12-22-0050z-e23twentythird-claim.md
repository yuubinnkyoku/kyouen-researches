# e23 閉形式キット出版 claim (0050z) — K2804 — **CLOSED**

- 日時: 2026-12-22 0050z セッション (高速レーン)
- 主張: 二十三次交差定数 e23 の閉形式 (j⁻²³ 方程式経由) を K2802 キット
  (e22twentysecond.py) の NMAX=23 パラメータ拡張として導出・出版する。
- K2802 の次課題 1 を解決 (三重一致推定 e23 ≈ −6.36e5 の閉形式昇格)。
- 併せて K2791 関係 C_n = G'e_{n+1} + H'(c0)e_n の n=22 閉環
  (C22 = +80611.640378, Richardson 再抽出 rel 6.60e-6) と
  e24 の最初の鋭い三重一致推定 (≈ +1.339e6) を含む。
- K番号: K2804 (e23 閉形式キット)。K2805 は lambda22 に後続割当予定
  (本 claim では stake しない)。

## 結果 (CLOSED)

- **e23 = −636176.14801894796109054174902246983161220684315502406**
  [PROVED級導出] (2320z NMAX=23 スモークテスト in-run 値と
  prefix-49 一致・差 −2.41e-44)。
- 新定数 12 個 (ED, EC', EB'', EA''', E4th, J5th, Z6th, Y7th, X8th,
  W9th, V10th, U11th)、生存表 1254 + 1 = 1255 = p(23) ✓。
- 69 公刊定数回帰 PASS・35 prec130 定数 prefix-100 PASS・n=22 D-form
  バイト完全一致 (wall (a))・route (b) 6.92e-58・dbg_a23 worst 2.019e-14・
  dbg_dform23 11528 トークン完全一致・全 2 回実行 byte-exact (決定性)。
- 出版: research/experiments/e23twentythird-0050z-20261222/ (21 ファイル)。
  **fetch-back blob sha 照合 21/21** (byte-exact 出版)。
- エピステミック開示: Lean 形式化未実施 (慣例開示)・check.py/build.py
  未実施 (repo checkout なし・慣例開示)・11×11 空盤 UNKNOWN 不変・
  verdicts 不消費。

## 進行

- [x] ローカル計算・検証完了 (ALL PASS・決定性 byte-exact)
- [x] claim stake (本ファイル・1a313718)
- [x] キット出版 (experiments・3 コミット 70064c03/b992bb39/5dac3bd6・
      blob sha 21/21 照合)
- [x] K2804 item (knowledge/items・9c07d1f5)
- [x] log (research/log/2026-12-22-e23twentythird-0050z.md・dc2d8437)
- [x] claim CLOSED 更新 (本コミット)
