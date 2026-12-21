---
id: K1593
title: "f=28 (q=p²⁸) パターン死の構造 IX: 定理 D₂₈ — 実現パターンの f=28 死 ⟺ flag₂₈ (p ≢ 1 (mod 8)) ∨ tw2 (A₄/A₈/A₁₆ off・深さ 4) ∨ tw3 (A₃ のみ) ∨ tw5 (A₅ のみ) ∨ tw29 (A₂₉ off) ∨ tw7s (pin-aware 7-slack: v₇(m)=2 ∧ σ=ε₇ ∧ j₇=1)。**統一判定式 divergence の確定** (K1592 §10 予言の機械検証): f=28 は「B型キラー 0 (v₂(6)=1 ≤ v₂(28)=2) ∧ naive 形式 24 false positive (φ(343)=294 ∤ 28)」で、B型可能性と slack 項 naive-exactness の 2 条件が初めて分離 — p−1 が 2 冪なら同値だった f ≤ 12 の相関は偶然。**衝突なしでも pin-aware 項が必須になる最初の f** (w110–w111 の「衝突 ⟺ pin-aware 必須」観察の修正・破綻の真の判定式は φ(p^{v_p(f)+1}) | f)。**L₂₈: 飢餓 witness ⊆ {2,3,5,7,29}**、単調性 dead₄ ⟹ dead₂₈ ∧ dead₇ ⟹ dead₂₈ (dead₄ = 4,714 は w106 公表値と 3 つ目の独立回帰一致・dead₇ = 216 は f=7 の最初の機械データで k ∈ {49,50,51} のみ)。k=4..57 両側 6,917 実現パターンで LDC₂₈・D₂₈ refined・B₂₈ (111,418 照合)・構成的生存 (局所失敗 0)・単調性・witness すべて違反 0"
kind: proposition
status: proved
topics: [pgl2-psl2-combinatorics, verification, combinatorial-patterns, number-theory]
aliases: [w112, f28-death-structure, theorem-d28-divergence]
relations:
  - type: extends
    target: K1592
    note: "w111 §10 統一判定式の divergence 予言「f=28 は B型不可能 ∧ naive 破綻」を機械検証で確定。(i) B型 0 個 (K1588 判定式 v₂(6)=1 ≤ v₂(28)=2 のインスタンス)・(ii) naive 7-slack 項 (A₄₉ off) の 24 false positive (k=49:6・k=50:6・k=51:12、すべて j₇=0)・refined pin-aware 形式は 6,917/6,917 厳密。2 条件の独立性が確定し、p−1 が 2 冪のときの同値性は f ≤ 12 の観察相関の偶然だったことが判明。"
  - type: extends
    target: K1587
    note: "一般 f 素数分類の f=28 予言を機械検証で全確認。f=28 = 2²·7: ブロック {3,5,29}・slack {7} (7 は非ブロック・image₂₈(7)={1,2,4} の 3 類)・衝突なし・flag (p ≢ 1 (mod 8))・2-slack 深さ 4・7-slack 深さ 2 (image₂₈(49)={1,18,30} は非 singleton)。"
  - type: extends
    target: K1591
    note: "w110 の「pin-aware 必須 ⟺ 衝突素数あり」観察 (f=9: 961 FP・f=10: 93 FP) を修正: f=28 は衝突素数なしで pin-aware 7-slack 項が必須。破綻の真の判定式は w111 §10 (ii) φ(p^{v_p(f)+1}) | f で、衝突の有無は本質でない。"
  - type: related
    target: K1588
    note: "B型判定式 (v₂(p−1) > v₂(f)) の f=28 インスタンス: 奇素因数 7 の v₂(6)=1 ≤ 2 で B型 0 個 (予言どおり)。p−1 が 2 冪でない slack 素数 (7−1=6) を持つ最初の偶数 f での確認。"
