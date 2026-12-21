---
id: K2678
title: "補題 SPEC (ψ スペクトル閉形式: ψ_r = ε_r − π/4、f = M√2 sinψ、g = M√2 cosψ、X = M sin(ψ+π/4)、h = M cos(ψ+π/4)、正 rung ⟺ 2X² > M² で境界なし、X 順序 = ψ 順序、f 全 rung 狭義増加、g は正 rung 間で狭義減少、h は全 rung で狭義減少、正 rung は X > M/√2 > h・負 rung は h > M/√2 > X)・命題 HPR/VPR (H-config rung = {正 R: ∃負 c, g_c ≤ g_R} ∪ {負 R: ∃c≠R, f_c ≤ f_R}、V-config rung = {正 R: 上位正 2 本} ∪ {負 R: #{正 c: f_c ≥ −f_R} ≥ 2})・補題 TOP3 (P ≥ 3 なら minV = 2h_{p₃} かつ 5 点構成 T の D(T) = max(g₃−f₂, g₂−f₃) < 2h₃ → minV > D)・補題 2P (P=2 ∧ N≥2 なら minTT_H = 2X_{n₂}、正 rung は V-config 不可、minV = 2h_{n*} > minTT_H (ψ_{n*}+ψ_{n₂} < 0) ≥ D)・補題 K3V (k=3 は P ≤ 2 常時、V-config 存在 ⟺ t ∈ (1+√2, 2+√3)、そこは neg={1}, pos={2,3} で H-config 空 = V-only)・構成 VXC (V-only 領域で D(T₂) = max(g_n−f₂, g₂−f_n) < 2h_n = minV)・系 VFR (V-only 領域は failure-free)・定理 V-EXCL (有理 t > 1 の全 k-ladder スポットで V-config なら minV > D — K2677 開放問題 V-EXCL を解決)・定理 WTT (winner-is-TT が有理 t > 1 で無条件証明: failure の D-winner は H 型 → 定理 RED → W = D = minTT・TT クラスターが W/D 同時勝者)・補題 C3X (β = √(1+2√3/3) < 3/2 < 1+√2 で C3 failure 窓と V-only 領域は交差しない)"
kind: theorem
status: proved
topics:
- k-ladder
- integer-failure
- winner-is-TT
- v-excl
- psi-spectrum
- d-side-window
- equality-classification
relations:
- type: extends
  target: K2677
  note: K2677 が open として残した V-EXCL（垂直値 2|H_R| は D を達成しない）を定理 V-EXCL で完全解決し、winner-is-TT への還元（定理 RED）を無条件証明まで到達させた。補題 PC・系 PC1・定理 EQ・定理 RED・命題 T2V/VP を前提として使用
- type: depends_on
  target: K2646
  note: 定理 C3（k=3 failure ⟺ t ∈ (α, β)）を補題 C3X で使用し、C3 窓と V-only 領域 (1+√2, 2+√3) の交差なし（β < 3/2 < 1+√2）を示した。k=3 の failure がすべて H 型であることの独立確認
- type: depends_on
  target: K2649
  note: モデル座標系（系 Tka）と φ/π 無理性（Conway–Jones）。補題 SPEC の境界排除（2X² = M²、ψ = ±π/4 は φ/π ∈ ℚ を強制）に使用
- type: related
  target: K2673
  note: K2673 が open と明記した D 側窓理論（非 TT failure の不可能性）が定理 WTT で完全に閉じた
- type: related
  target: K2674
  note: 同上。K2674 次課題のうち「V 型 failure の不在」が本項で解決
- type: related
  target: K2672
  note: 518 census failure での機械再検証（tt_winner・RED 証明書・構造分類: k2 family 496 は vcfg 0/P1、sparse 22 はすべて P3）に使用
- type: related
  target: K2671
  note: k=2 の無条件 winner-is-TT（K2677 系 k2）は本項の P=2, N=0 ケースに含まれ、K2671 の完全地図と整合
- type: related
  target: K2669
  note: TT 双条件（(T1)/(T2)）の (T1) を補題 2P のタイ (n₁, n₂) に使用（(T2) は K2677 命題 T2V で恒真）
artifacts:
- path: research/experiments/winner-is-tt-1845z-20261219/proof.md
  role: proof
  note: 補題 SPEC・命題 HPR/VPR・補題 TOP3/2P/K3V・構成 VXC・系 VFR・定理 V-EXCL・補題 C3X・定理 WTT の手証明全文（[PROVED]/[COMPUTED]/[OBSERVED] ラベル付き）
