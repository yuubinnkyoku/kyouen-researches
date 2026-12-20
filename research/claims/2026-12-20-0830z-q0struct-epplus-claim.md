# 2026-12-20 0830z claim (task 5): ep+ q0-subset 特定と ep−/ep+ ブリッジ (q0struct epplus) (fast lane s11)

## Status: CLOSED

本 claim は計算完了後にアトミックに出版 (claim→結果→閉鎖を単一コミット)。
K番号は K2713 (push 直前に list_commits + 検索で空き確認)。

## Scope

K2694/K2709/K2710 で 6 点の窓内定数となっていた q0count(ep+) = 2 の
構造説明。ep+ 窓 (box_q0 = +f_{2K}+g_{2K}) で q0-subset を全列挙して
2 個を特定し、U/V 座標-原子辞書と trig 帰着で box5(S±) の branch を
手証明し、境界を数値ピンし、ep− 窓でのメンバーシップ (ブリッジ) を
検証する。

## Outcome

完了 (2026-12-20 0830z task 5)。K2713 として出版。

1. **R1 [COMPUTED]**: ep+ q0-subset は剛な 2 個:
   S+ = {P+, r1q0, r1q2, rKq1, rKq3} (index {0,2,4,4K−1,4K+1})、
   S− = {P−, r1q1, r1q3, rKq0, rKq2} (index {1,3,5,4K−2,4K})。
   10/10 in-window spot (k=6..10 × 2) で count = 2・index タプル同一。
2. **R2 [PROVED]** (手証明・K ≥ 4): 座標-原子辞書
   (U(q0) = −g_{2r}, U(q1) = −f_{2r}, U(q2) = f_{2r}, U(q3) = g_{2r},
   U(P±) = ∓N^k) と trig 帰着 (f_{2r} = N^k√2 sin(2rθ−π/4),
   g_{2r} = N^k√2 sin(2rθ+π/4), t = cot θ) で 6 条件を積和公式で
   因数分解し、box5(S±) = g_2+g_{2K} (θ ∈ (0, π/(4K−4))・ep− 側全域) /
   f_{2K}+g_{2K} (θ ∈ [π/(4K−4), π/(2K+2)]・ep+ の box_q0) /
   f_2+g_2 (θ_l 直上) を決定。S± の x 対称性から uspan = vspan も証明。
3. **R3 [COMPUTED]**: 境界ピン 1e-3 で上端 = cot(π/(4K−4))
   (K=6: (6.313,6.314)・K=8: (8.875,8.876)・K=10: (11.430,11.431))、
   下端 = cot(π/(2K+2)) (K=6: (4.381,4.382)・K=10: (6.951,6.961))。
   手証明の境界予測と一致。
4. **R4 [COMPUTED] ブリッジ**: ep− 窓 5 spot (K=6..10) で
   box5(S±) = g_2+g_{2K} (ep− の box_q0) が厳密成立し、S± は
   ep− q0-subset ファミリーのメンバー (5/5)。ep− count
   42/82/142/226/338 を新規 5 spot で再確認。K=8 t=9 の全 142 個中、
   rung multiset {1,1,K,K} は S± のみ (= K2712 P±族の「+1」端点)。
5. **解釈**: 窓境界 cot(π/(4K−4)) = f_{2K} = g_2 の交差は K2685 の
   box_q0 pin 切替と同一点。S± は pin 切替をまたいで box 値を
   追従させるブリッジ subset: ep− 窓では 4·C(K−1,3)+2 個の一員、
   ep+ 窓では唯一の 2 個 (q0count(ep+) = 2 の説明)。

[COMPUTED] (R1/R3/R4・k=6..10 有限 spot) + [PROVED] (R2・K ≥ 4)。
q0count(ep+) = 2 の k ≥ 11 全称主張は行わない。
11×11 空盤 UNKNOWN (不変)。verdicts 不消費。

## Notes

- K2712 (自セッション task 4) の直接の続き。ep− 側と ep+ 側の
  q0-subset 構造が S± を介して接続された。
- 並走: 後続セッションは本項を見たら epplus を skip し、
  余裕があれば (a) q0-STRUCT (i) の手証明 (trig 帰着の同型手法)、
  (b) ep+ 側唯一性の全称証明、(c) s=20 prescan
  (予測: q0count(ep−) = 482・q0count(ep+) = 2・達成値 237・
  S± index {0,2,4,43,45}/{1,3,5,42,44}) を推奨。
