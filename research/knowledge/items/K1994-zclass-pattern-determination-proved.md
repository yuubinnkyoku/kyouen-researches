---
id: K1994
title: "z類パターン決定: 補題A（奇単位 ℓ≠3）・補題B（2単位 t≥1・pq奇）で z のみから σ ∈ {±1} が一意決定（dichotomy、被覆深さ ℓ^{2k−j}）、軌道類不変性命題（ε'作用が (g,z) を保存、実現類⟷軌道は全単射）、系D（scooped分岐で neither軌道数 ≤ #MIXED類）、系E/F（hard/soft、hard-neither類: 実現されれば必ずneither）。スコープ外は ℓ=3 単位と pq偶数の2単位"
kind: proposition
status: proved
topics: [circle-4, branch-structure, flip-dichotomy, quartet, pell-equation, neither]
aliases: [z-class pattern determination, Lemma A odd unit, Lemma B two-unit, orbit-class invariance, neither orbit bound, hard-neither class]
relations:
- type: extends
  target: K1992
  note: K1992のz類 (g,z) の構造を単位ごとのパターン決定に精緻化。系DはK1992補題4（同類→同軌道）と本項の不変性命題（同軌道→同類）を併用して #neither軌道 ≤ #MIXED類 を得る
- type: extends
  target: K1978
  note: K1978のパターン分解（β ≡ ±3 (mod u)）のz側対応物。σ = +1 ⟺ β ≡ +3 (mod ℓ^k) 方向の単位寄与。mixed パターンのz側表現がMIXED類
