---
id: K2213
title: "3×m・q=6 供給 S(x) の Smooth/Roundoff 厳密分解 — ①紙補題（無条件）: Smooth_half(x) = (c*/2)x + O(x·e^{−c√log x})（K2051 Ikehara 入力 + Abel 部分和・主項は K2051 の I 積分と完全一致）②還元定理: 等分布予想 S_half(x)/x → c* ⟺ Roundoff_half(x) = o(x)（予想の残内容が根剰余類の丸め跡 δ_d の d 和の相殺に完全局所化）③有限測定 10⁴〜10⁷: smooth/x gap は −3.45e-4 → −4.02e-7 と単調減衰し 10⁷ で S/x gap の 1/113・S(10⁷) = 4,959,014 を厳密出版 ④Roundoff 窓 std は quasi-random 予測 √Var_model の 0.23〜0.34（スケール非依存・γ_fit = 0.53 vs モデル 0.5005）⑤主発見: d 内はほぼモデル通り（E[Σδ_d²] = 0.68〜0.72·Var_model）なのに Var(Σδ_d) ≈ 0.06〜0.10·Var_model → d 間共分散 ≈ −0.6·Var_model の強い負相関が揺れを 1/4 に抑制 ⑥根小数部 {z₀/2d} は 175万根で χ²(15) = 0.52（一様乱数の期待偏差の 1/5.5・q=6 版特異級数の局所データ）⑦hist[U] ギャップ相関は h ≡ 0 (mod 6) で 1.7 倍高（K2049 c_h の q=6 対応・測定のみ）⑧m=10⁵ 累積で丸め +260,237 が smooth 不足 −683,795 の 38% を打ち消し（N₆/m² が S/x より早く見える収束の見かけの理由）"
kind: proposition
status: verified-experiment
date: 2026-12-12
experiment: research/experiments/three-row-q6-smooth-roundoff-1705z-20261212/
topics: [rectangles, asymptotics, number-theory, verification, algorithms, maximal-safe, variants]
aliases: [q6 smooth roundoff decomposition, roundoff negative cross-d correlation, root fraction equidistribution, 供給揺れの定量モデル]
relations:
- type: extends
  target: K2209
  note: "K2209 が宣言した未構築課題「振動の定量モデル」を実行。S(x) を Smooth + Roundoff に恒等分解し、窓 std の説明を √Var_model（quasi-random・γ = 1/2 の定量的機構）で与えた。K2209 の S 側 γ = 0.524 は本項の γ_fit = 0.53（Roundoff 支配）と整合。"
- type: extends
  target: K2208
  note: "K2208 の供給表 S(x)（10⁶）と N₆ ピンを検証基盤として再利用し、10⁷ に延長（S(10⁷) = 4,959,014 を厳密出版）。"
- type: depends_on
  target: K2051
  note: "補題1の入力は K2051 の Ikehara–Wiener（G(s) = 2^s(f₂(s)−1)P(s)・残数 5/(2π)・ζ(s)L(s,χ₄)H(s) 構造）。主項定数の積分は K2051 の I 積分と被積分関数が完全一致（t = d/x 代換）。R(D) チェックポイントは K2051 R1 の出版比率を再現し 2.2×10⁶ まで延長。"
- type: related
  target: K2212
  note: "q5 側で発見された成分間打ち消し（corr(6·gap_N₆, gap_clip) ∈ [−0.96,−0.59]）と本項の d 間負相関は別対象（前者は N₅ の2誤差成分間、後者は q6 供給の丸め跡の d 和内部）だが、いずれも「成分の和の揺れが成分個別の揺れより小さい」現象。機構の比較は次課題。"
- type: related
  target: K2049
  note: "q=5 特異級数 c_h = κ(v₂(h))·σ₋₁^odd(h) に対する q=6 側の対応物として hist[U] ギャップ相関 c'_h を測定（h ≤ 16）。h ≡ 0 (mod 6) で 1.7 倍高い構造は q5 とは異なる算術を示唆。閉形式は未解決。"
