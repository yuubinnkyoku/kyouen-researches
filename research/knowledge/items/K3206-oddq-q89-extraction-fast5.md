---
id: K3206
title: "q=89 抽出 (fast5 スタック・転置完全廃止): dim ker B(E_89) = 6・6 番目の影例外 {11,17,41,59,83,89}・初の k=3 データ点。mod-24 陽性 (89 ≡ 17 mod 24) 2 回連続的中・E3K dim = 2k 的中。CR3-K は k=3 で反例 (v2(det C) = 8 ≠ k(k+1) = 12・gap = 2 ≠ 6・e2 = [1,1,1,1,2,2] ≠ [1,1,2,2,3,3])・E3K 原子式も反例 (15 原子 × 3 = h/15・予測 9 × 5 = h/9)・機能トリプル 0 本 (予測 3)・GF(2) P2 初の q ≥ 11 反例 (f(S) = 1 vs pinned 0)・TS1/TS3 の mod-4 定数「≡2」は非普遍 (g(S) = g(M) = 0)。生存: dim = 2k・零和原子分割・セクター純度 (n_M = 2n_S)・SZ4・SECTOR-IND (GF(2) 定式化)・P1/P3・TS2 Δ 二分法・ATOM-ORBIT (atoms/block = [5,5,5] 均一・s-block 公式)・DIVISOR-ORBIT・CR2/CR4 (det E = −2^52·5^3·71^2·16111^2 = −2^44·det C)・v2 − dim ∈ {0,2} (8−6=2)。det C_89 = 2^8·5^3·71^2·16111^2 は非平方 (平方クラブに入らず)。SNF(C_89) = SNF(M'_89) nonunit [2,2,2,2,22877620,114388100] (a,5a 型) (computed)"
kind: proposition
status: computed
topics: oddq, cprime, shadow, linear-algebra, determinant, smith-normal-form, memory-optimization, sector
aliases: [q89 extraction, fast5, shadow exception 6th, first k=3 point, CR3-K counterexample, E3K atom formula counterexample]
renumber_note: "当初 K3205 として起草したが、出版直前の commit 走査で並走 1850z fastlane が K3205 (oddq-u1-holes-q7379・19:24:36Z) を使用済みと判明したため K3206 に再採番 (AGENTS.md 規約・相手ファイル不触・内容の重複なし: 1850z は q=73/79 と U1 q≤83、本項目は q=89)"
relations:
  - type: related
    target: K3162
    note: "det C 表に q=89 行を追加: 41870839749152000 = 2^8·5^3·71^2·16111^2 (非平方・5^3 のため。平方クラブ {3,5,7,11,17,19,23,31,37,43,47,59,67,71,83} 不変・非平方 {13,29,41,53,61,89})。CR3 等式 6 ≠ 8 (q=59 の 4 ≠ 6 に続き 2 例目の非自明不一致)。det E = −2^52·5^3·71^2·16111^2 ≠ 0 で **U1 有限証明書は q ≤ 89 の全 23 奇素数で完成** (1850z が q=73/79 を穴埋め済み・q=89 が最後のピース)。v2(det C) − dim ker B = 2 で ∈ {0,2} 予想は生存 (k=1: 0・k=2: 2・k=3: 2)"
  - type: related
    target: K3163
    note: "影例外は {11,17,41,59,83,89} へ (6 例目・初の k=3)。E3K の dim = 2k・3k | h は的中 (6 = 2·3・9 | 45) が原子式 3k 原子 × h/(3k) は k=3 で反例: 実測 15 原子 × 3 (= h/15)。原子数は 3,6,15 (k=1,2,3) で 3·(1,2,5)。零和原子分割・T 分割・セクター純度 (5 S 原子 + 10 M 原子・n_M = 2n_S) は生存。機能トリプル {f,g,f+g} は 0 本 (k=1: 1・k=2: 2・k=3: 0) でトリプル構造は k=3 で消滅"
  - type: related
    target: K3178
    note: "SNF(M'_q)/SNF(C_q) 表に q=89 行: nonunit [2,2,2,2,22877620,114388100] (22877620 = 2^2·5·71·16111・114388100 = 5·22877620・(a,5a) 型は q=13 [254,1270] 型)。det M' = −det C。**CR3-K の k=3 予測 (v2 = k(k+1) = 12・gap = k(k−1) = 6・e2 = [1,1,2,2,3,3]) は全て反例** (実測 v2 = 8・gap = 2・e2 = [1,1,1,1,2,2])。k=1 (v2=2)・k=2 (v2=6) で成立していた式は k=3 で破綻。e2 の実測系列: [1,1] → [1,1,2,2] → [1,1,1,1,2,2]"
  - type: related
    target: K3198
    note: "q=89 は stack4 最小構成では OOM (anon-rss 1020MB・~18:38Z)。fast5 (point_lines 転置の完全廃止・key2li 線復元補題) で 601.5s・peak 877MB に解消。26-bit pack の最終適用 (89^4−1 = 62,742,240 < 2^26・q=97 は不可)"
  - type: related
    target: K3201
    note: "SECTOR-IND は q=89 でも成立 (GF(2) 定式化): f_M(j) = 1 が全行で定数 → (a_j + a_1)·1_M = 0 ∀j・|M| = 30 偶 → 1_M ∈ ker2 B(E_89)・dim = 6 > 0。ただし mod-4 形態 SI1b (Σ_M E[j] ≡ 2 mod 4) は反例: g(S) = g(M) = 0 (|M| = 30 ≡ 2 mod 4 かつ f_M ≡ 1 → A_j ≡ 28 ≡ 0 mod 4)。「≡2」は |M| mod 4 と f_M 定数に依存し非普遍"
  - type: related
    target: K3202
    note: "TAU-SPLIT の q=89 判定: TS0 ✓・TS2 ✓ (Δ = 0 ⟺ dim > 0)・TS4 ✓・tangcorr ✓ 生存。TS1 ✗ (g(S) = 0・「S 行は無条件 ≡2」は q ≥ 11 でも非普遍)・TS3 ✗ (単一 M 行の mod-4 検定)。GF(2): P1 ✓・P3 ✓ (f(M) − f(S) = 0 = [dim > 0])・**P2 ✗** (f(S) = 1 vs pinned |S_r|−1 = 14 ≡ 0・q ≥ 11 では初の反例・q=5 と同型の違反)"
  - type: related
    target: K3203
    note: "抽出・解析スタックの系譜: stack4 (K3203) → OOM → fast5 (転置廃止)。analyze_q89_post.py は K3203 の corank-profile 法を snf_local2 (任意素数指数の局所 Smith 消去) で置き換え・k=3 の e2 計算を可能にした。シェイクアウトで K3203 の出版値 (q=83) を全項目再現済み"
  - type: related
    target: K3199
    note: "SZ4 の q=89 データ点: r* = 1・|S_r| = 15 = h/3・|M| = 30 = 2h/3・両者零和 ✓。DIVISOR-ORBIT (K3204) の全 M スイープも q=89 で pass 集合 = 真因数集合 {1,2,3,5,6,9,10,15,18,30,45}・converse OK"
  - type: related
    target: K3205
    note: "並走 1850z fastlane の q=73/79 穴埋め (dim 0 両方・mod-24 陰性 73≡1/79≡7 的中・det C_73=3·226663² 非平方・det C_79=−16406623² 符号除き平方・SNF 比 3 は初例) と本項目の q=89 で U1 有限証明書 q ≤ 89 全 23 素数が完成。1850z の scope 修正 (TAU-SPLIT/GF(2) 汎関数/SI1b は 3|ncls 現象・typ() 分解は 3|ncls でのみ有効) を承認: q=89 は ncls=90 で 3|ncls のため検定枠内 (P1 分解 ✓)。1850z は q=89 を stack4 で試み 19:18:38Z に OOM (本セッションの fast5 抽出は 19:06:43Z に開始済みで競合なし・結果は本項目)"
