---
id: K1590
title: "f=9 (q=p⁹) パターン死の構造 VI: 定理 D₉ — 実現パターンの f=9 死 ⟺ 3-slack キラー (σ=ε₃・v₃(m) ∈ {2,3}・j₃ ∈ {1,2}・深さ 3 = v₃(9)+1) ∨ 7衝突 (A₇∧B₇ off ∧ 7|k) ∨ 19衝突 (A₁₉∧B₁₉ off ∧ 19|k)。**flag なし** (NF₉: −1=(−1)⁹ で s=CRT(ε_p/1) が常に ninth power・6,917/6,917)、**3衝突は実現性で排除** ((Z/3)*={±1} ゆえ A₃∧B₃ off ⟹ F=∅ — K4₃ の奇数 f への一行一般化・fire 0)、**B型キラーは 9|k に限る** (216 個・k=9,18,27,36,45,54 — K1588 一般系の p=3 インスタンス)、**深さ3キラー (v₃(m)=3) は f=3 で不可能だった新規形** (316 個・k ∈ {27,28,29,54,55,56} に正確に出現・d=27 ∈ sD ⟺ k mod 27 ≤ 2)、**L₉: witness ∋3 ⟺ killer・∋7 ⟺ 7衝突・∋19 ⟺ 19衝突 が exact** (飢餓 witness ⊆ {3,7,19}・違反 0)、単調性 dead₃ ⟹ dead₉ (ninth ⊆ cubes・違反 0)。**f=9 固有の発見: 純ビットパターン形式の破綻** — naive 形式 (A_d off for 9|d) は 961 false positive (全数分類: j₃=0: 451・ε₃ 符号不一致: 280・他素数未ブロック: 112・深い pin j₃≥3: 118)、slack キラー項は pin-aware (j₃∈{1,2} ∧ ε₃=σ ∧ 他素数ブロック) が必須。偶数 f の純ビット形式は 2-slack が unpinned でも深さを持つことと深い pin・符号不一致の flag 吸収で支えられていた。k=4..57 両側 6,917 実現パターンで LDC₉・D₉・B₉ (111,418 照合)・NF₉・構成的生存・単調性・witness すべて違反 0、dead₂=4,246・dead₃=933 は w102/w104 公表値と完全一致"
kind: proposition
status: proved
topics: [pgl2-psl2-combinatorics, verification, combinatorial-patterns, number-theory]
aliases: [w109, f9-death-structure, theorem-d9-ninth-powers]
relations:
  - type: extends
    target: K1587
    note: "一般 f 素数分類の f=9 予言 (ブロックなし・衝突 {3,7,19}・flag なし・2-slack なし〔項目4 奇数 f の別扱い〕・3-slack 深さ 3・B型可能) を機械検証で全確認。予言はすべて違反 0 で実証され、K1587 の限界節記述を更新済み。"
  - type: extends
    target: K1584
    note: "f=3 で確立した「flag なし・B型あり」の奇数 f 構造を v₃(f)=2 で深化。K4₃ (3衝突の実現性排除) を奇数 f 全般に一般化 ((Z/3)*={±1} が本質)。B型 9|k 制約 (K2₃) の f=9 版を 216 個で確認。"
  - type: extends
    target: K1588
    note: "B型キラー可能性の一般系 (奇素数 p|f で v₂(p−1) > v₂(f) のもののみ) の最初の偶数 f 以外での追加実証 (f=9: p=3, v₂(2)=1 > 0)。f=2/4/6/8 の B型 0 と f=3/f=9 の B型実在が系の予言どおり。"
  - type: extends
    target: K1589
    note: "f=2/3/4/6/8/9 構造対応表を完成。f=8 (奇 slack なし・B型 0・flag 最強 p≡1 mod 16) と f=9 (flag なし・3-slack 深さ 3・B型あり) が偶数/奇数 f の両極端。dead₉=1,055 (20.0%) は偶数 f (80.6–90.7%) の 1/4 以下で flag 不在の直接帰結・DAA 3,463 は dead₂ の蘇生を実証。"
  - type: related
    target: K1576
    note: "on-coset/繊維/円筒/pin (j_p, ε_p) の枠組みをそのまま使用 (QR を ninth に置き換え)。転移行列 (f2,f3,f9) は単調性禁止形 ADA/DDA のみが 0。"
