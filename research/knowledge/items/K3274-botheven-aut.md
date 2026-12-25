---
id: K3274-botheven-aut
kind: theorem-package
status: proved
topics: code, product-code, grid, automorphism-group, minimum-words, ekR, johnson-graph, column-weight-profile, kernel-enumeration, parity-dichotomy, classification, leak
aliases: [both-even non-square automorphism classification, THM-BOTH-EVEN Aut E_m x E_n = S_m x S_n for even 6 <= m < n, Aut E_6 x E_8 = 29030400, Aut E_6 x E_10, Aut E_8 x E_10, Aut E_6 x E_12 tie case, weight 2n class row pairs plus v-t0 words, column weight profile separates row pairs from v-quads, no |u| between 4 and m-2 solutions, diagonal kernel via 2-subset faithfulness, COR-NONSQUARE-CLASS Aut exceeds grid iff min side 4, non-square product code automorphism classification complete]
relations:
  - type: resolves-open
    target: K3258
    note: "残 open「両側偶・非正方で m,n ≥ 6 の Aut 完全分類（(6,8) 型）」を解決: THM-BOTH-EVEN が m,n 偶・6 ≤ m < n で Aut = S_m×S_n を全称証明（leak なし・tie ケース (6,12)/(6,18)/(8,16) 等も列重量プロファイルで閉じる）。K3258 THM-ODD-CLASS（m 奇）・K3273（(4,·) leak 族）と合わせて非正方分類が完成。"
  - type: related
    target: K3273
    note: "直前の (4,·) 族決定に続き非正方分類の最後の空白を埋める。m=4 では E_4 = RM(1,2) のアフィン性が列毎並進 g(j) を吸収して核が巨大化（G_n/H_n・leak）するが、m ≥ 6 では E_m がアフィンでなく重量 2n クラスの行ペア語が核の対角性を強制する機構の対比。K3273 open_questions の「両側偶 m,n ≥ 6 非正方」を本項目が閉鎖。"
  - type: related
    target: K3255
    note: "正方 (m,m) は (S_m×S_m)⋊C_2（m ≠ 4）で転置の C_2 が乗るが、非正方 (m,n) には転置がなく grid そのもの（min 辺 = 4 のときを除く）。正方/非正方で Aut の形が分かれる構図の非正方側の完成。"
  - type: related
    target: K3257
    note: "最小類 = 短辺ペア（列ペア）は XMIN-GEN と整合（両側偶でも同じ）。本項目は重量 2n クラス（行ペア ∪ v-t0）の解析を追加し、最小類 2 つで Aut を閉じた。"
  - type: related
    target: K3256
    note: "leak の不在の証明例: (6,8) では非対角列毎置換が行ペア語で必ず排除される（500 標本・基底語）。アフィン性（E_4 = RM(1,2)）が Aut 超過の必要条件であることの (4,·) 以外側からの裏付け。"
  - type: related
    target: K3234
    note: "両偶 m,n ≥ 6 非正方の Aut = S_m×S_n は thread B K3234（0245z 先行）の generic 行（m,n ≥ 5・m ≠ n）に含まれる（K3277 R5 で照合）。"
  - type: related
    target: K3277
    note: "thread A/B 重複照合の記録。"
artifacts:
  - research/experiments/botheven-aut-1825z-20261225/README.md
  - research/experiments/botheven-aut-1825z-20261225/scripts/verify_botheven_complete.py
  - research/experiments/botheven-aut-1825z-20261225/outputs/botheven_complete_verify.json
  - research/experiments/botheven-aut-1825z-20261225/outputs/botheven_complete_verify.log
open_questions: "両側偶で m=4 の (4,4) 正方は K3254/K3255 領域のまま。重量 2n クラスの v-t0 語（tie ケース）の内部構造（Johnson graph J(n,t0) 上のクリーック構造）が 11×11 探索の枝刈りに使えるか。非正方分類の完成を受けて、次の未開領域は正方 m=4（Aut(E_4×E_4) の完全決定・K3254 の AGL(4,2) 内 G_4 = 9216 を超えるか）と、leak 族・grid 族を横断する full-cycle 計数の一般則（K3260 路線・奇 n ≥ 7 の単一類を含む）。"
date: 2026-12-25
session: 2026-12-25 1825z fastlane (task 2)
---

# BOTHEVEN-AUT: 両側偶・非正方の Aut 完全決定 THM-BOTH-EVEN（K3258 残 open の解決・非正方分類の完成）

