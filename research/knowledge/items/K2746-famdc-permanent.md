---
id: K2746
title: "定理 famD/famC 永久性の全称決定 [PROVED]: famD (+f_{2k−2}+1) は ep− 窓に全 k ≥ 7 でちょうど 1 根（ep+ に根なし）・famC (+g_{2k−2}+1) は ep− 窓に根なし・ep+ 窓に根を持つのは k ≥ 11 のみ — K2743 (FAMDRIFT) が [CONJECTURED] した「famD ep− 永久・famC ep+ 永久」を全偶数 s = 2k−2 ≥ 12 で手証明 + 独立機械認証により昇格。**famC ep+ デビュー k=11 の閉形式予言（中心的結果）**: 右端値 D⁺(θ_hi) = 1+cos(b/2)−sin(b/2)−2cos(5b/2)（b = π/(2s−1)）の符号が s=18（k=10）で +4.2724e-3 > 0、s=20（k=11）で −6.5825e-4 < 0 とカミソリ級（マージン 6.6e-4）で反転し、D⁺ は窓内で厳密減少（dD⁺/dθ ≤ −s+5π(s+2)/(2(2s−1)) < 0 ⟺ 2s(2s−1) > 5π(s+2)、s=12 で成立・2 次支配）するため、根の存在がちょうど k ≥ 11 に落ちる。**famD ep− の単調性（全称）**: D′(θ) = s·g(sθ)+2f(2θ)+(s+2)f((s+2)θ) ≥ s−2 > 0（g(sθ) = cosε+sinε ≥ 1・f(2θ) ≥ −1・f((s+2)θ) = g(2θ−ε) > 0、ε = |π/2−sθ| 参数化）+ 端点 D(θ_lo) ≤ 25a²/8−a/2+4a³/3 < 0（a = π/(2s+1)、25a/8+4a²/3 ≤ 0.4138 < 1/2）・D(θ_hi) = 2−2cos(π/s) > 0 → ちょうど 1 根。**famC ep− の全称負値**: dD⁻/dε = (cosε−sinε)−(2/s)f(2θ)+((s+2)/s)f(ε−2θ) ≤ −(1+2/s)(3a/2)(1−3a/4−3a²/8) < 0（全区間）+ 右端 D⁻(a/2) ≥ 3a²(1−7a/36−337a²/1152) > 0 → 根なし。**漸近（E）**: ε*·s² → π²/2（famD）・π²（famC）。機械括弧 famD ε* ∈ (π²/(2s²)(1−π/s), π²/(2s²))（s ≤ 400 区間認証）・famC ε* ∈ (π²/s², π²/s²(1+3π/s))（20 ≤ s ≤ 400）。窓内正規化位置の帰結: famD は根が窓低端へピン（normPos·s → 2π）・famC は窓左端へピン（(1−normPos)·s → 4π）— 通過型（F_j ladder・famB 等、cross 点群が窓を上昇して抜ける）と対比して永久性の機構が「根の窓端への漸近ピン」であることを確定。**EDGE-LEMMA**: 窓端 ⟺ ε ∈ {0, π/(2(2s±1))} の対応は他 family の一般判定テンプレートとして流用可能。**機械認証**: BigInt 区間演算（方向付き丸め・scale 2^160・剰余つき π = 4(atan(1/2)+atan(1/3))・sin/cos Maclaurin+Lagrange 剰余）で certify allOK: true（16,118 checks・0 failures・端点 s ≤ 1000・括弧 s ≤ 400・famC ep− は dD⁻/dε < 0 の 8 分割全区間認証 + s ≤ 100 直接 64 分割交叉確認・決定性 2 回 byte 一致）・roots 2 分法厳包含 s ≤ 120・enum float 交叉確認で K2743 寿命表と完全一致（famD ep− k=7..30 全て・famC ep+ k=11..30・他窓は空）。**実装教訓**: (1) 区間演算の相関膨張 — cosε+sinε ≥ 1 は素朴な区間加法で下端が緩む（h(0)=1 + h′ > 0 で証明）、窓内正値は直接分割（spurious ~3ε_w ~ 3π/(4sn) vs 真マージン ~3θ² ~ 3π²/(4s²) で n > s/π が必要）でなく導関数方式（マージン ~π/s vs spurious ~3ε_w、n=8 で全 s 一様）; (2) 検証器 fmtIv の小数部は 2^160 スケール剰余をそのまま表示すると真値の 2^160/10^48 ≈ 1.4615 倍に見える（pass/fail の raw BigInt 比較には無影響）— 小数部は floor(r·10^48/SCALE)。famB の通過型（ep− 寿命 k=10..13 で消滅）の全称証明は次課題"
kind: theorem
status: proved
aliases: []
topics:
- cond-migration
- conditional-forms
- below-roots
- famdc-permanence
relations:
- type: extends
  target: K2743
  note: FAMDRIFT 寿命表の famD ep−（k=7..30）・famC ep+（k=11..30）行を全称化し、「永久型の候補」を確定。デビュー k=11 の機構を閉形式で説明
