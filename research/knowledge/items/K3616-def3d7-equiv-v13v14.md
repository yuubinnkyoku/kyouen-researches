---
id: K3616
title: "DEF3-D7 法則 (K3615) 二重抽出等価検証 + V13/V14 電池: 本レーンが DEF3-D7 (H(s-3,X,s-10), s>=10) を独立に抽出・検証 (census 7,241 + OOS 21,291 + far-OOS 37,644 = 66,176 族 engine bad=0、TAMPER 28/28、Py xcheck 三重) し、V13 (DEF3-D8 A子 closure)・V14 (DEF3-D9 完全 claim-only 化) まで完了した時点で並走レーンの K3615 出版を検出、K3607/K3610 前例に従い等価検証に pivot。三方向比較 (本抽出 vs K3615 正典 sha256 86988605 byte-exact bridge vs pinned engine) を全 in-domain s=10..34 (66,176 族) で実施し disagree=0 badMine=0 badCanon=0 (テキスト diff はあるが機能同一・両方 engine 一致)。V13: def3d8 = mex{A def3d7claim NEW, B engine DEF3-D6, C 1^def4d8claim K3613} が s=11..30 (28,490) で engine・K3608 正典と 0 不一致 → K3613 V11 の A子 closure・DEF3-D8 残 engine 依存は B子 (DEF3-D6) のみ。V14: def3d9 = mex{A def3d8claim K3608, B def3d7claim NEW, C 1^def4d9claim K3614} が s=12..30 (28,434) で engine・K3606 正典と 0 不一致 → DEF3-D9 縦還元 3 子すべて claim-only (4 本目の完全 chain)"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "DEF3-D7 TWO-LANE EQUIV + V13/V14 (2026-12-28 0645z fast lane): K3615 (並走レーン 06:28:09Z 出版) と本レーンの DEF3-D7 抽出の機能等価を機械検証。本レーン抽出: ones→0・m1 は r=0→1・r=1→0・r=2→1・m=3→1 (定数)・他 par(s)、p2 は j=2→1・r∈{0,1,2}→1・他 par(s)、p3 は r=0→0・r=2→1・他 par(s)、mu5/mu4 は r=0→1・r=1→0・r=2→1・r>=3→par(s)、mu3 (n1/R 統合) は r=2→1・他 par(s) (DEF3-D8 の mu3R R=[4] 例外なし)、mu2 は r=0 が j=1 で mn=3→par(s)・mn>=4→0・j>=2 で R∈{[3,3],[4]}→2 他 1・r∈{1,2}→1・r>=3→par(s)。K3615 正典との差分は表現のみ (m1 の m=2→par(s) を明示分岐にするか else 経路に含めるか、mu4/mu5 統合、j=1 の「s 偶」vs「par(s)」表現) で全定義域 s=10..34 (66,176 族: 7,241+21,291 一括 + 37,644 を 27 chunk fresh node) で disagree=0 badMine=0 badCanon=0。本レーン独立検証: TAMPER 28/28 (K3615 は 41/41・異なる突然変異集合で両方全棄却)、独立 Python xcheck 7,241 badClaim=0 badEngineVsJS=0 (三重)。V13 電池 (K3615 未検証の新結果): def3d8 = mex{A子 def3d7claim (family s-1, トークン手), B子 engine H(s-4,X∖1,s-10) (DEF3-D6 点, family s-1), C子 1^def4d8claim (K3613)} が s=11..30 (28,490, 4 chunk, s=11 は z=0 で C子なし) で engine H(s-3,X,s-11)・K3608 def3d8claim 正典両方と 0 不一致 → K3613 V11 の A子 closure、DEF3-D8 縦還元の残 engine 依存は B子 (DEF3-D6) のみ (等価検証により A子に K3615 正典を使っても同一)。V14 電池 (主成果): def3d9 = mex{A子 def3d8claim (K3608), B子 def3d7claim (family s-1, 1除去手), C子 1^def4d9claim (K3614)} が s=12..30 (28,434, 4 chunk, C子は s>=13 発火) で engine H(s-3,X,s-12)・K3606 def3d9claim 正典両方と 0 不一致 → DEF3-D9 縦還元の 3 子すべて claim-only (K3609 V8-FULL DEF2-D9・K3611 V9-FULL DEF2-D8・K3615 V11-FULL DEF2-D7 に続く 4 本目の完全 chain、K3606+K3608+K3614+DEF3-D7 の 4 独立法則が単一 mex で整合、子計算に engine 依存ゼロ)。構造観察 (定理ではない): DEF2-D7 (K3609) ↔ DEF3-D7 はクラス・r 層の完全同一骨格で値関数だけ parp→par 反転、mu2 r=0 の例外値も値関数追従 (tight 集合 {[3,3],[4]} は s 偶なので DEF2 で 0・DEF3 で 2)。STATUS: 全称定理ではなく機械検証済み予想 (等価検証 envelope s<=34, V13/V14 envelope s<=30)。NEXT: DEF3-D6 (H(s-3,X,s-9), s>=9) 法則化 → V13 B子 closure、DEF4-D7 (H(s-4,X,s-11), s>=11) 法則化 → DEF4-D8 の A子、far-OOS s=35..37。"
---

# DEF3-D7 二重抽出等価検証 + V13/V14 電池 (DEF3-D9 完全 claim-only 化)

本レーンの DEF3-D7 独立抽出・検証・電池完了後に並走レーンの K3615
(9d00a6d6) を検出し、K3607/K3610 前例に従い等価検証として出版
(0645z fast lane)。
kit: `research/experiments/def3d7-two-lane-equiv-0645z-20261228/`。

## 1. 三方向等価 (66,176 族 disagree=0)

本抽出 vs K3615 正典 (sha256 86988605 byte-exact bridge) vs pinned
engine を全 in-domain s=10..34 で比較。テキスト diff はあるが
機能同一、両方 engine 一致。K3615 の信頼性が独立経路からの収束で
強化 (K3609/K3610 に続く 3 例目)。

## 2. 本レーンの独立検証

census 7,241 + OOS 21,291 + far-OOS 37,644 (27/27 chunk) = 66,176
bad=0、TAMPER 28/28、Py xcheck 7,241 三重。

## 3. V13 電池: DEF3-D8 縦還元 A子 closure

def3d8 = mex{A子 def3d7claim (NEW), B子 engine (DEF3-D6),
C子 1^def4d8claim (K3613)} が s=11..30 (28,490) で engine・K3608
正典の両方と 0 不一致 → K3613 V11 の A子 closure。
DEF3-D8 縦還元の残 engine 依存は B子 (DEF3-D6) のみ。

## 4. V14 電池: DEF3-D9 完全 claim-only chain (主成果)

def3d9 = mex{A子 def3d8claim (K3608), B子 def3d7claim (NEW),
C子 1^def4d9claim (K3614)} が s=12..30 (28,434) で engine・K3606
正典の両方と 0 不一致 → **DEF3-D9 縦還元の 3 子すべて claim-only**
(4 本目の完全 chain)。4 つの独立法則が単一 mex で整合。

11x11 空盤 UNKNOWN・verdicts 不消費・全 row adoption-pending
scratch・WIN/LOSS adjudication は chain owner 専権・check.py/build.py
未実行 (scheduled task, PC 到達不可)。
