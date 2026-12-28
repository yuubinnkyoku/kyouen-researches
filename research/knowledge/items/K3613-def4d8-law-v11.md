---
id: K3613
title: "DEF4-D8 法則 (deficit-4 D8 点 H(s-4,X,s-12), s=sum(X)>=12) の完全クラス法則: デフォルト r∈{0,2}→0・r∈{1,3}→1・r>=4→parp(s) (DEF2-D8 (K3601) と同一骨格・同一値関数。deficit 偶奇交替 DEF2=parp, DEF3=par (K3608) の延長で偶数 deficit DEF4=parp が D8 レベルで成立)。ones は純デフォルト、m1 は m=2→1・他デフォルト層、p2 は r=3→1、p3 は r=2→0・r=3→1、mu5/mu4/mu3n1/mu3R は r<=3 の 0/1 例外層、mu2 は r=0 j=1 mn=3→parp/mn>=4→1・j>=2 sum(R)=2|R|+3→2 他 0・r=1 j=1→0・r=3→1。V11 電池で DEF3-D8 (K3608) 縦還元の C子が claim-only 化 (def3d8 = mex{A子 engine DEF3-D7, B子 engine DEF3-D6, C子 1^def4d8claim NEW}, s=12..30 28,434 族で engine・K3608 正典両方と 0 不一致) → 残 engine 依存は A子 (DEF3-D7)・B子 (DEF3-D6) のみ"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "DEF4-D8 LAW + V11 (2026-12-28 0620z fast lane): deficit-4 D8 点 H(s-4,X,s-12) (s>=12) に完全クラス法則が存在する。DEFκ-D 点の定義 (実装 SSOT): DEFκ-D = H(s-κ, X, s-(D+κ))。分類は K3593..K3612 と同一 (r=#1s, Y=X∖1s, mu=min(Y), R=Y∖{2}, j=#2s, mn=min(R), sig=sum(R)偶奇)。値関数 parp(s)=2*(s%2)。デフォルト: r∈{0,2}→0, r∈{1,3}→1, r>=4→parp(s)。法則: (a) ones→parp(s) (純デフォルト)。(b) m1: r∈{0,2}→0, r∈{1,3}→1, m=2→1, 他 parp(s)。(c) p2: r=3→1 他 parp(s)。(d) p3: r=2→0, r=3→1, 他 parp(s)。(e) mu5: r∈{0,2}→0, r∈{1,3}→1, 他 parp(s)。(f) mu4: r∈{1,3}→1, r=2→0, 他 (r=0, r>=4) parp(s)。(g) mu3n1: r=0→1, r=2→0, r=3→1, 他 (r=1, r>=4) parp(s)。(h) mu3R (n3>=2): r=0 は非3部品=[4]→1 (定義域 s>=12 では X=[4,3^n3] から n3>=3 が自動成立)・他 parp(s), r=2→0, r=3→1, 他 parp(s)。(i) mu2: r=0 は j=1 で mn=3→parp(s)・mn>=4→1, j>=2 は sum(R)=2|R|+3→2・他 0, r=1 は j=1→0・j>=2→parp(s), r=2→parp(s), r=3→1, r>=4→parp(s)。VERIFICATION: census s=12..24 (7,143) + OOS s=25..30 (21,291) + far-OOS s=31..34 (37,644, 27/27 chunk, 1500族/chunk・chunk毎 fresh node) = 66,078 族 engine bad=0; TAMPER 28/28 検出; 独立 Python xcheck (生再帰・独立ポート) s=12..24: 7,143 badClaim=0 badEngineVsJS=0 (JS census dump とも一致、三重検証)。V11 電池: def3d8 = mex{A子 engine H(s-4,X',s-11) (DEF3-D7 点, family s-1), B子 engine H(s-4,X∖1,s-10) (DEF3-D6 点, family s-1), C子 1^def4d8claim NEW (DEF4-D8 点, family s)} が s=12..30 (28,434, 4 chunk) で engine H(s-3,X,s-11)・K3608 def3d8claim 正典両方と 0 不一致 → K3608 V9 電池の C子 closure、DEF3-D8 縦還元の残 engine 依存は A子 (DEF3-D7)・B子 (DEF3-D6) のみ。C子発火条件は親の z=s-11>=1 すなわち s>=12 (s=13 ゲートでは s=12 で 22 bad、z>=1 ゲートが正しい)。構造観察 (定理ではない): デフォルト層は DEF2-D8 (K3601) と同一骨格かつ同一値関数 parp、偶数 deficit (DEF2, DEF4)=parp・奇数 deficit (DEF3)=par の交替が D8 レベルで 3 点目。mu2 r=0 j>=2 tight 集合 {[5],[4,3],[3,3,3]} (sum(R)=2|R|+3) は K3601/K3605 と同一集合。mu3R r=0 の非3部品=[4] は K3601/K3608 の R=[4] 例外と同型。STATUS: 全称定理ではなく機械検証済み予想 (DEF4-D8 法則 envelope s<=34, V11 電池 envelope s<=30)。NEXT: DEF3-D7 (H(s-3,X,s-10), s>=10) 法則化 → V11 A子 closure かつ V12 (K3614) B子 closure、DEF4-D7 (H(s-4,X,s-11)) 法則化 → 本法則の A子、DEF4-D10 再攻撃 (D8/D9 の構造知識を持参)。"
---

# DEF4-D8 法則 + V11 電池 (DEF3-D8 縦還元 C子 closure)

DEF4 系列 3 点目 (D10 非圧縮 pivot の後、D8/D9 から着手)。
出版直前の最新 main (K3612 e59ee1e5 06:16Z) で DEF4-D8 が未着手
であることを確認 (0620z fast lane)。
kit: `research/experiments/def4d8-law-v11-0620z-20261228/`。

## 1. DEF4-D8 法則 (claims_def4d8.js)

deficit-4 D8 点 H(s-4, X, s-12)、s>=12 の完全クラス法則。
値関数 parp(s)。デフォルト層「r∈{0,2}→0, r∈{1,3}→1, r>=4→parp」は
DEF2-D8 (K3601) と同一骨格・同一値関数 (偶数 deficit=parp の交替が
D8 で 3 点目)。mu2 r=0 j>=2 の tight 集合 {[5],[4,3],[3,3,3]}
(sum(R)=2|R|+3) は K3601/K3605 と同一。詳細は kit の
report_def4d8_v11.md。

## 2. 検証

- census s=12..24: 7,143 bad=0 / OOS s=25..30: 21,291 bad=0 /
  far-OOS s=31..34: 37,644 bad=0 (27 chunk) → envelope s<=34
- TAMPER 28/28 検出・独立 Python xcheck 7,143 badClaim=0
  badEngineVsJS=0 (三重検証)

## 3. V11 電池: DEF3-D8 縦還元 C子 closure (主成果)

def3d8 = mex{A子 engine (DEF3-D7), B子 engine (DEF3-D6),
C子 1^def4d8claim (NEW)} が s=12..30 (28,434) で engine・K3608
正典の両方と 0 不一致 → K3608 V9 電池の C子 closure。
DEF3-D8 縦還元の残 engine 依存は A子 (DEF3-D7)・B子 (DEF3-D6)
のみ。C子発火条件は z=s-11>=1 (s>=12)。

11x11 空盤 UNKNOWN・verdicts 不消費・全 row adoption-pending
scratch・WIN/LOSS adjudication は chain owner 専権・check.py/build.py
未実行 (scheduled task, PC 到達不可)。
