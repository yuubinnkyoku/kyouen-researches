---
id: K3163
title: ker Bと零和ブロック構造: full-liftは正準分割ただ1個 (q=41で39824分割)、q=59はdim 4でE_3⊕E_3・6原子分割、q=83はdim 2・5番目の影例外でmod-24最初の陽性前向き予測的中 (s適合・5例)、q=89はdim 6・6番目の影例外で初のk=3点 (E3K dim=2k的中だが原子式3k個×h/(3k)は反例: 実測15原子×3・トリプル0・純度は生存)
kind: proposition
status: computed
topics: oddq, cprime, shadow, kernel, zero-sum
aliases: [零和3分割対応, zerosum 3-partition kernel correspondence]
relations:
  - type: related
    target: K3138
    note: "Theorem SR: 影可解性 ⟺ 1_S ∈ ker2 B(E)。本項目は ker B のサポートの組合せ構造を特定"
  - type: related
    target: K3114
    note: "影例外のサポートが零和 3 分割の 2 ブロック和であることの特定 (q=41 は新しい例外素数)"
  - type: depends_on
    target: K3162
    note: "mod 4 行和判定は B の構成 (K3138) から従う初等補題。dim ker B = v2(det C) と整合"
  - type: related
    target: K3164
    note: "q=41 の全データ (det E, ker B, T) は K3164 のキット出力"
  - type: related
    target: K3175
    note: "q=47 (h=24) と q=53 (h=27) はともに 3|h だが dim ker B = 0 と判明 (0630z・GF4Lite抽出)。3|h 不十分性の 4・5 例目"
  - type: related
    target: K3177
    note: "正準分割の s 適合性 (computed・3例・0830z): q=11 は3ブロックとも s-閉、q=17,41 は2ブロック交換+1固定 (s-閉ブロックが tP=0 ペアを含む)。s は ker2 B(E) の3非零ベクトルを置換。全称化の未証明ステップは s(ker2 B(E))=ker2 B(E)"
  - type: related
    target: K3184
    note: "全称化の未証明ステップ s(ker2 B(E))=ker2 B(E) は T3-INV で T3-RANK1 への proved 含意に確定 (1200z・T3-RANK1 は q<=61 全15保存素数で 0 失敗検証・UW 単独では不十分は h=4 完全列挙の抽象反例で確定)。full-lift 一意性 (q=41 exact) と合わせ正準分割の s 適合性は T3-RANK1 の条件付き系"
  - type: related
    target: K3198
    note: "q=71 (h=36, 3|h) の抽出: dim ker B = 0 で E3K の k=0 予測が的中 (1550z)。影例外は q ≤ 71 で {11,17,41,59} のまま"
  - type: related
    target: K3199
    note: "E3K-S 予想: 正準原子分割のセクター純度・トリプル 1S+2M・s 型保存 (5/5 検証・q=83 は [M,S,M]・s 恒等)。背景定理 SECTOR-ZEROSUM (proved) は S_r/M の tP 零和を ker B と無関係に保証"
  - type: related
    target: K3203
    note: "q=83 (h=42, 3|h) の抽出 (1730z・stack4 最小構成): dim ker B = 2 で E3K の k=1 予測が的中 (5 番目の影例外・mod-24 最初の陽性前向き予測 83 ≡ 11 mod 24 的中)。原子 = M=6 軌道ブロック (ATOM-ORBIT・K3204)"
  - type: related
    target: K3204
    note: "q=83 の原子はペア代表 mod-6 残差の {0,5},{1,4},{2,3} 型ブロックそのもの (ATOM-ORBIT 予想の 5 例目・k=1)。s 恒等 [0,1,2] は s-ブロック公式 (h ≡ 0 mod 6) の恒等ケース"
  - type: related
    target: K3205
    note: "q=73 (h=37)・q=79 (h=40) の抽出 (1850z): 3∤h (q≡1 mod 6 では常に 3∤h) で dim ker B = 0 (E3K 必要条件から自明・q=67 と同じ)。影例外は q ≤ 83 で {11,17,41,59,83} のまま。mod-24 陰性クラス (73≡1, 79≡7 mod 24) の的中"
  - type: related
    target: K3206
    note: "q=89 (h=45, 3|h) の抽出 (1730z fastlane・fast5): dim ker B = 6 で **E3K の dim = 2k (k=3) と 3k | h (9 | 45) は的中** (6 番目の影例外 {11,17,41,59,83,89}・mod-24 陽性 89 ≡ 17 の 2 回連続的中)。**ただし E3K の原子式 (3k 原子 × h/(3k)) は k=3 で反例**: 実測は 15 原子 × 3 (= h/15)・予測は 9 × 5。原子数系列 3,6,15 = 3·(1,2,5)。機能トリプル {f,g,f+g} も 0 本 (k=1: 1・k=2: 2) でトリプル構造は消滅。零和原子分割・セクター純度 (5 S + 10 M・n_M = 2n_S)・s 原子置換 (7 transposition + 1 固定) は生存"
