id: K8184
title: CAPS D_t の w 単調減少の全称証明 (定理DM: D_t(w+1) < D_t(w), 減少量 ≥ 4, 全 t≥4, w≥4) — Vandermonde レベル分解 Δ = Σ C(t,j)F_j と補題F (全 F_j ≤ 0, F_t = 0, F_{t−1} = 11−3t) による K8170 観察の昇格・系 (deficit 線形増大 −D_t ≥ −D_t(4)+4(w−4)・gap Φ(4)−B(1,t) 厳密増加)・general-j tier-deepening 観察
kind: theorem
status: proved
topics: [fixed-width, caps-counting, verification]
aliases: []
relations:
- type: extends
  target: K8170
  note: 同 item が関係欄に「乖離 D_t は w について狭義減少という観察」と記録していた有限観察 (t=4..24, w=4..50 で非単調ペア 0) を全称定理に昇格。t=4 厳密閉形式 D₄ = 2N−19−C(N−4,3) と定理LE (D_t < 0) は回帰ゲート G9 で保持
- type: extends
  target: K8169
  note: 補題L のラダー閉形式 S_ladder(j,t,w) を出発点として D_t・general-j 閉形式を誘導 (G1 engine 回帰)。Vandermonde 分解は K8169 の Δ恒等式 (w→w+1 テレスコープ) の代数的な精緻化にあたる
- type: extends
  target: K8174
  note: T5 (着地 rung 番号の w 有界性 j_w ≤ 9) と両立が確定: 番号は w によらず有界だが、乖離 −D_t は w について線形以上に増大する (系T2)。tier (1,t) は「浅く止まりながら深く乖離する」構造
- type: related
  target: K8178
  note: 同 item の次回候補②「D_t の w 単調減少の全称証明」の実行・完遂。M3 組立定理の前提 (定理LE) を強化し、below-Φ(4) ティアの d≥2 側ラダー項 L(j) の挙動が w 軸で単調であることが全称保証された
- type: related
  target: K8086
  note: クロス除数問題 m=3 行。δ₂ のラダー参加項 {L(j)} と D_t の w 単調性により、w 増大時の tier 構造の安定性 (ティア常在・乖離拡大) が全称化。勝者比較 ρ₄<δ₂ は引き続き残課題
- type: related
  target: K8069
  note: engine 規約 (raw_S/B/Φ、N=t(w−1)、deficit ラベル (1,t) := ladder index j=t) を使用
artifacts:
- path: research/experiments/caps-dt-wmonotone-20261230/README.md
  role: proof
  note: 定理DM (T1 厳密減少・T2 減少量≥4・T3 gap 厳密増加) の全称手証明: Step0 閉形式 → Step1 Vandermonde 分解 Δ = Σ_{j=1}^{t}C(t,j)F_j → Step2 補題F の Pascal 書き換え (F = (t−1)C(a,k−1) − 2Σ_{m=a}^{b−1}C(m,k−1) − 2(t−3)C(b,k−1) + 2C(b,k−2), a=N−t, b=N−3) → Step3 符号 (k=0: F=0, k=1: F=11−3t<0, k≥2: 2t²−7t+2>0 / t=4 は 3k<N+1) → Step4 結論 Δ ≤ t(11−3t) ≤ −4。系の導出、観察 (general-j tier-deepening)、K8170/K8174 との関係を完全記述
- path: research/experiments/caps-dt-wmonotone-20261230/scripts/verify_dt_wmonotone.py
  role: verifier
  note: G1-G9 fail-closed 機械検証 (標準ライブラリのみ、~5秒)。証明の全ステップの恒等式・不等式を機械対照し、主張・系を直接掃引、K8170 回帰を保持
- path: research/experiments/caps-dt-wmonotone-20261230/output/output_dt_wmonotone.json
  role: evidence
  note: 全ゲート報告 (status: pass, 合計 ~140,000 チェック・0 失敗、G8 観察 11,379 点違反 0 込み)
- path: research/experiments/caps-dt-wmonotone-20261230/MANIFEST.sha256
  role: manifest
scope: [改番記録 2026-12-30: 旧 K8179。Phase55 レーンの K8179-two-group-rigid-rotation-sharp (17:29Z 先出版) との番号衝突解消のため、AGENTS.md 再採番規約 (後出版側の再採番) により K8184 へ改番。命題・status・relations・artifacts は一切不変。実験キット research/experiments/caps-dt-wmonotone-20261230/ は歴史資料として旧番号のまま保持] 定理DM (T1-T3)・補題F は全称 (手証明 + 恒等式の機械対照、t≥4, w≥4)。general-j tier-deepening (D_j(t,w)<0 ⟹ D_j(t,w+1)<D_j(t,w), t=4..25, j=2..t, w=4..49, 11,379 点違反 0) は観察grade (j<t では F_k に (t−j)C(N−1,k−1) 正項が入り全称証明未解決、次回候補)。11×11 判定 (verdicts 不消費)・ゲーム勝敗・w=3 には主張しない。check.py/build.py 未実行 (PC到達不可、標準開示)。
evidence: 機械検証 G1-G9 ALL PASS (~5秒、標準ライブラリのみ): G1 engine回帰 567 (閉形式 = S_ladder(t,t,w)−2Φ(4)・general-j 閉形式、0失敗)、G2 Vandermonde分解 837 (t=4..30×w=4..34、0不一致)、G3 補題F書き換え 20,124 (0不一致)、G4 F符号・特殊値 110,814 (positive_F 0・F_t=0・F_{t−1}=11−3t)、G5 不等式ステップ 0失敗 (2t²−7t+2>0, 11−3t<0, 3k<N+1)、G6 主張直接 2,530 ステップ (非減少 0・減少量<4 は 0)、G7 系 0失敗 (deficit 増加・gap 厳密増加・gap ≥ gap4+2(w−4))、G8 tier-deepening観察 11,379 点違反 0 (観察grade)、G9 K8170回帰 0失敗 (D_t<0 全点・t=4 閉形式)。
