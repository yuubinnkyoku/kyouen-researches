---
id: K2741
title: "定理 WITNESS-ABOVE (窓内 witness 値の never-below 全称化) [PROVED]: k≥3・両窓 (ep−, ep+) の任意の spot において、窓パターンの witness 値 k 個 (2M_r = 2N^k(|cos 2rθ|+|sin 2rθ|)) はすべて box_q0 より真に大きい (never-below)。ep+ 側は 2 行証明 (全 witness > 2N^k > box_q0 = 2N^k sin(2kθ))、ep− 側は box_q0 = N^k[g(w)+g(kw)] (w=2θ, g(x)=cos x+sin x) の 4 区間分解: I1 (r=1 自明)、I3 (r=k−1 バインディング: G(u) の u に関する厳密凹性 + 端点正性 G(0)=2−2cos w>0, G(w)=g(w)−1>0・k 非依存の無条件補題)、I2 (r=k−2: |x−π/4| 比較で I3 に帰着)、内点 (r∈[2,k−3]: 凸性)、I4 (r=k: Φ(w) の厳密増加性 Φ'>k√2−1>0 + 端点 ψ(x)=(9√3−11)/4>0)。系: K2736 系1 の窓パターン単原子形式は全有理 spot で達成かつ never-below、argmin は常に r=k−1、窓上端で witness→2N^k・box_q0→2N^k cos(π/(2(k−1))) (差の主項 2N^k·π²/(8(k−1)²))。K2736 未解決 (2) を解決 (K2736 本文「常に below」は方向の誤記 — corrigendum)。機械検証: witabove.js 3 モード (sweep: k=3..25 両窓 B≤20 全簡約有理 spot 1,885 spot・26,294 BigInt 検査・違反 0・最小相対マージン 0.222% (k=25 ep− 611/20, r=24); grid: k=3..60・4001 点・違反 0・最小マージン 7.10e-4; proofcheck: 全ステップ true)・singleprobe k=22 2 spot 全 C(90,5) 列挙で達成 22 形式が系1 閉形式と完全一致"
kind: proposition
status: proved
aliases:
- witness-above-theorem
- never-below-classification
- window-witness-above
topics:
- single-atom-law
- rung-witness
- below-classification
- q0-family
- window-bounds
- k-ladder
- rational-spot
relations:
- type: extends
  target: K2736
  note: 未解決 (2)「witness 値の below 分類の全称化」を解決。ただし K2736 本文「窓内では witness 値 k 個が常に below であることが有限列挙で観測されている」は方向の誤記で、出版データ (xcheck42.json belowDistinct/rank・prescan belowForms) と BigInt 直接比較の両方で常に above (never-below) である。本項は補正された方向を全称証明する (corrigendum 付き回答)。K2736 の未解決 (1) n=k の正確性は本項の範囲外
- type: depends_on
  target: K2685
  note: 窓定義 (ep− = (π/(4k−3), π/(4k−4))・ep+ = (π/(4k−4), π/(4k−5))) と box_q0 pin (ep− = +g2+g_{2k}・ep+ = +f_{2k}+g_{2k} = 2N^k sin(2kθ)) が前提
- type: depends_on
  target: K2701
  note: 原子同一性 g_{2r} = N^k(cos 2rθ + sin 2rθ)・f_{2r} = N^k(sin 2rθ − cos 2rθ) (GEN-K-ATOMID) が前提
- type: related
  target: K2735
  note: singleprobe.js による k=22 2 spot (294/11 ep−, 449/17 ep+) 全 C(90,5) 列挙で達成単原子形式 22 個が K2736 系1 閉形式と完全一致することを確認 (達成側の有限独立検証・below 方向の動機づけ観測源)
- type: related
  target: K2714
  note: MIN-FAMILY と対になる max 側構造。witness 値 (単原子形式の達成値) が box_q0 より上であることの全称化で、q0 rank の below 集合構造 (prescan always/conditional/never 分類) の理論的裏付け
