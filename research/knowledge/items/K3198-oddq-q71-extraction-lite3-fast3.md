---
id: K3198
title: "q=71 抽出 (lite3/fast3 スタック): dim ker B(E_71) = 0・det C_71 = 658825² = (5²·19²·73)²・SNF(M'_71) = [1^31, 95, 95, 6935, 6935] (computed)。E3K の k=0 予測と mod-24 ヒューリスティックの陰性予測 (71 ≡ 23 mod 24) が両方的中し、影例外は q ≤ 71 で {11, 17, 41, 59} のまま。抽出は frob テーブル廃止 (遅延評価) + RREF 線 dedup + CSR 化の lite3/fast3 スタックで 310s・peak 698MB (q=61 旧スタック 2120s・919MB)"
kind: proposition
status: computed
topics: oddq, cprime, shadow, linear-algebra, determinant, smith-normal-form, memory-optimization
aliases: [q71 extraction, lite3/fast3 stack, det C_71]
relations:
  - type: related
    target: K3162
    note: "det C 表に q=71 行を追加 (658825²・完全平方・dim ker B = 0 で CR3 等式 0=0 が復帰)。平方クラブ {3,5,7,11,17,19,23,31,37,43,47,59} に 71 加入・非平方 {13,29,41,53,61} のまま。K3162 の残課題「q=71 抽出 (旧スタックではメモリ超過見込み)」を lite3/fast3 スタックで解消"
  - type: related
    target: K3163
    note: "E3K 予想の q=71 データ点: h=36, 3|h だが dim ker B = 0 (k=0)。3|h 不十分性の 6 例目 (q=23,29,47,53,71 および q=5)"
  - type: related
    target: K3178
    note: "SNF(M'_q) 表に q=71 行を追加: [1^31, 95, 95, 6935, 6935] (95=5·19, 6935=5·19·73・2 実装一致)。e2 = [] (全不変因子が奇数) で CR3-K の k=0 予測と整合。(a,a,ab,ab) 型は q=59 [2,2,17900,17900] と同型"
  - type: related
    target: K3175
    note: "q=47/53 抽出 (0630z・GF4Lite) から続く低メモリ抽出スタック系譜の第 4 世代 (GF4Lite → GF4Lite2 3-fix → lite3/fast3)"
  - type: related
    target: K3203
    note: "q=83 抽出 (1730z・stack4 最小構成 = lite3/fast3 の上に GF4 シングルトン + log/alog 26-bit pack を載せた第 5 世代・fast3 幾何は変更なし)。q=83 は lite3/fast3 では OOM だった残課題を解消 (510s・peak 818MB・memcg 1040MB 内)。全数値は reset で喪失した 1630z 元抽出の Knowledge 記録と完全一致"
artifacts:
  - path: research/experiments/oddq-q71-sectors-1550z-20261224/scripts/gf4_lite3.py
    role: verifier
    note: "GF4Lite3: frob1/frob2 テーブル (各 q^4 エントリ・−203MB) を LazyFrob インデックス算術に置換。log/alog ウォークは GF4Lite2 と同一コード"
  - path: research/experiments/oddq-q71-sectors-1550z-20261224/scripts/build_geometry_fast3.py
    role: verifier
    note: "線 dedup を GF(q)-RREF (2×4 生成行列・一意キー) に、line_list/point_lines を CSR 化。実装中に RREF の 2 バグ (非標準ピボット順序で線あたり 2 キー生成・既使用行の再選択) を発見・修正"
  - path: research/experiments/oddq-q71-sectors-1550z-20261224/scripts/extract_q71.py
    role: verifier
    note: "q ≥ 71 抽出ドライバ (lite3+fast3+lowmem structure をインストール後、0400z パイプラインを変更なし実行・RSS モニタ付き)"
  - path: research/experiments/oddq-q71-sectors-1550z-20261224/scripts/verify_stack3.py
    role: verifier
    note: "スタック等価検証: V1 場テーブル (log/alog/frob 全要素一致 q=7,11,13,19)・V2 幾何深比較 (q=7,11,13)・V3 フルパイプライン抽出 JSON 深一致 (q=11,13,19) ALL PASS"
  - path: research/experiments/oddq-q71-sectors-1550z-20261224/scripts/analyze_q71_post.py
    role: verifier
    note: "q=71 post 解析 (det F 適否・SNF 2 実装・ker 構造の一般化 (dim 2k, k≤2) 解析)"
  - path: research/experiments/oddq-q71-sectors-1550z-20261224/outputs/cprime_data_q71.json
    role: data
    note: "q=71 抽出データ (h=36, 36 asym rows, 1260 sec entries)"
  - path: research/experiments/oddq-q71-sectors-1550z-20261224/outputs/cprime_core_q71.json
    role: data
    note: "q=71 解析結果: dim ker B = 0, det E = −2^35·658825², det C = 658825², CR3 = True, 抽出 310s・peak 698MB"
  - path: research/experiments/oddq-q71-sectors-1550z-20261224/outputs/snf_Mp_q71.json
    role: data
    note: "SNF(M'_71) = [1^31, 95, 95, 6935, 6935] (2 実装一致・det M' = −658825²)"
  - path: research/experiments/oddq-q83-stack4-1730z-20261224/scripts/gf4_lite4.py
    role: verifier
    note: "stack4 最小構成の場レイヤー (1730z): GF4Singleton (per-q キャッシュで 0400z パイプラインの GF4(q) 2 回構築を 1 化・−380MB/−165s) + Packed26 (log/alog を 26-bit pack・4 エントリ = 13 byte・q ≤ 97 で有効・−71MB)。ウォークは lite3 と同一の array('i') in-place・パックは後置の 2 パス構築"
  - path: research/experiments/oddq-q83-stack4-1730z-20261224/scripts/extract_q83.py
    role: verifier
    note: "q=83 抽出ドライバ (lite4 + fast3 変更なし + lowmem・510s・peak 818MB)"
  - path: research/experiments/oddq-q83-stack4-1730z-20261224/scripts/verify_stack4.py
    role: verifier
    note: "stack4 等価検証: V0 Packed26 単体・V1 場テーブル全要素一致 (GF4Lite2 実 frob テーブルと・q=7,11,13,19)・V1s シングルトン同一性・V3 フルパイプライン抽出 JSON 深一致 (出版済み lite3/fast3 スタックと q=11,13,19) ALL PASS"
