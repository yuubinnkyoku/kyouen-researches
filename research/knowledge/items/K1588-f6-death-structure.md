---
id: K1588
title: "f=6 (q=p⁶) パターン死の構造 V: 定理 D₆ — 実現パターンの f=6 死 ⟺ flag₂ (ns-on 座標 d で NPGL: 4|d / GSPLIT: 2|d ∨ 奇素因数 p ≡ 3 (mod 4)、flag₆ = flag₂) ∨ tw2 (A₄/A₈・ε^s₂/ε^s₄ off、2-slack 深さ 3 は f=2 と同一) ∨ tw3 (A₃/ε^s₃ off 単独・3|k 不要 — (3−1)|6 により 3 がブロック素数) ∨ tw7 (A₇/ε^s₇ off 単独・7|k 不要 — (7−1)|6 により 7 がブロック素数、f=3 の 7 衝突との決定的な差) ∨ tw5 (A₅∧B₅ off ∧ 5|k・f=2 と同一の衝突形式) ∨ tw13 (A₁₃∧B₁₃ off ∧ 13|k・新規衝突) ∨ 3-slack キラー (深さ 2 = v₃(6)+1、f=3 と同一機構)。**K1₆: f=6 に B型キラーは存在しない** (ε₃=−1 は x⁶ ≡ −1 (mod 3) 不可解ゆえ常に flag₆、f=3 の B型 158 件との差は v₂(p−1) ≤ v₂(f) 分岐)、**L₆: 飢餓 witness ⊆ {2,3,5,7,13}**、**単調性 dead₂ ∪ dead₃ ⟹ dead₆** (sixth ⊆ QR ∩ cubes、K1587 予言の実証)。k=4..50 両側 5,267 実現パターンで LDC₆・D₆・B₆ (79,272 照合)・構成的生存・単調性・witness すべて違反 0、dead₂=4,246・dead₃=933 は w102/w104 公表値と完全一致"
kind: proposition
status: proved
topics: [pgl2-psl2-combinatorics, verification, combinatorial-patterns, number-theory]
aliases: [w107, f6-death-structure, theorem-d6-sixth-powers]
relations:
  - type: extends
    target: K1587
    note: "一般 f 素数分類の f=6 予言 (blocks {3,7}・conflicts {5,13}・flag 素数 p ≡ 3 (mod 4)・2-slack 深さ 3・3-slack 深さ 2・dead₂∪dead₃ ⊆ dead₆) を機械検証で全確認。予言はすべて違反 0 で実証され、K1587 の限界節記述を更新済み。"
  - type: extends
    target: K1586
    note: "f=2/3/4/6 構造対応表を完成。f=6 は f=2 の flag・2-slack 深さ・5 衝突と f=3 の 3-slack 深さを引き継ぎ、3・7 がブロック素数に、13 が衝突素数に加わる。B型キラー不存在の一般系 (奇素数 p|f で v₂(p−1) > v₂(f) のもののみ B型が可能、f=10 が最初の候補) を追加。f=10 での実証は w110/K1591 (B型 21 個・すべて 25|k)。"
  - type: depends_on
    target: K1581
    note: "LDC 枠組み (u 座標・局所許容集合・厳密ブロック・キラー/衝突・構成的生存) を f=6 に移植。衝突の機構 (v_p(m)=1 両符号円筒・sixth(p)={±1} の掃き出し) は f=2 の 5 衝突と同一。"
  - type: related
    target: K1584
    note: "3-slack キラー (深さ 2) は f=3 と同一機構だが A型のみ (156 個)。f=3 の B型 3-slack 158 個は f=6 では flag₆ に吸収される (ε₃=−1 ⟹ x⁶ ≡ −1 (mod 3) 不可解)。7 は f=3 の衝突素数 (7|k 必要) から f=6 のブロック素数 (7|k 不要) に転じる。"
