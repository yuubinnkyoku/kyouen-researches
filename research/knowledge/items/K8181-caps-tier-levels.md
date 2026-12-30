id: K8181
title: CAPS general-j ティアのレベル構造 — 定理SJ (D₂ = 5C(N−3,t−1)+(3t−3)C(N−3,t−2)+(t−2)C(N−3,t−3)−9 ≥ 753 > 0・D₃ = 2C(N−3,t−1)+(2t−4)C(N−3,t−2)+(t−3)C(N−3,t−3)−10 ≥ 311 > 0 の全項正閉形式)、系TS (ティアの j 接尾辞性・j₀ ≥ 4)、定理LI (レベル恒等式 F(0)=0・F(1)=11−3j・F(t)=D_j+j+7・D_j(w+1)=ΣC(t,k)F(k)−j−7)、定理LC (レベル非増加 + j≥4 ⟹ 深化・ティア持続の判定基準)、観察LM (ティア⟹レベル非増加、53,361点違反0 — 全称化すれば general-j tier-deepening 完結の唯一リンク)
kind: theorem
status: proved
topics: [fixed-width, caps-counting, verification]
aliases: []
relations:
- type: extends
  target: K8184
  note: 同 item の j=t に対する補題F・定理DM を一般 j のレベル構造へ拡張。j=t では「全レベル ≤ 0」を直接証明したが、一般 j では (t−j)C(N−1,k−1) 正項のため判定基則化 (定理LC) し、仮定側 (レベル非増加) を観察LM として分離。H10 で K8184 回帰 (全レベル ≤ 0・減少量 ≥ 4)
- type: extends
  target: K8170
  note: 定理LE (D_t < 0 ⟺ ティア参加) の j 構造を補完: ティア参加集合は j の接尾辞で j₀ ≥ 4 (系TS + 定理SJ)。j=2,3 は全 (t,w) で不参加
- type: extends
  target: K8169
  note: 補題L ラダー閉形式 S_ladder(j,t,w) を engine 基準として使用 (H1)。S(j) の j について厳密減少 (H5) は接尾辞性の根拠
- type: related
  target: K8178
  note: δ₂ のラダー参加項 {L(j)}_{j=2..t} のうち L(2), L(3) に対応する D₂, D₃ は常に正 (below 不参加) であることが確定。M3 組立の候補定義への影響なし
- type: related
  target: K8086
  note: クロス除数問題 m=3 行。ティアの j 構造 (接尾辞・j₀≥4) とレベル分解により、general-j tier-deepening の全称化に必要な材料が定理SJ/LI/LC + 観察LM に分解された
- type: related
  target: K8069
  note: engine 規約 (raw_S/B/Φ、N=t(w−1)、deficit ラベル (1,j)) を使用
artifacts:
- path: research/experiments/caps-tier-levels-20261230/README.md
  role: proof
  note: 定理SJ (Pascal 展開による全項正化、D₂≥753・D₃≥311 の下界)、系TS、定理LI (5 恒等式)、定理LC (F(0)=0 + 非増加 ⟹ 全レベル≤0、F(1)=11−3j<0 で Δ_j ≤ t(11−3j) < 0)、観察LM/RM、残課題 (LM 全称化) を完全記述
- path: research/experiments/caps-tier-levels-20261230/scripts/verify_tier_levels.py
  role: verifier
  note: H1-H10 fail-closed 機械検証 (標準ライブラリのみ、~20秒)。観察ゲート (H8/H9) は ok 判定から除外
- path: research/experiments/caps-tier-levels-20261230/output/output_tier_levels.json
  role: evidence
  note: 全ゲート報告 (status: pass、H8 観察 53,361 ティアメンバー違反 0 込み)
- path: research/experiments/caps-tier-levels-20261230/MANIFEST.sha256
  role: manifest
scope: 定理SJ (D₂,D₃ 全項正閉形式と正性)・系TS (j 接尾辞性・j₀≥4)・定理LI (レベル恒等式)・定理LC (判定基準) は全称 (手証明 + 恒等式の機械対照、t≥4, w≥4, j≤t)。観察LM (ティアメンバー 53,361 点でレベル非増加違反 0、t≤40, w≤80)・観察RM (領域地図: j=4 は w≥t−1 で全レベル≤0・w≥t でティア、j≥7 は w=4 から、t=6..25) は観察grade。general-j tier-deepening (D_j<0 ⟹ Δ_j<0) は観察LM の全称証明が残る限り観察grade 維持。11×11 判定 (verdicts 不消費)・ゲーム勝敗・w=3 には主張しない。check.py/build.py 未実行 (PC到達不可、標準開示)。
evidence: 機械検証 H1-H10 PASS (~20秒、標準ライブラリのみ): H1 engine回帰 816 (D_gen=S_ladder−2Φ(4)、0失敗)、H2 D₂閉形式 1,886 (0不一致)、H3 D₃閉形式 1,886 (0不一致)、H4 正性 D₂≥753・D₃≥311 + 項単調性 (0失敗)、H5 S(j) 厳密減少 (0失敗)、H6 レベル恒等式 10,692 (F(0)=0・F(1)=11−3j・F(t)=D+j+7・D(w+1)=Σ−j−7・Δ=Σ_{k≤t−1}、0失敗)、H7 判定基準 27,276 仮定点 (深化+持続 0失敗)、H8 観察LM 53,361 ティアメンバー (レベル非増加違反 0)、H9 観察RM (t=6..25 スポット 0失敗)、H10 K8184回帰 (0失敗)。
