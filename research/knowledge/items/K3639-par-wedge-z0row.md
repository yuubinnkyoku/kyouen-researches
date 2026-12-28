---
id: K3639
title: PAR定理 (band偶奇則)・型D楔の無条件有界性・BND-OD の z=0 行帰着
kind: theorem
status: proved
topics: [grundy, residual-games]
aliases: [PAR-D, PAR-Z, WEDGE-D, Z0-RED, Theorem G, T2Z0, Z1, eff uniformity]
relations:
- type: depends_on
  target: K3636
  note: L再帰 (L = 1 + min eff) と band 構造を PAR の帰納で使用する
- type: depends_on
  target: K3633
  note: 域内有界性 (アンカー値 ≤ 2) を最小反例の形状定理適用に使用する
- type: depends_on
  target: K3637
  note: 形状定理 (BE1/BE2/BE4/BE6/BE7) と band-end 特徴付けを反例の分類に使用する
- type: extends
  target: K3637
  note: BE3 ギャップを型D対角線では無条件に解決し、残ギャップを z=0 行の2法則 (T2Z0/Z1) に孤立化する
- type: extends
  target: K3635
  note: BND-OD の実験的有界性のうち楔領域 1<=d<=z を無条件証明に昇格する
artifacts:
- path: research/experiments/par-bandend-1300z-20261228/PROOF4.md
  role: proof
  note: PAR-D/PAR-Z・WEDGE-D・Z0-RED・Theorem G の完全証明パッケージ (補題 AP/AUX-D/T1 含む)
- path: research/experiments/par-bandend-1300z-20261228/audit2.py
  role: verifier
  note: 全平面監査 (s<=11, delta -7..7, d,z<=14): PARD/PARZ/EFFUNIF/BE3/AUXDA/AUXDB/AUXZA/BND/T2/T2E 全BAD=0
- path: research/experiments/par-bandend-1300z-20261228/z0law.py
  role: verifier
  note: z=0 行法則監査 (s<=11, d<=13, 2522セル): Z1/TG/T2Z0/T1/T4/FG 全BAD=0
- path: research/experiments/par-bandend-1300z-20261228/audit1.py
  role: verifier
  note: 構造監査 (s<=9): REC/BE3/ANCH/IDOM/D2A/D2T/D2B 全BAD=0
- path: research/experiments/par-bandend-1300z-20261228/par.py
  role: verifier
  note: eff偶奇一様性の直接監査 (s<=11): D/Z 両型で BAD=0
- path: research/experiments/par-bandend-1300z-20261228/engine.py
  role: library
  note: H (残差Grundy値) の全子再帰エンジン
- path: research/experiments/par-bandend-1300z-20261228/ell.py
  role: library
  note: band L・アンカー・child-S の共通ライブラリ
- path: research/experiments/par-bandend-1300z-20261228/output/output_audit2_s11.txt
  role: data
  note: audit2.py 出力 (全BAD=0)
- path: research/experiments/par-bandend-1300z-20261228/output/output_z0law_s11.txt
  role: data
  note: z0law.py 出力 (全BAD=0・オプション集合センサス)
- path: research/experiments/par-bandend-1300z-20261228/output/output_audit1_s9.txt
  role: data
  note: audit1.py 出力 (全BAD=0)
- path: research/experiments/par-bandend-1300z-20261228/output/output_par_s11.txt
  role: data
  note: par.py 出力 (パターンセンサス: L+s odd (D) / L+s+delta odd (Z) が正確に成立)
---

# K3639: PAR定理・型D楔の無条件有界性・BND-OD の z=0 行帰着

## 主結果 (無条件証明)

対角線 δ = d−z (型D: δ≤0 / 型Z: δ≥1)、band L_P(δ) = 最初の child-S 高さ (K3637) とする。

- **Lemma AP (anchor-p子排除)**: anchor-u 親 P の子はどのスロット対角線でも
  anchor-p になれない (mex 自己排除)。よって子は anchor-u (eff = band) か
  anchor-2 (eff ∈ {0,−1}) のみ。