artifacts:
  - path: research/experiments/oddq-cprime-core-0400z-20261224/scripts/cprime_blocks.py
    role: verifier
    note: "A5 零和 3 分割全列挙 + ker B サポートとの照合 (0400z に型不一致バグを修正済み)"
  - path: research/experiments/oddq-cprime-core-0400z-20261224/scripts/q_zerosum_partitions.py
    role: verifier
    note: "完全列挙 (cap なし): 零和 3 分割の個数・ker lift 分類 (k=0,1,3)・正準分割・サポート分割数 (q=5..41)"
  - path: research/experiments/oddq-cprime-core-0400z-20261224/outputs/zerosum_partitions.json
    role: data
    note: "q=5,11,17,23,29,41 の完全列挙データ (39824 分割、120 lifting、k 分類、正準性)"
  - path: research/experiments/oddq-cprime-core-0400z-20261224/outputs/blocks_all.json
    role: data
    note: "修正後の ker_from_3part (q=11,17 で True)、分割数、MC 基準線 (分母は非特異サンプル数)"
  - path: research/experiments/oddq-cprime-core-0400z-20261224/outputs/ext_seq.json
    role: data
    note: "q=41 の ker サポート・T (3 分割構造の検証データ)"
  - path: research/experiments/oddq-cprime-core-0400z-20261224/notes/notes-0400z.md
    role: log
  - path: research/experiments/oddq-deck-tclosed-0630z-20261224/outputs/cprime_core_q47.json
    role: data
    note: "q=47 (h=24, 3|h) の dim ker B = 0 の確認データ (0630z・GF4Lite抽出)"
  - path: research/experiments/oddq-deck-tclosed-0630z-20261224/outputs/cprime_core_q53.json
    role: data
    note: "q=53 (h=27, 3|h) の dim ker B = 0 の確認データ (0630z・GF4Lite抽出)"
  - path: research/experiments/oddq-neginv-q59-0830z-20261224/outputs/neginv_analysis.json
    role: data
    note: "N6 正準ブロックの s 作用データ (q=11,17,41・0830z)"
  - path: research/experiments/oddq-neginv-q59-0830z-20261224/outputs/cprime_core_q59.json
    role: data
    note: "q=59 (h=30, 3|h) の dim ker B = 4 (影例外4例目・0830z抽出)"
  - path: research/experiments/oddq-neginv-q59-0830z-20261224/outputs/ker_structure_q59.json
    role: data
    note: "q=59 の ker 構造: 15非零ベクトル全て零和・6原子分割 (サイズh/6=5・各々零和)・ker=E_3⊕E_3・s(B_i)=B_{7-i}"
  - path: research/experiments/oddq-neginv-q59-0830z-20261224/scripts/analyze_ker_q59.py
    role: verifier
    note: "q=59 ker 構造の全検証 (原子分割・E_3⊕E_3一致・s作用)"
  - path: research/experiments/oddq-q71-sectors-1550z-20261224/outputs/cprime_core_q71.json
    role: data
    note: "q=71 (h=36, 3|h) の dim ker B = 0 の確認データ (1550z・lite3/fast3抽出)"
  - path: research/experiments/oddq-q71-sectors-1550z-20261224/outputs/atoms_all.json
    role: data
    note: "4 影例外の原子リスト・s 作用 (1550z・E3K-S 検証の基礎データ)"
  - path: research/experiments/oddq-q71-sectors-1550z-20261224/outputs/sector_analysis.json
    role: data
    note: "SZ1-SZ5: セクター分解・零和・E3K-S 原子型 (1550z・ALL PASS)"
  - path: research/experiments/oddq-q83-stack4-1730z-20261224/outputs/cprime_core_q83.json
    role: data
    note: "q=83 (h=42, 3|h) の dim ker B = 2 の確認データ (1730z・stack4 最小構成抽出・5 番目の影例外)"
  - path: research/experiments/oddq-u1-holes-1850z-20261224/outputs/cprime_core_q73.json
    role: data
    note: "q=73 (h=37・3∤h) の dim ker B = 0 の確認データ (1850z・stack4 最小構成抽出)"
  - path: research/experiments/oddq-u1-holes-1850z-20261224/outputs/cprime_core_q79.json
    role: data
    note: "q=79 (h=40・3∤h) の dim ker B = 0 の確認データ (1850z・stack4 最小構成抽出)"
  - path: research/experiments/oddq-q83-stack4-1730z-20261224/outputs/atoms_q83.json
    role: data
    note: "q=83 の原子リスト・s 作用 (1730z・3 原子サイズ 14 = h/3・各々零和・s 恒等 [0,1,2]・セクター型 [M,S,M])"