- type: related
  target: K1993
  note: e4のz類上界（Σ_g Z(|N'|/g²)）は本項により「実現類の個数の上界」から #MIXED類（scooped分岐）へ精密化。4目標分岐で27→6
- type: related
  target: K2012
  note: 系Eのsoft分類2件（j=0・ℓ≡1 mod 4、t=2・j=0）はK2012補題Jにより正誤（いずれも常にhard）。系FはK2012系F″へ一般化され、系E基準のhard計数はcap基準の下界だった
artifacts:
- path: research/experiments/e5-zclass-pattern-20261209/scripts/e5_zclass_pattern.js
  role: verifier
  note: S0ピン→S4全クラス列挙（素数冪解列挙+CRT、countPP照合19,721件、bound照合95/95、dichotomy全類検査）→S5-S7補題検証→S8目標台帳→S9サマリ。TOTAL_BAD=0、決定論的、2回実行byte-identical
- path: research/experiments/e5-zclass-pattern-20261209/README.md
  role: derivation-record
---

# z類パターン決定と軌道類不変性（K1994）

## 0. 記号と前提

K1992の設定を引き継ぐ。分岐 (sign, p, q)（p, q > 0、gcd(p,q)=1）:
C = p−q (pos) / p+q (neg) とおく（本項では C > 0 として式展開する。
符号は本質でない）。gcd(C, pq) = 1（分岐表110の全分岐で機械確認済み）。

- aL = 9pq + 2C² (pos) / 9pq − 2C² (neg) > 0
- cL = −2C² (pos) / +2C² (neg)
- Δ' = aL·pq > 0、N' = aL·cL、|N'| = 2aL·C²

点 (w, r) ∈ 分岐: aLw² − pq·r² = cL。X := aLw とおくと

  X² − Δ'r² = aL²w² − aL·pq·r² = aL(aLw² − pq·r²) = aL·cL = N'.   (0.1)

**z類** (g, z): g := gcd(X, r)、X = gX₁、r = gr₁（gcd(X₁, r₁) = 1）、
M := |N'|/g²（g² | N' は (0.1) から）、
z := X₁·r₁⁻¹ mod M。ただし gcd(r₁, M) = 1（p | r₁ かつ p | M なら
p | X₁² = ±M + Δ'r₁² となり p | gcd(X₁, r₁) に矛盾）。このとき

  z² ≡ Δ' (mod M),   X₁ ≡ z·r₁ (mod M).   (0.2)

（2つ目は X₁ − z·r₁ = (X − zr)/g と X − zr = X₁·g − z·r₁·g ≡ 0 (mod gM)
から。）

**単位**: C の素因数分解 C = ∏ ℓ^k（2^t を含む）の各素数冪 ℓ^k、2^t を
単位と呼ぶ（K1978と同じ）。s⁺ := r + 3w、s⁻ := r − 3w。
点のクラス: main ⟺ C | s⁺、flip ⟺ C | s⁻、both、neither。

基本合同式（繰り返し使う）:

  aL − 9pq = ±2C²  ゆえ  aL ≡ 9pq (mod d)  (∀ d | 2C²).   (0.3)

  pq·s⁺s⁻ = pq(r² − 9w²) = (aL − 9pq)w² − cL = ±2C²(w² + 1).   (0.4)

## 1. 補題A（奇単位、ℓ ≠ 2, 3）

**補題A.** ℓ^k ‖ C（ちょうどk乗）、ℓ 奇素数、ℓ ≠ 3 とする。
このとき ℓ ∤ 6pq、v_ℓ(aL) = 0、v_ℓ(|N'|) = 2k であり、
任意の点 (w, r) に対し j := v_ℓ(g) ≤ k が成り立ち、
(a) j = k なら ℓ^k | s⁺ かつ ℓ^k | s⁻（neutral）。
(b) j < k なら、z の合同类から σ ∈ {+1, −1} が一意に決まり
（dichotomy: ちょうど一方が成立）:

  σ = +1 ⟺ z ≡ 3pq (mod ℓ^{2k−2j})   （このとき ℓ^{2k−j} | s⁻）
  σ = −1 ⟺ z ≡ −3pq (mod ℓ^{2k−2j})  （このとき ℓ^{2k−j} | s⁺）.

**証明.** ℓ | C と gcd(C, pq) = 1 より ℓ ∤ pq、ℓ ≠ 3 より ℓ ∤ 6pq。
(0.3) で d = ℓ をとると aL ≡ 9pq ≢ 0 (mod ℓ)、よって v_ℓ(aL) = 0、
v_ℓ(|N'|) = v_ℓ(aL) + v_ℓ(2C²) = 2k。g² | |N'| より 2j ≤ 2k、すなわち j ≤ k。

(a) j = k のとき: v_ℓ(X) = v_ℓ(aL) + v_ℓ(w) = v_ℓ(w) ≥ j = k なので
ℓ^k | w、また ℓ^k | r。s± = r ± 3w で ℓ^k | r、ℓ^k | 3w（ℓ ≠ 3、ℓ^k | w）
ゆえ ℓ^k | s±。□（a）

(b) j < k のとき。v_ℓ(w) ≥ j、v_ℓ(r) ≥ j（j = min(v_ℓ(X), v_ℓ(r) =
min(v_ℓ(w), v_ℓ(r))）なので w = ℓ^j w₁、r = ℓ^j r₁ と書ける。

*dichotomy.* v_ℓ(M) = 2k − 2j ≥ 2。(0.2) より z² ≡ Δ' (mod ℓ^{2k−2j})。
(0.3) で d = ℓ^{2k} をとると Δ' = aL·pq ≡ 9p²q² (mod ℓ^{2k})、
特に (mod ℓ^{2k−2j}) でも同様。ゆえ

  (z − 3pq)(z + 3pq) ≡ 0 (mod ℓ^{2k−2j}).

gcd(z − 3pq, z + 3pq) | 6pq であり ℓ ∤ 6pq なので、ℓ^{2k−2j}（素数冪）は
ちょうど一方の因子を割り切る。σ をその符号として定義する。■

*被覆側と深さ.* (0.2) の X − zr ≡ 0 (mod |N'|/g)（(0.2) の2番目の式を
g倍したもの。v_ℓ(|N'|/g) = 2k − j）に w = ℓ^j w₁、r = ℓ^j r₁ を代入:

  ℓ^j(aL w₁ − z r₁) ≡ 0 (mod ℓ^{2k−j}) ⟺ aL w₁ ≡ z r₁ (mod ℓ^{2k−2j}).

(0.3)（d = ℓ^{2k−2j} | ℓ^{2k}）で aL ≡ 9pq を代入して 9pq·w₁ ≡ z·r₁。
σ = +1 のとき z = 3pq + ℓ^{2k−2j}m なので

  3pq(3w₁ − r₁) ≡ ℓ^{2k−2j}·m·r₁ ≡ 0 (mod ℓ^{2k−2j}).

ℓ ∤ 3pq より r₁ ≡ 3w₁ (mod ℓ^{2k−2j})。s⁻ = ℓ^j(r₁ − 3w₁) ゆえ
v_ℓ(s⁻) ≥ j + (2k − 2j) = 2k − j ≥ k + 1（j ≤ k−1）。σ = −1 も
対称（z = −3pq + ℓ^{2k−2j}m とおき s⁺ を見る）。□

## 2. 補題B（2単位、t ≥ 1、pq 奇数）

**補題B.** 2^t ‖ C（t ≥ 1）、pq 奇数とする。このとき v₂(aL) = 0
（9pq 奇数、2C² 偶数）、v₂(|N'|) = 1 + 2t であり、任意の点に対し
j := v₂(g) ≤ t が成り立ち、
(a) j = t なら 2^t | s⁺ かつ 2^t | s⁻（neutral）。
(b) j < t なら μ := z·(3pq)⁻¹ mod 2^{1+2t−2j} とおくと
μ² ≡ 1 (mod 2^{1+2t−2j})（z は奇数）で、
μ ≡ ±1 (mod 2^{2t−2j}) がちょうど一方成立し、

  σ = +1 ⟺ μ ≡ 1 (mod 2^{2t−2j})   （このとき 2^{2t−j} | s⁻）
  σ = −1 ⟺ μ ≡ −1 (mod 2^{2t−2j})  （このとき 2^{2t−j} | s⁺）.

**証明.** pq 奇数より v₂(aL) = v₂(9pq ± 2C²) = 0（奇 ± 偶 = 奇）、
v₂(|N'|) = 1 + 2t。g² | |N'| より 2j ≤ 1 + 2t、すなわち j ≤ t。
j = min(v₂(w), v₂(r))（v₂(aL) = 0）。

(a) j = t: 2^t | w, r ゆえ 2^t | s±。□

(b) j < t: v₂(M) = 1 + 2t − 2j ≥ 3。(0.2) より z² ≡ Δ' (mod 2^{1+2t−2j})。
(0.3) で d = 2^{1+2t}（v₂(2C²) = 1 + 2t）をとり Δ' ≡ 9p²q² (mod 2^{1+2t})。
z² ≡ 9p²q² (mod 2^{1+2t−2j}) で z は奇数。μ := z(3pq)⁻¹ は
μ² ≡ 1 (mod 2^{1+2t−2j}) を満たし、この合同方程式（mod 2^m, m ≥ 3）の
解はちょうど {±1, ±(1 + 2^{2t−2j})}（mod 2^{1+2t−2j}）なので、
μ (mod 2^{2t−2j}) ∈ {1, −1} はちょうど一方（2^{2t−2j} ≥ 2 で ±1 は
2^{2t−2j} を法として相異なる）。■

被覆側: X − zr ≡ 0 (mod 2^{1+2t−j}) に w = 2^j w₁、r = 2^j r₁ を代入し
aL ≡ 9pq (mod 2^{1+2t−2j}) を使うと 3w₁ ≡ μ·r₁ (mod 2^{1+2t−2j})。
σ = +1（μ = 1 + 2^{2t−2j}m）のとき r₁ − 3w₁ ≡ −2^{2t−2j}m·r₁
(mod 2^{1+2t−2j}) ゆえ 2^{2t−2j} | r₁ − 3w₁、s⁻ = 2^j(r₁ − 3w₁) より
v₂(s⁻) ≥ 2t − j ≥ t + 1。σ = −1 は対称。□

（t = 1, j = 0 のとき: μ ∈ {1,3,5,7} (mod 8)、σ は μ (mod 4) から決まり、
被覆深さは 4 = 2^{2t−j}。2単位は t ≥ 1 まで扱える。）

**スコープ外（未決定単位）.**
- ℓ = 3 の単位: 3 | C なら v₃(aL) ≥ 2（9pq も 2C² も 3² の倍数）となり
  j = min(v₃(aL) + v₃(w), v₃(r)) が min(v₃(w), v₃(r)) と一致せず、
  j ≥ k でも 3^k | w が従わない（neutral性が崩れる）。
- pq 偶数のときの 2単位: v₂(aL) ≥ 1 となり同様に j の min 構造が崩れる。

## 3. 命題（軌道類不変性）

**命題.** ε' = u + v√Δ'（u² − Δ'v² = 1、v ≠ 0 を許す）とし、
(X, r) を (0.1) の解、(X', r') := (uX + vΔ'r, vX + ur) とする。
このとき (X', r') も (0.1) の解であり、その類 (g', z') は (g, z) に等しい:

  g' = g,   z' ≡ z (mod M).

**証明.** (X')² − Δ'(r')² = (u² − Δ'v²)(X² − Δ'r²) = N' ✓。
X = gX₁, r = gr₁ とおくと X' = g·X₁'、r' = g·r₁' で

  X₁' = uX₁ + vΔ'r₁,   r₁' = vX₁ + ur₁.

(i) *g 不変.* gcd(X₁', r₁') = 1 を示す。素数 ℓ | gcd(X₁', r₁') とすると、

  u·X₁' − vΔ'·r₁' = (u² − Δ'v²)X₁ = X₁ ≡ 0 (mod ℓ),
  u·r₁' − v·X₁' = (u² − Δ'v²)r₁ = r₁ ≡ 0 (mod ℓ)

（それぞれ係数を整理すると X₁, r₁ が残る）なので ℓ | gcd(X₁, r₁) = 1、
矛盾。よって g' = g・gcd(X₁', r₁') = g。■

(ii) *r₁' の M に関する可逆性.* p | M かつ p | r₁' とすると
X₁'² = Δ'r₁'² + N'/g² ≡ 0 (mod p)（N'/g² = ±M）なので p | X₁'、
p | gcd(X₁', r₁') = 1 に矛盾。よって gcd(r₁', M) = 1、z' は定義可能。■

(iii) *z 不変.* (0.2) の X₁ ≡ z·r₁ (mod M) を代入:

  X₁' ≡ (uz + vΔ')·r₁ (mod M),   r₁' ≡ (vz + u)·r₁ (mod M).

まず (vz + u) が M で可逆: p | M かつ p | (vz + u) なら
r₁' ≡ (vz+u)r₁ ≡ 0 (mod p) となり (ii) に矛盾。
次に差を計算すると

  (uz + vΔ') − z(vz + u) = v(Δ' − z²) ≡ 0 (mod M)   (z² ≡ Δ' (mod M))

なので uz + vΔ' ≡ z(vz + u) (mod M)。両辺に (vz+u)⁻¹ を掛けて

  z' ≡ X₁'·(r₁')⁻¹ ≡ (uz + vΔ')(vz + u)⁻¹ ≡ z (mod M). □

**系（実現類 ⟷ 軌道の全単射）.** K1992補題4（同類 → 同軌道）と
本命題（同軌道 → 同類）より、点の集合上で「類 ⟷ 軌道」は全単射。
特に各分岐の軌道数は実現された類の個数に等しく、
K1993のz類上界 Σ_g Z(|N'|/g²) は実現類数の上界のままであるが、
類の不変量（σ、型）は軌道ごとの確定した不変量になる。

## 4. 系D（neither軌道上界）

**系D.** 分岐の全単位が補題A/Bのスコープ内（scooped）とする。
neither点の類は MIXED（σ = +1 と σ = −1 の決定単位を両方持つ）であり、
したがって

  #neither軌道 ≤ #MIXED類.

スコープ外単位を含む分岐では neither点の類 ∈ MIXED ∪ OPEN なので
#neither軌道 ≤ #MIXED + #OPEN。特に scooped かつ #MIXED = 0 なら
分岐は大域的に neither 自由。

**証明.** neither ⟺ C ∤ s⁺ かつ C ∤ s⁻。C ∤ s⁺ よりある単位 u₀ が
u₀ ∤ s⁺。u₀ が neutral（j = k）なら補題A/B(a) で u₀ | s⁺、矛盾。
u₀ は決定単位で、σ(u₀) = −1 なら補題A/B(b) で u₀ | s⁺、矛盾。
よって σ(u₀) = +1。同様に C ∤ s⁻ より σ(u₁) = −1 なる決定単位 u₁ が
存在する。よって類は MIXED。neither軌道はそれぞれ不変命題により
well-defined な類を持ち、K1992補題4により相異なる軌道は相異なる類を
持つので、写像 neither軌道 ↦ 類は #MIXED への単射。□

## 5. 系E（hard/soft）と系F（hard-neither類）

**系E.** 決定単位 ℓ^k（σ = +1、j = v_ℓ(g) < k、よって ℓ^{2k−j} | s⁻）に対し、
(0.4) から v_ℓ(s⁺s⁻) = 2k + v_ℓ(w²+1) − v_ℓ(pq) = 2k + v_ℓ(w²+1) なので

  v_ℓ(s⁺) ≤ j + v_ℓ(w²+1).

- j ≥ 1: ℓ | w ゆえ v_ℓ(w²+1) = 0、v_ℓ(s⁺) ≤ j ≤ k−1 < k。**hard**
  （σ = +1 の点は常に ℓ^k ∤ s⁺、すなわちmain側をブロック）。
- j = 0, ℓ ≡ 3 (mod 4): w² ≡ −1 (mod ℓ) は可解でなく v_ℓ(w²+1) = 0、
  v_ℓ(s⁺) ≤ 0 < k。**hard**。
- j = 0, ℓ ≡ 1 (mod 4): w² ≡ −1 (mod ℓ^k) が起こり得、**soft**
  （v_ℓ(s⁺) = k、すなわち両側被覆が可能）。
  **〔正誤（K2012補題J）〕** 実現点では v_ℓ(s⁺) = k は ℓ^k | w と ℓ^k | r
  を強制し j ≥ k と矛盾するため不成立。この単位は常にhardである
  （softでない）。softは2単位 j = t−1 の場合に限る（K2012）。

2単位 2^t（t ≥ 1, pq 奇数, σ = +1, j < t）: (0.4) から
v₂(s⁺s⁻) = 1 + 2t + v₂(w²+1) で v₂(s⁻) ≥ 2t − j より
v₂(s⁺) ≤ 1 + j + v₂(w²+1)、v₂(w²+1) ≤ 1（w 偶数で 0、w 奇数で 1）。

- j ≥ 1（w 偶数）: v₂(s⁺) ≤ 1 + j。hard ⟺ j ≤ t − 2。
- j = 0: v₂(s⁺) ≤ 1 + v₂(w²+1) ≤ 2。w 偶数なら常に hard、
  w 奇数なら hard ⟺ t ≥ 3。よって無条件 hard ⟺ t ≥ 3。
- t = 1 は常に soft、t = 2 は j = 0 のとき w の偶奇に依存（点依存）。
  **〔正誤（K2012補題J・2単位版）〕** t = 2, j = 0 は常にhard
  （blocked側 ≥ 2 は j ≥ 1 を強制し矛盾）。softなのは j = t−1 ちょうど。

**系F.** scooped分岐のMIXED類で、全決定単位がhardなら、その類を
実現する点はすべてneither（**hard-neither類**）。

**証明.** 実現点 (w, r) で、σ = +1 単位はすべて hard ゆえ s⁺ を割り切らず
（MIXEDなのでσ=+1単位が存在）、σ = −1 単位はすべて s⁻ を割り切らない
（同様に存在）。よって C ∤ s⁺ かつ C ∤ s⁻。□

## 6. スコープの限界と残課題

- ℓ = 3 単位と pq 偶数の2単位を決定する補題（v_ℓ(aL) > 0 の場合の
  j の精密化）があれば、残り75分岐もscoopedにできる。75分岐の
  unscooped理由の内訳はe5.log S2参照。
- MIXED類の実現可能性（実現類 ⟷ 軌道の全単射により、MIXED類が
  実現されるか = neither軌道が存在するか）は本項では解決しない。
  ε'が巨大なOPEN分岐では個別の実現判定（形式類群・主性判定）が必要で、
  長期レーンの対象。hard-neither類（例: pos(121138,35369) の6類）は
  「実現 ⟺ neither」が系Fで確定しており、実現判定のみが残る。

## 7. 正誤（2026-12-09、K2012補題J）

系Eのsoft分類のうち次の2件は、K2012補題J（blocked側cap）により
実現点では起こり得ないことが証明された:

- j = 0, ℓ ≡ 1 (mod 4) のsoft性（w² ≡ −1 (mod ℓ^k) による脱出）。
- t = 2, j = 0 の点依存soft性。

いずれも常にhard。softが実現するのは 2単位 j = t−1 の場合のみ。
系Eのhard判定は保守側であり、系Eに基づく計数（K1999のhardF = 16,646）
は下界だった（K2012系F″では 39,390、K2013）。補題A/B、軌道類不変性命題、
系D、系Fの主張は影響を受けない。
