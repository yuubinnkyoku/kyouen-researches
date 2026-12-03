# w106: f=4 での死の構造 (定理 D₄・衝突素数なし・witness 飢餓 ⊆ {2,3,5})

## 目的

K1581 (f=2)・K1584 (f=3) の「f ≥ 4 への一般化」の空白を、f = 4 (q = p⁴) について解決する。
K1574/K1575 は崩壊の数値を f 乗写像規準で計算していたが、f=4 の死の構造
(どのパターンがなぜ死ぬか) は未特徴付けだった。特に K1584 §9 は
「f=4 では強制死が復帰する見込み・衝突素数は p = 17?」と予言しており、本項はその検証となる
(結果: 強制死は復帰するが、衝突素数は 17 ではなく**存在しない**)。

- 証明: proof.md (補題 S₄・補題 B₄・K1₄・K2₄・定理 D₄・L₄・単調性、全称証明つき)
- 検証器: w106.js (w102/w104 コアを不改変複製 + powImageData(M,f) 汎用化・pinState4・forcingFlag4・strictlyBlocked4)
- 出力: outputs/w106_d4_*.txt (k = 4..50 両側、3 分割)

## 主結果 (定理 D₄)

実現パターン P (両側・任意の k ≥ 4) について:

**dead₄(P) ⟺ flag₄(P) ∨ tw3(P) ∨ tw5′(P) ∨ tw2(P)**

- **flag₄ (強制死・復帰)**: ns-on 座標 d で NPGL: 4 | d / GSPLIT: 2 | d、または
  奇素因数 p ≢ 1 (mod 8) (K1574 定理 S と一致。f=2 の「p ≡ 3 (mod 4)」の拡張)。
- **tw3** = A₃/ε^s₃ off、**tw5′** = A₅/ε^s₅ off 単独、
  **tw2** = A₄ ∨ A₈ ∨ A₁₆ off (NPGL) / ε^s₂ ∨ ε^s₄ ∨ ε^s₈ off (GSPLIT)。
- **衝突素数は f=4 に存在しない** ((p−1)/gcd(4,p−1) = 2 に奇素数解なし。
  K1584 の「p = 17?」予言の訂正: fourth(17) = {±1,±4})。よって LDC₄ はキラーのみ。
- **tw5′ の簡素化**: fourth(5) = {1} 単独なので A₅ off だけでキラー (m=5) が成立。
  f=2 の tw5 (A₅∧B₅ off ∧ 5|k) と違い 5 | k も B₅ off も不要。
- **2-slack の深さ拡張**: fourth(2^a) = {1} (a ≤ 4) により J₄ = max(j₂, min(a₂,4))、
  f=2 の深さ 3 から深さ 4 へ。
- **witness (定理 L₄)**: 飢餓 witness ⊆ {2,3,5} かつ witness-p ⟺ tw-p、
  forcing 死の witness は flag₄ の bad 素数 (≡ 1 以外 (mod 8) と 2)。
- **単調性 (新規)**: fourth ⊆ QR より **dead₂ ⟹ dead₄** (f=3 とは非比較。
  転移行列 DDA = 0、f=2 forcing 2,109 個は全て f=4 でも死)。

f=4 崩壊数は 4 乗列挙なしのパターン局所条件判定に帰着 (collapse_f4 = collapse_f1 − #(dead₄))。

## 結果 (k = 4..50 両側)

| 指標 | 値 |
|---|---|
| 実現パターン | 5,267 |
| dead₄ | 4,714 (89.5%) = forcing 2,631 + キラー 2,083 |
| キラー内訳 | 2-slack 926 / 3-block 837 / 5-block 320 / 複合 0 / B 型 0 |
| 補題 B₄ (規則 vs 全数列挙) | 79,272 OK / 違反 0 |
| 定理 D₄ LDC₄ (述語 vs ground truth) | 5,267 OK / 違反 0 |
| 定理 D₄ パターン形式 | 5,267 OK / 違反 0 |
| tw ⟹ dead (W₄) | 4,554 OK / 違反 0 |
| 構成的生存 (成功 ⟺ 生存) | 553 OK / 違反 0 (死は全て全体検証で失敗・局所失敗 0) |
| 補題 S₄ (非 forcing ⟹ s ∈ C ∩ fourth) | 2,636 OK / 違反 0 |
| flag₄ ⟺ s ∉ fourth | 5,267 OK / 違反 0 |
| witness (存在・飢餓 ⟺ tw・bad 素数) | 4,714 OK / 違反 0 |
| 単調性 (dead₂ ⟹ dead₄) | 違反 0 (DDA = 0) |

回帰: 実現 5,267 は w104 と同一列挙、dead₃ = 933・f=2 forcing = 2,109 は
w102/w104 公表値と完全一致 (独立実装による再計算)。転移行列 (f2,f3,f4):
AAA 417 / AAD 368 / ADA 136 / ADD 100 / DAD 3,549 / DDD 697 / DDA 0。
f=3 死で f=4 生存 136 (7 衝突・3-slack の非転移)、f=4 のみの死 368。

per-k ハイライト (詳細は outputs): k=17 は flag 0 (17 ≡ 1 (mod 8) で
ns-on 座標が bad 素数を持たない) で全死がキラー (NPGL 45 = 2sl 12 + 3blk 24 + 5blk 9)。
k=50 (NPGL): flag 48 + キラー 66。k=4 (NPGL): flag 2 + 3-block 1 のみ。

## f=2/f=3 との違い (proof.md §7 の対応表)

- −1 が p ≢ 1 (mod 8) で非 4 乗 → 強制死復帰 (f=3 にはなかった)。
- unpinned ブロック素数が 3 に 5 を追加 (fourth(3) = fourth(5) = {1})。
- 衝突素数なし → LDC はキラーのみ (f=2 の 5 衝突・f=3 の 7 衝突に対応する項が消滅)。
- tw5 が A₅ off 単独に簡素化 (f=2 は A₅∧B₅ off ∧ 5|k)。
- 2-slack 深さ 3 → 4。
- dead₂ ⟹ dead₄ の単調性 (f=3 とは非比較)。
- 一般 f の素数分類 (ブロック: (p−1) | f・衝突: (p−1)/gcd(f,p−1) = 2・
  −1 非 f 乗: v₂(p−1) ≤ v₂(f)・2-primary 深さ v₂(f)+2) は K1587 として分離。

## 限界

- 機械検証は有限 (k ≤ 50)。定理は全称。
- f=6 の完全な D₆ (キラー構造・衝突の実現性・witness) は予想の段階 (§7 の f=6 予言)。
- 11×11 は全時点 UNKNOWN・verdict 不消費。check.py/build.py は本環境では未実行
  (repo は GitHub API 経由のみで操作、sandbox に clone なし)。
