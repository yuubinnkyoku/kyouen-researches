---
id: K1586
title: "f=4 (q=p⁴) パターン死の構造 IV: 定理 D₄ — 実現パターンの f=4 死 ⟺ flag₄ (ns-on 座標 d で NPGL: 4|d / GSPLIT: 2|d ∨ 奇素因数 p ≢ 1 (mod 8)、K1574 定理 S と一致) ∨ tw3 (A₃/ε^s₃ off) ∨ tw5′ (A₅/ε^s₅ off 単独 — fourth(5)={1} により f=2 と違い 5|k ∧ B₅ off が不要) ∨ tw2 (A₄/A₈/A₁₆・ε^s₂/ε^s₄/ε^s₈ off、2-slack 深さは f=2 の 3 から 4 へ拡張)。**f=4 には衝突素数が存在しない** ((p−1)/gcd(4,p−1)=2 に奇素数解なし、K1584 の「p=17?」予言の訂正: fourth(17)={±1,±4}) ので LDC₄ はキラーのみ。補題 B₄ (ブロック規則: p=2 は e=1 ∨ (σ=ε₂^true ∧ e≤J₄)、J₄=max(j₂,min(a₂,4))・pinned は σ=ε_p ∧ e≤j_p・unpinned は {3,5} の σ=+1 ∧ e=1 のみ)、K1₄ (B 型キラー実現せず・機械 0)、K2₄ (A 型キラーの非被覆ソースは 2-slack/3-block/5-block)、補題 S₄ (非 forcing ⟹ s ∈ C ∩ fourth・真符号)、定理 L₄ (飢餓 witness ⊆ {2,3,5} かつ witness-p ⟺ tw-p・forcing 死の witness は bad 素数)、**単調性 dead₂ ⟹ dead₄** (fourth ⊆ QR・f=3 とは非比較)。k=4..50 両側 5,267 実現パターンで D₄・B₄・構成的生存・S₄・L₄・キラー構造すべて違反 0、dead₃=933・f=2 forcing=2,109 は w102/w104 公表値と完全一致"
kind: proposition
status: proved
topics: [pgl2-psl2-combinatorics, verification, combinatorial-patterns, number-theory]
aliases: [w106, f4-death-structure, theorem-d4-fourth-powers]
relations:
  - type: extends
    target: K1581
    note: "LDC 枠組み (u 座標・局所許容集合・厳密ブロック・キラー/衝突) を f=2 (平方) から f=4 (4 乗) に移植し、K1581/K1584 の「f ≥ 4 への帰着の一般化」の空白を f=4 について解決。単調性 dead₂ ⟹ dead₄ (fourth ⊆ QR) は f=2 死の全体が f=4 に転移することを確定。"
  - type: extends
    target: K1584
    note: "f=3 との構造対応表を完成 (強制死の復帰・ブロック素数 {3}→{3,5}・衝突素数 7→なし・tw5 の簡素化・2-slack 深さ 3→4)。K1584 §9 の「p=17?」衝突素数予言を訂正 (fourth(17)={±1,±4}、f=4 の衝突素数は存在しない)。"
  - type: depends_on
    target: K1574
    note: "flag₄ の条件 (x⁴ ≡ −1 (mod d) の可解性 ⟺ d の奇素因数 ≡ 1 (mod 8) ∧ v₂(d) ≤ 1) は K1574 定理 S と完全一致。f=2 の「p ≡ 3 (mod 4)」の 8 を法とする拡張。"
  - type: depends_on
    target: K1576
    note: "on-coset/繊維/円筒/pin (j_p, ε_p) の枠組みをそのまま使用 (QR を fourth に置き換え)。"
  - type: related
    target: K1585
    note: "witness calculus (定理 W) の f=4 版が定理 L₄: 飢餓 witness-p ⟺ tw-p は f=2 と同じ形で成立し、tw5′ の簡素化により witness-5 ⟺ A₅ off 単独となる。"
