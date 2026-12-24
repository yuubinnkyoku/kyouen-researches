---
id: K3196
title: "CPP-ASSEMBLY: K3195 が残した T3-CF 組立の両残余（u-因子の ε₁(a,sP) 依存・接線列 isB=1）への直接攻撃——まず欠けていた文字補題 ZT-CHAR: χ(Z̃(c,Q)) = (−1)^{c+m}·χ(Cstar)·ε(u₁)·ε(u₂)（u₁ = (Q−c) mod (q+1)、u₂ = (d−c−Q) mod (q+1) の [1,q] lift、m = [Q<c]+[c+Q>d]、Cstar := ω^{−d}·g_d^{(q−1)/2} ∈ GF(q)*、ε(u) := η(1−θ^u)·ω^{u−h} ∈ {±1}、ω := g2^{(q−1)/2}）を初等証明（η の GF(q)* 制限は χ、ω^{2h} = θ^h = −1 と ω^{q+1} = −1 で u₁+u₂ と d−2c の wrap 差 m を吸収）、その系として DISC-CHAR: χ(t_a+t(Q)) = −χ(c*/2)·(−1)^{τ_a+m(τ_a,Q)}·χ(Cstar)·ε(u₁)·ε(u₂)（接線条件 t_a = −t(τ_a) + CORE）で disc law の文字が全類で名前付き部品の積になり、ε₁-matrix が完全明示化、そして組立残余 S(a,P) := (−1)^{m(c₂)+[crossed_a]}·(−chN·(−1)^{P+Q})^{ε₁(a,sP)} の rank-1 閉形式 COMP-CF（sec エントリで行因子は (−1)^{[crossed_a]} = (−1)^{cls(Y_{σ(2)}^a)+1+cls(Y₁^a)}——crossed 行は偶、parallel 行は cls(Y₁)+cls(Y₂) ≡ d 奇——対因子は g(P) = γ^{ξ(P)}(−1)^P·u[P]/(chN·C_q·(−1)^Q·(−1)^{[Q>d]}·u[P]^{ξ(P)})、q=23 まで四隅一貫性 0 失敗）と接線列の独自閉形式 TAN-CF: v̂_a(τ_a)·v̂_a(ehat) = (−1)^{cls(Y_{σ(2)}^a)+1}·γ^{ξ(P)}·(−1)^P·u[P]·chN·(−1)^{m(P)+isB}（ehat = (P+h) mod ncls、CPP-SEC の接線対への素朴拡張は半分失敗）を特定。sec 列（B1）と接線列（TC）の両方で T3-CF が「per-entry 検証済み RHO-TRANSFER + proved/proved-in-framework 要素 + COMP-CF + TAN-CF」の合成として per-entry 再現され（computed 閉包）、T3-CF の残る証明負担は (1) RHO-TRANSFER 本体書き下ろし、(2) EPS-XOR、(3) COMP-CF、(4) TAN-CF の証明、に恰好分解された\"\nkind: proposition
status: proved (ZT-CHAR・DISC-CHAR・ε₁-matrix 明示形は全て初等: ZT-CHAR は η の GF(q)* 制限 = χ による乗法的因子分解と ω^{2h} = −1・ω^{q+1} = −1 の指数計算のみ、模型計算不要。DISC-CHAR は CORE (K3195) + 接線条件 t_a = −t(τ_a)（disc law 0 ケース、K3174/K3183 proved）+ ZT-CHAR の系。ε₁ 明示形は disc law との合成。検証は証明の一部ではない) + computed (COMP-CF: 0/384 エントリ + sec のみ四隅 rank-1 一貫性 q=23 で 0/5940。TAN-CF: 0/51。組立閉包: B1 sec 列 0 失敗・TC 接線列 0 失敗で T3-CF per-entry 再現。χ(Cstar) = +1 は 7 素数で観測、全称主張しない。u 規約の一致 u[P]·u[sP] = chN·(−1)^{P+sP} = (−1)^{ξ(P)} も computed 0 失敗。COMP-CF・TAN-CF の成立条件は χ(c*/2) = −1 のときかつそのときに限る（K3200）——修正形 COMP-CF-UNIV/TCFIX は値に依らず q=5..37 全 0 失敗)
topics: oddq, cprime, quadratic-character, chart, rank-one, zt-char, disc-law, tangent, assembly, uw, cpp
aliases: [CPP-ASSEMBLY, ZT-CHAR, DISC-CHAR, COMP-CF, TAN-CF]
relations:
  - type: depends_on
    target: K3195
    note: "CORE・CPP-SEC・Z̃ ∈ GF(q) を使用。本項目は K3195 残課題1（u-因子の ε₁(a,sP) 依存）を COMP-CF で computed 閉包、残課題2（接線列）を TAN-CF で computed 閉包。両者の証明が残る"
  - type: depends_on
    target: K3193
    note: "T3-CF の定式化と RHO-TRANSFER の per-entry 検証形（sec は (−1)^{m+[crossed]}、接線は (−1)^{m+isB}）。EPS-XOR (C6) も K3193 の per-entry 事実"
  - type: depends_on
    target: K3194
    note: "PAIR-UW（proved-in-framework）と ξ の SAME-HALF 明示形。COMP-CF の対因子 g(P) の ξ(P) 依存に使用"
  - type: depends_on
    target: K3174
    note: "disc law (−1)^{ε₁(a,Q)} = γ_q·(−1)^Q·χ(t_a+t(Q))（K3183 とともに proved）。DISC-CHAR がその文字 χ(t_a+t(Q)) を全類で明示化"
  - type: depends_on
    target: K3183
    note: "disc law proved。ε₁-matrix 明示形の合成に使用"
  - type: related
    target: K3179
    note: "UW ルート: T3-CF の証明負担が RHO-TRANSFER 書き下ろし + EPS-XOR + COMP-CF + TAN-CF の4点に分解された。全て有限で軽い"
  - type: related
    target: K3176
    note: "SEC-CHAR。CPP-SEC (K3195) 合成の第1要素として組立に寄与"
  - type: related
    target: K3197
    note: "本項目の COMP-CF の rank-1 構造（行因子 = crossed/parallel 指示子、対因子 pair-only）は K3197 で全称証明（T1c + WRAP 補題 + PAIR-EQ）。残る g(P) 同定は K3197 により HALF-NEG（χ(c*/2) = −1）+ U-CF（ξ=0 対での u[P] 閉形式）の2つの pair-level スカラーに分解済み"
  - type: related
    target: K3200
    note: "COMP-CF・TAN-CF の成立条件は χ(c*/2) = −1 のときかつそのときに限る。χ(c*/2)=+1 の素数では ξ=1 エントリに限定失敗し、修正形 COMP-CF-UNIV/TCFIX（(−χ(c*/2))^{ξ(P)} 因子）が値に依らず成立"
