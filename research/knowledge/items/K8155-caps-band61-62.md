---
id: K8155
title: caps 閾値行 j=59..60 (q*_59 = 69751751028714242903, q*_60 = 141809345066642178933) と cross(61..62) の engine 級決定 — K8089 定理 R 境界面 (jk=60) 直後の最初の 2 行・オフセット恒等式 tc(jk) = t*_{jk−2} − 2^{jk−1} が jk=61,62 で engine 級検証・ε/δ 漸近領域データ 2 点 (ε 単調減少・δ → 1/2 継続)・勝者マップ q ≤ 1.4e20 拡大
kind: proposition
status: proved
topics: [fixed-width, caps-counting, threshold-rows]
aliases: [band61-62, post-boundary-offset]
relations:
- type: extends
  target: K8151
  note: K8151 (caps-band23-60) の機械・入力表 (j=1..58, jk=4..60) をそのまま用い jk=61,62 に拡張。全行回帰・G9 交叉で入力表の整合も再確認
- type: depends_on
  target: K8089
  note: 定理 R は jk ≥ 61 のオフセット恒等式を δ∈(1/2,2/3)・ε∈(0,1/3) の漸近評価に被約。本キットは境界面直後の jk=61,62 で engine 級の直接検証を与え、ε_61, ε_62, δ_61, δ_62 の 2^−30 区間データを追加 (いずれも Theorem R の条件帯内・単調減少継続)
- type: related
  target: K8145
  note: 二分法の機械 (G2 Sturm・G3 N 単調・G4 区間マグニチュード・G5 算術) は K8145/K8151 と同一
artifacts:
- path: research/experiments/caps-band61-62-20261230/README.md
  role: proof
  note: 主結果・ゲート構成・ε/δ 区間・スコープ
- path: research/experiments/caps-band61-62-20261230/scripts/verify_band61_62.py
  role: verifier
  note: K8151 検証器の jk=61,62 拡張 (入力表に K8151 出版行を埋め込み・全行回帰 jk=5..62)
- path: research/experiments/caps-band61-62-20261230/output/band61_62_verification.json
  role: evidence
  note: ゲート報告 (ALL GATES PASS・35 秒)・ε/δ 区間・新規行
- path: research/experiments/caps-band61-62-20261230/output/band61_62_checkpoint.json
  role: evidence
  note: jk=61,62 の行ごとの記録 (t*, tc, magnitude 余裕)
- path: research/experiments/caps-band61-62-20261230/MANIFEST.sha256
  role: manifest
scope: "w=3。定理として主張: rung (j+2,1) = profile (t−j−2, t−1, t) が Φ(3) を超える ⟺ q ≥ q*_j が j=59,60 で成立 (q*_59 = 69751751028714242903, q*_60 = 141809345066642178933・t* = q*−1)。Δ_{jk} = S(jk,1) − S(2,2) が [jk, tc) で ≤ −2・t ≥ tc で ≥ 2 が jk=61,62 で成立 (tc(61) = 68598829524107395926, tc(62) = 139503502057428484980)。engine 級オフセット恒等式 cross(jk) = q*_{jk−2} − 2^{jk−1} が jk=61,62 で検証済み (engine 級確認帯は jk=5..62 に拡大)。系: w=3 below-Φ(3) 勝者マップが q ≤ 141809345066642178932 で完全決定。主張しないこと: jk ≥ 63 の外挿・定理 R の δ/ε 漸近評価の証明 (ε_61 ∈ (0.008753,0.008754), ε_62 ∈ (0.008603,0.008604), δ_61 ∈ (0.520686,0.520687), δ_62 ∈ (0.520350,0.520351) は 2^−30 データ)・root 級高精度値・w ≥ 4・d=1/d=0・11×11・ゲーム勝敗。"
evidence: "ALL GATES PASS・検証器 35 秒・単一実行: G1 150 checks (engine 恒等標本+表+積形式+Lemma C)・G1b 5 checks (全 jk シンボリック恒等)・G2-G5 per-jk (Sturm 単一根・N 根なし正・区間マグニチュード余裕 ~1.4e20 bits・算術)・G6 7 checks (オフセット jk=61,62 両側独立同定+ε/δ+全行回帰 jk=5..62)・G7 2 checks (block 59,60)・G8 5 checks (全行・単調・増加倍率>2・出版回帰)・G9 76 checks (出版行 vs K8089 root 級)。検証器: caps-band61-62-20261230"
---

# K8155: 境界後最初の engine 閾値 — j=59,60 と cross(61..62)

## 定理 (二分法証明つき・K8062/K8145/K8151 と同一の機械)

- **q*_59 = 69751751028714242903, q*_60 = 141809345066642178933**:
  rung (j+2, 1) が Φ(3) を超える ⟺ q ≥ q*_j (j = 59, 60)。
  t*_59 = 69751751028714242902, t*_60 = 141809345066642178932。
- **cross(61) = 68598829524107395927, cross(62) = 139503502057428484981**:
  Δ_{jk} ≤ −2 on [jk, tc), ≥ 2 on [tc, ∞)。
- **オフセット恒等式 tc(jk) = t\*_{jk−2} − 2^{jk−1} が jk=61,62 で
  engine 級検証** (両側を倍加+符号二分探索で独立同定)。
  K8089 定理 R 境界面の直後で恒等式が引き続き成立。
  engine 級確認帯は **jk=5..62** に拡大。
- **系**: w=3 below-Φ(3) 勝者マップの完全決定が
  **q ≤ 141809345066642178932 (~1.4e20)** に拡大 (K8151: 3.4e19)。

## 漸近領域データ (Theorem R の条件帯内・2^−30 区間)

- ε_61 ∈ (0.008753, 0.008754), ε_62 ∈ (0.008603, 0.008604):
  単調減少が継続 (ε_60 = 0.008906・K8089 出版値と接続)。
- δ_61 ∈ (0.520686, 0.520687), δ_62 ∈ (0.520350, 0.520351):
  1/2 への単調減少が継続 (δ_60 = 0.521008)。
- いずれも Theorem R の被約条件 δ∈(1/2,2/3)・ε∈(0,1/3) の帯内。

## 位置づけ

jk=61,62 は root 級・engine 級のいずれでも決定が今回が初めて
(K8089 root 級データは jk=4..60 まで)。本キットの行は
「実験 → 予想 → 全称証明」のうち有限完全検証 (各行で二分法証明つき)
であり、全 jk オフセット定理の残課題 (jk ≥ 61 の δ/ε 漸近評価) は
そのまま open (本キットは境界直後の 2 点のデータを追加したのみ)。

[キット](../../experiments/caps-band61-62-20261230/README.md)
