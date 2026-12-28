---
id: K3636
title: 孫定理 C2・対角線特徴付け DC・BND-OD ⟸ L-NSA 単独帰着
kind: proposition
status: proved
topics: [grundy, residual-games]
aliases: [grandchild theorem, C2, diagonal characterization, L-CU full form, L-NSA reduction]
relations:
- type: depends_on
  target: K3634
  note: 子の状態定義 (child-S/U/T)・値計算・依存順アーキテクチャを引き継ぐ
- type: depends_on
  target: K3633
  note: d=1ケースで E0 (f_t=2⟹t奇)・E1 (h_t=2⟹t偶)・C-parity・TSI (域内) を使用する
- type: extends
  target: K3635
  note: BND-OD の残ギャップを {L-CU c=2, L-NSA} から {L-NSA 単独} へ縮小する
artifacts:
- path: research/experiments/grandchild-c2-1100z-20261228/PROOF2.md
  role: proof
  note: C2完全証明 (共通孫・4サブケース・スロット表)・F1/CB・DC・BND-OD⟸L-NSA帰着・L-framework帰納
- path: research/experiments/grandchild-c2-1100z-20261228/audit_c2.py
  role: verifier
  note: T-DC双方向・T-C2・T-CB・T-F1・T-LNSA・T-NT0・T-BND・T-E0E1 の監査器 (s<=14 z<=11 d<=15 全BAD=0, 91,260セル)
- path: research/experiments/grandchild-c2-1100z-20261228/output_audit_c2_s14.txt
  role: data
  note: 広域監査出力 (DC前方3,727件・F1 4,141件・偏差セル4,154件すべて整合)
- path: research/experiments/grandchild-c2-1100z-20261228/L_framework.py
  role: data
  note: 対角線δ=d-z・u-ラン長L(δ) の形状・再帰・Lipschitz表
- path: research/experiments/grandchild-c2-1100z-20261228/L_verify.py
  role: verifier
  note: L形状・L再帰・Lipschitz上下・NT・NSA・C2・F1 の12チェック全0違反 (s<=11)
- path: research/experiments/grandchild-c2-1100z-20261228/diag_explore.py
  role: data
  note: 対角線特徴付け (偏差⟺Cval=u) の実験 E1-E4・0違反確認
- path: research/experiments/grandchild-c2-1100z-20261228/child_struct.py
  role: data
  note: C1交差集計・C2/C3/C5構造・C4 (子S上方単調) 不成立の記録
- path: research/experiments/grandchild-c2-1100z-20261228/il_test.py
  role: data
  note: IL1 (f_t=2⟹h_{t-1}=2) は一般には偽 (212違反) だがギャップ構成 (s偶・z-1偶数>=2・下=0) は0件、実際にはE0/E1によりs偶アンカー2は不可能
---

# K3636: 孫定理 C2・対角線特徴付け DC・BND-OD ⟸ L-NSA 単独帰着

## 主定理

**Theorem C2 (Grandchild Theorem).** すべての X, z ≥ 1, d ≥ 1 に対して
A_X(d−1, z−1) = 2 ⟹ A_X(d, z) = p(X)。

証明は s に関する強帰納。骨格:

1. 2セル (d−1, z−1) = 2 では mex により u(X) ∈ S。C-entry が u(X) を供給するケースは
   (d ≥ 2) CB (Cval = p ⟹ stable) で排除、(d = 1) アンカー (0, z−1) = 2 は TSI+E0+E1 により
   s 奇数を強制し、C-parity により C-entry ∈ {1,3} ≠ u(X) = 0 で排除。
   よって **child-S 必在** (W₀)。
2. 上のセル (d, z) に child-U (Y) を仮定。Y ≠ W₀ (DC at Y、和 s−1)。
3. **共通孫 Z** が存在 (二重デクリメントの可換性。A1: A×A、A2: A×B、A3: B×A、
   A4: B×B同一は排除。単一子の X は (iii) で直接矛盾)。
