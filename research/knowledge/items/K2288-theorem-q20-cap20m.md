---
id: K2288
title: "s0放物線モーメント曲線 cap 20m 到達可能状態集合の全称閉形式 Theorem Q20（全 m ≥ 111 で207アフィンパターン S20(m) と一致・臨界値法で証明・閾値111はtight・境界は127アフィン族+区間+ワンオフ20状態で完全分解・値スペクトル159形式 μ₂..μ₁₆₀）"
kind: proposition
status: proved
date: 2026-12-13
topics: [s0-parabola-moment-curve, mu-spectrum, multi-exchange, value-model, exchange-graph]
aliases: [theorem-q20, cap-20m-reachable-set, s20-patterns, boundary-families-127, mu-table-cap20m]
relations:
  - type: extends
    target: K2287
    note: "K2287 §7 の最上位 open 課題「cap 20m 到達可能状態集合の閉形式特徴づけ（Theorem Q の cap 20m 版）」を閉鎖。VO5 の値レベル完全被覆（computed・m∈[33,100]）を状態レベルの全称定理（m ≥ 111）へ昇格。Ω族・全既知族を S20 パターンとして包含し、attribution で値レベル被覆を再確認（m=100: model 76 / F 62 / JK 12 / LMN 3 / Omega 6 / 未帰属 0）"
  - type: extends
    target: K2284
    note: "Theorem Q/Q′ の臨界値法（crossing→記号閉包→記号チェーン→具体BFS交差）を cap 20m に適用。S41（41状態）/S54（54状態）の状態集合が cap 20m 到達可能集合の部分集合であることを m∈{60,100} で交叉確認（cap単調性の状態レベル検証）"
  - type: depends_on
    target: K2282
    note: "単位交換規則（ブロック底 x→x−1・頂 y→y+1・和保存・正増分）は Lemma C と同一。ステップ増分 2(y−x)+2 が A-自由であることを使用"
  - type: depends_on
    target: K2281
    note: "census プロトコル（inc ≤ cap の累積増分・負/零増分状態も保持）と W=candidate(2m,m) の設定を継承。実装はブロック表現で高速化し、要素表現の公開 census と m∈{58,100} で FULL 状態集合が完全一致（X1）"
  - type: related
    target: K2283
    note: "μ表の既知安定帯（μ₈..μ₁₄=8m−24..8m+2・K2278、μ₄₉..μ₅₃=14m−8..14m+8・K2287 VO7）と本項の μ₂..μ₁₆₀ 閉形式が整合"
  - type: related
    target: K2285
    note: "L′(2)=18m+2（μ₁₁₂）・R(1)=20m−6（μ₁₅₈）等の既知族値が S20 の159形式に全て含まれる"
  - type: related
    target: K2286
    note: "V族=Ω族の m=100 残余4値（R/S/T/U = 18m−4/20m−12/20m−8/20m−4）は μ₁₁₀/μ₁₅₅/μ₁₅₇/μ₁₅₉ として S20 に包含"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-theorem-q20-2035z-20261213
    role: experiment-kit
    note: "抽出・定理・境界・検証の4スクリプト + verbatim依存8本（sha256=1915z/1950zキットpinと一致）+ ログ8本（全2回実行byte-identical）+ q20-patterns.json（207パターン）+ q20-boundary.json（127境界族）+ README + MANIFEST-sha256"
  - path: research/experiments/parabola-ddim-moment-curve-s0-theorem-q20-2035z-20261213/scripts/q20_theorem.py
    role: verifier
    note: "crossing計算（56形式・508交点・M_forms=26）→記号閉包（3,723辺=1,854 stay/1,079 exit/790 invalid・0 fail）→tight閾値走査（111でPASS・110でFAIL）→記号チェーン207/207→具体BFS==S20（m∈{111,112,113,10⁴}）→μ表"
---

# Theorem Q20: cap 20m 到達可能状態集合の全称閉形式

## 1. 対象と主張

d = 2m、W = [0..m−1] ∪ [m+1..4m]（相対座標・4m石・単一ホール m）。
単位交換は「ブロック底 x → x−1・ブロック頂 y → y+1」（和保存）。
状態は累積増分 inc = norm(X) − norm(W) ≤ cap = 20m の間 BFS で保持
（census 準拠: 負/零増分状態も保持。ステップ増分は 2(y−x)+2 で A-自由）。

**主張（proved・全称）: 全 m ≥ 111（tight）で、到達可能状態集合は
S20(m) と厳密に一致する。** S20(m) = 207個のアフィンパターン
（ブロック端点の (α,β) 形式 + inc 形式 (c,d)）のうち評価が妥当かつ
inc ≤ 20m のもの。159個の相異なる値形式、全て c ≤ 20（c=20 は d ≤ 0）。

閾値 111 は tight: m = 110 では境界族 B119（inc = 22m−220）が
22·110−220 = 2200 = cap ちょうどで到達可能なため閉包が失敗する。

## 2. 証明機構（臨界値法・K2284 の機械の拡張）