artifacts:
  - path: research/experiments/w112-f28-divergence-20261203/proof.md
    role: proof
    note: "§1 事前理論 (K1587 f=28 予言)・§2 補題 S₂₈ (28th 像の機械列挙: image₂₈(49)={1,18,30}・image₂₈(9)={1,4,7}・image₂₈(25) 5 類・singleton {3,5,29,16})・§3 補題 B₂₈ (ブロック規則・7 は unpinned 不可)・§4 K2₂₈ (キラーソース・B型 0)・§5 定理 D₂₈ (⟸ 無条件証明・⟹ LDC 機械)・§6 L₂₈・単調性・転移行列 (f4,f7,f28)・§7 機械検証・§8 divergence 解析 (FP の完全分類・反例 witness r=361 = 403²⁸ mod 124950・j₇ 分類の構造的必然)・§9 限界。"
  - path: research/experiments/w112-f28-divergence-20261203/w112.js
    role: verifier
  - path: research/log/2026-12-03-w112-f28-divergence.md
    role: log
scope: "f=28 (28乗) における実現パターンの死の構造の完全な機械検証 (k=4..57・両側・主要項目すべて違反 0) と、D₂₈ ⟸ 方向の無条件証明 (singleton 像)、統一判定式 (K1592 §10) の divergence 確定 (B型可能性と naive-exactness の分離)。一般 f への帰着 (LDC の⟹方向・B型十分性) は未実施。"
evidence: "(1) **§2 補題 S₂₈ (機械列挙)**: image₂₈(3)=image₂₈(5)=image₂₈(29)=image₂₈(16)={1}・image₂₈(32)={1,17} (2-slack 深さ正確に 4)・image₂₈(7)={1,2,4} (3 類・7 は非ブロック)・image₂₈(49)={1,18,30} (非 singleton → naive 破綻の直接原因)・image₂₈(9)={1,4,7} (tw3=A₃ のみ・f=12 と相違)・image₂₈(25) 5 類。サイズは |image|=φ(p^a)/gcd(f,φ(p^a)) と一致。衝突素数なし ((p−1)/gcd(28,p−1)=2 の素数解なし)。(2) **補題 B₂₈ (機械 111,418 ペア違反 0・w109/w110/w111 と同数)**: p=2: e=1 ∨ (σ=ε₂^true ∧ e≤J₂₈=max(j₂,min(a₂,4)))・p=7: pinned のみ σ=ε₇ ∧ e≤min(a₇,max(j₇,2))・unpinned 7 は絶対不可 (3 類像)・3/5/29 unpinned: σ=+1 ∧ e=1・他 pinned: σ=ε_p ∧ e≤j_p。(3) **K2₂₈ (機械 2,620 構造照合違反 0)**: A型ソース 2-slack 1,165・3-block 961・5-block 450・29-block 20 (k=29,30,31 のみ)・7-slack 24 (k=49,50,51 のみ = 49 ∈ sD・すべて j₇=1 ∧ v₇(m)=2 ∧ σ=ε₇)・複合 0。**B型キラー 0** (K1588 判定式の f=28 インスタンス・予言どおり)。3-block 961・5-block 450 は f=12 と同数 (偶数 f で f 非依存)。(4) **定理 D₂₈/LDC₂₈ (機械 6,917 照合違反 0)**: dead₂₈ = 6,252 (90.4%) = flag 3,632 + killer 2,620 (B型 0)・alive 665。⟸方向は無条件証明 (singleton 像: 28 乗は d ∈ {4,8,16,3,5,29} で ≡ 1 (mod d)・tw7s は killer 論証)。(5) **divergence 確定 (本項目の主結果)**: naive 形式 (tw7s → A₄₉ off) は **24 false positive** (k=49:6・k=50:6・k=51:12・すべて j₇=0 unpinned)・**0 miss** (tw7s ⟹ A₄₉ off が項単位で成立するため構造的)。FP ⊆ {j₇=0} も構造的必然 (j₇=1 なら A₄₉ off は 7-slack killer になり必ず死ぬ・j₇≥2 なら A₄₉ は on)。反例 witness: k=51 NPGL `110100000000` は r=361 = 403²⁸ (mod 124950) で生存 (r ≡ 18 (mod 49) は image₂₈(49) の非自明類)。(6) **補題 L₂₈ (機械違反 0)**: 非 flag 死 2,620 の witness ⊆ {2,3,5,7,29}。(7) **単調性 (機械違反 0)**: 転移行列 (f4,f7,f28): AAA:665 AAD:20 ADD:24 DAD:6,016 DDD:192 (禁止形 0)。dead₄ (k=4..50) = 4,714 = w106 公表値 (3 つ目の独立回帰一致)。**dead₇ (k=4..57) = 216 は f=7 の最初の機械データ** (k ∈ {49,50,51} のみ: x⁷ ≡ x (mod 7) で 7-座標は恒等・深さ 2 (mod 49) が 49 ∈ sD の k で初めて効く・flag₇ = 0)。(8) **構成的生存 (機械 665 OK・局所失敗 0)**: 衝突なしの独立裏付け。"
---

