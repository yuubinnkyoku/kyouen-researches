---
id: K1592
title: "f=12 (q=p¹²) パターン死の構造 VIII: 定理 D₁₂ — 実現パターンの f=12 死 ⟺ flag₁₂ (ns-on 座標 d で NPGL: 4|d / GSPLIT: 2|d ∨ 奇素因数 p ≢ 1 (mod 8)、flag₁₂ = flag₄) ∨ tw2 (A₄/A₈/A₁₆ off・2-slack 深さ 4) ∨ tw3 (A₃ ∨ A₉ off・3 はブロック素数かつ slack・3|k 不要) ∨ tw5 (A₅ off 単独) ∨ tw7 (A₇ off 単独) ∨ tw13 (A₁₃ off 単独)。**完全純ビット形式 (pin-aware 項 0 件)・衝突素数なし** — 奇 slack つき偶数 f で初めて。**K1'₁₂: K1588 B型判定式 (v₂(p−1) > v₂(f)) の必要性を全称証明** (pin–flag 相互作用・f=12 では B型 0 で予言どおり)、**統一判定式**: B型可能性 ⟺ v₂(p−1) > v₂(f) ⟺ −1 ∈ image(p)、slack 項 naive-exactness ⟺ φ(p^{v_p(f)+1}) | f、p−1 が 2 冪なら同値・**divergence 予言 f=28/f=44**。**L₁₂: 飢餓 witness ⊆ {2,3,5,7,13}**、単調性 dead₃ ⟹ dead₁₂ ∧ dead₄ ⟹ dead₁₂ (dead₃ = 933・dead₄ = 4,714 は w104/w106 公表値と独立回帰一致)。k=4..57 両側 6,917 実現パターンで LDC₁₂・D₁₂・B₁₂ (111,418 照合)・構成的生存 (局所失敗 0 = 衝突なしの独立裏付け)・単調性・witness すべて違反 0"
kind: proposition
status: proved
topics: [pgl2-psl2-combinatorics, verification, combinatorial-patterns, number-theory]
aliases: [w111, f12-death-structure, theorem-d12-twelfth-powers]
relations:
  - type: extends
    target: K1587
    note: "一般 f 素数分類の f=12 予言を機械検証で全確認。f=12 は最初の「奇 slack つき・衝突なし・4 ブロック素数」の偶数 f: ブロック {3,5,7,13}・衝突なし・flag (p ≢ 1 (mod 8))・2-slack 深さ 4・3-slack 深さ 2 (twelfth(9)={1} で unpinned e≤2 までブロック可)。"
  - type: extends
    target: K1588
    note: "K1588 (f=6) で定式化した B型判定式「B型キラーは奇素数 p|f かつ v₂(p−1) > v₂(f) のときのみ可能」の**必要性を全称証明** (proof §3: B_f 規則表のもとで pin–flag 相互作用により導出)。f=2..12 の全実測 (f=2/4/6/8/12: B型 0・f=3: 158・f=9: 176/216・f=10: 21) と整合。十分性は未証明 (f=3/9/10 で実例)。"
  - type: extends
    target: K1590
    note: "f=9 の純ビット形式破綻観察 (961 FP) と w110 の項ローカル性 (93 FP) を統一判定式に帰着 (§10): B型可能性 ⟺ v₂(p−1) > v₂(f) ⟺ −1 ∈ image(p)、slack 項 naive-exactness ⟺ φ(p^{v_p(f)+1}) | f。p−1 が 2 冪 (3,5,17,...) なら同値、f ≤ 12 の slack 素数はすべて該当。divergence 予言: f=28 (p=7)・f=44 (p=11) は B型不可能 ∧ naive 破綻。"
  - type: extends
    target: K1591
    note: "w110 が挙げた次候補 f=12 を実施。w110 §8 表の flag 行 f=4/f=8 項は可解側の値の誤記だったことを特定 (正: flag₄ ⟺ p ≢ 1 (mod 8)・flag₈ ⟺ p ≢ 1 (mod 16)。w106/w108 検証器の実装は正しく表示上の誤り)。"
  - type: related
    target: K1581
    note: "flag₁₂ = flag₄ (v₂(f)=2)。f=4 (w106) と同じ「衝突なし」構造だが 3-slack (深さ 2) を持つ点が異なる — 3-slack 項は A₉ off の純ビットで捕捉される (twelfth(9)={1})。"
  - type: related
    target: K1593
    note: "divergence 予言の f=28 側を w112 が機械検証で確定 (B型キラー 0 ∧ naive 形式 24 false positive・2 条件の独立性を確認)。f=44 は 121 ∈ sD が k ≤ 57 で不成立 (k ≥ 119 が必要・長期レーン候補)。"
