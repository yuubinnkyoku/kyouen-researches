---
id: K3602
title: "DEF2-D9 法則 (deficit-2 D9 点 H(s-2,X,s-11), s=sum(X)>=11, kappa=1) の完全クラス法則: 値関数は DEF2-D10 と同じ par'(s)=2 if s 奇 else 0 だがデフォルト値が 1 (ones→1、m1 は m=3→0・r∈{1,3}→0・他 1、p2 は j=2→0・r=2→0・r∈{1,3}→2・他 1、p3 は r=3→0・他 1、r>=5 一様テールは例外なし全クラス 1、mu5 は r∈{1,3}→0・他 1、mu4 は r∈{0,1}→par'(s)・r=3→0・r∈{2,4}→1、mu3n1 r=0 は 2 iff sum(R)偶∧4∈R∧R≠[4,4]、mu3R r=0 は R∈{[5],[4,4]}→par'(s)・他 1、mu2 は r∈{2,3}→par'(s)・r=4→1・r∈{0,1} は (sig,j,mn) 表+有限例外キー)。V4''' 電池で DEF1-D9 縦還元が完全 claim-only 化 (def1d9 = mex{def1d8claim A子 (K3596), def1d7claim B子 (K3597), 1^def2d9claim C子 NEW}, s=12..30 全 28,434 族で engine H(s-1,X,s-10) とも def1d9claim とも 0 不一致)"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "DEF2-D9 LAW + V4''' (2026-12-28 0415z fast lane): deficit-2 D9 点 H(s-2,X,s-11) (s>=11, kappa=1) に完全クラス法則が存在する。分類は K3593..K3600 と同一 (r=#1s, Y=X∖1s, mu=min(Y), R=Y∖{2}, j=#2s, mn=min(R), sig=sum(R)偶奇, n3=#3s)。値関数は par'(s)=2*(s%2) (DEF2-D10 と同じ反転) だが、DEF2-D10 (デフォルト par'(s)) と違いデフォルト値が 1: (a) ones→1。(b) m1 [m]: m=3→0 (in-domain r>=8), r∈{1,3}→0, 他 1。(c) p2: j=2→0 (in-domain r>=7), r=2→0, r∈{1,3}→2, 他 1。(d) p3: r=3→0, 他 1。(e) r>=5 一様テール: 例外なし全クラス 1 (DEF2-D10 の [3,2,1^r] 例外が消滅)。(f) mu5: r∈{1,3}→0, 他 1。(g) mu4: r∈{0,1}→par'(s), r=3→0, r∈{2,4}→1。(h) mu3n1: r=0→(sum(R)偶∧4∈R∧R≠[4,4])?2:0, r=3→0, 他 1。(i) mu3R: r=0→R∈{[5],[4,4]}?par'(s):1, r=3→0, 他 1。(j) mu2: r∈{2,3}→par'(s), r=4→1, r=0 は j=1 で (mn=3→1, sig0→0, sig1 は mn=4→2・他 0) / j>=2→1, r=1 は sig1→(j=1?1:0), sig0→(j=1→1, j>=2 は R∈{[3,3],[4]}→1・他 2)。VERIFICATION: census s=11..24 (7,199) + OOS s=25..30 (21,291) + far-OOS s=31..34 (37,644, 1500族/chunk・chunk毎 fresh node プロセス) = 66,134 族 engine bad=0; V4''' 電池 s=12..30 (28,434) で DEF1-D9 縦還元 (A子 def1d8claim K3596, B子 def1d7claim K3597, C子 1^def2d9claim NEW) が engine・def1d9claim 両方と 0 不一致 → DEF1-D9 縦還元が完全 claim-only 化; TAMPER 24/24 検出; 独立 Python xcheck (生再帰) s=11..34: 66,134 bad=0。STATUS: 全称定理ではなく機械検証済み予想 (エンベロープ s<=34)。NEXT: DEF3-D10 点 H(s-3,X,s-13) の法則化 → V5 電池で DEF2-D10 自身の縦還元。"
---

# DEF2-D9 法則 + DEF1-D9 縦還元の完全 claim-only 化

K3599/K3600 の NEXT「DEF2-D9 点の法則化」をクローズした
(0415z fast lane)。kit: `research/experiments/def2-d9-d8-law-0415z-20261228/`。

## 1. DEF2-D9 法則 (claims_def2d9.js)

deficit-2 D9 点 H(s-2,X,s-11) の完全クラス法則。値関数は par'(s)=2*(s%2)
(DEF2-D10 と同じ反転)。DEF2-D10 に対する構造的な違い:
- **デフォルト値が 1** (DEF2-D10 は par'(s))。ones/m1/p2/p3/r>=5 テールの
  大部分が 1。値 2 は p2 r∈{1,3}、mu4 r∈{0,1}、mu2 r∈{2,3}、
  mu3n1/mu3R の有限例外キーにのみ出現。
- r>=5 一様テールは例外なし (DEF2-D10 の [3,2,1^r] 例外が消滅)。
- mu3n1 r=0 の例外条件「sum(R)偶∧4∈R∧R≠[4,4]」は mu3R r=0 の
  キー {[5],[4,4]} と対比的 (DEF2-D10 では mu3n1 は 4∈R→par'(s)、
  mu3R はタイト分割 {[6],[5,4],[4,4,4]})。

抽出: census s=11..24 (7,199 族) → drill → bad=0 一発。

## 2. V4''' 電池: DEF1-D9 縦還元の完全 claim-only 化

def1d9 = mex{def1d8claim(s-1,A(X)) A子 (K3596),
def1d7claim(s-1,X∖1) B子 (K3597), 1^def2d9claim(s,X) C子 NEW}
が s=12..30 全 28,434 族で engine H(s-1,X,s-10) とも def1d9claim とも
0 不一致 → DEF1-D9 点の再構成から engine 依存が完全に消えた
(K3596+K3597+本法則の3法則が単一 mex で整合)。

## 検証

- census s=11..24: 7,199 bad=0 / OOS s=25..30: 21,291 bad=0
- far-OOS s=31..34: 37,644 bad=0 (1500族/chunk・chunk毎 fresh プロセス)
- V4''' s=12..30: 28,434 badEngine=0 badClaim=0
- TAMPER 24/24 検出
- 独立 Python xcheck (生再帰 Hraw + 法則独立ポート) s=11..34: 66,134 bad=0

## Status / NEXT

CLAIM (機械検証済み経験則), NOT a theorem。エンベロープ s<=34。
NEXT: DEF3-D10 点 H(s-3,X,s-13) の法則化 (census s=13..24 7,066 族 dump 済み、
値関数は par(s) に再反転 = deficit 偶奇で値関数が交替する観察) →
V5 電池 def2d10 = mex{def2d9claim A, def2d8claim B (K3601), 1^def3d10claim C}
で DEF2-D10 自身の縦還元の完全 claim-only 化。

11x11 空盤 UNKNOWN・verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS 判定は chain owner 専権・check.py/build.py 未実行
(scheduled task, PC 到達不可)。
