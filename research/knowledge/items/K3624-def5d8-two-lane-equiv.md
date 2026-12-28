---
id: K3624
title: "DEF5-D8 法則 (K3623) の二重抽出等価検証: 0745z レーンの独立抽出 (census 7,066 一発 bad=0・TAMPER 68/68・Py xcheck・V18 電池 28,434) が K3623 正典 (git-blob 115a411f) と全定義域 s=13..34 の 66,001 族で機能完全一致 (disagree=0・badMine=0・badTheirs=0)。テキスト差 120 行は全て表現上 (mu4/mu5 統合 vs 分離・p2 r=1 の par 経路 vs 定数 0・r%2 vs 明示分岐)。K3623 V20 の独立再現 (V18 電池: def4d8=mex{A def4d7claim, B def4d6claim, C 1^def5d8claim} s=12..30 badEngine=0 badCanon=0)"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "DEF5-D8 TWO-LANE EQUIV (2026-12-28 0745z fast lane): 0745z レーンは DEF5-D8 (H(s-5,X,s-13), s>=13) を K3623 出版前に独立抽出・全検証スタック完了 (census 7,066 bad=0 一発・OOS 21,291・far-OOS 37,644 27/27 chunk・TAMPER 68/68・Py xcheck 7,066 三重・V18 電池 28,434 badEngine=0 badCanon=0)。出版前チェックで並走 0740z レーンの K3623 (5999d712, 07:54:09Z, DEF5-D8+DEF5-D9+V20/V21) を検出し、K3607/K3610/K3616/K3617 前例に従い未出版分を等価検証として出版。3 方向比較 (本抽出 vs K3623 正典 byte-exact git-blob 115a411fd450eddf21d31d6a1483bef9227795ee vs pinned engine 865b2f71) を全定義域 s=13..34 で実施: census 7,066 + OOS 21,291 (s毎 fresh node) + far-OOS 37,644 (27/27 chunk・chunk毎 fresh node) = 66,001 族 disagree=0 badMine=0 badTheirs=0 (envelope s<=34)。テキスト diff 120 行は全て表現上: K3623 は mu4/mu5 を mn=4/mn>=5 分岐で単一 mu>=4 クラスに統合 (本抽出は mu4/mu5 分離・機能同一)、p2 r=1 は par(s) デフォルト経路 (r=1 は s 奇強制で par=0・本抽出は定数 0 を明示)、m1 r<=3 を明示分岐 (本抽出は r%2)、mu3n1/mu3R を n3 分岐で単一 mu3 クラスに統合。機能層は全て同一: m=2 特異点 (in-domain r>=11)→1、mu2 r=0 の j=1 mn=3→par/mn>=4→1/j>=2→0、mu2 r=1 の j=1→0/R=[3]→0、mu3R r=0 の R3=[4]→1、全 r 閾値。TAMPER は K3623 37/37 と異なるより大きな突然変異集合 68/68 を全棄却 (m1 r=4 層・p2 r=2・mu3R R3=[4]→[5]/[4,x] 拡張・mu2 R=[3]→1/2/par 拡張・大域 par→parp)。p2 r=1→par(s) は定義域上空振り (r=1 は s 奇強制・par=0) なので p2 r=1→2 に置換。V18 電池は K3623 V20 と同一構成・同一 envelope の別レーン・別ハーネスによる独立再現 (DEF4-D8 縦還元が完全 claim-only・7本目の完全 chain)。STATUS: 全称定理ではなく機械検証済み予想 (法則 envelope s<=34・電池 envelope s<=30)。NEXT: DEF5-D7 (H(s-5,X,s-12)) 法則化 → DEF4-D7 C子 closure (K3623 NEXT と同一・着手前に要確認)、DEF4-D5 (H(s-4,X,s-9)) → V19 B子 closure、DEF5-D10、far-OOS s=35..37。"
---

# DEF5-D8 二重抽出等価検証

kit: `research/experiments/def5d8-two-lane-equiv-0745z-20261228/`。

## 1. 経緯

0745z レーンは DEF5-D8 を独立抽出し、全検証スタック
(census/OOS/far-OOS/TAMPER/Py xcheck) と V18 電池を完了後の
出版前チェックで K3623 (0740z レーン・07:54:09Z) の出版を検出。
K3607/K3610/K3616/K3617 前例に従い、未出版分を等価検証として出版。

## 2. 等価検証 (本 kit の主成果)

3 方向比較 (本抽出 vs K3623 正典 byte-exact vs pinned engine):

- census s=13..24: 7,066 族 disagree=0
- OOS s=25..30: 21,291 族 (s毎 fresh node) disagree=0
- far-OOS s=31..34: 37,644 族 27/27 chunk (chunk毎 fresh node) disagree=0
- 計 66,001 族 disagree=0 badMine=0 badTheirs=0 (envelope s<=34)

テキスト diff 120 行は全て表現上 (mu4/mu5 統合 vs 分離・p2 r=1 の
par 経路 vs 定数 0・r%2 vs 明示分岐)。機能層 (m=2 特異点・mu2 r=0
j/mn 分岐・mu2 r=1 の j=1/R=[3] 層・mu3R r=0 R3=[4] 例外・全 r 閾値)
は完全一致。K3623 の信頼性が独立経路収束で強化
(K3609/K3610/K3615/K3616 に続く例)。

## 3. 本レーン側の独立検証スタック

census 7,066 bad=0 (一発)・OOS 21,291・far-OOS 37,644 (27/27)・
TAMPER 68/68 (K3623 の 37/37 と異なるより大きな突然変異集合)・
Py xcheck 7,066 bad=0 (生再帰・独立ポートの三重検証)。

## 4. V18 電池 (K3623 V20 の独立再現)

def4d8 = mex{A子 def4d7claim K3619, B子 def4d6claim K3621,
C子 1^def5d8claim 本抽出} が s=12..30 (28,434) で engine H(s-4,X,s-12)・
K3613 def4d8claim 正典 (git-blob e08109d0) 両方と 0 不一致。
→ DEF4-D8 縦還元は完全 claim-only (7本目の完全 chain) の別レーン
独立再現。

11x11 空盤 UNKNOWN・verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS adjudication は chain owner 専権・check.py/build.py 未実行
(scheduled task, PC 到達不可)。CLAIM (empirical law) であり全称定理
ではない。envelope s<=34 (電池は s<=30)。
