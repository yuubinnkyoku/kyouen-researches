---
id: K2747
title: "定理 famB 通過型の全称決定 [PROVED]: famB = {−f4+g_m}（m 偶数, 6 ≤ m ≤ s+2, s = 2k−2 偶数 ≥ 12, piecewise box_q0: ep− box = g(2θ)+g((s+2)θ), ep+ box = 2sin((s+2)θ)）は ep− 窓根 ⟺ (s,m) ∈ {(18,8),(20,6),(20,14),(22,6),(24,6)}（k 表示 10:8, 11:6, 11:14, 12:6, 13:6）・ep+ 窓根 ⟺ (s,m) ∈ {(16,8),(18,6)}（k 表示 9:8, 10:6）・全根一意 — K2743 (FAMDRIFT) の famB 寿命行・K2719 のメンバー行を全称化し、famB が「通過型」（有限 s でのみ窓根を持ち s ≥ 26 で ep− 根消滅・s ≥ 20 で ep+ 根消滅）であることを手証明 + 独立機械認証で確定。**ep− 根消滅の機構（midband 押し上げ）**: 閉形式 E0(m,s) = g((2m−s)θ)+g((s+2)θ)（対称性 E0(m,s) = E0(s−m,s)）、Em(m,s) = −2sin(mθ)·g((s+2)θ) に対し、端点は E0m(s−4,s) = 2cos(4c)−2cos(2c) < 0（c = π/(2s+1)、2035z の D_{k−3}(θ_hi) 閉形式 2(2cos z+1)(cos z−1), z=2c と同一）、E0m(s−2,s) = −2sin(c)g(3c) < 0、Em(s,s) ≤ a(−4+3.125a+12a²) < 0、Em(s+2,s) ≤ a(−6+2a+12a²) < 0（a = π/(2s+1)）で全 s で負、一方 midband は Em(m,s) ≥ a(2−28a−46.33a²) > 0（s ≥ 26、全偶数 m ∈ [8, s−6]）で押し上げられ、窓は増加方向で一貫して正 → 根なし。**ep+ 根消滅の機構（4 分割帯）**: E0p(m,s) = 2sin((2m−s)θ)−2sin((s+2)θ)、Ep(m,s) = −2cos(mθ)·2sin((s+2)θ) を増加帯（m ≤ s/2+1: E0p(m,s) ≥ E0p(6,s) = c(2−22c−36c²)·… > 0, s ≥ 20）・mmix 帯（s/2+2 or s/2+3: E0p(mmix,s) ≥ √2−1−4c−8c² > L·ε⁺max, s ≥ 22）・減少帯（Ep(m,s) ≥ Ep(s−6,s) > 0, s ≥ 22）・高帯（{s−4,s−2,s,s+2}: P3 符号、Ep(s−4,s) > 0 は s ≥ 24 手証明 + s ≤ 1000 機械）に分け、各帯で別々の下界で窓内正値。**カミソリ（境界の閉形式予言）**: Em(6,24) = −3.2e-3 → Em(6,26) = +4.25e-3（ep− 最後のメンバー m=6 の符号反転が s=24/26 境界を決定）、E0p(6,18) = −5.9e-3 → E0p(6,20) = +1.17e-2（ep+ 境界 18/20）。k ≤ 6（s ≤ 10）は K2743 有限 atlas の COMPUTED 範囲。**2035z 整合**: 2035z が報告した ep+ handoff 3 対 {(9,6),(9,10),(10,12)} は piecewise box_q0 では存在せず（enum すべて false）、2035z の famC/famD 分析との閉形式照合で E0m(s−4,s) の角度恒等式 ((s−4)c = π/2−4c) を修正。**機械認証**: BigInt 区間演算（方向付き丸め・scale 2^160・剰余つき π・sin/cos Maclaurin+Lagrange 剰余）で certify allOK: true（149,691 checks・0 failures・端点 s ≤ 1000・sweeps・窓内 64 分割正値・根一意性導関数方式・決定性 2 回 byte 一致）・roots 2 分法厳包含 7 根・enum float 交叉確認で K2743 寿命表・K2719 メンバー行と完全一致。**実装教訓**: (1) 根条件は窓端符号と通過方向（isNeg(e0)&&isPos(em)）のセットで定義する（初実装は方向を逆に書いた、Em < 0 で結果不変だが条件は誤り）; (2) 手計算の角度恒等式は独立ソース（2035z 閉形式）との照合で検証する; (3) メンバー分類境界 mmix(18)=12 は sin(3c) の符号反転で決まり数値検証してから証明に落とす; (4) 区間証明の帯分割は各帯で別々の下界。次課題: K2744「+21 gap 常在機構」、F_j ladder（K2748, 2125z 進行中）との接続"
kind: theorem
status: proved
aliases: []
topics:
- cond-migration
- conditional-forms
- below-roots
- famb-passage
relations:
- type: extends
  target: K2743
  note: FAMDRIFT 寿命表の famB ep−（k=10..13）・ep+（k=9..10）行を全称化し、通過型の根消滅境界（s=24/26, 18/20）を閉形式の符号反転として説明
- type: extends
  target: K2719
  note: COND-MIGRATION の famB メンバー行（10:8, 11:6, 11:14, 12:6, 13:6 / 9:8, 10:6）を全称化。通過型の機構は「midband 押し上げ + 4 分割帯正値」
- type: extends
  target: K2746
  note: EDGE-LEMMA・閉形式テンプレート・permd.js 区間演算アーキテクチャを famB に流用。famD/famC（永久型）と famB（通過型）で COND-MIGRATION の両極を全称確定
