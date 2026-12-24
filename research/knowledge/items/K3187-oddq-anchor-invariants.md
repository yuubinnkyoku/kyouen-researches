---
id: K3187
title: "ANCHOR-INVARIANTS: ANCHOR-SWAP (K3181 C2) の存在部を proved 化（PHI-EQV: φ(y)=y^q/y により GF(q)* 倍比例 ⟺ クラスシフト cls(Y_i^{ρa}) = cls(Y_{σ(i)}^a)+h、存在は ρ のペアレベル定義 + census 全単射 F1/F2 から従う）・不変量積公式 κ₁κ₂ = −(−1)^{flip}·det^{ρa}/(η·det^a)（det = kdet(Y₁,Y₂) = −4sC²/4A³）・C2b を χ(det^a·det^{ρa}) = +1(chN) に簡約・T-NEG t_{ρa} = −t_a（proved）・S2-LAW s² = A²+BC = α_q t_a² + β_q（K3188 で proved・閉形式 α_q = 1/(4·disc)、β_q = −N(μ²)/(4·disc)、χ(α_q) = −1・χ(β_q) = chN）・PAR-CHAR σ = id ⟺ ペア内ちょうど1つの C0+ 行（K3188）・C2b 全ペアタイプ proved（K3189 C2b-ALL）"
kind: proposition
status: proved (PHI-EQV, C2-EXIST mod F1/F2, D-FORM, KAP-PROD, S-CHI, T-NEG, FIXED-CHAR, S2-LAW→K3188 で proved, S-SIGN→K3188 で proved, C2b-ALL→K3189 で proved) + proved-in-framework (PAR-CHAR→K3188) + verified (TAU0-C0, PAR-MIX は PAR-CHAR に吸収)
topics: oddq, cprime, quadratic-character, anchor, involution, chart, invariant, norm-model
aliases: [ANCHOR-INVARIANTS, PHI-EQV, C2-EXIST, D-FORM, KAP-PROD, S-CHI, T-NEG, S2-LAW, S-SIGN, C2B-NN, FIXED-CHAR, TAU0-C0, PAR-MIX]
relations:
  - type: related
    target: K3188
    note: "残課題 §10-1（S2-LAW の形式的証明と閉形式）と §10-3（parallel の特徴づけ PAR-CHAR）は K3188 で閉鎖。S2-LAW は verified → proved、S-SIGN は derived → proved に昇格。混合ペア C2b（§10-2）は PAR-CHAR + D-FORM により単一符号法則 χ(A_{C0})·χ(s_{Cn}) に簡約済みだったが、K3189 がその両分枝で χ(A) がキャンセルすることを示し閉鎖"
  - type: related
    target: K3189
    note: "残課題 §10-2（混合ペアを含む全ペアタイプの C2b）は K3189 C2b-ALL で閉鎖。§10 の残りは κ₁ 単独の値公式（§10-4）のみ。χ(η) = −1 補題（CHI-ETA）も K3189 で proved"
  - type: related
    target: K3190
    note: "残課題 §10-4（κ₁ 単独の値公式）に構造的進展: K3190 KAP-SCALE により κ₁ の値は行内スカラー kap_i ∈ GF(q)* と既知定数 N(g2) の既知冪に完全分解され、未知は行あたり1ビット u_a = χ(kap₁^a) に純化（閉鎖ではない）。行内スカラー積の閉形式 kap₁kap₂ = W·P/g2^{c₁+c₂}（KAP-PROD-R）と純行不変量 χ-恒等式 χ(r_a)χ(r_{ρa})(−1)^{w₁+w₂} = −1（SCALE-C2B）も K3190"
  - type: related
    target: K3191
    note: "残課題 §10-4 の χ レベル調査: N-ANCHOR-GEN（χ(N(y)) = (−1)^{cls(y)}、全 y ∈ K*）でノルム文字因子の情報量が特徴づけられ、C=0 行は C0-KAP で u_a = χ(A)·χ(kapNu) に帰着（11/11）、C≠0 行は 33因子 ≤4 因子積の拡張負探索で積形公式なし。§10-4 自体は未閉鎖だが、RHO-TRANSFER がペア積のみを必要とするなら不要になる可能性（K3191 §4）"
  - type: related
    target: K3192
    note: "RHO-PATH により §10-4 は UW (K3179) の critical path から外れた: RHO-TRANSFER 式の χ(κ₁(a)) は P に依存しない行分離符号で T3 レベルの積（T3-UW・長方形条件）でキャンセルし、UW ルート（RHO-TRANSFER + T3-RANK1）は κ₁ 値公式を必要としない。§10-4 が依存になるのは正確値版の転送（E の ρ 行の値再構成）のみ。K3190/K3191 の行内スカラー分解と負探索は §10-4 の理解としてそのまま価値を保つ"
  - type: proves
    target: K3181
    note: "1100zノート§8残課題1「ANCHOR-SWAPの証明」の存在部を解決（κ_i ∈ GF(q)* の存在）。C2b χ(κ₁κ₂) = −1 は行不変量の χ-恒等式 χ(det^a·det^{ρa}) = +1(crossed)/chN(parallel) に簡約され、C≠0–C≠0 ペアでは S2-LAW + T-NEG により自動成立（q≡3 mod 4 では crossed 強制）。混合ペアを含む全ケースは K3189 C2b-ALL で proved。残る: κ₁ の値公式"
  - type: depends_on
    target: K3181
    note: "UNIF-HALFBIT（全ケース proved、接線類の組 = {cls(Y₁),cls(Y₂)}）が C2-EXIST 証明の脚。RHO-TRANSFER の証明負担は本項目で「混合ペアの C2b χ-恒等式 + κ₁ 値公式 + チャート rank-1 恒等式」に縮小し、そのうち C2b は K3189 で閉鎖"
  - type: depends_on
    target: K3183
    note: "T-NEG の証明は大域類 t の閉形式 t(c) = (q−tr(m2·θ^c))/2（0500z 系、T1c 証明キットでも使用）に依存。θ^h = −1 から t(c+h) = −t(c)"
  - type: related
    target: K3177
    note: "ρ/s 対合の構造（NEG バンドル）の上に、T-NEG（t レベルの符号反転）と S2-LAW（s² の t² アフィン公式）が加わった。ρ-不動行は t_a = 0・2τ_a ≡ d−h・crossed・κ₁κ₂ = η^{-1}"
  - type: related
    target: K3185
    note: "同じ 1330z セッションの TAN-C0 と合わせ、K3181 バンドルの残課題 §8-1（存在部）と §8-3 が閉鎖。§8-2（ディスク法則の χ レベル）は K3174/K3183 で既に閉鎖済み"
  - type: related
    target: K3186
    note: "並走 1400z セッションの TAN-C1。C=0 行の両接線類で錨の厳密等式（c₀: y₀ = A/γ_{c₀}、c₁: y₁ = −A/α）が確定したことで、残課題2「混合ペア（C=0 を含む）の C2b」の C=0 側が行データから直接読める（det^a = 4A³、χ(A) = χ(−y₁α) = χ(y₀γ_{c₀})）——K3189 C2b-ALL で閉鎖済み"