date: 2026-12-24
---

# q=71 抽出 (lite3/fast3 スタック)

## 数値結果 (computed、単一抽出 + 2 実装 SNF 突合せ)

- **dim ker2 B(E_71) = 0** (gf2_kernel 直接計算)。影例外は
  q ≤ 71 で {11, 17, 41, 59} のまま。
- det E = −14913857516805816320000 = −2^35 · 658825²、
  **det C = 434050380625 = 658825² = (5²·19²·73)²** (完全平方)。
  det E = ±2^(h−1) det C (CR2) 厳密成立 (h−1 = 35)。
- CR3 等式 dim ker B = v2(det C): 0 = 0 (成立。q=59 の 4≠6 を除く
  q ≤ 71 で等式)。CR3-K 予想 (K3178) の k=0 データ点。
- **SNF(M'_71) = [1^31, 95, 95, 6935, 6935]**
  (95 = 5·19、6935 = 5·19·73、整数 SNF と Fraction SNF の 2 実装で
  一致、不変因子積 = |det M'| = 658825² ✓)。
  det C が奇数なので M' の不変因子は全て奇数 (e2 = []、gap = 0)。
  4 非単元不変因子は q=59 [2,2,17900,17900] と同じ
  **(a, a, ab, ab) 型** (a=95, b=73)。γ=δ ペア構造が 2 レベルで保存。
- det F (odd-full) は非適用 (h = 36 偶数。cprime_full は h 奇数のみ)。

## 予想との突合せ

- **E3K (K3163)**: h = 36 で 3|h、k ∈ {0,1,...} のうち **k=0 が的中**
  (3|h 不十分性の 6 例目)。
- **mod-24 ヒューリスティック** (影例外 ≡ 11 or 17 mod 24):
  71 ≡ 23 (mod 24) → dim 0 予測が**的中** (陰性予測の追加確認)。
  次の陽性候補は q=83 (≡11)、q=89 (≡17)。
- **CR3-K (K3178)**: k=0 ⟹ v2(det C) = 0 ✓。

## lite3/fast3 スタック (工学、再現性)

| 世代 | スタック | 実績 |
|---|---|---|
| 0630z | GF4Lite | q=47/53 |
| 0830z | GF4Lite2 3-fix | q=59 (919MB), q=61 (2120s・919MB) |
| 1550z | lite3/fast3 | **q=71 (310s・698MB)** |
| 1730z | stack4 最小 (lite4) | **q=83 (510s・818MB)** |

変更点: (1) frob1/frob2 テーブル廃止 (LazyFrob・−203MB)、
(2) 線 dedup を GF(q)-RREF に変更 (線 = 2 次元部分空間の射影化、
RREF は一意なので正しいキー、挿入順は fast2 と同一)、
(3) line_list/point_lines の CSR 化。
実装中に発見した RREF の 2 バグ: (a) 行交換なしの RREF はピボット
順序が非標準になり同一線から 2 キーを生成 (L=800≠400 で検出)、
(b) ピボット探索が既使用行を再選択し得る (標準 RREF に修正)。
等価性は V1 (場テーブル全要素一致)・V2 (幾何深比較)・
V3 (フルパイプライン抽出 JSON 深一致) で検証済み。

## q=83 の見通し (解消済み・K3203)

q=83 (mod-24 最初の陽性予測・E3K は k ∈ {1,2} を許容) は
lite3/fast3 では配列 380MB + 幾何 ~550MB + sec transients で
memcg 1040MB を超える見込みだった (上記のとおり OOM)。
**stack4 最小構成** (GF4 シングルトン −380MB/−165s +
log/alog 26-bit pack −71MB・fast3 幾何は変更なし) で
**510s・peak 818MB で抽出に成功** (1730z・K3203)。
dim ker B = 2 (k=1 的中)・det C = 2150066²・全数値は reset で
喪失した 1630z 元抽出の Knowledge 記録と完全一致
(決定論的パイプラインの cross-reset 再現)。
並走する 1630z 継続セッションが同レシピの独立実装
(oddq-q83-stack4-1630z-20261224) で抽出を実施中。
次の q=89 は stack4 最小構成でも見積もり peak ~1.0-1.1GB で
危険域 (point_lines 遅延化 = フル stack4 が必要になる見込み)。

## 限界

- q=71 は単一抽出 (決定論的パイプライン・V3 で旧スタックと
  深一致検証済みとはいえ、独立実装による再抽出は未実施)。
  q=83 は 1630z 元抽出 (アーティファクト喪失・Knowledge 記録)
  と 1730z 再抽出の完全一致に加え、並走セッションの
  独立実装による抽出が進行中で多重に覆われている。
- dim ker B = 0 の一般則は未解決 (E3K・mod-24 は予想のまま)。
- det C_q の一般公式は未確定 (71 では 73 = q+2 と 19 が新規出現・
  83 では 251 と 4283 が新規出現)。