## 定理

f=28・実現パターン (NPGL/GSPLIT 両側) に対し:

**dead₂₈ ⟺ flag₂₈ ∨ killer₂₈** (衝突素数なし)

パターン形式では

**dead₂₈ ⟺ flag₂₈ ∨ tw2 ∨ tw3 ∨ tw5 ∨ tw29 ∨ tw7s** (refined・厳密)

- flag₂₈: NPGL: 4|d / GSPLIT: 2|d ∨ 奇素因数 p ≢ 1 (mod 8) (= flag₄ = flag₁₂)
- tw2: A₄ ∨ A₈ ∨ A₁₆ off (2-slack 深さ 4)
- tw3: A₃ off のみ・tw5: A₅ off のみ (image₂₈(9)・image₂₈(25) は非 singleton)
- tw29: A₂₉ off 単独 (29 は新ブロック素数・29|k 不要)
- tw7s (pin-aware): j₇=1 かつ v₇(m)=2 ∧ σ=ε₇ の円筒が全ブロック

**divergence (K1592 §10 の確定)**: naive 形式 (tw7s → A₄₉ off) は
24 false positive を出し厳密でない。f=28 は「B型不可能 ∧ naive 破綻」で、
統一判定式の 2 条件 (i) v₂(p−1) > v₂(f)・(ii) φ(p^{v_p(f)+1}) | f が
独立であることを初めて分離した (p−1 が 2 冪なら同値・f ≤ 12 の相関は偶然)。
**衝突なしでも pin-aware 項が必須になる最初の f** — 破綻の判定式は
φ(p^{v_p(f)+1}) | f であって衝突の有無ではない。

**L₂₈**: 飢餓 witness ⊆ {2,3,5,7,29}。
**単調性**: dead₄ ⟹ dead₂₈ ∧ dead₇ ⟹ dead₂₈ (28th ⊆ fourth ∩ seventh)。

## 根拠

k=4..57 両側 6,917 実現パターン (w102–w111 と同一の in-sample 5,267 +
out-of-sample 1,650) で、LDC₂₈・D₂₈ refined 形式・B₂₈ 規則 (111,418 ペア)・
K2₂₈ 構造照合 (2,620)・構成的生存 (665・局所失敗 0)・単調性・witness
すべて違反 0 (w112.js・outputs・proof.md §7)。naive 形式の 24 FP は
outputs の NAIVE-FP 行に全記録 (k・side・pattern・j₇)。
D₂₈ の⟸方向は singleton 像による無条件証明つき (proof §5)。
FP の機構は反例 witness r=361 (403²⁸ mod 124950・r ≡ 18 (mod 49)) で実証 (proof §8)。

## 限界・次の課題

- LDC₂₈ (dead ⟹ flag ∨ killer) の任意 k での一般証明は未実施
  (f=2/3/4/6/8/9/10/12/28 とも機械確認のみ)。
- B型判定式の十分性は一般未証明 (必要性は K1592/w111 §3 で全称証明済み)。
- naive 破綻の検証は p² ∈ sD が必要で k ≤ 57 では f=28 が唯一
  (f=44 は 121 ∈ sD に k ≥ 119・f=52 は 169 に k ≥ 169 が必要・長期レーン候補)。
- 次候補: f=25 (深い奇 slack・B型可・衝突 {3,11})・f=16 (衝突なし・slack 素数
  なしで完全純ビット予想・2-slack 深さ 6)。
- 11×11 は本項目の対象外 (f=28 の 29-block 特徴付けは q=29^m 探索の
  枝刈り候補として長期レーンに接続可能)。
