---
id: K3614
title: "DEF4-D9 法則 (deficit-4 D9 点 H(s-4,X,s-13), s=sum(X)>=13) の完全クラス法則: デフォルト 1 (DEF2-D9 (K3602)・DEF3-D9 (K3606) と同じデフォルト 1 構造)、例外値 parp(s)=2*(s%2) (偶数 deficit 側。DEF3-D9 の例外値 par(s) と 0<->2 反転)。ones→1、m1 は r∈{1,3} または m=3→0、p2 は r=2 または j=2→0・r∈{1,3}→parp、p3 は r=3→0、mu5 は r∈{1,3}→0、mu4 は r∈{0,1}→parp・r=3→0、mu3n1 は r=0 が 4∈R→parp 他 0・r=3→0、mu3R は r=0 が R∈{[5],[4,4]}→parp 他 1 (K3606 と同一 tight 集合、値関数 par→parp 反転)、mu2 は r=0 が j=1 mn=3→1/mn=4→parp/mn>=5→0・j>=2→1、r=1 が j=1→1/j>=2 sig=1→0/sig=0 は R∈{[4],[3,3]}→1 他 parp (K3606 と同一 tight 集合)、r∈{2,3}→parp、r>=4→1。V12 電池で DEF3-D9 (K3606) 縦還元の C子が claim-only 化 (def3d9 = mex{A子 def3d8claim (K3608), B子 engine DEF3-D7, C子 1^def4d9claim NEW}, s=12..30 28,434 族で engine・K3606 正典両方と 0 不一致) → 残 engine 依存は B子 (DEF3-D7) のみ"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "DEF4-D9 LAW + V12 (2026-12-28 0620z fast lane): deficit-4 D9 点 H(s-4,X,s-13) (s>=13) に完全クラス法則が存在する。DEFκ-D 点の定義 (実装 SSOT): DEFκ-D = H(s-κ, X, s-(D+κ))。分類は K3593..K3613 と同一 (r=#1s, Y=X∖1s, mu=min(Y), R=Y∖{2}, j=#2s, mn=min(R), sig=sum(R)偶奇)。デフォルト 1、例外値 parp(s)=2*(s%2)。法則: (a) ones→1。(b) m1: r∈{1,3} または m=3→0, 他 1。(c) p2: r=2 または j=2→0, r∈{1,3}→parp(s), 他 1。(d) p3: r=3→0 他 1。(e) mu5: r∈{1,3}→0 他 1。(f) mu4: r∈{0,1}→parp(s), r=3→0, 他 (r=2, r>=4) 1。(g) mu3n1: r=0 は 4∈R→parp(s)・他 0, r=3→0, 他 (r∈{1,2}, r>=4) 1。(h) mu3R (n3>=2): r=0 は R∈{[5],[4,4]}→parp(s)・他 1 (tight 集合は DEF3-D9 (K3606) と同一、値関数は par→parp 反転), r=3→0, 他 1。(i) mu2: r=0 は j=1 で mn=3→1・mn=4→parp(s)・mn>=5→0, j>=2→1, r=1 は j=1→1・j>=2 は sig=1→0・sig=0 は R∈{[4],[3,3]}→1・他 parp(s) (tight 集合は K3606 と同一), r∈{2,3}→parp(s), r>=4→1。VERIFICATION: census s=13..24 (7,066) + OOS s=25..30 (21,291) + far-OOS s=31..34 (37,644, 27/27 chunk, 1500族/chunk・chunk毎 fresh node) = 66,001 族 engine bad=0; TAMPER 30/30 検出; 独立 Python xcheck (生再帰・独立ポート) s=13..24: 7,066 badClaim=0 badEngineVsJS=0 (三重検証)。V12 電池: def3d9 = mex{A子 def3d8claim (K3608 正典, DEF3-D8 点, family s-1), B子 engine H(s-4,X∖1,s-11) (DEF3-D7 点, family s-1), C子 1^def4d9claim NEW (DEF4-D9 点, family s)} が s=12..30 (28,434, 4 chunk) で engine H(s-3,X,s-12)・K3606 def3d9claim 正典両方と 0 不一致 → K3606 V7 電池の C子 closure、DEF3-D9 縦還元の残 engine 依存は B子 (DEF3-D7) のみ (A子 K3608・C子本 item)。C子は s>=13 で発火 (s=12 は z=s-12=0 で C手なし)。構造観察 (定理ではない): D9 レベルでは DEF2-D9/DEF3-D9 型「デフォルト 1」構造に戻り、DEF4-D8 の r<=3 0/1 例外層骨格とは形が変わる。tight 集合の保存: mu3R {[5],[4,4]} (sum(R)=3|R|+2) と mu2 r=1 {[4],[3,3]} が DEF3-D9↔DEF4-D9 で同一集合のまま保存 (値関数だけ反転)。DEF4-D10 の mu2 r∈{0,1,2} R 依存非圧縮性は D8/D9 には現れず D10 固有。STATUS: 全称定理ではなく機械検証済み予想 (DEF4-D9 法則 envelope s<=34, V12 電池 envelope s<=30)。NEXT: DEF3-D7 (H(s-3,X,s-10), s>=10) 法則化 → V12 B子 closure かつ V11 (K3613) A子 closure、DEF4-D7 (H(s-4,X,s-11)) 法則化 → DEF4-D8 の A子、DEF4-D10 再攻撃。"
---

# DEF4-D9 法則 + V12 電池 (DEF3-D9 縦還元 C子 closure)

DEF4 系列 4 点目 (DEF4-D8 (K3613) の姉妹 kit)。出版直前の最新
main (K3612 e59ee1e5 06:16Z) で DEF4-D9 が未着手であることを確認
(0620z fast lane)。
kit: `research/experiments/def4d9-law-v12-0620z-20261228/`。

## 1. DEF4-D9 法則 (claims_def4d9.js)

deficit-4 D9 点 H(s-4, X, s-13)、s>=13 の完全クラス法則。
デフォルト 1 + 例外値 parp(s)。D9 レベルでは DEF2-D9/DEF3-D9 型
「デフォルト 1」構造に戻る。tight 集合 {[5],[4,4]} (mu3R) と
{[4],[3,3]} (mu2 r=1) が K3606 と同一集合で保存 (値関数だけ
par→parp 反転)。詳細は kit の report_def4d9_v12.md。

## 2. 検証

- census s=13..24: 7,066 bad=0 / OOS s=25..30: 21,291 bad=0 /
  far-OOS s=31..34: 37,644 bad=0 (27 chunk) → envelope s<=34
- TAMPER 30/30 検出・独立 Python xcheck 7,066 badClaim=0
  badEngineVsJS=0 (三重検証)

## 3. V12 電池: DEF3-D9 縦還元 C子 closure (主成果)

def3d9 = mex{A子 def3d8claim (K3608), B子 engine (DEF3-D7),
C子 1^def4d9claim (NEW)} が s=12..30 (28,434) で engine・K3606
正典の両方と 0 不一致 → K3606 V7 電池の C子 closure。
DEF3-D9 縦還元の残 engine 依存は B子 (DEF3-D7) のみ。
C子は s>=13 で発火 (s=12 は z=0 で C手なし)。

11x11 空盤 UNKNOWN・verdicts 不消費・全 row adoption-pending
scratch・WIN/LOSS adjudication は chain owner 専権・check.py/build.py
未実行 (scheduled task, PC 到達不可)。
