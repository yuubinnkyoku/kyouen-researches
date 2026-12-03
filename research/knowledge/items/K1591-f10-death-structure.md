---
id: K1591
title: "f=10 (q=p¹⁰) パターン死の構造 VII: 定理 D₁₀ — 実現パターンの f=10 死 ⟺ flag₁₀ (ns-on 座標 d で NPGL: 4|d / GSPLIT: 2|d ∨ 奇素因数 p ≡ 3 (mod 4)、flag₁₀ = flag₂ = flag₆) ∨ tw2 (A₄/A₈ off・2-slack 深さ 3) ∨ tw3 (A₃ off 単独・3|k 不要) ∨ tw11 (A₁₁ off 単独・11|k 不要・新規ブロック素数) ∨ tw5 (A₅∧B₅ off ∧ 5|k・f=2 と同一の衝突形式) ∨ tw5s (pin-aware 5-slack キラー: v₅(m)=2 ∧ σ=ε₅ ∧ j₅=1)。**K1₁₀: 非 flag B型キラーは 25|k に限る** (K1588 一般系の最初の偶数 f での実証・21 個が k=25, 50 に正確出現)、**L₁₀: 飢餓 witness ⊆ {2,3,5,11}**、**単調性 dead₂ ⟹ dead₁₀ ∧ dead₅ ⟹ dead₁₀**。k=4..57 両側 6,917 実現パターンで LDC₁₀・D₁₀・B₁₀ (111,418 照合)・構成的生存・単調性・witness すべて違反 0。**純ビット形式の破綻は項ローカル**: naive 形式の 93 false positive はすべて 5-slack 項由来で tw2/tw3/tw11/tw5 は偶数 f でも純ビットのまま厳密 (w109 観察の精密化)。副産物として f=5 の最初の機械データ (dead₅ = 590/6,917・転移行列)"
kind: proposition
status: proved
topics: [pgl2-psl2-combinatorics, verification, combinatorial-patterns, number-theory]
aliases: [w110, f10-death-structure, theorem-d10-tenth-powers]
relations:
  - type: extends
    target: K1587
    note: "一般 f 素数分類の f=10 予言を機械検証で全確認。f=10 は最初の「偶数 f × 奇素数 slack」: ブロック {3,11}・衝突 {5}・flag (p ≡ 3 (mod 4))・2-slack 深さ 3・5-slack 深さ 2。w109 で記録した f=10 予言「衝突 {11}」は誤記だったことが機械データで確定し、K1587 の限界節を訂正済み。"
  - type: extends
    target: K1588
    note: "K1588 (f=6) で定式化した B型一般系「B型キラーは奇素数 p|f かつ v₂(p−1) > v₂(f) のときのみ可能 (f=10 が最初の候補)」を実証。21 個の B型キラーはすべて 25|k (k=25: 6・k=50: 15) で、非 flag B型のソースが 5-slack のみであることを構造照合で確認。"
  - type: extends
    target: K1590
    note: "f=9 の純ビット形式破綻観察 (961 FP・4 クラス) を項ローカルに精密化: f=10 の 93 FP はすべて 5-slack 項由来、2-slack/ブロック/衝突項は純ビットのまま。FP 分類 (unpinned 51・符号ミスマッチ 42・深い pin 0・他素数 0) は格子論証で f=9 との差を説明。"
  - type: related
    target: K1581
    note: "tw5 (A₅∧B₅ off ∧ 5|k) は f=2 の 5 衝突と完全に同一の形式で実現 (517 死)。flag₁₀ = flag₂。"
artifacts:
  - path: research/experiments/w110-f10-death-structure-20261203/proof.md
    role: proof
    note: "§1 補題 S₁₀ (tenth 素数冪構造)・§2 補題 B₁₀ (ブロック規則表)・§3 K1₁₀ (B型 25|k 特徴付けの全称証明)・§4 K2₁₀ (キラーソース分類)・§5 定理 D₁₀/LDC₁₀ (格子論証つき)・§6 補題 L₁₀・§7 単調性と f=5 データ・§8 f=2..10 対応表・§9 機械検証・§10 純ビット形式の項ローカル性・§11 限界。"
  - path: research/experiments/w110-f10-death-structure-20261203/w110.js
    role: verifier
  - path: research/log/2026-12-03-w110-f10-death-structure.md
    role: log
