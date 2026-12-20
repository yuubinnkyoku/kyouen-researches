---
id: K2711
title: "GEN-EPM-COND (偶数 s の 7 形式族 ep− 窓内分類の全称決定) [PROVED]: box = g2+g_{s+2} (K2685 QG) に対する 7 形式 {+f_{s+1}, +2f_s, +f_s+g_s, +2, +g_{s+1}, +g4+f_{s−2}, +2g_s} の ep− 窓 (t ∈ (cot(π/(2s+1)), cot(π/(2s)))、高 t = 低 φ) 内挙動を手証明で全称決定。T1: +f_{s+1} は偶数 s≥6 で conditional (高 t 側 below)・s∈{2,4} で never。T2: +2f_s は偶数 s≥4 すべてで conditional (K2706 GEN-2GS ep− 半分を解決)。T3/T4: +f_s+g_s と +2 は s≥10 で conditional・s≤8 で never。T5: +g_{s+1} は全偶数 s≥2 で never (純手証明、点別恒等式 h₅ = 2sinφ(f_{s+1}+f₁) > 0)。T6: +g4+f_{s−2} は s=4 always-below・s=6 左端点根つき always-below・s∈{8,10,12} conditional・偶数 s≥14 で never (パターン破綻の全称化、転換点 u* ∈ (π/58, π/50))。T7: +2g_s は全偶数 s≥2 で never (s≥12 は手証明 h₇′ < 0、s≤10 は機械) — GEN-2GS ep+ 残存仮説の否定。系: 偶数 s≥14 で conditional はちょうど 4 本 {+f_{s+1}, +2f_s, +f_s+g_s, +2}。端点符号は u = π/(4s+2) の Taylor 片側界の集約 → 8 個の厳密分数 (157/50 < π < 22/7) で証明、単調性は sin+cos ≥ 1 型の明示的界 (h₁′ ≥ 2s、h₂′ ≥ 3s、h₃′ ≥ s、h₄′ ≥ s、h₆′ ≥ 2s−6、h₇′ 境界 −9847/2352 < 0)。s∈[2,16] は genfs1 (Sturm 完全分類 + conditional 10¹⁵ bracket + 値 2 族列挙) で独立検証・決定性 2 回"
kind: theorem
status: proved
aliases:
- GEN-EPM-COND
topics:
- epminus-window
- form-classification
- universal-theorem
- hand-proof
- gen-2gs
- value2-family
- k-ladder
relations:
- type: extends
  target: K2706
  note: GEN-2GS の ep− 半分 (+2f_s が偶数 s≥4 ですべて conditional・高 t 側 below) を T2 で解決。ep+ 残存形 (+2g_s 条件付き) は T7 で全偶数 s≥2 で never と否定
- type: depends_on
  target: K2685
  note: box = g2+g_{s+2} (QG) と ep− 窓定義 (t = cotφ、φ ∈ (π/(2s+1), π/(2s))) を使用
- type: depends_on
  target: K2701
  note: 機械検証側 (genfs1) の多項式実装に座標-原子同一性を使用 (trig identity check 全 s で OK)
- type: related
  target: K2704
  note: 値 2 族の t₀ 縮退機構 h(t₀) = 4sin²(π/(2s)) を F1–F5/F7 の端点に使用。T6 の h₆(t₀) = 2sin(π/(2s))(cos(3π/(2s))−sin(3π/(2s))) は s=4 で 1−√2<0・s=6 で 0・s≥8 で >0
- type: related
  target: K2693
  note: s=8 既存機械結果と T1/T2/T6 の s=8 予測 (conditional {+f8+1, +2f8, +g4+f6}) が整合
- type: related
  target: K2698
  note: s=10 既存機械結果と T1–T4/T6 の s=10 予測 (conditional 5 本) が整合
- type: related
  target: K2703
  note: s=12 既存機械結果と T1–T4/T6 の s=12 予測 (conditional 5 本) が整合
- type: related
  target: K2707
  note: s=12 certify の ep− 分類と整合