artifacts:
  - path: research/experiments/w107-f6-death-structure-20261203/proof.md
    role: proof
    note: "§1 補題 S₆ (sixth の素数冪構造・flag₆=flag₂)・§2 補題 B₆ (ブロック規則表)・§3 K1₆ (B型キラー不存在の全称証明と一般 f 系)・§4 K2₆ (キラーソース分類)・§5 定理 D₆/LDC₆ (3-block・7-block の p|k 不要性の実証)・§6 補題 L₆ (飢餓 witness ⊆ {2,3,5,7,13} の証明スケッチ)・§7 単調性と転移行列・§8 f=2/3/4/6 対応表・§9 機械検証・§10 限界。"
  - path: research/experiments/w107-f6-death-structure-20261203/w107.js
    role: verifier
    note: "d6 モード: powImageData(M,6)・J6Of (深さ 3)・strictlyBlocked6 (3-slack 深さ 2・3-block 深さ min(a₃,2)・7-block e=1・unpinned 5/13 ブロック不可) vs bruteBlocked6 全列挙照合・ldc6 (キラー + 衝突 {5,13})・construct6 (局所回避 + CRT + su ∈ F ∩ sixth 検証)・tw6Conditions・witness6・転移行列 (f2/f3/f6)・collapse-check。コアは w106.js から不改変複製。"
  - path: research/experiments/w107-f6-death-structure-20261203/outputs/w107-d6-k04-36.txt
    role: data
    note: "k=4..36 両側: 実現 3,043・dead₆ 2,647 (flag 1,245 + killer 1,196 + 衝突 206 [5衝突 150 + 13衝突 56])・B₆ 照合 39,625 OK・D₆/LDC₆ 3,043 OK・構成的生存 396 OK・単調性違反 0・7-block 7∤k 死亡 452。collapse-check 全 k 一致。"
  - path: research/experiments/w107-f6-death-structure-20261203/outputs/w107-d6-k37-45.txt
    role: data
    note: "k=37..45 両側: 実現 1,374・dead₆ 1,234 (flag 558 + killer 584 + 衝突 92)・B₆ 24,939 OK・全照合違反 0・7-block 7∤k 死亡 198。"
  - path: research/experiments/w107-f6-death-structure-20261203/outputs/w107-d6-k46-50.txt
    role: data
    note: "k=46..50 両側: 実現 850・dead₆ 738 (flag 306 + killer 384 + 衝突 48 [すべて 5 衝突])・B₆ 14,708 OK・全照合違反 0・7-block 7∤k 死亡 90。"
scope: "f=1 パターン (NPGL/GSPLIT 両側) の f=6 死 (繊維が sixth(M) と交わらない) の構造。S₆・B₆・K1₆・L₆ は素数レベルで全称、D₆ の機械検証は k=4..50。"
evidence: "(1) **§1 補題 S₆ (K1587 全称の f=6 インスタンス)**: sixth(2^a) = {1} (a≤3) / 1+8Z (a≥4) → J₆ = max(j₂, min(a₂,3))、sixth(3^a) = {1} (a≤2) / 1+9Z (a≥3)、sixth(5)=sixth(13)={±1}、sixth(7)={1}・sixth(49)=1+7Z、x⁶ ≡ −1 可解 ⟺ p ≡ 1 (mod 4) → flag₆ = flag₂。(2) **補題 B₆ (機械 79,272 ペア違反 0)**: p=2: e=1 ∨ (σ=ε₂^true ∧ e≤J₆)、3 pinned: σ=ε₃ ∧ e≤(j₃≥2 ? j₃ : (a₃≥2 ? 2 : 1))、3 unpinned: σ=+1 ∧ e≤min(a₃,2)、7 unpinned: σ=+1 ∧ e=1、pinned 奇素数: σ=ε_p ∧ e≤j_p、unpinned 5/13: なし。(3) **K1₆ (全称証明+機械 0 個)**: B型キラーの 3 ブロックは ε₃=−1 を要するが 3 ≡ 3 (mod 4) で flag₆、3 なしの B型は全奇素数 covering → F=∅。系: B型は奇素数 p|f かつ v₂(p−1) > v₂(f) のときのみ可能 (f=3 ○ 158個、f=9 ○ 176個、f=10 ○ 21個・25|k (w110/K1591)、f=2/4/6/8 ×)。(4) **K2₆ (機械 2,428 構造照合違反 0)**: A型キラーの非被覆ソースは 2-slack (1,013) / 3-slack (156・A型のみ) / 3-block (1,011) / 7-block (248) / 複合 0、unpinned 5/13 はキラーに不可。(5) **定理 D₆/LDC₆ (機械 5,267 照合違反 0)**: dead₆ = 4,619 (87.7%) = flag 2,109 + 非flag 2,510 (killer-only 2,164 + 衝突 346 [5: 278、13: 68、264 はキラーと併存])。衝突は v_p(m)=1 両符号円筒 (v_p(m)≥2 は sixth(25)=QR(25) の 10 類で回避可能)。3-block 3∤k 死亡 1,622・7-block 7∤k 死亡 740 (K1587 予言の中核を直接実証)。(6) **補題 L₆ (機械違反 0+証明スケッチ)**: witness-p ⟺ s ∉ sixth(p) (→ flag) ∨ p のキラー/衝突。unpinned では排除類 ⊆ {±1} に対し sixth(p) ≥ 3 類 (p ∉ {2,3,5,7,13}) は掃き切れない。(7) **単調性 (機械違反 0)**: 転移行列 AAA:648 AAD:137 ADD:236 DAD:3549 DDD:697、DDA/ADA 型 0、dead₂=4,246・dead₃=933 は w102/w104 と完全一致 (独立回帰)。(8) **構成的生存 (機械 648 OK / 不一致 0)**: 生存では r=su ∈ F ∩ sixth を構成、死亡は局所失敗 346 (= 衝突と完全一致) または検証失敗 2,164 (= killer-only と完全一致)。"
---

