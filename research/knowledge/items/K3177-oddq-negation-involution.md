successfully downloaded text file (SHA: aa75f2b9086dc18c6ae733f331cec3740ca62ccd)successfully downloaded text file (SHA: ae37d7004199c0839cc6e5ef0802ac954d68d140)
---
id: K3177
title: "半周期シフト対合(奇数qノルム模型・全奇素数qでproved): ζ=g2^(q−1)は位数q+1でζ^h=−1(Lemma ZETA・h=(q+1)/2)。類シフトc↦c+hは対合を誘導し、閉形式T(c)=−Tr(m²·ζ^(c+h))/2(K3099 MUと同型の模型規約)からT(c+h)=−T(c)(NEG-class)。ペアへの降下s(pair(c))=pair(c+h)はwell-definedな対合でtP(s(P))=−tP(P)(NEG-pair・K3099 MUの軌道定数トレースからT(c)=T(d−c)で降下)。行側ではτ_{ρ(j)}=s(τ_j)なる行ρ(j)がt_{ρ(j)}=−t_jを満たす(NEG-row・K3109 t_P(τ_j)=t_jとNEG-pairの合成)。系SUM: 全ペアのtPの総和≡0 (mod q)(0400z出力のsum_t_mod_q=0の説明)。補題V-SQ: V={x∈GF(q⁴)*: x^(q²)=−x}はK*上1次元で、x∈Vならx²∈K*は非平方(x²=w²⟹x=±w∈K⟹x=0で矛盾)。系d奇数: 模型定数τ=y^(q²)−y∈VよりKlog(τ²)は奇数、q+1の偶性からdは奇数(全奇素数q)。系tP=0二分法: sの不動ペア⟺2c≡d−h可解⟺h奇数⟺q≡1 (mod 4)で、不動⟺tP=0(K3099 R4のtP相異なる性から)。よってtP=0ペアが存在するのはq≡1 (mod 4)のとき、かつそのときちょうど1個。q≡3 (mod 4)ではどのペアもtP≠0"
kind: proposition
status: proved
topics: [geometry, number-theory, algebra]
aliases:
- NEG main theorem (proved): the half-period class shift c -> c+h (h = (q+1)/2) is an involution acting by sign flip on the class t-values, T(c+h) = -T(c) for every class c, in both the model convention T(c) = -Tr(m2*zeta^(c+h))/2 and the published convention t_P(c) = Tr(m^2*zeta^c)/2 (K3099); it descends to a well-defined involution s on class pairs, s(pair(c)) = pair(c+h), with tP(s(P)) = -tP(P) for every pair P (descent uses the K3099 Lemma MU orbit-constant trace T(c) = T(d-c)); row side: the row rho(j) with tau_{rho(j)} = s(tau_j) satisfies t_{rho(j)} = -t_j (NEG-row, composition of K3109 t_P(tau_j) = t_j with NEG-pair)
- Corollary SUM (proved): the sum of tP over all pairs is 0 mod q (each s-orbit contributes tP + (-tP) = 0; fixed pairs have tP = 0), explaining the sum_t_mod_q = 0 field recorded without explanation in the 0400z zerosum_partitions.json for every q
- Lemma ZETA (proved, one line): zeta = g2^(q-1) has order (q^2-1)/gcd(q^2-1,q-1) = q+1 and zeta^h = -1 (the unique order-2 element of GF(q^4)*)
- Lemma V-SQ (proved): V = {x in GF(q^4)* : x^(q^2) = -x} (the (-1)-eigenspace of the q^2-Frobenius) is 1-dimensional over K* = GF(q^2)*, and for every x in V the square x^2 is a NONSQUARE of K*: (x^2)^(q^2) = x^2 puts x^2 in K*, and x^2 = w^2 with w in K* forces x = +-w in K, i.e. x^(q^2) = x = -x, i.e. x = 0, contradiction; equivalently Klog(x^2) is an odd power of g2 for every x in V
- Corollary d-odd (proved, universal): the model constant tau = y^(q^2) - y lies in V, so Klog(tau^2) is odd; since q+1 is even, the canonical representative d of Klog(tau^2) mod (q+1) is odd, for every odd prime q (verified V6 at q = 5..23 by discrete-log parity AND by exhaustive square-root search over K*)
- Corollary tP=0 dichotomy (proved): s(P) = P iff 2c = d - h is solvable iff 2 | (d - h) iff h odd iff q = 1 (mod 4); and s(P) = P iff tP(P) = 0 (=> by tP = -tP, <= by tP injectivity on pairs, K3099 R4); hence a pair with tP = 0 exists iff q = 1 (mod 4), and is then unique (the two solutions of 2c = d - h differ by h and give the same pair); for q = 3 (mod 4) no pair has tP = 0
- Corollary RHO-FIX (proved): the row involution rho(j) (tau_{rho(j)} = s(tau_j), an involution since tau is a bijection rows -> pairs, K3109) has exactly ONE fixed row iff q = 1 (mod 4) (the row whose tangent pair is the tP = 0 pair) and NONE iff q = 3 (mod 4) (h even, h/2 row orbits); a fixed row would force t_j = tP(tau_j) = 0
- Computed N9 (q = 3 mod 4, 7 primes): the per-pair E-column equal count is EXACTLY h/2 for EVERY pair P (uniform, stronger than the h^2/2 aggregate): the E columns at P and s(P) agree on exactly h/2 rows and are negated on exactly h/2 rows (q = 3, 7, 11, 19, 23, 31, 43); non-uniform for q = 1 (mod 4)
- Computed N10 (w-law dichotomy): w_j(P) := E[j][P]*E[j][s(P)] satisfies w_{rho(j)}(P) = -w_j(P) for EVERY row j and pair P when q = 3 (mod 4) (0 violations, q = 3..43); N9 follows by summing w over rows. For q = 1 (mod 4) the law fails on ALL non-fixed row orbits (violations = total). Bare Delta-level laws (Delta(rho(j), i) = +-Delta(j, i+h) etc., L1-L4) are FALSE (probe_delta_rho.py, q = 5..19), so the law lives at the u-normalized E level
- Computed observation (NOT proved, 4 cases q = 11, 17, 41, 59): the canonical zero-sum block structure of K3163 is s-compatible: q = 11 all three blocks s-closed (each a single s-orbit {t, -t}); q = 17, 41 s exchanges two blocks and fixes the third, the s-closed block containing the unique tP = 0 pair; q = 59 (dim ker B = 4, first dim-4 case) s exchanges the two atom triples block-by-block (s(B_i) = B_{7-i} on the 6 zero-sum atoms of size h/6). In all 4 cases s permutes the nonzero vectors of ker2 B(E), i.e. s(ker2 B(E)) = ker2 B(E) (the unproved step for a universal statement; 1200z: this step is now a PROVED implication from T3-RANK1, K3184 T3-INV, with T3-RANK1 verified 0 fails at all 15 saved primes q <= 61). Zero-sum is s-invariant (NEG-pair)
- Negative results (computed, recorded to prevent re-search): epsP, u_P and the (sel, dl) secant data have NO uniform entrywise law under s; the E-column relation E[j][s(P)] = +-E[j][P] is vacuous as stated (E entries are +-1); only the aggregate counts carry content: for q = 3 (mod 4) the E columns at P and s(P) are entrywise equal on exactly h^2/2 rows and negated on exactly h^2/2 rows (q = 3, 7, 11, 19, 23, 31, 43), residual lead
relations:
  - type: refines
    target: K3099
    note: "NEG-pairはK3099 MUの軌道定数トレース(Tr(m²ζ^j)=Tr(m²ζ^{d−j}))によるペアへの降下と、閉形式t_P=Tr(m²ζ^{i(P)})/2への半周期シフトの作用の明示化。tP=0二分法の(<=)方向はK3099 R4(tPの相異なる性)を使用"
  - type: depends_on
    target: K3109
    note: "NEG-row t_{ρ(j)}=−t_j は K3109 t_P(τ_j)=t_j と NEG-pair の合成"
  - type: related
    target: K3163
    note: "正準零和ブロック構造のs適合性(computed・4例、q=59はdim 4で原子6個のブロック交換 s(B_i)=B_{7-i})。残る未証明ステップは s(ker2 B(E))=ker2 B(E)"
  - type: related
    target: K3164
    note: "q=59 (h=30, 3|h) の3|h不十分性6例目テストとU1証明書のq<=59拡大は本項目と同じキット(0830z)で実施"
  - type: related
    target: K3174
    note: "pencil側での対合の形式(Δ_{c+h}(t)とΔ_c(−t)の関係)は未確定の残リード(notes §8(d))"
  - type: related
    target: K3176
    note: "0800z残課題(c) q=59抽出・(d) ker B零和3分割t空間構造のうち(d)に着手し、(c)も同時実施"
  - type: related
    target: K3179
    note: "N10 (w_{rho(j)}=−w_j iff q≡3 mod 4) は普遍 w-法則 UW (w_{rho(j)}=χ(−1)·w_j・全素数) の q≡3 mod 4 影だった (0930z・K3179)。N9 は UW の証明済み帰結として導出可能。s(ker2 B(E))=ker2 B(E) の証明ルートは UW 単独では不十分 (1200z・K3184: h=4 完全列挙で UW 類 4096 中 1024 が s 非不変カーネルの抽象反例)、正しいレバーは T3-RANK1 (T3-INV・proved 含意・T3-RANK1+μ-law から UW も従う)"
  - type: related
    target: K3184
    note: "残課題 (a) s(ker2 B(E))=ker2 B(E) の全称化が T3-INV (T3-RANK1 ⟹ s(ker)=ker・proved 含意) で解消。T3-RANK1 は q<=61 全保存素数で 0 失敗 (1100z C5 の q<=23 から拡大・q=59 dim-4 を含む)。負の結果: 行内チャート w の rank-1 (Case B) は 12/15 素数で反例"
