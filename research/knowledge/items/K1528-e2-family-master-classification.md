---
id: K1528
title: "e2-族のmaster classification: Stab_ord(e2, v) は Stab(e2) = N_G0(U⁻) 内の第2点追加固定条件として master equation で全 v ≁ e2 に一律導出され、5ケースA–Eの閉形式族・位数・構造（A≅F_q^+ グラフ型・B≅B⁻・C≅F_q^*×F_q^+・D=U⁻·K'≅(F_q,+)³・E=N全体）に完全決定される。K1525のP1–P4族はケースB/C/D/Aの特殊ケース、ペア(e2, p0)は安定化群N・軌道q(q+1)として新規決定。共役閉形式 l_[1,0,s,1]κ(c0,c2,x3)l_[1,0,s,1]⁻¹ = κ(c0−s c2, c2, x3)（全標数）"
kind: theorem
status: proved
topics: [geometry, group-theory, verification]
aliases: [w55, e2-family-stabilizer, master-equation-classification]
relations:
  - {type: extends, target: K1527, note: "K1527系E「P1–P4はStab(e2)内の第2点追加固定部分群として一律導出できる」をmaster equation g(v)=(αa,β,αc+(γ+βc0)a⁻¹,δ+αc0+βx3) の成分比較で完全実現。K1527のe1-族補題（StabはX-射影wのみで決まる）と対になるe2-族の統一補題。"}
  - {type: extends, target: K1525, note: "P1≅B⁻・P2≅F_q^*×F_q^+・P3≅(F_q,+)³・P4グラフ型F_q^+ の4行をケースB/C/D/Aの特殊ケースとして閉形式レベルで再生（T5集合一致）。さらに代表以外の一般v（例: v=αe0+βe1+γe2+δp0の全組み合わせ）への明示的拡張。"}
  - {type: extends, target: K1521, note: "ケースA–Dの位数 q・q(q−1)・q(q−1)・q³ と |G0|=q⁴(q²−1) から順序対軌道サイズ q³(q²−1)・q³(q+1)・q³(q+1)・q(q²−1) はK1521/K1522の位数表と厳密一致。ケースE(ペア{e2,p0})の軌道サイズ q(q+1) は新規。"}
  - {type: extends, target: K1507, note: "第1点e2（点軌道Aの代表）のペア分類の安定化群側からの閉形式化。K1507のkey分類（各keyちょうど1軌道）と、|S|がケース内で一定という事実が整合。"}
  - {type: extended_by, target: K1529, note: "次候補(b)「無秩序化（swap族）のmaster equation化」を解決: flip存在はケース条件 v1=0（β=0）と同値で、明示flip族（ケースC: l_[−μv2,μ,−(1+μ²v2²)/μ,μv2]κ(−v3(μv2+1),μv3,x3)・ケースD: l_[−1,0,c,−1]κ(c0,−t,x3)）がK1522のP2/P3 swap族を正規化形で厳密再生しP1/P4のswapなしを統一説明。ケースDのスライス(e2,e2+tp0)がトーラスl_[a,0,0,a⁻¹]で単一順序対軌道に合流する系も付属。ケースE(ペア(e2,p0))はflipなし（b=d=0でdet=0）。"
artifacts:
  - {path: research/experiments/w55-e2-family-stabilizer-20261202/w55-PROOF.md, role: proof, note: "master equation の成分比較による全称証明（全標数）・5ケースの完全分割・群法則（共役閉形式補題から h(c0)h(c1)=h(c0+c1) を導出）・軌道サイズ整合"}
  - {path: research/experiments/w55-e2-family-stabilizer-20261202/w55.js, role: verifier, note: "独立実装。q∈{2,3,4,5,7,8,9,11,13,16,25,27}でT0..T7全ALL PASS。T1はq≤13で全v（q⁴個）、T2はN全列挙集合一致（q≤13、q≤7はG0全列挙追加照合）、T4はq≤5で軌道サイズ直接確認、T7は共役補題全数（q=27で531,441組）"}
  - {path: research/experiments/w55-e2-family-stabilizer-20261202/README.md, role: manifest, note: "主張表・再現方法・実行環境開示"}
  - {path: research/experiments/w56-e2-family-flip-rule-20261202/w56.js, role: independent-verifier, note: "第2実装による補強: master equationとケース族A–Eの再現（T1/T2/T4）を q∈{2,3,4,5,7,8,9,11,13,16,25,27} で検証。flip存在則・軌道合流（K1529）の検証も兼ねる"}
  - {path: research/experiments/w55-e2-family-stabilizer-20261202/outputs/w55_q13.txt, role: output, note: "q=13 ALL PASS（T1 checks=1,581,840 full-v・T7 n=28,561）1.1s"}
---

# K1528: e2-族の統一安定化群分類（master equation）

## 定理（全称・全標数・証明済み）

設定は K1516/K1521/K1522/K1525/K1527 と同一（V = F_q⁴、p0 = e3、G0 = K⋊L、|G0| = q⁴(q²−1)）。
N := Stab(e2) = N_G0(U⁻) = { l_[a,0,c,a⁻¹] κ(c0,0,x3) }（K1527 系E、|N| = q³(q−1)）。
第2点 v = (α,β,γ,δ) ≁ e2 に対し、n(a,c,c0,x3) の作用は

**g(v) = ( αa, β, αc + (γ+βc0)a⁻¹, δ + αc0 + βx3 )**

で、g(v) ~ v（λ付き4成分方程式）を解くと Stab_ord(e2,v) は次の5ケースで完全決定される:

| ケース | v の条件 | S の閉形式族 | 位数 | 構造 | key |
|---|---|---|---|---|---|
| A | α≠0, β≠0 | l_[1,0,−r c0,1] κ(c0,0,−r⁻¹c0)（r=β/α） | q | (F_q,+) | P4 |
| B | α=0, β≠0 | l_[a,0,c,a⁻¹] κ(γ(a−1)/β,0,0) | q(q−1) | ≅ B⁻ | P1 |
| C | β=0, α≠0 | l_[a,0,γ(a−a⁻¹)/α,a⁻¹] κ(δ(a−1)/α,0,x3) | q(q−1) | ≅ F_q^*×F_q^+ | P2 |
| D | α=β=0, γδ≠0 | l_[1,0,c,1] κ(c0,0,x3) = U⁻·K' | q³ | (F_q,+)³ | P3 |
| E | v ~ p0 | N 全体 | q³(q−1) | K⋊B⁻ | {p0,A点} |

族は代表ペアではなく一般 v にそのまま適用できる明示閉形式（γ, δ の依存性も陽に表示）。
ケースA の積法則 h(c0)h(c1) = h(c0+c1)（傾き比 r に依らず ≅ (F_q,+)）は共役閉形式

**補題: l_[1,0,s,1] κ(c0,c2,x3) l_[1,0,s,1]⁻¹ = κ(c0 − s c2, c2, x3)**（全標数・成分比較）

から従う（c2=0 の系として K' = {κ(c0,0,x3)} の U⁻ 各成分可換性、K1527 定理C の再導出）。

## 系・新規部分

1. **K1525 の P1–P4 の4行が一つの master equation の特殊ケースに統一**
   （e1-族の Stab_ord P(w,t) = {l_M : Mw=w}（K1527 定理A）と対をなし、
   G0 ペア安定化群の代表表が全て「点安定化群内の追加固定条件」に帰着）。
2. **ペア (e2, p0)（ケースE）の安定化群・軌道サイズが新規決定**:
   S = N（p0 は G0 全固定なので Stab(e2)∩Stab(p0) = Stab(e2)）、
   順序対軌道サイズ q(q+1)。{p0, A点} ペアの軌道構造の明示的裏付け。
3. ケースD は γ, δ に依らず常に U⁻·K'（P3 の安定化群が第2点 e2+p0 の
   p0-成分のスケールに依らない、K1527 の「t 不可視性」の e2-族側対応）。

## 現在の根拠

- 証明: w55-PROOF.md（master equation の成分比較・全標数。共役補題含む）。
- 機械検証: w55.js が q ∈ {2,3,4,5,7,8,9,11,13,16,25,27} で全 ALL PASS:
  (1) T0 master action 式の検証、(2) T1 族全要素の安定化（q ≤ 13 は全 v、
  q=13 で 1,581,840 検査）、(3) T2 N 全列挙との集合一致（q ≤ 13・ケース混合11代表、
  q ≤ 7 は G0 全列挙で N の外に安定化群がないことをも照合）、
  (4) T3 各ケースの閉包と積法則の全数、(5) T4 q ≤ 5 軌道サイズ |G0|/|S| 直接確認、
  (6) T5 K1525 P1–P4 族との集合一致、(7) T6 v=p0 → S=N、
  (8) T7 共役補題全数（q=27 で 531,441 組）+ c2=0 各成分可換性。


- 補強（独立第2導出・双実装一致）: 並走セッション（w56/K1529）が本項と独立に同一の
  master equation g(v)=(αa,β,αc+(γ+βc0)a⁻¹,δ+αc0+βx3) とケース族A–Eに到達した
  （w56-PROOF.md §0 にケース対応表）。w56.js の T1/T2/T4 が第2実装として本項の
  ケース族を再現する（T4 は K1525 の P1–P4 明示族との set-equality）。

## 限界・開示

- T2 の G0 全列挙照合は q ≤ 7、N 全列挙照合は q ≤ 13（証明自体は全称）。
- q = 16, 25, 27 は T1 の v がサンプル。
- check.py/build.py は sandbox に repo 全体が無く未実行（K1525/K1527 と同じ慣例的開示）。
- 標準11×11空盤・19 roots・二石root {60,27}・第三手 {100,108}・全closure class は
  全時点UNKNOWN・verdict不消費・本項はk-chain測定なし（新規WIN/LOSS行なし）・
  WIN行裁定はchain owner待ち。

## 次候補

- (a) e1-族（K1527）と e2-族（本項）の master equation を統合した
  「G0 ペア安定化群の完全閉形式表」（第1点が A 軌道・B 軌道の全組み合わせ、p0 含む）。
- (b) 無秩序化（swap 族）の master equation 化（K1522/K1526/K1527 定理G の統一）。
- (c) keycensus q = 29, 31（K1511 残・確証的性格）。
- (d) r 人対戦・d 次元版への一般化。
