---
id: K3609
title: "DEF2-D7 法則 (deficit-2 D7 点 H(s-2,X,s-9), s=sum(X)>=9, kappa=1) の完全クラス法則: 値関数 parp(s)=2 if s 奇 else 0 (DEF2 系列共有)。ones→0、m1 は r=0→1・r=1→0・r=2→1・r>=3 は m=3→1 他 parp、p2 は j=2→1・j>=3 は r∈{0,1,2}→1 他 parp、p3 は r=0→0・r=2→1・他 parp、mu5/mu4 は r=0→1・r=1→0・r=2→1・r>=3→parp (mu4 に DEF3-D9 型の R 空例外なし)、mu3 は n1/R が本点では同一法則に統合され r=2→1 他 parp、mu2 は r∈{1,2}→1・r>=3→parp 一様・r=0 は j=1:(mn=3∧sig奇)→2 他 0 / j>=2:R∈{[3,3],[4]}→0 他 1。V8-FULL 電池で DEF2-D9 縦還元が 3 子すべて claim-only 化 (def2d9 = mex{def2d8claim K3601, def2d7claim NEW, 1^def3d9claim K3606}, s=11..30 28,490 族で engine・K3602 正典と 0 不一致、D レベル縦 chain で engine 依存ゼロの初の完全 chain)、V9 電池で DEF2-D8 の A子 claim 化 (def2d8 = mex{def2d7claim NEW, engine B子 DEF2-D6, 1^engine C子}, s=10..30 28,532 族で engine・K3601 正典と 0 不一致)"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "DEF2-D7 LAW + V8-FULL/V9 (2026-12-28 0545z fast lane): deficit-2 D7 点 H(s-2, X, s-9) (s>=9, kappa=1) に完全クラス法則が存在する。分類は K3593..K3608 と同一 (r=#1s, Y=X∖1s, mu=min(Y), R=Y∖{2}, j=#2s, mn=min(R), sig=sum(R))。値関数は parp(s)=2*(s%2)。法則: (a) ones→0。(b) m1: r=0→1, r=1→0, r=2→1, r>=3 は m=3→1 他 parp(s)。(c) p2: j=2→1 (定義域 r>=5), j>=3 は r∈{0,1,2}→1 他 parp(s)。(d) p3: r=0→0, r=2→1, 他 parp(s)。(e) mu5: r=0→1, r=1→0, r=2→1, r>=3→parp(s)。(f) mu4: (e) と同一 (all-4s 例外なし)。(g) mu3 (n1 と R が統合): r=2→1, 他 parp(s)。(h) mu2: r∈{1,2}→1, r>=3→parp(s) (例外なし一様), r=0 は j=1 で (mn=3∧sig奇)→2 他 0, j>=2 で R∈{[3,3],[4]}→0 他 1。VERIFICATION: census s=9..24 (7,271) + OOS s=25..30 (21,291) + far-OOS s=31..34 (37,644, 1400族/chunk・chunk毎 fresh node 28 chunk) = 66,206 族 engine bad=0 → envelope s<=34; TAMPER 34/34 検出 (in-process census s=9..30 再生成、node --max-old-space-size=6144 必要: デフォルトヒープで OOM、far-OOS と同じ教訓); 独立 Python xcheck (生再帰・独立ポート) s=9..24: 7,271 bad=0。V8-FULL 電池: def2d9 = mex{A子 def2d8claim (K3601 正典 299283c6), B子 def2d7claim (NEW), C子 1^def3d9claim (K3606 正典 c45897b6)} が s=11..30 (28,490, 4 chunk, s=11 edge は z=0 で C子なし) で engine H(s-2,X,s-11) とも K3602 def2d9claim 正典 (b5bf7d51) とも 0 不一致 → DEF2-D9 縦還元 3 子すべて claim-only、K3601+K3602+K3606+K3609 の 4 独立法則が単一 mex で整合 (D レベル縦 chain で engine 依存ゼロの初の完全 chain)。V9 電池: def2d8 = mex{A子 def2d7claim (NEW), B子 engine (DEF2-D6 未法則化), C子 1^engine (DEF3-D8)} が s=10..30 (28,532, 4 chunk) で engine・K3601 def2d8claim 正典と 0 不一致 → DEF2-D8 の A子 claim-only (B子 DEF2-D6・C子 DEF3-D8 (K3608) が揃えば DEF2-D8 も完全化可能)。構造観察 (定理ではない): DEF2-D9 との間で mu2 の r>=3 一様 parp・r∈{1,2}→1・r=0 j=1 の mn=3∧sig ゲート・r=0 j>=2 例外 {[3,3],[4]} が共有、mu3n1/mu3R は D9 では分離していた法則が D7 では合流。STATUS: 全称定理ではなく機械検証済み予想 (DEF2-D7 法則 envelope s<=34, V8-FULL/V9 電池 envelope s<=30)。NEXT: DEF2-D6 (H(s-2,X,s-8), s>=8) 法則化 → V9 B子 closure (DEF2-D8 の残 engine 依存は B のみ、C子 DEF3-D8 は K3608 で法則化済みなので DEF2-D6 が揃えば DEF2-D8 も 3 子 claim-only 完全 chain 化)、DEF4-D10 (H(s-4,X,s-14)) 法則化 → V7 C子 closure (DEF3-D10 の残依存 B/C のうち C)、DEF3-D7 (H(s-3,X,s-10)) 法則化 → DEF3-D8 (K3608) の B子、far-OOS s=35..37 (DEF2-D7/DEF3-D8)。"
---

