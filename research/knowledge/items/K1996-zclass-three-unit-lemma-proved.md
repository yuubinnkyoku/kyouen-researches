---
id: K1996
title: "z類パターン決定・完結編: 補題A'（ℓ=3単位、3^k‖C・k≥1・3∤pq）で z のみから σ ∈ {±1} が一意決定（dichotomy、被覆深さ 3^{2k−j}、ブロック側付値 j ちょうど）、j = v₃(g) ≥ 1 が常に成り立つため j=0 の列挙類はすべて実現不能（DEAD）、3単位は非neutralなら常にhard、pq偶数の2単位はvacuous（gcd(C,pq)=1 ⟹ 2|pq なら 2∤C）。よって95候補分岐はすべてscoopedで系Dが全分岐に適用可能（系D'）"
kind: proposition
status: proved
topics: [circle-4, branch-structure, flip-dichotomy, quartet, pell-equation, neither]
aliases: [Lemma A-prime three-unit, three-adic pattern determination, DEAD class unrealizability, Corollary D-prime all-scooped, pq-even two-unit vacuous]
relations:
- type: extends
  target: K1994
  note: K1994 §6の残課題①（ℓ=3単位・pq偶数2単位のパターン決定）を閉じる。補題A'は補題Aと同一の判定式 σ=+1 ⟺ z ≡ +3pq (mod 3^{2k−2j}) を持ち、系Dが全95候補分岐に適用可能になる（系D'）。3単位はsoftケースなし（w² ≡ −1 (mod 3) は不可解）で系Eが強化される
- type: related
  target: K1978
  note: K1978のパターン分解（β ≡ ±3 (mod u)）のうち3単位の側が決定補題を持った。残る未決定はなし（95候補分岐の全単位が補題A/A'/Bのスコープ内）
- type: related
  target: K1993
  note: e4のz類上界は「実現類数の上界」から「#MIXED類」へ全95分岐で精密化可能になる。j=0類の除去（DEAD）で boundLive = bound − #DEAD が実現可能類の上界になる
artifacts:
- path: research/experiments/e6-zclass-three-unit-20261209/scripts/e6_zclass_three_unit.js
  role: verifier
  note: 補題A'の全数値的側面（3|r・付値和=2k・k=1 neutral・dichotomy 0失敗・被覆深さ3^{2k−j}ちょうど・ブロック側jちょうど・j=0類のDEAD化）を95分岐・117,170類・2,772点（補題A'点検査2,300件）で機械検証。TOTAL_BAD=0、決定論的、2回実行byte-identical
- path: research/experiments/e6-zclass-three-unit-20261209/README.md
  role: derivation-record
---

# 補題A'（ℓ=3単位）と系D'（全95分岐scooped）（K1996）

## 0. 設定と記号

K1994の設定を引き継ぐ。分岐 (sign, p, q)、C = p ∓ q > 0、gcd(C, pq) = 1、
aL = 9pq ± 2C²、cL = ∓2C²、Δ' = aL·pq、|N'| = 2aL·C²。
点 (w, r): aLw² − pq·r² = cL、X := aLw、X² − Δ'r² = N'。
z類 (g, z): g = gcd(X, r)、M = |N'|/g²、z ≡ (X/g)(r/g)⁻¹ (mod M)。
s⁺ := r + 3w、s⁻ := r − 3w。基本合同式 (0.3): aL ≡ 9pq (mod d) (∀ d | 2C²)、
(0.4): pq·s⁺s⁻ = ±2C²(w² + 1)。

**本項で扱う単位**: 3^k ‖ C（k ≥ 1）。gcd(C, pq) = 1 より 3 ∤ pq（3 | C なら）、
したがって 3 ∤ 6pq。e := v₃(aL) とおく。aL = 9pq ± 2·3^{2k}C₁²
（C = 3^k C₁、3 ∤ C₁）なので:

- k ≥ 2: aL = 9(pq ± 2·3^{2k−2}C₁²) で括弧内 ≡ pq ≢ 0 (mod 3)、よって
  **e = 2 ちょうど**。
