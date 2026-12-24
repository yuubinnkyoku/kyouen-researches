# 高速レーン 1330z (2026-12-24): ANCHOR-INVARIANTS — ANCHOR-SWAP 存在部の証明

前半（同じ 1330z セッション）: C3 rows 不一致の解決（二重起動
アーティファクトと確定）、~12:10Z のサンドボックスリセットからの復旧、
K3185 TAN-C0 証明の出版（commit efc7fcfe9、oddq-tanc0-1330z キット）。
本エントリはその後の ANCHOR-INVARIANTS バンドルの記録。

## ステップ 1: K3181 §8-1（ANCHOR-SWAP の証明）への着手

1100z ノートの定式化を読み直し、φ(y) = y^q/y ∈ μ_{q+1} による観察に到達:

- φ(κy) = φ(y)（κ ∈ GF(q)*）、φ(g_c) = θ^c（θ = g2^{q−1}）、
  φ(τ_K) = −1 = θ^h。
- よって「z = κ·τ_K·y（κ ∈ GF(q)*）」⟺「cls(z) = cls(y)+h」。
- ANCHOR-SWAP の存在部はクラスシフトと**完全同値**。K レベルの比例は
  クラス情報を 1 ビットも超えない。

シフト自体は ρ の定義（ρa := 接線ペアが s(τ_a) の行）+ ペアの類構造
（2h ≡ 0 mod ncls）+ UNIF-HALFBIT（接線類の組 = {cls(Y₁), cls(Y₂)}、
全ケース proved）から従い、**存在部が proved 化**された（census 全単射
F1/F2 は機械検証済みの仮定として残る）。

## ステップ 2: 不変量積の明示公式と C2b の簡約

- D-FORM: kdet(Y₁,Y₂) = −4sC²（C≠0）/ 4A³（C=0）——split 座標の
  GF(q)-双線形性で一行。
- KAP-PROD: κ₁κ₂ = −(−1)^{flip}·det^{ρa}/(η·det^a)。ρ-不動行では
  κ₁κ₂ = η^{-1}。
- S-CHI: C2b ⟺ χ(det^a·det^{ρa}) = +1（crossed）/ chN（parallel）。
  C2b の未証明内容が「行不変量 s の χ-恒等式」に完全帰着。

最初の実装では符号を1つ落とし（−η と flip の符号が相殺する箇所）、
KAP-PROD が全行 FAIL。q=7 で数値検証して導出の符号を確認・修正後、
全 51 行 PASS。

## ステップ 3: T-NEG と ρ-不動行

θ^h = −1 から t(c+h) = −t(c)。接線類シフトと合わせて **t_{ρa} = −t_a**
（proved）。系: ρ-不動行は t_a = 0（データとも一致）。不動行は
2τ ≡ d−h・crossed・κ₁κ₂ = η^{-1}。

## ステップ 4: S2-LAW の発見（本セッション最大の新事実）

check_anchor_invariants.py に行不変量 (t, s²) を記録させて構造を探した
ところ、**s² = A²+BC = α_q·t² + β_q** が全 7 素数・51 行で完全一致
（各 q 2 パラメータ、残りは全て予測として的中）。

さらに決定的なのは**普遍性**: census と無関係の乱数対 (u0, v0) を
正規化してデッキ不変量を作っても同じ (α_q, β_q) で成立
（probe_s2_law.py、416/416、0 失敗）。よって S2-LAW は
**正規化写像の代数恒等式**（census・行構造に非依存）。

χ(α_q) = −1（非平方）、χ(β_q) = chN（−β_q は平方）が 7/7。
(α_q, β_q) の模型定数 (g2, τ) による閉形式は未解決（N(τ)、
tr(τ^{q²+1})、η の単純な候補は不一致を確認済み）。

系: S2-LAW + T-NEG ⟹ s_{ρa} = s_a（S-SIGN、sqrt 規約で一意）⟹
C2b は C≠0–C≠0 ペアで自動成立（q≡3 mod 4 では crossed 強制）。

## ステップ 5: 構造観察

- τ=0 の行は常に C=0（7/7）。
- parallel は混合ペア（C=0, C≠0）のみに出現。C≠0–C≠0 ペア 43/43 crossed。
- parallel の完全特徴づけは open（τ=0 ペアの crossed/parallel 分岐の
  支配要因が未特定。q=29..47 検証拡大が次の一手）。

## 検証アーキテクチャ

- scripts/check_anchor_invariants.py: 1100z verifier の模型パイプライン
  を再利用し、新恒等式群（D-FORM, KAP-PROD, S-CHI, PHI クラスシフト,
  T-NEG, FIXED, F1/F2）を per-row 検証。q=5..23、全 0 失敗。
  出力 outputs/anchor_invariants.json に行不変量の完全記録。
- scripts/probe_s2_law.py: S2-LAW 普遍性プローブ（seed 固定・再現可能）。
  416/416 PASS。

## 出版

- キット: research/experiments/oddq-anchorinv-1330z-20261224/
  （README, notes, scripts×2, outputs×2, MANIFEST×2）
- K3187（新規）: ANCHOR-INVARIANTS バンドル。当初 K3186 で用意していたが、
  出版直前に並走 1400z セッションが K3186 (TAN-C1) を使用したため
  K3187 に変更（K3186 TAN-C1 への relation も追加）。
- K3181（更新）: ANCHOR-SWAP セクションの status 昇格（存在部 proved）、
  K3187 relation、キット artifacts 追加。並走版の K3186 TAN-C1 更新
  （UNIF-HALFBIT 全類 proved 化）を取り込み済みの最新 main に適用。
- claim: research/claims/2026-12-24-1330z-oddq-anchorinv.md

## 次の一手

1. S2-LAW の形式的証明（パラメータ化 z = ττ_K·σ/Nu、
   n = ττ_K(σ+σ^{q²}) で展開）と (α_q, β_q) の閉形式。
2. 混合ペア（C=0 を含む）の C2b。
3. parallel の特徴づけ: q=29..47 への check_anchor_invariants 拡大
   （fast2 ビルダーで模型構築）。
4. κ₁ 単独の値公式（RHO-TRANSFER の最後の K レベル原料）。

## 並走状況

- q=71/73 抽出（extract_q71.py）を 12:35Z に起動（check_q71prep は
  12:35Z 時点で ALL PASS、C3 q=59 260.6s / q=61 293.4s）。本バンドルの
  出版後に分析予定。
- n11 バッテリー（1050z/1400z）は並走中（12:33Z 最新 commit）。
