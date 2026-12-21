---
id: K2700
title: "定理 S10-CERTIFY (s=10 両窓の rank 公式の全称化) [PROVED]: (1) model_points(6,A,B) の 26 点の u=x−y / v=x+y 座標は 13 原子の符号付き 26 種 (各 1 回) と厳密一致 (代数的恒等式 rc[r] = B^{2K}(1+t²)^{K−r}(t−i)^{2r} による導出 + 各窓 4 spot の BigInt 機械検証) ⟹ box5 値は常に部分集合内 2 点の座標差 = support≤2・係数 {±1,±2} の原子線形形式。(2) 26 符号付き原子の 325 ペア差形式 (deg≤12) が両開窓で Sturm 根 0 (order10.js) ⟹ 座標順序の窓内不変性 (tie 不存在)。(3) 65,780 部分集合の u/v 端点は固定点 ⟹ us/vs は固定形式 (distinct ペア ep− 2,584 / ep+ 2,606)。うち 48 は同一形式、28/24 は us−vs が開窓内に根 1 の flip ペアだが、flip 両側形式・達成全 67 形式がすべて安定生産者を持ち (formsWithoutStableProducer = []、flipOtherSideStable = true)、us−vs の開窓内有理根 0 ⟹ 達成形式集合は各窓の全 spot で同一の 67 形式。(4) 67 形式の K2697/K2698 below 分類: ep− = always 26 + conditional 3 (+f10+1, +g4+f8, +g6+f8、すべて below ⟺ t > 交差) + never 37 + box (+g2+g12)、ep+ = always 22 + conditional 1 (-f2+g8) + never 43 + box (+f12+g12)。box は 42/2 部分集合で達成され flip に関与しない ⟹ q0count = 42 (ep−) / 2 (ep+) 全 spot 定数。below-somewhere 達成形式間の値相異性 (K2697/K2698)。(5) 結論: 任意の有理 spot で ep− rank(t) = 27 + #{c ∈ {+f10+1, +g4+f8, +g6+f8} : t > cross_c} ∈ {27,28,29,30} (cross は K2698 の 1e-15 bracket)、ep+ rank(t) = 23 + [t > 6.2121462143049089…] ∈ {23,24}。formscan 新規条件付き (+2f10, +21, +f10+g10, +2g10) は 67 形式に不在 ⟹ いかなる spot でも達成されない (K2699 B≤500 観測の全称化)。交叉検査: K2699 achieve B≤500 (48,843 spot) の rank 分布・below-form 集合・q0count が予測と完全一致、prescan b40 always リスト一致、決定性 3 スクリプト 2 回 byte 一致"
kind: proposition
status: proved
aliases: []
topics:
- k-ladder
- q0-family
- rank-structure
- s10-special
- rational-spot
- certify-lane
- universal-scan
- sturm-count
- rational-root-theorem
relations:
- type: extends
  target: K2697
  note: ep+ 側の below 分類 (全 364 形式・1e-15 交差・pairwise 有理一致排除) を証明の最終段で使用。K2697 の「rank (23/24) は [COMPUTED] のまま」という限界を本項が解消 (ep+ rank 公式の全称化)
- type: extends
  target: K2698
  note: ep− 側の below 分類を証明の最終段で使用。K2698 の条件付き全称の達成側前提 (below-値が support≤2 形式で書けること) を座標-原子同一性で証明。ep− rank 公式の全称化
- type: generalizes
  target: K2699
  note: K2699 の有限計算 (B≤500・48,843 spot: 達成集合不変性・rank 公式・q0count 定数・新規条件付き不達成) を全称証明に昇格。K2699 の観測は本項の独立交叉検査として機能
artifacts:
- path: research/experiments/s10-certify-0710z-20261220/order10.js
  role: verification-script
  note: 325 ペア差形式の両窓 Sturm 根計数 (順序不変性の全称判定)
- path: research/experiments/s10-certify-0710z-20261220/certify10.js
  role: verification-script
  note: 座標-原子写像検証 (各窓 4 spot)・65,780 部分集合列挙・distinct (us,vs) ペア解析・flip の安定生産者・有理 flip 点検査・達成 67 形式確定
- path: research/experiments/s10-certify-0710z-20261220/certify-rank.js
  role: verification-script
  note: 67 形式の K2697/K2698 below 分類との統合・rank 公式の出力
- path: research/experiments/s10-certify-0710z-20261220/model.js
  role: support-script
  note: model_points/box5/cipow (既存 kit と verbatim)
- path: research/experiments/s10-certify-0710z-20261220/outputs/order10.json
  role: verification-output
  note: 325 形式・両窓 根 0・allInvariant true・決定性 2 回 byte 一致
- path: research/experiments/s10-certify-0710z-20261220/outputs/certify10.json
  role: verification-output
  note: mappingOK/Stable true・flip 解析 (ep− 28 / ep+ 24 ペア、安定生産者充足・有理 flip 0)・達成 67 形式・box 42/2
- path: research/experiments/s10-certify-0710z-20261220/outputs/certify-rank.json
  role: verification-output
  note: 67 形式の below 分類・rank 公式・allOK true
- path: research/experiments/s10-certify-0710z-20261220/README.md
  role: experiment-readme
- path: research/experiments/s10-certify-0710z-20261220/MANIFEST-sha256.txt
  role: manifest
- path: research/log/2026-12-20-s10-certify-0710z.md
  role: session-log
---

# 定理 S10-CERTIFY (s=10 両窓の rank 公式の全称化) [PROVED]

## 主張

s = 10、t = cot φ、box_q0 は K2685 QG (ep−: +g2+g12、ep+: +f12+g12)。
rank(t) = (box_q0 未満の達成 distinct 値の個数) + 1 (prescan と同一の
定義・box 自身の達成を +1 で数える)。