artifacts:
  - path: research/experiments/oddq-anchorinv-1330z-20261224/notes/notes-1330z.md
    role: proof
    note: "証明ノート: §1 PHI-EQV・§2 C2-EXIST（mod F1/F2）・§3 D-FORM・§4 KAP-PROD・§5 S-CHI・§6 T-NEG/FIXED-CHAR・§7 S2-LAW（検証表・普遍性・系 S-SIGN/C2B-NN）・§8 構造観察（TAU0-C0, PAR-MIX）・§10 残課題"
  - path: research/experiments/oddq-anchorinv-1330z-20261224/scripts/check_anchor_invariants.py
    role: verifier
    note: "新恒等式群の per-row 検証器（D-FORM, KAP-PROD, S-CHI, PHI クラスシフト, T-NEG, FIXED, F1/F2 構造）。q=5..23 の 51 行、全 0 失敗"
  - path: research/experiments/oddq-anchorinv-1330z-20261224/scripts/probe_s2_law.py
    role: verifier
    note: "S2-LAW の普遍性プローブ: census と無関係の乱数正規化対 (u0,v0) でも s² = α_q t² + β_q が成立（416/416、0 失敗、seed 固定・再現可能）。S2-LAW が正規化写像の代数恒等式であることを示す（証明自体は K3188）"
  - path: research/experiments/oddq-anchorinv-1330z-20261224/outputs/anchor_invariants.json
    role: data
    note: "q=5..23 の per-row 完全記録（A,B,C,s,s²,t,det,flip,κ₁κ₂,sig,接線類,τ,ρ）。K3188 の 51 行 end-to-end 検証と K3189 の C2b-ALL 検証でも使用（sha256 一致確認済み）"
  - path: research/experiments/oddq-anchorinv-1330z-20261224/outputs/s2_law_universal.json
    role: data
    note: "S2-LAW 普遍性プローブの記録（α_q, β_q の表を含む）"
date: 2026-12-24
---

# ANCHOR-INVARIANTS: ANCHOR-SWAP 存在部の証明と C2b の不変量簡約

## 定理（PHI-EQV; proved）