artifacts:
- path: research/experiments/witness-above-1805z-20261220/PROOF.md
  role: proof
  note: 定理 (ep+ 2 行・ep− 4 区間分解 I1/I2/I3/I4+内点)・補題 W (窓内象限位置の開区間評価)・系 (never-below 全称化・argmin r=k−1・窓上端漸近)・K2736 corrigendum・機械検証・エピステミック状態
- path: research/experiments/witness-above-1805z-20261220/witabove.js
  role: verification-script
  note: 3 モード (sweep: BigInt 完全・k=3..25 両窓 B≤20 全簡約有理 spot / grid: float k=3..60 4001 点 / proofcheck: 手証明各ステップの数値確認)。窓端 1e-9 相対マージン skip は開示済み
- path: research/experiments/witness-above-1805z-20261220/singleprobe.js
  role: support-script
  note: K2735 kit と verbatim (変更なし)。k=22 2 spot の全 C(90,5) 列挙による達成単原子形式の独立確認に使用
- path: research/experiments/witness-above-1805z-20261220/model.js
  role: support-script
  note: K2735 kit と verbatim (sha256 56eaf81d…)
- path: research/experiments/witness-above-1805z-20261220/outputs/witabove-results.json
  role: verification-output
  note: 3 モード全出力・allOK true・決定性 2 回実行 byte 一致 (sha256 970b372f…)
- path: research/experiments/witness-above-1805z-20261220/outputs/singleatom-achieved-2spots.json
  role: verification-output
  note: k=22 ep− 294/11・ep+ 449/17 の達成単原子形式 22 個 (K2736 系1 と完全一致)
- path: research/experiments/witness-above-1805z-20261220/ooscheck.js
  role: verification-script
  note: out-of-sample 検証器。出版 prescan データ (s12..s50 kits) の全 spot で窓パターン形式が belowForms に現れないこと (never-below) と K2736 達成整合を検査。k はファイルの k フィールドから読む
- path: research/experiments/witness-above-1805z-20261220/pincheck.js
  role: verification-script
  note: 出版 belowForms データが真の box_q0 pin (K2685 QG) と BigInt 整合するかを検査。prescan30/32 の boxq0 ラベル異常がラベルのみ (値は正しい) であることの診断
- path: research/experiments/witness-above-1805z-20261220/runbattery.js
  role: support-script
  note: ooscheck/pincheck を全 18 出版 prescan ファイルで走らせるドライバ (決定性 2 回実行 byte 一致)
- path: research/experiments/witness-above-1805z-20261220/outputs/oos-battery.json
  role: verification-output
  note: out-of-sample バッテリー: 18 ファイル (k=7..25・23 を除く)・1,419 spot・never-below 違反 0・達成整合すべて true (sha256 293ae79b…)
- path: research/experiments/witness-above-1805z-20261220/outputs/pincheck-battery.json
  role: verification-output
  note: pin 整合バッテリー: 全 18 ファイル allOK・prescan30 (k=16)/prescan32 (k=17) は boxq0 ラベル (+g2+g30) が真の pin (+g2+g32/+g2+g34) と異なるがデータは真の pin と整合 (sha256 0f993f55…)
- path: research/experiments/witness-above-1805z-20261220/README.md
  role: experiment-readme
- path: research/experiments/witness-above-1805z-20261220/MANIFEST-sha256.txt
  role: manifest
- path: research/log/2026-12-20-witness-above-1805z.md
  role: session-log
---

# 定理 WITNESS-ABOVE (窓内 witness 値の never-below 全称化) [PROVED]

## 主張

k ≥ 3、A, B > 0、N = A²+B²、θ = arg(A+Bi)、w = 2θ、
g(x) = cos x + sin x。窓内 (ep− = (π/(4k−3), π/(4k−4))・
ep+ = (π/(4k−4), π/(4k−5))) の任意の spot に対し、
K2736 定理 1 の witness 値

  2M_r = 2N^k·(|cos rw| + |sin rw|)  (r = 1..k)

は**すべて** box_q0 より真に大きい:

