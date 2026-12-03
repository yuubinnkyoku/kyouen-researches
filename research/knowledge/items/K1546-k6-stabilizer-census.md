---
id: K1546
title: "PGL(2,q) の P¹ 6点部分集合の安定化群センサスと部分分類（q 素数 5..41: T1/C2/V₄/C5/S₃(regular)/D₁₂/S₄(八面体)/S₅(q=5)・C₄/D₄/C₃ は全称除外・フレーバー別分裂則）"
kind: proposition
status: computed
topics: [group-theory, combinatorics, verification]
aliases: [w73, k6-stabilizer-census, k6-split-table]
relations:
  - {type: extends, target: K1545, note: "K1545 が次候補に挙げた『k=6（偶数集合）への拡張』の第一歩。k=5 で現れた C₄/S₃(3+2)/D₅/F₂₀ は k=6 では出現せず、S₃ regular・D₁₂・S₄（八面体）・V₄(4+2) が現れる。定理1–4（C5 は x⁶−x 係数比較で stab ちょうど C₅、D₁₂ は x⁶−1 係数比較で stab ちょうど D₁₂、位数 4 元を含む集合はすべて共役で八面体 O={0,∞,±1,±α} で stab ちょうど S₄（調和对判定による対順列の特徴づけ）、C₃ は normalizer lifting で必ず S₃ に拡大）は全称証明済み。"}
  - {type: related, target: K1541, note: "軌道数 N₆^PGL の per-orbit 解剖データ。全 11 体（q=5..41 素数）で N_PGL・N_PSL（index-2 補題予測）・分裂数が w70 の要素ごと Burnside と 11/11 一致。"}
  - {type: related, target: K1542, note: "N₆^PSL = N₆^PGL + #split-orbits の split 側をフレーバー別に分解: T1 常に・C5 常に・C2 は q mod 4・V₄ all-split は q ≡ 1 mod 4・D₁₂ は q ≡ 1 mod 12・S₄ は q ≡ 1 mod 8・S₃ は (位数3 fw)×(対合 fw) の組。69 フレーバー群で予測=観測（FAIL 0）。"}
  - {type: related, target: K1538, note: "k=4 では char 3 で調和類が潰れ stab 48 = 2·24 の例外があった（q=9 part1111）。k=6 の八面体型でも char 3（q=9,81,…）では cr(1,α;−1,−α)=2=−1 となり調和判定が崩れる可能性があり、GF(9) leg が検証課題。"}
  - {type: related, target: K1557, note: "型別閉形式・A4/A5/V4N 除外の完成。k=6 の exact 安定化群を 13 型に確定し、A4/A5/V4N を全称除外（補題L2: 1 点を固定する対合は高々 1 つ）、N_V4A/B/M・N_C2s/n/u の閉形式と G_split(6,q) の型別分解（定理T）を与えた。本項の限界欄『A₄/A₅/S₅(一般 q)/混成型の全称除外は未完了』は K1557 で解決済み。S₃-regular の軌道数も K1553 の nExact_c で閉形式化済み。"}
artifacts:
  - {path: research/experiments/w73-k6-stabilizer-census-20261202/proof.md, role: proof, note: "補題0（k=6 要素目録: 安定化群要素の位数は 2..6、素数 q≥7 では unipotent 不可）、定理1（C5 型: 共役一意性 + x⁶−x 多項式係数比較で stab ちょうど C₅、b≠0 分岐は u²+3u−4=0 で u=1 が det=0、u=−4 が char 5 を強制し排除）、定理2（D₁₂: split フレーバーの stab ちょうど 12 を x⁶−1 係数比較で完全決定）、定理3（八面体定理: 位数 4 元を含む 6 集合は O に共役、調和对判定で stab = ⟨x↦αx, x↦1/x, x↦(x+1)/(x−1)⟩ ≅ S₄ 24、q≥13）、定理4（C₃→S₃ normalizer lifting、3+3 集合は反転対合を常に含む）、定理5（フレーバー別分裂則の導出）。"}
  - {path: research/experiments/w73-k6-stabilizer-census-20261202/w73.js, role: verifier, note: "全数軌道 BFS（orbit = G·rep、訪問済み集合の pack キーは 6 点を 6bit×6=36bit 整数に圧縮）+ 軌道ごとの安定化群全要素採集（位数プロファイル・集合内 fp・大域 fp・軌道分割・PSL 所属）+ Burnside 独立照合 + PSL 直接センサス（pslcheck）+ 分裂則 lawcheck（69 フレーバー群 FAIL 0）。q 素数 5..41。"}
  - {path: research/experiments/w73-k6-stabilizer-census-20261202/outputs/w73_census_table.txt, role: output, note: "q 別の軌道数・分裂数・型別軌道数表（型[part] 大域fp SPLIT x個数）と PSL_direct・w70 照合列。"}
  - {path: research/experiments/w73-k6-stabilizer-census-20261202/README.md, role: output, note: "実行記録・検証 5 系統（Burnside・PSL 直接・w70 外部照合・lawcheck・調和判定）の結果と限界の開示。"}