φ: K* → μ_{q+1}, φ(y) := y^q/y とおくと、φ(κy) = φ(y)（κ ∈ GF(q)*）、
φ(g_c) = θ^c（θ = g2^{q−1}）、φ(τ_K) = τ_K^{q−1} = −1 = θ^h。
ゆえに z = κ·τ_K·y（κ ∈ GF(q)*）⟺ cls(z) = cls(y)+h (mod ncls)。
**ANCHOR-SWAP の存在部はクラスシフトと完全同値であり、K レベルの
比例はクラス情報を 1 ビットも超えて持たない。**

## 定理（C2-EXIST; proved mod F1/F2）

ρa := 接線ペアが s(τ_a) の行（census 全単射 F1: asym 行 ↔ 接線ペア、
F2: 行の接線類 = ペアの 2 類、ともに q≤23 で機械検証済み）とすると、
κ_i(a) ∈ GF(q)* と σ(a) ∈ {id, swap} が存在して
Y_i^{ρa} = κ_i·τ_K·Y_{σ(i)}^a。
証明: ペア s(τ_a) の 2 類 = {c+h : c ∈ ペア τ_a の 2 類}（2h ≡ 0）、
UNIF-HALFBIT により行 ρa の接線類の組 = {cls(Y₁^{ρa}), cls(Y₂^{ρa})}、
cls(Y₁^a) ≠ cls(Y₂^a)（det(Y₁,Y₂) ≠ 0）より σ が定まりクラスシフトが
成立、PHI-EQV で κ_i ∈ GF(q)* を得る。

## 定理（D-FORM / KAP-PROD / S-CHI; proved）

- kdet(Y₁,Y₂) = −4sC²（C≠0 行）/ 4A³（C=0 行）。
- κ₁κ₂ = −(−1)^{flip}·det^{ρa}/(η·det^a)（flip = [σ=swap]）。
  ρ-不動行では κ₁κ₂ = η^{-1}。
- C2b: χ(κ₁κ₂) = −1 ⟺ χ(det^a·det^{ρa}) = +1（crossed）/ chN（parallel）。
  C≠0 行では χ(det) = chN·χ(s) なので χ(s_a·s_{ρa}) = +1 / chN。
  **この χ-恒等式は全ペアタイプ（Cn–Cn・混合・C0–C0・不動行）で
  K3189 C2b-ALL として proved（混合では χ(A) が両分枝でキャンセル）。**

## 定理（T-NEG / FIXED-CHAR; proved）

- t(c) = (q−tr(m2·θ^c))/2、θ^h = −1 ⟹ t(c+h) = −t(c)。
  接線類のシフト（C2-EXIST の証明で確立）より **t_{ρa} = −t_a**。
  系: ρ-不動行は t_a = 0。
- ρa = a ⟹ 2τ_a ≡ d−h (mod ncls)。不動行は crossed。

## S2-LAW（proved — 証明は K3188）

**s² = A²+BC = α_q·t_a² + β_q**。1330z では 51 行 + 416 乱数対で
verified の普遍代数恒等式として発見された。K3188 (S2-MASTER) で
**t² − 4·Dg²·(A²+BC) = N(W) が ℤ 係数多項式恒等式として proved** され、
閉形式が確定:

  **α_q = 1/(4·disc)（フレームのみで決まる）、β_q = −N(μ²)/(4·disc)**

χ(α_q) = −1（disc 非平方）、χ(β_q) = chN = χ(−1)（μ² は K 非平方、
χ(N(x)) = χ_K(x)）。census FITS 7/7 一致、q=5..31 の 12 素数で
閉形式 == フィットを確認（K3188 キット verify_s2law.py）。

| q | 5 | 7 | 11 | 13 | 17 | 19 | 23 |
|---|---|---|---|---|---|---|---|
| α_q | 3 | 3 | 6 | 2 | 3 | 12 | 19 |
| β_q | 1 | 3 | 10 | 4 | 1 | 13 | 20 |

**系 (S-SIGN; proved に昇格).** S2-MASTER（proved）+ T-NEG（proved）
⟹ s² は ρ-不変 ⟹ sqrt 規約により s_{ρa} = s_a（値として、51/51 検証）。
**系 (C2B-NN).** C≠0–C≠0 ペアでは χ(det^a det^{ρa}) = χ(s_a²) = +1
より、crossed なら C2b 成立。q≡3 mod 4 では parallel との両立不可能性
から crossed が強制。q≡1 mod 4 では C2b ⟺ C≠0–C≠0 ペアが crossed
（データ: 43/43 crossed）。C2b の全ペアタイプでの証明は K3189。

## 構造観察（verified; PAR-MIX は K3188 PAR-CHAR で proved 化）