- type: related
  target: K2708
  note: S14-PRESCAN の +f14+1 conditional 観測 (cross ∈ (9, 9.05)・高 t 側) は T1 の s=14 bracket 9.003430101766881… と一致する独立検証。k-ladder 則 ③ (+f_s+1 条件付き・高 t 側、s=8/10/12/14 で 4/4) は T1 の内容
artifacts:
- path: research/experiments/epm-val2-general-0830z-20261220/proof.md
  role: proof-document
  note: 証明全文 (端点閉形式・単調性補題・端点符号 8 分数・T1–T7・系・交叉順予想・機械検証との役割分担)
- path: research/experiments/epm-val2-general-0830z-20261220/exactbounds.js
  role: verification-script
  note: proof.md §3–§4 の 8 厳密分数を BigInt 分数で検証 (allOK、157/50 < π < 22/7)
- path: research/experiments/epm-val2-general-0830z-20261220/genfs1.js
  role: verification-script
  note: 偶数 s∈[2,16] の Sturm 完全分類 + conditional 10¹⁵ bracket + 値 2 族列挙。EXPECT アンカー検証 (記録値との完全一致)・決定性 2 回
- path: research/experiments/epm-val2-general-0830z-20261220/proofcheck.js
  role: verification-script
  note: Part A: s≤400 dense 数値裏付け (全符号・単調性パターン)。Part B: 初期導出の tighter な十分条件 B1–B9 の ℚ 厳密検証
- path: research/experiments/epm-val2-general-0830z-20261220/README.md
  role: documentation
  note: kit 概要・検証状態・provenance (サンドボックスリセットと独立再実装の経緯)
- path: research/experiments/epm-val2-general-0830z-20261220/MANIFEST-sha256.txt
  role: manifest
  note: 全ファイルの sha256
- path: research/experiments/epm-val2-general-0830z-20261220/outputs/genfs1.json
  role: verification-output
  note: allOK true・全分類・bracket・値 2 族 (s=2,4,…,16)
- path: research/experiments/epm-val2-general-0830z-20261220/outputs/proofcheck.json
  role: verification-output
  note: allOK true (Part A + Part B)
- path: research/experiments/epm-val2-general-0830z-20261220/outputs/exactbounds.json
  role: verification-output
  note: allOK true (8 チェック)
---

# K2711: GEN-EPM-COND

## 主張

s を偶数とし、ep− 窓を t = cot φ、φ ∈ (φ₂, φ₀) = (π/(2s+1), π/(2s)) (低 φ = 高 t)、box = g₂ + g_{s+2} (K2685 QG) とする。f_a = sin(aφ)−cos(aφ)、g_a = sin(aφ)+cos(aφ)、h = form − box。このとき (分類は窓 = 開区間 (t₀, t₂) で、conditional-hi-below = h(t₀) > 0 かつ高 t 側で h < 0・交叉 1 本):

- **T1** (+f_{s+1}): 偶数 s ≥ 6 で conditional-hi-below、s ∈ {2,4} で never-below。
- **T2** (+2f_s): 偶数 s ≥ 4 すべてで conditional-hi-below (s = 2 は never-below)。
- **T3** (+f_s+g_s) / **T4** (+2): s ≥ 10 で conditional-hi-below、s ≤ 8 で never-below。
- **T5** (+g_{s+1}): 全偶数 s ≥ 2 で never-below。
- **T6** (+g4+f_{s−2}): s = 4 always-below、s = 6 always-below-left-endpoint-root、s ∈ {8,10,12} conditional-hi-below、偶数 s ≥ 14 never-below。
- **T7** (+2g_s): 全偶数 s ≥ 2 で never-below。
- **系**: 偶数 s ≥ 14 で 7 形式族中の conditional はちょうど 4 本 {+f_{s+1}, +2f_s, +f_s+g_s, +2}。

## 証明構造 (proof.md)

