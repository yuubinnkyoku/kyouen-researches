# hnfull-1825z-20261225 — H_n の full 4n-cycle 完全特徴づけと単一共役類 (THM-HN-FULL)

セッション: 2026-12-25 1825z fastlane (task 3)
claim: `research/knowledge/claims/claim-2026-12-25-1825z-hnfull.md`
K項目: K3275 (新規)・K3273 / K3260 / K3258 最小更新

## 主張

**THM-HN-FULL** (証明済み・全称)。n 奇 ≥ 3 とし、H_n = Aut(E_4×E_n) = ((F₂²)ⁿ) ⋊ (GL(2,2)×S_n) (K3273) の元 π = (A,g,τ) に対し:

> π が full 4n-cycle ⟺ [ord A = 2 かつ τ は n-cycle かつ (A+I)G ≠ 0]　(G = XOR_j g(j))

**COR-SINGLE-CLASS** (証明済み・全称)。全奇数 n ≥ 3 で

> #full(H_n) = 3·(n−1)!·4ⁿ/2 = |H_n|/(4n)

であり、K3260 THM-COUNT により full 4n-cycle は H_n 内でちょうど 1 つの共役類 (EQUAL-CHAR の等号ケース)。

既知値回帰: n=3: 192 ✓ (K3258)、n=5: 36864 ✓ (K3258)。新規確定値: n=7: 17,694,720、n=9: 15,854,469,120、n=11: 3·10!·2²¹ = 22,830,435,532,800、n=13: 3·12!·2²⁵ = 48,217,879,845,273,600。

leak 家族 ((4,n) 族) の full-cycle ratio はこれで全 n で確定: 奇 n ≥ 3 は 1 (単一類)、偶 n ≥ 6 は 0 (K3273 COR-NO4N)。

## 証明の骨格

点は (x,j)、x ∈ F₂² = {0,1,2,3}、j ∈ Z_n。π(x,j) = (Ax ⊕ g(j), τ(j))。

1. **2 乗の計算** (A² = I 仮定下): c²(x,j) = (x ⊕ Ag(j) ⊕ g(j+1), τ²(j))。τ = τ₀ (j ↦ j+1) なら列成分は固定の並進 h(j) = Ag(j)⊕g(j+1) で j+2 へ。
2. **c^{2n} = 全列並進**: n 奇なので歩幅 2 の列巡回は n ステップで全列を一周し、XOR 累積は (A+I)G。よって c^{2n} = T_{(A+I)G}。
3. **D ≠ 0 ⟹ full**: T_D (D≠0) は固定点なし。軌道は各列の点を 3 個以上 4 個以下含み、Σ m_i = 4n から単一軌道、すなわち full 4n-cycle。
4. **D = 0 ⟹ 非 full**: c^{2n} = id ⟹ ord ≤ 2n < 4n (n ≥ 3)。
5. **ord A ∈ {1,3} ⟹ 非 full**: c^n の列毎の作用位数 ≤ 3 ⟹ ord ≤ 3n < 4n。
6. **τ は n-cycle 必須**: full cycle は点集合全体で既約なので列置換 τ も n-cycle。n-cycle 間の差は S_n 共役で吸収され、good-g の個数は τ に依存しない (共役不変性、検証済み)。
7. **計数**: ord-2 の A は 3 個、各 A につき (A+I)G ≠ 0 となる g はちょうど半分 (G ↦ (A+I)G が F₂² 上の全射なので、(A+I)G = 0 ⟺ G ∈ ker(A+I) = {0, v} で 2/4)。よって 3·4ⁿ/2。τ は (n−1)! 個。積が COR-SINGLE-CLASS の式。
8. **単一類**: K3260 THM-COUNT (類数 = #full / (|Aut|/N)) に代入すると 1。

## 検証

`scripts/verify_hnfull.py` (stdlib のみ・決定的・約 2 秒)。

7 checks ALL PASS:

| check | 内容 |
|---|---|
| criterion_full | n ∈ {3,5,7} で全 A (6) × 全 g (4ⁿ) の完全列挙・両方向含意 (n=7 は 98,304 対) |
| criterion_sample_n9 | n=9 は 6×4⁹=1.57M が重いので 20,000 標本で両方向含意 |
| tau_necessity_conj | 非 n-cycle τ は 2,000 標本で全滅・追加 n-cycle 2 種 × ord-2 A 3 個で good-g 数共役不変 (4⁷/2) |
| orbit_structure | D≠0 は 300 標本全て単一 4n-cycle・D=0 は max ≤ 2n・ord-3 は max ≤ 3n |
| count_formula | n=3..13 の閉形式・\|Aut\|/(4n) 一致・既知値回帰 (192, 36864, 17,694,720, 15,854,469,120, 495,452,160) |
| single_class_application | K3260 THM-COUNT 適用で類数 1 (n=3..11)・leak 家族 ratio 完成形 |
| published_regression | K3258・K3273・K3260・K3225 CRT 整合 |

決定性: /tmp に copy して別 cwd で再実行、log byte-identical・JSON は meta.elapsed_sec 以外完全一致を確認済み。

## エピステミック状態

- THM-HN-FULL・COR-SINGLE-CLASS: **全称証明済み** (上記 1–8)。検証は有限アンカー (n=3,5,7 完全・n=9 標本) であり、証明の代替ではない。
- n=9 以上の個別値は閉形式による算出 (証明済み式の代入)。
- 偶 n 側 G_n の full-cycle は 0 (K3273 COR-NO4N) だが類構造の記述は別課題 (open)。

## ファイル

- `scripts/verify_hnfull.py` — 検証器
- `outputs/hnfull_verify.log` — 実行ログ (ALL_PASS 7/7)
- `outputs/hnfull_verify.json` — 機械可読結果
- `MANIFEST-sha256` — ハッシュ