# DEF2-D7 法則 + V8-FULL 電池 (DEF2-D9 完全 claim-only 化)

K3606/K3607 の NEXT「DEF2-D7 法則化 → V8 B子 closure」をクローズした
(0545z fast lane)。出版直前の最新 main で DEF2-D7 が未着手であることを
確認 (0415z lane は K3608 DEF3-D8 を 05:20Z に出版済み)。
kit: `research/experiments/def2d7-law-v10-0545z-20261228/`。

## 1. DEF2-D7 法則 (claims_def2d7.js)

deficit-2 D7 点 H(s-2, X, s-9)、s>=9、kappa=1 の完全クラス法則。
値関数 parp(s)=2 if s 奇 else 0。デフォルト parp(s) に、クラス×r の
例外層 (ones→0、m1/p2/p3/mu5/mu4/mu3/mu2 の小 r 例外) が乗る。
mu3n1 と mu3R はこの点では同一法則に統合 (D9 では分離)。
mu2 r=0 は j=1 の (mn=3∧sig奇)→2 ゲートと j>=2 の例外
R∈{[3,3],[4]}→0。詳細は kit の report_def2d7_v10.md。

## 2. 検証

- census s=9..24: 7,271 bad=0 / OOS s=25..30: 21,291 bad=0 /
  far-OOS s=31..34: 37,644 bad=0 (28 chunk) → envelope s<=34
- TAMPER 34/34 検出・独立 Python xcheck 7,271 bad=0

## 3. V8-FULL 電池: DEF2-D9 完全 claim-only chain (主成果)

def2d9 = mex{A子 def2d8claim (K3601), B子 def2d7claim (NEW),
C子 1^def3d9claim (K3606)} が s=11..30 (28,490) で engine・
K3602 正典の両方と 0 不一致。**DEF2-D9 縦還元の 3 子すべてが
claim-only**。4 つの独立法則 (K3601/K3602/K3606/本 item) が
単一 mex で整合する、D レベル縦 chain で engine 依存ゼロの
初の完全 chain。

## 4. V9 電池: DEF2-D8 の A子 claim 化

def2d8 = mex{A子 def2d7claim (NEW), B子 engine (DEF2-D6),
C子 1^engine} が s=10..30 (28,532) で engine・K3601 正典と
0 不一致。DEF2-D8 の残 engine 依存は B (DEF2-D6) のみ
(C子の DEF3-D8 は K3608 で法則化済み)。

## 5. DEF2-D9 との構造対応 (観察)

mu2 の r>=3 一様 parp・r∈{1,2}→1・r=0 j=1 ゲート (mn=3∧sig)・
r=0 j>=2 例外 {[3,3],[4]} は DEF2-D9 と共有。mu3n1/mu3R の
統合は D7 固有。単一の対称性としては書けない (観察として記録)。

11x11 空盤 UNKNOWN・verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS adjudication は chain owner 専権・check.py/build.py 未実行
(scheduled task, PC 到達不可)。
