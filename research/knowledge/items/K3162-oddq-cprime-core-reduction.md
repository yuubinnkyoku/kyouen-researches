---
id: K3162
title: C'行列E_qの0/1コア還元 (Lemma CR) — det E = ±2^(h-1) det C (proved)、dim ker B ≤ v2(det C) (等号は q≤53 で計算・q=59 で最初の反例 4≠6・q=83 で非自明復帰 2=2・q=89 で 6≠8。影例外 {11,17,41,59,83,89}・U1 有限証明書 q≤89 全 23 素数完成)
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
    note: "U1 (det E_q != 0 の全称証明) は det C_q != 0 と同値。det C_q の値 q<=59 を計算"
  - type: related
    target: K3139
    note: "E の成分は chi_q(明示的 GF(q)* 元) なので C も 0/1 ながら文字論的に定義される"
  - type: related
    target: K3114
    note: "影例外 q=11,17,41,59 ⟺ ker B ≠ 0 (q=59 は 0830z・dim 4)"
  - type: related
    target: K3175
    note: "q=47/53 の抽出 (0630z キット・GF4Lite低メモリfield) は本項目の残課題を解消。det C_47 = 1649², det C_53 = 7·17²·1297²、dim ker B = 0 (両方)"
  - type: related
    target: K3177
    note: "q=59 の抽出 (0830z キット・GF4Lite2 3点低メモリスタック)。det C_59 = 35800² (完全平方)、dim ker B = 4 ≠ v2(det C) = 6 — CR3 等式の E_q 族での最初の反例。不等式 dim ker B ≤ v2(det C) は q=59 でも成立"
  - type: related
    target: K3178
    note: "SNF(M'_q) 完全表 (0930z)。q=59 は SNF = [1^26,2,2,17900,17900] で CR3 ギャップの正体は e2=[1,1,2,2]。正しい一般関係の候補は CR3-K 予想 (dim ker B=2k ⟹ v2(det C)=k(k+1))。q=61 行も追加 (dim ker B=0・v2=0)"
  - type: related
    target: K3198
    note: "q=71 の抽出 (1550z・lite3/fast3 スタック)。det C_71 = 658825² = (5²·19²·73)²・dim ker B = 0 で CR3 等式は q=61・71 で復帰。SNF(C_71) = [1^31, 95, 95, 6935, 6935] で非単元不変因子 4 個・(a,a,ab,ab) 型 (q=59 と同型・γ=δ ペアが 2 レベルで保存)"
  - type: related
    target: K3203
    note: "q=83 の抽出 (1730z・stack4 最小構成)。det C_83 = 4622783804356 = 2150066² = (2·251·4283)² (完全平方)・dim ker B = 2 で CR3 等式は 2 = 2 と非自明復帰 (q=59 の 4≠6 を経て 2 例目の非自明データ点)。影例外は {11,17,41,59,83} に拡大。U1 有限証明書は q ≤ 83 の全 20 抽出素数で成立 (残穴 73, 79 → 1850z に抽出され完了、K3205)"
  - type: related
    target: K3205
    note: "q=73/79 の抽出 (1850z・stack4最小構成・U1 の残穴を穴埋め)。det C_73 = 154128346707 = 3·226663² (非平方・SNF = [1^35, 226663, 3·226663] で比 3 は初例), det C_79 = −269177278264129 = −16406623² = −(257·63839)² (符号除き完全平方・平方クラブに 79 加入), dim ker B = 0 (両方・3∤h で E3K 必要条件から自明), CR3 は 0 = 0。U1 有限証明書は q ≤ 83 の全 22 素数で完成 (残穴なし)"
  - type: related
    target: K3206
    note: "q=89 の抽出 (1730z fastlane・fast5 スタック)。det C_89 = 41870839749152000 = 2^8·5^3·71^2·16111^2 (非平方・5^3 のため。平方クラブ {3,5,7,11,17,19,23,31,37,43,47,59,67,71,79,83} 不変・非平方 {13,29,41,53,61,73,89})。dim ker B = 6 (6 番目の影例外・初の k=3) で CR3 等式は 6 ≠ 8 (2 例目の非自明不一致)。det E = −2^52·5^3·71^2·16111^2 = −2^44·det C で **U1 有限証明書は q ≤ 89 の全 23 奇素数で完成** (1850z の 73/79 + 本項目の 89)。v2(det C) − dim ker B = 2 で旧「gap ∈ {0,2}」予想は k=3 で生存 (CR3-K の方こそ k=3 で反例・K3178)"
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
  - path: research/experiments/oddq-neginv-q59-0830z-20261224/outputs/cprime_core_q59.json
    role: data
    note: "q=59 抽出結果 (0830z・GF4Lite2): det E = 2^35·5^4·179², det C = 2^6·5^4·179² = 35800² (完全平方), dim ker B = 4, CR3 = False (4 ≠ 6), corank mod 5/179 各 2"
  - path: research/experiments/oddq-neginv-q59-0830z-20261224/scripts/extract_q59.py
    role: verifier
    note: "q=59 抽出ドライバ (GF4Lite2・tuple化line_set・pt2lines参照共有の3点低メモリスタック・0400zパイプラインを変更なしで実行)"
  - path: research/experiments/oddq-snf-wlaw-0930z-20261224/outputs/snf2_all.json
    role: data
    note: "SNF(M'_q) 完全表 (0930z・q=3..61 全17素数): nonunit_snf・e2・gap・detC・素因数分解"
  - path: research/experiments/oddq-snf-wlaw-0930z-20261224/scripts/snf_table.py
    role: verifier
    note: "SNF(M'_q) 計算 (M' 構成・整数SNF・e2・gap、q≤43 は snf_core.json と全件一致)"
  - path: research/experiments/oddq-snf-wlaw-0930z-20261224/outputs/cprime_core_q61.json
    role: data
    note: "q=61 抽出結果 (0930z・extract_q59.py 61): det E = −92596321994670080, det C = 5·4153², dim ker B = 0, CR3 = True, 抽出 2120s・peak RSS 919MB"
  - path: research/experiments/oddq-q71-sectors-1550z-20261224/outputs/cprime_core_q71.json
    role: data
    note: "q=71 抽出結果 (1550z・lite3/fast3): det E = −2^35·658825², det C = 658825² = (5²·19²·73)², dim ker B = 0, CR3 = True, 抽出 310s・peak RSS 698MB"
  - path: research/experiments/oddq-q71-sectors-1550z-20261224/outputs/cprime_core_q67.json
    role: data
    note: "q=67 抽出結果 (1550z・lite3/fast3・223s・peak RSS 550MB): det E = −2^33·3262569², det C = 3262569² = (3·271·4013)² (完全平方), dim ker B = 0 (67 ≡ 1 mod 6 で 3∤h=34・E3K 必要条件から自明), CR3 = True"
  - path: research/experiments/oddq-q71-sectors-1550z-20261224/outputs/snf_Mp_q71.json
    role: data
    note: "SNF(M'_71) = [1^31, 95, 95, 6935, 6935] (1550z・2実装一致、95=5·19, 6935=5·19·73、全不変因子が奇数)"
  - path: research/experiments/oddq-q83-stack4-1730z-20261224/outputs/cprime_core_q83.json
    role: data
    note: "q=83 抽出結果 (1730z・stack4 最小構成 510s・peak 818MB): det E = 2^43·1075033², det C = 2150066² = (2·251·4283)² (完全平方), dim ker B = 2, CR3 = True (2 = 2・非自明復帰), corank mod 2/251/4283 各 2"
  - path: research/experiments/oddq-u1-holes-1850z-20261224/outputs/cprime_core_q73.json
    role: data
    note: "q=73 抽出結果 (1850z・stack4 最小構成 279s・peak 522MB): det E = 10591619335889828708352, det C = 154128346707 = 3·226663², dim ker B = 0, CR3 = True (0 = 0), h = 37・ncls = 74 (3∤h)"
  - path: research/experiments/oddq-q89-fast5-1730z-20261224/outputs/cprime_core_q89.json
    role: data
    note: "q=89 抽出結果 (1730z fastlane・fast5 スタック 601.5s・peak 877MB): det E = −736599602703010544570335232000 = −2^52·5^3·71^2·16111^2, det C = 41870839749152000 = 2^8·5^3·71^2·16111^2 (非平方), dim ker B = 6, CR3 = False (6 ≠ 8), corank mod 5/71/16111 各 2"
  - path: research/experiments/oddq-q89-fast5-1730z-20261224/outputs/q89_post.json
    role: data
    note: "q=89 全構造検定 (P-A..P-L): SNF(C)=SNF(M') nonunit [2,2,2,2,22877620,114388100]・e2=[1,1,1,1,2,2]・CR3-K 反例・15 原子×3・トリプル 0・GF(2) P2 反例・TS1/TS3 反例・SECTOR-IND GF(2) 定式化は生存"
  - path: research/experiments/oddq-u1-holes-1850z-20261224/outputs/cprime_core_q79.json
    role: data
    note: "q=79 抽出結果 (1850z・stack4 最小構成 383s・peak 682MB): det E = −147981773692252890230423552, det C = −269177278264129 = −16406623² = −(257·63839)² (符号除き完全平方), dim ker B = 0, CR3 = True (0 = 0), h = 40・ncls = 80 (3∤h)"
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
  (h−1) + dim ker2 B(M)) から **dim ker2 B(E) ≤ v2(det C)**
  (q=59 でも 4 ≤ 6 で成立)。
