---
id: K2148
title: 自己増殖傾きの可解性の完全特徴付け（CRT 半位相判定定理）と u,v ≤ 2000 完全掃引——可解ちょうど1,412族・骨格不変
kind: proposition
status: proved
topics: [geometry, rectangles, variants]
aliases: [CRT half-order criterion, self-seeding solvability, half-phase congruence, 2-adic valuation criterion]
relations:
- type: extends
  target: K2146
  note: 開放問題①（u,v>100 掃引拡張）と②（可解性の特徴付け）の解決
- type: supports
  target: K0317
  note: 骨格定理 T3 の窓への新族寄与が u,v≤2000 全自己増殖族で厳密に 0
artifacts:
- path: research/experiments/four-row-q8-selfseed-crt-criterion-20261211/README.md
  role: proof
  note: 判定定理・補題A/B・掃引結果・T3整合・検証・実装教訓
- path: research/experiments/four-row-q8-selfseed-crt-criterion-20261211/scripts/sweep_ext.js
  role: verifier
  note: 掃引本体（CRT 判定・RESUME 対応）
- path: research/experiments/four-row-q8-selfseed-crt-criterion-20261211/scripts/criterion_verify.js
  role: verifier
  note: V1..V7 全検証（補題A/B・全族再検証・証人 sha256）
- path: research/experiments/four-row-q8-selfseed-crt-criterion-20261211/scripts/compare_100.js
  role: verifier
  note: K2146 出版掃引との完全一致（EXACT MATCH）
- path: research/experiments/four-row-q8-selfseed-crt-criterion-20261211/output/sweep_summary.json
  role: data
  note: 区間別統計・障害分解・kmin 統計・Fibonacci 下界
- path: research/experiments/four-row-q8-selfseed-crt-criterion-20261211/output/solvable_2000_slim.json
  role: data
  note: 可解 1,412 族の素数冪データ・kmin・T・seed sha256
- path: research/experiments/four-row-q8-selfseed-crt-criterion-20261211/output/unsolvable_2000_compact_q1.jsonl
  role: data
  note: 不可解決定表 1/5（5,331 行・q1..q5 併せて全 26,654・サイズ制約の連続分割）
- path: research/experiments/four-row-q8-selfseed-crt-criterion-20261211/output/unsolvable_2000_compact_q2.jsonl
  role: data
  note: 不可解決定表 2/5（5,331 行）
- path: research/experiments/four-row-q8-selfseed-crt-criterion-20261211/output/unsolvable_2000_compact_q3.jsonl
  role: data
  note: 不可解決定表 3/5（5,331 行）
- path: research/experiments/four-row-q8-selfseed-crt-criterion-20261211/output/unsolvable_2000_compact_q4.jsonl
  role: data
  note: 不可解決定表 4/5（5,331 行）
- path: research/experiments/four-row-q8-selfseed-crt-criterion-20261211/output/unsolvable_2000_compact_q5.jsonl
  role: data
  note: 不可解決定表 5/5（5,330 行）
- path: research/experiments/four-row-q8-selfseed-crt-criterion-20261211/output/localok_300_decisions.json
  role: data
  note: u,v ≤ 300 の完全判定表（809 localOK・39 材料化証人つき）
- path: research/experiments/four-row-q8-selfseed-2adic-kmin-20261211/README.md
  role: proof
  note: アメンド 1（T1 2進付値判定・T2 kmin=lcm/2 閉形式・C1 整除）の証明・検証・統計
- path: research/experiments/four-row-q8-selfseed-2adic-kmin-20261211/scripts/verify_2adic.js
  role: verifier
  note: 出版掃引データ全 28,066 localOK 族への T1/T2 機械検証（exit 0・bad=0）
- path: research/experiments/four-row-q8-selfseed-2adic-kmin-20261211/scripts/independent_pipeline.js
  role: verifier
  note: 独立再構成パイプライン（D'' 連分数→η→m_p→軌道歩行・118 サンプル・exit 0）
- path: research/experiments/four-row-q8-selfseed-period-parity-20261211/README.md
  role: proof
  note: アメンド 2（定理E 周期偶奇二分法・D1/D2・V1/V3・mod 8 解剖）の証明・検証・統計
- path: research/experiments/four-row-q8-selfseed-period-parity-20261211/scripts/verify_period_parity.js
  role: verifier
  note: 出版データ全 28,066 族への定理E・V1・V3 機械検証（違反 0・exit 0）