artifacts:
  - path: research/experiments/oddq-neginv-q59-0830z-20261224/scripts/verify_neginv.py
    role: verifier
    note: "クラスレベル検証器 V1-V8 (模型定数から独立実装・保存データ非依存): V1 ζ位数・V3 ペアwell-defined・V4 NEG・V5 抽出tP突合せ・V6 τ²非平方(全平方根探索含む)・V7 V標本・V8 不動ペア⟺tP=0⟺q≡1 mod 4。q=5..23 ALL PASS"
  - path: research/experiments/oddq-neginv-q59-0830z-20261224/scripts/analyze_neginv.py
    role: verifier
    note: "ペアレベル分析 N1-N8 (抽出データ q=3..43): N1 対合・N2 tP反転・N5 E列適合計数・N6 正準ブロックのs作用・N7 行反転・N8 総和0"
  - path: research/experiments/oddq-neginv-q59-0830z-20261224/outputs/neginv_analysis.json
    role: data
    note: "N1-N8 全データ (q=3..43, 13素数)"
  - path: research/experiments/oddq-neginv-q59-0830z-20261224/outputs/verify_neginv.json
    role: data
    note: "V1-V8 全データ (q=5..23, fails 0)"
  - path: research/experiments/oddq-neginv-q59-0830z-20261224/notes/notes-0830z.md
    role: proof
    note: "証明: §1 ZETA・§2 NEG-class/pair/row/SUM・§3 V-SQ・§4 d奇数・§5 tP=0二分法・§6 正準分割適合性(computed)・§8 残リード"
  - path: research/experiments/oddq-snf-wlaw-0930z-20261224/notes/notes-0930z.md
    role: proof
    note: "0930z: UW の E/X/λ レベル検証・φ-toolkit 証明と数値検証・N9 帰結の導出・連鎖整列・整列時フリップパリティ (K3179)"
