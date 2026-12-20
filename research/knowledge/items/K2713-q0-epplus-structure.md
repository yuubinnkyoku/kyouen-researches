---
id: K2713
title: "有限計算+手証明 Q0-EPPLUS-STRUCT (ep+ q0-subset の特定と ep−/ep+ ブリッジ) [COMPUTED+PROVED]: k=6..10 (s=10..18) の ep+ 窓 (box_q0 = +f_{2K}+g_{2K}) で q0-subset を全列挙 (10 in-window spot) した結果、q0count(ep+) = 2 (10/10) で 2 個は剛構造 S+ = {P+, r1q0, r1q2, rKq1, rKq3} (index {0,2,4,4K−1,4K+1}) と S− = {P−, r1q1, r1q3, rKq0, rKq2} (index {1,3,5,4K−2,4K})、S− = S+ の y 反射、index タプルは spot 間完全同一。手証明 [PROVED] (K ≥ 4): U/V 座標-原子辞書 (U(q0) = −g_{2r}, U(q1) = −f_{2r}, U(q2) = f_{2r}, U(q3) = g_{2r}, U(P±) = ∓N^k) と trig 帰着 (f_{2r} = N^k√2 sin(2rθ−π/4), g_{2r} = N^k√2 sin(2rθ+π/4), t = cot θ) により box5(S±) の branch theorem を証明: θ ∈ (0, π/(4K−4)) で g_2+g_{2K} (ep− の box_q0 と同一)、θ ∈ [π/(4K−4), π/(2K+2)] で f_{2K}+g_{2K} (ep+ の box_q0)、境界は上端 f_{2K} = g_2 (窓境界・K2685 pin 切替と同一点)・下端 g_{2K} = f_2 かつ f_{2K} = g_2 の同時交差。境界は 1e-3 で数値ピン。ブリッジ [COMPUTED]: ep− 窓 5 spot で S± は ep− q0-subset ファミリーのメンバー (box5 = g_2+g_{2K} 厳密一致) で、K=8 t=9 の全 142 個中 rung multiset {1,1,K,K} は S± のみ (= K2712 P±族 2·C(K−2,2)+1 の「+1」端点)。ep− count 4·C(K−1,3)+2 を新規 5 spot で再確認 (42/82/142/226/338)。S± は pin 切替をまたいで box 値を追従させるブリッジ subset で、ep+ 窓では唯一の 2 個になることが q0count(ep+) = 2 の説明"
kind: computation
status: computed
aliases: []
topics:
- q0-family
- k-ladder
- rank-structure
- subset-structure
- rational-spot
- window-boundary
- hand-proof
relations:
- type: depends_on
  target: K2685
  note: box_q0 pin (ep− = +g2+g_{2K}, ep+ = +f_{2K}+g_{2K}) と窓境界。R2 の上端 cot(π/(4K−4)) は pin 切替点と一致
- type: depends_on
  target: K2701
  note: 原子座標系 (f/g 原子・model_points の rung 構造)。Step 1 の座標-原子辞書の基盤
- type: extends
  target: K2712
  note: ep− 側 q0-STRUCT の ep+ 側完結版。S± は K2712 P±族の rung multiset {1,1,K,K} 端点メンバーと同定
- type: extends
  target: K2709
  note: K2709 が窓内定数とした q0count(ep+) = 2 の subset 特定と構造説明
- type: extends
  target: K2710
  note: k=10 (s=18) の q0count(ep+) = 2 も本構造で説明。rank 階段公式の cross と交差機構を共有
- type: related
  target: K2694
  note: s=8 (k=5) ep+ anchor の q0count = 2。K=5 は R2 の K ≥ 4 に含まれるが R1 の列挙は k=6..10
- type: related
  target: K2711
  note: 並走の手証明 (GEN-EPM-COND)。trig 帰着の符号条件因数分解は同型手法。ep− 窓形式族の単調性機構と接続
artifacts:
- path: research/experiments/q0struct-0830z-20261220/q0struct-epplus.js
  role: verification-script
  note: ep+ 窓 q0-subset 全数列挙 (k=6..10 × 3 spot・窓内 10 + 窓外対照 5)
- path: research/experiments/q0struct-0830z-20261220/epplus-extra.js
  role: verification-script
  note: 窓内外 14 spot で box5(S±) と f_{2K}+g_{2K} の BigInt 厳密比較
- path: research/experiments/q0struct-0830z-20261220/epplus-spans.js
  role: verification-script
  note: uspan/vspan 分離 (x 対称性による uspan = vspan を 20/20 で確認)
- path: research/experiments/q0struct-0830z-20261220/epplus-argmm.js
  role: verification-script
  note: branch ごとの U-argmax/argmin 特定 (17 spot)
- path: research/experiments/q0struct-0830z-20261220/epplus-boundary.js
  role: verification-script
  note: 恒等領域の境界探索 (41 spot・ZERO/POS 符号)
- path: research/experiments/q0struct-0830z-20261220/epplus-bridge.js
  role: verification-script
  note: ep− 窓 5 spot でのブリッジ検証 (メンバーシップ + ep− count 再確認) + 境界ピン 8 spot