- (computed、q ≤ 53 で等号・**q=59 で最初の反例**) 
  **dim ker2 B(E) = v2(det C)** は q ≤ 53 の全 15 素数で成立したが
  q=59 で dim ker B = 4 ≠ v2(det C) = 6 と崩れた
  (cprime_core_q59.json・CR3=False)。一般の ±1 行列では偽に
  なりうる (例: M' = diag(4,1) 相当で v2 > dim ker) ため、
  E_q 族の等号も有限検証であり全称主張ではない (この記述は
  q=59 以前から正しかった)。差 v2(det C) − dim ker B は
  q ≤ 53 で 0、q=59 で 2。
- (proved) U1 (全奇素数 q で det E_q ≠ 0) ⟺ 各 q で det C_q ≠ 0。
  (computed) U1 有限証明書: q ≤ 89 の全 23 奇素数で det E_q ≠ 0 を
  抽出で確認 (1850z に残穴 73, 79 を抽出し、1730z fastlane が q=89 を
  抽出して完了・全 23 素数
  3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89)。
- (computed) 影例外 (q=11,17,41,59,83,89) ⟺ ker B ≠ 0 (観測では
  v2(det C) ∈ {0, 2, 6, 8} で dim ker B ∈ {0, 2, 4, 6} — v2(det C) は
  dim ker B と同じ偶数性を持つが等しくはない。q=89 は初の k=3
  (dim 6) で mod-24 陽性 89 ≡ 17 の 2 回連続的中)。

## 有限データ (computed, q ≤ 83)

det C_q = 1, 1, 1, −4, −3, 4, −9, 49, −125, 9409(=97²), 326041(=571²),
322580 (=2²·5·127²), −1121481 (=−1059² = −(3·353)²),
2719201 (=1649² = 17²·97²), 3403108807 (=7·17²·1297² = 7·22049²),
1281640000 (=2^6·5^4·179² = **35800²・完全平方**)、
86237045 (=5·4153²・非平方)、
10644356479761 (=3262569² = (3·271·4013)²・完全平方)、
434050380625 (=658825² = (5²·19²·73)²・完全平方)、
4622783804356 (=2150066² = (2·251·4283)²・完全平方)、
154128346707 (=3·226663²・非平方)、
−269177278264129 (=−16406623² = −(257·63839)²・符号除き完全平方)、
41870839749152000 (=2^8·5^3·71^2·16111^2・非平方)
(q = 3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89)。
dim ker B = v2(det C) は q ≤ 53 で成立、**q=59 で反例 (4 ≠ 6)**、
q=61・67・71・73・79 では 0 = 0 で (自明) 復帰、**q=83 では 2 = 2 で
非自明復帰**、**q=89 では 6 ≠ 8 (2 例目の非自明不一致・k=3)**
(core_all.json・cprime_core_q47/53/59/61/67/71/83/89.json)。
det E = ±2^(h-1) det C も全 q ≤ 89 で厳密に成立 (CR2)。
v2(det E) = (h−1) + v2(det C) (q ≤ 89)、Lemma SNF 不等式
v2(det E) ≥ (h−1) + dim ker B は q=59 で初めて厳密不等号
(35 ≥ 33)。

SNF(C_q) = [1^(n-2), γ, δ] (n = h-1) で最後の 2 因数以外は全て 1
(2 種の独立 SNF 実装で一致、snf_core.json)。γ = δ は
q = 5,7,11,17,19,23,31,37,43,79,83 (q=43 は [1^19, 1059, 1059]・
q=79 は [1^38, 16406623, 16406623] (16406623 = 257·63839)・
q=83 は [1^39, 2150066, 2150066]・corank-profile 法で厳密決定)、
例外は q=13 ([1^5, 3])、q=29 ([1^12, 5, 25])、
q=41 ([1^18, 254, 1270] = 2·127 と 2·5·127、非ペア)、
q=73 ([1^35, 226663, 679989] = 226663 と 3·226663・非ペア、
比 3 は初例 — q=29/41/61 は比 5、q=53 は比 7)。
γ = δ のとき coker(C_q) ≅ (Z/γ)²。
q=47 は SNF 計算未実施だが corank mod 17 = corank mod 97 = 2 で
γ = δ = 1649 (=17·97) と整合 (cprime_core_q47.json)。
q=53 も SNF 計算未実施だが corank mod 7 = 1, mod 17 = 2,
mod 1297 = 2 で [1^25, 22049, 7·22049] 型 (γ ≠ δ・q=29/41 と同じ
非ペア型) と整合 (cprime_core_q53.json)。
**q=59 の SNF 直接計算 (0930z・K3178)**: SNF(M'_59) =
[1^26, 2, 2, 17900, 17900] (17900 = 4·4475・E_q 族で初の 4 整除
不変因子)。2進部分の指数は e2 = [1,1,2,2] で、dim ker B = 4 =
偶数不変因子の個数 (SNF 理論・proved)、gap = 2 = Σ(e_i−1) として
CR3 ギャップ (4 ≠ 6) は完全に説明された。γ=δ (奇数部 4475) も確定。
**q=61 (0930z)**: SNF = [1^29, 4153, 20765] (20765 = 5·4153・
q=29/41/53 と同じ「単一小素数×平方」型)。dim ker B = 0 = v2(det C)
(CR3 を q=61 に拡大)。
**q=89 (1730z fastlane・K3206)**: SNF(C) = SNF(M') nonunit
[2,2,2,2,22877620,114388100] (22877620 = 2^2·5·71·16111・
114388100 = 5·22877620・(a,5a) 型は q=29/41/61 と同型・
偶数不変因子 6 個で e2 = [1,1,1,1,2,2])。dim ker B = 6 = 偶数
不変因子の個数 (SNF 理論どおり)・gap = 2 = Σ(e_i−1)。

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
q=59 (h=30, 4475² ≈ 2^25.2): 基準線 2.7% (n=22) 以下・奇数部は
さらに大きい (0830z 追加分。ここでは det C 全体が完全平方 35800²)。
q=83 (h=42, 1075033² = (251·4283)² ≈ 2^40.0): 基準線・ランダム最大を
さらに大きく超える (1730z 追加分。det C 全体も完全平方 2150066²)。
→ q≥31 の平方ヒットはサイズ相当基準線に対して濃度が高く、特に q=43,47,59 は
構造の強い証拠。ただし E_q 族は決定論的でサンプルではないため、
MC 基準線との比較は heuristic であり有意性検定は適用しない。

E_q に確実に特殊なのは 2 進側: dim ker B = 0 は q=3..59 の 16 素数中 12
(例外 q=11,17,41 は dim 2、q=59 は dim 4・q=47,53 は 3|h にもかかわらず 0)。
ランダム 0/1 行列の基準線は
P(det C 奇数) = P(F_2 非特異) = ∏_{i=1..m}(1−2^{−i})
(m=19 で ≈0.289) と厳密に与えられ、m=4 の完全列挙で
20160 = ∏(2^4−2^{i−1}) と検証済み。約 29% 基準線に対し E_q は 75%。
det C_q の極端な小ささ (q=37 で 0/1 Hadamard 型上界より 13.3 桁小) も
特殊構造のままである。

## 限界・未解決

- det C_q の一般公式は未確定 (97, 571, 1649 = 17·97, 22049 = 17·1297,
  4475 = 5²·179, 3262569 = 3·271·4013 などのパターン。97 は q=29,47 に、
  17 は q=47,53 に、179 は q=59 に、271 と 4013 は q=67 に、
  251 と 4283 は q=83 に現れる。
  q=13,29,41,53 は「単一小素数因子 × 平方」形 (3, 5, 5, 7)、
  q=59,67,71,83 は完全平方)。q=83 の追加で U1 有限証明書 (det E ≠ 0) は
  q ≤ 89 の全 23 奇素数で成立 (1850z が 73/79 を・1730z fastlane が
  89 を抽出し完了・残穴なし)。
- dim ker B の一般則は未解決。影例外は {11, 17, 41, 59, 83, 89}
  (q ≤ 89)。**CR3 等式 dim ker B = v2(det C) は q=59 と q=89 で反例**。
  **CR3-K 予想 (K3178: dim ker B = 2k ⟹ v2(det C) = k(k+1)・
  e2 = [1,1,..,k,k]) も q=89 (k=3) で反例**: 実測 v2 = 8 ≠ 12・
  gap = 2 ≠ 6・e2 = [1,1,1,1,2,2] ≠ [1,1,2,2,3,3] (K3206)。
  1850z が gap∈{0,2} を置き換えて導入した CR3-K だが、**旧
  「v2(det C) − dim ker B ∈ {0, 2}」予想の方が k=3 で生存**
  (q=89 で 8−6 = 2。k=1: 0・k=2: 2・k=3: 2)。正しい一般式は
  未解決 (候補: v2 = 2k + 2·[k≥2]・e2 系列 [1,1] → [1,1,2,2] →
  [1,1,1,1,2,2])。E3K 予想 (K3163) の dim ker B = 2k は q=89 で
  的中 (6 = 2·3)。
- q=83 (h=42, 3|h) は抽出済み (1730z・stack4 最小構成・K3203):
  dim ker B = 2・det C = 2150066² で E3K・CR3-K の k=1 予測が的中
  (mod-24 最初の陽性前向き予測 83 ≡ 11 mod 24 も的中)。
- q=89 (h=45, 3|h) は抽出済み (1730z fastlane・fast5 スタック・K3206):
  stack4 では OOM (1850z も 19:18:38Z に OOM) したが転置完全廃止
  (key2li 線復元) で 601.5s・peak 877MB に解消。
  dim ker B = 6 (k=3・mod-24 陽性 89 ≡ 17 の 2 回連続的中)。
  **CR3-K と E3K 原子式は k=3 で反例** (K3206)。次のターゲットは
  k=4 (q=107・107 ≡ 11 mod 24・h=54) だが 26-bit pack は q=97 で
  不可のため pack 拡張が必要。
- サイズ相当基準線との比較は heuristic。基準線自体の有限サンプル
  (300/点) を増やすこと。