artifacts:
  - path: research/experiments/w111-f12-death-structure-20261203/proof.md
    role: proof
    note: "§1 補題 S₁₂ (twelfth 素数冪構造・衝突なしの証明)・§2 補題 B₁₂ (ブロック規則表)・§3 K1'₁₂ (K1588 判定式の全称証明)・§4 K2₁₂ (キラーソース分類)・§5 定理 D₁₂ (⟸は singleton 像で無条件証明・⟹は格子論証+LDC 機械)・§6 補題 L₁₂・§7 単調性 (f3,f4,f12 転移行列・2 つの独立回帰一致)・§8 f=2..12 対応表 (w110 §8 誤記訂正)・§9 機械検証・§10 統一判定式と divergence 予言・§11 限界。"
  - path: research/experiments/w111-f12-death-structure-20261203/w111.js
    role: verifier
  - path: research/log/2026-12-03-w111-f12-death-structure.md
    role: log
scope: "f=12 (12乗) における実現パターンの死の構造の完全な機械検証 (k=4..57・両側・全違反 0) と、D₁₂ ⟸ 方向の無条件証明 (singleton 像)、K1588 B型判定式必要性の全称証明、B型可能性と slack 項 naive-exactness の統一判定式。一般 f への帰着 (LDC の⟹方向・B型十分性) は未実施。"
evidence: "(1) **§1 補題 S₁₂**: twelfth(2^a)={1} (a≤4)/1+16Z (a≥5)・twelfth(3)=twelfth(9)={1}/1+9Z (a≥3)・twelfth(5)=twelfth(7)=twelfth(13)={1}・twelfth(25)=1+5Z (5類)・twelfth(17) 4類で −1 含む・twelfth(11) 5類 (機械列挙)。x^12 ≡ −1 可解 ⟺ p ≡ 1 (mod 8) (17,41 で −1 ∈ 像、11,19,23,29,31,37,43,47,53 で ∉ 像)。衝突素数なし: (p−1)/gcd(12,p−1)=2 の素数解なし (p−1=2·gcd(12,p−1) → p ∈ {3,5,7,13,9,25} で素数はすべて比 1)。(2) **補題 B₁₂ (機械 111,418 ペア違反 0・w109/w110 と同数)**: p=2: e=1 ∨ (σ=ε₂^true ∧ e≤J₁₂=max(j₂,min(a₂,4)))・3 pinned: σ=ε₃ ∧ e≤min(a₃,max(j₃,2))・3 unpinned: σ=+1 ∧ e≤2 (ブロック素数かつ slack)・5/7/13 unpinned: σ=+1 ∧ e=1・他 pinned: σ=ε_p ∧ e≤j_p。(3) **K1'₁₂ (全称証明+機械 B型 0)**: B型キラーはソース必須 (全 pin ブロックは r ≡ −1 (mod m) で m-座標 on と矛盾)・ソースは pinned σ=ε_p=−1 (unpinned は σ=+1 要求・2-slack は ε₂=−1 ⟹ flag)・奇ソースは p|f かつ e≤v_p(f)+1・ε_p=−1 pin は非 flag で p ≡ 1 (mod 2^{v₂(f)+1}) を要求 → v₂(p−1) > v₂(f) が必要。f=12: 3 の v₂(2)=1 ≤ 2 → 不可能。実測 B型 0 (予言どおり)。(4) **K2₁₂ (機械 2,895 構造照合違反 0)**: A型ソース 2-slack 1,118・3-block 961・3-slack 104 (v₃(m)=2・σ=+1・j₃∈{0,1})・5-block 450・7-block 196・13-block 66・複合 0。全 killer 項が p|k 不要 (3∤k 死 2,483・5∤k 1,527・7∤k 962・13∤k 516) — 衝突なし構造。(5) **定理 D₁₂/LDC₁₂ (機械 6,917 照合違反 0)**: dead₁₂ = 6,527 (94.4%) = flag 3,632 + killer 2,895 (B型 0)・alive 390。⟸方向は無条件証明 (singleton 像: 12乗は d ∈ {4,8,16,3,9,5,7,13} で ≡ 1 (mod d)、A_d off は pin なしで死ぬ)。⟹方向は格子論証 (killer ⟹ 純ビット項) + LDC 機械検証。(6) **補題 L₁₂ (機械違反 0)**: 非 flag 死 2,895 の witness ⊆ {2,3,5,7,13}。flag 死 witness は p ≢ 1 (mod 8) (11,19,23,29,31,37,43,47,53 を観測)。(7) **単調性 (機械違反 0)**: 転移行列 (f3,f4,f12): AAA:390 AAD:151 ADD:5,109 DAD:168 DDD:1,099、禁止形 DDA/ADA は 0。**dead₃ (k=4..50) = 933 = w104 公表値・dead₄ (k=4..50) = 4,714 = w106 公表値 (2 つの独立回帰一致はレーンで初めて)**。dead₁₂ (k=4..50) = 4,957。(8) **構成的生存 (機械 390 OK・局所失敗 0)**: 局所失敗 0 は衝突素数なしの独立裏付け (w110 の 326 はすべて collision 死だった)。検証失敗 2,895 = killer-only 死と完全一致。(9) **統一判定式 (§10)**: (i) B型可能性 ⟺ v₂(p−1) > v₂(f) ⟺ −1 ∈ image(p)・(ii) slack 項 naive-exactness ⟺ φ(p^{v_p(f)+1}) | f。p−1 が 2 冪なら同値 (f=3/6/9/10/12 の全実測と完全整合)。divergence 予言: f=28 (p=7)・f=44 (p=11) は B型不可能 ∧ naive 破綻。"
---

