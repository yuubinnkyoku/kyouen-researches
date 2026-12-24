---
id: K3162
title: C'行列E_qの0/1コア還元 (Lemma CR) — det E = ±2^(h-1) det C (proved)、dim ker B ≤ v2(det C) (等号は q≤53 で計算)
kind: proposition
status: proved
topics: oddq, cprime, z-kill, linear-algebra, determinant
aliases: [Lemma CR, コア還元, core reduction]
relations:
  - type: depends_on
    target: K3138
    note: "Lemma SNF v2(det M) >= h-1+dim ker2 B(M) と組み合わせて dim ker B(E)=v2(det C) を得る"
  - type: related
    target: K3134
    note: "U1 (det E_q != 0 の全称証明) は det C_q != 0 と同値。det C_q の値 q<=37 を計算"
  - type: related
    target: K3139
    note: "E の成分は chi_q(明示的 GF(q)* 元) なので C も 0/1 ながら文字論的に定義される"
  - type: related
    target: K3114
    note: "影例外 q=11,17 ⟺ 4 | det C_q (det C = -4, +4)"
  - type: related
    target: K3175
    note: "q=47/53 の抽出 (0630z キット・GF4Lite低メモリfield) は本項目の残課題を解消。det C_47 = 1649², det C_53 = 7·17²·1297²、dim ker B = 0 (両方)"
artifacts:
  - path: research/experiments/oddq-cprime-core-0400z-20261224/scripts/cprime_core.py
    role: verifier
    note: "コア構成・det E = ±2^(h-1) det C 厳密検証・ker B 突合せ (CR1–CR4)"
  - path: research/experiments/oddq-cprime-core-0400z-20261224/outputs/core_all.json
    role: data
    note: "q<=43 全検証データ: det C, v2(det C), dim ker B 突合せ, 奇素数 corank"
  - path: research/experiments/oddq-cprime-core-0400z-20261224/outputs/snf_core.json
    role: data
    note: "SNF(C_q) (q<=43、整数 SNF と Fraction SNF の 2 実装突合せ)"
  - path: research/experiments/oddq-cprime-core-0400z-20261224/outputs/mc_sizematched.json
    role: data
    note: "サイズ相当 MC 基準線 (n=6..22、m1 減衰カーブと奇数部ビット長)"
  - path: research/experiments/oddq-cprime-core-0400z-20261224/notes/notes-0400z.md
    role: log
    note: "証明とデータの詳細"
  - path: research/experiments/oddq-deck-tclosed-0630z-20261224/outputs/cprime_core_q47.json
    role: data
    note: "q=47 抽出結果 (0630z・GF4Lite): det E = 2^23·1649², det C = 1649² = 17²·97², dim ker B = 0, corank mod 17/97 各 2"
  - path: research/experiments/oddq-deck-tclosed-0630z-20261224/outputs/cprime_core_q53.json
    role: data
    note: "q=53 抽出結果 (0630z・GF4Lite): det E = −2^26·7·17²·1297², det C = 7·17²·1297² = 7·22049², dim ker B = 0, corank mod 7 = 1, mod 17/1297 = 2"
  - path: research/experiments/oddq-deck-tclosed-0630z-20261224/scripts/extract_lowmem.py
    role: verifier
    note: "低メモリ抽出ドライバ (GF4Lite・0400zパイプラインを変更なしで実行・RSSモニタ付き)"
date: 2026-12-24
---

# Lemma CR (コア還元)

## 命題 (proved、全称)

任意の ±1 行列 E (次数 h) に対し、第1行・第1列が全て +1 になるように
行・列の符号反転で正規化した行列 Enorm の右下ブロックから

    C[i][j] = (1 - Enorm[i+1][j+1]) / 2  ∈ {0,1}  (次数 h-1)

と定めると (コア)、Enorm の第1行を他の全行から引くと第1列が e_0 に
なり、残りブロックの成分は {0,-2} であるから

    det E = ±2^(h-1) · det(C)。

証明: 符号反転は det を ±1 因子以外保存する。正規化後、行操作
R_i ← R_i − R_0 (i≥1) で第1列は (1,0,...,0)^T、右下ブロックは
Enorm[i][j] − 1 ∈ {0,−2}。第1列で展開して 2^(h-1) をくくり出すと
det C が出る。∎

## 帰結

- (proved) odd(det E) = ±odd(det C)。det M' = det M / 2^(h−1)
  (M' = [m_1; (m_i−m_1)/2]) と Lemma SNF (K3138: v2(det M) ≥
  (h−1) + dim ker2 B(M)) から **dim ker2 B(E) ≤ v2(det C)**。
- (computed、q ≤ 53 で等号) **dim ker2 B(E) = v2(det C)**
  (core_all.json の CR3、q=47/53 は 0630z キットの
  cprime_core_q47.json・cprime_core_q53.json で v2=0, dim ker B=0)。一般の ±1 行列では偽になりうる
  (例: M' = diag(4,1) 相当で v2 > dim ker) ので、E_q に関する
  等号は有限検証であり全称主張ではない)。
- (proved) U1 (全奇素数 q で det E_q ≠ 0) ⟺ 各 q で det C_q ≠ 0。
- (computed) 影例外 (q=11,17,41) ⟺ 4 | det C_q (観測では
  v2(det C) ∈ {0, 2} のみ・q=47 も v2=0 で継続)。proved な方向は
  影例外 ⟹ 2 | det C。

## 有限データ (computed, q ≤ 53)

