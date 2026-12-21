---
id: K1584
title: "f=3 (q=p³) パターン死の構造 III: 定理 D₃ — 実現パターンの f=3 死 ⟺ (a) 3-slack キラー (σ=ε₃, v₃(m)=2, j₃=1, a₃≥2, 他奇素数 pinned ε_p=σ ∧ e≤j_p, v₂(m)≤1 ∨ (ε₂=σ ∧ v₂(m)≤j₂)) ∨ (b) 7|k ∧ 7 unpinned (cubes(7)={1,6}={±1} が f=3 の衝突素数)。強制死は f=3 に存在しない (−1=(−1)³ で C∩cubes≠∅ 常時、定理 NF₃)、witness ⊆ {3,7} かつ ∋3 ⟺ (a), ∋7 ⟺ (b) (定理 L₃)。3-slack のブロック規則 σ=ε₃ ∧ e≤2 (補題 B₃)、B 型キラーは 9|k に限る (補題 K2₃)、2 衝突・3 衝突は実現性で排除 (K4₃)。k=4..50 両側 5,267 実現パターンで D₃・B₃・構成的生存・NF₃・L₃・キラー構造すべて違反 0、dead₃ は崩壊差分 collapse_f1−collapse_f3 と全 k で一致"
kind: proposition
status: proved
topics: [pgl2-psl2-combinatorics, verification, combinatorial-patterns, number-theory]
aliases: [w104, f3-death-structure, theorem-d3-cubes]
relations:
  - type: extends
    target: K1581
    note: "LDC 枠組み (u 座標・局所許容集合・厳密ブロック・キラー/衝突) を f=2 (平方) から f=3 (立方) に移植し、K1581 の「f ≥ 3 への帰着の一般化」の空白を f=3 について解決。"
  - type: extends
    target: K1575
    note: "K1575 の f=3 崩壊表 (k=4..36、立方写像規準 3|λ(M) は必要条件のみ) の死因を構造的に完全特徴付け。dead₃(k) = collapse_f1 − collapse_f3 を全 k で再現し、k=36 (NPGL 64→32・GSPLIT 128→64) も一致。"
  - type: related
    target: K1574
    note: "定理 F (f-universality) により類構造は f 非依存。本項は f=3 固有の死の構造 (cubes の像の大きさに依存する部分) を特徴付け、両者は補完的。"
  - type: depends_on
    target: K1576
    note: "on-coset/繊維/円筒/pin (j_p, ε_p) の枠組みをそのまま使用 (QR を cubes に置き換え)。"
artifacts:
  - path: research/experiments/w104-f3-death-structure-20261203/proof.md
    role: proof
    note: "§0 cubes の構造・§1 定理 NF₃・§2 u 座標と補題 B₃ (ブロック規則の特徴付け)・§3 実現性補題 K1₃/K2₃/K4₃・§4 7 衝突・§5 定理 D₃・§6 定理 L₃・§7 f=2 との構造対応表・§8 機械検証・§9 限界。"
  - path: research/experiments/w104-f3-death-structure-20261203/w104.js
    role: verifier
    note: "d3 モード: cubesData (素数冪ごとの立方像と CRT membership)・pinState3 (p=2 の真の符号)・strictlyBlocked3 (規則) vs bruteBlocked3 (全数列挙) の照合・LDC₃ 述語・構成的生存 (U_p 全数探索 + CRT + su ∈ F ∩ cubes の検証)・NF₃ の s 構成・witness3・崩壊数独立照合。コアは w99.js/w102.js から不改変複製。"
  - path: research/experiments/w104-f3-death-structure-20261203/outputs/w104_d3_k4_36.txt
    role: data
    note: "k=4..36 両側: 実現 3,043・dead₃ 535 (キラー 355 [A 257/B 98] + 7 衝突 192 [両方 12])・B₃ 照合 39,625 OK・D₃ 3,043 OK・構成的生存 2,508 OK・NF₃ 3,043 OK・L₃ 1,070 OK・キラー構造 355 OK。dead₃ は w99 崩壊差分・K1575 の k=36 公表値と完全一致。"
  - path: research/experiments/w104-f3-death-structure-20261203/outputs/w104_d3_k37_45.txt
    role: data
    note: "k=37..45 両側 (新規 out-of-sample): 実現 1,374・dead₃ 266 (キラー 210 [A 150/B 60] + 7 衝突 56)・全照合違反 0。k=42 は 7 衝突のみ、k=45 は A+B 型キラー (9|k)、k=37/38 は A 型のみ (9|k−1/k−2, 3∤k)。"
  - path: research/experiments/w104-f3-death-structure-20261203/outputs/w104_d3_k46_50.txt
    role: data
    note: "k=46..50 両側 (新規 out-of-sample): 実現 850・dead₃ 132 (キラー 96 [A 96/B 0] + 7 衝突 36)・全照合違反 0。k=49 (7²|M) は 7 衝突、k=50 は 7|M だが 7∤k で無死 (σ=−1 側不在)。"
