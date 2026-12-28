---
id: K3601
title: "DEF2-D8 法則 (deficit-2 D8 点 H(s-2,X,s-10), s=sum(X)>=10, kappa=1) の完全クラス法則: 値関数は parp(s)=2 if s 奇 else 0 (K3599 DEF2-D10 と同一)、ones→parp(s)、m1 は m=2→1 が s 非依存定数で r∈{1,3}→1・(m 奇∧r∈{0,2})→0・他 parp(s)、p2 は r=3→1・他 parp(s)、p3 は r=3→1・(r=2∧s 奇)→0・他 parp(s)、mu5 は r=0→0・r∈{1,3}→1・r=2→0・r>=4→parp(s)、mu4 は r∈{1,3}→1・r=2→0・r=0 と r>=4→parp(s)、mu3 は r=0→(n3=1 または R=[4])?1:parp(s)・r=2→0・r=3→1・r=1 と r>=4→parp(s)、mu2 は r=3→1 (全 sig/j/mn 一様)・r=0 は j=1: mn>=4→1・mn=3→parp(s) で j>=2: タイト分割 R∈{[5],[4,3],[3,3,3]} (sum(R)=2|R|+3, 部品>=3)→2・他 0・r=1 は j=1→0・j>=2→parp(s)・r=2 と r>=4→parp(s)。V5 電池: DEF1-D8 = mex{engine A子, engine B子, 1^def2d8claim C子 NEW} が s=11..30 全 28,490 族で engine H(s-1,X,s-9) とも K3596 def1d8claim とも 0 不一致 → DEF2-D8 が DEF1-D8 (K3596) のC子として接続し K3596 の独立再構成とも整合"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "DEF2-D8 LAW + V5 (2026-12-28 0330z fast lane): deficit-2 D8 点 H(s-2,X,s-10) (s=sum(X)>=10, kappa=1) に完全クラス法則が存在する。分類は K3593..K3599 と同一 (r=#1s, Y=X∖1s, mu=min(Y), R=Y∖{2}, j=#2s, mn=min(R))。値関数は parp(s)=2*(s%2) (DEF1 系 par(s) の反転、K3599 DEF2-D10 と同一)。規則: (a) ones→parp(s)。(b) m1 [m]: m=2→1 (s 非依存定数、K3599 の m=2→0 から反転), r∈{1,3}→1, (m 奇∧r∈{0,2})→0, 他 parp(s) (r>=4 で parp テール、K3599 の r>=5 より 1 早い)。(c) p2: r=3→1, 他 parp(s)。(d) p3: r=3→1, (r=2∧s 奇)→0, 他 parp(s)。(e) mu5 [mu>=5]: r=0→0, r∈{1,3}→1, r=2→0, r>=4→parp(s)。(f) mu4: r∈{1,3}→1, r=2→0, r=0 と r>=4→parp(s)。(g) mu3 (n1/R 統合): r=0→(n3=1 または R=[4])?1:parp(s), r=2→0, r=3→1, r=1 と r>=4→parp(s)。(h) mu2: r=3→1 (全 sig/j/mn 一様、K3599 の (sig,j,mn) 3-ベクトル表が単純化), r=0: j=1 は mn>=4→1・mn=3→parp(s), j>=2 はタイト分割 R∈{[5],[4,3],[3,3,3]} (sum(R)=2|R|+3, 部品>=3, |R|<=3 全列挙)→2・他 0; r=1: j=1→0, j>=2→parp(s); r=2 と r>=4→parp(s)。タイト分割例外が K3599 では mu3R r=0 (sum=3|R|+3, 部品>=4) だったのに対し D8 では mu2 r=0 (sum=2|R|+3, 部品>=3) に現れる。VERIFICATION: census s=10..24 (7,241) + OOS s=25..30 (21,291) = 28,532 族 engine bad=0; TAMPER 22/22 検出; 独立 Python xcheck (生再帰 Hraw + 法則独立ポート) s=10..30 28,532 bad=0; V5 電池 s=11..30 (28,490) で DEF1-D8 = mex{engine A子, engine B子, 1^def2d8claim C子 NEW} が engine H(s-1,X,s-9) とも K3596 def1d8claim とも 0 不一致 → DEF2-D8 が DEF1-D8 のC子 (z-move) として正確に接続。STATUS: 全称定理ではなく機械検証済み予想 (envelope s<=30)。NEXT: far-OOS s=31..37 への拡張 (K3600 チャンク基盤転用)、DEF2-D9 (H(s-2,X,s-11)) は並走レーン宣言済み NEXT のため着手前に要確認、B子 DEF1-D6 の法則化。"
---

# DEF2-D8 法則 + DEF1-D8 C子接続 (V5 電池)

DEF2-D8 点 H(s-2,X,s-10) の完全クラス法則を抽出し、V5 電池で
DEF1-D8 (K3596) のC子として接続した (0330z fast lane)。
kit: `research/experiments/def2-d8-law-0330z-20261228/`。

## 1. DEF2-D8 法則 (claims_def2d8.js)

値関数は parp(s)=2*(s%2) (K3599 DEF2-D10 と同一)。全規則は
report_def2d8.md および claims_def2d8.js 参照。構造的特徴:

- m=2→1 は K3599 の m=2→0 から反転した s 非依存定数。
- r>=4 ですでに parp テール (K3599 は r>=5)。
- mu2 が K3599 の (sig,j,mn) 3-ベクトル表から r=3→1 一様 +
  r∈{0,1} の j 依存に単純化。
- タイト分割例外 {[5],[4,3],[3,3,3]} (sum(R)=2|R|+3, 部品>=3) は
  |R|<=3 で全列挙可能 (3|R|<=2|R|+3)。

抽出: census s=10..24 (7,241 族) タブレーション → drill →
v1 bad=1,598 → v2 bad=162 → v3 bad=0 (3 反復で収束)。

## 2. V5 電池

def1d8 = mex{engine A子, engine B子, 1^def2d8claim C子} が
s=11..30 全 28,490 族で engine H(s-1,X,s-9) とも K3596 def1d8claim
とも 0 不一致。DEF1-D8 の残る engine 依存は A子 (DEF1-D7, K3597
法則化済み) と B子 (DEF1-D6, 未法則化)。

## 検証

- census s=10..24: 7,241 bad=0
- OOS s=25..30: 21,291 bad=0
- TAMPER 22/22 検出
- 独立 Python xcheck (生再帰) s=10..30: 28,532 bad=0
- V5 電池 s=11..30: 28,490 badEngine=0 badClaim=0

## Status / NEXT

CLAIM (機械検証済み経験則), NOT a theorem。envelope s<=30。
NEXT: far-OOS s=31..37、DEF2-D9 は並走レーン宣言済みなので要確認、
B子 DEF1-D6 の法則化。

11x11 空盤 UNKNOWN・verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS 判定は chain owner 専権・check.py/build.py 未実行
(scheduled task, PC 到達不可)。