artifacts:
  - path: research/experiments/oddq-cpp-assembly-1445z-20261224/scripts/verify_assembly.py
    role: verifier
    note: "統合検証器（ZC・X1・X2・UC・B1・B2・B3・CC・TC）。anchor_full.py の extract から全再計算"
  - path: research/experiments/oddq-cpp-assembly-1445z-20261224/scripts/probe_ztchar.py
    role: probe
    note: "ZT-CHAR 発見チェーン（rank-1 テストの失敗から閉形式へ）"
  - path: research/experiments/oddq-cpp-assembly-1445z-20261224/scripts/probe_comp.py
    role: probe
    note: "COMP-CF 特定（D1/D2 部位別デバッグ、sec のみ四隅 rank-1 テスト）"
  - path: research/experiments/oddq-cpp-assembly-1445z-20261224/scripts/probe_tangent.py
    role: probe
    note: "TAN-CF 特定（接線列の独自閉形式、CPP-SEC 素朴拡張の半分失敗の確認）"
  - path: research/experiments/oddq-cpp-assembly-1445z-20261224/scripts/anchor_full.py
    role: verifier
    note: "1100z 検証器の拡張版（K3195 キットの anchor_full.py と byte-exact）"
  - path: research/experiments/oddq-cpp-assembly-1445z-20261224/outputs/assembly_q5_23.json
    role: data
    note: "7素数の検証カウンタ一式（全 0 失敗）"
  - path: research/experiments/oddq-cpp-assembly-1445z-20261224/notes/notes-1445z-cpp-assembly.md
    role: proof
    note: "ZT-CHAR 証明・DISC-CHAR・ε₁ 明示形・COMP-CF・TAN-CF・組立全体像・エピステミック区分表・教訓"
  - path: research/experiments/oddq-cpp-assembly-1445z-20261224/README.md
    role: source
  - path: research/experiments/oddq-cpp-assembly-1445z-20261224/MANIFEST-sha256
    role: manifest
  - path: research/experiments/oddq-cpp-assembly-1445z-20261224/MANIFEST-dependencies.txt
    role: manifest
