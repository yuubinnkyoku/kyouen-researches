---
id: K1452
title: "対角線 δ(S) の閉形式と像の二分法・1直線あたり計数の全称証明: 定理A (par4 δ=(σ₁,0,σ₃)・par3+INF δ=(1,0,σ₂′)・par3+N δ=(b+d)(A,B,C))、補題V 全カテゴリ (S∩δ(S)=∅)、定理C (像の二分法・トレース補題)、定理E (1直線あたり計数)・系F (K1451 クラス一様性の全称化) [PROVEN・全称 q=2^h]"
kind: proposition
status: proved
topics: [geometry]
aliases:
- "[PROVEN・全称] 定理A: par4 δ(S)=(σ₁,0,σ₃) (σᵢは4点の初等対称関数)。3つの対角点は x=σ₃, z=σ₁ を共有し y 座標のみが σ₂ の3対分割で異なるため、対角点の共線性 (K1445 定理D の par4 構成的証明) が構成的に従う。"
- "[PROVEN・全称] 定理A: par3+INF δ(S)=(1,0,σ₂′)。par3+N δ(S)=(b+d)·(A,B,C)、A=x²+xy+y² (x=a+b, y=a+d)、B=σ₁′σ₂′+σ₃′=(a+b)(a+d)(b+d)、C=σ₂′²+σ₁′σ₃′。"
- "[PROVEN・全称・全カテゴリ] 補題V: S∩δ(S)=∅。par4: δ·P(u)|_{u=a}=(a+b)(a+d)(a+e)≠0、par3+INF: =(a+b)(a+d)、par3+N: δ·P(u)|_{u=a}=((a+b)(a+d))² かつ δ·N=(a+b)(a+d)(b+d)²。"
- "[PROVEN・全称] 定理C (像の二分法): par4 → tangent family のみ (σ₁=0 ⟺ Z=0、その時 σ₃=(a+b)(a+d)(b+d)≠0)。par3+N → external [h奇] / chords∪INFlines [h偶]。A=x²+xy+y²=0 ⟺ x/y∈μ₃ ⟺ h 偶 (ordered 2q(q−1) 個)。トレース補題 Tr(CA/B²)=h mod 2 (CA/B²=1+xy/(x+y)²+aA/B+(aA/B)²、Tr(u)=Tr(u²)、xy/(x+y)²=v²+v で Tr=0)。"
- "[PROVEN・全称] 定理E (1直線あたり計数): 補題W (σ₂′=c の ordered distinct triple は (q−1)(q−2) 個・全 c 一様) と補題Y (σ₂′=c triple は √c を含まない) より、par3+INF 有限接線 各 (q−1)(q−2)/6。par4: Z=0 は q(q−1)(q−2)/24、有限接線 各 (q−1)(q−2)(q−4)/24。par3+N: external 各 (q−2)/3 [h奇]、chord 各 (q−4)/3 [h偶]、INFline 各 (q−1)/3 [h偶] (ρ=x/y パラメタ化で直列に証明)。"
- "[PROVEN・全称] 系F: K1451 §4 のクラス別総計一様性表 (N3) の全行が全称証明に昇格。external N3=(q+1)/3 [h奇] の内訳 par2:1 + par3+N:(q−2)/3 (K1450 観察E の全称化)、tangent family 全体 各 q(q−1)(q−2)/24、その他 secant (q−1)/3 [h偶] が N3 として厳密に導出される。"
relations:
- type: proves
  target: K1451
  note: 補題V (par3/par4 含む全カテゴリ)・カテゴリ別閉形式・クラス別一様性が全称証明され、K1451 の EXHAUSTIVE q≤64 主張が全称命題に昇格。
- type: extends
  target: K1451
  note: par2 δ-公式の後続カテゴリ (par3/par4) の閉形式と像の二分法を確定し、1直線あたり計数を全称閉形式で完成。
- type: related
  target: K1450
  note: 観察E (external N3=(q+1)/3 [h奇]) が全称証明に昇格、かつ par2:1 + par3+N:(q−2)/3 の内訳が確定。
- type: related
  target: K1445
  note: '定理D (対角点共線性) の par4 構成的証明: 3対角点が x=σ₃, z=σ₁ を共有し y のみ異なることが閉形式から従う。'
- type: related
  target: K1442
  note: external 平行四辺形 N3=(q+1)/3 [h奇] の直線レベル内訳 (1+(q−2)/3) が全称証明に。
