---
id: K3205
title: "q=73/79 抽出 (U1 の残穴を穴埋め・q ≤ 83 全 22 素数で U1 有限証明書完成): ともに dim ker B = 0 (3∤h・mod-24 陰性クラス 73≡1, 79≡7 の的中)・det C_73 = 3·226663² (非平方・SNF = [1^35, 226663, 679989] で γ:δ = 1:3 は初例)・det C_79 = −16406623² = −(257·63839)² (符号除き完全平方・平方クラブに 79 加入)・DIVISOR-ORBIT は ncls=74/80 の全真因数で pass・スコープ確定: TAU-SPLIT・GF(2) 汎関数・SI1b は 3|ncls 現象 (67/73/79 で typ()-分割版は False・SI0 は有効) (computed)"
kind: proposition
status: computed
topics: oddq, cprime, shadow, linear-algebra, determinant, smith-normal-form, sector, divisor-orbit
aliases: [q73 q79 extraction, U1 certificate completion, ncls scope]
relations:
  - type: related
    target: K3162
    note: "det C 表に q=73/79 行を追加。U1 有限証明書 (det E_q ≠ 0) は残穴 73, 79 の抽出で q ≤ 83 全 22 素数で完成。CR3 は両方 0 = 0 (det C は奇数)"
  - type: related
    target: K3163
    note: "q=73 (h=37)・q=79 (h=40) は 3∤h (q≡1 mod 6 では常に 3∤h = (q+1)/2) で dim ker B = 0 は E3K 必要条件から自明 (q=67 と同じ)。影例外 {11,17,41,59,83} は q ≤ 83 で確定"
  - type: related
    target: K3178
    note: "SNF(M'_q) 表に q=73/79 行を追加し全 22 素数で完成。q=73 は [1^35, 226663, 679989] (非ペア・比 3 は初例)、q=79 は [1^38, 16406623, 16406623] (γ=δ)。両方 e2 = []・gap = 0"
  - type: related
    target: K3201
    note: "SECTOR-IND のスコープ情報: SI0 (GF(2) matvec) は 3∤ncls 素数でも dim 0 証明書として有効 (67/73/79 で False = 不在と整合) だが SI1b (mod-4 行和 ≡ 2) は 3∤ncls では False — SI1b の正当性は 3|ncls の零和構造に依存"
  - type: related
    target: K3202
    note: "TAU-SPLIT・GF(2) P1/P2/P3 は 3|ncls 現象であることが境界データで確定 (67/73/79 で typ()-分割版は False・G1 pinned S は 67/79 では成立するが 73 では False)。3|h 素数では従来どおり ALL PASS"
  - type: related
    target: K3204
    note: "DIVISOR-ORBIT-ZEROSUM (proved 全称) の抽出データ検証を q≡1 mod 6 素数で初めて実施: q=73 (ncls=74) pass={1,2,37}・q=79 (ncls=80) pass={1,2,4,5,8,10,16,20,40}・ともに converse OK"
  - type: related
    target: K3203
    note: "同じ stack4 最小構成 (1730z 出版・sha256 byte-exact) での抽出。q=73 は 279s/peak 522MB・q=79 は 383s/peak 682MB (q=83 の 510s/818MB と整合するスケーリング)"
