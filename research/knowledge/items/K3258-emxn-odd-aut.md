---
id: K3258-emxn-odd-aut
kind: theorem-package
status: proved
topics: oddq, code, product-code, grid, automorphism-group, minimum-words, signature-separation, completion-dfs, punctured-reed-muller, affine-leak, cyclic-code, transpose-duality
aliases: [E_m x E_n odd m automorphism classification, THM-ODD-CLASS, Aut(E_m x E_n) = S_m x S_n for m odd, LEM-A column coherence, LEM-B row independence, TIE-SIG-OO, TIE-SIG-OE, THM-ROW, E34-RM punctured RM(1,4), Aut(E_3xE_4) = 2304, Aut(E_5xE_6) = 86400, Aut(E_5xE_4) = 737280, AUT-M4 conjecture 24*4^(m-1)*m!, COR-CYC-E3 E_3 row cyclic iff 3 not divide n, full-cycle count |Aut|/N observation, n=4 affine leak exception family]
relations:
  - type: resolves-open
    target: K3257
    note: "K3257 open_questions「XMIN-GEN の Aut 帰着: 各ケースの最小類交差構造から Aut(E_m×E_n) 上界を立てられるか」の m 奇・非正方パートを解決。タイ最小類の signature 分離（OO-tie・OE-tie）が実際に Aut 分類を閉じ、行語のみ最小類（OE-row）も wt-2m クラスの 2-per-row 解析（THM-ROW）で閉じた。残るは両側偶（EE 非正方）と正方（K3255 完了済み）。"
  - type: related
    target: K3256
    note: "leak 機構の統一: (5,4)=737280 は転置 G-EMBED 群 |G^T_5| = 6·4^4·5! のちょうど 4 倍（列側並進 t_y ∈ F_2² を含む stab 型）。E34-RM は leak の m=3 実体（穿孔 RM(1,4) の平面コセット安定化子 2304 と Aut が集合として一致・機械確認）。E_6 はアフィンでないので (5,6) では leak が起こらず 86400 = |S_5×S_6|（THM-ROW・機械確認）。n=4 leak 家族の一般形が AUT-M4 予想。"
  - type: related
    target: K3255
    note: "正方 m=n は本分類の除外ケースとして K3255 の領域。(3,3) は 72 = 正方 Aut（回帰 K3223）・(4,4) は min 類 30 語が signature 非分離（一様）でタイ分離戦略が正方で破綻するコントラストとして機械確認（K3255 が別ルートで解決済み）。"
  - type: related
    target: K3254
    note: "E_3×E_6 = 4320 = |S_3×S_6| は OE-tie（n=2m）ケースとして本分類に組み込まれ、TIE-SIG-OE の signature 公式（行語 sig {0:2,2:15}・列ペア sig {0:6,2:3,3:8}）で機械回帰。(6,3) 転置 4320 も回帰。"
  - type: related
    target: K3253
    note: "E_3×E_9 は OO |m−n|≥4 ケース: Aut = S_3×S_9 = 2177280 と K3253 の構造値が一致。COR-CYC-E3 は K3253 の「27-cycle なし」を全称化（3|n ⟹ 非 cyclic・型ペア論法）し、3∤n 側は witness (i+1,j+1) で全称証明。"
  - type: related
    target: K3273
    note: "本項目の open「AUT-M4 予想の m≥7 上界証明」を K3273 AUT4N-COMPLETE が解決: THM-AUT4N-ODD が転置双対で m 奇 ≥ 3 の |Aut(E_m×E_4)| = 24·4^{m−1}·m! を全称証明（m=3: 2304・m=5: 737280 は本項目の DFS 値と一致・m ≥ 7 を含む）。leak 家族の (4, 奇 m) 側は閉鎖。残る両側偶非正方（m,n ≥ 6・(6,8) 型）は open のまま。"
  - type: related
    target: K3274
    note: "残 open「両側偶・非正方で m,n ≥ 6 の Aut 完全分類（(6,8) 型）」を K3274 BOTHEVEN-AUT が解決: THM-BOTH-EVEN が m,n 偶・6 ≤ m < n で Aut = S_m×S_n を全称証明（leak なし・tie ケース (6,12)/(6,18)/(8,16) 等の列重量プロファイルによる解消を含む）。THM-ODD-CLASS（m 奇）・K3273（(4,·) leak 族）と合わせて非正方 E_m×E_n の Aut 分類が完成（Aut ≠ S_m×S_n ⟺ min(m,n) = 4）。"
  - type: related
    target: K3275
    note: "本項目の観測「全 cyclic ケースで #full-cycles = |Aut|/N」の (4, 奇 n) leak 族での構造説明を K3275 HNFULL が全称証明: THM-HN-FULL が full 4n-cycle を [ord A = 2・τ は n-cycle・(A+I)G ≠ 0] で特徴づけ・COR-SINGLE-CLASS が #full(H_n) = 3·(n−1)!·4^n/2 = |Aut|/(4n)（n=3: 192・n=5: 36864 は本項目 DFS 値と一致・n=7: 17,694,720・n=9: 15,854,469,120）。"
  - type: related
    target: K3276
    note: "本項目の open「full-cycle 数 = |Aut|/N 観測の一般則化」を K3276 COR-SINGLE-UNIV が解決: gcd(m,n)=1 の全ケースで #full = |Aut|/(mn)・単一共役類（grid は COR-GRID・(4,奇) は K3275・(3,4)/(5,4) は APP-LEAK）。THM-ODD-CLASS は K3276 THM-GCD-NONCYC の場合 (iii) の Aut 情報源。"
  - type: related
    target: K3297
    note: "THM-ODD-CLASS（m 奇）は thread B の K3234 m=3 行・generic 行と一致（K3297 照合）。E34（穿孔 RM 同型・stab=Aut）は K3234 の (3,4) 2304 と一致（K3297 R3 で行保存全列挙により独立確認・#full 192 = |Aut|/12・単一類）。"