date: 2026-12-24
---

# 零和 3 分割と ker B (有限計算、q ≤ 41)

## 補題 (proved、B の構成から直接)

v ∈ ker2 B(E) ⟺ |supp v| が偶数 かつ supp 上の E の全行和が
mod 4 で互いに合同。
(証明: B の行は全 1 行と (E[i][c]−E[0][c])/2 mod 2 の行。
Σv_c(E[i][c]−E[0][c]) = 2·Σ v_c ε_c [E[i][c]≠E[0][c]] の mod 4
での消滅は Σ v_c [≠] の偶奇と同値。∎)

## 観測 (computed、3 | h の q ≤ 53、すなわち q ≡ 5 mod 6)

dim ker2 B(E_q) = 2 となるのは q ∈ {11, 17, 41, **83**}、
**dim 4 は q = 59 (0830z 抽出・最初の dim-4 例)**
(q=23,29,47,53 は 0 — q=47,53 は 0630z GF4Lite 抽出)。
影例外素数は q ≤ 83 で {11, 17, 41, 59, **83**} (q=71 は 1550z 抽出で
dim ker B = 0・K3198・q=83 は 1730z stack4 抽出で dim 2・K3203。
q=73, 79 も 1850z 抽出で dim ker B = 0 (K3205) — q ≤ 83 の全 22 素数
抽出済みで影例外集合は確定)。
ker B ≠ 0 のとき、基底 2 ベクトルのサポートはいずれもサイズ 2h/3、
共通部分は h/3 で、T を 3 つの零和ブロック (和 ≡ 0 mod q、サイズ h/3)
に分割する:

- **q=11** (h=6): 一意分割 {1,10}, {3,8}, {2,9}。ker 基底は
  {1,3,8,10} と {2,3,8,9}。第 3 の非零ベクトルは {1,2,9,10}。
- **q=17** (h=9): 一意分割 {5,13,16}, {0,2,15}, {1,4,12}。ker 基底は
  {0,2,5,13,15,16} と {1,4,5,12,13,16}。
