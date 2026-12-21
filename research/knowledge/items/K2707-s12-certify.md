---
id: K2707
title: "定理 S12-CERTIFY (s=12 両窓の rank 公式の全称化) [PROVED]: (1) 30 符号付き原子の C(30,2)=435 ペア差形式 ((1+t²)^7 倍・deg≤14) が両開窓 (ep−: (cot(π/24), cot(π/25))、ep+: (cot(π/23), cot(π/24))) で Sturm 根 0 (端点根 46 はすべて t0=cot(π/24) ちょうど、m24=t⁴−8t³+2t²+8t+1 で厳密分類、ambiguous 0) ⟹ 座標順序の窓内不変性 (order12.js)。(2) C(30,5)=142,506 部分集合の BigInt 完全列挙: distinct (us,vs) ペア 4,466 (ep−) / 4,494 (ep+)、us/vs は固定形式、flip (us−vs 開窓内根 1) は 74/64 ペア・有理 flip 点 0、達成全 93 形式が flip 両側で安定生産者を持ち (formsWithoutStableProducer=[])、box (+g2+g14 / +f14+g14) は flip 不関与 ⟹ 達成形式集合は各窓の全有理 spot で同一の 93 形式・q0count = 82 (ep−) / 2 (ep+) は窓内定数 (certify12.js・K2701 座標-原子同一性の k=7 機械検証込み)。(3) 達成 93 形式の below 分類の全称化 (Sturm・開窓内根計数・有理根定理): ep− = always 40 + conditional 2 (+f12+1, +g4+f10、ともに below ⟺ t > cross・高 t 側) + never 50 + box、ep+ = always 37 + conditional 0 + never 55 + box。条件付き交差 (無理点) の 1e-15 bracket: cross(+f12+1) ∈ (7742758718021088, 7742758718021090)·10⁻¹⁵、cross(+g4+f10) ∈ (7889503902910658, 7889503902910662)·10⁻¹⁵。below-somewhere 達成形式 + box 間の開窓内有理一致 0 (hAmbiguous 0) ⟹ 有理 spot での below 値はすべて相異なる。(4) 結論: 任意の既約有理 spot で ep− rank(t) = 41 + [t>cross(+f12+1)] + [t>cross(+g4+f10)] ∈ {41,42,43} (t 単調)、ep+ rank(t) = 38 (定数)。交叉検査: prescan (K2702) 16 spot/窓を含む 48 spot (B≤20 の 16 + 新規 21≤B≤60 の 8、各窓) の直接全列挙が rank 予測・q0count・達成 93 形式集合・below 形式集合と完全一致 (ep− rank 分布 41×12/42×10/43×2、t>cross は BigInt で非曖昧)、K2703 formscan (480 形式宇宙) との集合レベル交叉検査 (always40 ⊆ 424・cond2 ⊆ 5・達成 never 50 = 宇宙 never 50 (集合一致)・1e-15 bracket ⊆ 1e-12 bracket) allOK、決定性 2 回 byte 一致。K2703 の新規条件付き 3 本 (+2f12, +f12+g12, +21) は 93 形式に不在 ⟹ いかなる spot でも達成されず rank は 44..46 を取らない (全称)。実装バグ 1 件を発見・修正 (parseForm の '1' 原子トークン喪失、修正前に全数再実行・stage 1 は無影響)"
kind: proposition
status: proved
aliases: []
topics:
- k-ladder
- q0-family
- rank-structure
- s12-special
- rational-spot
- certify-lane
- universal-scan
- sturm-count
- rational-root-theorem
relations:
- type: extends
  target: K2700
  note: S10-CERTIFY の s=12 (k=7) 版。手法 (order 不変性→flip 安定生産者→below 分類→rank 公式→achieve 交叉検査) は同一。s=10 ep− 条件付き 3 本 (+f10+1, +g4+f8, +g6+f8) → s=12 は 2 本 (+f12+1, +g4+f10)、s=10 ep+ 条件付き 1 本 (-f2+g8) → s=12 は 0 本 (rank 定数)