## 定理

f=12・実現パターン (NPGL/GSPLIT 両側) に対し:

**dead₁₂ ⟺ flag₁₂ ∨ killer₁₂** (衝突素数なし)

パターン形式では (**完全純ビット・pin-aware 項 0 件**)

**dead₁₂ ⟺ flag₁₂ ∨ tw2 ∨ tw3 ∨ tw5 ∨ tw7 ∨ tw13**

- flag₁₂: ns-on 座標 d で NPGL: 4|d / GSPLIT: 2|d ∨ 奇素因数 p ≢ 1 (mod 8) (= flag₄)
- tw2: A₄ ∨ A₈ ∨ A₁₆ off — 2-slack 深さ 4 (A₁₆ は f=12 で初登場)
- tw3: A₃ ∨ A₉ off (3-block + 3-slack・3|k 不要)
- tw5 / tw7 / tw13: A₅ / A₇ / A₁₃ off 単独 (p|k 不要)

**K1'₁₂ (一般)**: B_f 規則表のもとで、非 flag B型キラーの存在は
「奇素数 p | f かつ v₂(p−1) > v₂(f)」を必要とする (K1588 判定式の必要性・全称証明)。
f=12 は 3 の v₂(2)=1 ≤ v₂(12)=2 で B型不可能 (機械: 0 個)。
**統一判定式**: (i) B型可能性 ⟺ v₂(p−1) > v₂(f) ⟺ −1 ∈ image(p)、
(ii) slack 項 naive-exactness ⟺ φ(p^{v_p(f)+1}) | f。p−1 が 2 冪なら同値。
**L₁₂**: 飢餓 witness ⊆ {2,3,5,7,13}。
**単調性**: dead₃ ⟹ dead₁₂ ∧ dead₄ ⟹ dead₁₂ (twelfth ⊆ cubes ∩ fourth)。

## 根拠

k=4..57 両側 6,917 実現パターン (w102–w110 と同一の in-sample 5,267 +
out-of-sample 1,650) で、LDC₁₂・D₁₂ 完全純ビット形式・B₁₂ 規則 (111,418 ペア)・
K2₁₂ 構造照合 (2,895)・構成的生存 (390・局所失敗 0)・単調性・witness
すべて違反 0 (w111.js・outputs・proof.md §9)。
D₁₂ の⟸方向は singleton 像による無条件証明つき (proof §5)。
K1'₁₂ は全称証明つき (proof §3)。S₁₂ の像構造は機械列挙で確認済み
(一般証明は K1587 が保有)。

## 限界・次の課題

- LDC₁₂ (dead ⟹ flag ∨ killer) の任意 k での一般証明は未実施
  (f=2/3/4/6/8/9/10/12 とも機械確認のみ・「realized ⟹ pin は浅い」補題に帰着)。
- B型判定式の十分性 (該当素数があれば実現) は一般未証明 (必要性は全称証明済み)。
- **divergence 判定実験は f=28 で確定** (w112/K1593): B型キラー 0 ∧
  naive 形式 24 false positive で統一判定式の 2 条件の独立性を機械検証
  (p−1 が 2 冪でない slack 素数 7 の最初のケース・衝突なしでも pin-aware が
  必須になることを確認)。f=44 は 121 ∈ sD が k ≤ 57 で不成立
  (k ≥ 119 が必要・長期レーン候補)。次候補: f=25 (深い奇 slack・B型可)・
  f=16 (衝突なし・2-slack 深さ 6)。
- 11×11 は本項目の対象外 (f=12 の 13-block・7-block 特徴付けは
  q=13^m・q=7^m 探索の枝刈り候補として長期レーンに接続可能)。