- **q=41** (h=21): 分割 A={3,4,18,20,22,25,31},
  B={0,5,14,15,26,27,36}, C={10,16,19,21,23,37,38} (t 値)。
  ker 基底は A∪B, A∪C (pair ラベル [0,1,2,5,6,7,8,11,12,26,29,30,31,32]
  と [0,1,3,4,6,7,9,10,12,27,28,30,31,33])。

いずれも第 3 の非零カーネルベクトルは残りの 2 ブロック和。

## 一意性の崩壊と正準分割 (q=41、computed、完全列挙)

- q=11, 17: 零和 3 分割は一意。
- q=23: 零和 4-部分集合 25 個、零和 3 分割 **20 個**。
  q=29: 零和 5-部分集合 105 個、零和 3 分割 **146 個** (いずれも ker B = 0)。
  (訂正: 0330z 旧記録の 7 個 / 53 個は旧 A5 列挙の重複排除バグによる
  誤り。2 種の独立アルゴリズム (cprime_blocks.py と q_zerosum_partitions.py)
  で 20 / 146 に一致して確定済み。)
- **q=41: 零和 7-部分集合 2844 個、零和 3 分割は 39824 個 (exact、
  旧「500+ cap」の完全決定)。** 一意ではないのに ker B = 2
  → q ≤ 37 で見えた「分割が一意 ⟺ ker B ≠ 0」は q=41 で反例。
- 分類 (scripts/q_zerosum_partitions.py、outputs/zerosum_partitions.json):
  3 つの 2 ブロック和のうち ker B に入る個数 k で分類すると
  (k=2 は v12+v13+v23=0 in F2 により不可能):
  - **k=3 (full-lift): ちょうど 1 個**。正準分割
    A = supp(v1)∩supp(v2), B = supp(v1)∩supp(v3),
    C = supp(v2)∩supp(v3) (ker から基底に依らず定まる)。
    q=41 ではこれが上の A,B,C に一致。
  - **k=1: 119 個** (= (41−1)+(40−1)+(41−1))。
  - カーネルベクトルのサポートの零和 7+7 分割数は
    v1: 41, v2: 40, v3: 41 で、恒等式
    n_lift1 + 3·n_lift3 = 41+40+41 = 122 が完全に一致。
- **正準性の観測 (computed, q=11,17,41)**: dim ker B = 2 のとき
  full-lift (k=3) な零和 3 分割は正準分割ただ 1 個。
  q=11,17 では各カーネルサポートの零和分割数が 1 (正準のみ)
  だったため分割自体が一意だった。
- 方向 (i) (ker B ≠ 0 ⟹ カーネルは零和 3 分割の 2 ブロック和で
  張られる) は 3/3 で確認。どの分割が lift するかは mod 4 行和
  合同性が選ぶ (上の補題)。

## s 適合性 (computed、q=11,17,41・0830z・K3177)

半周期シフト対合 s (K3177 NEG-pair・tP(s(P))=−tP(P)) は正準分割と
適合する:
- **q=11**: 3 ブロックすべて s-閉 (各ブロックが単一 s-軌道
  {t, −t})。
- **q=17, 41**: s は 2 ブロックを交換し残り 1 ブロックを固定する。
  s-閉ブロックは tP=0 ペア (q≡1 mod 4 で存在・一意、K3177 二分法)
  を含む。
- 相当して s は ker2 B(E) の 3 つの非零ベクトル (2 ブロック和の
  特性ベクトル) を置換する。零和は s-不変 (K3177 NEG-pair) なので
  s は零和ブロックを零和ブロックに写す。**q=59 (dim 4) でも
  s(ker2 B(E)) = ker2 B(E) が成立** (上の q=59 節)。
  全称化の未証明ステップ **s(ker2 B(E)) = ker2 B(E)** は
  **K3184 T3-INV で T3-RANK1 への proved 含意**に確定した
  (T3-RANK1 は q<=61 の全保存素数で 0 失敗・UW 単独では不十分)。