artifacts:
  - path: research/experiments/oddq-u1-holes-1850z-20261224/scripts/extract_q83.py
    role: verifier
    note: "抽出ドライバ (1730z 出版の byte-exact 同一ファイル・sha256 照合済み。引数で q を取り 73/79/89 にそのまま使用)"
  - path: research/experiments/oddq-u1-holes-1850z-20261224/scripts/analyze_q_post.py
    role: verifier
    note: "analyze_q83_post.py の q パラメータ化版 (1850z): (a) q を argv に取る・ファイル名を parametrized、(b) ker_analysis の ncls ハードコード (q+1) を D[ncls] に修正 — q≡5 mod 6 では ncls = q+1 なので既存結果に影響なし、(c) dim 0 の atoms_all 出力ガード追加 (q=67/71 では未実行だった分岐)"
  - path: research/experiments/oddq-u1-holes-1850z-20261224/scripts/divisor_orbits_q_data.py
    role: verifier
    note: "divisor_orbits_q83_data.py の q パラメータ化版 (1850z)。抽出データから divisor_orbits.sweep を直接実行"
  - path: research/experiments/oddq-u1-holes-1850z-20261224/scripts/check_sector_ind_v2.py
    role: verifier
    note: "SI 検定の拡張版 (1850z): QS に 67/73/79 (および 89 予定) を追加し、SI_iff_dim_all (全素数で dim>0 ⟺ SI0) を追加。欠損データファイルは skip"
  - path: research/experiments/oddq-u1-holes-1850z-20261224/scripts/check_tau_split_v2.py
    role: verifier
    note: "TS 検定の拡張版 (1850z): 3|h 素数で ALL PASS・3∤ncls 素数 (67/73/79) の結果は boundary_3ncls_primes セクションに記録 (スコープデータ)"
  - path: research/experiments/oddq-u1-holes-1850z-20261224/scripts/probe_gf2_functionals_v2.py
    role: verifier
    note: "GF(2) 汎関数の拡張版 (1850z): G0-G5 は 3|h 素数で ALL PASS・境界データ記録付き"
  - path: research/experiments/oddq-u1-holes-1850z-20261224/outputs/cprime_core_q73.json
    role: data
    note: "q=73: dim ker B = 0・det E = 10591619335889828708352 ≠ 0・det C = 154128346707・CR3 True (279s・peak 522MB)"
  - path: research/experiments/oddq-u1-holes-1850z-20261224/outputs/cprime_core_q79.json
    role: data
    note: "q=79: dim ker B = 0・det E = −147981773692252890230423552 ≠ 0・det C = −269177278264129・CR3 True (383s・peak 682MB)"
  - path: research/experiments/oddq-u1-holes-1850z-20261224/outputs/q73_post.json
    role: data
    note: "q=73 post 解析: det C = 3·226663² (226663 は素数)・SNF(C_73) = SNF(M'_73) = [1^35, 226663, 679989] (corank mod 3 = 1・mod 226663 = 2)・e2 = []・ker 自明"
  - path: research/experiments/oddq-u1-holes-1850z-20261224/outputs/q79_post.json
    role: data
    note: "q=79 post 解析: det C = −(257·63839)²・SNF(C_79) = SNF(M'_79) = [1^38, 16406623, 16406623] (corank mod 257 = 63839 = 2)・e2 = []・ker 自明"
  - path: research/experiments/oddq-u1-holes-1850z-20261224/outputs/divisor_orbits_q73.json
    role: data
    note: "q=73 の全 M スイープ: ncls=74・d=21・pass = {1,2,37} = 真因数集合・converse OK"
  - path: research/experiments/oddq-u1-holes-1850z-20261224/outputs/divisor_orbits_q79.json
    role: data
    note: "q=79 の全 M スイープ: ncls=80・d=77・pass = {1,2,4,5,8,10,16,20,40} = 真因数集合・converse OK"
  - path: research/experiments/oddq-u1-holes-1850z-20261224/outputs/sector_ind_check_v2.json
    role: data
    note: "SI 検定 12 素数 (9 セクター素数 + 67/73/79): SI_iff_dim_all = True・3∤ncls 素数では SI1b は False (スコープデータ)"
  - path: research/experiments/oddq-u1-holes-1850z-20261224/outputs/tau_split_check_v2.json
    role: data
    note: "TS 検定: 3|h 素数 ALL PASS・boundary_3ncls_primes = 67/73/79 は TS0/TS1/TS2/tangcorr すべて False"
  - path: research/experiments/oddq-u1-holes-1850z-20261224/outputs/gf2_functionals_v2.json
    role: data
    note: "GF(2) 汎関数: G0-G5 は 3|h 素数 ALL PASS・境界データ (G1 は 67/79 で成立・73 で False) 付き"
date: 2026-12-24
---

# q=73/79 抽出: U1 有限証明書の完成とセクター主張のスコープ確定

## 主張 (computed)

