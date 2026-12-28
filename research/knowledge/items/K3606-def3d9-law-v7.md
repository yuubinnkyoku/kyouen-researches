---
id: K3606
title: "DEF3-D9 法則 (deficit-3 D9 点 H(s-3,X,s-12), s=sum(X)>=12, kappa=1) の完全クラス法則: デフォルト値 1 (DEF2-D9 と同じ「デフォルト 1」構造)、例外値は par(s)=2 if s 偶 else 0 (deficit 偶奇交替 DEF1=par, DEF2=parp, DEF3=par の DEF3 側。DEF2-D9 の parp と 0↔2 反転)。ones→1、m1 は m=2→1・m=3→0・m∈{4..8}→1・m>=9 は r∈{1,3}→0、p2 は j=2→0・j∈{3,4}→1・j>=5 は r∈{1,2,3}→0、p3 は r=3→0、mu5 は r∈{1,3}→0、mu4 は r∈{0,1} で (R空)?0:par・r=3→0、mu3n1 r=0 は (4∈R∧s偶)?2:0、mu3R r=0 は tight {[5],[4,4]} (sum(R)=3|R|+2)→par、mu2 は r>=4→1 一様 (例外なし)・r∈{2,3}→par・r=0 は j=1 で mn=3→1/sig0 は mn=4→2・mn>=5→0/sig1→0・j>=2→1・r=1 は sig0: j=1→1・j>=2 は R∈{[3,3],[4]}→1 他 0/sig1: j=1→1・j>=2→2。V7 電池で DEF3-D10 縦還元の A子が claim-only 化 (def3d10 = mex{def3d9claim A子 NEW, engine B子 DEF3-D8, 1^engine C子 DEF4-D10}, s=13..30 28,357 族で engine・def3d10claim (K3605) 両方と 0 不一致)、V8 電池で DEF2-D9 縦還元の C子が claim-only 化 (def2d9 = mex{def2d8claim A子 (K3601), engine B子 DEF2-D7, 1^def3d9claim C子 NEW}, s=11..30 28,490 族で engine・def2d9claim (K3602) 両方と 0 不一致)"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "DEF3-D9 LAW + V7/V8 (2026-12-28 0415z fast lane): deficit-3 D9 点 H(s-3,X,s-12) (s>=12, kappa=1) に完全クラス法則が存在する。分類は K3593..K3605 と同一 (r=#1s, Y=X∖1s, mu=min(Y), R=Y∖{2}, j=#2s, mn=min(R), sig=sum(R)偶奇)。デフォルト値は 1 (DEF2-D9 と同じ構造。D10 レベル DEF2-D10/DEF3-D10 のデフォルト par/parp と対照的)、例外値は par(s)=2*(1-(s%2))。法則: (a) ones→1。(b) m1: m=2→1, m=3→0, m∈{4..8}→1, m>=9 は r∈{1,3}→0 他 1。(c) p2: j=2→0, j∈{3,4}→1, j>=5 は r∈{1,2,3}→0 他 1。(d) p3: r=3→0 他 1。(e) mu5: r∈{1,3}→0 他 1。(f) mu4: r∈{0,1} は (Y 全部 4)?0:par(s), r=3→0, r∈{2,4}→1。(g) mu3n1: r=0 は (4∈R ∧ s偶)?2:0, r=3→0, 他 1。(h) mu3R: r=0 は R∈{[5],[4,4]} (sum(R)=3|R|+2 tight)→par(s) 他 1, r=3→0, 他 1。(i) mu2: r>=4→1 (例外なし一様, DEF2-D9 と同じ), r∈{2,3}→par(s), r=0 は j=1 で mn=3→1/sig0 は mn=4→2・mn>=5→0/sig1→0, j>=2→1, r=1 は sig0: j=1→1・j>=2 は R∈{[3,3],[4]}→1 他 0, sig1: j=1→1・j>=2→2。VERIFICATION: census s=12..24 (7,143) + OOS s=25..30 (21,291) + far-OOS s=31..34 (37,644, 1500族/chunk・chunk毎 fresh node) = 66,078 族 engine bad=0; TAMPER 24/24 検出; 独立 Python xcheck (生再帰・独立ポート) s=12..24: 7,143 bad=0 (JS engine census dump とも badEngine=0 三重検証)。V7 電池: def3d10 = mex{A子 def3d9claim NEW, B子 engine H(s-4,X∖1,s-12) (DEF3-D8, 未法則化), C子 1^engine H(s-4,X,s-14) (DEF4-D10, 未法則化)} が s=13..30 (28,357, 4 chunk) で engine H(s-3,X,s-13)・def3d10claim (K3605) 両方と 0 不一致 → DEF3-D10 縦還元 A子 claim-only、def3d9claim と def3d10claim の 2 独立法則が単一 mex で整合、残 engine 依存 B/C のみ (s=13 は z=0 で C子なし、K3604/K3605 と同じ教訓)。V8 電池: def2d9 = mex{A子 def2d8claim (K3601), B子 engine H(s-3,X∖1,s-10) (DEF2-D7, 未法則化), C子 1^def3d9claim NEW} が s=11..30 (28,490, 4 chunk, s=11 edge は z=0 で C子なし) で engine・def2d9claim (K3602) 両方と 0 不一致 → DEF2-D9 縦還元は A/C 子 claim-only、残 engine 依存 B のみ。構造観察 (定理ではない): DEF2-D9 と例外値 parp→par 反転、mu3R tight {[5],[4,4]} と mu2 r=1 例外 {[3,3],[4]} は共有、mu2 r=0 は sig 反転対応・mu2 r>=1 は 0↔2 スワップ対応 (単一対称性では書けない)、mu3n1 の [4,4] 除外は DEF3-D9 の定義域で出現不可能 (s=11)、mu4 r∈{0,1} は R 空→0 の例外を追加。STATUS: 全称定理ではなく機械検証済み予想 (DEF3-D9 法則 envelope s<=34, V7/V8 電池 envelope s<=30)。NEXT: DEF3-D8 (H(s-3,X,s-11)) 法則化 → V7 B子 closure、DEF4-D10 (H(s-4,X,s-14)) 法則化 → V7 C子 closure、DEF2-D7 (H(s-2,X,s-9)) 法則化 → V8 B子 closure、DEF3-D10/DEF3-D9 far-OOS s=35..37。"
---

