---
id: K2028
title: "命題C（センサス閉形式）と付値プロファイル: 95分岐117,170類の類数は積公式 #classes=∏_p S_p（2単位: D≡1 (mod 8) 常成立で r₂(j)=4 (j≤t−1)・1 (j=t)、S₂=4t+1; 奇単位 ℓ≠3: D≡9P² (mod ℓ^{2k}) 常成立で r_ℓ(j)=2・1、S_ℓ=2k+1; 3単位 e₃=2: r₃(j)=6・3・1、S₃=6k+4; core素数は幾何級数）、マージナル平坦性・σバランス n(j,+1)=n(j,−1)=r(j)/2・type閉形式（DEAD=r₃(0)·∏_{p≠3}S_p 等）が従属。補題K′（2進ロック全レベル: j₂∈[0,t] 任意のz類の全実現点で v₂(w)=v₂(r)=j₂ ちょうど、K2022補題Kのj=t−1特例を一般化）、系D₂（neutral 2レベル j₂=t は実現不能: ロックで v₂(s±)≥t+1 両側 ⟹ v₂(s⁺s⁻)≥2t+2 だがT1精確式 pq·s⁺s⁻=ε·2C²(w²+1) は 1+2t ちょうど、矛盾。奇単位の m=0 と対称でない: 2単位は m=1 で契約が残る）、補題K″+系P₂（決定2単位のblocked側は v₂=j₂+1 ちょうど・全レベル j₂∈[0,t−1] 一律証明、coveredは j₂≥1: 2t−j₂、j₂=0: 2t+1 ちょうど、K2012補題J 2単位版とK2022のsoft blocked=t が従属）、補題V/E（奇単位 ℓ≠3 は v_ℓ(w)=v_ℓ(r)=j ちょうど・blocked=j ちょうど・cov=2k−j+v_ℓ(w²+1)）、上界シャープン #neither軌道 ≤ 37,932（39,390から、Δ=1,458類=44分岐のj₂=t MIXED cap-hard類）"
kind: proposition
status: proved
topics: [circle-4, branch-structure, flip-dichotomy, quartet, pell-equation, neither]
aliases: [Proposition C census closed form, per-prime class-count product formula, Lemma K-prime all-level 2-adic lock, Corollary D2 neutral 2-level DEAD, Lemma K-double-prime mod-4 contract, Corollary P2 blocked-side exact profile, Lemma V odd-unit valuation lock, Lemma E blocked-side exact value, neither-orbit bound 39390 to 37932]
relations:
- type: depends_on
  target: K1994
  note: 分岐方程式 aL·w²−pq·r²=cL（実現点の厳密等式）と類モデル X=aL·w・g=gcd(X,r)・X/g≡z·(r/g) (mod M) が前提。T1恒等式 pq·s⁺s⁻=ε·2C²(w²+1) は分岐方程式に aL=9pq+ε2C² を代入して導出
- type: depends_on
  target: K2012
  note: 補題A/B（被覆深さ σ=±1 ⟹ ℓ^{2k−j} | 被覆側）・σ二分法（μ≡±1）・補題J（blocked側 < k）・系F″（cap-hard両側）・系I が前提
- type: depends_on
  target: K1996
  note: 3単位の e₃=2 スコープ・j=0 レベルのDEAD性（r₃(0) 類はすべてDEAD）・A′（決定レベル j≥1 で v₃(w)=j−1）が前提
- type: depends_on
  target: K1975
  note: 系T5（軌道は類を保存）が上界 #neither軌道 ≤ #類 の前提
- type: extends
  target: K2022
  note: 補題K（j=t−1 に限定した2進パリティロック）を補題K′として全レベル j₂∈[0,t] へ一般化し、系Mの上界 39,390 を系D₂で再精密化
- type: extends
  target: K1998
  note: 系H上界の再精密化: #neither軌道 ≤ 37,932（K2022による 44,254→39,390 の後、39,390→37,932）
artifacts:
- path: research/experiments/e10-census-closedform-20261210/scripts/e10_census_closedform.js
  role: verifier
  note: S12で命題C（積公式95/95・レベル予測1203/1203・構造95/95・マージナル1203・σバランス412セル・type閉形式475/475・ヒストグラム）、S13で補題K′/系P₂/補題V/Eの点レベル検証（2単位1,336点・奇単位1,532实例・DEAD₂点0）、S14で上界シャープンを機械検証