- type: related
  target: K2052
  note: "N₅/m² の κ* 予想と並ぶ q6 側の等分布プログラム（S_half/x → c*/2）の残内容が、本項の還元定理により Roundoff = o(x) に局所化された。"
artifacts:
- path: research/experiments/three-row-q6-smooth-roundoff-1705z-20261212/README.md
  role: proof
  note: 補題1の証明詳細（Abel 部分和・鞍点評価）・還元定理・定量モデル・主結果表・検証スタック・解釈上の注意
- path: research/experiments/three-row-q6-smooth-roundoff-1705z-20261212/scripts/q6_smooth_roundoff.js
  role: code
  note: K2209 出版版の数論機械を不改変移植した分解・窓解析・per-d 診断・累積・ギャップ相関の全機械
- path: research/experiments/three-row-q6-smooth-roundoff-1705z-20261212/output/q6_sr_1e6.json
  role: data
  note: X=10⁶（窓 k=4..6・per-d x=10⁵,10⁶・累積 m=10⁴,10⁵・ギャップ相関 h≤16）
- path: research/experiments/three-row-q6-smooth-roundoff-1705z-20261212/output/q6_sr_1e7.json
  role: data
  note: X=10⁷ 主データ（窓 k=4..7・per-d x=10⁵,10⁶,10⁷・窓内 sumsq 平均・smooth 点表 8 点）
scope: >-
  補題1（Smooth の漸近）と還元定理は無条件の紙証明（K2051 の Ikehara 入力に基づく。
  本キットの機械検証は数値的健全性の確認であって証明の代替ではない）。定量則
  （obs/pred ≈ 0.25〜0.34・d 間負相関 ≈ −0.6·Var_model・滑らかなトレンド
  （符号反転 3〜4%）・h ≡ 0 mod 6 の高さ・根小数部 χ² = 0.52）は X ≤ 10⁷・
  窓 k ≤ 7・m ≤ 10⁵ の有限測定に基づく経験的主張で、漸近律としての証明は含まない。
  d 間負相関の機構は未証明（候補: 窓境界の類点通過イベントと根の乗法構造）。
  11×11 空盤の game-theoretic 値は UNKNOWN のまま。verdicts 不消費。
  check.py/build.py 未実行（repo checkout なし・慣例開示）。
---

## 何をやったか

K2209 が「振動の定量モデルは未構築」と宣言した課題（K2208 次課題2）に対し、
S(x) を二つの性質の異なる成分に**恒等的に**分解した:

- **Smooth_half(x)** = Σ_d ρ(2d)·(A(d,x)−L(d))/(2d): 各剰余類の期待個数
  μ = ℓ/(2d) の和。解析的数論の対象（K2051 の Ikehara 入力で主項が確定）。
- **Roundoff_half(x)** = S_half − Smooth_half: 各剰余類の丸め誤差
  N − μ の和。根の算術構造の対象。

この分解は統計仮定を含まず、有限和の恒等変形である（機械上も
2 独立経路で一致を検証: per-d 根列挙の Σδ_d が S 表経由の値と
x = 10⁵, 10⁶, 10⁷ で float 丸めレベル一致）。

## 紙の結果（無条件）

**補題1**: Smooth_half(x) = (c*/2)·x + O(x·e^{−c√log x})。
K2051 の Ikehara–Wiener 入力（G(s) = 2^s(f₂(s)−1)P(s)、残数 5/(2π)、
ζ(s)L(s,χ₄)H(s) 構造）から R(D) = āD + O(D·e^{−c₁√log D}) を得て、
g_x(d) = (A−L)/(2d) について Abel 部分和で移す。主項の積分は
t = d/x 代換で K2051 の I 積分と被積分関数が完全一致し ā·I = c*/2。
誤差項は |∂g/∂d| ≤ C√x·d^{−3/2} と鞍点評価で O(x·e^{−c√log x})。