# DEF3-D9 法則 + V7/V8 電池 (DEF3-D10 A子・DEF2-D9 C子 claim 化)

K3605 NEXT「DEF3-D9 の法則化 → DEF3-D10 自身の縦還元」をクローズした
(0415z fast lane, K3602/K3605 と同一セッションの継続)。
kit: `research/experiments/def3d9-law-v7-0500z-20261228/`。

## 1. DEF3-D9 法則 (claims_def3d9.js)

deficit-3 D9 点 H(s-3, X, s-12)、s>=12、kappa=1 の完全クラス法則。
デフォルト値は 1 (DEF2-D9 と同じ「デフォルト 1」構造)、例外値は
par(s)=2 if s 偶 else 0。mu3R tight {[5],[4,4]} (sum(R)=3|R|+2) は
DEF2-D9 と共有 (D10 レベルの tight とは別系列)、mu2 r>=4 は例外なしの
一様 1 (DEF2-D9 と同じ)。詳細な分岐表は kit の report_def3d9_v7.md
と claims_def3d9.js を参照。

## 2. 検証

- census s=12..24: 7,143 bad=0
- OOS s=25..30: 21,291 bad=0
- far-OOS s=31..34: 37,644 bad=0 (1500族/chunk・chunk毎 fresh node)
- 計 66,078 族 engine bad=0 → envelope s<=34
- TAMPER 24/24 検出
- 独立 Python xcheck (生再帰・独立ポート) s=12..24: 7,143 bad=0
  (JS engine census dump とも値一致、三重検証)

## 3. V7 電池: DEF3-D10 縦還元の A 子 claim 化

def3d10 = mex{A子 def3d9claim (NEW), B子 engine (DEF3-D8, 未法則化),
C子 1^engine (DEF4-D10, 未法則化)} が s=13..30 (28,357, 4 chunk) で
engine H(s-3,X,s-13) とも K3605 def3d10claim とも 0 不一致。
→ DEF3-D10 縦還元の A子が claim-only。def3d9claim と def3d10claim
という 2 つの独立法則が単一 mex で整合。s=13 は z=0 で C子なし。

## 4. V8 電池: DEF2-D9 縦還元の C 子 claim 化

def2d9 = mex{A子 def2d8claim (K3601), B子 engine (DEF2-D7, 未法則化),
C子 1^def3d9claim (NEW)} が s=11..30 (28,490, 4 chunk, s=11 edge は
z=0 で C子なし) で engine H(s-2,X,s-11) とも K3602 def2d9claim とも
0 不一致。→ DEF2-D9 縦還元は A/C 子 claim-only、残 engine 依存は
B (DEF2-D7) のみ。

## 5. DEF2-D9 との構造対応 (観察)

例外値 parp→par 反転。mu3R tight {[5],[4,4]}・mu2 r=1 例外
{[3,3],[4]} は共有。mu2 r=0 は sig 反転対応、mu2 r>=1 は 0↔2 値
スワップ対応で、単一の対称性では書けない (観察として記録)。
mu3n1 の [4,4] 除外は DEF3-D9 定義域で出現不可能 (s=11)。
mu4 r∈{0,1} は R 空→0 の例外を追加。

11x11 空盤 UNKNOWN・verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS adjudication は chain owner 専権・check.py/build.py 未実行
(scheduled task, PC 到達不可)。
