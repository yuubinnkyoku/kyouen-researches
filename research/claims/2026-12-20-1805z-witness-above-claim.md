# 2026-12-20 1805z claim: WITNESS-ABOVE — 窓内 witness 値の never-below 全称証明 (fast lane s11)

## Status: CLOSED

K2736 (RUNG-WITNESS) の未解決 (2)「witness 値の below 分類の全称化」に
回答する。ただし方向を精査した結果、K2736 本文の「窓内では witness 値
k 個が常に below であることが有限列挙で観測されている」は**方向の誤記**
であることを特定した (出版 xcheck42.json の belowDistinct/rank と
BigInt 直接比較の両方で常に above)。本 claim の対象は補正された方向
(never-below) の全称証明である:

**主張**: k ≥ 3・両窓 (ep−, ep+) の任意の spot において、窓パターンの
witness 値 k 個 (2M_r = 2N^k(|cos 2rθ|+|sin 2rθ|)) はすべて box_q0
より真に大きい (never-below)。

- ep+ 側: 2 行証明 (全 witness > 2N^k > box_q0 = 2N^k sin(2kθ)・
  象限の開区間評価のみ)。
- ep− 側: box_q0 = N^k[g(w)+g(kw)] (w=2θ, g(x)=cos x+sin x) の
  4 区間分解。I1 (r=1 自明)・I3 (r=k−1 バインディング: G(u) の
  厳密凹性 + 端点正性・k 非依存の無条件補題)・I2 (r=k−2:
  |x−π/4| 比較で I3 に帰着)・内点 (凸性)・I4 (r=k: Φ の厳密増加性
  Φ' > k√2−1 > 0 + 端点 ψ'(x) ≥ (9√3−11)/4 > 0)。
- 系: 窓パターン単原子形式 (K2736 系1) は全有理 spot で達成かつ
  never-below・argmin は常に r=k−1・窓上端で witness→2N^k・
  box_q0→2N^k cos(π/(2(k−1))) (差の主項 2N^k·π²/(8(k−1)²))。

## 検証計画 (実行前)

1. **sweep** (BigInt 完全): k=3..25 両窓・簡約有理 spot B ≤ 20 全列挙
   (窓端 1e-9 相対マージン skip・開示)。違反 0 を期待。
2. **grid** (float): k=3..60 両窓・開区間 4001 点。違反 0 を期待
   (実数主張の数値確認・証明の代替ではない)。
3. **proofcheck**: 手証明の各ステップ (I1/I2/I3/I4/内点凸性/G 凹性/
   ψ 単調性) を k=3..60 × 2000 点で数値確認。
4. **singleprobe** (K2735 kit verbatim): k=22 ep− 294/11・ep+ 449/17
   の全 C(90,5) 列挙で達成単原子形式 22 個が K2736 系1 閉形式と
   完全一致することを確認 (「達成」と「above」の両方の独立根拠)。
5. **決定性**: witabove.js 2 回実行で outputs byte 一致。

## 結果 (実行後・2026-12-20 18:0xZ)

- sweep: 1,885 spot・26,294 BigInt 検査・**違反 0**。最小相対マージン
  0.222% (k=25 ep− 611/20・r=24 = +2g48) — 全 k でバインディングは
  r=k−1 (系 argmin と整合)。
- grid: 4001 点 × k=3..60・**違反 0**。最小マージン 7.10e-4 (k=60 ep−・
  r=59) — O(1/k²) 縮小 (窓上端漸近の主項と整合)。
- proofcheck: **全ステップ true** (worst は I3 の 7.12e-4・
  バインディングであることと整合)。
- singleprobe: 達成単原子形式 22 個が K2736 系1 閉形式と**完全一致**
  (294/11 ep− 11 形式 + 449/17 ep+ 11 形式)。
- 決定性: 2 回実行 byte 一致 (sha256 970b372f…)。

## 追加検証 (出版後・out-of-sample バッテリー)

K2741 の push 後、他セッションが既に出版していた prescan データ
(kits s12..s50・k=7..25・k=23 を除く 18 ファイル・1,419 spot) に
対して ooscheck.js・pincheck.js を実行:

- **never-below 違反 0** (全 1,419 spot・両窓・belowForms 完全リスト)。
  K2741 の予測が定理の事前知識なしに生成された全出版データで
  out-of-sample 成立 (k=24・k=25 を含む)。
- **達成整合**: singleAtomAchieved = k・singleIdents サンプル ⊆
  K2736 パターン (全 spot)。
- **pin 整合**: 全 belowForms の BigInt 値が真の box_q0 pin 未満
  (全 18 ファイル)。副産物: prescan30 (k=16)・prescan32 (k=17) の
  boxq0 ラベル "+g2+g30" は真の pin (+g2+g32 / +g2+g34) と異なるが
  データ自体は正しい (ラベルのみの誤り)。
- 決定性: runbattery.js 2 回実行 byte 一致
  (oos-battery sha256 293ae79b…・pincheck-battery sha256 0f993f55…)。

## スコープの明示

- 「他の単原子形式が達成されない」(n=k の正確性・K2736 未解決 (1))
  は本 claim の範囲外。
- 窓外 spot の witness vs box_q0 順序は本 claim の範囲外。
- 11×11 空盤 UNKNOWN (不変)。verdicts 不消費。
- check.py/build.py は repo checkout なしのため未実施 (慣例開示)。

## 出版先

- K2741 item: research/knowledge/items/K2741-witness-above-boxq0.md
  (kind: proposition, status: proved)
- kit: research/experiments/witness-above-1805z-20261220/
  (PROOF.md・witabove.js・singleprobe.js (K2735 verbatim)・model.js
  (K2735 verbatim)・ooscheck.js・pincheck.js・runbattery.js・
  outputs 4 files・README.md・MANIFEST-sha256.txt)
- log: research/log/2026-12-20-witness-above-1805z.md