scope: "f=10 (10乗) における実現パターンの死の構造の完全な機械検証 (k=4..57・両側・全違反 0) と、B型キラーの偶数 f での最初の実証。K1587 分類・K1588 B型一般系の f=10 インスタンス。一般 f への帰着 (任意 k での⟸方向) は未実施。"
evidence: "(1) **§1 補題 S₁₀**: tenth(2^a)={1} (a≤3)/1+8Z (a≥4)・tenth(3^a)={1}/1+3Z・tenth(5^a)={±1}·(1+25Z)・tenth(11^a)={1}/1+11Z (全機械列挙で確認、一般証明は K1587)。x^10 ≡ −1 可解 ⟺ p ≡ 1 (mod 4)、2-part は a=1 のみ可解 → flag₁₀ = flag₂。(2) **補題 B₁₀ (機械 111,418 ペア違反 0)**: p=2: e=1 ∨ (σ=ε₂^true ∧ e≤J₁₀=max(j₂,min(a₂,3)))・3/11 unpinned: σ=+1 ∧ e=1・5 pinned: σ=ε₅ ∧ e≤min(a₅,max(j₅,2))・5 unpinned: 不可 (衝突)・他 pinned: σ=ε_p ∧ e≤j_p。in-sample 79,272 ペアは w108/w109 と同数 (円筒集合の f 非依存性・回帰確認)。(3) **K1₁₀ (全称証明+機械 21 個)**: B型の 2-slack ソースは ε₂=−1 ⟹ flag₁₀、ブロック素数 (3,11) は σ=+1 を要求、衝突 5 は unpinned 不可 → 非 flag B型のソースは 5-slack のみで (j₅,e)=(1,2)、25|m ∈ nD → 25|k。実測: k=25 に 6・k=50 に 15、違反 0。f=3 (158 個)・f=9 (176 個) に続き 3 番目、偶数 f では最初。(4) **K2₁₀ (機械 2,819 構造照合違反 0)**: A型ソース 2-slack 1,306・3-block 1,177・11-block 243・5-slack 93・複合 0。A型 5-slack は k ∈ {25,26,27,50,51,52} のみ (72 個・うち 51 個は 5∤k — 5-slack 死は 5|k を要求しない)。(5) **定理 D₁₀/LDC₁₀ (機械 6,917 照合違反 0)**: dead₁₀ = 5,898 (85.3%) = flag 2,986 + killer-only 2,586 + collision 関与 326 (キラー併存 233 + 単独 93。collision 総数 517 のうち 191 は flag に吸収)。3-block は 3∤k でも 1,964 死・11-block は 11∤k でも 922 死・collision{5} は 5|k でのみ 517 死 (旧予言「衝突 {11}」の反証)。(6) **補題 L₁₀ (機械違反 0)**: 非 flag 死 5,892 の witness ⊆ {2,3,5,11}。(7) **単調性 (機械違反 0)**: 転移行列 (f2,f5,f10): AAA:1,019 AAD:153 ADD:155 DAD:5,155 DDD:435、禁止形 DDA/ADA は 0。DAD 5,155 (74.6%) = dead₂ が f=5 で蘇り f=10 で再死 (flag の偶数 f 固有性の直接的実証)。**dead₅ = 590 は f=5 の最初の機械データ**。dead₂ (k=4..50) = 4,246 は w102 と一致。(8) **構成的生存 (機械 1,019 OK)**: 生存は全て構成成功、死亡は局所失敗 326 (= 非 flag collision 死と完全一致: キラー併存 233 + 単独 93) または検証失敗 2,586 (= 非 flag killer-only 死と完全一致)。(9) **純ビット形式 (機械 93 FP・取りこぼし 0)**: naive (tw5s → A_d/B_d off for 25|d) の FP 分類: unpinned j₅=0: 51 (5∤k の k=26,27,51,52 のみ — 5|k なら collision が先に殺す)・符号ミスマッチ j₅=2: 42 (j₅=1 では同符号 25-円筒が真のキラーになるため naive が正しい)・深い pin: 0・他素数: 0 (格子論証: A_d on ∧ 25|d' ⟹ A_{d'} on)。"
---