**還元定理**: 補題1より S_half(x)/x → c*/2 ⟺ Roundoff_half(x) = o(x)。
自明上界 |Roundoff| ≤ 2R(D(x)) ≈ 0.33x なので、等分布予想に残された
内容は「丸め跡の相殺が線形未満」という一点に局所化される。

## 有限測定の主結果（10⁴〜10⁷）

1. **Smooth は高速収束**: smooth/x gap は −3.45e-4 (10⁴) → −5.02e-6 (10⁶) →
   −4.02e-7 (10⁷)。10⁷ で S/x gap (−4.55e-5) の 1/113。窓内では
   smoothdev の std が 0.05〜0.45 で、S/x の窓内揺れは統計的に全量
   Roundoff 由来。S(10⁷) = 4,959,014（厳密値・新規出版）。
2. **Roundoff の定量則**: 窓 std / √Var_model = 0.228 (10⁴)・0.344 (10⁵)・
   0.247 (10⁶)・0.317 (10⁷)。γ_fit = 0.53（モデル 0.5005・K2209 の
   S 側 0.524 と整合）。quasi-random モデルは形を正しく予測し振幅は 3 倍過大。
3. **d 間負相関（主発見）**: E[Σδ_d²] = (0.68〜0.72)·Var_model（d 内は
   ほぼモデル通り）に対し Var(Σδ_d) = (0.23〜0.34)²·Var_model。
   共分散和 ≈ −0.6·Var_model。丸め跡は近い d 同士で系統的に打ち消し合う。
   機構は未証明。
4. **Roundoff は滑らかなトレンド**: 窓内符号反転 3〜4%（k=7 で 400 サンプル中
   11 回）。白色ノイズでなく相関長 ~x/20〜x/40 の徘徊曲線。
5. **根小数部の均一性**: {z₀/(2d)}（1,750,629 根）は χ²(15) = 0.52
   （一様乱数の期待偏差の ~1/5.5）。d 内丸めがモデル通りに収まる背景。
6. **hist[U] ギャップ相関**: h ≡ 0 (mod 6) で 1.7 倍高
   （h=6: 0.1016・h=12: 0.1076・独立期待 0.0615）。閉形式は未解決。
7. **累積での打ち消し**: m = 10⁵ で smoothAcc gap −683,795 に対し
   N₆ gap −163,321。累積丸め +260,237 が 38% を打ち消す。
   N₆/m² が S/x より早く収束して見える見かけの理由。

## 検証

S 出版ピン 9 点・N₆ 出版ピン 15 点（N₆(10000001) = 24,797,426,738,964 含む）・
出納恒等式・R(D) が K2051 R1 出版比率と一致（2.2×10⁶ まで延長）・
2 独立経路の Roundoff 一致（x = 10⁵, 10⁶, 10⁷）・2 実行 byte 再現
（elapsed_ms 除く・両 X）。入力側は 1710z レーンの第三者検証
XCHECK_Q6SUP（第2独立 r₂ 実装・aed107f5）で供給表 14 点が再現済み。
さらに XCHECK_Q6WIN（25c89b82・be03ae04）で S(10⁷) = 4,959,014 が
3 アルゴリズム交叉で完全再現されており、本項の S(10⁷) 出版値は
二重に独立確認済み。

## 次課題

1. d 間負相関の機構（窓境界の類点通過イベント × 根の乗法構造）。
   K2212 の q5 成分間打ち消しとの比較。
2. 10⁸ 延長: q6 は N₆(10⁸+1) ≈ 2.48×10¹⁵ < 2⁵³ で Float64 厳密
   （q5 と違い）。S・N₆ 配列廃止 + ローリング集計で hist 1 本 ~800MB。
3. h ≡ 0 (mod 6) の閉形式（K2049 特異級数の q=6 類似）。
4. Roundoff トレンドの「活性 d 帯」の特定。
