---
id: K2295
title: "s0モーメント曲線 Cap Filter Theorem U2（全 m ≥ 111・全 cap C ∈ [0, 20m] で reachable(m, C) = S20(m) ∩ {inc ≤ C}——正準チェーンの単調性で証明。Theorem Q/Q′/Q20 を一つの普遍族の値フィルタとして統一。S41 = S20∩{inc ≤ 14m−70}・S54 = S20∩{inc ≤ 14m−14} の明示的同一視（41/54ペア全対応）・任意 cap の閉形式（cap 16m の m ≥ 111 域は臨界値法なしで閉鎖）・証人版 reachable = {値 ≤ C の有効証人}（K2294と結合））"
kind: proposition
status: proved
date: 2026-12-13
topics: [s0-parabola-moment-curve, mu-spectrum, exchange-graph, reachable-set, universal-proof]
aliases: [theorem-u2, cap-filter-theorem, capfilter-unification, theorem-u1, s41-s20-identification]
relations:
  - type: extends
    target: K2284
    note: "Theorem Q（cap 14m−70 → S41・m ≥ 22）と Q′（cap 14m−14 → S54・m ≥ 50）が本定理の m ≥ 111 域の値フィルタインスタンスと確定。41/54パターンと S20 パターンの明示的全単射（例: I(a=0,c=1)↔P001・G(2,1,1)↔P037・RP1↔P003・H(1;3)↔P045・D(i=1,j=m−7)↔P085）。S41値スペクトル34形式（μ₂..μ₃₅）・S54追加13形式が published リストと完全一致。K2284 の次期課題「cap 16m への臨界値法適用」は m ≥ 111 域に限れば閉鎖（閾値の tight 化は cap ごとに open のまま）"
  - type: extends
    target: K2288
    note: "Theorem Q20 の構造帰結「reachable(20m) = S20」を全 cap へ一般化: m ≥ 111 では cap は状態族を変えず値の切り取りのみ行う。境界状態・sporadic は m < 111 の現象にとどまる（K2288 §3a-3b の computed 分解の位置づけが明確化）"
  - type: related
    target: K2294
    note: "S20 = 有効 c≤20 3列証人空間（m ≥ 21・proved）と結合すると証人版閉形式: reachable(m, C) = {値形式 ≤ C の有効3列証人}(m) が全 m ≥ 111・全 C ∈ [0, 20m] で proved"
  - type: related
    target: K2293
    note: "2150z レーンのシャドーイング（cap適合 ≠ 到達可能性・高c証人）と対照的に、状態レベルでは m ≥ 111 で「上方キャップシャドーイング」は存在しない: 低 inc の S20 状態はすべて自分自身の inc で到達可能（正準チェーン単調性）。cap は純粋な値フィルタ"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-capfilter-unification-2212z-20261213/scripts/capfilter_verify.py
    role: verifier
    note: "C0-C6+G0-G3 全チェック（THEOREM_U1 OK・THEOREM_U2 OK・2回実行 byte-identical）。G1: 1409チェーンステップの inc 形式が全 m ≥ 111 で非負（111での最小ステップ inc 186）。G3: m=111 の値スペクトル159点全てで BFS == フィルタ済 S20"
  - path: research/experiments/parabola-ddim-moment-curve-s0-capfilter-unification-2212z-20261213/output/capfilter_unification.json
    role: experiment-output
    note: "41/54ペアの完全対応表・全チェック結果"
  - path: research/experiments/parabola-ddim-moment-curve-s0-capfilter-unification-2212z-20261213/output/run1.log
    role: experiment-output
    note: "検証ログ（run1 == run2・sha256 20c4923f...）"
---

# Cap Filter Theorem（Theorem U2）と Q/Q′/Q20 の統一

## 1. 対象と主張

d = 2m レジスタ・W = candidate(2m, m)（K2284 絶対座標 [−2m..2m]・
ホール −m。q20 キットの相対座標は絶対 +2m で、アフィン形式
(α, β) → (α+2, β)）。単位交換はブロック底 x → x−1 × 頂 y → y+1
（和保存）。**inc は状態関数**（各ステップの増分 2(y−x)+2 が
ノルム差そのものなので、任意の経路の累積 inc は inc(X) に
テレスコープする）。

- **Theorem U2（proved・全 m ≥ 111・全 cap 0 ≤ C ≤ 20m）**:
  **reachable(m, C) = S20(m) ∩ {inc ≤ C}**。
- **系 U1（proved・全 m ≥ 111）**: S41(m) = S20(m) ∩ {inc ≤ 14m−70}・
  S54(m) = S20(m) ∩ {inc ≤ 14m−14}（Theorem Q/Q′ との同一視）。
- **系（任意 cap の閉形式）**: 任意の c·m+d ≤ 20m に対し
  reachable(m, c·m+d) = S20(m) ∩ {inc ≤ c·m+d}（m ≥ 111）。
  cap 16m は K2284 の次期課題だが、m ≥ 111 域は臨界値法なしで
  閉鎖（閾値の tight 化は open）。