## 定理

f=10・実現パターン (NPGL/GSPLIT 両側) に対し:

**dead₁₀ ⟺ flag₁₀ ∨ killer₁₀ ∨ collision{5}**

パターン形式では

**dead₁₀ ⟺ flag₁₀ ∨ tw2 ∨ tw3 ∨ tw11 ∨ tw5 ∨ tw5s**

- flag₁₀: ns-on 座標 d で NPGL: 4|d / GSPLIT: 2|d ∨ 奇素因数 p ≡ 3 (mod 4) (= flag₂)
- tw2: A₄/A₈ off (NPGL)・ε^s₂/ε^s₄ off (GSPLIT) — 2-slack 深さ 3
- tw3: A₃ off 単独 (3-block・3|k 不要)
- tw11: A₁₁ off 単独 (11-block・11|k 不要)
- tw5: A₅∧B₅ off ∧ 5|k (5-collision・f=2 と同一)
- tw5s: pin-aware 5-slack キラー (v₅(m)=2 ∧ σ=ε₅ ∧ j₅=1 ∧ 他素数ブロック)

**K1₁₀**: 非 flag B型キラーは 25|k に限る (ソースは 5-slack のみ)。
**L₁₀**: 飢餓 witness ⊆ {2,3,5,11}。
**単調性**: dead₂ ⟹ dead₁₀ ∧ dead₅ ⟹ dead₁₀ (tenth ⊆ QR ∩ fifth)。

## 根拠

k=4..57 両側 6,917 実現パターン (w102–w109 と同一の in-sample 5,267 +
out-of-sample 1,650) で、LDC₁₀・D₁₀ refined 形式・B₁₀ 規則 (111,418 ペア)・
K2₁₀ 構造照合 (2,819)・構成的生存 (1,019)・単調性・witness すべて違反 0
(w110.js・outputs・proof.md §9)。K1₁₀ は全称証明つき (proof.md §3)。
S₁₀ の像構造は機械列挙で確認済み (一般証明は K1587 が保有)。

## 限界・次の課題

- 機械検証は有限 (k ≤ 57)。⟸方向 (tw ⟹ 死) の任意 k での一般証明は
  「realized ⟹ pin は浅い」補題に帰着 (f=2/3/4/6/8/9/10 とも機械確認のみ)。
- slack キラー項の pin 条件 (j_p ≤ v_p(f)) の一般 f 特徴付けは未完了。
  f=10 は (j₅, e) = (1, 2) のみ。深さ ≥ 3 の奇 slack (f=25 等) での
  深い B型・深い pin FP クラスの判定実験が次。
- f=12 は w111 (K1592) で実施済み: ブロック {3,5,7,13}・衝突なし・2-slack 深さ 4・
  3-slack 深さ 2・flag p ≢ 1 (mod 8) (本節の旧予言「p ≡ 3 (mod 8)」は誤記で w111 が訂正)・
  B型 0・**パターン形式は完全純ビットで厳密** (pin-aware 項 0 件)。
  本項目 §10 の一般則は w111 で精密化: slack 項の pin 必須性は φ(p^{v_p(f)+1}) ∤ f のときのみ
  (slack 素数が slack 深さでもブロック素数 (singleton 像) なら naive-exact・f=6/f=12 が正事例)。
  統一判定式・divergence 予言 (f=28/f=44) は K1592 §10 を参照。
  次の候補: f=25 (奇 f・5-slack 深さ 3)・f=28/f=44 (divergence 判定実験)。
- 11×11 は本項目の対象外 (f=10 の 11-block・5-slack・B型 25|k 特徴付けは
  q=11^m 探索の枝刈り候補として長期レーンに接続可能)。