- path: research/experiments/winner-is-tt-1845z-20261219/scripts/wtt_verify.js
  role: verifier
  note: 全数厳密整数 (BigInt) 検証器（crosscheck/grid/vonly/failures/anchors 5 モード、決定性 2 回バイト一致、grid は sandbox JS と native Node のクロス環境バイト一致 djb2=2002840690）。モデル機械語は 1815z kit paircorner_verify.py から verbatim 論理翻訳
- path: research/experiments/winner-is-tt-1845z-20261219/outputs/grid.json
  role: certificate
  note: k=2..24 × t=2..40 (897 スポット): SPEC/HPR/VPR/TOP3/2P/K3V/VXC 全構造チェック違反 0、46 failure すべて tt_winner・RED 証明書、572 vcfg スポットすべて minV > D（最接近 (23,28),(24,28) = 1.00046、両方 P3）
- path: research/experiments/winner-is-tt-1845z-20261219/outputs/vonly.json
  role: certificate
  note: k=3 Farey B≤40, 1<t<10 (4409 点): region 述語（⟺ t ∈ (1+√2, 2+√3)）両方向 0 不一致、region 645 点すべて V-only 構造・minV > D・failure 0（VFR）、領域外 3764 点 vcfg 0、P > 2 は 0 回、63 failure はすべて領域外で RED 証明書付き
- path: research/experiments/winner-is-tt-1845z-20261219/outputs/failures.json
  role: certificate
  note: 518 census failure: 再計算 W=D・tt_winner 518/518・RED 証明書 518/518、k2 family（t=5..500 の 496）は vcfg 0・すべて P1、sparse 22 はすべて P3 ケース
- path: research/experiments/winner-is-tt-1845z-20261219/outputs/crosscheck.json
  role: certificate
  note: WD_core vs 全 C(n,5) 列挙 45 ペア一致・Pythagoras/H₀=M 429 スポット
- path: research/experiments/winner-is-tt-1845z-20261219/outputs/anchors.json
  role: certificate
  note: 出版アンカー 8/8（1815z 7 件 + claim アンカー (3,10/7) = 4255440）
- path: research/experiments/winner-is-tt-1845z-20261219/MANIFEST-sha256.txt
  role: manifest
