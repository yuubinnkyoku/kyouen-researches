# s=10 rank formula certification, S10-CERTIFY (fast lane s11, 0710z, 2026-12-20)

K2697/K2698 (formscan: 全 364 形式の box_q0 符号構造) と K2699
(achieve B≤500: 達成 below-form 集合の有限検証) を受け、**s=10 両窓の
rank 公式を機械的全称証明に昇格**する。

## 証明チェーン (すべて BigInt exact)

1. **座標-原子同一性** (代数 + 機械検証): model_points(6,A,B) の 26 点は
   rung 0 の (0, ±N^K) と rung r の (±xr, ±Hr)
   (rc[r] = (A−Bi)^{K+r}(A+Bi)^{K−r} = B^{2K}(1+t²)^{K−r}(t−i)^{2r})。
   u = x−y 座標は
   - rung 0: ∓N^K = ∓「1」原子
   - rung r: (sx,sy) ∈ {±1}² に対し u = −B^{2K}(1+t²)^{K−r}
     (sx·Im((t+i)^{2r}) + sy·Re((t+i)^{2r})) = −g_{2r} / −f_{2r} /
     +f_{2r} / +g_{2r}
   すなわち **u 座標 26 個 = 13 原子の符号付き 26 種 (各 1 回)**。
   v = x+y も同様 (f/g の役割が入れ替わる)。よって box5 値
   (= max(us, vs)、us = u の範囲、vs = v の範囲) は常に
   **同一部分集合内の 2 点の u (または v) 座標の差** = 
   符号付き原子 2 個の差 = support ≤ 2・係数 {±1, ±2} の原子線形形式。
   機械検証: 各窓 4 spot (ep−: 13/2, 19/3, 32/5, 45/7、ep+:
   6/1, 25/4, 31/5, 43/7) で 26 点の u/v 座標が符号付き原子値と
   厳密一致 (multiset・point→signed-atom 写像が spot 間で不変)。
2. **順序不変性** (order10.js) [PROVED]: 26 符号付き原子の 325 個の
   非順序ペア差形式 P = (1+t²)^6·(差) ∈ Z[t] (deg ≤ 12) を
   squarefree 化 + Sturm 計数で両開窓
   (ep−: (T0HI, T2LO)、ep+: (T1HI, T0LO)、1e-12 bracket 内側) で
   根計数 → **325 形式すべてが両窓で根 0**。よって 26 u-座標
   (resp. v-座標) の相対順序は各窓内の全 spot で不変 (tie も不存在)。
3. **選択構造** (certify10.js) [PROVED]: 順序不変性より各 5 点部分集合
   (C(26,5) = 65,780) の u-端点・v-端点は固定点 → us・vs は固定形式。
   (us, vs) の distinct ペアは ep− 2,584 / ep+ 2,606。うち:
   - **48 ペアは us 形式 = vs 形式** (max に依らず同一値、曖昧性なし)。
   - **28 (ep−) / 24 (ep+) ペアは us−vs が開窓内に根 1 個**
     (max(us,vs) 選択の flip)。しかし:
     (a) flip の両側形式はすべて達成集合に含まれ、
     (b) **達成 67 形式のすべてが安定生産者 (flip しないペア) を持つ**
     (formsWithoutStableProducer = [])、
     (c) flip の反対側の形式もすべて安定生産者を持つ
     (flipOtherSideStable = true)、
     (d) **us−vs の有理根は開窓内に 0** (有理 spot がちょうど
     flip 点に乗ることはない)。
   よって **達成形式集合は各窓の全 spot で同一の 67 形式**。
4. **below 構造との統合** (certify-rank.js): 67 形式を K2697/K2698 の
   分類 (always-below / never-below / conditional + 1e-15 交差 /
   identical-to-box) で分類:
   - ep−: always 26 + conditional 3 (+f10+1, +g4+f8, +g6+f8、
     すべて below ⟺ t > 交差) + never 37 + box (+g2+g12) = 67。
   - ep+: always 22 + conditional 1 (-f2+g8、below ⟺ t > 交差) +
     never 43 + box (+f12+g12) = 67。
   below-somewhere 達成形式間の値の相異性 (K2697/K2698 の
   pairwise 有理一致 0) より below 値の distinct 数 = below 形式数。
   box は 42 (ep−) / 2 (ep+) 個の部分集合で達成され、**box は
   どの flip ペアにも関与しない** → q0count = 42 / 2 は全 spot 定数。

## 結論 (定理 S10-CERTIFY [PROVED]、機械的全称)

- **ep−** (t = cot φ ∈ (cot(π/20), cot(π/21))): 任意の有理 spot で
  **rank(t) = 27 + #{c ∈ {+f10+1, +g4+f8, +g6+f8} : t > cross_c}**
  ∈ {27, 28, 29, 30}。交差 bracket (1e-15):
  +f10+1 ∈ (6486054846776653, 6486054846776654)·10⁻¹⁵、
  +g4+f8 ∈ (6548211459234561, 6548211459234562)·10⁻¹⁵、
  +g6+f8 ∈ (6571333056963856, 6571333056963857)·10⁻¹⁵。
- **ep+** (t ∈ (cot(π/19), cot(π/20))): **rank(t) = 23 +
  [t > 6.2121462143049089…] ∈ {23, 24}**。
- **q0count = 42 (ep−) / 2 (ep+) は全 spot で定数**。
- **formscan 新規条件付き (+2f10, +21, +f10+g10, +2g10) は
  67 形式の達成集合に不在 → いかなる spot でも達成されない**
  (K2699 の B≤500 観測の全称化)。
- 達成形式集合 (67 形式) は各窓で不変 (list は outputs/certify-rank.json)。

## 交叉検査

- K2699 (achieve B≤500、48,843 spot): rank 分布
  (ep− 13121/4730/1764/4811、ep+ 16681/7736)、below-form 集合
  (26+3 / 22+1)、q0count (42/2) がすべて本定理の予測と一致。
- prescan b40 (311 spot) の always リストが達成 always-below 26/22
  と完全一致。
- 決定性: order10.js・certify10.js・certify-rank.js とも 2 回実行
  byte 一致 (timestamp 除く)。

## 限界 (正確な記載)

- 機械証明 (BigInt exact) であり、実装バグの可能性は通常の
  機械証明と同様に完全には排除されない。多段階の交叉検査
  (formscan 56,784 exact 突合・achieve 48,843 spot・独立実装による
  rank 予測一致・決定性) で多重確認。
- 座標-原子同一性は代数的導出 + 4 spot/窓の機械検証による。
  導出自体は本文の恒等式で、全 spot で成立。
- rank は「box_q0 未満の達成 distinct 値 + 1」の定義 (prescan と
  同一)。11×11 空盤は UNKNOWN (不変)。verdicts 不消費。
- check.py/build.py は repo checkout なしのため未実施 (慣例開示)。

## 出力

- `outputs/order10.json`: 325 ペア差形式の両窓 Sturm 根計数
  (すべて 0)・maxSqDeg 12。
- `outputs/certify10.json`: 写像検証・65,780 部分集合列挙・
  2,584/2,606 distinct (us,vs) ペア・flip 解析 (安定生産者・
  有理 flip 点 0)・達成 67 形式リスト・box 42/2。
- `outputs/certify-rank.json`: 67 形式の below 分類・rank 公式。
- `order10.js` / `certify10.js` / `certify-rank.js` / `model.js`:
  検証スクリプト。
- 入力: K2698 kit の outputs/formscan10m.json (ep−) と K2697 kit の
  outputs/formscan10p.json (ep+) (certify-rank.js が読む)。