- type: depends_on
  target: K2701
  note: 一般 k 座標-原子同一性により box5 値が support≤2 原子線形形式で書けること・480 形式宇宙の有限完備性を使用。certify12.js が写像を各窓 4 spot で機械検証
- type: depends_on
  target: K2685
  note: 定理 QG (全偶数 s [PROVED]) により box_q0 = +g2+g14 (ep−) / +f14+g14 (ep+) を pin
- type: depends_on
  target: K2702
  note: S12-PRESCAN の観測 (達成 93 形式・q0count 82/2・rank 41/42/43・38) を入力とし、その全称化を達成。stage 3 で prescan 16 spot/窓を再現
- type: related
  target: K2703
  note: S12-EP−-FORMSCAN (480 形式宇宙の符号構造・並走セッション) との集合レベル交叉検査 (xcheck2703.js): 達成 93 = always40 + cond2 + never50 + box が宇宙分類 (424/5/50/1) と集合一致、条件付き bracket を 1e-12 → 1e-15 に精密化。K2703 の「rank の全称化には達成可能性の一般論が必要 (certify は別課題)」を本項が解消
- type: related
  target: K2694
  note: s=8 ep+ rank 12 一定・s=12 ep+ rank 38 一定。k-ladder で ep+ rank 定数は s=8, 12 (s=10 だけ 23/24 条件付き)
- type: related
  target: K2705
  note: S12-EP+-FORMSCAN (並走セッション・480 形式宇宙の ep+ 符号構造) との整合: 宇宙 always 420 ⊇ 本項の達成 always 37、宇宙条件付き +2g12 (cross ∈ (7.361541009022, 7.361541009025)、低 t 側 below) は達成 93 形式に不在 ⟹ ep+ rank 38 定数は達成側・宇宙側の両方から確定。K2705 の「rank の全称化は certify 別課題」を本項が解消。別ホストでの再実行による K2705 数値再現は s12-epplus-formscan-xcheck kit 参照
artifacts:
- path: research/experiments/s12-certify-0730z-20261220/order12.js
  role: verification-script
  note: 435 ペア差形式の両窓 Sturm 根計数・m24 端点分類 (順序不変性の全称判定)
- path: research/experiments/s12-certify-0730z-20261220/certify12.js
  role: verification-script
  note: 座標-原子写像検証・142,506 部分集合列挙・distinct ペア解析・flip 安定生産者・有理 flip 点排除・達成 93 形式確定
- path: research/experiments/s12-certify-0730z-20261220/certify-rank12.js
  role: verification-script
  note: 93 形式の below 分類全称化・1e-15 交差 bracket・pairwise 有理一致排除・rank 公式出力 (parseForm バグ修正込み)
- path: research/experiments/s12-certify-0730z-20261220/achieve12.js
  role: verification-script
  note: 48 spot (prescan 16 + 新規 8、各窓) の直接全列挙による rank 公式・q0count・達成/below 集合の再検査
- path: research/experiments/s12-certify-0730z-20261220/xcheck2703.js
  role: verification-script
  note: K2703 formscan 出力との集合レベル交叉検査 (always/cond/never 集合一致・bracket 精密化包含)
- path: research/experiments/s12-certify-0730z-20261220/poly.js
  role: support-script
  note: BigInt 多項式・Q 上 Sturm・有理根定理・分離・端点多項式 I23/I24/I25 (s=10 kit から移植)
- path: research/experiments/s12-certify-0730z-20261220/model.js
  role: support-script
  note: model_points/cipow (K2702 kit と verbatim)
- path: research/experiments/s12-certify-0730z-20261220/outputs/outputs_order12.json
  role: verification-output
  note: 435 形式・両窓 根 0・端点 46 根すべて t0・ambiguous 0・allOK true
- path: research/experiments/s12-certify-0730z-20261220/outputs/outputs_certify12_stage1.json
  role: verification-output
  note: mappingOK/Stable true・142,506 列挙・distinct 4,466/4,494・flip 74/64 (安定生産者充足・有理 flip 0)・達成 93 形式・box 82/2
