---
id: K3176
title: "secant half-bit閉形式(SEC-CHAR・全奇素数qでproved): asym rep lineのデッキ(Nu,n,Nv)・チャートdet(x,y)=x₁y₂−x₂y₁(split(x)=(x₁,x₂)、x=x₁+x₂·g2)・A=−det(Nu,Nv),B=det(Nv,n),C=det(Nu,n)・s=√(A²+BC)∈GF(q)・W=Cn+2ANu・錨Z₁=W−2sNu,Z₂=W+2sNu(C=0行はZ₁=Nu,Z₂=λ²Nu−4Nv)に対し、secant類cのhalf-bitがδ_{j,c}=χ(−1)·χ(det(Z₁,g_c))=χ(−1)·χ(det(Z₂,g_c))で計算できる(退化類c₀=class(Nu)はδ=χ(−1)χ(Cβ_{c₀})・y₁=−C/β,y₂=−s²/(Cβ)が成り立ち、C=0行はy₁=y₂=−A/α_c・δ=χ(−A/α_c))。類ごとの√Δ_cは不要になり、必要な平方根は行のs=√(A²+BC)のみ(接線錨K3171 P5・deck→t値K3175 CLASS-ELEMと共有)。証明連鎖: PLUECK(Aβ+Cγ=Bα・2次元交代形式のPlücker恒等式)→TANSEC(det(Z₁,z)det(Z₂,z)=C²Δ_z・∀z)→VIETA(y₁+y₂=−(Cβ+2Aα)/α²・y₁y₂=s²/α²・s=1パラメータ化)→統一補題CHI-SQ(χ(D₁)=χ(D₂)かつD₁≠D₂ならχ((√D₁∓√D₂)²)=χ(D₁)・反不変直線{t·h₀}の1行証明)→y±=−(√D₁∓√D₂)²/(4α²)の場合分け不要の統合。系HB(同一secant類の両secant点のhalf-bit一致)が証明の副産物として証明済みに(それまで数値のみ)。系EXTRA(exterior類でχ(D₁)=−χ(D₂))・系TANG(tangent類でD₁D₂=0)。モデルスクリプト規約kdet_model=(xy^q−x^q y)/(g2−g2^q)はチャートdetの負なので、モデル規約ではδ=χ(kdet_model(Z₁,g_c))とχ(−1)因子が消える"
kind: proposition
status: proved
topics: [geometry, number-theory, algebra]
aliases:
- SEC-CHAR main theorem (proved): for every secant class c of an asym rep line (C != 0, alpha_c != 0, Delta_c a nonzero square), with the s=1-parametrized secant point norm multipliers y_k = N(r_k u0 + v2)/g_c in GF(q)*, delta_{j,c} := chi(y_k) satisfies delta = chi(-1)*chi(det(W-2sNu, g_c)) = chi(-1)*chi(det(W+2sNu, g_c)); the per-class square root sqrt(Delta_c) is REMOVED, the only square root needed is the row-level s = sqrt(A^2+BC), shared with the tangent anchors (K3171 P5) and the deck->t map (K3175 CLASS-ELEM corollary)
- Lemma PLUECK (proved, one line): A*beta_c + C*gamma_c = B*alpha_c for every class (and in fact for every z in K^2 with the z-slot quantities), from the 2D alternating-form Pluecker identity det(u,v)det(w,z) = det(u,w)det(v,z) - det(u,z)det(v,w) applied to (Nu, Nv, n, z)
- Theorem TANSEC (proved): det(W-2sNu, z)*det(W+2sNu, z) = C^2*Delta_z for ALL z in K^2 (not just class vectors), Delta_z = det(n,z)^2 - 4 det(Nu,z) det(Nv,z); at the degenerate class c0 = class(Nu) both sides are C^2*beta^2; C=0 rows: det(Nu,z)*det(lambda^2 Nu - 4 Nv, z) = Delta_z (TANSEC-DEG), recovering the K3173/K3175 degenerate anchors
- Lemma VIETA (proved; fixes 0500z S2 sign conventions): y1+y2 = -(C*beta+2A*alpha)/alpha^2, y1*y2 = (A^2+BC)/alpha^2, for the s=1 parametrization (model canon reps are mu^2-rescaled per point, so Vieta holds for the algebraic y-values; chi-level invariant)
- Lemma CHI-SQ (proved, unified): if chi(D1) = chi(D2) and D1 != D2 in GF(q)*, then chi((sqrt(D1)-sqrt(D2))^2) = chi(D1) = chi(D2) (both sign choices), by the case split chi(D1)=+1 (both roots in GF(q), difference square nonzero) / chi(D1)=-1 (both roots anti-invariant u^q = -u, the anti-invariant line {t*h0} gives chi((u-v)^2) = chi(h0^2) = chi(D1)); this removes the case analysis from the 0500z derivation
- Corollary HB (proved, was numerical only): both secant points of a class share the same half-bit, chi(y_+) = chi(y_-) = chi(-1)*chi(D1), for all secant classes including the degenerate c0 and C=0 rows
- Corollary SEC-CHAR-deg (proved): at the degenerate secant class c0 (alpha=0, C!=0, beta!=0): y1 = -C/beta (exact, from C = det(Nu,n) = -y1*beta), y2 = -s^2/(C*beta) (from C*(gamma^2 C + beta^2 B) = beta^2 s^2 via PLUECK at alpha=0), delta = chi(-1)*chi(C*beta) = chi(-1)*chi(D1) = chi(-1)*chi(D2) (D1 = D2 = C*beta at c0)
- Corollary SEC-CHAR-C0 (proved): on C=0 rows every secant class has alpha != 0 (c0 is tangent there), beta_c = lambda*alpha_c (n = lambda*Nu), y1 = y2 = -A/alpha_c, delta = chi(-A/alpha_c)
- Corollaries EXTRA/TANG (proved): exterior classes have chi(D1) = -chi(D2) (C!=0 and C=0 rows alike, via D1*D2 = C^2*Delta resp. Delta with Delta nonsquare); tangent classes have Delta_c = 0 and D1*D2 = 0, i.e. det(Z1,g_c) = 0 or det(Z2,g_c) = 0
- Remark ANCHOR-PROD: lambda_1*lambda_2*det(g_{c1},g_c)*det(g_{c2},g_c) = C^2*Delta_c for all c, so kappa_j := Delta_c/(det(g_{c1},g_c)*det(g_{c2},g_c)) is c-independent and lambda_1*lambda_2 = C^2*kappa_j (restatement of TANSEC via det(g_a,g_b) = g2^{a+b}(zeta^a-zeta^b)/(g2-g2^q); connection to the K3174 PN closed form of Delta_c is a next step)
- Convention note: the model-script determinant kdet_model = (x y^q - x^q y)/(g2-g2^q) is the NEGATIVE of the chart det used here, so in model conventions SEC-CHAR reads delta = chi(kdet_model(Z1, g_c)) with the chi(-1) factor cancelled; q = 5,13,17 (q = 1 mod 4) have chi(-1) = +1 and cannot distinguish the two conventions, q = 7,11,19 can and confirm the chart-convention sign
- Route note (NOT proved here): writing c1 = class(Z1), Z1 = lambda_1*g_{c1}, SEC-CHAR + the det(g_a,g_b) formula give delta_{j,c} = chi(-1)*chi(lambda_1)*chi(det(g_{c1},g_c)); if the U1-route E-matrix decomposition E[j][P] = chi(-1)*chi(lambda_1(j))*chi(det(g_{i1(j)},g_{c_P(j)}))*u_P^{[sel]} holds, then in G = E^T E the row factors chi(lambda_1)^2 = 1 cancel and G becomes a class-geometric character sum — verification is the top next-step lead
scope: 全奇素数q・全asym rep line（C≠0行・C=0行・退化類c₀を含む全secant類）。証明は代数的（有限計算に依存しない）。検証は独立実装による照合であり証明の一部ではない。
evidence: research/experiments/oddq-secchar-0800z-20261224/（検証キット: 証明ノート§1〜§6・verify_secchar.py・secchar.json・q∈{5,7,11,13,17,19}全asym rep線39本×全類でfails 0・PLUECK 582・TANSEC 458・TANSEC-DEG 124・SEC-CHAR 169・SEC-CHAR-deg 30・SEC-CHAR-C0 53・VIETA 169・EXTRA 252・HB 252・TANG 78・deckchk 39）。
date: 2026-12-24
relations:
- type: depends_on
  target: K3171
  note: "(P5a)/(P5b): 接線類対τ_j = classes of W±2sNu（C≠0）・{Nu, λ²Nu−4Nv}（C=0）。SEC-CHARの錨Z₁,Z₂はこの接線錨であり、δが「接線錨の類へのdet」で書かれることが本項目の核心"