artifacts:
- path: research/experiments/fambpass-2105z-20261220/PROOF.md
  role: proof
  note: 手証明（全偶数 s ≥ 12）。単調性は厳密不等式、midband 押し上げと 4 分割帯の明示定数つき下界、2035z 整合、正誤表
- path: research/experiments/fambpass-2105z-20261220/fambcert.js
  role: verification-script
  note: BigInt 区間演算の独立機械認証（certify/roots/enum/all）。certify allOK: true 149,691 checks・決定性 2 回 byte 一致
- path: research/experiments/fambpass-2105z-20261220/outputs/fambcert-enum.json
  role: verification-output
  note: float 交叉確認。K2743 寿命表・K2719 メンバー行と完全一致、2035z ep+ handoff 3 対は false
---

## 概要

famB = {−f4+g_m}（m 偶数, 6 ≤ m ≤ s+2, s = 2k−2 偶数 ≥ 12）の窓根を
全称決定（手証明 + 独立機械認証、2026-12-20 セッション 2105z）。
K2746 が確定した famD/famC（永久型）と対で、COND-MIGRATION の
「通過型」側の全称確定。k ≤ 6（s ≤ 10）は K2743 有限 atlas の
COMPUTED 範囲（本定理の外）。

## 主張

piecewise box_q0（K2746 規約）で:

- ep− box = g(2θ)+g((s+2)θ): 窓根 ⟺ (s,m) ∈ {(18,8),(20,6),(20,14),
  (22,6),(24,6)}（k 表示 10:8, 11:6, 11:14, 12:6, 13:6）。
- ep+ box = 2sin((s+2)θ): 窓根 ⟺ (s,m) ∈ {(16,8),(18,6)}
  （k 表示 9:8, 10:6）。
- 全根一意。K2743 寿命表・K2719 メンバー行と完全一致
  （enum float 交叉確認 match=true）。

## 手証明の骨子（PROOF.md 参照）

閉形式: E0(m,s) = g((2m−s)θ)+g((s+2)θ)（θ=π/s・両窓共有端点、
対称性 E0(m,s) = E0(s−m,s)）、Em(m,s) = −2sin(mθ)·g((s+2)θ)
（ep− 端）、E0p(m,s) = 2sin((2m−s)θ)−2sin((s+2)θ)、
Ep(m,s) = −2cos(mθ)·2sin((s+2)θ)（ep+ 端）。

- **ep− 根なし（s ≥ 26）**: 端点は全 s で負
  （E0m(s−4,s) = 2cos(4c)−2cos(2c) < 0 — 2035z の D_{k−3}(θ_hi)
  閉形式 2(2cos z+1)(cos z−1), z=2c と同一、
  E0m(s−2,s) = −2sin(c)g(3c) < 0、Em(s,s) ≤ a(−4+3.125a+12a²) < 0、
  Em(s+2,s) ≤ a(−6+2a+12a²) < 0、a = π/(2s+1)）、
  midband は Em(m,s) ≥ a(2−28a−46.33a²) > 0（s ≥ 26・全偶数
  m ∈ [8, s−6]）で押し上げ → 窓は増加方向で一貫正 → 根なし。
  s ∈ {12..24} は 5 根（閉形式 razor: Em(6,24) = −3.2e-3 →
  Em(6,26) = +4.25e-3 の符号反転が境界を決定）。
- **ep+ 根なし（s ≥ 20）**: 4 分割帯。増加帯（m ≤ s/2+1:
  E0p(m,s) ≥ E0p(6,s) > 0）、mmix 帯（s/2+2 or s/2+3:
  E0p(mmix,s) ≥ √2−1−4c−8c² > L·ε⁺max）、減少帯
  （Ep(m,s) ≥ Ep(s−6,s) > 0）、高帯（{s−4,s−2,s,s+2}: P3 符号、
  Ep(s−4,s) > 0 は s ≥ 24 手証明 + s ≤ 1000 機械）。
  razor: E0p(6,18) = −5.9e-3 → E0p(6,20) = +1.17e-2。
- 根一意性: 各窓内で gap 関数の導関数符号（単調性補題 A1–A6・B1–B3）。

## 機械認証

fambcert.js（BigInt 区間演算・permd.js アーキテクチャ流用）:
certify allOK: true（149,691 checks・0 failures・端点 s ≤ 1000・
sweeps・窓内 64 分割正値・根一意性導関数方式・(F2) midband
s ∈ [26,1000]・決定性 2 回 byte 一致）・roots 2 分法厳包含 7 根・
enum float 交叉確認（K2743 寿命表・K2719 メンバー行と完全一致）。

## 2035z との整合

- 2035z の ep+ handoff 3 対 {(9,6),(9,10),(10,12)} は piecewise
  box_q0 では存在しない（enum すべて false）。
- 2035z の D_{k−3}(θ_hi) 閉形式との照合が E0m(s−4,s) の角度恒等式
  （(s−4)c = π/2−4c）の修正を誘導（正誤表 §13 参照）。

## エピステミック状態

- 主張は手証明（全称・全偶数 s ≥ 12）+ 機械認証（有限範囲・独立手法）
  の二重確認。
- game-level 主張（11×11 空盤等）には言及しない。verdicts 不消費。
- check.py/build.py 未実施（repo checkout なし・慣例開示）。
- 次課題: famB の一般化（m 奇数・固定ピース交換）、F_j ladder
  （K2748・2125z/2135z で ep+ 構造と never-dies が確定済み）との
  窓横断比較。K2744 (achieved-exchange) は 1820z/1920z レーン継続中。