artifacts:
  - research/experiments/aut-emxn-odd-1045z-20261225/README.md
  - research/experiments/aut-emxn-odd-1045z-20261225/scripts/aut_emxn_odd_verify.py
  - research/experiments/aut-emxn-odd-1045z-20261225/outputs/aut_emxn_odd_verify.json
  - research/experiments/aut-emxn-odd-1045z-20261225/outputs/aut_emxn_odd_verify.log
open_questions: "[2026-12-25 1825z 更新: AUT-M4 予想は K3273 で解決（m 奇 ≥ 3 全称証明・m=3,5 は本項目 DFS 値と一致）。(4,6) 型の Aut 完全分類も K3273 で解決（n ≥ 6 偶で Aut = G_n）。両側偶・非正方で m,n ≥ 6 の Aut 完全分類も K3274 BOTHEVEN-AUT で解決（m,n 偶・6 ≤ m < n で Aut = S_m×S_n・tie ケース含む）⟹ 非正方 E_m×E_n の Aut 分類が完成（Aut ≠ S_m×S_n ⟺ min(m,n) = 4）。] full-cycle 数 = |Aut|/N 観測の一般則化（grid 群 S_m×S_n の full-cycle 計数の閉形式・E_m 側の cycle 型に依る積公式の有無）。[2026-12-25 1825z task 3 更新: (4, 奇 n) leak 族では K3275 が #full = |Aut|/(4n) を全称証明（観測のこの族での裏付け）。] [2026-12-25 1825z task 4 更新: 観測は一般則として確定: K3276 COR-SINGLE-UNIV が gcd(m,n)=1 の全ケースで #full = |Aut|/(mn)・単一共役類を全称証明（grid は (m−1)!(n−1)! = |S_m×S_n|/(mn)・(4,奇) は K3275・(3,4)/(5,4) は K3260 APP-LEAK）・gcd>1 は #full = 0（K3276 THM-GCD-NONCYC）。THM-ODD-CLASS の m≥5・n≥9 個別ケースの直接 DFS（予測 6n! または m!·n! と無矛盾だが未実施・5×7 は 604800 で現 DFS 設計なら重い）。THM-ROW の escape 解析を m 側（行アフィン性）に拡張した場合の (m,4) m 偶との接続。"
date: 2026-12-25
session: 2026-12-25 1045z fastlane (1825z update, task 2)
---

# E_m×E_n（m 奇）の自己同型群の完全分類 THM-ODD-CLASS（K3257 open の解決・前編）

## 主張（proved・全称・紙証明＋有限機械アンカー）