- type: related
  target: K3175
  note: "DECK-FACTOR/CLASS-ELEMでdeck→t値が「GF(q)平方根1個+有理演算」になった接線側に対し、SEC-CHARでsecant側half-bitも同じ構造（行のs=√(A²+BC)のみ）になった。E(Nu)=−2dC²・C=0両錨とも整合"
- type: related
  target: K3174
  note: "PN閉形式Δ_c = γ_q η^c(t−…)とTANSEC/ANCHOR-PRODの合成（κ_j閉形式）が次の課題。PLUECKはPN系のペンシル正規化と独立な代数的出発点"
- type: related
  target: K3162
  note: "cprime core/E行列路線: SEC-CHARによりEのsecant成分δ_{j,c}がdeckから√sのみで計算可能に。U1ルートの行因子キャンセル検証が次回トップリード"
- type: related
  target: K3173
  note: "C=0行の退化接線（DEG二分法）とSEC-CHAR-C0が完全整合: c₀はtangent・secant類はすべてα≠0・y₁=y₂=−A/α"
artifacts:
- path: research/experiments/oddq-secchar-0800z-20261224/notes/notes-0800z.md
  role: proof
  note: "証明ノート: §0規約（チャートdet・モデルkdetとの符号関係）・§1 PLUECK・§2 TANSEC(+DEG)・§3 VIETA・§4 CHI-SQ統一補題とSEC-CHAR主定理(+退化類+C=0)・§5意義（√Δ_c障害物除去・E行列route note・ANCHOR-PROD）・§6検証状況と残課題"
