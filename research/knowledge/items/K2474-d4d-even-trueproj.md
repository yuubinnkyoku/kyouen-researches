---
id: K2474
title: "D4d族偶数mの真射影on-setの全称決定 (D4D-EVEN-TRUEPROJ): 正規直交(β,τ)座標でV=box（[-1/2,1/2]³_β×[-1/m,1/m]_τ・K2427 E2）ゆえ各box面の射影足は閉形式（固定座標そのまま・自由座標0）でfoot==barycenter∈relint(F)。よって真射影on-set==relint on-set==積集合{0,ε_i e_i}×…×{0,2ε_τ/m e_τ}（サイズ2^(4−dim F)・K2427 E5 product補題）で、tie恒等式|w|²−2·foot·w=0はmが相殺する代数恒等式。真射影スペクトル{1,2,4,8,16}・hist {1d:8:32, 2d:4:24, 3d:2:8}・dim-0 {16:16} for ALL even m≥2。奇数m側（K2471・K2472）で必要だったSturm根計数・符号チャート・候補殻が不要になる（boxゆえ足が自明・Gram特異性問題が現れない）。24 checks failures=0・3回byte-identical・14偶数m値で集合単位の独立有限相互検証"
kind: proposition
status: proved
topics: [geometry, variants, verification, lattices]
aliases: [D4D-EVEN-TRUEPROJ, D4D-EVEN-TRUE-PROJECTION-ONSET, D4D-EVENM-BOX-FOOT-CLOSED-FORM]
relations:
  - {type: extends, target: K2472, note: "K2472（D4D-TRUEPROJ・奇数m）が残置課題(a)として残した「偶数m側の真射影on-set解析」を決着。奇数mでは足がu=1/m²の有理関数でSturm根計数・符号チャート・候補殻が必要だったのに対し、偶数mではV=box（K2427 E2）のため足が閉形式（固定座標そのまま・自由座標0）になり、直交積構造（K2427 Part E）が証明を代数恒等式レベルに簡約する。この対比が偶数m格子の直交積分解の帰結であることを同定"}
  - {type: extends, target: K2471, note: "K2471（D4D-PROJ）の残置課題(a)「偶数m側」も決着。K2471はM=m²領域のSturm根計数で奇数m全284面を証明したが、偶数m側は本itemの閉形式で全称決定され、D4d族の真射影on-setは奇偶両側で確定（奇数: hist {1d:1:64,1d:4:80,2d:2:24,2d:3:90,3d:2:26}+dim-0 {5:40,8:16}、偶数: hist {1d:8:32,2d:4:24,3d:2:8}+dim-0 {16:16}）"}
  - {type: depends_on, target: K2427, note: "V=box（E2: relevant 8ベクトル±e_i・±(0,0,0,2/m)の半空間がbox境界そのもの・16頂点・dist²=3/4+1/m²）とdim-d面relint on-setサイズ2^(4−d)のproduct補題（E5・全偶数m≥2で証明済み）を論理的前提として使用。本kitはE2を14値で再検証（box⊆H_wを16頂点×全window格子点で機械検証・|w|>2はCauchy-Schwarzで自動）し、E5の値を14値×81面で集合単位の独立再検証（予測積集合と完全一致1,134/1,134）"}
