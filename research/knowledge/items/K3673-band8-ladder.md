---
id: K3673
title: "定理 B8 — 域内バンド z = R−8 の R 普遍閉形式 (TL ラダーの第 8 段、A 子・B 子とも「タイプ」参照の最初のバンド) + 分離補題 U1–U3 (25,200 プロファイル完全列挙)"
kind: theorem
status: proved
topics: [grundy, residual-games]
aliases: [Theorem B8, band-8 law, in-domain band 8, H(R,X,R-8), sibling separation U1-U3, pi8 profile cap 6, types-of-types, value-3 exclusion]
relations:
- type: builds-on
  target: K3671
  note: 外部入力は B7 (K3671) と B6 (K3669)。band-8 の A 子 = band 7 (B7 タイプ t7)、B 子 = band 6 (B6 タイプ t6)、C 子 = band 8 @ R−1 (単一 R 帰納)。A 子・B 子の双方が「タイプ」参照になった最初のバンド (タイプのタイプ)
- type: builds-on
  target: K3669
  note: B 子 (X∖1) の値は B6 タイプ t6 で決まる (band 6 @ R−1)。t6 は prof6 決定 (K3669 補題 PROF)
- type: builds-on
  target: K3663
  note: B5 クラス (t7 の内部条件で使用、B7 経由)
- type: builds-on
  target: K3662
  note: B4/B2/B3 基底 (B6/B7 経由) と SIG 補題。B8 の X プロファイル π8 = (min(r1,5), min(c2,6), min(c3,4), min(c4,4), min(c5,3), min(c6,2), ε7) は SIG の band-8 インスタンスの精密化 (プロファイル空間 25,200)
- type: extends
  target: K3660
  note: TL ラダー (band 1 → 2/3/4 → 5 → 6 → 7 → 8) の第 8 段
artifacts:
- path: research/experiments/band8-ladder-1755z-20261228/PROOF-B8.md
  role: proof
  note: 手 mex 解析・縁・cap 補題 + 分離補題 U1–U3 (25,200 π8 プロファイル完全列挙、cap 補題により商写像が全組成を被覆)。値 3 の構造的排除 (mex 3 には 0,1 ∈ opts が必要だが U1–U3 が全ケースを封じる) も U1–U3 から導出
- path: research/experiments/band8-ladder-1755z-20261228/law_b8.py
  role: code
  note: 定理の実装 (b7type/law_b8/census)。law_b6 (pin 00a7a461)・law_b7 (pin 320d12ed) を import
- path: research/experiments/band8-ladder-1755z-20261228/verify_b8.py
  role: verifier
  note: fail-closed。V1 census s ≤ 16 (12,185 bad=0) + V2 縁 R ≤ 7 (6,330 + X 非依存) + V3a 全組成 s ≤ 20 独立転写照合 (2,713 組成、c0/c1 排他) + V3b 25,200 プロファイル完全列挙 (U1–U3・EX・R7-no3 違反 0 + cap-stretch + 代表元 engine 23,275 セル) + TAMPER 12/12
- path: research/experiments/band8-ladder-1755z-20261228/check_u123.py
  role: verifier
  note: U1–U3 + EX のスタンドアロン列挙 (25,199 実現プロファイル違反 0、実現 17 行の census)
- path: research/experiments/band8-ladder-1755z-20261228/engine.py
  role: code
  note: pin 952fcdae (band234/band5/band6/band7 ラダーキットと同一 blob)
- path: research/experiments/band8-ladder-1755z-20261228/xcheck_b8.py
  role: verifier
  note: 独立実装 (dict メモ・昇順生成器・自前 B5/B4/t6/t7 転写): s ≤ 20 で 46,014 セル bad=0
- path: research/experiments/band8-ladder-1755z-20261228/xcheck_b8.js
  role: verifier
  note: js エンジン (865b2f71 系) + 独立法則ポート (排他性違反で fail): s ≤ 20 で 46,014 セル bad=0
