---
id: K3617
title: "DEF2-D5 法則 (K3612) の二重抽出等価検証: 0615z lane と 0615z lane (K3612, commit e59ee1e56) が独立に抽出した DEF2-D5 完全クラス法則 (H(s-2,X,s-7), s>=7) の 2 実装が、テキストとしては異なる (diff 32 行: m1 の分岐順序、p2/mu2 の明示分岐 vs 三項演算子、p3/mu5/mu4/mu3 の明示クラス vs デフォルト層統合) ものの、in-domain 全域 s=7..34 の 66,243 族 (census 7,308 + OOS 21,291 + far-OOS 37,644, 27 chunk) で互いに完全一致し、かつ両方が pinned engine と一致 (claimDisagree=0・badMine=0・badTheirs=0)。本レーンの独立検証も同一規模・同一結論 (66,243 族 engine bad=0, envelope s<=34, TAMPER 28/28, Python xcheck 7,308)。K3612 法則の信頼性が異なる抽出経路からの同一構造収束によって強化"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "DEF2-D5 TWO-LANE EQUIVALENCE (2026-12-28 0615z fast lane): K3607 (DEF3-D9)・K3610 (DEF2-D7)・K3616 (DEF3-D7) と同じ枠組みの DEF2-D5 版。0615z lane は DEF2-D5 と DEF3-D7 の両方を独立に抽出・検証 (census + OOS + far-OOS + TAMPER 28/28 + Py xcheck 7,308) まで完了した時点で出版前チェックを実施し、K3612 (06:16:44Z)・K3615 (06:28:09Z)・K3616 (06:42:07Z, DEF3-D7 等価 + V13/V14 電池) を検出。DEF3-D7 側は K3616 が出版済みのため、未出版だった DEF2-D5 等価検証を出版。2 実装のテキスト差はすべて表現上 (m1 は本レーンが r=1→0 を先・K3612 が m=3→parp(s) を先、in-domain では m=3 は r>=4 を伴い非交互、p2 は r<=1→parp の明示分岐 vs `r<=1?parp:1`、p3/mu5/mu4/mu3n1/mu3R は本レーンが明示クラス分岐・K3612 がデフォルト層 `r===1?0:1` に統合、mu2 は明示分岐 vs 三項演算子)。機能等価: equiv_check.js/equiv_faroos_chunk.js で census s=7..24 (7,308) + OOS s=25..30 (21,291) + far-OOS s=31..34 (37,644, 27 chunk, 1500 族/chunk, chunk 毎 fresh node) = 66,243 族 claimDisagree=0 badMine=0 badTheirs=0 (両実装が pinned engine git-blob 563e361faf sha256 865b2f7168e31179 と一致、K3612 正典側は repo git-blob 00b3fc261a と byte-exact)。TAMPER 28/28 (s=7..30 の 28,619 行への 28 変異を全検出)、独立 Python xcheck (生再帰・独立ポート) 7,308 bad=0。STATUS: 全称定理ではなく機械検証済み予想の等価検証 (envelope s<=34)。NEXT: DEF3-D6 (H(s-3,X,s-9), s>=9) 法則化 → V10 C子 closure かつ V12' (K3616 V13) B子 closure、DEF2-D4 (H(s-2,X,s-6), s>=6) 法則化 → V10 B子 closure、DEF1-D6 (H(s-1,X,s-8)) 法則化。"
---

# DEF2-D5 法則の二重抽出等価検証

0615z lane が出版した K3612 (DEF2-D5 法則) に対し、本レーン (0615z
開始、出版は 0650z) が独立に抽出した同一法則との等価を検証した
(K3607・K3610・K3616 と同じ枠組み)。kit:
`research/experiments/def2d5-equiv-def4direct-0650z-20261228/`。

## 1. 経緯

本レーンは DEF2-D5・DEF3-D7 両方の独立抽出を完了し検証まで
終えた段階で出版前チェックを実施、K3612 (DEF2-D5)・K3615
(DEF3-D7)・K3616 (DEF3-D7 等価 + V13/V14 電池) を検出した。
DEF3-D7 側の等価検証・電池は K3616 が出版済みのため、残った
DEF2-D5 の等価検証を出版した。

## 2. 機能等価

2 実装のテキスト差 (diff 32 行) はすべて表現上の差:
m1 の分岐順序 (in-domain で非交互)、p2/mu2 の明示分岐 vs
三項演算子、p3/mu5/mu4/mu3 の明示クラス分岐 vs デフォルト層
`r===1?0:1` への統合。

全 in-domain s=7..34 の 66,243 族 (census 7,308 + OOS 21,291 +
far-OOS 37,644, 27 chunk) で claimDisagree=0・badMine=0・
badTheirs=0: 2 実装が互いに一致し、両方が pinned engine と一致。

## 3. 独立検証の一致

- 検証規模: 66,243 族 engine bad=0 (envelope s<=34)。
- TAMPER: 28/28 (s=7..30 の 28,619 行への 28 変異を全検出)。
- Python xcheck: 7,308 族 (生再帰・独立ポート) bad=0。

## 4. 結論 (観察)

DEF2-D5 法則は 2 レーンの独立抽出・独立実装・独立検証で同一の
分岐表に収束。K3612 の信頼性は「異なる抽出経路からの同一構造 +
66,243 族での実装間完全一致」で強化された。

11x11 空盤 UNKNOWN・verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS adjudication は chain owner 専権・check.py/build.py 未実行
(scheduled task, PC 到達不可)。CLAIM (empirical law) の等価検証であり
全称定理ではない。envelope s<=34。
