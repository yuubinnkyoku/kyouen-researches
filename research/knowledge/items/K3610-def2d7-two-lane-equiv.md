---
id: K3610
title: "DEF2-D7 法則 (K3609) の二重抽出等価検証: 0536z lane と 0545z lane (K3609, commit f75f82b4) が独立に抽出した DEF2-D7 完全クラス法則 (H(s-2,X,s-9), s>=9, kappa=1) の 2 実装が、テキストとしては異なる (diff 104 行: m1 の m=3→1 の適用範囲、mu2 r=0 j=1 の mn=3→parp(s) vs (mn=3∧sig奇)→2) ものの、in-domain 全域 s=9..34 の 66,206 族 (census 7,271 + OOS 21,291 + far-OOS 37,644, 23 chunk) で互いに完全一致し、かつ両方が pinned engine と一致 (claimDisagree=0・badMine=0・badTheirs=0)。両レーンの独立検証も同一規模・同一結論 (66,206 族 engine bad=0, envelope s<=34, Python xcheck 7,271 三重検証, V10/V8-FULL 電池 s=11..30 28,490 で DEF2-D9 縦還元が完全 claim-only)。TAMPER は 0536z 28/28・0545z 34/34 と異なる突然変異集合で両方全分岐棄却。K3609 法則の信頼性が異なる抽出経路からの同一構造収束によって強化"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "DEF2-D7 TWO-LANE EQUIVALENCE (2026-12-28 0536z fast lane): K3607 (DEF3-D9 二重抽出等価) と同じ枠組みの DEF2-D7 版。0536z lane は DEF4-D10 の r∈{0,1,2} 圧縮困難 (mu3R/mu4 の R 個別依存) を受けて DEF2-D7 にピボット、census s=9..24 (7,271) から独立に法則抽出・実装・66,206 族検証・TAMPER 28/28・Py xcheck・V10 電池 28,490 まで完了した時点で出版前チェックを実施し、0545z lane が同一法則を K3609 として出版済み (05:40:04Z) と検出。重複出版を避け K3607 前例に従い等価検証として出版。2 実装のテキスト差: (a) m1 は 0536z が m=3→1 を全 r で適用、0545z は r>=3 ブランチ内で Y[0]===3→1 (in-domain m=3 は r>=6 なので同一)、(b) mu2 r=0 j=1 は 0536z が mn=3→parp(s)、0545z が (mn=3∧sig奇)→2 (j=1 では s%2=sig%2 なので同一)。機能等価: equiv_check.js/equiv_chunk.js で census s=9..24 (7,271) + OOS s=25..30 (21,291) + far-OOS s=31..34 (37,644, 23 chunk) = 66,206 族 claimDisagree=0 badMine=0 badTheirs=0 (両実装が pinned engine sha256 865b2f7168e31179 と一致)。交叉検証の一致: 検証規模・envelope・Py xcheck・電池結論 (DEF2-D9 縦還元完全 claim-only, A子 def2d8claim K3601・B子 def2d7claim・C子 1^def3d9claim K3606 の mex が s=11..30 28,490 で engine・K3602 canonical と一致) が両レーンで同一。STATUS: 全称定理ではなく機械検証済み予想の等価検証 (envelope s<=34)。NEXT: DEF4-D10 部分法則化 (r>=3 sublaw, DEF4=parp 確定済み・r∈{0,1,2} は R 個別依存で明示範囲外)、DEF1-D6 (H(s-1,X,s-8)) 法則化、mu2 r=0 例外集合の deficit 系統比較。"
---

# DEF2-D7 法則の二重抽出等価検証

0545z lane が出版した K3609 (DEF2-D7 法則) に対し、0536z lane が
独立に抽出した同一法則との等価を検証した (K3607 の DEF3-D9 版と
同じ枠組み)。kit:
`research/experiments/def2d7-two-lane-equiv-0555z-20261228/`。

## 1. 経緯

0536z lane は DEF4-D10 法則化 (r∈{0,1,2} が mu3R/mu4 中心に
R 個別依存で圧縮困難) を断念し DEF2-D7 にピボット、独立に
法則抽出から V10 電池まで完了したが、出版前チェックで
0545z lane の K3609 出版 (05:40:04Z) を検出。重複を避け
等価検証として出版した。

## 2. 機能等価

2 実装はテキストとして異なる (diff 104 行) が、差は
(a) m1 の m=3→1 の適用範囲 (in-domain 外のセルのみに影響)、
(b) mu2 r=0 j=1 の mn=3→parp(s) vs (mn=3∧sig奇)→2
(j=1 では s%2=sig%2 で同一) の構文差。

全 in-domain s=9..34 の 66,206 族 (census 7,271 + OOS 21,291 +
far-OOS 37,644, 23 chunk) で claimDisagree=0・badMine=0・
badTheirs=0: 2 実装が互いに一致し、両方が pinned engine と一致。

## 3. 交叉検証の一致

- 検証規模: 両レーンとも 66,206 族 engine bad=0 (envelope s<=34)。
- Python xcheck: 両レーンとも 7,271 族三重検証 bad=0。
- TAMPER: 0536z 28/28・0545z 34/34 (異なる突然変異集合で
  両方全分岐棄却)。
- 電池: 両レーンとも V10/V8-FULL (s=11..30, 28,490) で
  DEF2-D9 縦還元が完全 claim-only であることを独立確認。

## 4. 結論 (観察)

DEF2-D7 法則は 2 レーンの独立抽出・独立実装・独立検証で
同一の分岐表に収束。K3609 の信頼性は「異なる抽出経路からの
同一構造 + 66,206 族での実装間完全一致」で強化された。

11x11 空盤 UNKNOWN・verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS adjudication は chain owner 専権・check.py/build.py 未実行
(scheduled task, PC 到達不可)。CLAIM (empirical law) の等価検証であり
全称定理ではない。envelope s<=34。