artifacts:
  - path: research/experiments/oddq-q89-fast5-1730z-20261224/scripts/build_geometry_fast5.py
    role: verifier
    note: "fast5 幾何: key2li dict (RREF key → 線 index) による転置廃止・sig_line の key2li 経由計算・5 配列の array('i') 化。V1 (fast3 と幾何深一致 q=7,11,13)・V1b (全線 key 復元 exhaustive 400/1464/2380 線) で検証"
  - path: research/experiments/oddq-q89-fast5-1730z-20261224/scripts/extract_q89.py
    role: verifier
    note: "q=89 抽出ドライバ (fast5 バインディング + 0400z パイプライン変更なし・複数 q 対応・RSS モニタ付き)。601.5s・peak 877MB・memcg 1040MB 内"
  - path: research/experiments/oddq-q89-fast5-1730z-20261224/scripts/verify_fast5.py
    role: verifier
    note: "スタック等価検証 V1/V1b/V1c/V1d (q=7,11,13) + V2 (フルパイプライン抽出 JSON 深一致 vs 出版済み cprime_small.json・q=11,13,19・time 欄除く) ALL OK"
  - path: research/experiments/oddq-q89-fast5-1730z-20261224/scripts/snf_local2.py
    role: verifier
    note: "任意素数指数の整数 SNF (局所 Smith 消去 Z/p^E・最小付値 pivot・sum(vals) == e assert)。自己検証 6/6 (既知 5 値 + 合成大指数 diag(2,4,8,16,32,64,3,9) のユニモジュラ共役 → [2,4,8,16,96,576])"
  - path: research/experiments/oddq-q89-fast5-1730z-20261224/scripts/analyze_q89_post.py
    role: verifier
    note: "一般 k ポスト解析 (P-A..P-L): det/SNF(C)/SNF(M')・CR3-K・カーネルサポート全列挙 (2^dim−1)・column-equivalence 原子・E3K-S 純度・機能トリプル・s 作用・SZ4・GF(2) P1/P2/P3・TAU TS0-TS4・ATOM-ORBIT・DIVISOR-ORBIT。シェイクアウト: q=83 (k=1) と q=59 (k=2) で出版済み値を全項目再現"
  - path: research/experiments/oddq-q89-fast5-1730z-20261224/outputs/cprime_data_q89.json
    role: data
    note: "q=89 抽出データ (h=45, d=53, ncls=90, 45 asym rows, 1980 sec entries)"
  - path: research/experiments/oddq-q89-fast5-1730z-20261224/outputs/cprime_core_q89.json
    role: data
    note: "q=89 コア数値 (detE/detC/CR1-CR4/dim_ker_B=6/corank_mod_p/ker_supports_P 6 基底)"
  - path: research/experiments/oddq-q89-fast5-1730z-20261224/outputs/q89_post.json
    role: data
    note: "P-A..P-L 全検定結果 (CR3-K 反例・原子 15×3・トリプル 0・GF(2)/TAU 判定込み)"
  - path: research/experiments/oddq-q89-fast5-1730z-20261224/outputs/extract_q89_fast5.log
    role: data
    note: "抽出モニタログ (RSS 50MB 刻み・peak 877MB・601s)"
  - path: research/experiments/oddq-q89-fast5-1730z-20261224/outputs/atoms_all.json
    role: data
    note: "atoms_all.json の拡張版 ('89' エントリ追加・既存 11/17/41/59/83 は byte-exact 保護・repo の q83-stack4 キット版 2f133d0f... は不変)"