- path: research/experiments/e10-census-closedform-20261210/README.md
  role: derivation-record
---

# 命題C（センサス閉形式）・付値プロファイル・系D₂（K2028）

## 0. 設定

K2022§0の設定を引き継ぐ。分岐 (sign, p, q)、C = p ∓ q > 0、
gcd(C, pq) = 1、P = pq、aL = 9P + ε·2C²（ε=+1: pos、−1: neg）、
bL = P、cL = −ε·2C²、N′ = aL·cL、D = aL·bL = aL·pq。
実現点 (w, r) は分岐方程式（K1994）

  (E)   aL·w² − pq·r² = cL

を厳密に満たす。aL = 9pq + ε2C² を (E) に代入して整理すると

  9pq·w² + ε2C²·w² − pq·r² = −ε2C²
  ⟺ pq·(r² − 9w²) = ε·2C²·(w² + 1)

すなわち **T1恒等式**: s⁺ = r+3w、s⁻ = r−3w として

  (T1)   pq·s⁺·s⁻ = ε·2C²·(w²+1)

が成り立つ。特に任意の素数 q で
v_q(s⁺s⁻) = v_q(2C²) + v_q(w²+1) − v_q(pq) が精確に決まる。
z類 (g, z): g² | N′、M = |N′|/g²、z² ≡ D (mod M)。実現点の類は
X = aL·w、g = gcd(X, r)、X/g ≡ z·(r/g) (mod M)。レベル
j_p = v_p(g)、m_p = v_p(M) = V_p − 2j_p、V_p = v_p(N′)。
単位: 2単位（2^t‖C、V₂ = 1+2t、v₂(aL)=0）、奇単位 ℓ^k‖C
（ℓ≠3: v_ℓ(aL)=0、V_ℓ=2k; ℓ=3: e₃:=v₃(aL)=2 スコープ、V₃=2k+2）、
core素数（p^V‖aL、p∤pq、p∤C）。被覆機構はK2012（σ=+1 ⟹
ℓ^{2k−j} | s⁻、σ=−1 ⟹ ℓ^{2k−j} | s⁺、neutral は両側 ≥ k）、
3単位のDEADレベル j=0 と A′（j≥1 で v₃(w)=j−1）はK1996。

## 1. 補題K′（2進ロック・全レベル）

**補題K′.** pq奇数・2^t‖C（t ≥ 1）とし、z類 (g, z) の2レベルを
j₂ = v₂(g) ∈ [0, t] とする。このとき z は奇数であり、この類の任意の
実現点 (w, r) は v₂(w) = v₂(r) = j₂ ちょうど。

**証明.** m₂ = 1+2t−2j₂ ≥ 1、D は奇数（v₂(aL)=0、pq奇）なので
z² ≡ D (mod 2) から z奇数。契約 X₁ ≡ z·r₁ (mod M) を mod 2 で落とすと
z奇より X₁ ≡ r₁ (mod 2)。v₂(aL) = 0 より
min(v₂(X₁), v₂(r₁)) = min(v₂(w), v₂(r)) − j₂ = 0。両者が同じ偶奇で
最小値0なら両方奇数。よって v₂(X₁) = v₂(r₁) = 0、すなわち
v₂(w) = v₂(r) = j₂ ちょうど。□

K2022補題K は j₂ = t−1 の特例。t=1 の j₂=0 と j₂=1 の両方、および hard レベル j₂ ≤ t−2 も同じ契約
機構でロックする。

## 2. 系D₂（neutral 2レベル j₂=t はDEAD）

**系D₂.** pq奇数・2^t‖C（t ≥ 1）のとき、j₂ = t のz類は実現点を
持たない（どの軌道・点もこの類を実現しない）。

**証明.** 実現点が存在すると仮定する。補題K′より v₂(w) = v₂(r) = t、
すなわち w = 2^t·w₁、r = 2^t·r₁′ は w₁ 奇数（w偶、t ≥ 1）。
s± = 2^t(r₁′ ± 3w₁) で r₁′±3w₁ = 奇数±奇数 = 偶数なので
v₂(s⁺), v₂(s⁻) ≥ t+1、よって v₂(s⁺s⁻) ≥ 2t+2。一方 T1 より
v₂(s⁺s⁻) = 1+2t+v₂(w²+1)−v₂(pq) = 1+2t+0−0 = 1+2t
（w偶 ⟹ w²+1 奇、pq奇）。1+2t < 2t+2 で矛盾。□

