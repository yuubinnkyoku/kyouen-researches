---
id: K8098
title: CAPS Φ_d(t,w) の t 単調性の全称定理化 — 定理RM (比の t 厳密単調増加 Φ_d(t+1,w)·B₁(0)(t,w) > Φ_d(t,w)·B₁(0)(t+1,w))・系T (I_d(t)<0 ⟹ I_d(t+1)<0、K8093 予想T の解決)・系d* (d*(t+1,w) ≥ d*(t,w) 全称)・κ_d の d 依存性発見 (κ_d = 2+t(t−1)/(t(u−1)−d+2)、旧 κ(t) は d=1 スライス) (K8093 予想T の昇格)
kind: theorem
status: proved
topics: [fixed-width, caps-counting, verification]
aliases: []
relations:
- type: extends
  target: K8093
  note: 未証明だった予想T (d* の t 単調性) を系T・系d* として全称解決。I_d(t,w) = G(t(w−1)) の自由化・定理U (I_d < 0 ⟺ d ≤ d*) をそのまま使用。系W (w 単調) と合わせ d* は t・w の両方向に単調非減少
- type: related
  target: K8092
  note: 定理U・d* 定義経由。d* の (t,w) 平面構造が t 方向にも単調であることを全称保証し、below-Φ 侵入マップの t 依存領域の解析に制約を与える
- type: related
  target: K8086
  note: クロス除数問題・below-Φ(m+1) ティアの構造解析において、d* の t 方向単調性という全称制約を追加
artifacts:
- path: research/experiments/caps-tmono-20261229/README.md
  role: proof
  note: 定理RM 手証明全文。κ_d の d 依存性 (反例 (3,2,2): Core=40 ≠ 35 で旧記録を修正)、補題A (Φ_d = M_d·Z+q、M_d=R_d·κ_d)、D恒等式、補題B (R(t+1)≥R(t))、補題C (Δκ_d>0)、補題G (λ₀ ≥ u(2t+1)/(t+1) ≥ 7/2、Bernoulli)、補題D (E_d := (Z−u)Δκ_d − uκ_d > 0、基底は d の凹2次式の端点閉形式 J_2/J_{u+1}、帰納は Pos比≥7/2 vs Neg比≤8/3)、補題F (q>0 ⟹ R_d·E_d ≥ q(1−1/λ₀)、4レジーム: u=2 は Z≥5t+5 帰納・t=3,d=u+1 は10次多項式 P3 全係数正・t=4 は P4a/P4b・t≥5 は AM-GM と2レジーム)、組立 (uM+q<0 直接正 / uM+q≥0 は D/2 下界)
- path: research/experiments/caps-tmono-20261229/scripts/verify_tmono.py
  role: verifier
  note: T1-T13 fail-closed 機械検証。補題A恒等式 96107点 0 bad (κ_d 修正版)、補題B/C/D恒等式、定理RM 直接 14467点、系T 18228点、組立不等式、多項式係数埋め込み (P3/P4a/P4b、分母込み)
- path: research/experiments/caps-tmono-20261229/output/tmono_verification.json
  role: evidence
  note: 全ゲート報告 (all_pass: true)
- path: research/experiments/caps-tmono-20261229/MANIFEST.sha256
  role: manifest
scope: 行プロファイル軸。定理RM・系T・系d* は全 t≥3・w≥3 (u=w−1≥2)・d∈[2,w] の全称定理 (手証明 + 機械確認)。d=1 は I_d 定義上別扱いで本証明の対象外。d* の閉形式・勝者判定 (d=1 のティア)・11×11 判定・ゲーム勝敗には主張しない。check.py/build.py 未実行 (PC到達不可、標準開示)。
evidence: 手証明 (README完全記述、補題A-G+D恒等式+組立) + 機械検証 T1-T13 ALL PASS (~0.4秒): T1 補題A恒等式 1430点 0 bad、T2 Φ_d 正値 664点、T3 D恒等式 10940点、T4 組立 16456点、T5 補題B 1232点、T6 補題C 30785点、T7 補題D E_d>0 508点、T8 補題D基底 J閉形式 69点、T9 補題G λ₀下界 125点、T10 定理RM直接 5694点、T11 系T 5832点、T12 補題F 14398点、T13 多項式係数 7974点。worst margin 6/35 at (3,2,3)。