artifacts:
  - path: research/experiments/w106-f4-death-structure-20261203/proof.md
    role: proof
    note: "§0 fourth の構造 (2^a・奇素数・ブロック素数 {3,5}・衝突なし・−1 可解性)・§1 flag₄ と補題 S₄ (真符号)・§2 補題 B₄ (ブロック規則)・§3 実現性 K1₄/K2₄ (非被覆ソース・tw5′ 簡素化)・§4 定理 D₄ (LDC₄・パターン形式)・§5 定理 L₄ (witness)・§6 単調性と転移行列・§7 f=2/f=3 対応表と一般 f 分類 (f=6 予言)・§8 機械検証・§9 限界。"
  - path: research/experiments/w106-f4-death-structure-20261203/w106.js
    role: verifier
    note: "d4 モード: powImageData(M,f) 汎用化 (素数冪ごとの f 乗像と CRT membership)・pinState4 (p=2 の真符号)・forcingFlag4 (Prop R₄)・strictlyBlocked4 (規則) vs bruteBlocked4 (全数列挙) の照合・LDC₄ 述語・構成的生存 (U_p 全数探索 + CRT + su ∈ F ∩ fourth 検証)・witness4・twConditions・転移行列 (f2/f3/f4)。コアは w102.js/w104.js から不改変複製。"
  - path: research/experiments/w106-f4-death-structure-20261203/outputs/w106_d4_k4_36.txt
    role: data
    note: "k=4..36 両側: 実現 3,043・dead₄ 2,694 (flag 1,519 + キラー 1,175 [2sl/3blk/5blk])・B₄ 照合 39,625 OK・D₄ 3,043 OK・構成的生存 349 OK・S₄ 1,524 OK・飢餓 witness ⟺ tw 一致。collapse-check (f1−f4 = dead₄) 全 k 一致。"
  - path: research/experiments/w106-f4-death-structure-20261203/outputs/w106_d4_k37_45.txt
    role: data
    note: "k=37..45 両側 (新規 out-of-sample): 実現 1,374・dead₄ 1,250 (flag 710 + キラー 540)・全照合違反 0。k=42 は 3-block/5-block 中心、k=45 (9|k) は f=3 で B 型キラーが出た k だが f=4 では K1₄ により B 型 0。"
  - path: research/experiments/w106-f4-death-structure-20261203/outputs/w106_d4_k46_50.txt
    role: data
    note: "k=46..50 両側 (新規 out-of-sample): 実現 850・dead₄ 770 (flag 402 + キラー 368)・全照合違反 0。k=50 (NPGL): flag 48 + キラー 66 (2sl 21・3blk 36・5blk 9)。"
  - path: research/log/2026-12-03-w106-f4-death-structure.md
    role: log
scope: "f=1 パターン (NPGL/GSPLIT 両側) の f=4 死 (繊維が fourth(M) と交わらない) の構造。定理は全称、機械検証は k=4..50。"
evidence: "(1) **§0 fourth の構造 (証明)**: fourth(2^a) = {1} (a≤4) / 1+16Z (a≥5)、fourth(p) の位数 (p−1)/gcd(4,p−1)。ブロック素数 = {p 奇: (p−1) | 4} = {3,5}、衝突素数 = {p 奇: (p−1)/gcd(4,p−1) = 2} = ∅ (p≡3 mod 4 なら p=5 で矛盾、p≡1 mod 4 なら p=9 非素数)、−1 ∈ fourth(p^a) ⟺ p ≡ 1 (mod 8)。(2) **補題 S₄ (証明+機械)**: 非 forcing ⟹ s = CRT(ε_p/1) (真符号) ∈ C ∩ fourth (ε_p=−1 の pin は非 forcing で p ≡ 1 (mod 8) を強制、−1 ∈ fourth)。flag₄ ⟺ s ∉ fourth が 5,267/5,267。(3) **補題 B₄ (証明+機械 79,272 ペア)**: 厳密ブロックは p=2: e=1 ∨ (σ=ε₂^true ∧ e≤J₄)、J₄=max(j₂,min(a₂,4))、pinned: σ=ε_p ∧ e≤j_p、unpinned {3,5}: σ=+1 ∧ e=1、他 unpinned: なし。(4) **K1₄ (証明+機械 0 個)**: B 型キラーは r ≡ −1 (mod m) を強制し非実現。**K2₄ (証明+機械 2,083 構造照合)**: A 型キラーの非被覆ソースは (i) 2-slack (j₂<e₂≤min(a₂,4)、e₂≥2 → 純 2 冪座標 2^{e₂}∈sD が j₂<e₂ で off → tw2)、(ii) 3-block (3 unpinned ∧ v₃(m)=1 → tw3)、(iii) 5-block (5 unpinned ∧ v₅(m)=1 → tw5′=A₅ off 単独)。(5) **定理 D₄ (証明)**: (⟸) tw3/tw5′/tw2 はそれぞれ (3,+1)/(5,+1)/(2^{e₂},+1) キラーで (2^{e₂} の e₂≤4 で 1 mod 2^{e₂} ⊇ fourth(2^{a₂}))。(⟹) 非 forcing 死 ⟹ キラー (帰結 0.2: 衝突なし) ⟹ K2₄ のソース ⟹ tw。パターン形式 5,267/5,267。(6) **定理 L₄ (証明+機械)**: 飢餓 witness 集合 = tw 集合 (2,083/2,083 厳密一致)、forcing 死の witness は bad 素数のみ (≡1 以外 (mod 8) と 2)。(7) **単調性 (証明+機械)**: fourth ⊆ QR ⟹ dead₂ ⟹ dead₄ (f=2 forcing 2,109 → f=4 alive 0・転移行列 DDA=0)。f=3 とは非比較 (ADA 136・AAD 368)。(8) 機械検証 k=4..50 両側 5,267 実現パターン: 全照合違反 0。独立回帰: dead₃=933・f=2 forcing=2,109 は w102/w104 公表値と完全一致。collapse-check (f1−f4) 全 k 一致。"
---

