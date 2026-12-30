id: K8200
title: CAPS τ=z 全称化 — 定理Z (楔全体で z_j(w)=τ_j(w)、g の初回正値点と D の初回非負点の一致)、補題Z4/Z5(i) (g(4,t,w)<0 for 4≤t≤w・g(5,t,w)<0 for 5≤t≤w の Q₄/Q₅ w-凹性全称証明)、補題Z5(ii) (j=5, w≥17, t∈[w,τ₅−1] で g ≤ φ(w) < 0、φ の分子 N(17)<0・(17,∞) 根数 0 を Sturm で全称証明、境界 w=16 は φ(16)=+3.95e−4>0 で本質的に失敗し有限証明書に回す)、系Z4c/Z5c/Z4row (z₄=τ₄=w+1・z₅=τ₅ 全 w・w=4 j≥21 で z=τ=9j−8 は K8198 T5 検証済み内容から即時)、および K8198 定理T2 の c 表示式 erratum (README 72行・165行の「−σ₁」二重計上、検証器 c_cf は最初から正しく G1 の級数抽出と一致、K8199 検証器 coeffs() は誤表示式を実装していたが全定理は不変、正しい c = ρ^{j−3}(Bσ₁−2(j−1)+σ₂)+ρ^{−2}(β₁(2(w−2)−j)+β₂)+8 を sympy Laurent 展開で厳密確認)
kind: theorem
status: proved
topics: [fixed-width, caps-counting, verification]
aliases: [caps-tau-z]
relations:
- type: resolves
  target: K8198
  note: 観察O1「τ=z の全称化」を定理Z で解決。また定理T2 の c 表示式 (README 72行「Bσ₁−2(j−1)+σ₂−σ₁」・165行「r(2σ₁+…)」) に −σ₁ 二重計上の erratum を確定: 検証器 c_cf は正しい実装で G1 (級数抽出 117組) は正しい c を検証していたため T1〜T5 の数学的内容は不変
- type: resolves
  target: K8199
  note: 残課題1「τ=z の全称化」を解決。検証器 coeffs() の c 実装が誤表示式 (余分な −σ₁) を引き継いでいた erratum を記録: 正しい c で G5/G6 を再実行しても全チェック PASS (G5 worst ≤0.058 ≤ E₁、G6 tail 境界 −7.4〜−17.6)、定理W/RN/NFW/TD/τ表は不変
- type: extends
  target: K8185
  note: T4A (τ₄(w)=w+1) を系Z4c で z まで拡張 (g<0 on [4,w] の凹性証明と組み合わせ)
- type: extends
  target: K8188
  note: N5 (τ₅(w)) を系Z5c で z まで拡張
- type: related
  target: K8186
  note: N0 積形式を G0 の独立エンジンとして回帰検証
artifacts:
- path: research/experiments/caps-tau-z-20261230/README.md
  role: proof
  note: 定理Z・補題Z4/Z5(i)/Z5(ii)・系Z4c/Z5c/Z4row の完全手証明 (Q₄/Q₅ の w 凹性、φ の Sturm 全称証明、境界 w=16 失敗の文書化)、c erratum の影響評価、検証器ゲート説明、エピステミック開示
- path: research/experiments/caps-tau-z-20261230/scripts/verify_tau_z.py
  role: verifier
  note: G0-G6 fail-closed 検証 (標準ライブラリのみ、int/Fraction 厳密、決定論的、~4秒、78 チェック 0 失敗)。符号保存 content reduction に修正した自前 Sturm (G0b セルフテスト付き、旧実装が幻の根 2 を見た次数7ケースを回帰テスト化)
- path: research/experiments/caps-tau-z-20261230/output/output_tau_z.json
  role: evidence
  note: 全ゲート報告 (all_pass: true、total_checks: 78、total_failures: 0)
- path: research/experiments/caps-tau-z-20261230/MANIFEST.sha256
  role: manifest
