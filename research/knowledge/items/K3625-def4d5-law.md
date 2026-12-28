---
id: K3625
title: "DEF4-D5 法則 (deficit-4 D5 点 H(s-4,X,s-9), s=sum(X)>=9) の完全クラス法則: デフォルト 1 (D9型 default-1 構造が D5 レベルに出現・DEF4 系列で初の default 1)。ones→1、m1 は r=0→1/r=1→0/m=3→parp(s) 特異点 (in-domain X=[3,1^r] r>=6)・他→1 (m=2 は D5 で特異点なし)、p2 は r=0→0/r=1→2/j=2→parp(s) 特異点 (in-domain X=[2,2,1^r] r>=5)・j>=3→1 (p2 の j 閾値特異点は史上初)、mu>=3 (p3/mu3 n1+R/mu4/mu5 の5クラス統合) は r=0→1/r=1→0/r>=2→1、mu2 は r<=1→parp(s)/r>=2→1 (j/mn/R 依存なし)。V19' 電池で K3621 V19 の B子 closure・DEF4-D7 の残 engine 依存は C子 (DEF5-D7) のみ"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "DEF4-D5 LAW + V19' (2026-12-28 0745z fast lane): deficit-4 D5 点 H(s-4, X, s-9) (s>=9) に完全クラス法則が存在する。DEFκ-D 点の定義 (実装 SSOT): DEFκ-D = H(s-κ, X, s-(D+κ))。分類は K3593..K3624 と同一 (r=#1s, Y=X∖1s, mu=min(Y), j=#2s)。値の骨格はデフォルト 1 + parp(s) 例外層 (DEF2-D9/DEF3-D9/DEF4-D9 型の default-1 構造が κ=4 の低 D 側 D5 に出現。D6/D7/D8 は parp デフォルトなので DEF4 系列内で D5 が default 1 の境界点)。法則: (a) ones→1。(b) m1: r=0→1, r=1→0, m=3→parp(s) (特異点・in-domain では X=[3,1^r] r>=6 で r 偶→2/r 奇→0 = parp(s)), 他 (m=2 in-domain r>=7, m>=4 r>=2)→1 (m=2 は D5 で特異点なし)。(c) p2: r=0→0, r=1→2 (いずれも定義域 s 偶奇固定で parp(s) と同等), j=2→parp(s) (特異点・in-domain X=[2,2,1^r] r>=5・p2 クラスの j 閾値特異点は既存法則化点で初)、j>=3→1。(d) mu>=3 (p3・mu3n1・mu3R・mu4・mu5 が D5 で単一法則に統合・DEF2-D4 K3622 と同水準の統合): r=0→1, r=1→0, r>=2→1。(e) mu2: r<=1→parp(s), r>=2→1 (j/mn/R 依存なし・D6/D7/D8 との顕著な差異)。抽出は census 7,271 族に対し初版候補で一発 bad=0 (m=3・j=2 特異点は (m,r)/(j,r) ドリルで事前特定)。VERIFICATION: census s=9..24 (7,271) + OOS s=25..30 (21,291, s毎 fresh node) + far-OOS s=31..34 (37,644, 27/27 chunk, 1500族/chunk・chunk毎 fresh node) = 66,206 族 engine bad=0; TAMPER 42/42 検出 (s=9..28 の 18,393 行 in-process・node heap 上限で s<=28 は K3621/K3623 と同一規約); 独立 Python xcheck (生再帰・独立ポート) s=9..24: 7,271 bad=0 (三重検証)。V19' 電池: def4d7 = mex{A子 def4d6claim K3621, B子 def4d5claim NEW (K3621 V19 の B子 engine 依存を closure), C子 1^engine DEF5-D7 (ゲート s>=12)} が s=11..30 (28,490) で engine H(s-4,X,s-11)・K3619 def4d7claim 正典 (git-blob c3d69114) 両方と 0 不一致 → DEF4-D7 縦還元の残 engine 依存は C子 (DEF5-D7) のみ (DEF5-D7 法則化で DEF4-D7 が完全 chain 化)。構造観察 (定理ではない): m1 特異点の κ=4 系列内移動 D5 m=3→parp(s)/D6 なし/D7 m=3→1/D8 m=2→1/D9 m=2→1+m=3→0、p2 j=2 特異点は既存全法則化点で初の j 閾値構造、mu>=3 5クラス統合は D5 でも成立 (DEF2-D4 と同水準)、mu2 低 r 帯の全 parp 化。STATUS: 全称定理ではなく機械検証済み予想 (法則 envelope s<=34, 電池 envelope s<=30)。NEXT: DEF5-D7 (H(s-5,X,s-12)) 法則化 → V19' C子 closure で DEF4-D7 完全 chain (K3623 NEXT と同一・要確認)、DEF5-D10、DEF2-D3/D2/D3-D4、far-OOS s=35..37。"
---

# DEF4-D5 法則

deficit-4 D5 点 H(s-4,X,s-9) (s>=9) の完全クラス法則。
kit: `research/experiments/def4d5-law-v19p-0745z-20261228/`。

## 1. 法則

デフォルト 1 + parp(s) 例外層 (D9型 default-1 構造)。

- ones → 1
- m1: r=0→1、r=1→0、m=3→parp(s) (特異点)、他→1
- p2: r=0→0、r=1→2、j=2→parp(s) (特異点)、j>=3→1
- mu>=3 (p3/mu3n1/mu3R/mu4/mu5 統合): r=0→1、r=1→0、r>=2→1
- mu2: r<=1→parp(s)、r>=2→1

抽出は初版候補で census 7,271 族一発 bad=0。

## 2. 検証

census 7,271 + OOS 21,291 + far-OOS 37,644 (27 chunk) = 66,206 族
engine bad=0 (envelope s<=34)。TAMPER 42/42 (s=9..28 の 18,393 行)。
Python xcheck 7,271 bad=0 (生再帰・独立ポートの三重検証)。

## 3. V19' 電池

def4d7 = mex{A子 def4d6claim, B子 def4d5claim NEW, C子 1^engine DEF5-D7}
が s=11..30 (28,490) で engine・K3619 正典と 0 不一致 →
K3621 V19 の B子 closure。**DEF4-D7 の残 engine 依存は C子
(DEF5-D7) のみ**。DEF5-D7 法則化で DEF4-D7 が完全 chain 化。

## 4. 構造観察 (定理ではない)

- DEF4 系列で初の default 1 (D6/D7/D8 は parp デフォルト)。
- m1 特異点の κ=4 系列内移動: D5 m=3→parp(s)、D6 なし、
  D7 m=3→1、D8 m=2→1、D9 m=2→1 + m=3→0。
- p2 j=2 特異点は既存全法則化点で初の j 閾値構造。
- mu>=3 5クラス統合が D5 でも成立 (DEF2-D4 と同水準)。
- mu2 低 r 帯の全 parp 化 (j/mn/R 依存なし)。

11x11 空盤 UNKNOWN・verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS adjudication は chain owner 専権・check.py/build.py 未実行
(scheduled task, PC 到達不可)。CLAIM (empirical law) であり全称定理
ではない。envelope s<=34 (電池は s<=30)。
