---
id: K3612
title: "DEF2-D5 法則 (deficit-2 D5 点 H(s-2,X,s-7), s=sum(X)>=7, kappa=1) の完全クラス法則: デフォルト層は r=1→0・他→1 の二値で、parp(s)=2 if s 奇 else 0 は小パーツ例外層 (m1 の m=3→parp、p2 は j=2→parp (定義域 r>=3)・j>=3 は r∈{0,1}→parp 他→1、mu2 は r∈{0,1}→parp 他→1) にのみ残存。p3/mu5/mu4/mu3 (n1・R) はすべてデフォルト層に統合 (D6/D7 にあった mu3n1/mu3R 分離・mu4/mu5 の r 例外層・mu2 の sig/mn ゲート・R=[3] 例外が消滅)。V10 電池で DEF2-D6 の A子 claim 化 (def2d6 = mex{def2d5claim NEW, engine B子 DEF2-D4, 1^engine C子 DEF3-D6}, s=8..30 28,584 族で engine・K3611 正典と 0 不一致)"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "DEF2-D5 LAW + V10 (2026-12-28 0615z fast lane): deficit-2 D5 点 H(s-2, X, s-7) (s>=7, kappa=1) に完全クラス法則が存在する。分類記法は K3593..K3611 と同一 (r=#1s, Y=X∖1s, mu=min(Y), j=#2s)。法則: (a) ones→1。(b) m1: m=3→parp(s) (定義域 r>=4)、他は r=1→0・他→1。(c) p2 (j>=2): j=2→parp(s) (定義域 r>=3)、j>=3 は r∈{0,1}→parp(s)・r>=2→1。(d) mu2 (mixed): r∈{0,1}→parp(s)・r>=2→1。(e) p3/mu5/mu4/mu3 (n1・R): すべてデフォルト層 (r=1→0・他→1) に統合。VERIFICATION: census s=7..24 (7,308) + OOS s=25..30 (21,291, --max-old-space-size=6144 必須) + far-OOS s=31..34 (37,644, 1400族/chunk fresh node 28 chunk) = 66,243 族 engine bad=0 → envelope s<=34; TAMPER 25/25 検出 (in-process census s=7..30 再生成 28,599 族、--max-old-space-size=6144 必要); 独立 Python xcheck (生再帰・独立ポート) s=7..24: 7,308 bad=0。V10 電池: def2d6 = mex{A子 def2d5claim (NEW), B子 engine (DEF2-D4 点 H(s-3,X∖1s,s-7), 未法則化), C子 1^engine (DEF3-D6 点 H(s-3,X,s-9), 未法則化)} が s=8..30 (28,584, 4 chunk, s=8 edge は z=0 で C子なし) で engine H(s-2,X,s-8) とも K3611 def2d6claim 正典 (cc24e2a5) とも 0 不一致 → DEF2-D6 の A子 claim-only (残 engine 依存: B子 DEF2-D4(s-1)・C子 DEF3-D6(s))。構造観察 (定理ではない): D5→D6→D7 と d を上げるほど法則が複雑化 (D5 クラス統合・二値デフォルト → D6 parp デフォルト+mu2 R=[3] 例外 → D7 mu2 mn/sig ゲート+{[3,3],[4]} 例外)。STATUS: 全称定理ではなく機械検証済み予想 (DEF2-D5 法則 envelope s<=34, V10 電池 envelope s<=30)。NEXT: DEF2-D4 (H(s-2,X,s-6), s>=6) 法則化 → V10 B子 closure (DEF2-D6 の残依存 B。揃えば残りは C子 DEF3-D6 のみ)、DEF3-D6 (H(s-3,X,s-9), s>=9) 法則化 → V10 C子 closure → DEF2-D6 完全 claim-only chain (3 本目)、DEF3-D7 (H(s-3,X,s-10), s>=10) 法則化 → DEF2-D7 の C子 (A子 DEF2-D6 化済)、far-OOS s=35..37 (DEF2-D5/D6)。"
---

# DEF2-D5 法則 + V10 電池 (DEF2-D6 A子 claim 化)

K3611 の NEXT「DEF2-D5 法則化 → V10 A子 closure」をクローズした
(0615z fast lane)。出版直前の最新 main で DEF2-D5 が未着手である
ことを確認。
kit: `research/experiments/def2d5-law-v12-0615z-20261228/`。

## 1. DEF2-D5 法則 (claims_def2d5.js)

deficit-2 D5 点 H(s-2, X, s-7)、s>=7、kappa=1 の完全クラス法則。
D6/D7 と同じ分類記法で書けるが法則は劇的に単純: デフォルト層は
r=1→0・他→1 の二値で、p3/mu5/mu4/mu3 (n1・R) はすべて統合。
parp(s) は m1(m=3)・p2・mu2 の小パーツ例外層にのみ残る。
mu2 の sig/mn ゲート (D7)・R=[3] 例外 (D6) は消滅。
詳細は kit の report_def2d5_v12.md。

## 2. 検証

- census s=7..24: 7,308 bad=0 / OOS s=25..30: 21,291 bad=0 /
  far-OOS s=31..34: 37,644 bad=0 (28 chunk) → envelope s<=34
- TAMPER 25/25 検出・独立 Python xcheck 7,308 bad=0

## 3. V10 電池: DEF2-D6 の A子 claim 化

def2d6 = mex{A子 def2d5claim (NEW), B子 engine (DEF2-D4),
C子 1^engine (DEF3-D6)} が s=8..30 (28,584) で engine・K3611
正典の両方と 0 不一致。DEF2-D6 の残 engine 依存は
B子 DEF2-D4(s-1)・C子 DEF3-D6(s) のみ。

## 4. D5→D6→D7 の複雑化の単調性 (観察)

d を上げるほど法則が複雑化。デフォルト値も二値 (D5) → parp
(D6/D7) へ変化。単一の対称性としては書けない (観察として記録)。

11x11 空盤 UNKNOWN・verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS adjudication は chain owner 専権・check.py/build.py 未実行
(scheduled task, PC 到達不可)。
