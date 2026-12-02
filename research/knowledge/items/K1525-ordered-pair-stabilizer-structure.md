---
id: K1525
title: "G0順序対安定化群の明示族と構造同定: P1≅B⁻・P2≅F_q^*×F_q^+・P3≅(F_q,+)³（可換）・P4≅F_q^+（lとκのグラフ型）・P5=P6nc=U⁻≅F_q^+（同一部分群）・P6coll≅SL(2,q)（L射影像はSL(2,q)全体・κ部分は自明）。補題Z: Z(G0)={κ(0,0,x3)}位数q。無秩序化の構造: P2≅N(T)×F_q^+（Weyl反転）・標数2のP6coll≅SL(2,q)×C2。K1522の次候補(a)(b)を全称解決"
kind: theorem
status: proved
topics: [geometry, group-theory, verification]
aliases: [w52, ordered-pair-stabilizer-structure, g0-center]
relations:
  - {type: extends, target: K1522, note: "K1522が位数のみ与えた順序対安定化群を明示族として完全決定し構造を同定。次候補(a)（位数qのP4/P6nc）と(b)（P6collのL射影像）を解決: P4はl_[1,0,−c,1]κ(c,0,−c)のグラフ型F_q^+、P6ncはP5と同一部分群U⁻、P6collの順序対安定化群はLそのもので≅SL(2,q)。"}
  - {type: extends, target: K1521, note: "K1521の無秩序位数表（|Stab|=|G0|/|orbit|）と補題A（指数≤2）から順序対位数表（K1522系2）を経て、安定化群の群構造まで確定。"}
  - {type: extends, target: K1516, note: "G0=K⋊Lのl·κ一意分解・基本式を成分比較に使用。補題Z（Z(G0)={κ(0,0,x3)}、位数q）はK1516の構造定理の補完。"}
  - {type: extended_by, target: K1526, note: "P3の無秩序安定化群を半直積(F_q,+)³⋊C₂として完全決定し、swap元の共役作用を閉形式φ(c,c0,x3)=(c,c−c0,x3+c−2c0)で明示（全標数）。次候補(a)のP3部分を解決。"}
  - {type: extended_by, target: K1527, note: "残候補(b)「P6nc/P5で同一部分群U⁻になる理由の幾何的説明」を解決: 両代表はe1-族P(e2,t)のt=0/t≠0で、Stab_ordは第2点オフセットのX-射影wのみで決まりU⁻に一致（定理A・tに依らない）。N_G0(U⁻)={l_[a,0,c,a⁻¹]κ(c0,0,x3)}・C_G0(U⁻)=⟨l_{−I}⟩·U⁻·K'・S_P3=U⁻×K'（P3可換性の構造的理由）も決定。"}
  - {type: extended_by, target: K1528, note: "P1-P4の4行がe2-族master equationのケースB/C/D/Aとして統一され、代表以外の一般vへの明示閉形式拡張とペア(e2,p0)の安定化群N・軌道サイズq(q+1)が決定。"}
artifacts:
  - {path: research/experiments/w52-ordered-stabilizer-structure-20261202/w52-PROOF.md, role: proof, note: "各keyの成分比較による全称証明（全標数）・群法則の導出（P3の(c,c0,x3)加法則・P4のh(c)h(c')=h(c+c')・B⁻の積公式）・補題Zの証明・無秩序化の構造系"}
  - {path: research/experiments/w52-ordered-stabilizer-structure-20261202/w52.js, role: verifier, note: "q=2..13でFAM/CLO/EXH（G0全要素列挙・集合一致・無秩序位数）/STRUCT（可換性・P5≡P6nc・Z(G0)中心性と極大性）を検証。全ALL PASS。"}
  - {path: research/experiments/w52-ordered-stabilizer-structure-20261202/w52-p2unord.js, role: verifier, note: "P2無秩序構造（Weyl元s: s²=l_{−I}・トーラス反転・Z自明）をq=3..9で検証。全PASS。"}
  - {path: research/experiments/w52-ordered-stabilizer-structure-20261202/README.md, role: manifest, note: "主張表・再現方法・実行環境開示"}
  - {path: research/experiments/w52-ordered-stabilizer-
structure-20261202/outputs/w52_q13.txt, role: output, note: "q=13（4,798,248要素全列挙）ALL PASS・49.0s"}
---

# K1525: G0 順序対安定化群の明示族と構造同定

## 定理（全称・証明済み）