- path: research/experiments/band8-ladder-1755z-20261228/output/verify_b8.txt
  role: output
  note: ALL PASS の実行記録 (TAMPER 12/12 含む)
- path: research/experiments/band8-ladder-1755z-20261228/output/census_b8_s24.txt
  role: output
  note: census s ≤ 24: 151,355 セル bad=0
- path: research/experiments/band8-ladder-1755z-20261228/output/xcheck_b8_py.txt
  role: output
- path: research/experiments/band8-ladder-1755z-20261228/output/xcheck_b8_js.txt
  role: output
- path: research/experiments/band8-ladder-1755z-20261228/output/check_u123.txt
  role: output
- path: research/experiments/band8-ladder-1755z-20261228/MANIFEST-sha256
  role: manifest
  note: 14 エントリ
date: 2026-12-28
---

## 定理 B8 (域内バンド 8, z = R−8 の R 普遍閉形式)

すべての空でない組成 X、1 ≤ R ≤ s(X) に対し:

- **R = 1, 2, 3, 4 → 1, 0, 1, 0** (X 非依存)
- **R = 5 → 1** (X 非依存。B7 の R=5 と異なる)
- **R = 6**: H = mex({B7@R'=5(Y_x)} ∪ {B6@R'=5(X∖1)})
- **R = 7**: H = mex({B7@R'=6(Y_x)} ∪ {B6@R'=6(X∖1)})
- **R ≥ 8**: 値 = T8(X) ∈ {0, 1, 2(R mod 2)}。T7 = {t7(Y_x)}
  (A 子の B7 タイプ集合)、b = t6(X∖1) (B 子の B6 タイプ) として:
  - **c0 (→0)** ⟺ [0 ∉ T7] ∧ [2 ∉ T7] ∧ [r1 = 0 ∨ b = 1]
  - **c1 (→1)** ⟺ [1 ∉ T7] ∧ [0 ∈ T7 ∨ (r1 ≥ 1 ∧ b = 0)] ∧
    [r1 = 0 ∨ b ≠ 1]
  - **c2 (→2(R mod 2))** ⟺ それ以外
  (c0/c1 の排他性は無条件、c2 = else。c2 の mex 解析に U1–U3 が必要)

**系**: 値は π8(X) = (min(r1,5), min(c2,6), min(c3,4), min(c4,4),
min(c5,3), min(c6,2), ε7) のみで決まる (25,200 プロファイル)。
**系 2**: 値 ∈ {0,1,2} — band 8 の基底 R=8 では q'=1 でタイプ 2 の
子が値 2 を持ち mex 3 が初めて可能性として開くが、U1–U3 が
0 と 1 の opts 共存を全ケースで排除する。

### 証明の構造 (PROOF-B8.md)

1. **§2 cap 補題 (手)**: π8 → (各 A 子の π7、B 子の prof6、A 子存在)
   が well-defined。子の π7 変動幅解析 (K3669/K3671 と同型)。
2. **§3 縁 R ≤ 7 (手 + R7-no3 列挙)**: R ≤ 4 は B7/B6 縁から直接。
   R=5 は A=B7@4=0・B=B6@4=0 で X 非依存の 1。R=6/7 は mex 式。
   R=7 の値 3 不可能性は π8 プロファイル列挙 (opts7 に 0,1,2 の
   共存違反 0)。
3. **§4.1 排他性 (無条件) + U1–U3**: c0/c1 の排他性は b=1 ∧ b≠1 の
   直接矛盾 (B7 と同じく無条件)。分離補題 U1 (t7 の 0/1 混在不可)・
   U2 (0 ∈ T7 ⟹ b≠1)・U3 (1 ∈ T7 ⟹ b≠0) は 25,200 プロファイル
   完全列挙で証明。
4. **§4.2 mex 解析 (手)**: 基底 R=8 (C なし) + 段 R ≥ 9 両パリティ。
   c2 (else) の値 2p は ¬c0 ∧ ¬c1 から U1–U3 で導出:
   R 偶は 0 ∉ opts (a0 → U1/U2 矛盾、b=0 → U3 矛盾)、R 奇は
   0,1 ∈ opts (C=1)。値 3 は (a0∨b=0) ∧ (a1∨b=1) が必要で
   U1/U2/U3 が全 4 ケースを封じる。

