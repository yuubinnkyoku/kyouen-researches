# 2026-11-30 K1486 — 偶数 h の translation 軌道構造と member 総数公式

## 背景

K1485 で h≤10 のセンサス member が既知構成の六変換閉包と精確一致することを
確定し、残務として「h の素因数分解から translation 軌道数・member 総数を
予測する closed form」を挙げていた。

## 成果

h=4..30 の全偶数 h で translation 2^i の六変換軌道構造を検証:

- 単位 i は逆元類 {i, h−i} に merge、類間で軌道は disjoint。
- orbit(2)=3 要素・他 6 要素、**member 総数 N(h) = 3 + 6(φ(h)/2 − 1)**。
- verify チャンネルで各軌道の 2 べき要素がちょうど {2^a, 2^{h−a}} である
  ことを確認 (disjointness の機構: 1−2^a 等の非 2 べき性)。
- h≤10 は K1481–K1485 のセンサスと精確一致。**h=12 (q=4096) の census
  は 9 指数でうち 6 は orbit(32) 由来**という予測を生成 (予想 E・未検証)。

probe 70 group checks・verify 120 checks ALL_OK・2 走 byte 同一。
verify 初版の brute-force 逆元は h=30 で timeout → 再帰拡張 Euclid に変更
(アルゴリズム差異は保持)。

## 出版

kit `research/experiments/ag2q-mono-hyperoval-even-h-orbit-structure-20261130/`・
item K1486・本 log。

## 次候補

1. q=4096 (h=12) センサス (16MiB 問題の回避: carry-less 乗算・表分割)。
2. 予想 E の全称化整理 (Glynn Theorem 2.14 依存)。