aliases:
- LEMMA SPEC (proved, hand + machine): with psi_r = eps_r − pi/4 (eps_r = dist(2r·phi, piZ)), the closed forms f = M·sqrt2·sin(psi), g = M·sqrt2·cos(psi), X = M·sin(psi+pi/4), h = M·cos(psi+pi/4) hold; rung positive iff 2X² > M² (boundary forces phi/pi rational, excluded by Conway–Jones); X-order = psi-order; f strictly increasing over ALL rungs; g strictly decreasing among positive rungs; h strictly decreasing over all rungs; positive rungs have X > M/sqrt2 > h, negative rungs h > M/sqrt2 > X.
- PROPOSITIONS HPR/VPR (proved): H-config rung set = {R positive: exists negative c with g_c <= g_R} ∪ {R negative: exists c ≠ R with f_c <= f_R}; V-config rung set = {R positive: at least 2 positive rungs with larger psi} ∪ {R negative: at least 2 positive c with f_c >= −f_R}.
- LEMMA TOP3 (proved, P >= 3): minV = 2h_{p3} (p3 = 3rd-top positive) and the 5-set T = {pair@p1, pair@p2, (X3,−h3)} has D(T) = max(g3−f2, g2−f3) < 2h3 — both inequalities are one-line (X3+h2 < X2+h3; g2 < g3). Hence minV > D.
- LEMMA 2P (proved, P=2, N>=2): minTT_H = 2X_{n2} (n2 = 2nd-deepest negative); no positive rung has a V-config; if a V-config exists then minV = 2h_{n*} > minTT_H (since psi_{n*}+psi_{n2} < 0, both negative) and D <= minTT_H via the TT cluster at the tie (n1, n2). Hence minV > D.
- LEMMA K3V (proved, k=3): P <= 2 always; a V-config exists iff t ∈ (1+sqrt2, 2+sqrt3) (iff phi ∈ (pi/12, pi/8)); in that region neg={1}, pos={2,3} and the H-config set is EMPTY (V-only).
- CONSTRUCTION VXC + COROLLARY VFR (proved): in the V-only region the 5-set T2 = {pair@p1, pair@p2, (X_n,−h_n)} has D(T2) = max(g_n−f_p2, g_p2−f_n) < 2h_n = minV, so minV > D; consequently the V-only region is failure-free (an H-type equality subset needs an H-config rung; a V-type D-winner would force minV <= D).
- THEOREM V-EXCL (proved — closes K2677's open problem): for every k-ladder spot with rational t > 1 (all k >= 2), if a V-config exists then minV > D. Case assembly: P>=3 (TOP3), P=2/N>=2 (2P), P=2/N=1 (k=3, K3V+VXC), P=2/N=0 (k=2, no V-config), P<=1 (no V-config).
- THEOREM WTT (proved, unconditional): at every failure of every k-ladder spot with rational t > 1, the D-winner is H-type (V-type would give D = 2|H_R| >= minV > D), so by K2677 Theorem RED: W = D = minTT and the TT cluster is a simultaneous W- and D-winner. winner-is-TT holds unconditionally for rational t > 1. The D-side-window impossibility of non-TT failures (K2673/K2674 open) is fully closed.
- LEMMA C3X (proved): beta = sqrt(1+2·sqrt3/3) < 3/2 (since sqrt3 < 15/8) < 1+sqrt2, so the C3 failure window (alpha, beta) and the V-only region (1+sqrt2, 2+sqrt3) are disjoint — an independent second route (via K2646) to the H-typedness of all k=3 failures.
---

# 定理 WTT: winner-is-TT 無条件証明 (V-EXCL 完全解決)

## 命題

K2677 が open として残した V-EXCL（垂直値 2|H_R| は D を達成しない）
を解決し、**winner-is-TT 予想を有理 t > 1 の全 k-ladder（全 k ≥ 2、
整数スポットを含む）で無条件証明**した（手証明 + 全数機械検証）:

1. **補題 SPEC**: ψ スペクトルの閉形式と正負 rung の完全な順序構造。
   以降の全補題の基盤（f = M√2 sinψ、g = M√2 cosψ）。
2. **命題 HPR/VPR**: H/V-config rung 集合の閉形式予測（定義と全一致）。
3. **補題 TOP3** (P ≥ 3): minV = 2h_{p₃} で 5 点構成が minV を厳密に下回る
   → minV > D。不等式は各 1 行（X₃+h₂ < X₂+h₃、g₂ < g₃）。
4. **補題 2P** (P=2, N≥2): minV = 2h_{n*} > minTT_H = 2X_{n₂} ≥ D
   （ψ_{n*}+ψ_{n₂} < 0、両負）。
5. **補題 K3V** (k=3): P ≤ 2 常時。V-config ⟺ t ∈ (1+√2, 2+√3)、
   そこは V-only（H-config 空）。
6. **構成 VXC・系 VFR**: V-only 領域でも minV > D（5 点構成）で、
   したがって V-only 領域は failure-free。
7. **定理 V-EXCL**: 全ケース（P≥3 / P2N≥2 / P2N1 / k2 / P≤1）で
   minV > D または V-config 不存在。
8. **定理 WTT**: failure → D-winner は等号部分集合（PC1）→ V 型は
   V-EXCL で矛盾 → H 型 → 定理 RED → **W = D = minTT・TT クラスターが
   W/D 同時勝者**。K2673/K2674 open の「非 TT failure の不可能性
   （D 側窓理論）」が完全に閉じた。

## 根拠

- 手証明（`proof.md` §1–9 全文）: 補題 SPEC の閉形式から HPR/VPR を
  導出し、P/N による場合分けで V-EXCL を組み立てる。TOP3 の 2 行証明、
  2P の cos 比較（両負の ψ 和 < 0）、K3V の θ = 2φ mod π による
  場合分け（neg=1/2/3 全列挙）、VXC の 2 行証明。
- 機械検証（`outputs/*.json`、全数・厳密整数 BigInt・決定性 2 回バイト
  一致、grid は sandbox JS と native Node のクロス環境バイト一致）:
  grid 897 スポットで全構造チェック違反 0・46 failure で tt_winner・
  RED 証明書・572 vcfg スポットすべて minV > D（最接近 1.00046、
  1815z 出版値と完全一致）。vonly 4409 Farey 点で region 述語両方向・
  VFR（region failure 0）。failures 518 census 全再検証。
- 1815z 出版値（46 failure・572 vcfg スポット・最接近 1.0005・
  518 RED 証明書）はすべて本キットの再検証と一致。

## 限界

- 有理 t > 1 に限る（φ/π 無理性が境界排除と cross-rung 排除で必須）。
  φ/π 有理の実数 t は別枠（K2677 と同様の制限）。
- 機械検証の範囲は grid (k ≤ 24, t ≤ 40)、vonly (k=3 Farey B ≤ 40)、
  518 census (k ≤ 60, t ≤ 500)。定理自体は手証明により全称
  （機械検証は有限インスタンスの独立確認）。
- 11×11 空盤への直接適用はない。ただし minTT/minV スペクトルと P/N
  分類（特に「sparse failure はすべて P3 ケース」）は 11×11 周辺の
  sparse failure 探索の枝刈りに使用可能。