---

# K3206: q=89 抽出 (fast5) — 6 番目の影例外・初の k=3 点・CR3-K と E3K 原子式の反例

## 主張 (computed・単一決定論的抽出 + 検証済みポスト解析)

q=89 (h=45・d=53・ncls=90) を fast5 スタックで抽出
(601.5s・peak RSS 877MB・memcg 1040MB 内・26-bit pack 最終適用)。

**dim ker B(E_89) = 6** — 6 番目の影例外
{11,17,41,59,83,89}・**初の k=3 データ点** (k = dim/2)。
89 ≡ 17 (mod 24) は mod-24 ヒューリスティックの陽性クラスで
**2 回連続の前向き的中** (83 ≡ 11 に続き)。E3K の dim = 2k・
3k | h (9 | 45) も的中。

## 数値 (P-A)

- det E_89 = −736599602703010544570335232000
  = −2^52·5^3·71^2·16111^2 ≠ 0 (**U1 有限証明書は q ≤ 89 の
  全 23 奇素数で完成** — 1850z の q=73/79 穴埋め (K3205) に続き
  q=89 が最後のピース)。
- det C_89 = 41870839749152000 = 2^8·5^3·71^2·16111^2
  (**非平方**・5^3 のため。平方クラブ {3,...,71,83} 不変・
  非平方 {13,29,41,53,61,89})。
- CR2 ✓ (det E = −2^44·det C)・CR4 ✓ (奇数部一致
  5^3·71^2·16111^2)・corank mod 5/71/16111 = 2。