### 構造的な発見

- **「タイプのタイプ」の実例**: band 7 は A 子のみ B6 タイプ参照
  (B 子は B5 クラス) だったが、band 8 は A 子 = B7 タイプ・
  B 子 = B6 タイプの双方がタイプ参照。抽象度の上昇 (クラス →
  タイプ) はここで完了し、band 9 以降 (A 子 = T8 タイプ) は
  同型構造の再帰的繰り返しになる見込み。
- **条件構造の変化**: B7 の c2 は 4 条件の陽記述だったが、B8 の
  c2 は偶奇で mex 条件形が変わるため「それ以外」でしか書けない。
  代わりに c0/c1 の排他性が無条件化し、分離補題は c2 と値域
  (no-3) のみで必要になる。条件数と分離補題の役割が段ごとに
  入れ替わる。
- **c1 の第 3 条件は U2 のもとで冗長** (b=1 ∧ r1≥1 なら
  (a0∨b=0) = a0 で U2 に反する): B7 の「順序付き実装の崩壊」と
  同型の冗長性。TAMPER で no-op を確認し b=0→b=2 タンパーに置換。
- **R=5 縁が X 非依存の 1** (B7 は all-ones で 0): 縁の形も
  ラダー段で変化する。
- **F1–F5 (band 6, 手) → S1–S4 (band 7, 列挙) → U1–U3 (band 8,
  列挙)**: 分離補題の個数が 5 → 4 → 3 に減り、役割が c2/no-3 に
  集約される傾向。band 9 でさらに減るかは次の検証点。

### 検証 (verify_b8.py、ALL PASS)

V1 census s ≤ 16: 12,185 bad=0。V2 縁: 6,330 + X 非依存。
V3a: 全組成 2,713 (s ≤ 20) で独立転写 (自前 B5/B4/t6/t7・B6@5/@6・
B7@5/@6 縁式) 不一致 0 + c0/c1 排他。V3b: 25,200 プロファイル
完全列挙 (U1–U3・EX・R7-no3 違反 0、cap-stretch 2,713 組成 bad=0、
代表元 engine 照合 23,275 セル)。TAMPER 12/12 検出。
census s ≤ 24: 151,355 bad=0。

独立検証: xcheck_b8.py (独立エンジン・独立転写) と xcheck_b8.js
(js エンジン 865b2f71 系・排他性違反で fail) がそれぞれ s ≤ 20 で
46,014 セル bad=0。

### 限界・エピステミック状態

- 全称主張の根拠: §2 cap 補題 (手) + §3 縁 (手 + R7-no3 のプロファイル
  完全列挙) + §4.1 (排他性は手、U1–U3 は完全列挙) + §4.2 mex 解析
  (手)。census・xcheck は転写エラーの安全網であり、U1–U3・R7-no3
  以外の全称の根拠ではない。
- 11×11 には関与しない。verdicts 不消費・全 row adoption-pending
  scratch・WIN/LOSS 判定は chain-owner 専権・check.py/build.py 未実行
  (PC 到達不可・scheduled task)。

### 次の課題

- band-9 (z = R−9): A 子 = band 8 (T8 タイプ)、B 子 = band 7
  (t7)。「タイプのタイプ」の再帰的構造の最初の検証。U1–U3 相当の
  分離補題がさらに減るか、値域 {0,1,2p} が保たれるか。
- SIG cap の sharpness: B6 c2 cap 4 (k=6)・B7 c2 cap 5 (k=7)・
  B8 c2 cap 6 (k=8) — cap 増分 +1/段のデータ点が 3 つ揃った。
  ⌊k/2⌋+1 則の一般証明。
- 分離補題の一般理論: F5 → S4 → U3 の減少傾向の説明。
  「手証明可能性の境界」(band 6 は手、band 7/8 は列挙) の起源。