4. Via Y: mex自己排除 ⟹ ¬child-S(Y) ⟹ A_Z(Y-slot) ≠ p(Z)。
   Via W₀: ¬child-U(W₀) ⟹ A_Z(W₀-slot) ≠ u(Z)。
   スロット表: 3サブケースすべてで Cval(Z at Y-slot) = A_Z(W₀-slot)。
5. DC at Z (和 s−2): Cval ≠ u(Z) ⟹ stable ⟹ A_Z(Y-slot) = p(Z)。Via Y と矛盾。∎

## 従属定理

- **F1** (child-U downward): child-U at (d,w) ⟹ A_Y(d−1, w−1) = u(Y)。DC at Y (s−1) から直ちに従う。
- **CB** (Cval = p ⟹ stable): F1 + mex自己排除。K3634の Lemma CB から「L-CU below」条件が不要になった。
- **DC (対角線特徴付け = L-CU 完全形)**: 偏差 ⟺ Cval = u(X)。⟸は自由 (C-entry = p ∈ S)、
  ⟹は CB (C=p排除) + C2 (C=2排除) + F1。値≤2の領域で全方向成立。
  依存順: C2(σ) は DC(≤σ−1) のみを使用し、DC(σ) は C2(σ) を使用。最小 H>2 反例の下では
  すべての値が ≤2 なので機械全体が反例の下で無条件に成立する。

## 最終帰着

**Theorem.** L-NSA (偏差セルで子は S/T を混合しない) ⟹ BND-OD (H ≤ 2)。

最小反例 (s,d)-辞書順で反例セルは child-T ∧ child-S ∧ (child-U ∨ Cval = u) を持つ。
Cval = u の場合は L-NSA 違反そのもの。child-U の場合は C2/CB により Cval ∈ {2,p} が排除され
(z=0 なら Cval なし)、やはり L-NSA 違反。よって K3635 のギャップ {L-CU c=2, L-NSA} は
**{L-NSA 単独}** に縮小した。L-CU は C2+CB で完全に定理化済み。

## L-framework (DCの帰納として定理化)

対角線 δ = d−z、アンカーからの高さ h、u-ラン長 L_X(δ):
h < L → u、h = L → 2、h > L → p (アンカー=p なら全p、アンカー=2 なら2はアンカー自身)。
L-再帰: L_X(δ) = 1 + min(min_A L_Y(δ), min_B L_Y(δ−1) − (δ≥1 ? 1 : 0))。
Lipschitz: A子 |ΔL| ≤ 1 (上界 = C2)、B子 +2 (型Z) / +1 (型D)。
単一トークン (1^n): L(δ) = k+δ (δ奇数) 等の明示パターン。
L_verify.py 12チェック全0違反 (s≤11, |δ|≤5, h≤26)。

## 機械検証

audit_c2.py: s≤14, z≤11, d≤15 の 91,260 セルで T-DC双方向・T-C2・T-CB・T-F1・T-LNSA・T-NT0・T-BND・T-E0E1
すべて BAD=0 (DC前方 3,727件、F1 4,141件、偏差セル 4,154件)。

## 残課題

- **L-NSA 単独** (「偏差セルで子は S/T を混合しない」) — BND-OD への唯一の残り道。
  孫トリックの直接適用では閉じない (T子の2セル構造 child-S(Y)=孫V₀安定 と W₀ の ¬child-U を
  繋ぐ新アイデアが必要)。L言語では「in-band セルで min child L < h_Y と max child L = h_Y' の共存禁止」。
- d*(X,z) の精密法則、in-domain top line (f_s, h_{s−1}) の法則化 (K3633 NEXT 3)。

## 運用注記

- 11×11 探索・verdicts は本 item で不消費。WIN/LOSS 判定は chain-owner 専権。
- check.py / build.py は本セッションでは未実行 (PC 到達不可)。
