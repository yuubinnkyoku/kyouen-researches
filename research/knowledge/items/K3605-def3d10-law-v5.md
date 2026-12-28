---
id: K3605
title: "DEF3-D10 法則 (deficit-3 D10 点 H(s-3,X,s-13), s=sum(X)>=13, kappa=1) の完全クラス法則: 値関数は par(s)=2 if s 偶 else 0 (deficit 偶奇で交替: DEF1=par, DEF2=parp, DEF3=par)、デフォルト par(s) (ones→par、m1 は m=2→0・m=4→1・r∈{0,2,4}→0・r∈{1,3}→1・r>=5→par、p2 は j=2→par・j=3→1・r=1→1・r=4→0、p3 は r=0→0・r=3→1・r=4→0、mu5 は r∈{1,3}→1・r∈{2,4}→0・r=0 は mn=5→par・mn>=6→0、mu4 は r∈{2,4}→0・r=3→1・r=0 は n4=1∨R=[5]→1、mu3n1 r=0 は 4∈R?par:1、mu3R r=0 は tight {[6],[5,4],[4,4,4]}→par・r=1 は R=[4]→0、mu2 は (sig,j,mn) 表+tight {[5],[4,3],[3,3,3]}・[3,2,1^r] r>=8 例外)。V5 電池で DEF2-D10 縦還元が完全 claim-only 化 (def2d10 = mex{def2d9claim A子 (K3602), def2d8claim B子 (K3601), 1^def3d10claim C子 NEW}, s=12..30 全 28,434 族で engine H(s-2,X,s-12) とも def2d10claim とも 0 不一致、s=12 は z=0 で C子なし 77 族)"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "DEF3-D10 LAW + V5 (2026-12-28 0415z fast lane): deficit-3 D10 点 H(s-3,X,s-13) (s>=13, kappa=1) に完全クラス法則が存在する。分類は K3593..K3602 と同一 (r=#1s, Y=X∖1s, mu=min(Y), R=Y∖{2}, j=#2s, mn=min(R), sig=sum(R)偶奇, n3=#3s)。値関数は par(s)=2*(1-(s%2)) (s 偶→2): DEF1=par, DEF2=parp, DEF3=par と deficit 偶奇で交替。デフォルト値は par(s) (DEF2-D10 と同じ構造)。法則: (a) ones→par(s)。(b) m1: m=2→0, m=4→1 (定数例外), r∈{0,2,4}→0, r∈{1,3}→1, r>=5→par。(c) p2: j=2→par, j=3→1, r=1→1, r=4→0, 他 par。(d) p3: r=0→0, r=3→1, r=4→0, 他 par。(e) mu5: r∈{1,3}→1, r∈{2,4}→0, r=0 は mn=5→par・mn>=6→0, r>=5→par。(f) mu4: r∈{2,4}→0, r=3→1, r=0 は n4=1→1・R=[5]→1・他 par, r∈{1,5+}→par。(g) mu3n1: r=0 は 4∈R?par:1, r=1→0, r=3→1, r=4→0, 他 par。(h) mu3R: r=0 は R∈{[6],[5,4],[4,4,4]} (sum(R)=3|R|+3 tight)→par・他 0; r=1 は R=[4]→0・他 par; r=3→1, r=4→0, 他 par。(i) mu2: r=0 は j=1 で mn=3→0/mn=4 は sig0→2・sig1→0/mn>=5→1, j=2→0, j=3 は sig0→2/sig1→0, j>=4 は sig0→2 (R∈{[3,3],[4]}→0)/sig1→0; r=1 は j=1 で sig0→0/sig1 は mn=3→2他0, j>=2 は sig0→1/sig1 は R∈{[5],[4,3],[3,3,3]} (sum(R)=2|R|+3 tight)→2他1; r=2 は j=1→1, sig0→2, (j>=4∧R=[3])→1, 他0; r=3→par, r=4→0, r>=8 は [3,2,1^r]→1・他 par, r∈{5,6,7}→par。VERIFICATION: census s=13..24 (7,066) + OOS s=25..30 (21,291) + far-OOS s=31..34 (37,644, 1500族/chunk・chunk毎 fresh node プロセス) = 66,001 族 engine bad=0; TAMPER 24/24 検出; 独立 Python xcheck (生再帰・独立ポート) s=13..24: 7,066 bad=0。V5 電池 s=12..30 (28,434; s=13..30 は 28,357 + s=12 edge 77) で DEF2-D10 縦還元 (A子 def2d9claim K3602, B子 def2d8claim K3601/K3603同値, C子 1^def3d10claim NEW) が engine・def2d10claim 両方と 0 不一致 → K3604 V6 (C子が生 engine) を完成させ、DEF2-D10 縦還元から engine 依存が完全に消えた。STATUS: 全称定理ではなく機械検証済み予想 (DEF3-D10 法則 envelope s<=34, V5 電池 envelope s<=30)。NEXT: DEF3-D9 (H(s-3,X,s-12)) の法則化 → DEF3-D10 自身の縦還元 (修正: A子=DEF3-D9 点 H(s-3,X,s-12)・B子=DEF3-D8 点 H(s-3,X,s-11)・C子=DEF4-D10 点 H(s-4,X,s-14)、いずれも未法則化; 初出時に A子=DEF2-D9/B子=DEF2-D8/C子=DEF1-D10 と誤記していたのを訂正)、DEF3-D10 far-OOS s=35..37。並走: K3604 (0330z lane) の NEXT 宣言と本レーンの完成済み抽出が競合した場合 (K3603 パターン) は両レーン独立抽出の同値検証として扱う。"
---

