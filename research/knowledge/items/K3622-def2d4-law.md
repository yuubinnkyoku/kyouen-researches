---
id: K3622
title: "DEF2-D4 法則 (deficit-2 D4 点 H(s-2,X,s-6), s=sum(X)>=6) の完全クラス法則: 値関数 parp(s)=2*(s%2) (DEF2=parp が D4 でも不変)。ones→parp、m1 は m=2→1 特異点 (X=[2,1^r], r>=4) + r=0→0/r=1→1/r>=2→parp、p2 は r=1→1 他 parp、mu>=3 (p3/mu3 n1+R 統合/mu4/mu5 の単一法則) は r=0→0/r=1→1/r>=2→parp、mu2 は r=1→1 他 parp (r=0 含め j/mn/R 依存なし)。V10'' 電池で DEF2-D6 (K3611) 縦還元が完全 claim-only 化 (6本目)"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "DEF2-D4 LAW + V10'' (2026-12-28 0735z fast lane): deficit-2 D4 点 H(s-2, X, s-6) (s>=6) に完全クラス法則が存在する。DEFκ-D 点の定義 (実装 SSOT): DEFκ-D = H(s-κ, X, s-(D+κ))。分類は K3593..K3621 と同一 (r=#1s, Y=X∖1s, mu=min(Y), R=Y∖{2}, j=#2s, mn=min(R), sig=sum(R)偶奇)。値関数 parp(s)=2*(s%2)。法則: (a) ones→parp(s)。(b) m1: m=2→1 (特異点・in-domain では X=[2,1^r] r>=4), r=0→0, r=1→1, r>=2→parp(s)。(c) p2: r=1→1, 他 parp(s)。(d) mu>=3 (p3・mu3n1・mu3R・mu4・mu5 が D4 で単一法則に統合): r=0→0, r=1→1, r>=2→parp(s)。(e) mu2: r=1→1, 他 parp(s) (r=0 は j/mn/R 依存なし・D6/D7/D8 との顕著な差異)。抽出は census 7,319 族に対し初版候補で一発 bad=0 (特異点見落としなし・DEF3-D6 K3620 との対比)。VERIFICATION: census s=6..24 (7,319) + OOS s=25..30 (21,291, s毎 fresh node) + far-OOS s=31..34 (37,644, 27/27 chunk, 1500族/chunk・chunk毎 fresh node) = 66,254 族 engine bad=0; TAMPER 28/28 検出 (s=6..30 の 28,610 行 in-process); 独立 Python xcheck (生再帰・独立ポート) s=6..24: 7,319 bad=0 (三重検証)。V10'' 電池: def2d6 = mex{A子 def2d5claim K3612, B子 def2d4claim NEW (本 kit・V10' の最後の engine 依存を closure), C子 1^def3d6claim K3620} が s=8..30 (28,584) で engine H(s-2,X,s-8)・K3611 def2d6claim 正典両方と 0 不一致 → DEF2-D6 縦還元の 3 子すべて claim-only・完全 chain は DEF2-D9 (K3609)・DEF2-D8 (K3611)・DEF2-D7 (K3615 V11-FULL)・DEF3-D9 (K3616 V14)・DEF3-D8 (K3620 V12'')・DEF2-D6 (本 kit) の 6 本。構造観察 (定理ではない): m1 m=2 特異点の値は DEF2 内で D4→1 (DEF3 では D6→0/D7 m=3→1/D8 m=2→1 と移動)、p3/mu3 に留まらず mu>=3 5クラス全体が D4 で単一法則に統合、mu2 r=0 の例外依存性 (j/mn/tight) は D4 で消滅して純 parp、p2 r=1→1 は parp クラス内の定数例外。STATUS: 全称定理ではなく機械検証済み予想 (法則 envelope s<=34, 電池 envelope s<=30)。NEXT: DEF2-D3 (H(s-2,X,s-5)) + DEF2-D2 (H(s-2,X,s-4)) + DEF3-D4 (H(s-3,X,s-7)) 法則化 → DEF2-D4 自身の縦還元 (A=DEF2-D3, B=DEF2-D2, C=1^DEF3-D4) が完全化・DEF2-D5 の A+B 子 closure、DEF3-D5 (H(s-3,X,s-8)) 法則化 → DEF2-D5 C子 closure で DEF2-D5 が7本目。"
---

# DEF2-D4 法則

deficit-2 D4 点 H(s-2,X,s-6) (s>=6) の完全クラス法則。
kit: `research/experiments/def2d4-law-v10cc-0735z-20261228/`。

## 1. 法則

値関数 parp(s) = 2*(s%2)。分類は K3593.. と同一。

- ones → parp(s)
- m1: m=2→1 (特異点)、r=0→0、r=1→1、r>=2→parp(s)
- p2: r=1→1、他 parp(s)
- mu>=3 (p3/mu3n1/mu3R/mu4/mu5 統合): r=0→0、r=1→1、r>=2→parp(s)
- mu2: r=1→1、他 parp(s)

抽出は初版候補で census 7,319 族一発 bad=0。

## 2. 検証

census 7,319 + OOS 21,291 + far-OOS 37,644 (27 chunk) = 66,254 族
engine bad=0 (envelope s<=34)。TAMPER 28/28。Python xcheck 7,319
bad=0 (生再帰・独立ポートの三重検証)。

## 3. V10'' 電池

def2d6 = mex{A子 def2d5claim, B子 def2d4claim NEW, C子 1^def3d6claim}
が s=8..30 (28,584) で engine・K3611 正典と 0 不一致 →
**DEF2-D6 縦還元が完全 claim-only (6本目の完全 chain)**。
V10' (K3620) の最後の engine 依存 (B子) を closure。

## 4. 構造観察 (定理ではない)

- m1 m=2 特異点の値: DEF2-D4 では 1 (DEF3 では D6 m=2→0,
  D7 m=3→1, D8 m=2→1 と D レベル間で移動)。
- mu>=3 の 5 クラス (p3/mu3n1/mu3R/mu4/mu5) が D4 で単一法則に統合
  (DEF3-D6 では p3/mu3 のみ統合)。
- mu2 r=0 の j/mn/tight 依存は D4 で消滅・純 parp。
- p2 r=1→1 は parp クラス内の定数例外。

11x11 空盤 UNKNOWN・verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS adjudication は chain owner 専権・check.py/build.py 未実行
(scheduled task, PC 到達不可)。CLAIM (empirical law) であり全称定理
ではない。envelope s<=34 (電池は s<=30)。