1. **q=73** (h=37・ncls=74・d=21・3∤h): dim ker2 B(E_73) = 0
   (E3K 必要条件から自明)。det E_73 = 10591619335889828708352 ≠ 0。
   det C_73 = 154128346707 = 3·226663² (226663 は素数・非平方)。
   SNF(C_73) = SNF(M'_73) = [1^35, 226663, 679989]
   (679989 = 3·226663・corank mod 3 = 1・mod 226663 = 2・corank-profile 法)。
   e2 = []・gap = 0・CR3 は 0 = 0・det M' = +det C。
2. **q=79** (h=40・ncls=80・d=77・3∤h): dim ker2 B(E_79) = 0。
   det E_79 = −147981773692252890230423552 ≠ 0。
   det C_79 = −269177278264129 = −16406623² = −(257·63839)²
   (符号除き完全平方・平方クラブに 79 加入)。
   SNF(C_79) = SNF(M'_79) = [1^38, 16406623, 16406623]
   (corank mod 257 = mod 63839 = 2・γ=δ)。e2 = []・gap = 0・CR3 は 0 = 0。
3. **U1 有限証明書の完成**: q ≤ 83 の全 22 奇素数
   (3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83)
   で det E_q ≠ 0 が抽出で確認された (残穴なし)。
4. **DIVISOR-ORBIT (K3204・proved 全称) の抽出データ検証**:
   q=73 は pass = {1,2,37} = 74 の真因数集合、q=79 は
   pass = {1,2,4,5,8,10,16,20,40} = 80 の真因数集合。converse OK。
   q≡1 mod 6 素数では初の抽出データによる検証。
5. **スコープ確定 (新情報・境界データ)**: TAU-SPLIT (TS0/TS1/TS2/
   tangcorr)・GF(2) 汎関数 (G0/G1/G2/G4)・SI1b (mod-4 行和) は
   3∤ncls 素数 (q=67,73,79) では typ()-分割版が False —
   これらの主張は 3|ncls (⟺ 3|h ⟺ q≡5 mod 6) 現象。
   SI0 (GF(2) matvec B·1_M) は全 12 素数で dim と整合
   (SI_iff_dim_all = True) しており、3∤ncls 素数でも
   dim 0 証明書として有効。G1 (pinned f(S) = (|S_r|−1) mod 2) は
   67/79 では成立するが 73 では False (pinned S も 3|ncls 現象)。

## 根拠

- 抽出: 1730z 出版の stack4 最小構成を sha256 byte-exact で再構築
  (依存 16 スクリプト + kit 8 スクリプトすべて MANIFEST と照合)。
  q=73 は 279s・peak 522MB、q=79 は 383s・peak 682MB
  (memcg 1040MB 内・extract_q73.log/extract_q79.log)。
- det/SNF: analyze_q_post.py (corank-profile 法・SNF 理論による厳密決定)。
  226663・257・63839 の素数性は試行除算で確定済み。
- 両素数の ncls (= q+1) は 3 で割り切れない (74 = 2·37・80 = 2^4·5)
  ので M=3 セクター分解は存在せず、E3K・SECTOR-IND 陽性側・
  TAU-SPLIT は適用外 (dim 0 は E3K 必要条件 3|h の不足から自明)。

## 限界

- dim 0・det の値は computed (有限計算) であって全称主張ではない。
  U1 (全称 det E_q ≠ 0) は q ≤ 83 で有限証明書が完成したのみ。
- スコープ確定 (5) は 3∤ncls 素数 3 例 (67/73/79) による境界観測。
  3|ncls 側の主張の証明状況は K3201/K3202 のまま (conjectured)。
- q=89 (mod-24 陽性クラス・E3K k∈{1,3}) は本項目の対象外。
  本セッションの stack4 での抽出試行は 19:18:38Z に OOM
  (field 構築・oom_kill 1・最終 rss 808MB・memcg 1040MB・
  q=83 の 818MB は通過済み)。数値結果なし。次回は 1730z 出版の
  fast5 スタック (oddq-q89-fast5-1730z-20261224) で抽出。
