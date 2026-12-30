id: K8185
title: CAPS j=4 スライスの完全決定 — 定理T4A (D₄ < 0 ⟺ w ≥ t)・定理T4B (LN: 全レベル ≤ 0 ⟺ w ≥ t−1)・定理T4C (w ≥ t−1 ⟹ Δ₄ < 0)・系T4D (j=4 tier-deepening 完結) の全称証明。正規化レベル g₄(k) の w 単調減少 (補題M) と境界多項式 (S(k)・p(t)・h(t)) による初の行レベル完全決定
kind: theorem
status: proved
topics: [fixed-width, caps-counting, verification]
aliases: []
relations:
- type: extends
  target: K8181
  note: 観察LM (ティア⟹レベル列非増加) の全称化という残課題のうち j=4 行を、LM を経由せず直接完全決定。観察RM の j=4 行 (w≥t−1 全レベル≤0・w≥t ティア) を全称定理 T4B/T4A に昇格。定理LC の j=4 適用で Δ₄ ≤ −t (T4C)。系TS (j 接尾辞・j₀≥4) と合わせ j=4 の tier-deepening が全称完結
- type: extends
  target: K8184
  note: 旧 K8179 (caps-dt-wmonotone)。Vandermonde レベル分解 Δ = Σ C(t,k)F_j とレベル概念の j=4 完全決定版。Δ₄ = Σ_{k≤t−1}C(t,k)F^{(4)}(k) の符号が w≥t−1 で厳密に負 (T4C)、D₄ = F^{(4)}(t)−11 の符号が w≥t を境に完全反転 (T4A)
- type: related
  target: K8170
  note: 定理LE (D_j < 0 ⟺ ティア参加) の j=4 行のティア境界 w_tier(t,4) = t を全称確定 (観察的境界の昇格)
- type: related
  target: K8069
  note: engine 規約 (raw_S/B/Φ、N=t(w−1)、deficit ラベル (1,j)) を使用
artifacts:
- path: research/experiments/caps-t4-slice-20261230/README.md
  role: proof
  note: 補題N (正規化レベル g₄)・補題M (g₄ の w 単調減少、A(N) 放物線の頂点論法)・補題A (境界多項式 S(k)、差分 D(k) の端点評価)・補題B/C/D (1 変数閉形式)・定理T4A/T4B/T4C・系T4D の完全手証明と予想T4C-converse・観察 (j=5 ティア帯) を完全記述
- path: research/experiments/caps-t4-slice-20261230/scripts/verify_t4_slice.py
  role: verifier
  note: G1-G11 fail-closed 機械検証 (標準ライブラリのみ、0.8秒、69,505 チェック 0 失敗)。観察ゲート (G9c/G11) は ok 判定から除外
- path: research/experiments/caps-t4-slice-20261230/output/output_t4_slice.json
  role: evidence
  note: 全ゲート報告 (status: pass、T4C-converse 有限掃引 4,416 点違反 0・j=5 帯 304 点違反 0 込み)
- path: research/experiments/caps-t4-slice-20261230/MANIFEST.sha256
  role: manifest
scope: 定理T4A (D₄<0 ⟺ w≥t)・定理T4B (LN ⟺ w≥t−1)・定理T4C (w≥t−1 ⟹ Δ₄<0)・系T4D・補題M/N/A/B/C/D は全称 (手証明 + 恒等式の機械対照、t≥4, w≥4)。予想T4C-converse (w≤t−2 ⟹ Δ₄≥0) は有限掃引 (t≤49×w≤99、事前 t≤79×w≤159、違反 0) のみで未証明 (二項シフト積のため固定次数有理式法が直接適用不可)。j=5 ティア帯 (t∈[w²−5w+12, w²−3w+7]) は観察grade。11×11 判定 (verdicts 不消費)・ゲーム勝敗・w=3 には主張しない。check.py/build.py 未実行 (PC到達不可、標準開示)。
evidence: 機械検証 G1-G11 ALL PASS (0.8秒、標準ライブラリのみ、69,505 チェック 0 失敗): G1 engine回帰 1,674 (D₄=F^{(4)}(t)−11・Δ₄ Vandermonde 閉形式、0不一致)、G2 恒等式(**) j=4 15,066 (0不一致)、G3 g₄ 正規化交叉乗算 7,128 (0不一致)、G4 補題M 10,476 (A(N) 恒等式・頂点不等式・離散単調性、0失敗)、G5 補題A 2,810 (S(k) 閉形式・S(t−1)=(t−3)(6t²−13t−4)・D 端点・掃引、0失敗)、G6 補題B 152、G7 補題C 255 (γ(t) 閉形式・C(3t−3,t−1)γ(t)>11 有限直接+crude bound、0失敗)、G8 補題D 316 (h(t) 分解恒等式、0失敗)、G9 定理直接掃引 19,708 (T4A/T4B ⟺・T4C 前方・系T4D、0違反)、G9c [観察] T4C-converse 4,416 点違反 0、G10 K8184 定理DM 回帰 (D_t w 単調減少・減少量≥4) + K8181 定理LI 回帰 (F(0)=0・F(1)=11−3j・F(t)=D_j+j+7・D_j(w+1)=Σ−j−7) 7,200 (0失敗)、G11 [観察] j=5 帯 304 点違反 0。
