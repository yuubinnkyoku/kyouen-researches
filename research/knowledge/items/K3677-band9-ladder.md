---
id: K3677
title: "定理 B9 — 域内バンド z = R−9 の R 普遍閉形式 (TL ラダーの第 9 段、タイプ再帰の固定点検証) + 分離補題 W1–W3 (241,919 プロファイル完全列挙、値 4 の構造的排除)"
kind: theorem
status: proved
topics: [grundy, residual-games]
aliases: [Theorem B9, band-9 law, in-domain band 9, H(R,X,R-9), sibling separation W1-W3, pi9 profile, typed recurrence, value-4 exclusion, (3,1,1) anomaly]
relations:
- type: builds-on
  target: K3673
  note: 外部入力は B8 (K3673) と B7 (K3671)。band-9 の A 子 = band 8 (B8 タイプ t8)、B 子 = band 7 (B7 タイプ t7)、C 子 = band 9 @ R−1 (同一 X、1⊕、z≥1 のみ)。B8 で確立した「タイプのタイプ」構造の再帰的固定点の最初の検証例
- type: builds-on
  target: K3671
  note: B 子 (X∖1) の値は B7 タイプ t7 で決まる (band 7 @ R−1)
- type: builds-on
  target: K3669
  note: t8 の内部条件で使用 (B8 経由)
- type: extends
  target: K3660
  note: TL ラダー (band 1 → 2/3/4 → 5 → 6 → 7 → 8 → 9) の第 9 段
artifacts:
- path: research/experiments/band9-ladder-1615z-20261228/PROOF-B9.md
  role: proof
  note: typed 漸化式 (分離補題不要の帰納、B8+B7 のみに条件付き) + 40 クラス解析 + W1–W3 (241,919 π9 プロファイル完全列挙) + cap-stretch + 縁 R ≤ 8 + 値 4 の構造的排除 + (3,1,1) 異常の厳密な切り分け
- path: research/experiments/band9-ladder-1615z-20261228/law_b9.py
  role: code
  note: 定理の実装 (b8type/klass/law_b9/census)。law_b6 (pin 00a7a461)・law_b7 (pin 320d12ed)・law_b8 (pin dcca1b59) を import
- path: research/experiments/band9-ladder-1615z-20261228/verify_b9.py
  role: verifier
  note: V0 (b8type 転写 vs 出版済み law_b8、bad=0) + V1 (値 = (クラス,R) の関数、11,508 セル s≤18 衝突 0) + V2 (漸化式シミュレーション vs engine、不一致 0) + V3 (14 実現クラスの閉形式表、すべて空 transient)
- path: research/experiments/band9-ladder-1615z-20261228/check_w123.py
  role: verifier
  note: W1–W3 の π9 完全列挙 (241,919 実現プロファイル、W1/W2/W3 違反 0、W3 残り b7t=2 は代表元 2 件のみ) + cap-stretch (3,400 サンプル 0 不一致)
- path: research/experiments/band9-ladder-1615z-20261228/classes_b9.py
  role: verifier
  note: 全 40 クラスの漸化式解 vs 3 条項法則 (25 一致・15 不一致、不一致解は定数 2 と [2,4] サイクルを含む)
- path: research/experiments/band9-ladder-1615z-20261228/tamper_b9.py
  role: verifier
  note: 8 変異すべて検出 (naive c0「b7t≠2」は 204 bad、クラス解析の予測と一致)
- path: research/experiments/band9-ladder-1615z-20261228/explore_b9.py
  role: code
  note: 偵察スクリプト (特徴十分性の初回検査)。初回実行の出力異常は log に記録
- path: research/experiments/band9-ladder-1615z-20261228/engine.py
  role: code
  note: pin 952fcdae (band6/band7/band8 ラダーキットと同一 blob)
- path: research/experiments/band9-ladder-1615z-20261228/output/census_s20.txt
  role: output
  note: census s ≤ 20: 46,014 セル bad=0
- path: research/experiments/band9-ladder-1615z-20261228/output/w123_enum.txt
  role: output
- path: research/experiments/band9-ladder-1615z-20261228/output/stretch.txt
  role: output
- path: research/experiments/band9-ladder-1615z-20261228/output/classes40.txt
  role: output
- path: research/experiments/band9-ladder-1615z-20261228/output/tamper.txt
  role: output
- path: research/experiments/band9-ladder-1615z-20261228/output/verify_v0v1v2.txt
  role: output
- path: research/experiments/band9-ladder-1615z-20261228/MANIFEST-sha256
  role: manifest
  note: 17 エントリ
date: 2026-12-28
---

## 定理 B9 (域内バンド 9, z = R−9 の R 普遍閉形式)

すべての空でない組成 X、1 ≤ R ≤ s(X) に対し:

- **R = 1, 2, 3, 4 → 1, 0, 1, 0** (X 非依存)
- **R = 5 → 1** (X 非依存)
- **R = 6 → all-ones のみ 1、それ以外 0** (B8 の R=5 と異なり X 依存)
- **R = 7**: H = mex({B8@R'=6(Y_x)} ∪ {B7@R'=6(X∖1)})
- **R = 8**: H = mex({B8@R'=7(Y_x)} ∪ {B7@R'=7(X∖1)})
- **R ≥ 9**: 値 ∈ {0, 1, 2(R mod 2)}。T8 = {t8(Y_x)} (A 子の B8
  タイプ集合)、b7t = t7(X∖1) (B 子の B7 タイプ、r1=0 なら −1):
  - **c0 (→0)** ⟺ [1 ∈ T8] ∧ [2 ∉ T8]
  - **c1 (→1)** ⟺ [1 ∉ T8] ∧ [b7t ≠ 1]
  - **c2 (→2(R mod 2))** ⟺ それ以外

