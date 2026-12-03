---
id: K1589
title: "f=8 (q=p⁸) パターン死の構造 VI: 定理 D₈ — 実現パターンの f=8 死 ⟺ flag₈ (ns-on 座標 d で NPGL: 4|d / GSPLIT: 2|d ∨ 奇素因数 p ≢ 1 (mod 16)、x⁸ ≡ −1 の可解は v₂(p−1) > 3 ⟺ p ≡ 1 (mod 16)) ∨ tw2 (A₄/A₈/A₁₆/A₃₂・ε^s₂/ε^s₄/ε^s₈/ε^s₁₆ off、2-slack 深さ 5 = v₂(8)+2) ∨ tw3 (A₃/ε^s₃ off 単独・3|k 不要) ∨ tw5′ (A₅/ε^s₅ off 単独・5|k 不要 — いずれも (p−1)|8 のブロック素数、f=4 と同一形式) ∨ tw17 (A₁₇∧B₁₇ off ∧ 17|k・唯一の衝突素数)。**奇 slack なし** (8 の奇素因数なし) によりパターン形式はスラックキラー項を持たない純粋形、**K1₈ (全称): B型キラー不存在** (K1588 一般系の直接実証)、**L₈: 飢餓 witness ⊆ {2,3,5,17}**、**単調性は完全な全順序チェーン dead₂ ⊊ dead₄ ⊊ dead₈** (eighth ⊆ fourth ⊆ QR、転移行列は AAA/AAD/ADD/DDD の4種のみ)。k=4..50 両側 5,267 実現パターンで LDC₈・D₈・B₈ (79,272 照合)・構成的生存・単調性・witness すべて違反 0、dead₂=4,246・dead₄=4,714 は w102/w106 公表値と完全一致"
kind: proposition
status: proved
topics: [pgl2-psl2-combinatorics, verification, combinatorial-patterns, number-theory]
aliases: [w108, f8-death-structure, theorem-d8-eighth-powers]
relations:
  - type: extends
    target: K1587
    note: "一般 f 素数分類の f=8 予言 (blocks {3,5}・conflicts {17}・非 flag 素数 p ≡ 1 (mod 16)・2-slack 深さ 5・奇 slack なし) を機械検証で全確認。予言はすべて違反 0 で実証。"
  - type: extends
    target: K1588
    note: "B型キラー不存在の一般系 (奇素数 p|f で v₂(p−1) > v₂(f) のもののみ B型可能) を f=8 (奇素因数なし) で直接実証。f=2/3/4/6/8 構造対応表を完成。"
  - type: extends
    target: K1586
    note: "f=4 の構造 (ブロック {3,5}・tw3/tw5′ 単独形式・B型 0) を 2-slack 深さ 4→5 と衝突 17 の追加で引き継ぐ。単調性チェーン dead₂ ⊊ dead₄ ⊊ dead₈ の中間項を確定。"
  - type: depends_on
    target: K1581
    note: "LDC 枠組み (u 座標・局所許容集合・厳密ブロック・キラー/衝突・構成的生存) を f=8 に移植。17 衝突の機構は f=2 の 5 衝突・f=6 の 13 衝突と同一 (v_p(m)=1 両符号円筒)。"
artifacts:
  - path: research/experiments/w108-f8-death-structure-20261203/proof.md
    role: proof
    note: "§1 補題 S₈ (eighth の素数冪構造・flag₈ は p ≡ 1 (mod 16)・奇 slack なし)・§2 補題 B₈ (ブロック規則表)・§3 K1₈ (B型キラー不可能の全称証明)・§4 K2₈ (キラーソース分類)・§5 定理 D₈/LDC₈ (3-block・5-block の p|k 不要性)・§6 補題 L₈ (飢餓 witness ⊆ {2,3,5,17})・§7 全順序チェーンと転移行列・§8 f=2/3/4/6/8 対応表・§9 機械検証・§10 限界 (f=9 予言: 衝突 {3,7,19}・3-slack 深さ 3)。"
  - path: research/experiments/w108-f8-death-structure-20261203/w108.js
    role: verifier
    note: "d8 モード: powImageData(M,8)・J8Of (深さ 5)・strictlyBlocked8 (pinned 標準形のみ・unpinned 3/5 は e=1・unpinned 17 ブロック不可) vs bruteBlocked8 全列挙照合・ldc8 (キラー + 衝突 {17})・construct8・tw8Conditions (tw2 は A₄/A₈/A₁₆/A₃₂)・witness8・転移行列 (f2/f4/f8)・collapse-check。コアは w107.js から不改変複製。"
  - path: research/experiments/w108-f8-death-structure-20261203/outputs/w108-d8-k04-36.txt
    role: data
    note: "k=4..36 両側: 実現 3,043・dead₈ 2,735 (flag 1,519 + killer 1,140 + 17衝突 76 [k=17,34])・B₈ 39,625 OK・全照合違反 0・3-block 3∤k 死亡 899・5-block 5∤k 死亡 591。collapse-check 全 k 一致。"
  - path: research/experiments/w108-f8-death-structure-20261203/outputs/w108-d8-k37-45.txt
    role: data
    note: "k=37..45 両側: 実現 1,374・dead₈ 1,254 (flag 766 + killer 488)・B₈ 24,939 OK・全照合違反 0。"
  - path: research/experiments/w108-f8-death-structure-20261203/outputs/w108-d8-k46-50.txt
    role: data
    note: "k=46..50 両側: 実現 850・dead₈ 786 (flag 402 + killer 384)・B₈ 14,708 OK・全照合違反 0。"