- path: research/experiments/oddq-secchar-0800z-20261224/scripts/verify_secchar.py
  role: verifier
  note: "独立検証: チャートdet実装（deckchkでA,B,Cのsplit公式と照合）・全asym rep線×全類でPLUECK/TANSEC/TANSEC-DEG/VIETA/SEC-CHAR/SEC-CHAR-deg/SEC-CHAR-C0/EXTRA/TANG/HBを検査"
- path: research/experiments/oddq-secchar-0800z-20261224/outputs/secchar.json
  role: data
  note: "q∈{5,7,11,13,17,19}の全検証結果（ALL PASS・fails 0）"
---

# SEC-CHAR: secant half-bit の接線錨行列式による閉形式

0630z K3175の残課題「secant側√Δ_c障害物」を解決した。secant half-bit
が接線錨の類へのチャート行列式で書け、類ごとの平方根が不要になる。

## 主張（すべて全称・証明済み）

1. **(PLUECK)** A·β_c + C·γ_c = B·α_c（∀c、実際は∀z ∈ K²）。
   2次元交代形式のPlücker恒等式そのもの。
2. **(TANSEC)** det(Z₁,z)·det(Z₂,z) = C²·Δ_z（∀z ∈ K²）。
   Δ_z = det(n,z)² − 4det(Nu,z)det(Nv,z)。c₀で両辺 C²β²。
   C=0行: det(Nu,z)·det(λ²Nu−4Nv,z) = Δ_z。
3. **(VIETA)** α≠0のsecant類で y₁+y₂ = −(Cβ+2Aα)/α²、
   y₁y₂ = (A²+BC)/α²（s=1パラメータ化の代数的y値）。
4. **(CHI-SQ)** χ(D₁)=χ(D₂)、D₁≠D₂ なら χ((√D₁∓√D₂)²) = χ(D₁)。
   場合分けを反不変直線の議論で統一。
5. **(SEC-CHAR)** δ_{j,c} = χ(−1)·χ(det(Z₁,g_c)) = χ(−1)·χ(det(Z₂,g_c))。
   y± = −(√D₁∓√D₂)²/(4α²) と CHI-SQ から。**√Δ_c 不要**。
6. **(系HB)** 両secant点のhalf-bit一致（数値のみ→証明済み）。
7. **(系 退化類)** y₁ = −C/β、y₂ = −s²/(Cβ)、δ = χ(−1)χ(Cβ)。
8. **(系 C=0)** y₁ = y₂ = −A/α_c、δ = χ(−A/α_c)。
9. **(系 EXTRA/TANG)** exterior類: χ(D₁) = −χ(D₂)。
   tangent類: Δ_c = 0 かつ D₁D₂ = 0。

## 意義

- 接線側（t値: K3175）とsecant側（half-bit: 本項目）がともに
  「行あたり GF(q) 平方根 1 個 + 有理演算」で deck から計算できる。
  E行列の行構造が deck-computable になり、U1ルートの行因子
  χ(λ₁)² = 1 キャンセル→G の class-geometric 文字和化が
  次のトップリード（route note・未証明）。
- HBが証明になった（secant類）。モデル規約では δ = χ(kdet_model(Z₁,g_c))
  と χ(−1) 因子が消える（符号は q=7,11,19 で確認）。

## 検証状況

| 検証 | 範囲 | 結果 |
|---|---|---|
| PLUECK/TANSEC/VIETA/SEC-CHAR(+deg,+C0)/EXTRA/TANG/HB | 全asym rep線39本×全類、q∈{5,7,11,13,17,19} | ALL PASS（fails 0・verify_secchar.py） |
| deckchk（チャートdet vs split公式のA,B,C照合） | 39/39行 | 0失敗 |

検証は独立実装による照合であり、証明の一部ではない。