**系**: 値は π9(X) = (min(r1,6), min(c2,7), min(c3,5), min(c4,5),
min(c5,4), min(c6,3), min(c7,2), ε8) のみで決まる (241,919 プロファイル)。
**系 2**: 値 ∈ {0,1,2}。不一致クラスが実現すれば値 4 が開くが
(ラダー初)、W1–W3 + (3,1,1) 異常がすべて排除する。

### 証明の構造 (PROOF-B9.md)

1. **§1 typed 漸化式 (手、分離補題不要)**: C 子は z ≥ 1 のみで
   1 ⊕ v9(R−1, X) (同一 X)。よって v9(9) = mex(S(0)) (基底、C なし)、
   v9(R) = mex(S((R−1)%2) ∪ {1⊕v9(R−1)}) (R ≥ 10) が R に関する
   帰納で従う。値が (クラス, R) の関数であることはこの時点で証明
   済み (V1: 11,508 セル衝突 0、V2: シミュレーション不一致 0)。
2. **§2 40 クラス解析**: 漸化式解はすべて空 transient の純サイクル。
   25 クラスが 3 条項と一致、15 クラスが不一致 (定数 2、[2,4])。
3. **§3 W1–W3 (π9 完全列挙)**: W1 (T8 の 0/1 混在不可)・W2
   (0∈T8 ⟹ b7t≠1)・W3 (1∈T8 ⟹ b7t≠0) は違反 0。b7t=2 の残り
   ケースは代表元 (5,3,1) (無害) と (3,1,1) (クラス {1}×2 の唯一
   成员、s=5 < 9 で typed 領域外) のみ。π9 充分性は cap-stretch
   3,400 サンプル 0 不一致 (各 cap = π8 cap + 1、decrement 1 回分を吸収)。
4. **§4–5 3 条項 + 縁**: 15 不一致クラスのうち 8 は W1、2 は W2、
   3 は W3、2 は自明に非実現 (s ≥ 1) で排除、残る ({1}×2) は
   (3,1,1) のみで typed 領域外。よって 3 条項が全 typed セルで成立。
   縁 R ≤ 8 は z < 1 で C 子なし、B8/B7 の縁式・typed 式の mex から
   直接 (R ≤ s より子は常に既検証域内)。

### 構造的な発見

- **タイプ再帰の固定点検証**: B8 で「タイプのタイプ」になった構造が
  B9 でも同型のまま (T7 → T8、b6 → b7t)。分離補題の個数は 3 のまま
  (F1–F5 → S1–S4 → U1–U3 → W1–W3)、ただし W3 は U3 を強化
  (b7t=2 も排除、例外 (3,1,1) は typed 領域外の単一点)。
- **値 4 の境界**: 不一致クラスの漸化式解は定数 2 または [2,4]
  サイクル。W1–W3 が値域 {0,1,2} を守る機構であることが明確化。
- **縁の多様化**: R=6 が all-ones 依存 (B8 の R=5 は X 非依存)。
- **π9 空間は 241,919** (band-8 ログの「161,280」は誤記)。
- **異常記録**: explore_b9.py 初回実行の出力が再実行と不一致
  (原因未特定、環境リセット疑い)。V0/V2 交差検査が誤法則
  (naive c0「b7t≠2」、204 bad) の混入を防止。長時間セッションでは
  探索出力の再実行確認と engine 突き合わせを必須とする運用教訓。

### 検証

census s ≤ 20: 46,014 セル bad=0。V0/V1/V2 ALL PASS。
W-enum 241,919 プロファイル違反 0。cap-stretch 3,400 サンプル
0 不一致。TAMPER 8/8 検出。

### 限界・エピステミック状態

- 全称主張の根拠: typed 漸化式 (手帰納) + W1–W3 (π9 完全列挙) +
  π9 充分性 (cap-stretch はサンプル検証、一般証明なし — B8 の
  cap-stretch と同地位) + 縁 mex 解析 (手)。census・TAMPER は
  転写エラーの安全網。
- 11×11 には関与しない。verdicts 不消費・全 row adoption-pending
  scratch・WIN/LOSS 判定は chain-owner 専権・check.py/build.py 未実行
  (PC 到達不可・scheduled task)。

### 次の課題

- band-10 (z = R−10): 同型漸化式 (T9 = b9type、b8t) の検証。
  W3 類似例外の増減、値域 {0,1,2} 保持、分離補題個数の推移。
- SIG cap sharpness: c2 cap 7 (k=9) で +1/段のデータ点が 4 つ。
  ⌊k/2⌋+1 則の一般証明。
- 分離補題の一般理論: W1–W3 が U1–U3 の構造的帰結か (1 段引き
  証明の可能性)。0/1 混在が各レベルで死ぬ理由の一般化。
- π9 充分性の一般証明 (cap 算術の形式的化)。
