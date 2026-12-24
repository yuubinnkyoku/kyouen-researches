---
id: K3187
title: "ANCHOR-INVARIANTS: ANCHOR-SWAP (K3181 C2) の存在部を proved 化（PHI-EQV: φ(y)=y^q/y により GF(q)* 倍比例 ⟺ クラスシフト cls(Y_i^{ρa}) = cls(Y_{σ(i)}^a)+h、存在は ρ のペアレベル定義 + census 全単射 F1/F2 から従う）・不変量積公式 κ₁κ₂ = −(−1)^{flip}·det^{ρa}/(η·det^a)（det = kdet(Y₁,Y₂) = −4sC²/4A³）・C2b を χ(det^a·det^{ρa}) = +1(chN) に簡約・T-NEG t_{ρa} = −t_a（proved）・S2-LAW s² = A²+BC = α_q t_a² + β_q（普遍代数恒等式、51 行 + 416 乱数対 verified、χ(α_q) = −1・χ(β_q) = chN）"
kind: proposition
status: proved (PHI-EQV, C2-EXIST mod F1/F2, D-FORM, KAP-PROD, S-CHI, T-NEG, FIXED-CHAR) + derived (S-SIGN, C2B-NN; S2-LAW 仮定) + verified (S2-LAW, TAU0-C0, PAR-MIX)
topics: oddq, cprime, quadratic-character, anchor, involution, chart, invariant, norm-model
aliases: [ANCHOR-INVARIANTS, PHI-EQV, C2-EXIST, D-FORM, KAP-PROD, S-CHI, T-NEG, S2-LAW, S-SIGN, C2B-NN, FIXED-CHAR, TAU0-C0, PAR-MIX]
relations:
  - type: closes_task
    target: K3181
    note: "1100zノート§8残課題1「ANCHOR-SWAPの証明」の存在部を解決（κ_i ∈ GF(q)* の存在）。C2b χ(κ₁κ₂) = −1 は行不変量の χ-恒等式 χ(det^a·det^{ρa}) = +1(crossed)/chN(parallel) に簡約され、C≠0–C≠0 ペアでは S2-LAW + T-NEG により自動成立（q≡3 mod 4 では crossed 強制）。残る: 混合ペア（C=0 を含む）の C2b、κ₁ の値公式"
  - type: derived_from
    target: K3181
    note: "UNIF-HALFBIT（全ケース proved、接線類の組 = {cls(Y₁),cls(Y₂)}）が C2-EXIST 証明の脚。RHO-TRANSFER の証明負担は本項目で「混合ペアの C2b χ-恒等式 + κ₁ 値公式 + チャート rank-1 恒等式」に縮小"
  - type: derived_from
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
    note: "並走 1400z セッションの TAN-C1。C=0 行の両接線類で錨の厳密等式（c₀: y₀ = A/γ_{c₀}、c₁: y₁ = −A/α）が確定したことで、残課題2「混合ペア（C=0 を含む）の C2b」の C=0 側が行データから直接読める（det^a = 4A³、χ(A) = χ(−y₁α) = χ(y₀γ_{c₀})）。混合ペアの χ-恒等式の検証・証明に接続"
artifacts:
  - path: research/experiments/oddq-anchorinv-1330z-20261224/notes/notes-1330z.md
    role: proof
    note: "証明ノート: §1 PHI-EQV・§2 C2-EXIST（mod F1/F2）・§3 D-FORM・§4 KAP-PROD・§5 S-CHI・§6 T-NEG/FIXED-CHAR・§7 S2-LAW（検証表・普遍性・系 S-SIGN/C2B-NN）・§8 構造観察（TAU0-C0, PAR-MIX）・§10 残課題"
  - path: research/experiments/oddq-anchorinv-1330z-20261224/scripts/check_anchor_invariants.py
    role: verifier
    note: "新恒等式群の per-row 検証器（D-FORM, KAP-PROD, S-CHI, PHI クラスシフト, T-NEG, FIXED, F1/F2 構造）。q=5..23 の 51 行、全 0 失敗"
  - path: research/experiments/oddq-anchorinv-1330z-20261224/scripts/probe_s2_law.py
    role: probe
    note: "S2-LAW の普遍性プローブ: census と無関係の乱数正規化対 (u0,v0) でも s² = α_q t² + β_q が成立（416/416、0 失敗、seed 固定・再現可能）。S2-LAW が正規化写像の代数恒等式であることを示す"
  - path: research/experiments/oddq-anchorinv-1330z-20261224/outputs/anchor_invariants.json
    role: data
    note: "q=5..23 の per-row 完全記録（A,B,C,s,s²,t,det,flip,κ₁κ₂,sig,接線類,τ,ρ）"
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