date: 2026-12-24
---

# 半周期シフト対合 (NEG bundle)

## 定理 (proved、全奇素数q)

**Lemma ZETA.** ζ = g2^(q−1) は位数 q+1 を持ち、ζ^h = −1 (h = (q+1)/2)。

証明: ord(ζ) = (q²−1)/gcd(q²−1, q−1) = q+1。(ζ^h)² = ζ^(q+1) = 1 かつ
ζ^h ≠ 1 (0 < h < q+1) より ζ^h は GF(q⁴)* の位数2元 = −1。∎

**NEG-class.** 全ての類 c ∈ Z/(q+1) で T(c+h) = −T(c)。
模型規約 T(c) = −Tr(m²ζ^(c+h))/2 では ζ^h = −1 と Tr の GF(q) 線形性で
2行。出版規約 (K3099) t_P(c) = Tr(m²ζ^c)/2 でも同じ2行で成立。

**NEG-pair.** s(pair(c)) := pair(c+h) はペア集合上の well-defined な対合で
tP(s(P)) = −tP(P)。well-defined は c′ = d−c に対し
c′+h = d−(c+h) (差 2h = q+1 ≡ 0)。ペアへの降下は K3099 MU の軌道定数
トレース T(c) = T(d−c) から。

**NEG-row.** τ_{ρ(j)} = s(τ_j) なる行 ρ(j) は t_{ρ(j)} = −t_j
(K3109 t_P(τ_j) = t_j と NEG-pair の合成)。

**系 SUM.** 全ペアの tP の総和 ≡ 0 (mod q)。s-軌道 {P, s(P)} は
tP + (−tP) = 0、不動ペアは tP = 0。0400z の zerosum_partitions.json
が全 q で記録していた sum_t_mod_q = 0 の説明。

**Lemma V-SQ.** V := {x ∈ GF(q⁴)* : x^(q²) = −x} は K* 上 1 次元で、
x ∈ V なら x² ∈ K* は非平方。
証明: frob2 の (+1) 固有空間は K なので (−1) 固有空間 V は
GF(q) 次元 2 = K 次元 1。x² = w² (w ∈ K*) なら (x−w)(x+w) = 0 より
x = ±w ∈ K、すると x^(q²) = x = −x で x = 0、V ∩ K* = ∅ に矛盾。∎

**系 d 奇数.** τ = y^(q²) − y ∈ V (τ^(q²) = −τ, τ ≠ 0) より Klog(τ²) は
奇数。q+1 が偶数なので d の正準代表は奇数 (全奇素数 q)。