- **ep−**: 2M_r > box_q0 = N^k·[g(w) + g(kw)] (= +g2+g_{2k})
- **ep+**: 2M_r > box_q0 = 2N^k·sin(kw) (= +f_{2k}+g_{2k})

すなわち窓パターンの単原子形式 (K2736 系1) の below 分類は
窓内定数 **never** である (全 k ≥ 3・全有理 spot・B 制限なし)。

## 証明の骨子 (全文は kit PROOF.md)

**ep+ (2 行)**: 窓内象限評価 (補題 W) より r ≤ k−2 は rw ∈ (0, π/2)
で witness = 2N^k g(rw) > 2N^k、r ∈ {k−1, k} は rw ∈ (π/2, π) で
witness = 2N^k f(rw) > 2N^k (f は (π/2, π) で凹・端点値 1)。一方
kw ∈ (π/2, π) (開) より box_q0 = 2N^k sin(kw) < 2N^k。
ゆえ witness > 2N^k > box_q0。

**ep− (4 区間分解)**: g(w) > 1 > g(kw) を土台に:

- **I1 (r=1)**: 2g(w) > g(w) + g(kw) ⟺ g(w) > g(kw)。自明。
- **I3 (r=k−1・バインディング)**: u := π/2 − (k−1)w ∈ (0, w) とおくと
  主張は G(u) := 2(sin u + cos u) − g(w) − cos(w−u) + sin(w−u) > 0。
  G'' < 0 (厳密凹) かつ端点 G(0) = 2−2cos w > 0・
  G(w) = g(w)−1 > 0。**k 非依存の無条件補題** (機械検証不要)。
- **I2 (r=k−2・k≥4)**: g(x) = √2 cos(x−π/4) の |x−π/4| 単調性で
  g((k−2)w) > g((k−1)w) を示し I3 に帰着 (2 case・分数比較のみ)。
- **内点 (r ∈ [2, k−3])**: r ↦ |rw−π/4| の凸性で
  g(rw) ≥ min(g(w), g((k−2)w))、I1 ∪ I2 で処理。
- **I4 (r=k)**: 2f(kw) > g(w)+g(kw) ⟺ Φ(w) := sin kw − 3cos kw − g(w) > 0。
  Φ'(w) > k√2 − 1 > 0 (厳密増加)・端点で Φ(w_lo) = ψ(x)、
  x = π/(4k−3) とおくと ψ'(x) ≥ (9√3−11)/4 > 0・ψ(0) = 0。

すべて開区間評価のみの閉形式証明 (機械区間認証に依存しない)。

## 系

1. **never-below 分類の全称化**: K2736 系1 の窓パターン単原子形式
   (ep− {+2g_2r: r≤k−1} ∪ {+2f_2k}・ep+ {+2g_2r: r≤k−2} ∪
   {+2f_{2k−2}, +2f_2k}) は全有理 spot で達成 (K2736) かつ
   never-below (本項)。q0 rank の below 集合 (always + conditional)
   は単原子形式を含まない (全 k ≥ 3・全 spot)。
2. **argmin は常に r = k−1**: ep− は u < w/2 ⟺ w > π/(2k−1)
   (w_lo = π/(2k−1.5) で成立)・ep+ は (2k−3)w < π
   (w_hi = π/(2k−2.5) で成立)。バインディング rung の全窓一貫性は
   sweep 最小マージンが全 k で r = k−1 であることと整合。
3. **窓上端漸近**: θ → π/(4k−4) で witness(r=k−1) → 2N^k・
   box_q0 → 2N^k cos(π/(2(k−1)))・差の主項 2N^k·π²/(8(k−1)²)。
   O(1/k²) 縮小は grid 最小マージン 7.10e-4 (k=60) と整合。

スコープ: 「他の単原子形式が達成されない」(n = k の正確性・
K2736 未解決 (1)) は本項の範囲外。

## K2736 corrigendum

K2736 §限界は「窓内では witness 値 k 個が常に below であることが
有限列挙で観測されている」と記すが、出版データ (xcheck42.json の
belowDistinct/rank・prescan belowForms) と BigInt 直接比較の両方で
方向は逆 (常に above / never-below)。本項が K2736 未解決 (2)
「below 分類の全称化」に回答する (補正された方向で)。