奇単位のneutralレベル j=k では m=0 で単位の契約が消えて類が生き
残るのに対し、2単位は m=1 で契約が**残る**（(E)の2進部分）。この
非対称性（奇単位の m=0 と2単位の m=1）がneutral 2レベルを殺す。
95分岐では j₂=t に 6,054類があり、実現点は0点（K2029）。

## 3. 補題K″と系P₂（blocked側の精確プロファイル・一律証明）

**補題K″.** pq奇数・2^t‖C、決定2単位（j₂ ∈ [0, t−1]、σ ∈ {±1}
決定済み）のz類の任意の実現点で、契約 X₁ ≡ z·r₁ (mod M) に g を
掛けた aL·w ≡ z·r (mod 2^{1+2t−j₂}) を 2^{j₂} で割って mod 4 で
落とすと

  w₁ ≡ σ·3·r₁′ (mod 4)

（aL ≡ 9pq ≡ pq (mod 4)、z ≡ σ·3pq (mod 2^{2t−2j₂})、
2t−2j₂ ≥ 2、1+2t−2j₂ ≥ 3）。

**証明.** 補題K′より v₂(w) = v₂(r) = j₂。割った商の合同は
mod 2^{1+2t−2j₂}（1+2t−2j₂ ≥ 3）で成り立つ。aL = 9pq+ε2C² で
v₂(2C²) = 1+2t ≥ 3 より aL ≡ pq (mod 4)。σ決定（K2012）は
μ = z·(3pq)^{-1} mod 2^{2t−2j₂} の ±1 で、z ≡ σ·3pq
(mod 2^{2t−2j₂})。2t−2j₂ ≥ 2 より mod 4 まで読める。pq は
mod 4 可逆なので pq·w₁ ≡ σ·3pq·r₁′ (mod 4) から主張を得る。□

**系P₂.** 同設定で blocked側（σ=+1 なら s⁺、σ=−1 なら s⁻）は
v₂(blocked) = j₂+1 ちょうど（j₂ ∈ [0, t−1] 一律、j₂=0 を含む）。
covered側は j₂ ≥ 1 なら v₂ = 2t−j₂ ちょうど、j₂ = 0 なら
v₂ = 2t+1 ちょうど。

**証明.** σ=+1 とする（σ=−1 は w₁ ≡ −3r₁′ (mod 4) から同型）。
blocked = s⁺ = 2^{j₂}(r₁′+3w₁) で、補題K″より
r₁′+3w₁ ≡ r₁′+9r₁′ = 10r₁′ (mod 2^{j₂+2})…正確には
r₁′+3w₁ = 10r₁′ + 4k と書け、r₁′奇より 10r₁′+4k = 2(5r₁′+2k)、
5r₁′+2k奇。よって v₂(blocked) = j₂+1 ちょうど。covered側は
T1: v₂(s⁺s⁻) = j₂+1+v₂(cov) = 1+2t+v₂(w²+1)。j₂ ≥ 1 なら w偶で
v₂(w²+1)=0、v₂(cov) = 2t−j₂ ちょうど。j₂ = 0 なら w奇で
v₂(w²+1)=1、v₂(cov) = 2t+1 ちょうど。□

従属関係: j₂ ≤ t−2 なら blocked = j₂+1 ≤ t−1 < t = k は
K2012補題J 2単位版の hard性を与え、j₂ = t−1 なら blocked = t
はK2022が観測した soft 値そのもの。さらに covered側の付値は
被覆深さ（2単位: j₂ ≥ 1 で 2t−j₂、j₂ = 0 で 2t+1）にちょうど
一致し、T1総和 1+2t+v₂(w²+1) が blocked と covered に厳密に
配分される。すなわち両側の付値プロファイルが契約とT1だけで
完全に確定する。

## 4. 補題V・補題E（奇単位 ℓ≠3）

