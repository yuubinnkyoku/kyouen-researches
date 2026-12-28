---
id: K3599
title: "DEF2-D10 法則 (deficit-2 D10 点 H(s-2,X,s-12), s=sum(X)>=12, kappa=1) の完全クラス法則: 値関数は DEF1 系の par(s) と反転した par'(s)=2 if s 奇 else 0、ones→par'(s)、m1 は m=2→0・m=4→1 が s 非依存の定数で他は r∈{0,2,4}→0・r∈{1,3}→1・r>=5→par'(s)、p2 は j=3→1 が定数で他は r∈{0,2,4}→0・r=1→1・r=3→2・r>=5→par'(s)、p3 は r∈{0,4}→0・r=3→1・他 par'(s)、r>=5 の一様テールは [3,2,1^r] ただ1族の例外 (→1) を除き全クラス par'(s)、mu5 r=0 は (s 奇∧mn=5)→2・他 0、mu4 r=0 は n4=1→1・R=[5]→1・[4,4,4]→1・他 par'(s)、mu3n1 r=0 は 4∈R→par'(s)・他 1 (例外 [5,4,3]→1)、mu3R r=0 は R∈{[6],[5,4],[4,4,4]} (sum(R)=3|R|+3 のタイト分割)→par'(s)・他 0、mu2 の r∈{0,1,2} は (sig,j,mn) 表 (sig0: j=1 で mn=3→(0,2,1)/mn=4→(0,0,1)/mn>=5→(1,0,1), j>=2→(0,1,0); sig1: j=1 で mn=3→(0,0,1)/mn=4→(2,0,1)/mn>=5→(1,0,1), j=2→(0,1,2), j>=3→(2,1,2)) に R=[4,3]/[3,3,3]/[5]/[3] の有限例外キー。V3'''' 電池で DEF1-D10 縦還元が完全 claim-only 化 (def1d10 = mex{def1d9claim A子, def1d8claim B子, 1^def2d10claim C子 NEW}, s=12..30 全 28,434 族で engine・def1d10claim 両方と 0 不一致)"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "DEF2-D10 LAW + V3'''' (2026-12-28 0330z fast lane): deficit-2 D10 点 H(s-2,X,s-12) (s=sum(X)>=12, kappa=1) に完全クラス法則が存在する。分類は K3593..K3597 と同一 (r=#1s, Y=X∖1s, mu=min(Y), R=Y∖{2}, j=#2s, mn=min(R), sig=sum(R)偶奇, n3=#3s, n4=#4s)。値関数は par'(s)=2 if s 奇 else 0 (DEF1 系 par(s) の反転)。規則: (a) ones→par'(s)。(b) m1 [m]: m=2→0, m=4→1 (いずれも s 非依存定数), 他は r∈{0,2,4}→0, r∈{1,3}→1, r>=5→par'(s)。(c) p2: j=3→1 (定数), 他は r∈{0,2,4}→0, r=1→1, r=3→2, r>=5→par'(s)。(d) p3: r∈{0,4}→0, r=3→1, 他 par'(s)。(e) r>=5 一様テール: [3,2,1^r] (R=[3], j=1)→1 のみ例外で他は全クラス par'(s)。(f) mu5: r=0→(s奇∧mn=5)?2:0, r∈{1,3}→1, r∈{2,4}→0。(g) mu4: r=0→n4=1?1:(R=[5]?1:([4,4,4]?1:par'(s))), r=1→par'(s), r=3→1, r∈{2,4}→0。(h) mu3n1: r=0→[5,4,3]→1, 他 4∈R?par'(s):1; r=1→0; r=2→par'(s); r=3→1; r=4→0。(i) mu3R: r=0→R∈{[6],[5,4],[4,4,4]}?par'(s):0 (これらは sum(R)=3|R|+3・部品>=4 のタイト分割で |R|<=3 の全列挙), r=1→(R=[4]∧n3>=4)?0:par'(s), r=2→par'(s), r=3→1, r=4→0。(j) mu2: r=3→par'(s), r=4→0, r∈{0,1,2} は (sig,j,mn) 表 + 有限例外キー (r=1: R=[4,3]/[3,3,3]→0, R=[5]→0 (j>=3); r=2: R=[3] j>=4→1)。VERIFICATION: census s=12..24 (7,143) + OOS s=25..30 (21,291) = 28,434 族 engine bad=0; V3'''' 電池 s=12..30 (28,434) で DEF1-D10 縦還元 (A子 def1d9claim K3594, B子 def1d8claim K3596, C子 1^def2d10claim NEW) が engine・K3593 def1d10claim 両方と 0 不一致 → DEF1-D10 縦還元が完全 claim-only 化、D10 レーンの engine 依存終息; TAMPER 22/22 検出; 独立 Python xcheck (生再帰) 28,434 族 0 bad。STATUS: 全称定理ではなく機械検証済み予想 (エンベロープ s<=30, far-OOS は OOM で未実施)。NEXT: far-OOS s=31..34 チャンク化、DEF2-D9/DEF2-D8 点の法則化 (DEF2-D10 自身の縦還元)。"
---

# DEF2-D10 法則 + DEF1-D10 縦還元の完全 claim-only 化

K3598 の NEXT「DEF2-D10 点 H(s-2,X,s-12) の法則化 (C子)」をクローズした
(0330z fast lane)。kit: `research/experiments/def2-d10-law-0330z-20261228/`。

## 1. DEF2-D10 法則 (claims_def2d10.js)

deficit-2 D10 点 H(s-2,X,s-12) の完全クラス法則。値関数は par'(s)=2*(s%2)
で DEF1 系の par(s) から反転。構造的特徴:
- m1 の m=2/m=4、p2 の j=3 が s 非依存の定数 (D8/D9 にあった par 混在なし)
- r>=5 テールは [3,2,1^r] 1族の例外を除き全クラス par'(s) に統一
- mu2 の r<=2 表が (sig,j,mn) に圧縮 (D10 の 3-ベクトルより単純)
- mu3R r=0 の例外キー {[6],[5,4],[4,4,4]} は sum(R)=3|R|+3 (部品>=4) の
  タイト分割として特徴づけられる

抽出: census s=12..24 (7,143 族) のクラス×r タブレーション →
drill (例外構造検索) → 73 bad → 4修正 → bad=0 一発。

## 2. V3'''' 電池: DEF1-D10 縦還元の完全 claim-only 化

def1d10 = mex{def1d9claim(s-1,A(X)) A子 (K3594/本レーン再導出),
def1d8claim(s-1,X∖1) B子 (K3596), 1^def2d10claim(s,X) C子 NEW}
が s=12..30 全 28,434 族で engine H(s-1,X,s-11) とも K3593 の
def1d10claim とも 0 不一致。

→ K3593・K3594・K3596・本法則の4法則が単一 mex で整合し、
DEF1-D10 点の再構成から engine 依存が完全に消えた。

## 検証

- census s=12..24: 7,143 bad=0
- OOS s=25..30: 21,291 bad=0
- V3'''' s=12..30: 28,434 badEngine=0 badClaim=0
- TAMPER 22/22 検出
- 独立 Python xcheck (生再帰 Hraw + 法則独立ポート) s=12..30: 28,434 bad=0

## Status / NEXT

CLAIM (機械検証済み経験則), NOT a theorem。エンベロープ s<=30。
NEXT: far-OOS s=31..34 (チャンク分割)、DEF2-D9/DEF2-D8 点の法則化 →
DEF2-D10 自身の縦還元。

11x11 空盤 UNKNOWN・verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS 判定は chain owner 専権・check.py/build.py 未実行
(scheduled task, PC 到達不可)。
