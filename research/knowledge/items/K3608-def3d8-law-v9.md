---
id: K3608
title: "DEF3-D8 法則 (deficit-3 D8 点 H(s-3,X,s-11), s=sum(X)>=11, kappa=1) の完全クラス法則: デフォルト r∈{0,2}→0・r∈{1,3}→1・r>=4→par(s) (DEF2-D8 (K3601) と同一骨格、値関数だけ parp→par 反転。deficit 偶奇交替 DEF2=parp, DEF3=par の D8 レベル成立)。ones・mu5 は純デフォルト、m1 は m=2→1・m>=3 はデフォルト (統一則)、p2 は j∈{2,3}→par・j>=4 は r∈{1,2}→par・r=0→0・r=3→1、p3 は r∈{2,3}→デフォルト・他 par、mu4 は r=0→par、mu3n1 は r=0→1 (全143族)・r=1→par、mu3R は r=0 が R=[4]→1 (n3>=3 の4族 s=13,16,19,22、DEF2-D8 mu3 と同型)・他 par・r=1→par、mu2 は r=0 が j=1 で mn=3→par・mn>=4→1・j>=2→0・r=1 が j=1→0・j>=2 は R=[3]→0 他 par・r=2→par・r=3→1。V9 電池で DEF3-D10 縦還元の B子が claim-only 化 (def3d10 = mex{def3d9claim A子 (K3606), def3d8claim B子 NEW, 1^engine C子 DEF4-D10}, s=13..30 28,357 族で engine・def3d10claim (K3605) 両方と 0 不一致) → 残 engine 依存は C子 (DEF4-D10) のみ"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "DEF3-D8 LAW + V9 (2026-12-28 0517z fast lane): deficit-3 D8 点 H(s-3,X,s-11) (s>=11, kappa=1) に完全クラス法則が存在する。分類は K3593..K3606 と同一 (r=#1s, Y=X∖1s, mu=min(Y), R=Y∖{2}, j=#2s, mn=min(R), sig=sum(R)偶奇)。デフォルト: r∈{0,2}→0, r∈{1,3}→1, r>=4→par(s)=2*(1-(s%2))。r<4 デフォルトは r mod 2。これは DEF2-D8 (K3601) の「r<4 デフォルト + r>=4→parp」と同一骨格で値関数だけ反転 (deficit 偶奇交替 DEF2=parp, DEF3=par が D8 レベルでも成立)。法則: (a) ones→デフォルト (in-domain r>=11 で常に par(s))。(b) m1: m=2→1, m>=3→デフォルト (m∈{3..7} は in-domain r>=4 で純 par(s), m∈{8,9} の r∈{0..3} も m>=10 と同じ 0/1/0/1 に一致し統一則で全 in-domain セルを被覆)。(c) p2 (Y 全部 2, j 個): j∈{2,3}→par(s), j>=4 は r∈{1,2}→par(s)・r=0→0・r=3→1・r>=4→par(s)。(d) p3 (Y 全部 3): r∈{2,3}→デフォルト (0/1), 他 par(s)。(e) mu5 (min(Y)>=5): 純デフォルト。(f) mu4 (min=4): r=0→par(s), 他デフォルト。(g) mu3n1 (min=3, 3が1個): r=0→1 (全143族), r=1→par(s), r∈{2,3}→デフォルト, r>=4→par(s)。(h) mu3R (min=3, 3が>=2個): r=0 は R=[4]→1 (n3>=3 の4族 s=13,16,19,22, DEF2-D8 mu3 の R=[4]→1 と同型)・他 par(s), r=1→par(s), r∈{2,3}→デフォルト, r>=4→par(s)。(i) mu2 (min=2, 3以上混在): r=0 は j=1 で mn=3→par(s)・mn>=4→1・j>=2→0, r=1 は j=1→0・j>=2 は R=[3]→0 (X=[3,2^j,1], j>=4 の7族, sig=1 で par=2 のところ 0)・他 par(s), r=2→par(s), r=3→1, r>=4→par(s)。VERIFICATION: census s=11..24 (7,199) + OOS s=25..30 (21,291) + far-OOS s=31..34 (37,644, 27/27 chunk, 1500族/chunk・chunk毎 fresh node) = 66,078 族 engine bad=0; TAMPER 24/24 検出 (mu3R の R は非3部品であることに注意、非2部品で見ると TAMPER 18 が不検出になる分類バグあり修正済み); 独立 Python xcheck (生再帰・独立ポート) s=11..24: 7,199 bad=0 (JS engine census dump とも badEngine=0 三重検証)。V9 電池: def3d10 = mex{A子 def3d9claim (K3606), B子 def3d8claim NEW (点 H(s-4,X∖1,s-12)), C子 1^engine H(s-4,X,s-14) (DEF4-D10, 未法則化)} が s=13..30 (28,357, 6 chunk) で engine H(s-3,X,s-13)・def3d10claim (K3605) 両方と 0 不一致 → V7 (K3606) の B子 closure、DEF3-D10 縦還元の残 engine 依存は C子 (DEF4-D10) のみ、A子 (V7) と B子 (V9) の claim 互換性が独立に確認。構造観察 (定理ではない): DEF2-D8 と DEF3-D8 は「r<4 デフォルト 0/1/0/1 + r>=4→値関数」の同一骨格で値関数だけ parp→par 反転。クラス例外も高く保存 (mu3n1 r=0→1, mu3R r=0 R=[4]→1, mu2 r=0 j=1 mn>=4→1, mu2 r=3→1 は両者で同型)。差分は p2/p3/mu2 r∈{0,1,2} の par(s) 系例外の細部と mu2 r=1 の tight 集合 (DEF2-D8: R∈{[3,3],[4]}→1, DEF3-D8: R=[3]→0)。STATUS: 全称定理ではなく機械検証済み予想 (DEF3-D8 法則 envelope s<=34, V9 電池 envelope s<=30)。NEXT: DEF4-D10 (H(s-4,X,s-14)) 法則化 → V7/V9 C子 closure・deficit-4 初の法則 (値関数 DEF4=parp 予想の検証点)、DEF2-D7 (H(s-2,X,s-9)) 法則化 → V8 B子 closure、mu2 r=1 tight 集合の deficit 系統比較。"
---