# DEF3-D10 法則 + DEF2-D10 縦還元の完全 claim-only 化

K3604 (0330z lane) の NEXT「DEF3-D10 の法則化 → DEF2-D10 の完全
claim-only 化」をクローズした (0415z fast lane, K3602/K3603 と同一
セッションの継続)。kit:
`research/experiments/def3d10-law-v5-0445z-20261228/`。

## 1. DEF3-D10 法則 (claims_def3d10.js)

deficit-3 D10 点 H(s-3, X, s-13)、s>=13、kappa=1 の完全クラス法則。
値関数は **par(s)=2 if s 偶 else 0** で、deficit 偶奇で交替
(DEF1=par, DEF2=parp, DEF3=par)。デフォルト値は par(s)。
mu2 の tight 例外キー {[5],[4,3],[3,3,3]} は K3599/K3601 の
sum(R)=2|R|+3 tight と同型、mu3R の {[6],[5,4],[4,4,4]} は
sum(R)=3|R|+3 tight。詳細な分岐表は kit の report_def3d10_v5.md
と claims_def3d10.js を参照。

## 2. 検証

- census s=13..24: 7,066 bad=0
- OOS s=25..30: 21,291 bad=0
- far-OOS s=31..34: 37,644 bad=0 (1500族/chunk・chunk毎 fresh node)
- 計 66,001 族 engine bad=0 → envelope s<=34
- TAMPER 24/24 検出 (44,710 族で全改変が bad を生む)
- 独立 Python xcheck (生再帰・独立ポート) s=13..24: 7,066 bad=0

## 3. V5 電池: DEF2-D10 縦還元の完全 claim-only 化

def2d10 = mex{A子 def2d9claim (K3602), B子 def2d8claim (K3601;
claims_def2d8.js は K3603 同値検証済み 0415z 抽出),
C子 1^def3d10claim (NEW)} が s=12..30 全 28,434 族
(s=13..30: 28,357 + s=12 edge: 77) で engine H(s-2,X,s-12) とも
K3599 def2d10claim とも 0 不一致。

→ K3604 V6 (A/B子 claim, C子生 engine) の C子を claim 化し、
**DEF2-D10 の縦還元から engine 依存が完全に消えた**。
4 法則 (K3599 + K3601/K3603 + K3602 + K3605) が単一 mex で整合。
s=12 は z=0 で C手が存在しない (K3604 と同じ教訓、C子は s>=13 にゲート)。

## Status

CLAIM (機械検証済み経験則), NOT a theorem。DEF3-D10 法則 envelope
s<=34、V5 電池 envelope s<=30。11x11 空盤 UNKNOWN・verdicts 不消費・
全 row adoption-pending scratch・WIN/LOSS adjudication は chain owner
専権・check.py/build.py 未実行 (scheduled task, PC 到達不可)。
