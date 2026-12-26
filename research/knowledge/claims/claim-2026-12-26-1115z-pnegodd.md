---
claim_id: claim-2026-12-26-1115z-pnegodd
session: 2026-12-26 fastlane 高速レーン（単独セッション）
status: CLOSED
created: 2026-12-26
items: [K3454]
---

# claim: 奇数σ 母集団の census と完全 4 分割（K3454）

## 目標

出版済み census 群（K3440 R2-COUNT・K3444 PNEG-CENSUS）の σ 走査
が偶数 σ に限定されていることに気づき、奇数 σ 側（root-2 積分
⟺ t+b 奇）の母集団を定義・走査・定理化する。

## 主張

1. **R2-ODD-CENSUS（証明済み・全称）**: 約数双射は奇数 σ にも
   拡張される。同奇偶条件だけが置換され、den>0 側は
   X+Y ≡ g−2σh (mod 2g)・den<0 側は X′+Y′ ≡ 2σh−g (mod 2g)
   が t+b 奇に対応する。手照合 h=2・σ=3: C=30 の 4 約数対 ⟹
   (7,36),(8,21),(9,16),(11,12)。
2. **ODD-H-EXCLUSION（証明済み・全称）**: h 奇なら奇数 σ の
   root-2 積分 MN-解は存在しない。(C) の mod 2 読みによる
   3 行証明（t+b 奇 ⟹ S 奇 ⟹ tb 奇 ⟹ t,b 奇 ⟹ t+b 偶で矛盾）。
3. **COMPLETE-CENSUS-4WAY（証明済み・全称）**: Case-A root-2 積分
   MN-解（h | m・b > t ≥ 1）は σ 偶奇 × X 符号の 4 領域に完全分割。
4. **census（有限）**: 奇数 σ den<0 側 214 解（最小 (90,135,20,27)）・
   den>0 側 313,092 解（最小 (2,3,7,36)・g=1）・h ≤ 1000。
5. **SMALLG-60K（有限）**: den<0 側の小 g 空集合性を h ≤ 60,000
   に 60 倍拡張（偶数 g・奇数 g ≤ 15 とも空・最小 g は 17）。
6. **TBX-CROSS-ODD（有限）**: K3453 定理群の新母集団での交叉検証
   221 行違反 0。

## 検証

- 全ヒット行で MN 系・root-2 積分・Case A を BigInt 再検証。
- ODD-H-EXCLUSION 実測: h 奇 0 解（den<0 499 帯・den>0 全解）。
- 決定的: 全出力 2 回実行で byte-identical（pnegodd small は
  tbx ブロック統合後に再採取・両回一致）。
- pnegodd.js の σ 上限バグ（σ ≤ 2h−2 で σ=2h−1 が未走査）は
  出版前に発見・修正し再走査（結論不変・g=1 は 0 ヒット）。

## エピステミック状態

R2-ODD-CENSUS・ODD-H-EXCLUSION・COMPLETE-CENSUS-4WAY は手証明
（全称）。census 数値・SMALLG-60K の空集合性・rad(g) | h は
有限計算であって全称主張ではない。奇数 σ 解は正準母集団
（t ≡ b mod 2）の定義外で、witness の定義・受理条件への影響なし。

## 慣例開示

11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py は
repo checkout なしのため未実施。K 番号は push 時点の最新 main と
照合（K3454-K3456 が空き・K3457-K3459・K3460-K3464 は並走 1113z
等が使用済みを確認・仮番号 K3454・push 前に再照合）。