- path: research/experiments/s12-certify-0730z-20261220/outputs/outputs_certify_rank12.json
  role: verification-output
  note: ep− 40/2/50+box・ep+ 37/0/55+box・1e-15 bracket・pairwise 一致 0・rank 公式・allOK true
- path: research/experiments/s12-certify-0730z-20261220/outputs/outputs_achieve12.json
  role: verification-output
  note: 48 spot 全 ok・rank 41×12/42×10/43×2 (ep−)・38×24 (ep+)・q0count 82/2・crossing 決定非曖昧・allOK true
- path: research/experiments/s12-certify-0730z-20261220/outputs/outputs_xcheck2703.json
  role: verification-output
  note: K2703 との集合一致 10 チェック allOK (bracket 包含 2 本込み)
- path: research/experiments/s12-certify-0730z-20261220/README.md
  role: experiment-readme
- path: research/experiments/s12-certify-0730z-20261220/MANIFEST-sha256.txt
  role: manifest
- path: research/log/2026-12-20-s12-certify-0730z.md
  role: session-log
---

# 定理 S12-CERTIFY (s=12 両窓の rank 公式の全称化) [PROVED]

## 主張

s = 12 (k = 7)、盤面 model_points(7,A,B) の 30 点、box5 = 5 点部分集合の
包囲 box の game 整数値。窓は K2685/K2702 と同じ規約:

- ep−: t = A/B ∈ (cot(π/24), cot(π/25))、box_q0 = +g2+g14
- ep+: t ∈ (cot(π/23), cot(π/24))、box_q0 = +f14+g14

このとき**任意の既約有理 spot** (A/B ∈ 窓、gcd(A,B)=1) で:

1. **ep−: rank(t) = 41 + [t > cross(+f12+1)] + [t > cross(+g4+f10)] ∈ {41,42,43}**
   (rank = box_q0 未満の達成値の個数 + 1、t について単調非減少)
2. **ep+: rank(t) = 38 (窓内定数)**
3. **q0count = 82 (ep−) / 2 (ep+) (窓内定数)** (box_q0 を達成する部分集合数)
4. 達成値の形式集合は各窓で同一の 93 形式 (K2701 宇宙で universeMiss 0)。

交差点 (いずれも無理点・高 t 側で below):

- cross(+f12+1) ∈ (7.742758718021088, 7.742758718021090)
- cross(+g4+f10) ∈ (7.8889503902910658, 7.8889503902910662)

## 証明の構造 (K2700 S10-CERTIFY と同一の鎖)

1. **順序不変性** (order12.js): 435 ペア差形式 ((1+t²)^7 倍・deg≤14)
   が両開窓で Sturm 根 0。端点根 46 はすべて左端 t0 = cot(π/24)
   ちょうど (m24 | P で厳密分類、ambiguous 0)。
   ⟹ 30 点の u/v 座標順序は窓内不変 (tie 不存在)。
2. **選択構造** (certify12.js): 142,506 部分集合の us/vs は固定形式
   (端点ペアは順序不変性により固定)。distinct (us,vs) ペア
   4,466 (ep−) / 4,494 (ep+)、差形式 3,512/3,532。flip (us−vs が
   開窓内に根 1) は 74/64 ペアだが、達成全 93 形式が flip 両側で
   安定生産者を持ち (formsWithoutStableProducer = [])、us−vs の
   開窓内有理根は 0。box 形式は flip 不関与 (flipBoxSide = 0)。
   ⟹ 達成形式集合は全有理 spot で同一、box の達成部分集合数
   (q0count) は窓内定数。
3. **below 分類** (certify-rank12.js): 93 形式の h = form − box_q0
   ((1+t²)^7 倍) の開窓 Sturm 根計数 + 有理根定理:
   ep− = always 40 + conditional 2 + never 50 + box、
   ep+ = always 37 + conditional 0 + never 55 + box (hAmbiguous 0)。
   条件付きは有理根なし (無理交差)、方向は高 t 側 below。
   below-somewhere 形式 + box の全ペアが開窓内有理一致 0
   ⟹ 有理 spot での below 値は相異なる。