- TAU0-C0: 接線ペア τ=0 の行は常に C=0（7/7 素数。逆は不成立）。
- PAR-MIX → **PAR-CHAR (K3188, proved in C2-EXIST framework)**:
  σ(a) = id ⟺ ρ-ペアのうちちょうど一方が「C = 0 かつ s = +A」型（C0+）。
  census 51/51（C0+ 行は q=17 row13・q=23 row6 のみ、いずれも
  parallel。C0+ は常に Cn と混合、C0−–C0− ペア（q=13）は crossed、
  C0+–C0+ ペアは非出現）。
- 1330z の open 観察「parallel の完全特徴づけ」は閉鎖。

## 検証

check_anchor_invariants.py: q=5..23、51 行、D-FORM/KAP-PROD/S-CHI/
PHI/T-NEG/FIXED/F1/F2 全 0 失敗。probe_s2_law.py: 416/416。
検証は証明の一部ではない（PHI-EQV〜FIXED-CHAR は紙の証明付き、
S2-LAW は K3188 で記号証明付き、C2b は K3189 で手証明付き）。

## 残課題

1. ~~S2-LAW の形式的証明と (α_q, β_q) の閉形式~~ —— **K3188 で閉鎖**
   （S2-MASTER: ℤ 零多項式、α_q = 1/(4·disc)、β_q = −N(μ²)/(4·disc)）。
2. ~~混合ペア（C=0 を含む）での C2b: χ(A_a·s_{ρa}) の符号法則~~ ——
   **K3189 C2b-ALL で閉鎖**（PAR-CHAR + D-FORM + S-SIGN + s²=A² から
   全ペアタイプで χ(det^a·det^{ρa}) = +1/chN が従う。単一符号法則
   χ(A_{C0})·χ(s_{Cn}) の値の公式そのものは未解決のままだが、C2b の
   証明には不要——χ(A) は両分枝でキャンセルする）。
3. ~~parallel の特徴づけ（PAR-MIX を超える条件）~~ —— **K3188 PAR-CHAR
   で閉鎖**（σ = id ⟺ ペア内ちょうど1つの C0+ 行、51/51）。
   q=29..47 拡大は K3188 §残課題4 に継承。
4. κ₁ 単独の値の公式（RHO-TRANSFER の χ(κ₁) 因子。積公式は KAP-PROD
   で値が決まるが、κ₁ 単独はクラスシフトを超える本物の K レベル情報）。
   **§10 の残課題はこれのみ**（チャート rank-1 恒等式は 1100z §8-4 側）。
   **K3190 KAP-SCALE で進展（未閉鎖）**: κ₁ の値は行内スカラー
   Y_i = kap_i·g2^{c_i}（kap_i ∈ GF(q)*、PHI-EQV の節分解）を用いて
   κ₁ = (kap_1^{ρa}/kap_2^a)·N(g2)^{w₁}（swap; id は同側、
   w₁ = (c₁^{ρa}−c₂^a−h)/(q+1) ∈ ℤ ラップ、χ(N(g2)) = −1）に完全分解
   され、行内スカラー積には閉形式 kap₁kap₂ = W·P/g2^{c₁+c₂}（Y-PROD
   Y₁Y₂ = W·C²/A² から）、χ-恒等式 χ(r_a)χ(r_{ρa})(−1)^{w₁+w₂} = −1
   （SCALE-C2B）が従う。未知は行あたり1ビット u_a = χ(kap₁^a) に純化
   （χ(κ₁) = u_{ρa}·u_a·χ(r_a)·(−1)^{w₁}、χ(r_a) は行データから計算可能。
   18因子行不変量プールの ≤3 因子積では表せない、computed 負探索。
   なお χ(N(Y_i)) = (−1)^{c_i} は恒等式（N-ANCHOR、K3190）で
   u_a の情報は運ばない）。
   **K3191 KAP-CHI-EXT で追加進展（未閉鎖）**: N-ANCHOR-GEN
   （χ(N(y)) = (−1)^{cls(y)}、全 y ∈ K*）によりノルム文字因子は
   すべてクラスパリティと同一。C=0 行は C0-KAP で
   u_a = χ(A)·χ(kapNu) に帰着（11/11）。C≠0 行は 33因子 ≤4 因子積の
   拡張負探索でも積形公式なし（最良 31-32/40）。ペア積 u_a·u_{ρa} も
   27ペアで適合なし。κ₁ χ値公式は積形に存在しない可能性が強く、
   RHO-TRANSFER の再構成（ペア積への集約）が提案されている。
   **K3192 RHO-PATH で位置づけ確定（未閉鎖・格下げ）**: RHO-TRANSFER
   式の χ(κ₁(a)) は P に依存しない行分離符号であり、T3 レベルの積で
   キャンセルする。よって §10-4 は UW の critical path から外れ、
   依存するのは正確値版の転送（E の ρ 行の値再構成）のみ。
   UW ルートの残存未証明要素は単一行チャート rank-1 恒等式
   （1100z §8-4）1つに確定。