## 定理

以下、NPGL/GSPLIT 両側・K1576/K1581 の規約 (M = L/2L、F = 繊維、pin・j_p・ε_p)。fourth(M) = {x⁴ : x ∈ (Z/M)*}、dead₄ = F ∩ fourth = ∅。

1. **補題 S₄**: 非 forcing 実現パターンで s = CRT(ε_p/1) (p=2 は真符号: j₂≤1 の −1 pin は空虚、j₂≥2 の ε₂=−1 は forcing) が C ∩ fourth(M) に属する。flag₄ ⟺ C ∩ fourth = ∅ ⟺ s ∉ fourth(M)。
2. **補題 B₄ (厳密ブロックの特徴付け)**: 円筒 c=(m,σ) が素数 p でブロックする条件: p=2: e=1 ∨ (σ=ε₂^true ∧ e≤J₄)、J₄=max(j₂,min(a₂,4))。pinned 奇素数: σ=ε_p ∧ e≤j_p。unpinned 3/5: σ=+1 ∧ e=1 (ブロック素数、fourth(3)=fourth(5)={1})。他 unpinned: なし。
3. **実現性補題**: B 型 (σ=−1) キラーは実現パターンに存在しない (K1₄・機械 0 個)。A 型キラーは非被覆ソース (i) 2-slack: j₂<e₂≤min(a₂,4) ∧ e₂≥2、(ii) 3-block: 3 unpinned ∧ v₃(m)=1、(iii) 5-block: 5 unpinned ∧ v₅(m)=1 のいずれかを持ち (K2₄)、各ソースは tw2/tw3/tw5′ を強制する。
4. **定理 D₄ (f=4 の死の完全な特徴付け)**: dead₄(P) ⟺ flag₄(P) ∨ tw3(P) ∨ tw5′(P) ∨ tw2(P)。tw5′ = A₅/ε^s₅ off 単独 (f=2 の tw5 = A₅∧B₅ off ∧ 5|k と違い 5|k・B₅ off 不要: fourth(5)={1} で (5,+1) 単独がキラー)。tw2 = A₄∨A₈∨A₁₆ (NPGL) / ε^s₂∨ε^s₄∨ε^s₈ (GSPLIT) off (2-slack 深さ 4)。f=4 崩壊数は 4 乗列挙なしのパターン条件判定に帰着。
5. **衝突素数なし**: (p−1)/gcd(4,p−1)=2 に奇素数解なし (K1584 §9 の「p=17?」予言の訂正: fourth(17)={±1,±4})。LDC₄ はキラーのみ (f=2 の 5 衝突・f=3 の 7 衝突に対応する項が存在しない)。
6. **定理 L₄ (witness)**: dead₄ の witness 集合: 飢餓死は {2,3,5} の部分集合で witness-p ⟺ tw-p (tw5′ により witness-5 ⟺ A₅ off 単独)、forcing 死は flag₄ の bad 素数 (2 (深さ≥2) と p ≢ 1 (mod 8))。
7. **単調性**: fourth(M) ⊆ QR(M) (x⁴=(x²)²) より dead₂ ⟹ dead₄。f=3 (cubes) とは比較不可能 (転移行列 k=4..50: AAA 417・AAD 368・ADA 136・ADD 100・DAD 3,549・DDD 697・DDA 0)。

## 根拠

実験 research/experiments/w106-f4-death-structure-20261203/ (proof.md 全称証明・w106.js 検証器・outputs k=4..50 両側 3 分割)。
定理は全称証明つき。機械検証は独立の有限確認: dead₄ は (i) 繊維 ∩ fourth の全数判定と (ii) f=4 パターン文字列全列挙による崩壊差分 (collapse_f1 − collapse_f4) の二重計算で一致、dead₃ = 933・f=2 forcing = 2,109 は w102/w104 公表値と完全一致 (回帰)、k=37..50 は新規 out-of-sample。B 型キラー 0・複合ソース 0 (k ≤ 50) は K1₄/K2₄ の独立確認。

## 限界・次の課題

- 機械検証は有限 (k ≤ 50)。定理自体は全称。
- 複合ソース (2-slack + 3-block 等) が k ≤ 50 で 0 回: 実現性の一般障害か稀なだけかは未解決 (K2₄ は複合を排除しない)。
- f=6 への一般化: 一般 f の素数分類 (ブロック: (p−1)|f・衝突: (p−1)/gcd(f,p−1)=2・−1 非 f 乗: v₂(p−1)≤v₂(f)・2-primary 深さ v₂(f)+2) は K1587 で素数レベルまで証明済み。D₆ (キラー構造・衝突の実現性・witness) は予想の段階 (sixth ⊆ QR ∩ cubes による dead₂∪dead₃ ⊆ dead₆ の単調貼り合わせ予言を含む)。
- 11×11 (k=121) への接続: f=4 崩壊数の判定高速化を通じた間接寄与にとどまる (全時点 UNKNOWN・verdict 不消費)。