## 主張（proved・全称・初等証明＋有限機械アンカー）

1. **THM-BOTH-EVEN**: m,n 偶・6 ≤ m < n なら
   **Aut(E_m×E_n) = S_m×S_n**（grid 群・**|Aut| = m!·n!**）。
   新規確定値: **|Aut(E_6×E_8)| = 29,030,400**・
   (6,10) = 2,612,736,000・(8,10) = 146,313,216,000・
   (8,12) = 19,402,492,800・(6,12) = 2,905,943,040。
   tie ケース（2n/m が偶整数: (6,12)・(6,18)・(8,16) 等）も例外なし。
2. **COR-NONSQUARE-CLASS（合成）**: 非正方 E_m×E_n（m,n ≥ 3・
   m ≠ n）の Aut 分類が完成: **Aut ≠ S_m×S_n ⟺ min(m,n) = 4**
   （他辺奇 = H_n = 24·4^{m−1}·m!・他辺偶 ≥ 6 = G_n・K3273）。
   正方は K3255 領域。

## 証明の柱

(i) **最小類 = 重量 2m の列ペア語 C(n,2) 個（一意）**:
(|u|,|v|) 重量解析 wt = a(n−b)+(m−a)b で 2m 解は (0,2)/(m,n−2)
のみ。share-graph J(n,2) のサイズ n−1 クリーク = n 個の star
（EKR）で Aut ↠ S_n・核 = 列毎置換（S_a∩S_b = {R_ab}・
supp(R_ab)∧supp(R_ac) = 列 a）。
(ii) **重量 2n クラス**: 解は行ペア (2,0)/(m−2,n) と
b ∈ [2,n−2] では a ∈ {0,m} のみ（a=2 は b=0 のみ・
a ∈ [4,m−2] は a(b) = (2n−mb)/(n−2b) が b=2 で (0,2) 未満・
単調減少で偶数解なし・b > n/2 は鏡映）。a=0 ⟺ b = t0 = 2n/m
（偶整数のとき tie）。**列重量プロファイル**（行ペア = 全列 2・
v-t0 語 = 列 0/m）で両者を区別 ⟹ 行ペア語の像 ∈ C なら像 = 行ペア
⟹ ρ_j(S) が j 非依存 ⟹ ρ_j = σ（2-集合作用の忠実性・m ≥ 5）
⟹ **核 = 対角 S_m**。
(iii) |Aut| = m!·n! と grid 位数一致 ⟹ Aut = S_m×S_n。

## 検証（computed・有限完全・決定的）

単一ファイル検証器（stdlibのみ・約1秒・再実行 byte-identical
2回・meta.elapsed_sec 以外）が **8 checks ALL PASS**:

- code_invariants: (6,8),(6,10),(8,10),(8,12),(6,12) の完全列挙
  （dim ≤ 17）: 最小類 = 列ペア・重量 2n クラス = 行ペア ∪ v-t0
  （集合一致）・重量解構造・プロファイル分離。
- arith_histogram: (6,18) tie・(10,14) 非 tie の算術確認。
- spine_stars: Bron-Kerbosch で J(n,2) の全 maximal clique
  （n ≤ 12）: (n−1)-clique = star ちょうど・脊柱の集合恒等式。
- kernel_reduction: 忠実性 S_6/S_8 全数・非対角列毎置換 500 標本
  全て行ペアで排除・j 非依存含意。
- diagonal_membership: (6,8) 全 720 σ × 基底語・(8,10) 2000 標本。
- tie_case: (6,12) 重量 24 クラス = 15+495 語・プロファイル分離・
  行ペアの像は行ペアに限定。
- m4_contrast: (4,6) leak 再確認（非対角列毎アフィン並進 ∈ Aut）と
  (6,8) 排除・位数対比・K3221/K3273 回帰。
- published_regression: |Aut| 閉形式・K3258/K3255 整合。

## エピステミック状態

THM-BOTH-EVEN は全称証明（初等・紙）。機械は有限アンカー
（完全列挙 5 ケース・クリーク完全 n ≤ 12・忠実性 m ≤ 8 全数・
非対角排除は標本）。m ≥ 10 の対角所属は紙証明（行置換は E_m を
保存する自明な論法）+ 標本。n ≥ 14 の EKR は紙。11×11 空盤の
勝敗 UNKNOWN は不変・verdicts は不消費。