## q=59 の ker 構造 (computed・0830z・analyze_ker_q59.py)

dim ker B = 4 (h=30・3|h かつ 6|h)。構造:

- 15 非零ベクトルのサポートは 6 個がサイズ h/3=10、9 個が
  サイズ 20。**全 15 個が零和** (t 値の和 ≡ 0 mod 59)。
- 6 個の極小サポートから T は 6 個の**原子** B1..B6
  (互いに素・T の分割・サイズ h/6=5) に分解され、
  **各原子が個別に零和**。2 つのトリプル {B1,B2,B3},
  {B4,B5,B6} にグループ化され
  **ker2 B(E_59) = E_3 ⊕ E_3** (各トリプル上の偶数重み選択
  16 ベクトル・dim 4) が厳密に成立。
- dim-2 の 3 例は同じ記法で ker = E_3 (正準 3 ブロックの
  偶数重み選択 = 2 ブロック和)。
- s (K3177) は 2 トリプルをブロックごとに交換:
  **s(B_i) = B_{7−i}**。よって s(ker2 B(E)) = ker2 B(E)
  (s 適合性の 4 例目・dim 4 は初)。

## q=83 の ker 構造 (computed・1730z・K3203)

dim ker B = 2 (h=42・3|h かつ 6|h)。**E3K の k=1 的中**
(5 番目の影例外・mod-24 ヒューリスティックの最初の陽性前向き
予測 83 ≡ 11 mod 24 が的中):

- カーネルの非零ベクトル 3 本はすべて零和サポート
  (サイズ 2h/3 = 28)。
- T は 3 原子 (サイズ h/3 = 14) に分裂し 1 トリプルをなす。
  **各原子は単独零和**。
- **原子は M=6 軌道ブロックそのもの** (ペア代表 mod-6 残差
  {0,5},{1,4},{2,3} 型・ATOM-ORBIT 予想 K3204 の 5 例目)。
- **s 作用は恒等 [0,1,2]** (h = 42 ≡ 0 mod 6 で s-ブロック公式
  (K3204) の恒等ケース・q=11 と同じパターン)。
- セクター型は [M, S, M] でトリプル 1S+2M 成立
  (**E3K-S (1)(2) の 5 例目**・K3199)。

