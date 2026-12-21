---
id: K2284
title: "Theorem Q / Q′: d=2m 到達可能状態集合の閉形式全称特徴づけ（cap 14m−70 で S41・m≥22、cap 14m−14 で S54・m≥50。μ₂..μ₃₅ は m≥45、μ₂..μ₄₈ は m≥50 で全称確定。K2281 閾値 erratum 33→45、K2283 予想 m≥50 を証明）"
kind: proposition
status: proved
date: 2026-12-13
topics: [s0-parabola-moment-curve, mu-spectrum, exchange-graph, reachable-set, universal-proof]
aliases: [theorem-q, theorem-q-prime, critical-value-method, reachable-states-closed-form]
relations:
  - type: proves
    target: K2283
    note: "§4 の merged μ-index μ₃₆..μ₄⁸ 予想（m ≥ 50・4点検証）を全称証明。追加13状態が μ₃₆..μ₄₈ の tag（G/G2/H 9状態 + pool値 D(i,m−7) i=1..4）と完全一致し、予想閾値 m ≥ 50 がそのまま正しい"
  - type: proves
    target: K2281
    note: "§4 の μ₁₅..μ₃₅ 閉形式と窓順序を m ≥ 45 で全称証明。ただし「m ≥ 33 で安定」は erratum: 正しくは m ≥ 45（binding pair (12m+6, 14m−84)、交点 m=45。m ∈ [38,44] では順序逆転、m ∈ [33,37] では 12m+6 > cap 14m−70 で窓外）"
  - type: generalizes
    target: K2278
    note: "census C2 の「cap 以下に他値なし」主張を 7 標本の有限完全列挙から全称定理へ昇格（cap 14m−70 では m ≥ 22、cap 14m−14 では m ≥ 50）"
  - type: depends_on
    target: K2282
    note: "到達可能性（S ⊆ reachable）の記号チェーン検証は Lemma C と同一の単位交換規則に基づく"
  - type: depends_on
    target: K2281
    note: "pool・模型値・G/G2/H 族の witness 定義と census 手順を土台に使用"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-theorem-q-1915z-20261213
    role: experiment-kit
    note: "記号閉包エンジン・統合verifier・sporadic境界検証のスクリプト7本とログ4本・MANIFEST-sha256"
  - path: research/experiments/parabola-ddim-moment-curve-s0-theorem-q-1915z-20261213/scripts/theorem_q_verify.py
    role: verifier
    note: "V1..V7: 妥当性・アフィンスキーマ・crossing上限・closure分類・chain・具体BFS一致・μ順序。Q・Q′ とも ALL PASS・2回実行 byte-identical"
  - path: research/experiments/parabola-ddim-moment-curve-s0-theorem-q-1915z-20261213/scripts/sporadic_boundary.py
    role: verifier
    note: "cap 14m−14 の m ∈ [33,49] における sporadic 追加状態が閉形式予測（D(i,m−8) ⟺ m ≤ 8i−7、G(1,2,5) ⟺ m ≤ 35）と全点一致"
---

# Theorem Q / Q′: 到達可能状態集合の閉形式全称特徴づけ

## 1. 対象と主張

d = 2m レジスタ（k = m）、W = candidate(2m, m) = [A, H−1] ∪ [H+1, B]
（A = −2m, H = −m, B = 2m、単一ホール H）。単位交換は
「ブロック底 x → x−1、ブロック頂 y → y+1」（和保存・ノルム増加）。
cap を陽に c·m + d と定義し、inc ≤ cap の到達可能状態集合を BFS で考える。

- **Theorem Q（proved）**: すべての整数 m ≥ 22 に対し、cap = 14m−70 の
  到達可能状態集合は 41 パターンの閉形式集合 S41(m) と一致する。
- **Theorem Q′（proved）**: すべての m ≥ 50 に対し、cap = 14m−14 の
  到達可能状態集合は 54 パターン S54(m) = S41 ∪ 13追加 と一致する。

S41(m) の構成（すべての点は m のアフィン形式、退化する m では除外）:

- **W**（初期状態、inc = 0）
- **Type I・23状態** I(a,c)（s = a+c ∈ [1,6], a ∈ [0, s−1] および
  s = 7, a ∈ {5,6}）: remove {A+a, H−s}, add {A−c, H},
  inc = 2s(m−a)。s=7, a ≤ 4 は inc ≥ 14m−56 > cap 14m−70 で除外。
  （D(i, m−s) 記法では i = a。I(6,1) = 14m−84 が最小）
- **Type II・8状態**: G(p,q,x) witness 7個
  (2,1,1), (1,3,1), (1,2,2), (1,2,3), (1,3,2), (2,3,1), (1,4,1)
  （値 8m−12, 10m−16, 10m−24, 12m−40, 12m−30, 12m−24, 12m−20）
  および G2(1,2;1,2) = 12m−36
- **Type III・9状態**: H(p;x₁) 5個 (1;1)=10m, (2;0)=10m+4, (1;2)=12m−6,
  (2;1)=12m, (3;0)=12m+6、右側プール 4個 RP1=6m, RP2=8m+2,
  RP3=12m−4, RP4=12m（remove/add は右端とホール近傍の小交換）