---

## 命題・範囲

q を素数、S ⊂ P¹(F_q)、|S| = 6。

1. **定理1（C5 型、全称）**: 5|q−1 のとき、位数 5 の semisimple 元を
   安定化群に持つ 6 集合はすべて PGL 共役で {0} ∪ μ₅ と一致し、
   安定化群はちょうど C₅（位数 5）。軌道は各 q で 1 本。
2. **定理2（D₁₂ 型、split フレーバー全称）**: 位数 6 元を含む 6 集合は
   6-cycle 集合で、split（6|q−1）/nonsplit（6|q+1）各フレーバーで
   共役一意。split フレーバーの安定化群は x⁶−1 係数比較により
   ちょうど {x↦ωx, x↦ω/x : ω⁶=1} ≅ D₁₂。各 q（6|q²−1）で軌道 1 本。
3. **定理3（八面体 S₄ 型、全称 char≠2,3・q≡1 mod 4・q≥13）**: 位数 4 元を
   含む 6 集合はすべて O = {0,∞,±1,±α}（α²=−1）に共役で、
   Stab(O) = ⟨σ: x↦αx, τ: x↦1/x, ρ: x↦(x+1)/(x−1)⟩ ≅ S₄、位数 24。
   対構造 {0,∞}/{±1}/{±α} は「調和パートナー対の個数 ≥1（実際ちょうど 2）」
   という Möbius 不変量で特徴づけられ、stab は対の順列を誘導する。
   q = 5 では O = P¹(F₅) に退化し stab = PGL(2,5) ≅ S₅（120）。
   帰結: k=6 に C₄/D₄ 単独の安定化群は存在しない（k=5 の C₄ 型との差の
   機構: 6 点は 4-cycle＋両固定点を含み、torus normalizer の鏡映が集合を保つ）。
4. **定理4（C₃ 除外、全称）**: 3+3 パターンの 6 集合は位数 3 元を反転する
   対合を常に安定化するので C₃ 単独は存在せず stab ⊇ S₃。
5. **定理5（フレーバー別分裂則）**: PGL 軌道の PSL 分裂は index-2 補題と
   要素所属則（split 位数 o: o|(q−1)/2、nonsplit: o|(q+1)/2）から
   フレーバーごとに決まる: T1 常に・C5 常に・C2 split fw ⟺ q≡1 (4)・
   C2 nonsplit fw ⟺ q≡3 (4)・V₄ all-split ⟺ q≡1 (4)（混合は不可）・
   D₁₂ ⟺ q≡1 (12)・S₄ ⟺ q≡1 (8)・S₃ は (位数3 fw × 対合 fw) 組。
6. **センサス（computed）**: q = 5,7,11,13,17,19,23,29,31,37,41 の全 6 集合
   （q=41 で 5,245,786 集合）を全数分解。型は
   T1 / C2(2fw) / V₄(4+2)(2fw) / C5(5+1) / S₃(6 regular) / D₁₂(6) /
   S₄(6) / S₅(q=5) のみで、C₃/C₄/C₆/C₇/D₄/D₅/F₂₀/A₄/A₅ は不出现。
   S₃-regular の軌道数は 17:1, 19:2, 23:3, 29:3, 31:4, 37:4, 41:5
   （閉形式は未解決）。T1 は q≥17 で初出現。

## 現在の根拠と限界

- proof.md に定理1–5 の証明（定理2 の nonsplit フレーバーの位数 12 と
  定理5 の所属則は有限機械検証 + 既知補題）。
- 機械検証 5 系統: Burnside 独立一致（11 体）・PSL 直接センサス vs
  index-2 予測（9/9）・w70 要素ごと Burnside との外部照合（11/11、
  N_PGL/N_PSL/nSplit すべて）・分裂則 lawcheck（69 フレーバー群 FAIL 0）・
  調和判定（5 体、不一致 0）。
- 限界: q は素数のみ。A₄/A₅/S₅(一般 q)/混成型の全称除外は未完了
  （w72 の Borel Sylow-2 路線の適用が次段階）。GF(9)（char 3 で
  調和判定が崩れる可能性・k=4 の stab 48 先例）、GF(25)（subfield 型
  P¹(F₅) 6 集合で stab = S₅ が現れるはず）、偶素数 q（位数 4 元集合の
  stab ≥ D₄）は未実施。
- 標準 11×11 空盤・closure class は全時点 UNKNOWN・verdict 不消費。