- **系（証人版・K2294 と結合）**: reachable(m, C) =
  {値形式 ≤ C の有効3列証人}(m)（全 m ≥ 111・全 C ≤ 20m）。

## 2. 証明

**(⊆)** inc のテレスコープにより X ∈ reachable(m, C) なら
inc(X) ≤ C。また reachable(m, C) ⊆ reachable(m, 20m) = S20(m)
（cap 単調性 + Theorem Q20・m ≥ 111）。

**(⊇)** S20 の207パターンの正準親チェーン（q20 キットで
m_big = 111 においてステップごとに記号検証済み・本キットで
G0 として再実行 207/207 PASS）の各ステップ増分はアフィン形式。
**G1: 全1,409ステップ形式が m ≥ 111 で非負**（m=111 での値 ≥ 0・
傾き ≥ 0 または根 ≤ 111 の順序定数性判定・m=111 での最小
ステップ inc は 186）。よってチェーンに沿う累積 inc は
非減少で、全ての prefix は最終値 inc(X) 以下（G2: ステップ
形式の総和がパターンの inc 形式 (c, d) と厳密一致することを
206チェーン全てで検証）。ゆえに inc(X) ≤ C なる X は cap C で
到達可能。∎

**鍵の観察**: ステップ増分は負になり得る（y ≤ x−1 の移動）ので
cap は一般には閉包の単純な値フィルタではないが、**正準
チェーンは m ≥ 111 で一度も負のステップを使わない**——これが
「上方シャドーイングなし」の実体。

## 3. 機械検証（capfilter_verify.py・全 PASS・2回実行 byte-identical）

- **G0**: chains(111) 207/207（q20 キットの機械をそのまま再実行）。
- **G1**: 1,409ステップの inc 形式 (2(αy−αx), 2(βy−βx)+2) を
  記号計算し、m ≥ 111 での非否定性を厳密判定（Fraction・bad=0）。
- **G2**: テレスコープ（ステップ形式総和 == inc 形式）206/206。
- **G3**: m = 111 の値スペクトルの**159個の区別される inc 値
  全て**について BFS(111, C) == フィルタ済 S20（相互検証）。
  m = 112・150 でもスポットチェック。
- **C1**: S41/S54 ↔ フィルタ済 S20 の集合一致（m = 111, 112 の
  2連続点・41/41・54/54）。
- **C2**: パターン単位の全単射（41+54ペア・ペアごとの境界形式
  交点限界 M* ≤ 18 ≤ 111 + 2点一致 → 全 m ≥ 111 で同一。
  アフィン集合同一性論法）。対応表は
  output/capfilter_unification.json。
- **C3**: フィルタ参加集合の m ≥ 111 定数性（(c−14)m+(d+70) ≤ 0
  の entry/drop 閾値の厳密計算・全フリップ < 111・妥当性の
  順序限界 M_v ≤ 111）。
- **C4**: cap 14m−70/14m−14 での直接 BFS（m ∈ {111,112,150}）が
  フィルタ済 S20 と完全一致。
- **C5**: S41 の40移動パターンは34個の区別される inc 形式
  （K2284 §3 の μ₂..μ₃₅ と一致）・S54 追加13パターンの形式が
  published リスト（14m−60 … 14m−14）と完全一致（S54全体で47形式）。
- **C6**: m ∈ {200, 500, 1000} でも集合一致。

## 4. 帰結の意味論

- Theorem Q（m ≥ 22）・Q′（m ≥ 50）・Q20（m ≥ 111）は**一つの
  普遍状態族 S20 の値フィルタ**として統一された。m ≥ 111 では
  cap は状態族を変えない。
- m < 111 の境界・sporadic 状態（K2284 §4・K2288 §3a-3b）は
  この普遍機構の外側の現象で、cap ごとの tight 閾値
  （22・50・111）はそれぞれ独立の情報のまま。
- μスペクトル: 任意の cap ≤ 20m での値スペクトルは159形式の
  値フィルタ（K2288 §4 の m ≥ 111 帰結の全 cap 版）。

## 5. 限界・エピステミック状態

- U2 は m ≥ 111 を主張。m < 111 では per-cap の境界状態が
  生存し U2 は何も主張しない（K2284 §4 の sporadic 記述・
  K2288 §3a-3b の完全分解が担当）。
- チェーン妥当性は q20 キットの published 機械（chains・
  sym_exchange・m_big = 111）に依存（本キットで再実行）。
  単調性判定 G1 は新規で、全判定は Fraction の厳密算術。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費・n11レーン不接触・
  generated領域不接触。check.py/build.py 未実行（repo checkout なし・
  fast-lane慣例・開示）。パソコン到達不可（scheduled task実行）。