scope: "f=1 パターン (NPGL/GSPLIT 両側) の f=3 死 (繊維が cubes(M) と交わらない) の構造。定理は全称、機械検証は k=4..50。"
evidence: "(1) **定理 NF₃ (証明)**: s = CRT(ε_p/1) は ±1 成分ゆえ cubes に入り C ∩ cubes ≠ ∅ 常時。f=2 の forcing 死に対応する現象なし (f=2 forcing パターン 2,109 個中 1,740 個が f=3 で生存)。(2) **補題 B₃ (証明+機械検証 79,272 ペア)**: 厳密ブロックは p=2: e=1 ∨ (σ=ε₂ ∧ e≤j₂)、p=3 pinned: j₃≥2 は σ=ε₃∧e≤j₃、j₃=1∧a₃≥2 は σ=ε₃∧e≤2 (3-slack)、j₃=1∧a₃=1 は σ=ε₃∧e≤1、p≥5 pinned: σ=ε_p∧e≤j_p、奇 unpinned: なし (cubes(p)≥2 類)。(3) **実現性補題**: 3-slack なしのキラーは r ≡ σ (mod m) を強制し F=∅ (K1₃)、実現キラーは σ=ε₃∧v₃(m)=2∧j₃=1∧a₃≥2+他素数条件 (K2₃、B 型は 9|k に限る)、2 衝突・3 衝突は F=∅ で非実現 (K4₃)。(4) **定理 D₃ (証明)**: (⟸) キラーは全素数ブロック、7 衝突は cubes(7)={±1} の両符号喪失。(⟹) キラー・7 衝突なしなら局所選択 (pinned: 1+p^{j_p}、3-slack: 10、2: 1+2^{j₂} or 3/5 mod 8、unpinned p∉{3,7}: cubes(p)\\{±1}、unpinned 3/7: 8・10 型/6・8 型の符号選択) を CRT 結合し su ∈ F ∩ cubes を構成。(5) **定理 L₃ (証明)**: (a) ⟹ F の 3 射影 ⊆ {4,7} または {2,5} (mod 9) で非立方、(b) ⟹ 7 射影 ⊆ {2,3,4,5}。(6) 機械検証 k=4..50 両側 5,267 実現パターン: D₃・B₃・構成的生存・NF₃・L₃・キラー構造すべて違反 0。dead₃ は f=3 パターン文字列全列挙による独立計算 (collapse_f1 − collapse_f3) と全 k で一致。"
---

## 定理

以下、NPGL/GSPLIT 両側・K1576/K1581 の規約 (M = L/2L、F = 繊維、pin・j_p・ε_p)。cubes(M) = {x³ : x ∈ (Z/M)*}、dead₃ = F ∩ cubes = ∅。