- **Lemma AUX-D**: 型D親の anchor-2 子は s(P) 偶を強制する (子のアンカーが
  域内セルなので E0/E1 から導出。A子 4ケース + B子 4ケース計算済み)。
- **Theorem PAR-D**: 型D anchor-u 対角線で **L + s ≡ 1 (mod 2)**。
  帰納: 全子の eff が s と同じ偶奇 (anchor-u子は帰納法、anchor-2子は AUX-D)、
  L = 1 + min eff から従う。系として **eff一様性** (型D: 全子 eff ≡ L+1 mod 2)。
- **Theorem WEDGE-D**: **1 ≤ d ≤ z の全セル (型D楔領域) で H ≤ 2**。
  最小反例は形状定理により band-end に限り、v≥3 ⟹ child-T ⟹ 子の eff = L* が
  PAR-D の eff一様性と矛盾。
- **Theorem Z0-RED**: **BND-OD ⟺ Z1**。ただし Z1 は z=0 行のオプション集合法則:
  O(X,d) = {f_d(A_k)} ∪ {g_d(B)} ≠ {0,1,2} (z=0 セルは C-entry なし・mex は O のみ)。
- **Theorem G**: Z1 の A子のみケースは不可能。f_d(A₀)=0, A₁=1, A₂=2 と仮定すると
  Lemma T1 (mex自己排除: f_d(V[x−1]) ≠ f_d(V)) を二重・三重デクリメント位置に適用し
  f_d(G₀₁)=2, f_d(P₀₂)=1, f_d(P₁₂)=0 を強制、三重位置 T で ≠0,≠1,≠2 の矛盾。

## 条件付き結果 (残る仮定は z=0 行の2法則のみ)

- **Theorem PAR-Z**: 型Z anchor-u 対角線で L + s + δ ≡ 1 (mod 2)。
  **T2Z0 を仮定すれば**帰納で証明できる (anchor-2子の2セルが z=0 アンカーに来るため)。
- **BND-OD(z ≥ 1)**: T2Z0 を仮定すれば z≥1 の全セルで H ≤ 2
  (PAR-Z/PAR-D の eff一様性で最小反例の child-T が矛盾)。
- **T2Z0**: f_d(V) = 2 ⟹ R = s(V)+d 奇 (z=0 行の2セルパリティ則)。s≤12 で 39/39。
- **Z1**: O(X,d) ≠ {0,1,2}。s≤11, d≤13 の 2522 セルで 0 例外。
  オプション集合は {0},{1},{0,1},{0,2},{1,2} のみ (単独 {2} も {0,1,2} も不在)。

## 残課題 (BE3 の現状)

BE3 (band-end の単一セル値) は型D対角線では**無条件解決** (WEDGE-D)。
残る開放問題は z=0 行のみ、2形式:
1. **Z1 の B子が絡むケース** (2 が B子の band-end L_B(d−1)=1 から来る場合等)。
   Theorem G で all-A ケースは排除済み。次の攻め方: (a) T1ペア降下論法
   (Bペアで抜けるか)、(b) B子 band-1 構成の PAR-Z at B による直接分析
   (Bの子 P_z = A_z∖{1} の band は PAR-Z で偶奇確定し g_d(P_z) ∈ {0,1} を制約)。
2. **T2Z0** の証明。これだけで z≥1 の BND-OD が完結する。

## 機械検証 (全 BAD=0)

- audit2.py (s≤11, δ∈[−7,7], d,z≤14): PARD 377・PARZ 101・EFFUNIF 1016・
  BE3 1016・AUXDA 207・AUXDB 92・AUXZA 21・AUXZB 0・BND 43,650・T2 1665・T2E 21,600。
- z0law.py (s≤11, d≤13, 2522 z=0セル): Z1・TG・T2Z0 (21/21 R奇)・T1/T1p・T4/T4p・
  FG (f=2∧g=2 は0件)。
- audit1.py (s≤9): REC/BE3/ANCH/IDOM/D2A/D2T/D2B。par.py (s≤11): eff偶奇一様性。

## 運用注記

- 11×11 探索・verdicts は本 item で不消費。WIN/LOSS 判定は chain-owner 専権。
- check.py / build.py は本セッションでは未実行 (PC 到達不可)。