artifacts:
  - {path: research/experiments/d4d-evenproj-2256z-20261215/scripts/d4d_evenproj.js, role: verifier, note: "偶数m真射影on-set検証kit（純JS・依存なし・決定論的・BigInt Frac・float不使用）。E0基底直交性・E1 V=box（14値）・E2 81面のfoot閉形式（⊥自由方向・∈aff・barycenter==foot・∈relint・1,134/1,134）・E3 window完全列挙argmin on-set==予測積集合（81面×14偶数m・集合単位一致1,134/1,134・dist²==|foot|²）・E4 hist/spectrum・E5 tie恒等式（全予測メンバー×14値・8,750/8,750）。24 checks failures=0・3回byte-identical・約1秒"}
  - {path: research/experiments/d4d-evenproj-2256z-20261215/output/log.json, role: data, note: "正本（1,106 bytes・3回byte-identical・sha256 6d12406d…・hist/spectrum/検証計数）"}
  - {path: research/experiments/d4d-evenproj-2256z-20261215/output/run1.log, role: data, note: "実行stdout（3回byte-identical・sha256 580828f0…・stderrは環境由来node警告のみ）"}
  - {path: research/experiments/d4d-evenproj-2256z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest（script・log.json・run{1,2,3}.{log,err}）"}
---

# D4d族偶数mの真射影on-setの全称決定 (D4D-EVEN-TRUEPROJ)

## 命題

全偶数m≥2について、D4d_m格子のVoronoi胞Vの全80面+内部に対し:

1. 0からaff(F)への射影足は閉形式
   **foot(F) =（固定β座標 ±1/2・固定τ座標 ±1/m・自由座標 0）**、
2. **foot == barycenter(F) ∈ relint(F)**、
3. 真射影on-set（argmin格子点集合）は
   **on-set(foot(F)) = 積集合 {0, ε_i e_i} × … × {0, 2ε_τ/m e_τ}**
   （サイズ 2^(4−dim F)・K2427 E5）。

帰結として偶数mの真射影スペクトルは **{1, 2, 4, 8, 16}**、
histは **{1d:8:32, 2d:4:24, 3d:2:8}**・dim-0 **{16:16}**・内部 {1}。

## 証明

正規直交(β,τ)座標（|x|²=|β|²+τ²・内積標準・E0機械検証）で作業する。

**(1) 足の閉形式**: box面Fは座標固定で定義され、aff(F)の方向ベクトルは
自由座標方向e_j（j∉S）。foot=（固定値・自由0）はfoot·e_j=0で全方向に
直交し、固定座標が面の値と一致するのでaff(F)に属す。よってfootは
0からaff(F)への直交射影。**自由座標の射影は常に0**（直交積構造）で
あり、奇数m側（K2471・K2472）で必要だったGram特異性判定・Sturm根計数・
符号チャート・候補殻が全て不要になる。

**(2) foot == barycenter ∈ relint**: 面頂点の自由座標は±boundで対称なので
その平均は0、固定座標は平均不変。ゆえにbarycenter==foot。
自由座標0 ∈ (−bound, bound) なので foot ∈ relint(F)。

**(3) on-set**: relint上でon-setは一定（標準Voronoi事実）なので
真射影on-set == relint on-set。サイズ2^(4−d)はK2427 E5（product補題・
全偶数m≥2で証明済み）。メンバーのtie恒等式は
w = Σ_{i∈T_β} ε_i e_i + c·(2ε_τ/m)e_τ に対し
|w|² = |T_β| + 4c/m²・foot·w = |T_β|/2 + 2c/m² ゆえ
|w|² − 2·foot·w = 0（**m相殺・代数恒等式**）。
on-setメンバーは|w| ≤ 2|foot| ≤ 2（|foot|² = #fixed_β/4 + [τ固定]/m² ≤ 1）
よりwindow |w|² ≤ 4で全て被覆される（E3の全称正当化）。

## 検証

kit（d4d_evenproj.js）は14偶数m値 {2,4,…,28} × 81面について:

- E1: V=box（box⊆H_wを16頂点×全window格子点で検証・relevant 8ベクトル確認）
- E2: foot閉形式・barycenter==foot・∈relint（1,134/1,134）
- E3: window完全列挙のargmin on-setが**予測積集合と集合単位で一致**
  （1,134/1,134・dist²==|foot|²）
- E5: tie恒等式（8,750/8,750・正確Frac）

24 checks failures=0・3回実行byte-identical（stdout・log.jsonとも）。

## エピステミックな位置づけ

- 全称性の根拠は閉形式（mに依存するのはτ境界1/mとメンバーτ成分2/mのみ・
  後はm非依存の代数的事実）+ K2427 E2/E5の引用。14値検証は独立有限
  相互検証であり、全称性の根拠そのものではない（K2471/K2472の奇数m側
  と同じ構造）。
- 奇数m側との対照: 奇数mはhist {1d:1:64, 1d:4:80, 2d:2:24, 2d:3:90,
  3d:2:26}・dim-0 {5:40, 8:16}（K2471・K2472・2独立機械証明）で
  スペクトル{1,2,3,4,5,8}、偶数mは{1,2,4,8,16}（本item）。偶数mでは
  on-setサイズが次元について単調減少2^(4−d)になり、積構造の帰結として
  全て2の冪になる。
- 11×11空盤のUNKNOWN判定は不変。verdicts不消費。check.py/build.pyは
  統合時に実行（本セッションはPC到達不可のため未実行）。