artifacts:
  - path: research/experiments/w109-f9-death-structure-20261203/proof.md
    role: proof
    note: "§1 S₉ (9乗像の素数冪構造)・§2 B₉ (ブロック規則表)・§3 NF₉・§4 補題 C₉ (3衝突排除の一般化)・§5 K2₉ (キラーソース・深さ3キラー)・§6 D₉/LDC₉・§7 L₉・§8 純ビット形式の破綻と全数分類・§9 転移行列・§10 対応表・§11 機械検証・§12 限界。"
  - path: research/experiments/w109-f9-death-structure-20261203/w109.js
    role: verifier
    note: "d9 モード: powImageData(M,9)・strictlyBlocked9 (p=3 は e ≤ min(a₃,max(j₃,3))・p=2 は全単射で 2-slack なし) vs bruteBlocked9 全列挙照合・ldc9 (キラー + 衝突 {3,7,19})・construct9 (局所回避 + CRT + su ∈ F ∩ ninth 検証)・NF₉ の s 構成・tw9Conditions (naive ビット形式と pin-aware refined 形式の両方を追跡)・witness9・転移行列 (f2/f3/f9)・collapse-check。コアは w108.js から不改変複製。"
  - path: research/experiments/w109-f9-death-structure-20261203/outputs/w109-d9-k04-36.txt
    role: data
    note: "k=4..36 両側: 実現 3,043・dead₉ 637 (キラー 457 [A 341/B 116] + 7衝突 192 + 19衝突 18)・B₉ 39,625 OK・全照合違反 0。深さ3キラー 102 個は k ∈ {27,28,29} に正確に出現。"
  - path: research/experiments/w109-f9-death-structure-20261203/outputs/w109-d9-k37-45.txt
    role: data
    note: "k=37..45 両側 (out-of-sample): 実現 1,374・dead₉ 286 (キラー 210 [A 150/B 60・B型は k=45 のみ] + 7衝突 56 + 19衝突 30 [k=38])・B₉ 24,939 OK・全照合違反 0。"
  - path: research/experiments/w109-f9-death-structure-20261203/outputs/w109-d9-k46-50.txt
    role: data
    note: "k=46..50 両側 (out-of-sample): 実現 850・dead₉ 132 (キラー 96 [全 A型] + 7衝突 36)・B₉ 14,708 OK・全照合違反 0。"
  - path: research/experiments/w109-f9-death-structure-20261203/outputs/w109-d9-k51-57-oos.txt
    role: data
    note: "k=51..57 両側 (out-of-sample・19衝突の厚み): 実現 1,650・dead₉ 620 (キラー 428 [A 388/B 40・B型は k=54 の 27|k] + 7衝突 160 [k=56] + 19衝突 112 [k=57・全死が 19衝突])・B₉ 32,146 OK・**k=51,52,53 は dead₉=0 (死源なしの構造予言どおり)**・全照合違反 0。"
scope: "f=1 パターン (NPGL/GSPLIT 両側) の f=9 死 (繊維が ninth(M) と交わらない) の構造。S₉・B₉・NF₉・補題 C₉ は素数レベルで全称、D₉/LDC₉/K2₉/L₉ の機械検証は k=4..57。"
evidence: "(1) **S₉ (全称)**: ninth(2^a) = (Z/2^a)* 全体 (gcd(9,2^{a−2})=1・2-slack なし)、ninth(3^a) = {±1}·(1+27Z) (3-slack 深さ 3 = v₃(9)+1)、ninth(7^a)/ninth(19^a) = {±1}·(1+pZ) (衝突素数)、ブロック素数なし ((p−1)|9 に奇素数解なし)、x⁹≡−1 は常に可解 (v₂(p−1) > 0)。 (2) **B₉ (規則表は全称・機械 111,418 ペア違反 0)**: p=2: e=1 ∨ (pinned ∧ σ=ε₂ ∧ e≤j₂)、p=3 pinned: σ=ε₃ ∧ e ≤ min(a₃, max(j₃,3))、p≥5 pinned: σ=ε_p ∧ e≤j_p、unpinned: なし。 (3) **NF₉ (全称+機械 6,917 OK)**: s=CRT(ε_p/1) ∈ ninth 常時 → 強制死なし。 (4) **補題 C₉ (全称+機械 fire 0)**: 奇数 f で 3 は常に衝突素数だが (Z/3)*={±1} ゆえ A₃∧B₃ off ⟹ F=∅ → 3衝突は実現しない。 (5) **K2₉ (機械 1,191 構造照合違反 0)**: 全キラーは 3-slack ソース、A型 975・B型 216 (全て 9|k)、v₃(m)=3 は 316 個 (k∈{27,28,29,54,55,56}・f=3 では不可能だった深さ)。 (6) **D₉/LDC₉ (機械 6,917 照合違反 0)**: k=4..50 で死亡 1,055 = killer-only 723 + 衝突関与 332 (7: 284・19: 48・うち40は併存)、k=57 の全死 112 は 19衝突、k=51..53 は 0 (死源なし)。 (7) **L₉ (機械違反 0)**: witness ∋3 ⟺ killer 関与 (1,191)・∋7 ⟺ 7衝突 (444)・∋19 ⟺ 19衝突 (160) が全て exact。 (8) **§8 純ビット形式の破綻 (機械 961 false positive 全数分類)**: j₃=0: 451・ε₃ 符号不一致: 280・他素数未ブロック: 112・深い pin (j₃≥3): 118。偶数 f では 2-slack が unpinned でも深さを持ち深い pin・符号不一致が flag に吸収されるため純ビット形式が成立していた — f=9 はその両方の掩蔽が外れた最初の f。refined pin-aware 形式は違反 0。 (9) **単調性 (機械違反 0)**: 転移行列 AAA:923 AAD:96 ADD:308 DAA:4,319 DAD:312 DDD:959 (k=4..57・計 6,917)、禁止形 ADA/DDA は 0、dead₂=4,246・dead₃=933 は w102/w104 公表値と完全一致 (独立回帰)。DAA 4,319 (62.4%) は dead₂ が f=9 で蘇ることを実証。"
---