1. **定理 NF₃ (強制死なし)**: 任意の実現パターンで C ∩ cubes(M) ≠ ∅ (s = CRT(ε_p/1) が立方数: −1 = (−1)³)。f=2 の forcing 死に対応する現象は f=3 に存在しない。
2. **補題 B₃ (厳密ブロックの特徴付け)**: 円筒 c=(m,σ) が素数 p でブロック (U_p = cubes(p^{a_p}) ∩ {u ≡ 1 (mod p^{j_p})} の全元が標的 τ ≡ s⁻¹σ に一致) する条件: p=2: e=1 ∨ (pinned ∧ σ=ε₂ ∧ e≤j₂)。p=3 pinned: (j₃≥2: σ=ε₃∧e≤j₃) / (j₃=1∧a₃≥2: σ=ε₃∧e≤2 = 3-slack) / (j₃=1∧a₃=1: σ=ε₃∧e≤1)。p≥5 pinned: σ=ε_p∧e≤j_p。奇 unpinned: なし。
3. **実現性補題**: 3-slack を経由しないキラーは F=∅ で非実現 (K1₃)。実現キラーの構造は σ=ε₃, v₃(m)=2, j₃=1, a₃≥2, 他の奇素数 p|m は pinned ∧ ε_p=σ ∧ e≤j_p, v₂(m)≤1 ∨ (ε₂=σ ∧ v₂(m)≤j₂) (K2₃)。B 型 (σ=−1) は 9|k に限る。2 衝突 (cubes(4)={±1}) と 3 衝突 (cubes(9)={±1}) は実現性で排除 (K4₃)。
4. **定理 D₃ (f=3 の死の完全な特徴付け)**: dead₃(P) ⟺ (a) 3-slack キラーが存在 ∨ (b) 7|k ∧ 7 unpinned。(b) は cubes(7)={1,6}={±1} が f=3 の衝突素数であることによる (f=2 の 5 に対応)。7∤k なら σ=−1 側の円筒が存在せず衝突しない。
5. **定理 L₃ (witness)**: dead₃ の witness 集合 ⊆ {3,7}、witness ∋ 3 ⟺ (a)、witness ∋ 7 ⟺ (b)。
6. **f=2 との構造対応**: 強制死 (−1 の非 f 乗) は f 偶数のみ、衝突素数は f 乗像が {±1} になる最小素数 (f=2: 5、f=3: 7)、キラー slack は f の素因子の Sylow (f=2: p=2 の ρ₂、f=3: p=3 の 1+9Z)、unpinned ブロックは f=2 の p=3 のみ (QR(3)={1} 単点)。

## 根拠

実験 research/experiments/w104-f3-death-structure-20261203/ (proof.md 全称証明・w104.js 検証器・outputs k=4..50 両側 3 分割)。
定理は全称証明つき。機械検証は独立の有限確認: dead₃ は (i) 繊維 ∩ cubes の全数判定と (ii) f=3 パターン文字列全列挙による崩壊差分の二重計算で一致、k=4..36 は w99/K1575 公表値と完全一致 (回帰)、k=37..50 は新規 out-of-sample。B 型キラーが 9|k の k (9,18,27,36,45) にのみ出現することは K2₃ の 9|k 強制の独立確認となっている。

## 限界・次の課題

- 機械検証は有限 (k ≤ 50)。定理自体は全称。
- f ≥ 4 への一般化: **f=4 は K1586 (定理 D₄) で完全に特徴付け** (死 ⟺ flag₄ ∨ tw3 ∨ tw5′ (A₅ off 単独) ∨ tw2 (2-slack 深さ 4)、強制死は復帰 (p ≢ 1 (mod 8))、衝突素数なし、witness 飢餓 ⊆ {2,3,5}、単調性 dead₂ ⟹ dead₄)。**本項 §7 予言の訂正**: 衝突素数候補 p=17 は fourth(17)={±1,±4} で衝突ではなく、f=4 の衝突素数は存在しない ((p−1)/gcd(4,p−1)=2 に奇素数解なし)。一般 f の素数分類 (ブロック: (p−1)|f・衝突: (p−1)/gcd(f,p−1)=2・−1 可解: v₂(p−1)>v₂(f)) は K1587。
- 11×11 (k=121) への接続: f=3 崩壊数の判定高速化を通じた間接寄与にとどまる (全時点 UNKNOWN・verdict 不消費)。
