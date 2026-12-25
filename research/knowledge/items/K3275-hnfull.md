---
id: K3275-hnfull
kind: theorem-package
status: proved
topics: code, product-code, grid, automorphism-group, affine-group, leak, cyclic-code, full-cycle, conjugacy-class, regular-cyclic-subgroup, permutation-group, orbit-structure, translation-map, parity-dichotomy, counting-formula
aliases: [H_n full 4n-cycle complete characterization, THM-HN-FULL criterion ord A 2 tau n-cycle (A+I)G nonzero, COR-SINGLE-CLASS #full H_n = 3 (n-1)! 4^n/2 = |H_n|/(4n), single conjugacy class of full 4n-cycles all odd n >= 3, full cycle count n=7 17694720, full cycle count n=9 15854469120, full cycle count n=11 22830435532800, full cycle count n=13 48217879845273600, leak family ratio complete odd 1 even 0, c^(2n) column translation T_(A+I)G, orbit column point count m_i in {3,4} single orbit, D nonzero implies full D zero order at most 2n, ord A 1 or 3 order at most 3n]
relations:
  - type: resolves-open
    target: K3273
    note: "K3273 open_questions「奇 n ≥ 7 で #full(H_n) = |H_n|/(4n)（単一類）か」を解決: COR-SINGLE-CLASS が #full(H_n) = 3·(n−1)!·4^n/2 = |H_n|/(4n) を全奇数 n ≥ 3 で全称証明し、COR-RATIO の奇数側が全 n で ratio 1 に確定（leak 家族 ratio 完成形: 奇 n ≥ 3 は 1・偶 n ≥ 6 は 0 = K3273 COR-NO4N）。EQUAL-CHAR (i)+(ii) の直接認証は不要（計数から従う）。"
  - type: resolves-open
    target: K3260
    note: "K3260 open#1 の残部「奇 n ≥ 7 の leak 家族 H_n での単一類検査」を解決: THM-COUNT に #full = |H_n|/(4n) を代入すると類数 1（EQUAL-CHAR 等号・(i) R 上推移 + (ii) μ 全射が従う）。THM-HN-FULL は H_n の full 4n-cycle の明示的特徴づけとして APP-LEAK テンプレートの計数版。"
  - type: related
    target: K3258
    note: "K3258 の観測「全 cyclic ケースで #full-cycles = |Aut|/N」の (4, 奇 n) leak 族での全称裏付け（n=3: 192・n=5: 36864 は K3258 DFS 値と一致）。一般 grid 族（S_m×S_n）への拡張は open のまま。"
  - type: related
    target: K3297
    note: "(4, 奇 n) の #full = |Aut|/(4n)・単一類は thread B が扱っていない結果（K3234 は #full を扱わない）で重複なし。K3297 R4 が (4,5) で独立に #full = 36,864・|C(c0)| = 20 を機械確認（2026-12-25 2030z リナンバー: 旧 K3277-emxen-grid-reconcile）。merged open: k≥3 への #full 単一類理論の拡張。"
  - type: related
    target: K3278
    note: "THM-HN-FULL criterion（ord A = 2）と LEM-HN-SIGN（ord-2 A は非零 3 点上の互換で sign(A) = −1）を合わせると全 full 4n-cycle は奇置換（n 奇でも sign(A)^n = −1）で R(H_n∩A_{4n}) = ∅。H_n∩A の構造（指数 2・|·| = 3·4^n·n!）も K3278。open「偶 n 側 G_n の欠陥モード分解」への寄与: G_n ≤ A_{4n}（K3278 COR-GN-EVEN）なので非 cyclic 性は criterion 消滅と符号論の二重説明。"
artifacts:
  - research/experiments/hnfull-1825z-20261225/README.md
  - research/experiments/hnfull-1825z-20261225/scripts/verify_hnfull.py
  - research/experiments/hnfull-1825z-20261225/outputs/hnfull_verify.json
  - research/experiments/hnfull-1825z-20261225/outputs/hnfull_verify.log
open_questions: "偶 n 側 G_n は full 4n-cycle を持たない（K3273 COR-NO4N・R(G_n) = ∅）が、その欠陥モード分解（K3260 の乗数欠陥/多軌道欠陥の2モード枠組みでの位置づけ・n=6,8 での直接検査）は未整理。H_n の (i) R 上推移性・(ii) μ 全射の直接構造認証（計数ルートなしで EQUAL-CHAR を示す構造証明・K3260 APP-LEAK テンプレートの一般奇数 n への適用）。一般 leak/grid 族への full-cycle 計数一般則の拡張（K3258 観測の一般則化・E_m 側がアフィンでない場合の積公式の有無）。"
date: 2026-12-25
session: 2026-12-25 1825z fastlane (task 3)
---

# HNFULL: H_n = Aut(E_4×E_n)（n 奇）の full 4n-cycle 完全特徴づけと単一共役類（K3273 open・K3260 open#1 残部の解決）

## 主張（proved・全称・初等証明＋有限機械アンカー）

1. **THM-HN-FULL**: n ≥ 3 奇・π = (A,g,τ) ∈ H_n = Aut(E_4×E_n)
   （K3273 THM-AUT4N-ODD・A ∈ GL(2,2)・g: Z_n → F₂²・τ ∈ S_n）に対し
   **π が full 4n-cycle ⟺ [ord A = 2 かつ τ は n-cycle かつ (A+I)G ≠ 0]**
   （G = XOR_j g(j)）。
2. **COR-SINGLE-CLASS**: 全奇数 n ≥ 3 で
   **#full(H_n) = 3·(n−1)!·4^n/2 = |H_n|/(4n)**
   ⟹ K3260 THM-COUNT により full 4n-cycle は H_n 内で
   **ちょうど 1 つの共役類**（EQUAL-CHAR 等号・(i) R 上推移 + (ii) μ 全射が従う）。
   n=3: 192 ✓・n=5: 36864 ✓（K3258 DFS 値）・n=7: 17,694,720・
   n=9: 15,854,469,120・n=11: 22,830,435,532,800・
   n=13: 48,217,879,845,273,600（新規確定値）。
3. **leak 家族 ratio 完成形**: (4,n) 族の full-cycle ratio は全 n で確定
   （奇 n ≥ 3 は 1・偶 n ≥ 6 は 0 = K3273 COR-NO4N）。

## 証明の柱

(i) c²(x,j) = (x ⊕ Ag(j) ⊕ g(j+1), τ²(j))（A² = I）。
    τ = τ₀（j ↦ j+1）の下で列成分は並進 h(j) = Ag(j) ⊕ g(j+1)。
(ii) n 奇 ⟹ 歩幅 2 の列巡回は n ステップで全列を一周 ⟹
     **c^{2n} = 全列並進 T_{(A+I)G}**（XOR 累積）。
(iii) D := (A+I)G ≠ 0 ⟹ T_D は固定点なし ⟹ 各 c-軌道の列当たり点数
     m_i ∈ {3,4}（m_i ∈ {1,2} は c^{2n} の固定点を含む）⟹ Σm_i = 4 から
     単一軌道 = full 4n-cycle。
(iv) D = 0 ⟹ c^{2n} = id ⟹ ord ≤ 2n < 4n。
(v) ord A ∈ {1,3} ⟹ c^n の列毎位数 ≤ 3 ⟹ ord ≤ 3n < 4n。
(vi) τ は n-cycle 必須（full ⟹ 列射影も既約）・n-cycle 間の差は
     S_n 共役で吸収（good-g 個数の τ 非依存性）。
(vii) 計数: ord-2 の A は 3 個・各 A で (A+I)G ≠ 0 ⟺ G ∉ ker(A+I)
     = {0, v}（2/4）⟹ good g は 4^n/2 個・τ は (n−1)! 個。
(viii) 単一類: K3260 THM-COUNT に #full = |H_n|/(4n) を代入 ⟹ 類数 1。

## 検証（computed・有限完全・決定的）

単一ファイル検証器（stdlib のみ・約 2 秒・決定的・別 cwd 再実行で
log byte-identical・JSON は meta.elapsed_sec 以外一致）が
**7 checks ALL PASS**:

- criterion_full: n ∈ {3,5,7} で全 A (6) × 全 g (4^n) の完全列挙・
  両方向含意（n=7 は 98,304 対）。
- criterion_sample_n9: n=9 は 6×4⁹ = 1.57M が重いため 20,000 標本で
  両方向含意。
- tau_necessity_conj: 非 n-cycle τ は 2,000 標本で全滅・追加 n-cycle
  2 種 × ord-2 A で good-g = 4⁷/2（共役不変性）。
- orbit_structure: D≠0 は 300 標本全て単一 4n-cycle・D=0 は max ≤ 2n・
  ord-3 は max ≤ 3n（各 300 標本）。
- count_formula: n=3..13 の閉形式・|Aut|/(4n) 一致・既知値回帰
  （192・36864・17,694,720・15,854,469,120・495,452,160）。
- single_class_application: K3260 THM-COUNT 適用で類数 1（n=3..11）・
  leak 家族 ratio 完成形。
- published_regression: K3258 (192/36864)・K3273 (495,452,160)・
  K3260 THM-COUNT・K3225 CRT 整合。

## エピステミック状態

THM-HN-FULL・COR-SINGLE-CLASS は全称証明（初等・紙）。機械は
n ∈ {3,5,7} 完全・n=9 標本の有限アンカー（証明の代替ではない）。
n ≥ 9 の個別値は証明済み閉形式の代入。11×11 空盤の勝敗 UNKNOWN は
不変・verdicts は不消費。