scope: 定理Z は全称 (楔全体、すなわち K8199 定理W の A(w,j)>0 領域すべて)。補題Z4/Z5(i) は手証明 (Q₄/Q₅ の w に関する凹性 + 境界値の因数分解と Sturm 正値性、全 w≥4 で機械検証)。補題Z5(ii) は手証明 + Sturm (φ の分子 146 次多項式が (17,∞) で根数 0・N(17)<0、分母は因数分解で [17,∞) 正、sympy count_roots で独立対照)。有限証明書 (j=5 w=4..16、w=4 j=6..20、楔残り 5 組) は有限完全列挙 (F<0 on [j,τ−1] と F(τ)≥j+7 の厳密整数検査)。系Z4row (w=4, j≥21) は K8198 T5 の検証済み内容 (G9 per-j 証明書 j=21..2000 + 一様尾部 U1-U5) からの系で、本項は再証明せず G5 (j=21..80) で直接再検証のみ。erratum は sympy による明示的 g (j=4,5) の Laurent 展開との厳密恒等比較に基づく (誤表示式との差はちょうど ρ^{j−3}σ₁)。11×11 判定 (verdicts 不消費)・ゲーム勝敗・w=3 には一切主張しない。check.py/build.py 未実行 (PC到達不可、標準開示)。
evidence: 機械検証 G0-G6 ALL PASS (標準ライブラリのみ、int/Fraction 厳密、78 チェック 0 失敗、~4秒): G0 エンジン回帰 (直接 g≡N0 積形式≡cleared form t·Q/D、D>0)、G0b Sturm セルフテスト 10 ケース (既知根多項式 + 旧バグ回帰)、G1 Z4 (d²Q₄/dw²・dQ₄/dw|_{w=t}・Q₄(t,t) 恒等式、因数正値性 Sturm、スポットグリッド 4≤t≤w≤40、T4A 回帰 w=4..60)、G2 Z5(i) (同構造 + 放物線凹性チェーン p′(t)=−48t³(2t²−3t−4)、スポットグリッド)、G3 Z5(ii) (記号 φ≡数値経路 w=17..40、u₀/u₁/v₀/v₁/β₂ 因数恒等式、raw N(17)<0・Sturm (17,∞) 根数 0、D 因数分解恒等式 w²³(w−2)⁵⁴(w−1)⁶¹(w²−3w+8)(w²−2w−1)(w²−w−4)³ と [17,∞) 正値性、h 単調性 c−Aw² (生分子 17 で負・根数 0・分母正値)、T3 忠実性 t₀=w、φ(16)>0 の文書化、φ(w)<0 w=17..1000 厳密評価)、G4 有限証明書 (j=5 w=4..16・w=4 j=6..20・楔 5 組、F<0 on [j,τ−1] + F(τ)≥j+7 + τ表回帰)、G5 w=4 j=21..80 窓再検証 (g<0 on [j,9j−9]・F(9j−8)≥j+7)、G6 z=τ=τ表 独立増分スキャン (j=4 w=4..50、j=5 w=4..17、w=4 j=6..50、楔 5 組)。独立対照: sympy で Z4/Z5(i) 全恒等式・全因数正値性・N の (17,∞) 根数 0・j=4/j=5 の c 閉形式厳密一致 (Laurent 展開) すべて PASS。

# K8200: CAPS τ=z 全称化

## 設定
K8185〜K8199 と同じ (N=(w−1)t、F、g、D、τ、z、A、R(∞)、c、E₁)。
z_j(w) := min{t ≥ j : g_j(t) > 0} (g の初回正値点)。

## 主結果

- **定理Z**: (w,j) ∈ 楔 (A(w,j)>0) ならば z_j(w) = τ_j(w)。
- **補題Z4**: g(4,t,w) < 0 for all 4 ≤ t ≤ w (Q₄ の w 凹性)。
- **補題Z5(i)**: g(5,t,w) < 0 for all 5 ≤ t ≤ w (Q₅ の w 凹性)。
- **補題Z5(ii)**: j=5, w ≥ 17, w ≤ t ≤ τ₅−1 で g ≤ φ(w) < 0
  (φ = A(τ₅−1)+R+c/(τ₅−1)+E₁(w)/w、Sturm で全称)。
- **系Z4c**: z₄(w) = τ₄(w) = w+1 (全 w ≥ 4)。
- **系Z5c**: z₅(w) = τ₅(w) (全 w ≥ 4; w ≤ 16 は有限証明書)。
- **系Z4row**: w=4, j ≥ 21 で z = τ = 9j−8 (K8198 T5 から即時)。
- **erratum**: K8198 T2 の正しい c は
  c = ρ^{j−3}(Bσ₁−2(j−1)+σ₂)+ρ^{−2}(β₁(2(w−2)−j)+β₂)+8 (B=2(w−2)−1)。
  README 表示式の「−σ₁」は二重計上 (検証器 c_cf は正しく、全定理不変)。

## 新規性
τ=z の観察 (K8186 N6・K8187 W5・K8198 O1 の 173 例) の全称昇格。
z 単体の構造 (残課題「τ との乖離可能性」) の完全排除。
c 閉形式の erratum 確定 (表示式と実装の食い違いを sympy 厳密計算で裁定)。

## 検証
verify_tau_z.py (stdlibのみ、int/Fraction 厳密):
78 チェック 0 失敗 (~4秒) + sympy 独立対照全 PASS。

## 残課題
1. 楔外 (A≤0) での z の不在は K8199 NFW で既に全称証明済み (τ も定義されない)。
   残るは非楔・有限領域の詳細構造 (N≤N_alt 符号地図、K8191 O3 系)。
2. E₂ = |c|+E₁ の改善による |τ−P|<1 の証明グレード化 (正しい c で再導出)。
3. ユーザー優先テーマの未解確認: s_n・K_n 未確定値、4×m q=8、3×m q=5/q=4、
   r人対戦・d次元版、円・直線の整数論。