- type: related
  target: K1449
  note: tangent チャート N3 の Z=0 外拡張 (N 通過全 q+1 本が q(q−1)(q−2)/24) が全称証明に。
- type: related
  target: K1454
  note: 定理A の par4/par3+INF 閉形式・定理C の tangent family が K1454 補題N3 (内接四角形の δ は conic 接線=nucleus pencil) で構造的に説明され、≥5 点 (五角形) への拡張が K1454 定理P で全称証明された。
artifacts:
- path: research/experiments/ag2q-delta-closed-forms-universal-20261130/PROOF.md
  role: proof
  note: 定理A/C/E・補題V/W/Y・トレース補題・系Fの完全証明と開発バグ6件の開示
- path: research/experiments/ag2q-delta-closed-forms-universal-20261130/probe_delta_forms.py
  role: verification
  note: 決定的 probe。125/125 PASS、2走 byte 同一 sha256 db900081…
- path: research/experiments/ag2q-delta-closed-forms-universal-20261130/verify_delta_forms.py
  role: verification
  note: 独立実装 (別既約多項式 x³+x²+1 等・log表演算・ガウス消去による対角点・別ペアδ)。15/15 ALL_OK、2走 byte 同一 sha256 96c08cac…。GF(4)⁴/GF(8)³ 全点評価は次数<q で恒等式検証が厳密。
- path: research/experiments/ag2q-delta-closed-forms-universal-20261130/out/probe_delta_forms.json
  role: output
  note: probe 実行ログ (sha256 800a501a…)
- path: research/experiments/ag2q-delta-closed-forms-universal-20261130/out/verify_delta_forms.json
  role: output
  note: verify 実行ログ (sha256 8cd25ca2…)
- path: research/log/2026-11-30-k1452-delta-closed-forms-universal.md
  role: completion
  note: 宣言・完了・偏差ゼロ・開発バグ開示・残務
scope: 正則 hyperoval 正規形に限る (LS・monomial hyperoval 拡張は残務)。任意 q=2^h の全称主張 (h≥3 の別既約多項式での独立検証を含む)。≥5 点部分集合への拡張 (五角形の対角線共点・K1454) は証明済み。N5/N6 の δ 閉形式経由再導出は残務。標準 11×11 空盤・19 roots・二石root・第三手・S2・全 closure class は全時点 UNKNOWN・verdict 不消費 (本成果は有限幾何 bookkeeping のみ)。
---

# K1452: δ(S) 閉形式の全称証明

## 主張の要約

K1451 で EXHAUSTIVE q≤64 だった次の主張を全称証明した:

1. **定理A (δ の閉形式)**: par4 は δ(S)=(σ₁,0,σ₃)。対角点の共線性
   (K1445 定理D) が「x=σ₃, z=σ₁ 共有・y のみ 3 対分割で異なる」
   という構成的証明で従う。par3+INF は (1,0,σ₂′)、par3+N は
   (b+d)·(A,B,C)。
2. **補題V (全カテゴリ)**: S∩δ(S)=∅。各カテゴリで δ·P(u)|_{u=a}
   が (a+b)(a+d)(…) の形に因数分解され、4 点の相異なる性から ≠0。
3. **定理C (像の二分法)**: par4 → tangent family、par3+N →
   external [h奇] / chords∪INFlines [h偶]。判別はトレース補題
   Tr(CA/B²)=h mod 2。
4. **定理E (1直線あたり計数)**: 補題W (σ₂′=c の ordered distinct
   triple は全 c で (q−1)(q−2) 個)・補題Y (triple は √c を含まない)
   ・ρ=x/y パラメタ化により、全カテゴリ×直線クラスの閉形式を
   直列に導出。
5. **系F**: K1451 §4 の N3 クラス一様性表の全行が全称証明に昇格。

証明の詳細は PROOF.md を参照。

## 検証

- probe_delta_forms.py: 125/125 PASS (q=4,8,16,32,64 で閉形式・像・
  補題V・計数を照合)。2走 byte 同一。
- verify_delta_forms.py: 独立実装 (別既約多項式・log表・ガウス消去)。
  15/15 ALL_OK。GF(4)⁴/GF(8)³ 全点評価は多項式次数 < q により
  恒等式検証が厳密。2走 byte 同一。