scope: "f=1 パターン (NPGL/GSPLIT 両側) の f=8 死 (繊維が eighth(M) と交わらない) の構造。S₈・B₈・K1₈・L₈ は素数レベルで全称、D₈ の機械検証は k=4..50。"
evidence: "(1) **補題 S₈ (K1587 全称の f=8 インスタンス)**: eighth(2^a) = {1} (a≤5) / 1+32Z (a≥6) → J₈ = max(j₂, min(a₂,5))、eighth(3)={1}・eighth(9)=1+3Z、eighth(5)={1}・eighth(25)=1+5Z、eighth(17)={±1}、x⁸ ≡ −1 可解 ⟺ p ≡ 1 (mod 16)。(2) **補題 B₈ (機械 79,272 ペア違反 0)**: p=2: e=1 ∨ (σ=ε₂^true ∧ e≤J₈)、pinned 奇素数: σ=ε_p ∧ e≤j_p (スラックなし)、unpinned 3/5: σ=+1 ∧ e=1、unpinned 17: なし。(3) **K1₈ (全称証明+機械 0 個)**: f=8 は奇素因数なし → K1588 一般系により B型不可。直接証明: B型は 2-part e₂=1 (それ以上は flag₈) + 奇素数 covering → F=∅。(4) **K2₈ (機械 2,080 構造照合違反 0)**: A型キラーの非被覆ソースは 2-slack (955) / 3-block (813) / 5-block (312) / 複合 0、unpinned 17 はキラーに不可。(5) **定理 D₈/LDC₈ (機械 5,267 照合違反 0)**: dead₈ = 4,775 (90.7%) = flag 2,687 + 非flag 2,088 (killer-only 2,012 + 17衝突 76 [k=17,34])。3-block 3∤k 死亡 1,622・5-block 5∤k 死亡 993 ((p−1)|8 による A_p off 単独死)。(6) **補題 L₈ (機械違反 0+証明スケッチ)**: 飢餓 witness ⊆ {2,3,5,17}。unpinned では排除類 ⊆ {±1} に対し eighth(p) ≥ 3 類 (p ∉ {2,3,5,17}) は掃き切れない。(7) **単調性 (機械違反 0)**: 転移行列 AAA:492 AAD:61 ADD:468 DDD:4246 の4種のみ (DDA/DAD/ADA/DAA 型 0) → dead₂ ⊊ dead₄ ⊊ dead₈ (4,246 < 4,714 < 4,775)。dead₂=4,246・dead₄=4,714 は w102/w106 公表値と完全一致 (独立回帰)。(8) **構成的生存 (機械 492 OK / 不一致 0)**: 生存では r=su ∈ F ∩ eighth を構成、死亡は局所失敗 76 (= 17衝突と完全一致) または検証失敗 2,012 (= killer-only と完全一致)。"
---

## 定理

実現パターン (k 固定・NPGL/GSPLIT 両側) の f=8 死について:

1. **LDC₈**: dead₈ ⟺ flag₈ ∨ killer₈ ∨ collision{17}。
2. **パターン形式 D₈**: dead₈ ⟺ flag₈ ∨ tw2 (A₄/A₈/A₁₆/A₃₂・ε^s₂/ε^s₄/ε^s₈/ε^s₁₆ off) ∨
   tw3 (A₃/ε^s₃ off) ∨ tw5′ (A₅/ε^s₅ off) ∨ tw17 (A₁₇∧B₁₇ off ∧ 17|k)。
   奇 slack が存在しないためスラックキラー項はない。
3. **K1₈ (全称)**: f=8 の実現パターンに B型キラーは存在しない
   (K1588 一般系: 奇素数 p|f かつ v₂(p−1) > v₂(f) が必要、8 は奇素因数なし)。
4. **L₈**: 非 flag 死亡の witness 素数は {2,3,5,17} に含まれる。
5. **単調性 (チェーン)**: dead₂ ⟹ dead₄ ⟹ dead₈ (eighth ⊆ fourth ⊆ QR)。
   k=4..50 では死活は完全な全順序 (転移行列 4 種、厳密包含 4,246 < 4,714 < 4,775)。

## 根拠

S₈・B₈・K1₈・L₈ は K1587 の素数レベル全称定理と covering 論法で証明
(proof.md §1–§3, §6)。D₈/LDC₈ の両方向と K2₈ は k=4..50・両側・5,267 実現
パターンの有限完全列挙で照合 (全違反 0・B₈ は 79,272 ペア)。dead₂/dead₄ の
集計は w102/w106 公表値と完全一致し独立回帰となっている。機械検証は w108.js と
outputs 3 本が完結な証拠。

## 限界・次の課題

- D₈ の機械検証は k=4..50。k > 50 は未検証 (S₈/B₈/K1₈/L₈ は範囲外でも有効)。
- D₈ の⟸方向 (tw ⟹ 死) の任意 k での一般証明は「realized ⟹ pin は浅い」補題に
  帰着し、f=2/3/4/6/8 とも機械確認のみ (継続の一般課題)。
- 17 衝突の実現は k ∈ {17,34} のみと薄い。k=51 を含む延長検証の価値あり。
- 次の候補: f=9 (奇 f・ブロックなし・衝突 {3,7,19}・flag なし・3-slack 深さ 3・
  B型可能) で「奇 f は flag なし・B型あり」の f=3 との比較を検証。
- 11×11 は本項目の対象外。