## 定理（T-NEG / FIXED-CHAR; proved）

- t(c) = (q−tr(m2·θ^c))/2、θ^h = −1 ⟹ t(c+h) = −t(c)。
  接線類のシフト（C2-EXIST の証明で確立）より **t_{ρa} = −t_a**。
  系: ρ-不動行は t_a = 0。
- ρa = a ⟹ 2τ_a ≡ d−h (mod ncls)。不動行は crossed。

## S2-LAW（verified、普遍）

**s² = A²+BC = α_q·t_a² + β_q**。
q=5..23 の 51 asym 行で 2 パラメータフィットが完全一致（残りは全て
予測として的中）、かつ census と無関係の乱数正規化対 (u0, v0) でも
同一の (α_q, β_q) で成立（416/416）——**正規化写像の代数恒等式**。
χ(α_q) = −1、χ(β_q) = chN（7/7）。
(α_q, β_q) の模型定数 (g2, τ) による閉形式は未解決（単純な候補は不一致）。

| q | 5 | 7 | 11 | 13 | 17 | 19 | 23 |
|---|---|---|---|---|---|---|---|
| α_q | 3 | 3 | 6 | 2 | 3 | 12 | 19 |
| β_q | 1 | 3 | 10 | 4 | 1 | 13 | 20 |

**系 (S-SIGN).** S2-LAW + T-NEG ⟹ s² は ρ-不変 ⟹ sqrt 規約により
s_{ρa} = s_a（値として、51/51 検証）。
**系 (C2B-NN).** C≠0–C≠0 ペアでは χ(det^a det^{ρa}) = χ(s_a²) = +1
より、crossed なら C2b 成立。q≡3 mod 4 では parallel との両立不可能性
から crossed が強制。q≡1 mod 4 では C2b ⟺ C≠0–C≠0 ペアが crossed
（データ: 43/43 crossed）。

## 構造観察（verified）

- TAU0-C0: 接線ペア τ=0 の行は常に C=0（7/7 素数。逆は不成立）。
- PAR-MIX: parallel は混合ペア（C=0, C≠0）のみに出現
  （q=17: {13,17}、q=23: {6,16}）。C≠0–C≠0 ペア 43/43 crossed。
- parallel の完全特徴づけは open: τ=0 ペアは q=17,23 で parallel、
  q=5,7,11,13,19 では crossed。

## 検証

check_anchor_invariants.py: q=5..23、51 行、D-FORM/KAP-PROD/S-CHI/
PHI/T-NEG/FIXED/F1/F2 全 0 失敗。probe_s2_law.py: 416/416。
検証は証明の一部ではない（PHI-EQV〜FIXED-CHAR は紙の証明付き）。

## 残課題

1. S2-LAW の形式的証明と (α_q, β_q) の閉形式（§7 のパラメータ化
   z = ττ_K·σ/Nu、n = ττ_K(σ+σ^{q²}) で機械的に展開可能）。
2. 混合ペア（C=0 を含む）での C2b: χ(A_a·s_{ρa}) の符号法則。
3. parallel の特徴づけ（PAR-MIX を超える条件）。q=29..47 拡大が有効。
4. κ₁ 単独の値の公式（RHO-TRANSFER の χ(κ₁) 因子。積公式は KAP-PROD
   で値が決まるが、κ₁ 単独はクラスシフトを超える本物の K レベル情報）。