S54 の追加13状態: D(i, m−7) i=1..4（inc 14m−14, 14m−28, 14m−42,
14m−56 = pool値 μ₄₈, μ₄₅, μ₄₁, μ₃₇）と G(1,2,4)=14m−60,
G2(1,2;1,3)=14m−54, G(1,3,3)=14m−48, G2(1,3;1,2)=14m−44,
G(2,3,2)=14m−40, G(1,4,2)=14m−36, G(2,4,1)=14m−30, G(1,5,1)=14m−24,
H(1;3)=14m−16。**これは K2283 §4 の μ₃₆..μ₄₈ tag 一覧と完全一致**。

## 2. 証明方法（臨界値法・全称）

1. 41/54 パターンの状態・ブロック端点・各単位交換の結果はすべて
   m のアフィン形式（V2: 5 probe m で具体ブロックと一致）。
2. 現れる全アフィン形式（39形式）の全ペア交点を計算（235 crossing、
   最大交点 17）。m ≥ M_forms では形式間の全比較の真偽が定数化。
3. 記号ブロック代数で、各パターン状態からの全単位交換エッジを
   - **invalid**（重複・和非保存・ブロック端点外）、
   - **stay**（結果が別パターンのスキーマと一致）、
   - **exit**（inc − cap が正のリード係数の多項式で、根の陽的上界付き）
   に分類。Q: 536エッジ = stay 220 / exit 189 / invalid 127、
   失敗 0、max exit root bound 21。
   Q′: 762エッジ = 330/256/176、max exit root bound 49。
   **閾値の鋭敏さ**: exit エッジの根でちょうど inc == cap となる m が
   存在し得る（Q′ の m=49: D(7,m−8) の inc 16·42 = 672 = 14·49−14）ので、
   closure は m ≥ maxbound + 1 でのみ閉じる。M(Q) = 38, M(Q′) = 50。
4. S ⊆ reachable: 各パターンの BFS 親チェーンを記号検証
   （Q: 41/41, Q′: 54/54、V5）。チェーンの各ステップは Lemma C と同一の
   単位交換規則で合法・正増分。
5. reachable ⊆ S: m ∈ [22, 40]（Q）/ [50, 52]（Q′）+ 10⁴ の各 m で
   具体 BFS == S（V6、有限完全列挙）。記号閉包（3）が m ≥ M での
   reachable ⊆ S を与え、具体が [m_lo, M] の隙間を埋める。

## 3. 帰結

- **μ₂..μ₃₅ の全称確定（m ≥ 45）**: cap 14m−70 以下の真のスペクトルは
  34 値。閉形式は K2281 §4 の表と同一（μ₂ = 2m … μ₃₅ = 14m−70）。
  順序は m ≥ 45 で安定（binding pair (12m+6, 14m−84)、交点 m=45）。
  **K2281 erratum**: 「m ≥ 33 で安定」は誤り。m ∈ [38,44] では
  14m−84 < 12m+6 で μ₃₃/μ₃₄ が逆転、m ∈ [33,37] では 12m+6 が
  cap 14m−70 を超えて窓外。
- **μ₂..μ₄₈ の全称確定（m ≥ 50）**: cap 14m−14 以下は 47 値。
  μ₃₆..μ₄₈ = [14m−60, 14m−56, 14m−54, 14m−48, 14m−44, 14m−42,
  14m−40, 14m−36, 14m−30, 14m−28, 14m−24, 14m−16, 14m−14]。
  K2283 §4 の予想（tag・閾値 m ≥ 50）をそのまま証明。
- **K2278 census C2 の全称化**: 「cap 以下に pool・模型・族以外の値なし」
  が 7 標本から全称へ（14m−70 で m ≥ 22、14m−14 で m ≥ 50）。

## 4. 境界の記述（computed・有限完全列挙）

- cap 14m−70 の m ∈ [13,21]: sporadic 追加状態が存在（例: I(7,1) 型）。
  定理は m ≥ 22 を主張。
- cap 14m−14 の m ∈ [33,49]: S54 を超える sporadic は閉形式で完全予測:
  D(i, m−8) ⟺ m ≤ 8i−7（i=5: m=33 のみ、i=6: m ≤ 41、i=7: m ≤ 49）、
  G(1,2,5) = 16m−84 ⟺ m ≤ 35。在庫は 4（m=33）→ 3（34..35）→
  2（36..41）→ 1（42..49）→ 0（m ≥ 50）と単調減少（sporadic_boundary.py
  が全点一致を検証）。

## 5. 限界・エピステミック状態

- cap は本項目で陽に 14m−70 / 14m−14 と定義。K2281 census protocol cap
  （model μ₃₀）は m=40,42 等で sporadic に 14m−70 を超えるため、
  protocol cap との関係は remark（定理の cap とは別物）。
- 到達可能集合の等式は全称証明（記号閉包 + 記号チェーン + 具体BFS交差）。
  有限実験のみの部分は境界の sporadic 記述（§4、有限範囲の完全列挙）。
- 11×11 空盤は UNKNOWN のまま（check.py/build.py 未実行・fast-lane 慣例）。
- 次の課題: cap 16m（J/K 族、K2283 §3）への臨界値法の適用・
  K2283 cap 20m m=58 残余2件（18m+2, 20m−6）の族化。
