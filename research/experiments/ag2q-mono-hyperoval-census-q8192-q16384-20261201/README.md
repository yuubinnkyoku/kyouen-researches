# 単項 hyperoval 指数センサス q=8192 / q=16384（2026-12-01）

K1488（q=2048/4096）の直接延長。K1482 slope-injectivity 補題ベースの
全指数センサスを h=13・h=14 に適用し、帰属を既知構成（translation・Segre・
Glynn）の六変換閉包と両方向で照合した。

- 結果: **q=8192 は 51 指数（beyond-classical なし・h=11 に続く）**、
  **q=16384 は 15 指数（conjecture E (K1486) の h=14 検証成立・translation のみ）**
- 手法・検証: PROOF.md 参照。実装は K1488 kit の census_a.js/census_b.js を
  多項式引数のみ変更（canary 回帰 5 件すべて出版表と一致・両実装 2 走 byte 同一・
  第3チャンネル bad=0）
- 帰属: attribution_h13.js / attribution_h14.js（q−1 上の純整数論）

再現: `sh run_all.sh`（node 必要・全体で 1 分強）。

## h=15 (q=32768) 追記（同日）

q=32768 は **39 指数** = translation 21 (N(15)) + Segre 6 + Glynn 12。
beyond-classical なし・両方向精確一致。h=5..15 全偶奇で known-only が
計算機検証済み。実行は census 1 回ずつ分割で（300 秒上限）。

## h=16 (q=65536) 追記（同日・チャンク分割）

q=65536 は **21 指数 = translation のみ** で **K1486 予想E の h=16 検証成立**
(N(16)=21・両方向精確)。300 秒上限のため d レンジ 8 チャンク分割で実行
（`census_a_r.js`/`census_b_r.js`・全 16 チャンク 2 走 byte 同一・A/B 一致・
stage 総和 65,535 = q−1）。h=5..16 全偶奇で census = 既知構成六変換閉包。