設定は K1505/K1507/K1511/K1516/K1521/K1522 と同一（V = F_q⁴、p0 = e3、G0 = K⋊L、|G0| = q⁴(q²−1)）。
各 key の代表ペアに対する順序対安定化群 S = {g : g(u) ~ u, g(v) ~ v} は次の明示族として完全決定され、
構造は次のとおり（key 内推移性により他のペアは共役像）:

| key | S の明示族 | 構造 | 位数 |
|---|---|---|---|
| P1 {e2,e1} | l_[a,0,c,a⁻¹] | B⁻ ≤ SL(2,q)（q≥3 で非可換） | q(q−1) |
| P2 {e2,e0} | l_[a,0,0,a⁻¹] κ(0,0,x3) | F_q^* × F_q^+（可換） | q(q−1) |
| P3 {e2,e2+p0} | l_[1,0,c,1] κ(c0,0,x3) | (F_q,+)³（**可換**） | q³ |
| P4 {e2,e0+e1} | l_[1,0,−c,1] κ(c,0,−c) | F_q^+（lとκのグラフ型） | q |
| P5 {e1,e1+e2} | l_[1,0,c,1] = U⁻ | F_q^+ | q |
| P6coll {e1,e1+tp0} | l_M（M ∈ SL(2,q)）= L | SL(2,q) | q(q²−1) |
| P6nc {e1,e1+e2+tp0} | l_[1,0,c,1] = U⁻ | F_q^+（**P5と同一部分群**） | q |

群法則: P3 は (c,c0,x3)·(c',c0',x3') = (c+c',c0+c0',x3+x3')、P4 は h(c)h(c') = h(c+c')、
B⁻ は [[a,0],[c,a⁻¹]]·[[a',0],[c',a'⁻¹]] = [[aa',0],[ca'+a⁻¹c',(aa')⁻¹]]。
P6 両 key の安定化族は t に依らない。

## 補題Z（全称）: Z(G0) = {κ(0,0,x3)}（位数 q）

共役 l_M κ(c0,c2,x3) l_M⁻¹ = κ((c0,c2)·(M⁻¹)ᵀ, ·)。（i）{κ(0,0,x3)} は全 G0 と可換、
（ii）中心元の l-成分は M = I を強制（(M⁻¹)ᵀ が全 (c0,c2) を固定）、
（iii）K の中心は x3 方向（[κ(c0,c2,0),κ(c0',c2',0)] = κ(0,0,c0c2'−c2c0')）。∎

## 系: 無秩序安定化群の構造（swap key）

- **P3**: t0 = l_{−I} κ(0,−1,0)（位数2・t0²=id）で Stab_unord ≅ (F_q,+)³ ⋊ C₂、
  共役作用は閉形式 φ(c,c0,x3) = (c, c−c0, x3+c−2c0)。全 swap 元が同一 φ を誘導（t·t0 ∈ S3 可換）。
  詳細は K1526。
- **P2**: s = l_[[0,1],[−1,0]]（K1522 swap 族の Weyl 代表）は s² = l_{−I} ∈ S、s T_a s⁻¹ = T_{a⁻¹}、sZs⁻¹ = Z。
  **Stab_unord(P2) ≅ N_{SL(2,q)}(T) × F_q^+**（位数 2q(q−1)）。
- **P6 直線・標数 2**: swap 族 = L·z_t（z_t = κ(0,0,t) 中心、z_t² = 1）で
  **Stab_unord ≅ SL(2,q) × C₂**（位数 2q(q²−1)）。

## 現在の根拠

- 証明: w52-PROOF.md（基本式の成分比較、全標数で有効）。
- 機械検証: w52.js が q ∈ {2,3,4,5,7,8,9,11,13} で
  (1) 族全要素が代表ペアを順序付き射影固定、
  (2) 積の閉性（l·κ分解への decode で照合）、
  (3) **G0 全要素列挙**（q=13 で 4,798,248 要素）による順序対安定化群との集合一致と無秩序位数の検証
  （P1/P4 は swap なし、P2/P3/P5 は常に ×2、P6 は標数 2 のみ ×2 — K1522 の系1 と整合）、
  (4) 可換性・
P5≡P6nc・Z(G0)（q≤5 で中心性・極大性を全要素検査）
  を検証し全 ALL PASS。w52-p2unord.js は P2 無秩序構造を q=3..9 で PASS。

## 限界・開示

- 構造同定は代表ペアについて（key 内推移性で一般のペアに搬送される）。
- check.py/build.py は sandbox に repo 全体が無く未実行（K1489/K1504/K1505/K1506 と同じ慣例的開示）。
- 11×11標準盤・19 roots・二石root {60,27}・第三手 {100,108} の全 closure class は全時点 UNKNOWN・verdict 不消費・WIN 行裁定は chain owner 待ち。