1. **抽出**: m₀ = 5000 と m₀+1 のロックステップBFS。正準親木パス
   （W までの交換 (i,j) 列）による全状態の全単射 φ で対応づけ、
   ブロック端点・inc をアフィン形式にフィット。**スキーマ評価が
   m₀+2 の到達可能集合を完全再現**（X3）。m₀ = 200 での再抽出が
   同一の207スキーマ+inc形式を与え（V1・抽出点独立性）、実装は
   公開 census と m∈{58,100} で FULL 状態集合完全一致（X1・
   233/208状態・値集合も一致）。
2. **交点**: 56形式（±シフト込み）・508交点・M_forms = 26。
   m ≥ 26 で全形式比較の真偽は定数。
3. **記号閉包** @m_big=26: 全 3,723 辺が invalid（790）/ stay（1,854・
   結果スキーマ=別パターンのスキーマ）/ exit（1,079・結果 inc 形式の
   c_r > 20、または c_r=20 かつ d_r > 0）に分類、失敗 0。
   exit の根界は最大 111。
4. **tight化**: 具体閉包（c_r > 20 の exit 条件は m について単調）
   の下向き走査で 111 まで PASS・110 で FAIL。m_big=111 で
   形式閉包を再検証。
5. **チェーン**: 207パターンの正準親チェーンを m_big=111 で
   ステップごとに記号検証（207/207）。
6. **具体**: BFS == S20(m) が m ∈ {111, 112, 113, 10⁴} で全一致。

m ≥ 111 での健全性: stay/invalid/validity は m ≥ 26 で定数、
exit は単調で m ≥ 111 で成立、全パターンの出現閾値は最大 6
（m ≥ 111 で全出現）→ 到達可能 ⊆ S20（閉包）かつ S20 ⊆ 到達可能
（チェーン）で一致。

## 3. 境界在庫（computed・有限完全・機械検証済み）

m ∈ [33, 111) では到達可能集合は S20(m) ∪ 境界状態。隣接ペア
(m, m+1) の正準照合で境界族をフィットし、**全 m で完全分解を検証**:

- **127個のアフィン境界族**（q20-boundary.json）: inc 形式は
  c ∈ {22,...,36}（全偶数）・d < 0、妥当性+inc ≤ cap のアフィン条件
  から**明示存在区間 [m_lo, m_hi]**。最長寿命は B119 (22m−220,
  区間[23,110])・B089 (22m−198, [22,99])・B097 (22m−180, [21,90])。
- **ワンオフ残差 20状態**（単一 m のみに出現）: m=33 に14・m=34 に2・
  m=35 に1・m=36 に2・m=38 に1。全ブロック構造と inc を明示リスト。
- 検証: 全 m ∈ [33,111) で観測 extras == 区間内の族評価の合併、
  phantom は 0、残差は上記20状態のみ（残り73 m は完全一致）。
  extras 総数 2022（族被覆 2002 + ワンオフ 20）。
- 公開 VO5 census との整合: nstates(m=34)=334 = 207+127、
  nstates(m=100)=208 = 207+1（B119）。

## 4. 値系帰結（m ≥ 111 で proved）

到達可能値スペクトルは159個のアフィン形式そのもの（μ₂..μ₁₆₀）。
μ順序は m ≥ 96 で安定（binding pair 18m+12 vs 20m−180・交点 m=96）。
既知安定帯と整合: μ₈..μ₁₄ = 8m−24..8m+2（K2278）・
μ₄₉..μ₅₃ = 14m−8..14m+8（K2287 VO7）・μ₁₁₀ = 18m−4 (R)・
μ₁₁₂ = 18m+2 (L′(2))・μ₁₅₅..μ₁₆₀ = 20m−12, 20m−10, 20m−8, 20m−6,
20m−4, 20m（S, J₁(5,1), T, Q(2), U, H(6;1)）。
帰属（m=100・V3）: model/pool 76・G/G2/H (F) 62・J/K 12・L/M/N 3・
Omega 6・未帰属 0 → 状態レベル定理が K2287 VO5 の値レベル被覆を
包含。

## 5. エピステミック状態と限界

- **Theorem Q20（m ≥ 111・状態集合 == S20(m)）: proved**（全称。
  アフィン抽出+M_forms=26 超の形式定数性+記号閉包+記号チェーン+
  具体交差）。抽出は m₀=5000 と m₀=200 の2点で独立に同一。
- **境界在庫 [33, 111): computed**（有限完全列挙+127族の閉形式+
  20ワンオフの明示+全 m 機械検証）。
- **値系帰結（159形式・μ表）: m ≥ 111 で proved**。
- m ∈ [13, 32] の cap 20m 域は本項では扱わず（VO5b で m=22 に
  unexplained 422 が既知・K2287 と同じく open）。S20 パターンの
  m < 33 での妥当性・到達可能性は本項の主張範囲外。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費・n11レーン不接触・
  generated領域不接触。check.py/build.py 未実行（repo checkout なし・
  fast-lane慣例・開示）。パソコン到達不可（scheduled task実行）。