## 定理

実現パターン (k 固定・NPGL/GSPLIT 両側) の f=9 死について:

1. **LDC₉**: dead₉ ⟺ killer₉ ∨ collision{3,7,19}。**flag は存在しない** (NF₉)。
2. **定理 D₉ (パターン形式)**: dead₉ ⟺ tw3s (pin-aware 3-slack キラー項:
   off 円筒 m・9|m・σ=ε₃・j₃ ∈ {1,2}・他素数ブロック) ∨
   tw7 (A₇∧B₇ off ∧ 7|k) ∨ tw19 (A₁₉∧B₁₉ off ∧ 19|k)。
   **tw3s は純ビット条件に還元できない** (§8・961 false positive の全数分類つき)。
3. **補題 C₉ (全称)**: 奇数 f では 3 は常に衝突素数だが (Z/3)*={±1} ゆえ
   3衝突は決して実現しない (K4₃ の一般化)。
4. **K2₉**: B型キラー (σ=−1) は **9|k に限る** (216 個・k=9,18,27,36,45,54)。
   **深さ3キラー (v₃(m)=3)** は f=3 で不可能だった新規形
   (k ∈ {27,28,29,54,55,56} に正確に出現・B型は 27|k に限る)。
5. **L₉**: 飢餓 witness ⊆ {3,7,19} かつ witness ∋3 ⟺ killer 関与・
   ∋7 ⟺ 7衝突・∋19 ⟺ 19衝突 が exact。
6. **単調性**: dead₃ ⟹ dead₉ (ninth ⊆ cubes)。f=2 との単調性は両方向とも不成立
   (DAA 4,319 = dead₂ の蘇生・AAD 96 = ninth ⊊ cubes の新規死)。

## 根拠

実験 research/experiments/w109-f9-death-structure-20261203/ (proof.md 全称証明・
w109.js 検証器・outputs 4 本: k=4..50 を 3 分割 + out-of-sample k=51..57)。
S₉・B₉・NF₉・補題 C₉ は素数レベルで全称証明つき。D₉/LDC₉/K2₉/L₉ は
k=4..57・両側・6,917 実現パターンの有限完全列挙で照合 (全違反 0・B₉ は 111,418 ペア)。
dead₂/dead₃ の集計は w102/w104 公表値と完全一致し独立回帰となっている。

## 限界・次の課題

- 機械検証は有限 (k ≤ 57)。D₉ の⟸方向 (tw ⟹ 死) の任意 k での一般証明は
  「realized ⟹ pin は浅い」補題に帰着 (f=2/3/4/6/8/9 とも機械確認のみ・継続課題)。
- f=10 は w110 (K1591) で実施済み: ブロック {3,11}・衝突 {5}・B型キラー 21 個は
  25|k (k=25,50) に正確出現 (K1588 系の最初の偶数 f での実証)。
  ※本項目の旧記述「ブロックなし・衝突 {11}」は誤記 (正: ブロック {3,11}・衝突 {5})、
  w110 が機械データで訂正 (11-block は 11∤k で 922 死・5-collision は 5|k で 517 死)。
- slack キラー項の pin 条件 (j_p ≤ v_p(f) 必要十分性) の一般 f 特徴付け。
- 11×11 は本項目の対象外。