# DEF3-D8 法則 + V9 電池 (DEF3-D10 縦還元 B子の claim 化)

K3606 NEXT「DEF3-D8 の法則化 → V7 の B子 closure」をクローズした
(0517z fast lane, K3606 と同一セッションの継続)。
kit: `research/experiments/def3d8-law-v9-0517z-20261228/`。

## 1. DEF3-D8 法則 (claims_def3d8.js)

deficit-3 D8 点 H(s-3, X, s-11)、s>=11、kappa=1 の完全クラス法則。
デフォルト: r∈{0,2}→0, r∈{1,3}→1, r>=4→par(s)。DEF2-D8 (K3601) と
同一骨格で値関数だけ parp→par 反転。ones・mu5 は純デフォルト。
m1 は m=2→1・m>=3→デフォルトの統一則。mu3R r=0 の例外は R=[4]→1
(DEF2-D8 mu3 と同型)。mu2 r=1 の例外は R=[3]→0。詳細な分岐表は
kit の report_def3d8_v9.md と claims_def3d8.js を参照。

## 2. 検証

- census s=11..24: 7,199 bad=0
- OOS s=25..30: 21,291 bad=0
- far-OOS s=31..34: 37,644 bad=0 (27/27 chunk・1500族/chunk)
- 計 66,078 族 engine bad=0 → envelope s<=34
- TAMPER 24/24 検出
- 独立 Python xcheck (生再帰・独立ポート) s=11..24: 7,199 bad=0
  (JS engine census dump とも値一致、三重検証)

## 3. V9 電池: DEF3-D10 縦還元の B 子 claim 化

def3d10 = mex{A子 def3d9claim (K3606), B子 def3d8claim (NEW),
C子 1^engine (DEF4-D10, 未法則化)} が s=13..30 (28,357, 6 chunk) で
engine H(s-3,X,s-13) とも K3605 def3d10claim とも 0 不一致。
→ V7 (K3606) の B子 closure。DEF3-D10 縦還元の残 engine 依存は
C子 (DEF4-D10) のみ。

## 4. DEF2-D8 との構造比較 (観察)

同一骨格 + 値関数反転 (parp→par)。クラス例外の保存: mu3n1 r=0→1、
mu3R r=0 R=[4]→1、mu2 r=0 j=1 mn>=4→1、mu2 r=3→1。差分: p2/p3/mu2
の par(s) 系例外の細部、mu2 r=1 の tight 集合 (DEF2-D8:
R∈{[3,3],[4]}→1、DEF3-D8: R=[3]→0)。

11x11 空盤 UNKNOWN・verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS adjudication は chain owner 専権・check.py/build.py 未実行
(scheduled task, PC 到達不可)。