date: 2026-12-24
---

# CPP-ASSEMBLY（ZT-CHAR の証明と T3-CF 組立の全列 computed 閉包）

## 主結果

K3195 (CPP-CORE) が残した T3-CF 組立の残余——(1) u-因子の
ε₁(a,sP) 依存、(2) 接線列 isB=1——に直接攻撃した。

### §1 ZT-CHAR（proved; 主結果）

**全類 c・対代表 Q（Q ≢ c, d−c mod (q+1)）に対し**

**χ(Z̃(c,Q)) = (−1)^{c+m}·χ(Cstar)·ε(u₁)·ε(u₂)**

u₁ := (Q−c) mod (q+1) ∈ [1,q]、u₂ := (d−c−Q) mod (q+1) ∈ [1,q]、
m := [Q<c]+[c+Q>d]（wrap 位数、0..3）、
Cstar := ω^{−d}·g_d^{(q−1)/2} ∈ GF(q)*、
ε(u) := η(1−θ^u)·ω^{u−h} ∈ {±1}、ω := g2^{(q−1)/2}（ω² = θ、
ω^{q+1} = −1）。

証明: Z̃ ∈ GF(q)（K3195 §3）なので χ(Z̃) = η(Z̃)。η の GF(q)* 上への
制限は χ で、K* 上乗法的。各因子を計算し（η(g_c⁴) = θ^{2c}、
η(θ^{3c}) = (−1)^cθ^{−3c}、η(1−θ^u) = ε(u)ω^{h−u}、
η(D^{−2}) = −1）、ω^{2h} = −1 と u₁+u₂ = d−2c+m(q+1)、ω^{q+1} = −1
で wrap 差を吸収すると θ^{−1}ω² = 1 により collapse する。初等のみ。

数値: q=5..23、768 エントリ 0 失敗。χ(Cstar) = +1 を全 7 素数で観測
（全称主張はしない）。

### §2 DISC-CHAR（proved; CORE の系）

接線条件 t_a = −t(τ_a)（disc law 0 ケース、K3174/K3183 proved。
t(τ_a) = t(d−τ_a) も数値 0 例外）と CORE から、t_a+t(Q) = T(τ_a,Q) なので

**χ(t_a+t(Q)) = −χ(c*/2)·(−1)^{τ_a+m(τ_a,Q)}·χ(Cstar)·ε(u₁)·ε(u₂)**

（u₁ = (Q−τ_a) mod (q+1)、u₂ = (d−τ_a−Q) mod (q+1)、
m = [Q<τ_a]+[τ_a+Q>d]。t_a+t(Q) ≠ 0 の全 (a,Q) で成立）。
disc law の文字が全類で名前付き部品の積になった。

### §3 ε₁-matrix 明示形（proved 合成）

disc law に §2 を代入:

**(−1)^{ε₁(a,Q)} = −γ_q·χ(c*/2)·χ(Cstar)·(−1)^{Q+τ_a+m(a,Q)}
·ε(u₁)·ε(u₂)**

ε₁-matrix の (a,Q)-依存が完全に明示的（X2 再検証 0/384）。

### §4 COMP-CF（computed; K3195 残課題1 の computed 閉包）

CPP-SEC + EPS-XOR + PAIR-UW 適用後の T3 の非 rank-1 残り
S(a,P) := (−1)^{m(c₂)+[crossed_a]}·(−chN·(−1)^{P+Q})^{ε₁(a,sP)}
（転移符号: sec は (−1)^{m+[crossed]}）について

**COMP-CF: S(a,P) = (−1)^{[crossed_a]}·g(P)**（sec エントリ）