## 機械検証 (witabove.js・3 モード allOK)

- **sweep** (BigInt 完全): k=3..25 両窓・簡約有理 spot B ≤ 20 全列挙。
  1,885 spot・26,294 検査・違反 0。最小相対マージン 0.222%
  (k=25 ep− 611/20・r=24 = +2g48)。
- **grid** (float): k=3..60 両窓・4001 点・違反 0。最小マージン
  7.10e-4 (k=60 ep−・r=59) — O(1/k²) 縮小。
- **proofcheck**: I1/I2/I3/I4/内点凸性/G 凹性/ψ 単調性を
  k=3..60 × 2000 点で数値確認 (全 true・worst は I3 の 7.12e-4)。
- **singleprobe** (K2735 kit verbatim): k=22 ep− 294/11・ep+ 449/17
  の全 C(90,5) = 43,949,268 列挙で達成単原子形式 22 個が K2736 系1
  閉形式と完全一致 (「達成」と「above」の両方の独立根拠)。
- **決定性**: 2 回実行で outputs byte 一致 (sha256 970b372f…)。

## out-of-sample バッテリー (出版 prescan データ)

K2741 より前に他セッションが生成・出版した prescan データ
(kits s12..s50・k=7..25・k=23 を除く 18 ファイル・1,419 spot) に
ooscheck.js を適用し:

- **never-below 違反 0** (18 ファイル・両窓・全 1,419 spot の belowForms
  完全リストに窓パターン形式が 1 個も現れない)。k=24 (s48)・k=25 (s50)
  を含むため、本定理の予測は新しい k でも out-of-sample で完全成立。
- **達成整合**: singleAtomAchieved = k・singleIdents サンプル ⊆ パターン
  (全ファイル・全 spot)。
- **pin 整合** (pincheck.js): belowForms の全形式の BigInt 値が真の
  box_q0 pin 未満であることを直接検査し全 18 ファイルで整合。
  副産物: prescan30 (k=16)・prescan32 (k=17) の boxq0 ラベル (+g2+g30)
  は真の pin (+g2+g32 / +g2+g34) と異なるが、データ自体は真の pin と
  整合 (ラベルのみの誤り・s30/s32 kit への corrigendum 注意)。
- **決定性**: runbattery.js 2 回実行で byte 一致
  (oos-battery sha256 293ae79b…・pincheck-battery sha256 0f993f55…)。

## 意義と接続

- K2736 (達成側の構成的全称証明) と本項 (値の全順序の全称証明) で
  窓パターン単原子形式の理論が完成: **達成・never-below・argmin・
  漸近の 4 点がすべて閉形式で確定**。
- prescan の always/conditional/never 3 分類のうち単原子形式の
  分類が理論から先読み可能になった (k=26 以降の事前登録予測に直結)。
- q0 rank の below 集合が単原子形式を含まないことの全称保証で、
  rank 構造 (belowDistinct + 1) の下界評価に使用可能。

## 限界・未解決

- n = k の正確性 (単原子形式の完全性・K2736 未解決 (1)) は
  有限列挙のまま (k=6..25)。out-of-sample バッテリーは k=7..25
  (k=23 を除く) を cover (k=23 は s44 prescan が並走実行中・
  出版後に ooscheck.js で検証可能)。
- 窓外 spot の below 分類は本項の範囲外 (象限則 (K2736 定理 2) は
  窓外でも witness 値を与えるが box_q0 との順序は未解析)。
- 11×11 空盤 UNKNOWN (不変)。verdicts 不消費。
- check.py/build.py は repo checkout なしのため未実施 (慣例開示)。

## 根拠

- `research/experiments/witness-above-1805z-20261220/`
  (PROOF.md + witabove.js + singleprobe.js + model.js +
  outputs 2 files + README + MANIFEST)。
- 入力: model.js・singleprobe.js (K2735 kit と verbatim)。
- 観測源: xcheck42.json (k=22 出版データ)・K2736 kit。