## 定理

実現パターン (k 固定・NPGL/GSPLIT 両側) の f=6 死について:

1. **LDC₆**: dead₆ ⟺ flag₂ ∨ killer₆ ∨ collision{5,13}。
2. **パターン形式 D₆**: dead₆ ⟺ flag₂ ∨ tw2 (A₄/A₈・ε^s₂/ε^s₄ off) ∨
   tw3 (A₃/ε^s₃ off) ∨ tw7 (A₇/ε^s₇ off) ∨ tw5 (A₅∧B₅ off ∧ 5|k) ∨
   tw13 (A₁₃∧B₁₃ off ∧ 13|k) ∨ 3-slack キラー。
3. **K1₆ (全称)**: f=6 の実現パターンに B型キラー (σ=−1) は存在しない。
   系: B型キラーが実現するのは奇素数 p | f で v₂(p−1) > v₂(f) を満たすものが
   存在するとき (f ∈ {2,4,6,8,12} は該当なし、f=3 は 158 個、f=9 は 176 個、f=10 は 21 個・25|k — w110/K1591 で実証)。
   **この系の必要性は w111 (K1592) が全称証明** (B_f 規則表のもとで pin–flag 相互作用により導出・
   f=12 でも B型 0 で予言どおり)。十分性は f=3/9/10 の実例のみで一般未証明。
4. **L₆**: 非 flag 死亡の witness 素数は {2,3,5,7,13} に含まれる。
5. **単調性**: dead₂ ⟹ dead₆ かつ dead₃ ⟹ dead₆ (sixth ⊆ QR ∩ cubes)。

## 根拠

S₆・B₆・K1₆・L₆ は K1587 の素数レベル全称定理と covering 論法で証明
(proof.md §1–§3, §6)。D₆/LDC₆ の両方向と K2₆ は k=4..50・両側・
5,267 実現パターンの有限完全列挙で照合 (全違反 0・B₆ は 79,272 ペア)。
dead₂/dead₃ の集計は w102/w104 公表値と完全一致し独立回帰となっている。
機械検証は w107.js と outputs 3 本が完結な証拠。

## 限界・次の課題

- D₆ の機械検証は k=4..50。k > 50 は未検証 (S₆/B₆/K1₆/L₆ は範囲外でも有効)。
- D₆ の⟸方向 (tw ⟹ 死) の任意 k での一般証明は「realized ⟹ pin は浅い」補題に
  帰着し、f=2/3/4/6 とも機械確認のみ (K1586/K1587 から継続の一般課題)。
- 次の候補: f=8 は w108 で実施済み (K1589: 全違反 0、単調性は全順序チェーン
  dead₂ ⊊ dead₄ ⊊ dead₈)。f=9 (奇 f・衝突 {3,7,19}・3-slack 深さ 3・B型可能) が次。
  f=10 は w110 で実施済み (K1591): B型キラー 21 個が 25|k (k=25,50) に正確出現し、
  系が最初の偶数 f で実証された。f=12 は w111 で実施済み (K1592): B型 0 (判定式どおり) で
  **系の必要性が全称証明された** (K1592 proof §3)。統一判定式 (K1592 §10):
  B型可能性 ⟺ v₂(p−1) > v₂(f) ⟺ −1 ∈ image(p)、slack 項 naive-exactness ⟺ φ(p^{v_p(f)+1}) | f、
  p−1 が 2 冪なら同値・divergence 予言 f=28 (p=7) / f=44 (p=11)。
- 11×11 は本項目の対象外。