det C_q = 1, 1, 1, −4, −3, 4, −9, 49, −125, 9409(=97²), 326041(=571²),
322580 (=2²·5·127²), −1121481 (=−1059² = −(3·353)²),
2719201 (=1649² = 17²·97²), 3403108807 (=7·17²·1297² = 7·22049²)
(q = 3,5,7,11,13,17,19,23,29,31,37,41,43,47,53)。
全 q で dim ker B = v2(det C) が成立 (q=43,47,53 は v2=0, dim ker B=0)、
det E = ±2^(h-1) det C も厳密に成立
(core_all.json・cprime_core_q47.json・cprime_core_q53.json)。

SNF(C_q) = [1^(n-2), γ, δ] (n = h-1) で最後の 2 因数以外は全て 1
(2 種の独立 SNF 実装で一致、snf_core.json)。γ = δ は
q = 5,7,11,17,19,23,31,37,43 (q=43 は [1^19, 1059, 1059])、
例外は q=13 ([1^5, 3])、q=29 ([1^12, 5, 25])、
q=41 ([1^18, 254, 1270] = 2·127 と 2·5·127、非ペア)。
γ = δ のとき coker(C_q) ≅ (Z/γ)²。
q=47 は SNF 計算未実施だが corank mod 17 = corank mod 97 = 2 で
γ = δ = 1649 (=17·97) と整合 (cprime_core_q47.json)。
q=53 も SNF 計算未実施だが corank mod 7 = 1, mod 17 = 2,
mod 1297 = 2 で [1^25, 22049, 7·22049] 型 (γ ≠ δ・q=29/41 と同じ
非ペア型) と整合 (cprime_core_q53.json)。

## 重要な負の結果とその限界 (heuristic、過大主張の防止)

「det の奇数部が平方」は小サイズのランダム ±1 行列でも高頻度で起こる:
n=6: 110/117 (94.0%)、n=8: 126/143 (88.1%)、n=10: 132/177 (74.6%)
(300 サンプル中の非特異サンプルが分母、seed=20261224、blocks_all.json)。
ただしこの高率は **maxdet アーティファクト** である: m=n−1 が小さいとき
|det C| ≤ maxdet(m) (m=4: 3, m=5: 5) しか取れず、奇数部はほぼ 1 に限られる。
m=4 では完全列挙で厳密に確定する: 65536 個中非特異 22560、
det 分布 {±1: 10020, ±2: 1200, ±3: 60}、奇数部 {1: 22440, 3: 120}、
P(奇数部平方 | 非特異) = 22440/22560 = 0.994681 (exact)。
サイズ相当の再測定 (mc_sizematched.json、300 サンプル/点、非特異分母):
m1 基準線は n=6,8,10,12,14,16,18,20,21,22 で
94.0%, 88.1%, 74.6%, 56.4%, 36.1%, 21.4%, 12.8%, 8.1%, 2.7%, 2.7%
と単調減衰する。ランダム ±1 の奇数部の中央値は n=20..22 で 2^9..2^10
(300 サンプルの最大も 2^16 未満) であり、「奇数部は巨大で平方確率 ≈0」
という heuristic は誤りで、実際は数 % 台である。
E_q の平方奇数部をサイズ相当 (h=(q+1)/2) で見ると:
q=19 (h=10, 9=3²): 基準線 74.6% (特殊でない)、
q=31 (h=16, 97²): 基準線 21.4%、q=37 (h=19, 571²): ≈10%
(n=18: 12.8% と n=20: 8.1% の間)、
q=43 (h=22, 1059²): 基準線 2.7%、かつ 1059² ≈ 2^20.1 はランダム
300 サンプルの奇数部最大 (2^16 未満) を超える。
q=47 (h=24, 1649² ≈ 2^21.6): 基準線 2.7% (n=22) 以下で、奇数部は
ランダム最大をさらに超える (0630z 追加分)。
→ q≥31 の平方ヒットはサイズ相当基準線に対して濃度が高く、特に q=43,47 は
構造の強い証拠。ただし E_q 族は決定論的でサンプルではないため、
MC 基準線との比較は heuristic であり有意性検定は適用しない。

E_q に確実に特殊なのは 2 進側: dim ker B = 0 は q=3..53 の 15 素数中 12
(例外 q=11,17,41 は全て dim 2・q=47,53 は 3|h にもかかわらず 0)。
ランダム 0/1 行列の基準線は
P(det C 奇数) = P(F_2 非特異) = ∏_{i=1..m}(1−2^{−i})
(m=19 で ≈0.289) と厳密に与えられ、m=4 の完全列挙で
20160 = ∏(2^4−2^{i−1}) と検証済み。約 29% 基準線に対し E_q は 80%。
det C_q の極端な小ささ (q=37 で 0/1 Hadamard 型上界より 13.3 桁小) も
特殊構造のままである。

## 限界・未解決

- det C_q の一般公式は未確定 (97, 571, 1649 = 17·97, 22049 = 17·1297
  などのパターン。97 は q=29,47 に、17 は q=47,53 に現れる。
  q=13,29,41,53 は「単一小素数因子 × 平方」形 (3, 5, 5, 7))。
- dim ker B の一般則は未解決。影例外は {11, 17, 41} (q ≤ 53)。
  q=47 (h=24), q=53 (h=27) は 3|h だが dim ker B = 0
  (3|h 不十分性は 5 例: 23, 29, 47, 53 + q=23,29 で既知)。
  次の 3|h テストは q=59 (h=30), q=71 (h=36)。
- サイズ相当基準線との比較は heuristic。基準線自体の有限サンプル
  (300/点) を増やすこと、q=47/53 の SNF 直接計算が次の検証。