**予想 E3K (未証明・q ≤ 59 の全データと無矛盾)**:
ker2 B(E_q) ≅ (E_3)^k (dim ker B = 2k は常に偶数)、T は
3k 個の零和ブロック (サイズ h/(3k)) の k トリプル分割。
必要条件 3k | h。データ: 非例外は k=0、q=11,17,41,83 は k=1
(ブロック h/3)、q=59 は k=2 (ブロック h/6=5)、
**q=89 は k=3 (dim 6 = 2k 的中・1730z fastlane 抽出・K3206)**。
予測の採点: q=71 (h=36) は k=0 (**的中・1550z 抽出・K3198**)、
q=83 (h=42) は k∈{1,2} (**k=1 的中・1730z 抽出・K3203**)、
q=89 (h=45) は k∈{1,3} (**k=3 的中・dim = 2k は生存**)。
**しかし k=3 で原子式は反例 (K3206)**: 予測 3k = 9 原子 ×
h/(3k) = 5 に対し実測は **15 原子 × 3 (= h/15)**。
ker ≅ (E_3)^k の検証も k=3 では未達 (サポートは全て偶数個
(6/8/10/12) の原子和で 3 原子サポートが存在しない)。
原子数系列 3,6,15 = 3·(1,2,5) (k=1,2,3) が正しい候補。
トリプル構造 {f,g,f+g} も k=3 で消滅 (0 本・k=1: 1・k=2: 2)。
heuristic 備考 (14 データ点): 影例外 {11,59,83} ≡ 11 (mod 24)、
{17,41,89} ≡ 17 (mod 24)、3|h 非例外 {5,23,29,47,53,71} は全て
≡ 5 or 23 (mod 24) (71 ≡ 23)。3∤h 素数 {67,73,79} は
≡ 1 or 7 (mod 24) (1850z・K3205 — 3∤h は dim 0 を E3K 必要条件
から強制するので mod-24 の陰性クラス対応は heuristic 確認)。**q=83 はこの heuristic の
最初の陽性前向き予測的中** (83 ≡ 11 mod 24 は q=71 の陰性的中
後に予測され、抽出で確定)。**q=89 (89 ≡ 17 mod 24) は 2 回目の
陽性前向き予測で的中** (陽性クラス {11,17} mod 24 は 3|h で
dim > 0 になった 6 素数 {11,17,41,59,83,89} 全てをカバー)。
さらに **E3K-S 予想 (K3199・conjectured・5/5)**: 原子分割は
類円 mod-3 セクター構造 (保存ペア S_r・混合ペア M) と整合し、
各原子はセクター純・各トリプルは 1S+2M・s は型を保存
(q=83 は [M,S,M]・s 恒等で 5 例目・K3203)。
**q=89 (K3206)**: セクター純度は生存 (15 原子すべて純・
5 S 原子 + 10 M 原子で n_M = 2n_S・型系列 [M,S,M]×5)。
トリプルが存在しないため (2)「各トリプル 1S+2M」は
vacuous・s 型保存は生存 (7 transposition + 1 固定 S 原子)。
E3K-S (3) (proved) と整合。
背景定理 SECTOR-ZEROSUM (K3199・proved) は Σ_{S_r} tP = Σ_M tP = 0
を ker B と無関係に全保存素数で保証する。

## 補助データ (computed)

- 3|h (⟺ q ≡ 5 mod 6) は ker B ≠ 0 の必要条件 (q ≤ 59 の全データ
  で矛盾なし)。十分ではない (q=23,29,47,53 — **q=47 (h=24) と
  q=53 (h=27) は 0630z の GF4Lite 抽出で dim ker B = 0 と判明し
  4・5 例目**)。**q=59 (h=30) は 3|h で影例外 (dim 4)** —
  23/29/47/53 の連続は q=59 で終了。
- q=71 (h=36) は抽出済み (1550z・K3198): dim ker B = 0 で E3K の
  k=0 予測が的中。**q=83 (h=42) は抽出済み (1730z・stack4 最小
  構成・K3203): dim ker B = 2 で k=1 予測が的中**。
  **q=89 (h=45) は抽出済み (1730z fastlane・fast5・K3206):
  dim ker B = 6 で k=3 予測が的中 (dim = 2k 生存) が原子式は
  反例 (15 原子 × 3・トリプル 0)**。次の 3|h テストは q=101
  (h=51・k∈{1,17}) と q=107 (h=54・k∈{1,2,3,6}) — k=4 相当の
  データ点は E3K 必要条件上 q=107 (k=6 も可) しかない。
- 予想 (未証明、q=11,17,41 で確認): dim ker B = 2 かつ正準分割が
  T の分割 (A⊔B⊔C=T、サイズ h/3) をなすとき、正準分割の各ブロック
  は零和。

## 限界

- q ≤ 41 の有限計算 (dim ker B のデータは q ≤ 83)。一般 q への
  外挿はしない (E3K は予想として明示)。
- 方向 (i) (ker B ≠ 0 ⟹ 零和 3 分割構造) は 3 例のみ。証明課題:
  dim ker B = 2 のとき非零ベクトルのサポートが 2h/3 になる理由。
- 0400z 以前の blocks 出力の ker_from_3part=False は pair ラベルと
  t 値の型不一致バグによる誤り (修正済み、本項目が正しい)。