- path: research/experiments/four-row-q8-selfseed-period-parity-20261211/scripts/indep_period_parity.js
  role: verifier
  note: 独立第2実装（BigInt 連分数・norm(ε)≡−1 直接検証・55/55 PASS・exit 0）
- path: research/experiments/four-row-q8-selfseed-period-parity-20261211/scripts/valid_u1_v1_scan.js
  role: verifier
  note: u=1/v=1 有効候補の完全掃引（3,999 候補・期待集合と完全一致・exit 0）
---

# 自己増殖傾きの可解性の完全特徴付け（CRT 半位相判定）と u,v ≤ 2000 完全掃引

K2146 は自己増殖（Pell-integral）傾きを (u,v,case) で完全パラメータ化し
（T4・シード方程式 `(uvM)²−D''L²=1` に簡約）、u,v ≤ 100 の軌道探索で
可解 5 族を決定したが、① 大範囲掃引、② 可解性の理論的特征付けを
開放問題として残した。本項目はその両方を解決する。

## 判定定理（全称・紙証明+機械検証）

w = uv、η = D'' の norm+1 基本単元、x_k+y_k√D'' = η^k、
p^a ‖ w の各素数冪で ρ_p := η² の分裂環
ℤ[√D'']/p^a ≅ ℤ/p^a × ℤ/p^a における乗法位数を m_p とすると:

```
可解（∃k≥1: x_k ≡ 0 (mod w)）
  ⟺ (i) 各 p^a ‖ w で m_p 偶
  ∧ (ii) 半位相合同系 k ≡ m_p/2 (mod m_p) が可解
```

可解なら最小解 kmin が軌道で最初に x ≡ 0 (mod w) を満たす。
法 m_p は一般に互いに素でないため (ii) は実条件である
（全偶数位の 37.2% のみ整合）。

- **補題A**（D'' は各 p^a ‖ uv で平方剰余: D'' ≡ v⁴, 4u⁴, u⁴, 4v⁴ (mod p)
  + Hensel）により環は分裂し、η の像は (r, r′)・r r′ = 1。
  機械検証 74,674 件。
- **補題B**（2行証明）: x_k ≡ 0 (mod p^a) ⟺ r^k + r^{−k} ≡ 0
  ⟺ ρ_p^k ≡ −1 (mod p^a)。機械検証 33,200 件。
- **系**: K2146 T4′ の局所障害（uv 奇数・全素因子 ≡ 1 mod 4）は
  「m_p が偶数」の失敗（odd-order 障害）として位置的に説明される。

これは可解性の**必要十分条件**であり、軌道歩行を排除する
効率的判定を与える（kmin は u,v ≤ 2000 で最大 235,221）。

## 掃引結果（u,v ≤ 2000・計算機有限全称・厳密決定）

有効候補 924,148 → localOK 28,066 → **可解ちょうど 1,412**
（累積: ≤100: 5・≤200: 24・≤300: 39・≤500: 102・≤1000: 391・≤2000: 1,412）。
kmin は最小 1（9/1）・中央値 5,135・最大 235,221。
障害分解: odd-order 24,267（91.1%）・CRT 不整合 2,387（8.9%）。
全 1,412 族 boundsCheck allPass（型の正値・奇数性を mod 2w と
整数不等式で厳密検証）。u,v ≤ 300 の可解 39 族は材料化証人
（sha256 固定・V7 で独立再計算一致）。

## T3 骨格との整合（無条件厳密）

全 1,412 族の初出 d₃ は Fibonacci 型下界で ≥ 10^911
（実現最小は (37,53,1) の 10^2389）。よって骨格窓
5.77×10⁹ < L < 10^73（拡大窓 10^2389）への新族寄与は厳密に 0 で、
K2146 T3 の骨格は不変。

## 検証

K2146 出版掃引（u,v ≤ 100）と完全一致（fieldDiffs=0・EXACT MATCH）。
軌道法 vs CRT 法の相互検証 mismatch=0（全可解 + w ≤ 10^5）。
criterion_verify.js V1..V7 ALL PASS（BAD=0）。
実装教訓: 3因子積の Number オーバーフロー（w³ > 2^53・w > 2.1×10^5）
を相互検証が捕捉（`(Dw·y1 % w)` 縮約で修正）。