**系 tP=0 二分法.** s(P) = P ⟺ 2c ≡ d−h (mod q+1) 可解 ⟺ 2 | (d−h)
⟺ h 奇数 ⟺ q ≡ 1 (mod 4)。かつ s(P) = P ⟺ tP(P) = 0
((=>) tP = −tP、(<=) tP のペア上単射性 K3099 R4)。
よって **tP = 0 ペアの存在 ⟺ q ≡ 1 (mod 4)**、存在するとき一意
(2c ≡ d−h の2解は h だけ違い同じペア)。q ≡ 3 (mod 4) では
全ペア tP ≠ 0。

**系 RHO-FIX.** 行対合 ρ (NEG-row) は q ≡ 1 (mod 4) のとき
ちょうど1つの不動行を持ち（tP=0 ペアを接線ペアとする行）、
q ≡ 3 (mod 4) では不動行なし（h 偶数なので h/2 個の行軌道）。
不動行は t_j = tP(tau_j) = 0 を強制するので二分法から従う。

## 計算観測 (computed)

**N9（q≡3 mod 4・7素数）**: ペアごとの E 列一致数は全ペアで
ちょうど h/2（一様・集計 h²/2 ではなくペアレベルで正確）。
q ≡ 1 (mod 4) では非一様。

**N10（w-法則の二分法）**: w_j(P) := E[j][P]·E[j][s(P)] とすると
q ≡ 3 (mod 4) では全行 j・全ペア P で w_{ρ(j)}(P) = −w_j(P)
（q=3..43 で違反0）。N9 は w の行和 = 0 から従う。
q ≡ 1 (mod 4) では非不動行軌道すべてで失敗（違反 = 全数）。
生 Delta レベルの法則 (L1-L4) は偽（probe_delta_rho.py・q=5..19）
なので、この法則は u 正規化済み E レベルで成立する。

**正準零和ブロック構造 (K3163) の s 適合性（4例）**: q=11 は
3 ブロックすべて s-閉（各ブロックが単一 s-軌道 {t, −t})、
q=17, 41 は 2 ブロックを交換し残り 1 ブロックを固定
(s-閉ブロックは tP=0 ペアを含む)、**q=59 (dim ker B = 4・0830z
抽出) は原子 6 個 B1..B6 (サイズ h/6=5・各々零和) に分割され
s は2つのトリプルをブロックごとに交換 (s(B_i) = B_{7−i})**。
全 4 例で s は ker2 B(E) の非零ベクトルを置換する
(s(ker2 B(E)) = ker2 B(E))。零和は s-不変 (NEG-pair) なので
s は零和ブロックを零和ブロックに写す。未証明のステップは
s(ker2 B(E)) = ker2 B(E) の全称化 (notes §8(a))。

**負の結果** (再探索防止のため記録): epsP・u_P・(sel, dl) には s の
もとでの一様な成分ごとの法則なし。E[j][s(P)] = ±E[j][P] は E の
成分が ±1 であるためそのままでは空虚。

## 検証

- verify_neginv.py (模型定数からの独立実装): q = 5..23 で V1-V8
  ALL PASS。V6 は離散対数の偶奇と K* 全平方根探索の両方で確認。
  V8 は q ≡ 1 (mod 4) で不動ペア = tP=0 ペアがちょうど1個、
  q ≡ 3 (mod 4) で両方空。
- analyze_neginv.py (抽出データ): q = 3..43 の 13 素数で N1・N2・N7・
  N8 全 PASS、N9/N10 の一様性・w-法則・ρ 不動行数を記録、N6 は
  dim ker B = 2 の 3 例 (11, 17, 41) で適合性を確認。
- probe_delta_rho.py (模型から直接): q = 5..19 で ρ 対合・不動行数
  (q≡1 mod 4 で1個) を確認、Delta レベル法則 L1-L4 は全て偽。
- 検証は証明の一部ではない。証明は notes-0830z.md §1-§5・§6b。

## 限界

- 正準分割適合性は 4 例 (q=11,17,41,59) の計算観測だったが、1200z に
  T3-INV (K3184) により s(ker2 B(E))=ker2 B(E) は T3-RANK1 への
  proved 含意になった (T3-RANK1 検証 q<=61・conjectured のまま)。
- N9/N10 は有限確認だったが、0930z に N10 は普遍 w-法則 UW
  (K3179: w_{ρ(j)} = χ(−1)·w_j・q=3..61 の全 17 素数で 0 失敗)
  に鋭化され、N9 は UW の証明済み帰結になった。UW 全称証明は
  K3179 §限界 (連鎖整列・整列時フリップパリティ・非整列 u 補償)。
- pencil 側の対合形式 (K3174 PN との合成) は次回リード。