1. **端点閉形式**: t₀ 側で h₁ = … = h₇ = 4sin²(π/(2s)) > 0 (値 2 族、K2704)、h₆(t₀) = 2sin(π/(2s))(cos(3π/(2s))−sin(3π/(2s))) (符号: s≥8 正、s=6 ゼロ、s=4 負)。t₂ 側は u = π/(4s+2)) の三角閉形式 (φ₂ = 2u、w(t₂) = u)。
2. **単調性** (φ について): 2φ−w ∈ (3u, π/s) ⊂ (0, π/2] などの範囲事実と sin+cos ≥ 1 から h₁′ ≥ 2s、h₂′ ≥ 3s、h₃′ ≥ s、h₄′ ≥ s、h₆′ ≥ 2s−6 > 0 (s≥4)、h₇′ < 0 (s≥12、明示的上界 −9847/2352 < 0)。
3. **端点符号** (t₂ 側): Taylor 片側界の集約で −h_i ≥ u·B_i(u) (または h₆ ≥ 2u·C₆ₐ、h₆ ≤ 2u·C₆ᵦ) を得て、各 B/C は単調なので範囲最大 u で 1 個の分数検証で確定: B₁(11/91) = 632/1911 > 0 (T1, s≥6)、B₂(11/63) = 3827/7938 > 0 (T2, s≥4)、B₃₄(11/147) = 635/129654 > 0 (T3/T4, s≥10)、C₆ₐ(11/203) = 28740097/27170906896 > 0 (T6, s≥14)、C₆ᵦ(π/50) < −1629464564957/18907875000000 < 0 と C₆ᵦ′ 端点 2 個 < 0 (T6, 4≤s≤12)。すべて 157/50 < π < 22/7 で厳密。
4. **T5 は点別**: 恒等式 h₅ = 2sinφ(f_{s+1}+f₁) (積→積公式)、f_{s+1} = sin y + cos y (y = φ−w ∈ (u, π/(2s)))、sin の単調性から f_{s+1}+f₁ > 0 ⟹ h₅ > 0 (窓内各点・全偶数 s)。
5. **組み立て**: 単調性 + 両端点符号 ⟹ 各形式の分類。T1/T2/T3/T4/T7 の有限側 (s ≤ s₀−2) は genfs1.js の Sturm 完全分類で閉じる。

## 交叉検査

- genfs1.js (独立実装・BigInt Sturm): s∈[2,16] の全分類が T1–T7 と完全一致。conditional の 10¹⁵ bracket 例: s=14 で +2f14 = 8.9635…、+f14+1 = 9.0034…、+f14+g14 = 9.1041…、+2 = 9.1117… (窓 (cot(π/28), cot(π/29)) ≈ (8.876, 9.206) 内)。
- proofcheck.js Part A: s ≤ 400 の dense 数値で全符号・単調性パターンを裏付け。Part B: 初期導出の tighter な十分条件 B1–B9 を ℚ で厳密検証 (独立の証明経路)。
- K2708 (S14-PRESCAN、並走・独立): +f14+1 の cross ∈ (9, 9.05) が本項の bracket 9.003430101766881… と一致。
- 決定性: genfs1.js 2 回実行で generatedAt/elapsedMs 以外 byte 一致。

## 限界

- 交叉順予想 (+2f_s < +f_{s+1} < +f_s+g_s < +2、s∈{10,12,14,16} で機械支持) は未証明。
- 値 2 族列挙 (s≤16、原子宇宙: f_a/g_a 偶数 a∈[2,s+2] + 定数、|support|≤2、係数 ±1/±2) は有限機械列挙であり全称構造則としては未証明。
- 7 形式族以外の形式 (例: 3 原子以上、係数 ≥3) は本項の対象外 (formscan 系列が別途処理)。
- 11×11 空盤の決定には寄与しない (verdicts 不消費)。ただし単調性補題の明示的界は 11×11 レーンの窓内符号の事前確定 (枝刈り) に転用可能。
- check.py / build.py は repo checkout なしのため未実施 (慣例開示)。