- k = 1: aL = 9(pq ± 2C₁²) で e ≥ 2（括弧内が3の倍数になり得る）。

v₃(|N'|) = e + 2k ≥ 2 + 2k。機械確認: 95候補分岐で 3 | C となる全分岐が
e ≥ 2、かつ k ≥ 2 では e = 2 を満たす（e6 S2、0失敗）。

## 1. 補題A'（ℓ=3単位のパターン決定）

**補題A'.** 3^k ‖ C（k ≥ 1）、3 ∤ pq とする。任意の分岐上の点 (w, r) に対し、
a := v₃(s⁺)、b := v₃(s⁻)、j := v₃(g) とおくと:

(i) **v₃(w² + 1) = 0 かつ a + b = 2k ちょうど**。
(ii) **3 | r かつ 3 | g（j ≥ 1）常に**。よって j = 0 のz類は実現不能。
(iii) k = 1: (a, b) = (1, 1) で3単位は**常にneutral**。
(iv) k ≥ 2: neutral ⟺ j ≥ k ⟺ (a, b) = (k, k)。非neutral ⟺ a ≠ b で、
このとき j = min(a, b) ∈ [1, k−1]、**ブロック側の付値は j ちょうど**、
**被覆側の付値は 2k − j ちょうど**。
(v) **dichotomy（補題Aと同一の判定式）**: k ≥ 2・非neutralのとき
（j ∈ [1, k−1]）、z から σ ∈ {+1, −1} が一意に決まる:

  σ = +1（s⁺ がブロック、s⁻ が被覆）⟺ z ≡ +3pq (mod 3^{2k−2j})
  σ = −1（s⁻ がブロック、s⁺ が被覆）⟺ z ≡ −3pq (mod 3^{2k−2j})

(vi) **列挙類側のdichotomy保証**: v₃(g) ∈ [1, k−1] を満たす列挙z類はすべて
v₃(z) = 1 ちょうどで、z ≡ ±3pq (mod 3^{2k−2j}) がちょうど一方成立する
（dichotomy失敗は存在しない）。

**証明.**

(i) w² ≡ 0, 1 (mod 3) ゆえ w² + 1 ≡ 1, 2 (mod 3)、v₃(w² + 1) = 0。
(0.4) と 3 ∤ pq より v₃(s⁺) + v₃(s⁻) = v₃(±2C²) + v₃(w² + 1) = 2k。□

(ii) a + b = 2k ≥ 2。(a, b) ≠ (0, 0) なので以下の場合分けで min(a, b) ≥ 1:
a ≠ b なら v₃(s⁺ − s⁻) = min(a, b)（付値の基本性質）で、s⁺ − s⁻ = 6w より
min(a, b) = 1 + v₃(w) ≥ 1。a = b なら a = b = k ≥ 1。
よって r = (s⁺ + s⁻)/2 は v₃(r) ≥ min(a, b) ≥ 1、すなわち **3 | r**。
また v₃(X) = e + v₃(w) ≥ 2 ≥ 1 なので
j = v₃(g) = min(v₃(X), v₃(r)) ≥ 1、すなわち **3 | g**。□
（系: j = 0 の列挙類 (g, z) は実現点を持たない。DEAD。）

(iii) k = 1: a + b = 2 と min(a, b) ≥ 1 より (a, b) = (1, 1)。
3^1 | s⁺ かつ 3^1 | s⁻ で3単位（3^1‖C）はneutral。□

(iv) k ≥ 2（e = 2 ちょうど）。neutral ⟺ 3^k | s⁺ かつ 3^k | s⁻ ⟺ a ≥ k かつ
b ≥ k ⟺ (a, b) = (k, k)（a + b = 2k）。非neutral ⟺ a ≠ b。

非neutralのとき: WLOG a < b とする。v₃(r) = v₃((s⁺+s⁻)/2) = min(a, b) = a
（a ≠ b なので s⁺ + s⁻ の付値は min ちょうど、2での除算は3付値を変えない）。
また s⁺ − r = 3w で v₃(s⁺) = v₃(r) = a なので v₃(3w) ≥ a、すなわち
v₃(w) ≥ a − 1、v₃(X) = 2 + v₃(w) ≥ a + 1 > a。
よって j = min(v₃(X), v₃(r)) = a = min(a, b)。
min(a, b) ≥ 1（(ii)）と max(a, b) = 2k − min(a, b) ≤ 2k − 1 より
j ∈ [1, k−1]。ブロック側（付値 min(a, b) = j の側）の付値は j ちょうど、
被覆側は a + b − j = 2k − j ちょうど。□

neutral ⟺ j ≥ k の確認: j ≥ k なら v₃(r) ≥ k、ここで a ≠ b とすると
v₃(r) = min(a, b) ≥ k から a + b > 2k で(i)に矛盾。ゆえ a = b = k でneutral。
逆に neutral なら v₃(r) ≥ k、v₃(6w) = v₃(s⁺ − s⁻) ≥ k から v₃(X) ≥ k + 1、
j ≥ k。□

(v) k ≥ 2・非neutral（j ∈ [1, k−1]）。(iv)より v₃(w) = j − 1 ちょうど
（1 + v₃(w) = v₃(6w) = v₃(s⁺ − s⁻) = min(a, b) = j）なので
w = 3^{j−1}w₁（3 ∤ w₁）、r = 3^j r̃（3 ∤ r̃）と書ける。
z ≡ X₁r₁⁻¹ (mod M)（K1994 (0.2)）、v₃(M) = e + 2k − 2j = 2k + 2 − 2j ≥
2k − 2j + 2 なので、3^{2k−2j} までの情報が得られる:

  z ≡ (aL/3)·w₁·r̃⁻¹  (mod 3^{2k−2j})

（導出: X₁ = X/g = aL·3^{j−1}w₁/(3^j g') = (aL/3)w₁/g'、r₁ = r̃/g'
（g = 3^j g'、3 ∤ g'）で g' がキャンセル。）

s⁻ が被覆側（a = j < b）のとき s⁻ = 3^j(r̃ − w₁) で v₃(s⁻) = 2k − j
ちょうど((iv))なので v₃(r̃ − w₁) = 2k − 2j、すなわち
r̃ ≡ w₁ (mod 3^{2k−2j})。よって w₁r̃⁻¹ ≡ 1 (mod 3^{2k−2j})（3 ∤ r̃）で

  z ≡ aL/3 ≡ 3pq + (aL/3 − 3pq)  (mod 3^{2k−2j}).

aL/3 − 3pq = (aL − 9pq)/3 = ±2C²/3 は v₃ = 2k − 1 ≥ 2k − 2j（j ≥ 1）なので

  **s⁻ 被覆（σ = +1）⟹ z ≡ +3pq (mod 3^{2k−2j})**.

対称的に s⁺ 被覆（σ = −1）⟹ z ≡ −3pq (mod 3^{2k−2j})。
2k − 2j ≥ 2 > 1 = v₃(6pq) なので ±3pq は 3^{2k−2j} を法として相異なる。
(iv)より実現点の3単位は必ず σ ∈ {+1, −1} に決まるので、これが
dichotomy（ちょうど一方）を与える。□

(vi) 列挙類 (g, z)（z² ≡ Δ' (mod M)）で v₃(g) = j ∈ [1, k−1] のとき:
v₃(M) = 2k + 2 − 2j ≥ 4 > 2 = v₃(Δ') なので、z² ≡ Δ' (mod 3^{v₃(M)}) から
v₃(z²) = v₃(Δ') = 2（v₃(z² − Δ') ≥ v₃(M) > v₃(Δ') なら付値は Δ' 側に一致）、
**v₃(z) = 1 ちょうど**。Z := z/3 とおくと z²/9 ≡ Δ'/9 (mod 3^{2k−2j})
（v₃(M) ≥ 2k − 2j + 2 なので9で割れる）。ここで
aL/9 ≡ pq (mod 3^{2k−2})（(0.3) を d = 3^{2k} で使い9で割る）なので
Δ'/9 = (aL/9)pq ≡ p²q² (mod 3^{2k−2})、特に (mod 3^{2k−2j})（j ≥ 1）でも
Z² ≡ p²q² (mod 3^{2k−2j})。(Z − pq)(Z + pq) ≡ 0 で gcd の3成分は
3 ∤ 2pq より自明、素数冪 3^{2k−2j} はちょうど一方を割る:
Z ≡ ±pq (mod 3^{2k−2j})、すなわち z ≡ ±3pq (mod 3^{2k−2j}) が
**ちょうど一方成立**。□

（(v)と(vi)の対応: (v)は実現点のクラスに対し σ と z の合同を結び、
(vi)は列挙の段階でdichotomy失敗クラスが存在しないことを保証する。
e6では両方が機械検証されている: S4 dichotomy 0失敗、
S3/S6/S7 の実点検査で σ・被覆深さ・ブロック付値の一致を 1,872+324+104 点で確認。）

## 2. pq偶数の2単位はvacuous

**補題.** gcd(C, pq) = 1 かつ 2 | pq なら 2 ∤ C、よって2単位（2^t ‖ C,
t ≥ 1）は存在しない。

**証明.** 2 | pq と 2 | C なら 2 | gcd(C, pq) = 1、矛盾。□

よって補題A（ℓ ≠ 2, 3 の奇単位）・補題A'（ℓ = 3）・補題B（2単位・pq奇数）
で**全単位がカバーされ**、95候補分岐はすべてscoopedになる
（e6 S2: scooped 95/95、pq偶数かつ2 | C の分岐は0個と機械確認）。

## 3. 3単位のhard性（系Eの強化）

**系E'.** 3単位（3^k ‖ C、k ≥ 1）は非neutralなら常にhard
（σ 側と逆側の s± が 3^k で割り切れることはない）。

**証明.** 非neutralならブロック側の付値は j ≤ k − 1 < k ちょうど((iv))。
ℓ ≠ 3 の奇単位と違い soft ケース（w² ≡ −1 (mod ℓ^k) による脱出）は
w² ≡ −1 (mod 3) が不可解なため存在しない。□

## 4. 系D'（neither軌道上界、全95分岐）

**系D'.** 95候補分岐はすべてscoopedなので、各分岐で neither点の類は
MIXEDであり、**#neither軌道 ≤ #MIXED類 ≤ bound − #DEAD類（boundLive）**。

**証明.** K1994系Dの議論がそのまま適用可能（scooped性は本項で全分岐に拡大）。
j = 0 のz類は実現不能（補題A'(ii)）なので実現類は DEAD ∪ (bound − DEAD)
の後者に含まれ、neither類はMIXEDに限る。□

## 5. スコープの完了と残課題

- 95候補分岐の全単位が補題A/A'/Bのスコープ内になった。**未決定単位はもうない**。
- MIXED類の実現可能性（= neither軌道の存在）は本項では解決しない。
  実現判定（形式類群・主性判定）は長期レーン。hard-neither類は
  「実現 ⟺ neither」（K1994系F、3単位を含む分岐でもE'により成立）。
- 3単位を含む分岐では #MIXED < e5 のMIXED+OPEN 台帳から変化しうる
  （e5-MIXED類の一部がDEAD化し、e5-OPEN類の一部がMIXED化する。
  正味は分岐ごとに異なる。台帳はK1997）。

## 6. エピステミック状態

- 本項の補題A'・系D'/E'は紙証明（proved）。数値的な側面（前提の確認、
  点・類レベルの検査）はe6キットによる機械検証（computed、K1997）。
- 11×11空盤の大域neither自由性はUNKNOWNのまま。verdicts不消費。
  WIN/LOSS裁定はchain ownerのみ。