**補題V.** ℓ^k‖C、ℓ 奇素数、ℓ ≠ 3（よって v_ℓ(aL)=0、ℓ∤pq）、
決定レベル j ∈ [0, k−1] のz類の任意の実現点で
v_ℓ(w) = v_ℓ(r) = j ちょうど。

**証明.** m = 2k−2j ≥ 2、v_ℓ(D) = 0 より z² ≡ D (mod ℓ^m) の解 z は
ℓ単元。契約を mod ℓ で落とすと X₁ ≡ z·r₁ (mod ℓ)。ℓ | r₁ なら
ℓ | X₁（z単元）で min(v_ℓ(X₁), v_ℓ(r₁)) = 0 に矛盾。よって
ℓ∤r₁、ℓ∤X₁、v_ℓ(w) = v_ℓ(r) = j ちょうど。□

**補題E.** 同設定で、割った契約 aL·w₁ ≡ z·r₁′ (mod ℓ^{2k−2j}) を
mod ℓ で落とすと（aL ≡ 9pq、z ≡ σ·3pq (mod ℓ)）
r₁′ ≡ 3σ·w₁ (mod ℓ)。よって blocked側は
v_ℓ(blocked) = j ちょうど（σ=+1: r₁′+3w₁ ≡ 6w₁ ≢ 0 (mod ℓ)、
σ=−1: r₁′−3w₁ ≡ −6w₁ ≢ 0 (mod ℓ)、ℓ≠2,3、ℓ∤w₁）。
covered側は T1 より v_ℓ(cov) = 2k−j+v_ℓ(w²+1)。

K1996 A′ の3単位（v₃(w)=j−1・j≥1）と合わせ、全決定単位の
点レベル付値プロファイルが閉じた。

## 5. 命題C（センサス閉形式）

**命題C.** 分岐の類数は #classes = ∏_p S_p と素因数ごとの積に
分解し、各 S_p = Σ_{0 ≤ j ≤ ⌊V_p/2⌋} r_p(j)（r_p(j) = #z mod p^{m_p}、
z² ≡ D (mod p^{m_p})）は次の閉形式を持つ。

(i) **2単位**（2^t‖C、pq奇）: D = (pq)² + ε·2pq·C² ≡ 1 (mod 8)
（9(pq)² ≡ 1、v₂(2pqC²) ≥ 3）。よって j ≤ t−1（m ≥ 3）では
z²≡D (mod 2^m) の解数は4、j = t（m=1）では1。
r₂(j) = 4 (j ≤ t−1)、1 (j = t)、**S₂ = 4t+1**。

(ii) **奇単位 ℓ≠3**（ℓ^k‖C）: D = 9(pq)² + ε2pq·C² ≡ 9P²
(mod ℓ^{2k})（v_ℓ(2pqC²) = 2k）で明示的に平方。よって
j ≤ k−1（m ≥ 2）では解数2、j = k（m=0）では1。
r_ℓ(j) = 2 (j ≤ k−1)、1 (j = k)、**S_ℓ = 2k+1**。

(iii) **3単位**（e₃ = v₃(aL) = 2、3∤pq）: v₃(D) = 2、V₃ = 2k+2。
u := D/9 = (pq)² + ε2pq·3^{2k−2}(C/3^k)²。k ≥ 2 なら 2k−2 ≥ 2 で
u ≡ (pq)² ≡ 1 (mod 3) はQR。j ≤ k−1（m = 2k+2−2j ≥ 4）では
z = 3y、y² ≡ u (mod 3^{m−2}) の解 y が2個（ℓ=3、3∤u、Hensel）、
各 y から z ∈ {3y, 3y+3^{m−1}, 3y+2·3^{m−1}} の3リフト、計
r₃(j) = 6。j = k（m=2）では z² ≡ 0 (mod 9) で3解。j = k+1（m=0）
で1。**S₃ = 6k+4**。e₃=2 はスコープ条件（95分岐で全て成立、
計算確認）、r₃(j)=6 の導出には k ≥ 2 が必要（k=1 の3単位分岐は
95分岐中に存在しない、計算確認）。

