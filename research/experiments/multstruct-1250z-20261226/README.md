# multstruct: J-FAM-AUTO・FAMA-NEC の除数レベル機構・Family A 多重度の構造

- 日時: 2026-12-26 1250Z（fastlane 1113z セッション・成果 7）
- 前段: K3448（J-FAM-REDUCE・族方程式）・K3449（J-PARITY-NEC・J-COVERAGE）・
  K3452（J-PARITY-DUAL・HJ-CENSUS・多重度記録 14）・K3460（多重度記録 27 at (223,1)）
- 入力: 出版済み kfam-1113z-20261226/scripts/ksmall-lib.js（verifyTB・whyTB・sha 照合）
  のみ。族方程式・フィルタの定義は出版済み jfam.js と同一。

## 主結果（詳細は knowledge item 本文の証明参照）

1. **J-FAM-AUTO-KDIV（全称・証明済み）**: 族方程式の任意の整数解で k | tb。
   証明: j²·tb = k(R − F − G + k)、gcd(k, j) = 1。
2. **J-FAM-AUTO-MN（全称・証明済み）**: 同じ解で m = tb/k, n = 2kh² とすると
   m + n = (t+h)(b+h) が恒等的に成立（F, G の係数は hj − k + 1 = 0 で消える）。
   → 出版済み jfam.js の kdiv・mn フィルタは実は冗長。
3. **FAMA-NEC の除数レベル完全分解（j=1・証明済み）**:
   - h ≡ 1 (mod 4): v₂(h+1) = 1 で 2-進内部 {1..v₂(A)−1} が空 → パリティ
     フィルタが全候補を排除（h ∈ {4..240} で 251 window 候補・par 0）。
   - h 偶: N 奇 → F,G 奇 → t,b 偶 → A1 = tb + h² ≡ 0 (mod 2) → A1-odd が
     全候補を排除（236/236）。
   - h ≡ 3 (mod 4) のみが生存（FAMA-NEC の独立証明）。
4. **FAMA-PARITY-2ADIC（j=1・h ≡ 3 mod 4・証明済み）**: パリティ ⟺
   1 ≤ v₂(F) ≤ v₂(A) − 1（F, G 両偶）。A1-odd は自動（t,b 偶・h 奇）。
5. **MULT-STRUCT（j=1）**: mult(h,1) = 「2(h+1) ≤ F < √N かつ
   1 ≤ v₂(F) ≤ v₂(A)−1 かつ primitivity」を満たす N の除数 F の個数 −
   ラダー失敗。h=223: 33 − 6 = 27（記録）。豊かさの源泉は
   A = 2^5·7 と Q = 5·7·13·29·53（τ(Q) = 32）。
6. **回帰（有限計算）**: j ∈ {1..8}・h ∈ {4..240} のフィルタなし全 13091 族解で
   I1(k|tb)・I2(MN)・I3(m ≥ 1) 違反 0（auto-identity-check.js）。
   witness 総数は J-COVERAGE + J8-CROSS-240 と完全一致
   （141/68/85/116/33/23/29/45）。j=1 のパイプライン（h ≡ 3 mod 4,
   h ≤ 399, 100 帯）: 2450 → 698 → 354 → 280 → 264（primitivity 74 排除・
   ラダー 16 排除・16 すべて classSize+y3-int）。

## 再現手順

```sh
LIB=../kfam-1113z-20261226/scripts/ksmall-lib.js   # 出版済み・sha 照合
# 1. FAMA-NEC 分解と j=1 パイプライン（全 h 4..240 + h≡3 mod 4 to 399）
node scripts/mult-survey-j.js 1 4 240   > outputs/mult-survey-j1-4-240.json
node scripts/mult-survey.js 399         > outputs/mult-survey-j1-399.json
# 2. j=2..8 回帰（集約は outputs/mult-survey-j1-8-agg.json）
for j in 2 3 4 5 6 7 8; do node scripts/mult-survey-j.js $j 4 240; done
# 3. 恒等式の全候補機械検証
node scripts/auto-identity-check.js 240 8 > outputs/auto-identity-240.json
# 4. h=223 のケーススタディ（96→47→33→27 の段階別）
node scripts/mult-probe.js 223 223       > outputs/mult-probe-223.json
```

## ファイル

- `scripts/mult-probe.js` — h=223 の段階別プローブ（96→47→33→27）
- `scripts/mult-survey.js` — j=1・h ≡ 3 mod 4 のパイプラインセンサス（whyTB 付き）
- `scripts/mult-survey-j.js` — 一般 j のフィルタ段階別集計
- `scripts/auto-identity-check.js` — J-FAM-AUTO の全候補機械検証
- `outputs/mult-probe-223.json` — 223 の全段階データ（27 witness の F, v₂(F), kx）
- `outputs/mult-survey-j1-399.json` — j=1 センサス h ≤ 399（per-band + ladderFails）
- `outputs/mult-survey-j1-4-240.json` — j=1 全 h 4..240（FAMA-NEC 分解の根拠）
- `outputs/mult-survey-j1-8-agg.json` — j=1..8 の集約表
- `outputs/auto-identity-240.json` — 13091 解・違反 0 の検証結果
- `MANIFEST-sha256` — 上記 9 ファイル（MANIFEST 自身を除く）の sha256

## 限度（過大主張の禁止）

- J-FAM-AUTO-KDIV / AUTO-MN / FAMA-NEC 分解 / PARITY-2ADIC / A1ODD は
  上記の初等証明付き全称主張（証明は knowledge item 本文）。
- パイプラインの個数（2450→698→…・ラダー失敗段階の分布など）は
  有限計算による観察であり、primitivity・ラダーの一般理論は未解決。
- 多重度の非有界性は本キットでは未解決（構造は把握）。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費。check.py/build.py は
  repo checkout なしのため未実施（慣例開示）。