- type: extends
  target: K2719
  note: COND-MIGRATION の通過型 vs 永久型の判定を famD/famC について完結。永久性の機構は「根の窓端への漸近ピン」（normPos·s → 2π / (1−normPos)·s → 4π）
- type: depends_on
  target: K2701
  note: 形式宇宙と命名規約（famD = {+f_{2k−2}+1}・famC = {+g_{2k−2}+1}・box_q0 の窓値）
artifacts:
- path: research/experiments/famdc-permanent-2035z-20261220/PROOF.md
  role: proof
  note: 手証明（全偶数 s ≥ 12）。単調性はすべて厳密不等式、famC ep+ デビューの s=18/20 カミソリの明示定数つき上界/下界、漸近括弧
- path: research/experiments/famdc-permanent-2035z-20261220/permd.js
  role: verification-script
  note: BigInt 区間演算の独立機械認証（certify/roots/enum/all）。certify allOK: true 16,118 checks・決定性 2 回 byte 一致
- path: research/experiments/famdc-permanent-2035z-20261220/outputs/permd-certify.json
  role: verification-output
  note: 端点 s ≤ 1000・括弧 s ≤ 400・単調性原料 s ≤ 100・famC ep− 導関数 8 分割 + 直接 64 分割交叉確認
- path: research/experiments/famdc-permanent-2035z-20261220/outputs/permd-roots.json
  role: verification-output
  note: 2 分法厳密包含（s = 12..120、ε* を 2^-160 スケールで封止）
- path: research/experiments/famdc-permanent-2035z-20261220/outputs/permd-enum.json
  role: verification-output
  note: float 交叉確認。K2743 寿命表と完全一致 + 漸近 limits（s=398 で np·s = 6.2584 → 2π 等）
---

## 概要

K2743 FAMDRIFT は famD ep−（k=7..30 全出現）と famC ep+（k=11..30 全出現）を
「k=30 までに窓を抜けない・永久型の候補」と観測した。本項はこれを全称定理として
確定する（手証明: 全偶数 s = 2k−2 ≥ 12、機械認証: s ≤ 1000 の独立検証）。

## 手証明の骨子（PROOF.md 参照）

ε = |π/2 − sθ| 参数化（EDGE-LEMMA: 窓端 ⟺ ε ∈ {0, π/(2(2s±1))}）で gap 関数:

- famD ep−: D(ε) = 1+cosε−sinε−g(2θ)−g(ε−2θ) — θ で厳密増加
  （D′ ≥ s−2 > 0）、D(θ_lo) < 0 < D(θ_hi) = 2−2cos(π/s) → ちょうど 1 根。
- famD ep+: D⁺ 厳密増加（g(sθ) = cosε−sinε > 0・sin(ε+2θ) ≥ 0）、
  左端 > 0 → 根なし。
- famC ep−: dD⁻/dε ≤ −(1+2/s)(3a/2)(1−3a/4−3a²/8) < 0（a = π/(2s+1)）で
  厳密減少、右端 ≥ 3a²(1−7a/36−337a²/1152) > 0 → 根なし。
- famC ep+: dD⁺/dθ ≤ −s+5π(s+2)/(2(2s−1)) < 0（s ≥ 12）で厳密減少。
  左端 2−2cos(π/s) > 0 常時。右端 1+cos(b/2)−sin(b/2)−2cos(5b/2) は
  s ≤ 18 で ≥ −b/2+49b²/8−625b⁴/192 > 0（b ≥ π/35）、
  s ≥ 20 で ≤ −b/2+49b²/8+b³/48−1249b⁴/384+3125b⁶/4608 < 0（b ≤ π/39）。
  → 根は s ≥ 20（k ≥ 11）のみ、ちょうど 1 つ。

## 漸近

- famD: ε*·s² → π²/2（機械括弧 s ≤ 400 + s ≥ 401 は明示定数の一様評価で
  任意 δ > 0 に対し s > 4/δ で |ε*·s²/(π²/2) − 1| < δ 級）。
- famC: ε*·s² → π²（同様、s > C′/δ）。
- 帰結: famD 根は窓低端へピン（normPos·s → 2π）、famC 根は窓左端へピン
  （(1−normPos)·s → 4π）。実測 s=398: 6.2584 / 12.7688 / ε*·s² = 4.9153・10.2900。

## K2743 との整合

enum（float 交叉確認）: famD ep− k=7..30 全て・famC ep+ k=11..30・
famB/F/G/H・F_j ladder の他窓は空 — K2743 寿命表と完全一致。
F_j ladder・famB 等の「通過型」が窓を抜ける（K2719 機構）のと対比して、
famD/famC は根位置の漸近ピンにより永久に窓内に留まる。

## エピステミック状態

- (A)〜(E) は手証明（全称）+ 機械認証（有限範囲、独立手法）の二重確認。
- game-level 主張（11×11 空盤等）には言及しない。verdicts 不消費。
- check.py/build.py 未実施（repo checkout なし・慣例開示）。
- 次課題: famB 通過型（ep− 寿命 k=10..13 で消滅）の全称証明、
  F_j ladder 参入間隔（約 4〜5k）の閉形式。