**任意の有理 spot (互いに素な A/B、t = A/B) に対して**:

- **ep−** (t ∈ (cot(π/20), cot(π/21))):
  **rank(t) = 27 + #{c ∈ {+f10+1, +g4+f8, +g6+f8} : t > cross_c}**
  ∈ {27, 28, 29, 30}。交差 (K2698・1e-15 bracket、すべて無理点):
  +f10+1 ∈ (6486054846776653, 6486054846776654)·10⁻¹⁵、
  +g4+f8 ∈ (6548211459234561, 6548211459234562)·10⁻¹⁵、
  +g6+f8 ∈ (6571333056963856, 6571333056963857)·10⁻¹⁵。
- **ep+** (t ∈ (cot(π/19), cot(π/20))):
  **rank(t) = 23 + [t > 6.2121462143049089…] ∈ {23, 24}**
  (交差は -f2+g8 = K2696 p09、bracket (6212146214304908,
  6212146214304909)·10⁻¹⁵)。
- **q0count = 42 (ep−) / 2 (ep+) は全 spot で定数**。
- **達成形式集合は各窓で同一の 67 形式** (ep−: always-below 26 +
  conditional 3 + never-below 37 + box / ep+: 22 + 1 + 43 + box)。
- **formscan 新規条件付き (+2f10, +21, +f10+g10, +2g10) は
  達成集合に不在 ⟹ いかなる spot でも達成されない**。

## 証明の構造 (機械的全称・BigInt exact)

1. **座標-原子同一性**: rung r の点 (sx·xr, sy·Hr) の u = x−y は
   rc[r] = (A−Bi)^{K+r}(A+Bi)^{K−r} = B^{2K}(1+t²)^{K−r}(t−i)^{2r}
   より −B^{2K}(1+t²)^{K−r}(sx·Im((t+i)^{2r}) + sy·Re((t+i)^{2r}))
   ∈ {±f_{2r}, ±g_{2r}} (ゲーム整数スケール)。rung 0 は ±N^K = ±「1」。
   v = x+y も同様。よって 26 点の u-座標 (resp. v-座標) は符号付き
   原子の完全な 26 種。機械検証: 各窓 4 spot で multiset・
   point→signed-atom 写像が厳密一致・spot 間で不変。
   box5 = max(us, vs) は常に部分集合内 2 点の u (resp. v) 座標の差
   ⟹ 達成値は常に support≤2・係数 {±1,±2} の原子線形形式
   (K2697/K2698 の候補空間 364 に含まれる)。
2. **順序不変性** (order10.js): 325 個の符号付き原子ペア差形式
   P = (1+t²)^6·差 ∈ Z[t] (deg ≤ 12) を squarefree 化 + Sturm
   計数 → 両開窓 (1e-12 bracket 内側) で **325 形式すべて根 0**。
   ⟹ 座標の相対順序は窓内不変、tie は窓内のどこにも存在しない
   (有理 spot はすべて窓内)。
3. **選択構造** (certify10.js): 順序不変性より各部分集合の u/v 端点
   は固定 → us/vs は固定形式 (distinct (us,vs) ペア ep− 2,584 /
   ep+ 2,606)。48 ペアは同一形式 (曖昧性なし)。28/24 ペアは
   us−vs が開窓内に根 1 (flip) だが、(a) 達成 67 形式のすべてが
   安定生産者を持つ、(b) flip 反対側の形式もすべて安定生産者を
   持つ、(c) us−vs の開窓内有理根 0 (有理 spot は flip 点に
   乗らない) ⟹ **達成形式集合は全 spot で同一の 67 形式**。
4. **below 統合** (certify-rank.js): 67 形式を K2697/K2698 分類で
   割り当て (ep−: 26 + 3 + 37 + 1、ep+: 22 + 1 + 43 + 1)。
   below-somewhere 達成形式の値は有理 spot で相異なる
   (K2697/K2698 の pairwise 有理一致 0) ⟹ below distinct 値数 =
   below 形式数。box は 42/2 個の安定部分集合で達成され、
   どの flip ペアにも関与しない ⟹ q0count 定数。
5. **結論**: rank(t) = |{達成 always-below}| + |{達成 conditional:
   t が below 側}| + 1。ep− では +2g10 型の新規条件付き
   (+2f10, +21, +f10+g10) が達成集合外なので rank は 3 交差のみで
   決まり、ep+ では +2g10 が達成集合外なので -f2+g8 のみ。

## 交叉検査・決定性

- K2699 (achieve B≤500、48,843 spot、独立実装): rank 分布
  (ep− 13121/4730/1764/4811、ep+ 16681/7736)、below-form 集合、
  q0count (42/2) が本定理の予測と完全一致。
- prescan b40 (311 spot) の always 26/22 リスト = 達成
  always-below と完全一致。
- 決定性: order10.js・certify10.js・certify-rank.js 2 回実行
  byte 一致 (timestamp 除く)。

## 限界

- 機械証明であり、実装バグの留保は通常の機械証明と同様。
  formscan (56,784 exact 突合)・achieve (48,843 spot)・独立
  rank 予測一致・決定性で多重確認。
- rank の定義は「box_q0 未満の達成 distinct 値 + 1」
  (全 C(26,5) 部分集合に対する)。その他のゲーム論的量
  (Grundy 等) は別課題。11×11 空盤は UNKNOWN (不変)。
  verdicts 不消費。
- check.py/build.py は repo checkout なしのため未実施 (慣例開示)。

## 根拠

- `research/experiments/s10-certify-0710z-20261220/`
  (order10.js + certify10.js + certify-rank.js + model.js +
  outputs/*.json + README + MANIFEST)。
- 入力: K2697/K2698 kit の formscan 出力 (below 分類)。