## アメンド 1: 2進付値判定と kmin 閉形式（2026-12-11・高速レーン）

条件 (ii) は **2進付値の一致条件**と同値で、kmin は閉形式で決まる
（キット four-row-q8-selfseed-2adic-kmin-20261211・全称・紙証明+機械検証）:

- **T1（2進付値判定）**: (i) を仮定すると (ii) ⟺ **v_2(m_p) がすべての
  p^a ‖ w で等しい**。対条件は一般 CRT の gcd 条件
  gcd(m_p, m_q) | (m_p − m_q)/2 で、m_p = 2^α u・m_q = 2^β v（u,v 奇数）
  のとき α = β なら成立（u′−v′ 偶数）・α < β なら不成立
  （v_2((m_p−m_q)/2) = α−1 < α）。よって
  **可解 ⟺ 全 m_p 偶数 ∧ v_2(m_p) 一定**。
  CRT 障害 2,387 族の正体は「v_2 の不一致」というただ一つの不変量。
- **T2（kmin 閉形式）**: 可解（w > 1）なら **kmin = lcm(m_p)/2** で
  解集合は {k ≥ 1: x_k ≡ 0 (mod w)} = {kmin·(2j+1): j ≥ 0}
  （共通 v_2 から L/m_p は常に奇数なので L/2 が半位相系の解・
  解集合は法 L の剰余類・最小正解はその代表元）。
  w = 1（(1,1,2) = 9/1 傾き）は例外で全 k が解・kmin = 1。
- **C1（整除・T4′ の位置的再導出）**: η の像 (r, r⁻¹) の位数
  n_p は φ(p^a) を割る（Lagrange）ので m_p | φ(p^a) かつ
  v_2(m_p) ≤ v_2(p−1)。可解 ⟹ 各 p で v_2(p−1) ≥ 2 ⟺ p ≡ 1 (mod 4)。
  n_p 表示: 可解 ⟺ 4 | n_p ∧ v_2(n_p) 一定、kmin = lcm(n_p)/4。

検証: 掃引データ全 28,066 localOK 族で機械検証（可解 w>1 の 1,411 族:
全偶数・v_2 一定・kmin = lcm/2・kmin ≡ m_p/2・m_p | φ が 100%・bad=0。
不可解 26,654: odd-order 24,267 は全て奇数 m_p をもち、crt 2,387 は全て
「全偶数 ∧ v_2 非一定」——T1 予測と完全一致・1,412 + 2,387 = 3,799 は
出版「全偶数位数」計数と整合・パリティ接尾辞不整合 0）。
さらに独立パイプライン（(u,v,case) → D'' 連分数 → η mod w → m_p 独立
再計算 → 軌道歩行・BigInt・出版 m_p/kmin 不使用）で可解 67 サンプル
（T・norm・m_p 一致・初到達 = kmin・解集合 kmin(2j+1) が 100%）と
不可解 50 サンプル（全周期歩行 k ≤ 2·lcm(m_p) で hit なし・厳密否定）
を検証。統計（観測）: 可解の共通 v_2 は α=1 が 91.1%
（α=2: 87・α=3: 29・α=4: 8・α=5: 2）・最大 kmin 235,221 は
(1933,1949,2) で m = {966, 974} = {(p−1)/2}（η が原始根）・
L = 470,442。実装教訓の再発生: 独立パイプライン初版の 3因子積
D''·b·e が w > 2.1×10^5 で w³ > 2^53 の静かなオーバーフロー
（本項目実装教訓の2回目の独立発生・軌道歩行 vs 高速べき乗の
k = kmin での不一致が捕捉・BigInt 化で解消）。

## アメンド 2: 連分数周期の偶奇二分法と mod 8 解剖（2026-12-11・高速レーン）

アメンド 1 の次課題①③⑤（α=1 優位の理論化・CRT 障害 (1,2) の解剖・
小補題）を実行した結果、**可解性の第2の構造不変量として連分数周期 T の
偶奇が浮上した**（キット four-row-q8-selfseed-period-parity-20261211・
全称・紙証明+3経路機械検証）:

