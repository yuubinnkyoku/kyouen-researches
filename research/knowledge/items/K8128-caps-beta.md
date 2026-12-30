---
id: K8128
title: 対角閾値の2次漸近窓全称定理 — 定理BETA (∀ε∈(0,1], ∀d≥d₀(ε)=max(28,⌊C/ε⌋+1) で ⌊A_LO·d+B_LO−ε⌋ < t_d(d) ≤ ⌈A_HI·d+B_HI+ε⌉、A_LO/A_HI = 2e±−2 (e± は e の厳密有理上下界、打ち切り次数100+テール)、β(e)=(−6e²+15e−8)/(2(e−1)) (β'(e)=−3−1/(2(e−1)²)<0 で全域単調減少)、B_HI=β(e_lo)、B_LO=β(e_hi)、C=max(187/100, 393/100+2·KE/28⁷)≈3.9300000005、KE=120(2+A_HI)(567/566)⁶(28/27)⁵/3⁵≈3.2544、d₀(ε)表 {1→28, 1/2→28, 1/5→28, 1/10→40, 1/20→79, 1/50→197, 1/100→394}、定数 K=18/25・κ=14K/(28−K)=126/341・C_u=187/100・C_l=393/100、証明は ε一様窓設計 (上側中心 x⁺・窓[x⁺,x⁺+2)、下側中心 x_lo−2・窓(x_lo−2,x_lo]、微分ゲート不要) + 29ゲート (整数多項式の y-expansion base=28 全係数非負、失敗時 Sturm 区間補完) + 独立検証レーン 10チェック ALL PASS)
kind: theorem
status: proved
topics: [fixed-width, caps-counting, asymptotics, number-theory, verification]
aliases: [caps-beta]
relations:
- type: extends
  target: K8123
  note: 定理SLOPE が1次 (傾き α=2(e−1)、d₀(ε) 付き全称) を確定したのに対し、定理BETA はその外側に ε-一様な2次窓 (A±d+B±±ε) を構成的に追加。証明技術も継承 (正乗数による多項式化、base=28 y-expansion、定数自動サイジング+失敗時バンプ) しつつ、窓の ε シフトを微分ゲート不要の設計 (v2) で処理。SLOPE の d₀ は ε−Δα 分母で 856 (ε=0.01)、BETA は切片込みで 394 (ε=0.01) とタイトに
- type: extends
  target: K8118
  note: 正規化恒等式 I_d=C(n,t−1)·f_d、f_d=2B(R−1)−(t−1)−eps、B=(d−2)(t−1)/t、R=C(N,t)/C(n,t)、eps=(2d+t−3)/C(n,t−1) と eps≤KE/d⁹ チェーン (G8a-d) を再利用。K8118 の次課題「2次漸近 (切片) の全称化」への直接回答: 切片極限 lim(t_d−2(e−1)d)=β そのものは対角K-エスカレーション (ε ごとに e 打ち切り次数を上げる) が別途必要で次課題として残す (BETA の上界で (A_HI−α)d 項が d→∞ で発散するため)
- type: extends
  target: K8098
  note: 系T ({t≥3:I_d<0} は t 上方閉) の上で f_d の符号制御を t_d の位置制御に変換。上側 f_d(t⁺_ε)≤R⁺−ε<0 (d≥d₀)、下側 f_d(t⁻_ε)≥ε−C_l/d−eps>0 (d≥d₀)
artifacts:
- path: research/experiments/caps-beta-20261230/README.md
  role: proof
  note: 定理BETA の完全証明メモ。前提 (N)(T)、ε一様窓設計、構成 (L̄,L̲,R⁺,R⁻ の全式)、チェーン (U)(L) の各行 (e^x−1≤x+x²e^x/2 項別比較、e^δ≤1/(1−δ)、δ/(2(1−δ))≤κ/d (κ=14K/(28−K))、e^x≥e·x 全域接線、eps≤KE/d⁹ の G8a-d チェーン、C=C_l+2KE/28⁷ の余裕吸収)、29ゲート一覧と機械検証、v1→v2 の差分とバグ修正11件 (RF重複分母の辞書衝突、W再スケール、VdtB因子、VdtA追加、β単調ゲートのstale根拠差し替え、y-gate区間補完、C_l seed逆方向、検証側S₄第1項)、d₀表、主張の区別 (証明済み/観測/未証明)、次課題 (対角K-エスカレーション、ceil型閉形式)
- path: research/experiments/caps-beta-20261230/scripts/beta_derive.py
  role: proof
  note: 導出+全ゲート (sympy)。29/29 PASS (21秒)。整数スケール有理関数 (RF)、Φ_hi/Φ_lo 5次テイラー符号確定版、定数自動サイジング (975点整数スキャン→seed→失敗時バンプ)、y-expansion base=28 (base>28 時は Sturm 区間補完、全ゲート base=28 直行)、constants_beta.json 生成
- path: research/experiments/caps-beta-20261230/scripts/beta_verify.py
  role: verifier
  note: 独立検証レーン (stdlib Fraction+math.comb+mpmath、sympy 不使用、beta_derive 不使用、全構成を定義から再実装)。10/10 PASS (4秒): 定数厳密再計算、アンカー8点 (t_d(10)=31…t_d(3000)=10307、厳密I_d)、サンドイッチ d∈[28,3000]全整数×ε∈{0.001,0.5,1} (違反0、最小マージン3.1e-8=O(1/d²))、厳密Fraction再確認 d∈[28,60]、mp/厳密レーン一致、定数サイジングスキャン (sup d·δ=0.6949≤0.72 等)、f_d R-bounds 30組完全Fraction、定理インスタンス d₀(ε) 7+2点、eps項境界
- path: research/experiments/caps-beta-20261230/scripts/beta_stdlane.py
  role: verifier
  note: 完全 stdlib 第2検証レーン (2026-12-30 addendum。sympy・mpmath 不使用、純 Python 整数多項式+Fraction で全構成をスクラッチ再実装)。32/32 PASS (4秒): β' 商微分恒等式、全29ゲート多項式の y-expansion base=28 再検証 (factor>0 は重複2個除き18個)、12定数厳密一致、KE 2形式恒等、同一975点厳密Fractionスキャン (sup d·δ=0.6949266056、sup d·R⁺=1.8420424548、sup(−d·R⁻)=3.9063383500、主レーン derive.log と全桁一致)、d₀表一致。開発中に taylor シフトの偽 PASS (G3/G4/G8d) と log1p_hi 符号バグを検出・修正 (README §11 の12,13)
- path: research/experiments/caps-beta-20261230/output/constants_beta.json
  role: data
  note: 全定数の整数ペア (K, κ, C_u, C_l, KE, C, e_lo, e_hi, A_LO, A_HI, B_LO, B_HI)、d₀表、スキャン情報 (sup d·δ=0.69493@28、sup −d·R⁻=3.90633@28)、29ゲート結果
- path: research/experiments/caps-beta-20261230/output/beta_verification.json
  role: evidence
  note: 検証レーン10チェックの結果 (all_pass: true、4秒) + スキャンマージン
- path: research/experiments/caps-beta-20261230/output/beta_stdlane.json
  role: evidence
  note: 第2検証レーン32チェックの結果 (all_pass: true、4秒)。ゲート・定数一致・厳密スキャン sup (文字列ペア)・d₀表
- path: research/experiments/caps-beta-20261230/scripts/diag_true.py
  role: data
  note: 真値診断。d=200/1000/4000 で t⁺=⌈x⁺⌉=t_d 全点一致、t_d−x⁺∈[0.05,0.80]⊂[0,1)、恒等式 2e·ℓ₁=2α+β (ℓ₁=1/2+1/(2α)=0.6454941767) の厳密確認、lim d(logR(t⁺)−1)=ℓ₁
- path: research/experiments/caps-beta-20261230/scripts/diag_pieces.py
  role: data
  note: d=1000 で L̄ の各ピースと真 logR を厳密比較 (L̄−logR=3.1e-7、全ピーススラック O(1/d²))
- path: research/experiments/caps-beta-20261230/scripts/beta_eval.py
  role: data
  note: v1 構成 (中心 x⁺−1) の float レーン。歴史的参考値のみ (v2 では不使用)
- path: research/experiments/caps-beta-20261230/MANIFEST.sha256
  role: manifest
scope: 対角閾値 t_d(d) := min{t≥3 : I_d(t,d)<0} の2次漸近窓 (w=d 固定軸、K8118/K8123 と同一 scope)。定理BETA は全称・構成的: ∀ε∈(0,1]、∀d≥d₀(ε)=max(28,⌊C/ε⌋+1) で ⌊A_LO·d+B_LO−ε⌋ < t_d(d) ≤ ⌈A_HI·d+B_HI+ε⌉。証明チェーン (正規化恒等式 → ε一様窓 → L̄/L̲ 構成 → R⁺/R⁻ → eps チェーン → 系T) は全リンク機械検証 (derive 29ゲート + 独立検証 10チェック + 完全 stdlib 第2検証レーン 32チェック、ALL PASS、相互独立実装)。サンドイッチ・スキャン・定理インスタンス・アンカーは有限確認であり証明の一部ではない。t_d の d>3000 の値・ceil 型閉形式 t_d=⌈2(e−1)d+β⌉ (有限観測では全点成立、t_d−x⁺∈[0.05,0.80))・切片極限 lim(t_d−2(e−1)d)=β (対角K-エスカレーション必要)・W(t,d) 閉形式・11×11 判定・d₀(ε) の最適性には主張しない。check.py/build.py 未実行 (PC到達不可、標準開示)。
evidence: 定理BETA は手証明 (README 完全記述) + 二重機械検証。beta_derive.py (sympy): 29/29 ゲート PASS (21秒) — beta-monotone (β'=−3−1/(2(e−1)²)<0、sympy 微分恒等確認)、x_hi>x_lo、factor>0 ×16 (分母因子と Φ 級数妥当性 a₀,b₀,a₁,b₁≥c/3)、G1 (δ≥0、deg32)、G1b (d·δ≤18/25、deg33)、G3 (d·R⁺≤187/100、deg36)、G4 (−d·R⁻≤393/100、deg32)、G7 (L̲≥1/2、deg30)、G8a-d (eps チェーン前提)。すべて y-expansion base=28 全係数非負で [28,∞) を直接カバー。beta_verify.py (独立実装): 10/10 PASS (4秒) — V0 定数厳密一致、V1 アンカー8点厳密I_d、V2 サンドイッチ 8919点違反0 (最小マージン 3.1×10⁻⁸ @ d≈2990)、V2b 厳密Fraction、V2c レーン一致、V3 サイジングスキャン、V4 f_d R-bounds 30組、V5 定理インスタンス (d₀表再計算一致)、V6 eps境界。定数の自動サイジングは sup d·δ=0.69493@28 → K=18/25、sup d·R⁺=1.8420@28 → C_u=187/100、sup(−d·R⁻)=3.9063@28 → C_l=393/100 (いずれも整数点スキャン seed + 全称ゲート確認)。beta_stdlane.py (完全 stdlib 第2検証レーン、2026-12-30 addendum): 32/32 PASS (4秒) — 全29ゲート多項式を y-expansion base=28 で再検証、β' 商微分恒等式、12定数厳密一致、KE 2形式恒等、同一975点厳密Fractionスキャンが主レーンと全桁一致 (sup d·δ=0.6949266056、sup d·R⁺=1.8420424548、sup(−d·R⁻)=3.9063383500)、d₀表一致。README §7 の eps チェーンを正確な5段階の式に確定 (C(n,t−1)≥C(n,5) の二項単調性、(n−4)⁵/120、G8c、G8d、下側の自明な分子上界)。