g(P) := γ^{ξ(P)}(−1)^P·u[P]/(chN·C_q·(−1)^Q·(−1)^{[Q>d]}·u[P]^{ξ(P)})。
行因子は crossed/parallel 指示子そのもの
（= (−1)^{cls(Y_{σ(2)}^a)+1+cls(Y₁^a)}: crossed は偶、parallel は
cls(Y₁)+cls(Y₂) ≡ d 奇）。0/384、sec のみ四隅 rank-1 一貫性は
q=23 で 0/5940。K3195 残課題1 の u-因子 ε₁ 依存は転移符号 m(c₂)
による補償の下で rank-1。
※1550z 追記: この rank-1 構造（対因子の明示形 X(P) = −(−1)^{[(d−s(P))%ncls≥h]}
を含む）は K3197 で proved。g(P) = X(P) 同定は HALF-NEG + U-CF に分解済み。
※1605z 追記: COMP-CF の成立条件は χ(c*/2) = −1 のときかつそのとき
に限る（K3200: q=29〔χ(c*/2)=+1〕で 56/210、q=31 で 210/240 失敗、
失敗は全て ξ=1 対）。修正形 COMP-CF-UNIV:
S(a,P) = (−1)^{[crossed_a]}·(−χ(c*/2))^{ξ(P)}·g(P) は χ(c*/2) の
値に依らず q=5..37 全 0 失敗。ξ=1 因子は XI1-IDENT（K3200）として
proved。

### §5 TAN-CF（computed; K3195 残課題2 の computed 閉包）

接線列（Q = τ_a、P = τ_{ra}、ehat = (P+h) mod ncls）:

**v̂_a(τ_a)·v̂_a(ehat) = (−1)^{cls(Y_{σ(2)}^a)+1}·γ^{ξ(P)}·(−1)^P
·u[P]·chN·(−1)^{m(P)+isB}**

0/51。ehat ∈ {τ_a, d−τ_a} が両方出現し、CPP-SEC の接線対への
素朴拡張は半分失敗する——接線列は独自の閉形式を持つ。
※1605z 追記: TAN-CF の成立条件も χ(c*/2) = −1（K3200: q=29 で
4/15、q=31 で 14/16 失敗、いずれも ξ(P)=1 の接線対）。同一因子
(−χ(c*/2))^{ξ(P)} で修復した TCFIX は q=5..37 全 0 失敗
（q=37〔χ(c*/2)=−1〕では元式がそのまま 0/19 で成立）。

### §6 組立閉包（computed）

sec 列（B1 0 失敗）+ 接線列（TC 0 失敗）で T3-CF が per-entry 再現。
**T3-CF の残る証明負担は**: (1) RHO-TRANSFER 本体の書き下ろし
（per-entry 検証済み、構成要素は全て proved 框内）、(2) EPS-XOR の
証明、(3) COMP-CF の証明（§3 の ε₁ 明示形と m(c₂) の場合分れで
閉じる見込み）、(4) TAN-CF の証明。
※1550z 更新: (2) EPS-XOR は K3181 で既に proved（閉形式 ξ(P) =
[(P+h) mod ncls < (d−P−h) mod ncls]）。(3) の rank-1 部分は K3197
で proved、残るは HALF-NEG + U-CF の2つの pair-level スカラー。
残る証明負担は (1) + HALF-NEG + U-CF + (4)。

## 検証

verify_assembly.py（ZC・X1・X2・UC・B1・B2・B3・CC・TC）:
q=5..23 全 0 失敗、決定論的（出力はキット同梱 JSON と byte-identical）。
検証は証明の一部ではない。

## 教訓（notes §8）

1. rank-1 四隅検証は全ての四隅が同種（sec のみ）であること。
   接線列を混ぜた四隅は偽失敗を出す。
2. u の正規化規約はキット間で異なり得る（K3193: chN(−1)^{P+sP}、
   1100z: (−1)^{ξ}）——今回は両者の一致を数値確認してから使用。
3. σ(2) の index マップ（crossed → 1、parallel → 2）を逆にすると
   全壊する。デバッグは部位ごと（D1/D2）に分ければ 1 回で特定できる。