- **定理E（周期偶奇二分法）**: Lagrange の古典論より T 奇 ⟺ norm(−1) の
  基本解 ε が存在し、このとき η = ε²。ゆえに η の分裂環成分 r は
  (Z/p^a)* の平方で、**T 奇 ⟹ m_p 偶なら v₂(m_p) ≤ v₂(p−1) − 2**
  （C1 を T 奇で 1 強めたもの）。帰結: **D1: T 奇 ∧ p ≡ 5 (mod 8) | w
  ⟹ m_p 奇（odd-order 障害の強制）**。**D2: T 奇可解 ⟹ 全素因数
  ≡ 1 (mod 8) ∧ α ≤ min v₂(p−1) − 2**。機械検証: t=2 の T 奇対
  29,509 が全部 m_p 奇数（違反 0）・T 偶は 0.5050（ランダム模型 0.5 と
  一致）・可解 T 奇 168 族は D2 に全て従順・5mod8 を含む可解 1,130 族は
  全て T 偶。独立第2実装（BigInt CF・norm(ε) ≡ −1 (mod w) の直接検証・
  出版 m_p/T/kmin 不使用）で可解 T 奇 20 + 不可解 T 奇 20 + T 偶対照 15
  = 55/55 PASS。
- **補題V1**: m_p 偶 ⟹ v₂(m_p) = v₂(n_p) − 1 ≤ v₂(p−1) − 1（両偶奇・
  T 偶でシャープ）。系: p ≡ 3 (mod 4) ⟹ m_p 常に奇——T4' の局所
  フィルタの機構的完全化。機械検証: 偶数 m_p 26,456 対で違反 0。
- **補題V3**: 有効候補で u=1 または v=1 なのはちょうど (1,1,2)〔w=1〕と
  (1,3,1)〔w=3・localOK 不成立〕の2つ（case1 u=1 は v=3 のみ・case2 u=1
  は v ≥ 2 で valid1 不成立・v=1 は (1,1) のみ・紙証明+UV=2000 完全掃引
  3,999 候補で確認）。よって **localOK ∧ w>1 ⟹ u,v ≥ 2 ∧ gcd(u,v)=1
  ⟹ w は2つ以上の相異なる素因数をもち、CRT 半位相系の可解性条件は
  空になることがない**（全 28,066 族で機械確認・違反 0）。
- **mod 8 解剖（観測）**: α=1 可解 1,285 族の 87.9%（1,130）は 5mod8
  素因数による強制（V1 で α=1 が確定）——アメンド 1 の「α=1 が 91.1%」
  の正体。CRT 障害 (1,2) 505 族の v₂(m)=2 素数は全て 1mod8（V1 により
  強制）で、(5mod8, 1mod8) 混合族の障害が (1,2) に機械的に偏る。
  周辺偶数率: t=2 は T 偶奇で 0.505/0.000（定理E の完全分離）、t ≥ 3 には
  残差偏り（3|偶 0.664 vs 0.75・3|奇 0.312 vs 0.5）。**残差の正体は
  基本単元の像の冪偏り**: t=3 で「T 奇: ε の像の平方率 0.6884
  （ランダム 0.5）」「T 偶: η の像の 4乗率 0.3355（ランダム 0.25）」
  （いずれも約 1.35 倍・t=4,5 の T 奇残差も単一パラメータ q ≈ 0.67-0.69
  で整合）。機構は未解決（4次剰余性・環類体論）。ランダム模型の族可解
  確率の総和はナイーブ 2,620.6 → 平方 Aware 1,229.0（観測 1,411・
  比 1.86 → 0.87）。原始根率（m_p 偶条件付き）は可解族 0.5425・CRT 族
  0.4903。

## エピステミック状態

判定定理・補題A/B は全称命題（紙証明+機械検証）。アメンド 1 の
T1/T2/C1 も全称命題（紙証明+機械検証・掃引データ全数と独立パイプライン
118 サンプルで確認）。アメンド 2 の定理E・帰結D1/D2・V1・V3 も
全称命題（紙証明+機械検証・3経路で exit 0）。基本単元の像の冪偏りは観測
（機構は未解決）。掃引は u,v ≤ 2000 の計算機有限全称
（両側の決定とも厳密・不可解側は全称定理の否定側適用）。
可解 1,412 族の存在は厳密（うち 39 族は材料化証人）。
T3 整合は無条件（Fibonacci 下界は全称）。統計（α 分布・CRT パターン）は
観測。11×11 空盤は UNKNOWN・verdicts 不消費・WIN/LOSS 裁定は chain owner 専限・
check.py/build.py 未実行（repo checkout なし）・パソコン到達不可（scheduled task）。
