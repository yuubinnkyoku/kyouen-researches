# 2026-12-20 0730z fast lane s11 (task 9): s=12 ep- formscan S12-EP--FORMSCAN [PROVED] (K2703) + general-k at-t0 degenerate family GEN-K-ATT0 [PROVED] (K2704)

claim: 2026-12-20-0730z-s12-epminus-formscan-claim (OPEN → CLOSED、
stake commit 4ab3472b)。0720z task 8 (K2702 S12-PRESCAN) の次段階
「次回レジューム候補 1 (s=12 formscan)」を実施。前セッション
(0630z task 9 として開始、環境リセット + compaction で中断) から
の継続で、formscan12m.js の初回実行は allOK=false (7 形式未分類)
だったところから再開。

## やったこと

1. **未分類 7 形式のデバッグ (m24 little-endian バグ)**:
   - 症状: −f2+g2, −f2+g10, −f2+f14, +f10+g10, +f10+f14, +g10+g14,
     +f14+g14 が「at-t0 根 1 本 (gcd(sq, I24) + Sturm) vs m24div=false」
     で未分類。手計算 (trig) では −f2−g14 が t0 = cot(π/24) でちょうど
     零のはずで矛盾。
   - dbg.js (exact 有理点評価): 7 形式とも t0 enclosure
     (7595754112725, 7595754112726)·10⁻¹² の内外で符号反転 = 根は
     t0 近傍で奇数重複度。m24divForms 8 形式は符号反転なし。
   - dbg2.js (exactDiv sanity + gcd): exactDiv は正常。gcd(P, m24)
     は 7 形式で次数 0 (coprime)。つまり根は t0 ではなく「t0 の
     1e-12 近傍」…と思われたが、
   - **原因確定**: m24 = [1,−8,2,8,1] は本スクリプトの係数規約
     (P[i] = t^i 係数、little-endian) では t⁴+8t³+2t²−8t+1 = 相互
     多項式だった。正しくは [1,8,2,−8,1] (t⁴−8t³+2t²+8t+1)。
     dbg3.js で gcd(P, m24fix) = 次数 4 (m24 | P) を確認、
     gcd(I24, m24fix) = 次数 4 も確認。
   - **s=10 への影響評価**: formscan10m.js の m4 = [1,−4,−14,−4,1] は
     回文 (palindromic) 多項式 (t⁴−4t³−14t²−4t+1 は逆順でも同一)
     なので K2697/K2698 の m4div 8 形式リストは正しい。影響なし。
2. **prescan 条件付き照合の修正**: K2702 の条件付き情報は rankByT
   格子区間 (cross ∈ (7.7368, 7.7692) 等)。初回実装は「格子中点 float
   が exact bracket 内」を要求 (中点は交差点ではないので誤)。
   「exact bracket ⊆ 格子区間 + below 位相 (高 t 側)」に修正。
3. **formscan12m.js 再実行**: allOK=true。480 形式 = always-below 424 /
   never 50 / conditional 5 / identical 1。決定性 2 回 byte 一致。
4. **一般 k at-t0 縮退族の発見と証明**: m24div 8 形式が s=10 の
   m4div 8 形式と指数 {8,12} → {10,14} の同一構造。s = 2k−2、
   φ = π/(4k−4) で 2(k−1)φ = π/2 から三角恒等式で
   f_{2k}(t0) = g_{2k−4}(t0)、g_{2k}(t0) = f_{2k−4}(t0) (対縮退)、
   9 形式 (8 族 + ep− box) がすべて t0 で同値 2cos(π/s)。
   ep+ box (+f_{s+2}+g_{s+2}) も族に含まれるため、ep+ の m4div 8 形式 =
   9 集合 − ep+ box、ep− の m4div/m24div 8 形式 = 9 集合 − ep− box
   として K2697 (7 共通 + +g2+g12)・K2698・K2703 の全観測を導出。
   s=14/s=8 への反証可能な予測を明記。
   gencheck.js (80 桁固定小数点、π は Machin) で k=4..12 を検証
   (相対誤差 ≤ 4e-79 = 精度床)。最初の相対計算が NaN で無効
   (Number(BigInt) のオーバーフロー) だったのを BigInt 固定比に修正。
5. **出版**: kit 2 件 (s12-epminus-formscan-0730z-20261220・
   genk-att0-family-0730z-20261220) + K2703 + K2704 + 本 log + claim CLOSED。

## 主な結果

- **K2703 [PROVED]**: s=12 ep− 全 480 形式の符号構造全称確定。
  条件付き 5 本 (すべて高 t 側): +2f12 (7.697445311)、+f12+1
  (7.742758718)、+f12+g12 (7.853627024)、+21 (7.864458960)、
  +g4+f10 (7.889503903) (1e-12 bracket)。新規 3 本 (+2f12, +21,
  +f12+g12) は s=10 の新規 3 本 (+2f10, +21, +f10+g10) と指数 +2 の
  完全平行。pairwise 91,806 対有理一致 0、156 spot × 480 形式 =
  74,880 exact 一致、prescan always 40 ⊆ always 424。
- **K2704 [PROVED]**: 全偶数 s ≥ 6 の at-t0 縮退族の閉形式
  (三角恒等式の手証明 + k=4..12 の 80 桁機械検証 + s=10/12 の
  minpoly 整除との一致)。3 つの formscan 観測を統一し、s=8/s=14 を予言。

## 構造的な発見メモ

- 条件付きの k-ladder は s=10 → s=12 で (+2f10, +f10+1, +g4+f8,
  +g6+f8, +f10+g10, +21) → (+2f12, +f12+1, +g4+f10, +f12+g12, +21):
  指数 +2 で 6 → 5 本 (+g6+f8 に対応する +g6+f12 は s=12 では
  always か never に吸収、+f12+g12 が新規に浮上)。完全な対応規則は
  s=14 formscan で判定可能。
- m4div/m24div 8 形式族は K2704 で全偶数 s に一般化 (予言含む)。
- rank(t) = 41 + #{5 条件付き: t > cross} ∈ {41..46} (条件付き全称)。
  B≤20 観測 41/42/43 との整合: 達成 93 形式のうち条件付きは
  +f12+1, +g4+f10 の 2 本のみが達成集合に現れるため、rank は
  41..43 に制限される見込み (certify で確定)。

## 限界

- formscan: 480 形式宇宙に対する機械的全称。below-値の support≤2
  完全性は別課題。新規条件付き 3 本の達成可能性は B≤40 で不成立。
- K2704: 9 形式集合の網羅性は一般 s では主張しない (s=10/12 は
  formscan で有限確定済み)。
- 11×11 空盤は UNKNOWN (不変)。verdicts 不消費。
- check.py/build.py は repo checkout なしのため未実施 (慣例開示)。

## 次回レジューム候補

1. **s=12 ep+ formscan (formscan12p.js)**: 窓 (cot(π/23), cot(π/24))、
   box = +f14+g14、I23/I24。K2704 予言: m24div 8 形式 = 9 集合 −
   ep+ box = {−f2+g2, −f2+g10, −f2+f14, +g2+f10, +g2+g14, +f10+g10,
   +f10+f14, +g10+g14} (反証可能テスト)。prescan 条件付き 0 の
   全称確認 (ep+ rank 38 一定の基礎)。
2. **s=12 certify**: 達成 93 形式の安定生産者解析 + rank 公式
   [PROVED] へ (K2700 の s=12 版)。
3. **s=14 (k=8) prescan**: ep+ rank の交替則 (s=10 特異か偶奇か)、
   K2704 の m28div 予言の最初の検証機会。