1. **THM-ODD-CLASS**: m ≥ 3 奇・n ≥ 3・n ∉ {m,4} ならば
   Aut(E_m×E_n) = S_m×S_n（grid 群・m!·n!）。
   - OO n ≥ m+4: 最小類 = 短い側ペアのみ（K3257）→ LEM-A+LEM-B。
   - OO n = m+2: タイ（列ペア+交差語）→ TIE-SIG-OO で族分離し
     列ペア側に LEM-A。
   - OE n ≥ 2m: n=2m はタイ（行語+列ペア）→ TIE-SIG-OE、
     n>2m は列ペアのみ → LEM-A。
   - OE 6 ≤ n < 2m: 最小類 = 行語 → THM-ROW（wt-n クラス純度＋
     wt-2m クラスの 2-per-row 解析・n≠4 ⟹ escape なし）。
   - n < m: 転置。
2. **補題**:
   - LEM-A（column coherence）: 列ペアを含む最小類では
     I_F((i,j)) = star_j（i 非依存・j で決まる）から
     π(i,j) = (ρ_j(i), τ(j))。
   - LEM-B（row independence）: m 奇 ≥ 3 ならば ρ_j ≡ ρ
     （奇パリティ・E_m の S_m 分離・2-集合固定の 3 事実）。
   - TIE-SIG-OO/OE: タイ最小類の ∧-signature 公式（完全分離）。
   - THM-ROW: 行語最小類での 2-per-row escape は n=4 のときのみ。
3. **E34-RM**: E_3×E_4 ≅ 穿孔 RM(1,4)（{3}×F_2² を穿孔）。
   Aut = 穿孔コセット安定化子
   (x,y)↦(Ax⊕t_x, Cx⊕Dy⊕t_y)・|Aut| = 6·6·16·4 = 2304。
   全要素 (σ,ρ_i) 形。full 12-cycle 192 = grid 12 + exotic 180。
4. **COR-CYC-E3**: E_3×E_n が cyclic ⟺ 3∤n
   （3∤n: witness (i+1,j+1)・3|n: grid のみ＋型ペア論法）。
5. **AUT-M4（予想 → K3273 で解決）**: m 奇 ≥3 で
   |Aut(E_m×E_4)| = 24·4^{m−1}·m!
   （m=3: 2304 ✓・m=5: 737280 ✓・m≥7 は K3273 THM-AUT4N-ODD
   の転置双対で全称証明済み・2026-12-25 1825z）。

## 新確定値（computed・完了法 DFS・有限完全・決定的）

- |Aut(E_3×E_4)| = 2304・full 192（exotic 180 を含む初の非 grid
  full-cycle 内訳）。
- |Aut(E_5×E_6)| = 86400 = |S_5×S_6|（THM-ROW の無 leak を m=5 で
  機械確定・full 2880）。
- |Aut(E_5×E_4)| = 737280 = 24·4⁴·5!（n=4 leak 家族の m=5 初値・
  full 36864）。
- (3,n) n=3..8・(6,3): 72/2304/720/4320/30240/241920/4320
  （n≥5 は 6·n! と完全一致）。
- 観測: 全 cyclic ケースで #full-cycles = |Aut|/N
  （6 ケースで成立・閉形式は open）。

## 検証（computed・有限完全・決定的）

単一ファイル検証器（stdlib のみ・約39秒・再実行 byte-identical
2回・meta.elapsed_sec 以外）が 13 checks ALL PASS:
重量ヒストグラム回帰・K3257 XMIN-GEN 回帰 15 対・TIE-SIG 公式
（(3,5),(5,7),(7,9),(3,6),(5,10)）・転置同型・(4,4)/(3,4)
コントラスト・純度掃引 24 対（(3,7)..(7,11)/(3,8)..(5,14)/
(5,6)..(9,6)/(3,4),(5,4),(7,4)）・星構造 8 対・LEM-B 3 事実
（m=3,5,7）・DFS 9 ケース・S_m×S_n 包含（生成元 11 対＋全要素）・
E34（穿孔RM 同型・stab=Aut・full 内訳）・CYC-E3（witness 9＋
型ペア掃引）・pinning 標本（(5,6),(5,7)・混合 ρ_j 全滅）。

## エピステミック状態

THM-ODD-CLASS は紙証明（補題は全称）＋有限機械アンカー
（m=3 行 n≤8 の DFS 完全一致・(5,6)/(5,4) の DFS・掃引・標本）。
AUT-M4 は K3273 で解決済み（2026-12-25 1825z・m 奇 ≥ 3 全称証明）。
E34-RM・COR-CYC-E3 は
証明＋機械確認。両側偶非正方（m,n ≥ 6）の Aut は K3274 で解決
（2026-12-25 1825z task 2・Aut = S_m×S_n 全称）。
11×11 空盤の勝敗 UNKNOWN は不変・verdicts 不消費。
