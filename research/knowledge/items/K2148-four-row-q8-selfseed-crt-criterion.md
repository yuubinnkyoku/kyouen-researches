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

## エピステミック状態

判定定理・補題A/B は全称命題（紙証明+機械検証）。アメンド 1 の
T1/T2/C1 も全称命題（紙証明+機械検証・掃引データ全数と独立パイプライン
118 サンプルで確認）。掃引は u,v ≤ 2000 の計算機有限全称
（両側の決定とも厳密・不可解側は全称定理の否定側適用）。
可解 1,412 族の存在は厳密（うち 39 族は材料化証人）。
T3 整合は無条件（Fibonacci 下界は全称）。統計（α 分布・CRT パターン）は
観測。11×11 空盤は UNKNOWN・verdicts 不消費・WIN/LOSS 裁定は chain owner 専限・
check.py/build.py 未実行（repo checkout なし）・パソコン到達不可（scheduled task）。
