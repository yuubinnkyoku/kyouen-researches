---
id: K3620
title: "DEF3-D6 法則 (deficit-3 D6 点 H(s-3,X,s-9), s=sum(X)>=9) の完全クラス法則: 値関数 par(s)=2*(1-(s%2)) (DEF3=par が D6 レベルでも不変)。ones→par、m1 は m=2→0 特異点 (X=[2,1^r], r>=7) + r=0→0/r=1→1/r=2→0/r>=3→par、p2 は r=2→0 他 par、p3 と mu3 (n1/R 統合) は同一法則 r=1→1/r=2→0/他 par、mu5/mu4 は r=0→0/r=1→1/r=2→0/r>=3→par、mu2 は r=0 が j=1→1・R=[3] (X=[3,2^j], 定義域 j>=3)→1・他 par/r=1→par/r=2→0/r>=3→par。V12'' 電池で DEF3-D8 (K3608) 縦還元が完全 claim-only 化 (5本目)、V10' 電池で DEF2-D6 (K3611) 縦還元の C子 closure (残依存 B子 DEF2-D4 のみ)"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "DEF3-D6 LAW + V12'' + V10' (2026-12-28 0710z fast lane): deficit-3 D6 点 H(s-3, X, s-9) (s>=9) に完全クラス法則が存在する。DEFκ-D 点の定義 (実装 SSOT): DEFκ-D = H(s-κ, X, s-(D+κ))。分類は K3593..K3619 と同一 (r=#1s, Y=X∖1s, mu=min(Y), R=Y∖{2}, j=#2s, mn=min(R), sig=sum(R)偶奇)。値関数 par(s)=2*(1-(s%2))。法則: (a) ones→par(s)。(b) m1: m=2→0 (特異点・in-domain では X=[2,1^r] r>=7、census 抽出時に m1|r=8,10,12.. の vsPar{0x1} として検出), r=0→0, r=1→1, r=2→0, r>=3→par(s)。(c) p2: r=2→0 他 par(s)。(d) p3/mu3 (n1 と R は D6 で同一法則に統合): r=1→1, r=2→0, 他 par(s)。(e) mu5: r=0→0, r=1→1, r=2→0, r>=3→par(s)。(f) mu4: mu5 と同一。(g) mu2: r=0 は j=1→1・R=[3]→1 (X=[3,2^j], s=3+2j 奇・定義域 j>=3)・他 par(s), r=1→par(s), r=2→0, r>=3→par(s)。VERIFICATION: census s=9..24 (7,271) + OOS s=25..30 (21,291) + far-OOS s=31..34 (37,644, 27/27 chunk, 1500族/chunk・chunk毎 fresh node) = 66,206 族 engine bad=0; TAMPER 32/32 検出 (s=9..30 の 28,562 行); 独立 Python xcheck (生再帰・独立ポート) s=9..24: 7,271 bad=0 (三重検証)。V12'' 電池: def3d8 = mex{A子 def3d7claim (K3615 等価・本レーン抽出は K3616 で等価検証済み), B子 def3d6claim NEW (family s-1), C子 1^def4d8claim K3613 (family s)} が s=11..30 (28,490) で engine H(s-3,X,s-11)・K3608 def3d8claim 正典両方と 0 不一致 → DEF3-D8 縦還元の 3 子すべて claim-only・完全 chain は DEF2-D9 (K3609)・DEF2-D8 (K3611)・DEF2-D7 (K3615 V11-FULL)・DEF3-D9 (K3616 V14)・DEF3-D8 (本 kit) の 5 本。V10' 電池: def2d6 = mex{A子 def2d5claim K3612, B子 engine DEF2-D4 点 H(s-3,Y,s-7) (family s-1), C子 1^def3d6claim NEW (family s)} が s=8..30 (28,584) で engine H(s-2,X,s-8)・K3611 def2d6claim 正典両方と 0 不一致 → DEF2-D6 縦還元の C子 closure・残 engine 依存は B子 (DEF2-D4) のみ。構造観察 (定理ではない): m1 特異点の D レベル間移動 (D6 m=2→0, D7 m=3→1, D8 m=2→1)、p3/mu3 の D6 統合、mu2 r=0 例外集合 {j=1}∪{R=[3]}→1 の D6 形、値関数 DEF3=par の D6 不変。STATUS: 全称定理ではなく機械検証済み予想 (法則 envelope s<=34, 電池 envelope s<=30)。NEXT: DEF2-D4 (H(s-2,X,s-6), s>=6) 法則化 → V10' B子 closure で DEF2-D6 が 6本目の完全 chain、DEF4-D6 (H(s-4,X,s-10)) 法則化 → DEF4-D7 (K3619) の A子、DEF1-D6 (H(s-1,X,s-8)) 法則化。"
---

# DEF3-D6 法則

deficit-3 D6 点 H(s-3,X,s-9) (s>=9) の完全クラス法則。
kit: `research/experiments/def3d6-law-0710z-20261228/`。

## 1. 法則

値関数 par(s) = 2*(1-(s%2))。分類は K3593.. と同一。

- ones → par(s)
- m1: m=2→0 (特異点)、r=0→0、r=1→1、r=2→0、r>=3→par(s)
- p2: r=2→0、他 par(s)
- p3 / mu3 (n1・R 統合): r=1→1、r=2→0、他 par(s)
- mu5 / mu4: r=0→0、r=1→1、r=2→0、r>=3→par(s)
- mu2: r=0 は j=1→1・R=[3]→1・他 par(s)、r=1→par(s)、r=2→0、
  r>=3→par(s)

抽出時の修正: 初版は m1 の m=2 特異点を見落とし census 8 bad
(X=[2,1^(s-2)] の偶 s 行)。m=2→0 の追加で一発 bad=0。

## 2. 検証

census 7,271 + OOS 21,291 + far-OOS 37,644 (27 chunk) = 66,206 族
engine bad=0 (envelope s<=34)。TAMPER 32/32。Python xcheck 7,271
bad=0 (生再帰・独立ポートの三重検証)。

## 3. 電池

- **V12''**: def3d8 = mex{A子 def3d7claim, B子 def3d6claim NEW,
  C子 1^def4d8claim} が s=11..30 (28,490) で engine・K3608 正典と
  0 不一致 → **DEF3-D8 縦還元が完全 claim-only (5本目の完全 chain)**。
- **V10'**: def2d6 = mex{A子 def2d5claim, B子 engine DEF2-D4,
  C子 1^def3d6claim NEW} が s=8..30 (28,584) で engine・K3611 正典と
  0 不一致 → DEF2-D6 の残 engine 依存は B子 (DEF2-D4) のみ。

## 4. 構造観察 (定理ではない)

- m1 特異点は D レベルで移動: D6 m=2→0、D7 m=3→1 (K3615)、
  D8 m=2→1 (K3608)。
- p3 と mu3 が D6 で同一法則に統合。
- 値関数 DEF3=par は D6 でも不変。

11x11 空盤 UNKNOWN・verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS adjudication は chain owner 専権・check.py/build.py 未実行
(scheduled task, PC 到達不可)。CLAIM (empirical law) であり全称定理
ではない。envelope s<=34 (電池は s<=30)。