- path: research/experiments/q0struct-0830z-20261220/epplus-infamily.js
  role: verification-script
  note: K=8 t=9 の全 142 個分類 (rung multiset {1,1,K,K} の一意性)
- path: research/experiments/q0struct-0830z-20261220/K2713-q0-epplus-structure.md
  role: proof-memo
  note: R2 branch theorem の手証明 (Step 1–6・座標辞書・trig 帰着・6条件の因数分解)
- path: research/experiments/q0struct-0830z-20261220/outputs/q0struct-epplus.json
  role: verification-output
  note: 15 spot の全列挙結果 (count・subsets・indices・inWindow)
- path: research/experiments/q0struct-0830z-20261220/outputs/epplus-extra.json
  role: verification-output
- path: research/experiments/q0struct-0830z-20261220/outputs/epplus-spans.json
  role: verification-output
- path: research/experiments/q0struct-0830z-20261220/outputs/epplus-argmm.json
  role: verification-output
- path: research/experiments/q0struct-0830z-20261220/outputs/epplus-boundary.json
  role: verification-output
- path: research/experiments/q0struct-0830z-20261220/outputs/epplus-bridge.json
  role: verification-output
- path: research/experiments/q0struct-0830z-20261220/outputs/epplus-infamily.json
  role: verification-output
- path: research/experiments/q0struct-0830z-20261220/outputs/determinism-epplus.txt
  role: verification-output
  note: 全 7 script 2 回実行 byte 一致
- path: research/experiments/q0struct-0830z-20261220/README.md
  role: experiment-readme
- path: research/experiments/q0struct-0830z-20261220/MANIFEST-sha256.txt
  role: manifest
- path: research/log/2026-12-20-q0struct-0830z.md
  role: session-log
---

# 有限計算+手証明 Q0-EPPLUS-STRUCT (ep+ q0-subset の特定と ep−/ep+ ブリッジ)

## 主張の範囲

- R1/R3/R4 は k = 6..10 (s = 10..18) の有限計算 [COMPUTED]
  (計 41+ spot・BigInt 完全一致・決定性 2 回 byte 比較)。
- R2 (branch theorem) は手証明 [PROVED] (K ≥ 4。model/atoms の定義は
  K2685/K2701 の既確定事実に依存)。
- q0count(ep+) = 2 の k ≥ 11 への全称主張は行わない
  (R2 の box5(S±) 部分は全称だが、S± 以外の不可能性は有限列挙のみ)。

## R1: ep+ q0-subset の特定 [COMPUTED]

S+ = {P+, r1q0, r1q2, rKq1, rKq3}、S− = {P−, r1q1, r1q3, rKq0, rKq2}。
極 1 つ + rung-1 の H 符号が極と一致するペア + rung-K の H 符号が
逆のペア。S− = S+ の y 反射。10/10 in-window spot で count = 2・
index タプル同一 (k=6..10)。

## R2: branch theorem [PROVED]

t = cot θ として、U/V 座標-原子辞書と trig 帰着
(f_{2r} = N^k√2 sin(2rθ−π/4), g_{2r} = N^k√2 sin(2rθ+π/4)) のもとで
box5(S±) は 6 つの符号条件 (U-max = g_{2K} ∧ U-min = −f_{2K}) で決まり:

- θ ∈ (0, π/(4K−4)): box5(S±) = **g_2+g_{2K}** (ep− の box_q0)
- θ ∈ [π/(4K−4), π/(2K+2)]: box5(S±) = **f_{2K}+g_{2K}** (ep+ の box_q0)
- θ_l 直上: f_2+g_2 (さらに深い branch が存在)

上端 θ_u = π/(4K−4) は f_{2K} = g_2 の交差 (K2685 の pin 切替点と
同一点)、下端 θ_l = π/(2K+2) は g_{2K} = f_2 と f_{2K} = g_2 の
同時交差。境界は 1e-3 分解能で数値ピン (K=6/8/10 上端、K=6/10 下端)。

## R4: ep−/ep+ ブリッジ [COMPUTED]

S± は ep− 窓では ep− q0-subset ファミリー (4·C(K−1,3)+2 個) の
メンバーであり、rung multiset {1,1,K,K} の唯一の 2 個
(K2712 P±族の「+1」端点)。ep− count 42/82/142/226/338 を
新規 5 spot で再確認。窓境界で pin が +g_2+g_{2K} から
+f_{2K}+g_{2K} に下がると、U-min の担い手を −g_2 から −f_{2K} に
切り替えられるのは S± だけで、他のメンバーは取り残される。
これが q0count(ep+) = 2 の構造説明。

## 限界

- S± 以外の 5-subset が ep+ 窓で box > f_{2K}+g_{2K} であることの
  全称証明は残課題 (有限列挙 [COMPUTED] のみ)。
- R1 の列挙は B 有理 spot 限定。
- 11×11 空盤は UNKNOWN (不変)。verdicts 不消費。
- check.py/build.py は repo checkout なしのため未実施 (慣例開示)。

## 根拠

- `research/experiments/q0struct-0830z-20261220/`
  (epplus 系列 7 script + K2713-q0-epplus-structure.md 証明メモ +
  outputs/*.json + README + MANIFEST)。
