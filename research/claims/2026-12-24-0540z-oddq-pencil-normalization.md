# Claim: pencil正規化定理(Δ_c の t 値差アフィン化・Lemma TP・deck→t 閉形式)— 0540z 2026-12-24

Status: CLOSED(K3174 追加して出版。キット:
research/experiments/oddq-pencil-normalization-0540z-20261224/、
log: research/log/log-2026-12-24-oddq-pencil-normalization-0540z.md)

高速レーン 0540z セッション。0500z 残課題1(χ(Δ_c) 正規化)と
残課題5(deck→t 閉形式)を主題に選び、両方を全称証明で解消した。

## 主張(K3174、すべて全称導出)

1. **[PROVED] Lemma TP(trace-pencil 比例)**:
   Tr(z/(g·τ_K)) = −(δ/N(g))·det(z,g)(全 z ∈ K、g ∈ K*、
   δ = (g2−g2^σ)/τ_K ∈ GF(q)*)。直接展開の補題。
   系 (TP'): trace 形は −(δ/η^c)·P_c(r,s) と全類で比例し、
   零集合は外隙も含めちょうど ℓ ∩ (類 c)。
2. **[PROVED] Theorem PN(pencil 正規化)**:
   Δ_c = γ_q·η^c·(t(ℓ)−t_P(c))、γ_q = −2/(ηδ²) ∈ GF(q)*。
   正規化定数は q-only(0500z が予想した行依存定数 λ_j は
   不要だったことが本質的な Sharpening)。(TP') の disc 比例
   × (D) 恒等式(K3109/2350z)× η^h = −η の合成で証明。
   双璧線・退化類・接線類を含む全ケースで成立。
3. **[再導出(既知)] (PN-eps)**:
   profile−1 = χ(γ_q)(−1)^c·χ(t−t_P)、χ(γ_q) = −χ(−2)。
   2100z Lemma R の ε_i = χ(2)(−1)^{i+h} と一致することを
   独立ルートで確認(公式に新規性なし。定数が γ_q まで
   pinned されたことが新内容)。
4. **[PROVED] (PN-TDF)**:
   κ_j·det(g_{i₁},g_c)·det(g_{i₂},g_c) = γ_q·η^c·(t−t_P)(全類)。
   t 値差の接線類線形形式による因数分解(0500z §8 リードの
   正確な形)。
5. **[PROVED] (PN-recon)**:
   t_P(c) = t(ℓ) − Δ_c/(γ_q·η^c)(任意の非拡散 ℓ)。
   各線の pencil が大域ペア t 値表を再現(B8 で線ごと検証)。
6. **[PROVED(既証明結果の合成)] (PN-deck)**(0500z 残課題5):
   C≠0: t(ℓ) = Tr(m²·ζ^{class(W±2sNu)})/2、
   C=0: t(ℓ) = t_P(class(Nu)) = t_P(class(λ²Nu−4Nv))。
   K3109 + K3171 (P5) の系。deck データのみからの明示写像と
   して記録し、独立数値検証(B7)を付した。

## 検証(独立実装による照合、証明の一部ではない)

verify_pn.py B0–B8、q ∈ {5,7,11,13,17,19,23,29,31,37,41}
ALL PASS、fails 0。B0 定数(δ ∈ GF(q)*、χ(η)=−1、χ(γ_q)=−χ(−2))、
B1 Lemma TP 形レベル(Nu, n, Nv の3係数)、B2 disc 比例、
B3 (D) 再検査、B4 (PN) 全類等式、B5 profile 公式、B6 (TDF)
(双璧側: Δ_c ≠ 0・t ∉ {t_P} を含む)、B7 (DECK)、B8 (RECON)
線ごと。出力 outputs/verify_pn.json。
あわせて 0500z キット verify_struct.py の q=41 照合が
ALL PASS(0500z 残課題4の解消、outputs/verify_struct_q41.json)。

## 意義と次課題

- 選択ビットが t 値差の χ だけで閉じた(残課題1解消)。
  √Δ_c 障害の正体が √(γ_q·η^c·(t−t_P)) と特定され、
  (U1)(K3162: ⟺ det C≠0)への G = E^T E 文字和路線(K3134)
  が t 値差代数上で q-universal 係数のみで組織できる。
- 次課題: (a) G[Q][P] = Σ_j χ(...) の文字和評価への (TDF)
  経由の再攻撃、(b) ker B 零和3分割(K3163)の pencil 幾何化、
  (c) q=43/47/53 の det E 証明書(K3164 レーン継続)。

## セッション記録

- 0500z ログの残課題リストから残課題1・5を選定。頭内導出で
  Lemma TP → Theorem PN の骨格を発見(行依存正規化定数が
  不要で q-only まで落ちるのが 0500z 予想との差分)。
- B1/B2 が一見 FAIL: 2350z キットの類代表指数 (q+1) 簡約規約
  との食い違いが原因。raw 指数規約(g2^{c+h})では (TP') が
  そのまま成立し、(D) も両規約で成立(§2a に整理)。
  B4(主定理)は最初から全 q で PASS していた。
- 検証 q≤37 完了後、q=41 をバックグラウンドで実行中に
  サンドボックスリセット(~05:54Z)でジョブが kill され
  出力を一部喪失。全 q のスイープを再実行して q≤41 を
  1ファイルに揃えた(verify_pn.json)。