- **SNF(C_89) = SNF(M'_89) nonunit [2,2,2,2,22877620,
  114388100]** (22877620 = 2^2·5·71·16111・
  114388100 = 5·22877620・det M' = −det C)。
  (a,5a) 型は q=13 [254,1270] と同型。

## 反例 (k=3 で falsified)

1. **CR3-K (K3178)**: v2(det C) = 8 ≠ k(k+1) = 12・
   gap = v2 − dim = 2 ≠ k(k−1) = 6・
   e2 = [1,1,1,1,2,2] ≠ [1,1,2,2,3,3]。
   k=1 (q=11,17,41,83: v2=2)・k=2 (q=59: v2=6) で成立していた
   式は k=3 で破綻。e2 実測系列: [1,1] → [1,1,2,2] →
   [1,1,1,1,2,2] (正しい一般式は未解決)。
2. **E3K 原子式 (K3163)**: 予測 3k = 9 原子 × h/(3k) = 5。
   実測 **15 原子 × 3 (= h/15)**。原子数系列 3,6,15 =
   3·(1,2,5) (k=1,2,3)。零和原子分割・T 分割は生存。
3. **機能トリプル {f,g,f+g}**: 0 本 (k=1: 1・k=2: 2・予測 3)。
   トリプル構造は k=3 で消滅。
4. **GF(2) P2 (K3202)**: f(S) = 1 vs pinned |S_r|−1 = 14 ≡ 0。
   **q ≥ 11 では初の反例** (q=5 と同型の違反)。
5. **TS1/TS3・SI1b の mod-4 定数「≡2」**: g(S) = g(M) = 0
   (|M| = 30 ≡ 2 mod 4・f_M ≡ 1 → A_j ≡ 28 ≡ 0 mod 4)。
   「≡2」は |M| mod 4 と f_M 定数 c で決まり非普遍
   (A_j ≡ |M| − 2c mod 4)。

## 生存した構造 (k=3 でも成立)

- **dim = 2k**・3k | h・**v2(det C) − dim ker B ∈ {0,2}**
  (8 − 6 = 2・k=1: 0・k=2: 2)。
- カーネル 63 = 2^6−1 サポート全列挙・**全零和** ✓。
  サイズ分布 18×25 + 24×30 + 30×3 + 36×5 (サイズ 3 原子の
  6/8/10/12 個和・最小サポート 18 = 6 原子)。
- **零和原子分割** (15 原子・atom_tsums 全 0)・
  **セクター純度** (5 S 原子 + 10 M 原子・n_M = 2n_S・
  型系列 [M,S,M]×5)。
- 原子の明示形: {i, 23−i, 60+i} (i=0..11) +
  {24+j, 54+j, 59−j} (j=0..2)。
- **s 作用は原子置換** ✓: 7 transposition + 1 固定
  (原子 4 = {4,19,64}・S 型)。h = 45 ≡ 3 (mod 6) で
  mod-6 ブロック {0,5} ↔ {2,3} 交換・{1,4} 固定と
  s-block 公式どおり (s_block_consistent ✓)。
- **SZ4** ✓ (r* = 1・|S_r| = 15 = h/3・|M| = 30・両零和)。
- **SECTOR-IND (GF(2) 定式化)** ✓: f_M(j) = 1 全行定数 →
  1_M ∈ ker2 B(E_89)・dim > 0。
- **GF(2) P1** ✓ (typ(tau) 分解)・**P3** ✓
  (f(M) − f(S) = 0 = [dim > 0])。
- **TAU TS0** ✓・**TS2** ✓ (Δ = 0 ⟺ dim > 0)・**TS4** ✓・
  接線相関 ✓。
- **ATOM-ORBIT**: mod-6 3 ブロック (サイズ 15) 各零和 ✓・
  atom_block_containment ✓・**atoms/block = [5,5,5] 均一**
  (予測 k=3 は外れだが均一性は生存。系列 1,2,5 =
  原子数/3 と一致)。
- **DIVISOR-ORBIT (K3204)**: pass 集合 = 真因数集合
  {1,2,3,5,6,9,10,15,18,30,45}・converse OK ✓。

## 解釈

k=3 は k=1/k=2 のデータで fitting された定量式
(CR3-K の v2/gap/e2・E3K の原子数/サイズ・トリプル数・
P2 の pinned 値・TS1/TS3 の定数) が一斉に破綻する最初の
ポイント。一方で定性構造 (dim = 2k・零和・純度・
1:2 比・ブロック均一性・GF(2) 定式化・Δ 二分法・
divisor 軌道) は全部生存。**正しい一般式の候補**:
原子数 3·a_k (a = 1,2,5)・v2(det C) = 2k + 2·[k ≥ 2]
(要 k=4 テスト・q=107 は 107 ≡ 11 mod 24・h=54・3k|h は
k ∈ {1,2,3,6}・fast5 の 26-bit pack は q=97 で不可のため
抽出には次の pack 拡張が必要)。

## 検証と限界

- 抽出は単一決定論的パイプライン (fast5)。スタック等価は
  verify_fast5 V1/V1b/V1c/V1d/V2 (q=7,11,13,19) ALL OK。
- SNF は snf_local2 (局所 Smith 消去・任意素数指数・
  sum(vals) == e assert) で計算。det は Bareiss 整数掃き出し。
- ポスト解析 analyze_q89_post.py は q=83/59 の出版値を
  全項目再現 (シェイクアウト済み)。atoms_all.json の既存
  エントリ (11,17,41,59,83) は byte-exact 保護・'89' のみ
  追加 (repo の q83-stack4 キット版 2f133d0f... は不変)。
- 本項目の数値は q=89 単点の computed。反例は該当予想の
  falsification として確定。生存構造の一般性は引き続き
  conjectured。