4. **結論**: rank(t) = |{達成 below 形式}| + 1 = (always 個数) +
   #{条件付き: t > cross} + 1 が上記の公式になる。

## 交叉検査

- **achieve12.js**: prescan と同一の pickSpots (B≤20・16 spot/窓) +
  新規 8 spot/窓 (21≤B≤60) の 48 spot で C(30,5) を直接全列挙し、
  rank 予測 (BigInt による t>cross 非曖昧決定)・q0count・達成 93
  形式集合・below 形式集合がすべて完全一致 (failed spot 0)。
  ep− rank 分布 41×12 / 42×10 / 43×2 (t 単調)、ep+ 38×24。
- **K2703 formscan との集合一致** (xcheck2703.js): 達成 93 形式の
  分類が 480 形式宇宙の分類 (always 424 / cond 5 / never 50 / box)
  と集合レベルで一致 (A93∩always424 = myAlways40、A93∩cond5 =
  myCond2、my never 50 = universe never 50)。1e-15 bracket は
  K2703 の 1e-12 bracket に包含。K2703 の新規条件付き 3 本
  (+2f12, +f12+g12, +21) は 93 形式に不在 ⟹ どの spot でも
  達成されず、rank は 44..46 を取らない (K2703 帰結の
  「達成可能性」の前提を本項が解消)。
- **決定性**: 全 5 スクリプト 2 回実行で byte 一致
  (timestamp/elapsedMs 除く)。

## 実装バグ (発見・修正)

`certify-rank12.js` の parseForm: '1' 原子トークン (例: '+f12+1' の
'+1') が貪欲な係数マッチ /^([0-9]*)(.*)$/ に飲み込まれ (m[1]='1',
m[2]='')、N^7 原子が黙って落とされ、'1' を含む形式の below 分類と
pairwise check が汚染されていた。/^([0-9]+)(.+)$/ (係数は後続の
原子名があるときのみ消費) に修正し、全数再実行。修正前の誤分類
(ep−: 48/1/43、ep+: 45/0/47) は破棄。stage 1 は cvector を直接
構築するため無影響 (formName は出力専用)。

## k-ladder 系統 (s=8 → 10 → 12)

- ep− rank: 27-30 (s=10・条件付き 3 本) → 41-43 (s=12・条件付き 2 本)。
  条件付きの指数平行: +f10+1 → +f12+1、+g4+f8 → +g4+f10
  (K2703 の宇宙条件付き +2f10→+2f12、+f10+g10→+f12+g12、+21→+21 と同じ +2 シフト)。
- ep+ rank: 12 一定 (s=8・K2694) → 23/24 (s=10・条件付き 1 本) →
  38 一定 (s=12・条件付き 0)。ep+ rank 定数は s=8, 12。
- q0count: 42/2 (s=10) → 82/2 (s=12) (ep+ は一貫して 2)。

## 限界

- 実装バグの通常の留保付き (決定性・交叉検査・独立 kit との集合一致で軽減)。
- 11×11 空盤は UNKNOWN (不変)。verdicts 不消費。
- ep+ の 480 形式宇宙 formscan は並走セッションが K2705 (S12-EP+-FORMSCAN)
  として出版済み (always 420 / never 58 / conditional +2g12 / box)。
  本項の ep+ 分類 (達成 93 形式) と集合整合 (always 37 ⊆ 420・条件付き不在)。
- 採番履歴: 0730z セッションで仮採番 K2705 として出版したが、並走セッションの
  S12-EP+-FORMSCAN が同番号で先に main 反映済み (07:44:07Z vs 本項 07:54:23Z、
  本項の push 前チェックは code search index の遅延で見逃し) だったため、
  AGENTS.md 統合規約 (先存番号を維持) により K2707 に再採番した。
- check.py/build.py は repo checkout なしのため未実施 (慣例開示)。