(iv) **core素数** p（p^V‖aL、p∤pq、p∤C）: v_p(D) = V ≥ m（全
レベル）。z² ≡ 0 (mod p^m) ⟺ v_p(z) ≥ ⌈m/2⌉、解数
p^{m−⌈m/2⌉} = p^{⌊m/2⌋}。r_p(j) = p^{⌊(V−2j)/2⌋}、
**S_p = Σ_{i=0}^{⌊V/2⌋} p^i**（幾何級数）。C奇数分岐のcore p=2
も同じ式（pq偶、v₂(D) = v₂(aL)+v₂(pq) ≥ V）。

**積公式**はCRTによる類の分解（(j_p)_p と z_p mod p^{m_p} の直積）
から直ちに従う。

**帰結（全て積公式とレベル閉形式から従属）:**

(a) **平坦性**: 単位 p のレベル j における類マージナルは
r_p(j)·∏_{p′≠p}S_{p′} で、決定レベル上では j に依らない定数
（2単位は4、奇単位は2、3単位は6を掛ける）。

(b) **σバランス**: 決定セル (p, j) で n(j,+1) = n(j,−1) =
r_p(j)/2·∏_{p′≠p}S_{p′}。成分ごとの involution z_p → −z_p
（g 不変、他素数の合同・σ 不変、σ_p は μ→−μ で反転、不動点なし:
z_p ≢ −z_p (mod p^{m_p})）が全クラスに σ_p 同族の完全対応を与える。

(c) **type閉形式**: 各単位のσは自素数成分のみで決まり単位間で独立
（CRT）。'D' の唯一の発生源は3単位 j=0（K1996、r₃(0)=6 類すべて
DEAD）。decW_i = Σ_{決定j} r_i(j)/2（σ別重量）、neutral_i =
Σ_{neutral j} r_i(j)、K_other = ∏_{core} S_p とすると
DEAD = r₃(0)·∏_{p≠3}S_p、PURE0 = K_other·∏_i neutral_i、
PURE±1 = Σ_{∅≠S⊆units} K_other·∏_{i∈S} decW_i·∏_{i∉S} neutral_i、
MIXED = Σ_{S} (2^{|S|}−2)·(同じ積)。

(d) **j₂ヒストグラムの閉形式**: 2単位分岐のレベル j₂ の類数は
4·∏_{p≠2}S_p で決定レベル上一定。ゆえに level-0 総数 =
soft (j₂=t−1) 総数 = 24,216（95分岐、K2029）。

## 6. 上界のシャープン（系D₂帰結）

scooped分岐で neither 点の類は hard-neither MIXED 類（K2022系M）。
系D₂より j₂=t の類は実現不能なので、hardF″ のうち2単位が
neutral レベル j₂=t のMIXED cap-hard 類は軌道を実現できない:

  #neither軌道 ≤ #hardF″ − #(hardF″ ∩ j₂=t)。

95分岐では Δ = 1,458類（44分岐）、大域上界 **39,390 → 37,932**
（K2029）。pos(89,17) は不変（Δ=0）: 2単位がneutralのとき
σ混合を構成する奇単位が3²ただ1個では MIXED になれない。
また実現可能な類の個数も j₂=t の6,054類（全type）だけ減り、
live類 bound−DEAD は **79,196 → 73,142**。

## 7. エピステミック状態

- 補題K′・系D₂・補題K″・系P₂・補題V・補題E・命題C(i)(ii)(iv)・
  積公式・平坦性・σバランス・type閉形式・上界不等式は紙証明
  （proved）。前提: K1994（分岐方程式・類モデル）、K2012
  （被覆機構・σ二分法・系F″）、K1996（3単位DEAD・A′）、
  K1975（軌道の類不変性）。
- 命題C(iii) S₃=6k+4 は e₃=2・k≥2 の仮定の下の定理
  （スコープ条件）。95分岐では3単位は全て e₃=2・k≥2（k=1 は不在、
  いずれも計算確認、K2029）。
- 数値（Δ=1,458、37,932、73,142、24,216、6,054、ヒストグラム、
  点レベル検証）は e10キットによる95分岐有限計算（K2029）。
- #neither軌道 ≤ 37,932 は類個数の上界であり大域neither自由の証明
  ではない。実現判定は長期レーン。
- 11×11空盤はUNKNOWN（消費しない）。verdicts不消費。
  WIN/LOSS裁定はchain ownerのみ。
