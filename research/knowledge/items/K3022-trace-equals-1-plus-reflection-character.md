---
id: K3022
title: "**trace t = 1 + 反射表現キャラクタ (W(E6))**: 直交関係 Σ_C |C|·t(C) = 51840 = |W|, Σ_C |C|·t(C)² = 103680 = 2|W| → <t,1>=1, <t,t>=2 → **χ := t−1 は既約 6 次キャラクタ** (<χ,χ>=1, χ(1)=6)。反射類 **C16 (size 36, t=5) で χ=4** = 6 次元反射表現の反射の trace (固有値 1⁵,−1) → χ は反射表現 (sign twist は −4 でない)。よって **t = 1 + χ_refl**、#X(F_q)=q²+1+q·t の t は「自明+反射」表現の trace。"
kind: verification
status: verified
topics: [geometry, verification]
aliases:
- "trace t = 1 + reflection character: sum |C| t = |W|, sum |C| t^2 = 2|W|"
- "chi = t-1 is the irreducible 6-dimensional reflection character of W(E6); chi(reflection)=4 on class C16"
- "character orthogonality check for the trace values of the 25 W(E6) classes"
relations:
- type: extends
  target: K3003
  note: "trace t は W(E6) のクラス関数 (gcd 型不変量); その正体が 1+反射表現キャラクタ"
- type: extends
  target: K3016
  note: "trace 分布表の背景: t = 1 + χ_refl (直交関係で検証)"
- type: related
  target: K2950
  note: "class size |C| (合計 51840) と trace 値を使用: Σ|C|t=|W|, Σ|C|t²=2|W|"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/trace_character_check.py
  role: solver
  note: "field_spectrum の size と trace から Σ|C|t, Σ|C|t², χ=t−1 のノルム, 反射類 C16 の値を計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/trace_character_check.json
  role: data
  note: "sum_absC_t 51840, sum_absC_t2 103680, inner_t_1 1, inner_t_t 2, inner_chi_1 0, inner_chi_chi 1, chi_degree 6, reflection_class C16, chi_on_reflection 4, checks 9 all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/trace_character_check.log
  role: log
  note: "実行ログ: sums, inner products, chi degree/reflection, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "TRACECHAR/* 2 ゲート"
---

## 設定

`field_spectrum.json` の 25 W(E6) クラスは size |C| と trace t(C) を持つ (合計 |C|=51840)。
t は Frobenius クラス C の trace で #X(F_q) = q²+1+q·t。

## 結果 (trace_character_check.py)

- Σ_C |C|·t(C) = **51840** = |W(E6)| → <t,1> = 1。
- Σ_C |C|·t(C)² = **103680** = 2|W| → <t,t> = 2。
- よって χ := t − 1 について <χ,1> = 0、<χ,χ> = 2 − 2·1 + 1 = 1。
- χ(1) = t(C1) − 1 = 7 − 1 = **6** → **χ は既約 6 次キャラクタ**。
- W(E6) の 6 次元既約キャラクタは反射表現とその sign twist の 2 つ。
  **反射類 C16 (size 36, order 2) で t=5 → χ=4**; 6 次元反射表現の反射の trace は
  固有値 1⁵,−1 より 4 (sign twist なら −4)。→ **χ = 反射表現キャラクタ**。
- したがって **t = 1 + χ_refl**。Lefschetz の #X=q²+1+q·t と整合。
- checks 9 個 all True。

## 検証

- ゲート `TRACECHAR/*` 2 個、テスト TraceCharacterTests 2 個。
- lead 計算 (subagent なし)。

## 限界

- 直交関係の検証であって、t の幾何学的定義 (点カウント) の証明ではない。
- 「反射類 = size 36 の C16」は size/order からの同定 (クラス表と同じデータ)。


## 追記 (round 76, K3023): t_prefix = trace(g^k) と χ_k のノルム・FS indicator

- t_prefix = [t(g),t(g²),t(g³),t(g⁴)] は class(g^k) の trace と全 25 類で一致 (k=2,3,4)。
- χ_k(g)=χ(g^k) のノルム: 1,3,4,8 (k=1..4); ⟨χ₁,χ₂⟩=0; FS indicator ν(χ)=1 (実表現)。


## 追記 (round 78, K3025): 27 直線置換キャラクタ π = 1 + χ₆ + χ₂₀

- π = 固定直線数 (cycle_type_27 の 1-サイクル数); ⟨π,π⟩=3, ⟨π,1⟩=1 →
  π = 1 + χ₆ + χ₂₀, χ₂₀ = π − t は degree 20 の既約 (norm 1)。
