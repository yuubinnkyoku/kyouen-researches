---
id: K1585
title: "witness calculus (定理 W・全称・両側・k≥4): witness 素数の完全特徴付け — **p≥7 の新規特徴付け: witness-p ⟺ (pinned ∧ ε_p=−1 ∧ p≡3 (mod 4))、このとき forcing ∧ p|k** (w102 定理 L/L″ を forcing 死の witness まで精密化)。p=2: witness-2 ⟺ tw2・p=3: witness-3 ⟺ tw3・p=5: witness-5 ⟺ tw5 ⟺ (5|k ∧ 5 unpinned)【5 ∤ k なら witness-5 は発生しない — K1583 (並走・Sylow 構成) と独立の繊維二分法による証明】・系 W1: 飢餓 witness ⊆ {2,3,5}【w102 定理 L″ の独立再導出】・系 W2: witness-p (p≥5) ⟹ p|k。機構は繊維二分法 (補題 D: unpinned ∧ p∤k は ρ≢1 (mod p) の全成分が生きる・unpinned ∧ p|k は ρ≢±1 (mod p) の全成分が生きる・pinned は ε_p で ±1 に固定)。さらに定理 FM (flip-merge 存在基準・全称): Merge-Lemma フリップ対が alive で実在するのは k が素数 ≡ 1 (mod 4) のときかつそのときに限り、フリップは全単射で対数 = a10 = a20 (合成 k は真約数 d≥3 が B_d を強制変更してフリップベクトルを非実現化、p≡3 (mod 4) は −1 非平方で (0,2) 側死亡、p≡1 (mod 4) は判別式 −4Λ′² の CRT で必ず実現)。f=2 崩壊数・最小周期表を k=37..170 に拡張 (k=4..36 公表 66/66 一致・k=121 は 24/48・フリップ対は 17 個の 1mod4 素数のみ)。w102 LDC バッテリを独立実装で k=4..160 完全再現 (314/314 per-k 行一致) + k=161..170 out-of-sample"
kind: proposition
status: proved
topics: [pgl2-psl2-combinatorics, orbit-counting, verification, combinatorial-patterns, number-theory]
aliases: [w105, witness-calculus, theorem-w, flip-merge-existence, theorem-fm, f2-table-k37-170]
relations:
  - type: extends
    target: K1581
    note: "w102 LDC バッテリを独立実装 (増分集計) で k=4..160 完全再現 (314/314 per-k 行一致) + k=161..170 out-of-sample。定理 W の p≥7 特徴付けにより w102 定理 L/L″ を forcing 死の witness 素数の側まで精密化 (witness-p (p≥7) ⟹ forcing ∧ p|k)。"
  - type: related
    target: K1583
    note: "並走実行が定理 C(iv) (5∤k なら witness-5 なし・witness-5⟺tw5・飢餓 witness 集合 = tw 集合) を Sylow+部分群 H+h₀ 構成で先行公表 (commit 5177e0ba・機械検証 k=4..190)。本項は同じ 5∤k 側を含む witness calculus 全体を繊維二分法 (補題 D) で独立に証明 (機械検証 k=4..170・両者の 161..170 は重複検証として相互補完)。本項の新規部分は p≥7 の特徴付けと定理 FM。"
  - type: extends
    target: K1578
    note: "命題 W (tw ⟹ dead) の逆 (witness ⟹ tw) を全素数に対して確定し、witness calculus を完成。死亡構造の逆帰属経験則を全称定理に昇格。"
  - type: extends
    target: K1573
    note: "Merge Lemma の alive フリップ対の存在基準 (定理 FM): k が素数 ≡ 1 (mod 4) と同値・全単射つき。k=5/13/17/29 家族の観察を全称特徴付けに昇格し、k=37..157 の 13 個の新規 1mod4 素数 (37,41,53,61,73,89,97,101,109,113,137,149,157) で out-of-sample 検証。"
  - type: extends
    target: K1576
    note: "f=2 崩壊数・最小周期表を k=37..170 に拡張 (公表 k=4..36 と 66/66 一意一致)。k=121 = 24/48 は w102 per-k 行の算術 (patterns−dead) と独立再列挙で一致。周期は実効モジュラス公式 (周期補題・証明概要つき) で計算し公表 66 値と完全一致。"
  - type: related
    target: K1577
    note: "死亡構造 (命題 R・starvation) の witness 素数側の完全特徴付けを提供。飢餓 witness 分布 2:9482・3:7550・5:2322 (k=4..170) は全て定理 W の帰結と整合。"
artifacts:
  - path: research/experiments/w105-witness-calculus-fm-f2table-20261203/proof.md
    role: proof
    note: "§0 規約・§1 補題 D (CRT 繊維構成)・§2 定理 W の証明 (繊維二分法: unpinned/p∤k・unpinned/p|k・pinned ε=±1 の全ケース) と系 W1 (L″ 独立再導出)・W2 (witness ⟹ p|k)・§3 定理 FM の証明 (合成/偶数/3mod4 素数の障害 3 種 + 1mod4 素数の判別式 −4Λ′² 構成・全単射)・§4 f=2 表拡張と周期補題 (effA/effB の素冪分解証明概要)・§5 機械検証・§6 限界 (a10 の閉形式は未予想)・§7 再現コマンド。"
  - path: research/experiments/w105-witness-calculus-fm-f2table-20261203/w105.js
    role: verifier
    note: "w102.js コア (patternN/G・onPins・forcingFlag・pinState・cylinders・strictlyBlocked・ldcDead・trivialWits) を不改変移植 + 列挙を増分集計 (クラス文字列非保持) に再構成。新規: witness calculus 検査 (定理 W)、フリップ対検出と a10/a20 全単射検査 (定理 FM)、effA/effB/f2Period (周期補題)、公表値回帰 (崩壊数・周期 k=4..36・フリップ対 k=5/13/17/29)。モード: node w105.js full <kmin> <kmax>。"
  - path: research/experiments/w105-witness-calculus-fm-f2table-20261203/outputs/w105_full_4_100.txt
    role: data
    note: "k=4..100 両側: 実現 17,183・LDC 一致 (w102 公表 194 per-k 行と完全一致)・定理 W・FM 違反 0・飢餓 witness 2:4092・3:3324・5:974 (w102 公表分布と完全一致)・フリップ対 k=5/13/17/29/37/41/53/61/73/89/97。"
  - path: research/experiments/w105-witness-calculus-fm-f2table-20261203/outputs/w105_full_101_130.txt
    role: data
    note: "k=101..130 両側: 実現 8,658・per-k 行 w102 と完全一致・k=121: NPGL collapse=24 period=71995・GSPLIT collapse=48 period=575960 (patterns−dead 算術 240−216/320−272 と一致)・フリップ対 k=101/109/113。"
  - path: research/experiments/w105-witness-calculus-fm-f2table-20261203/outputs/w105_full_131_160.txt
    role: data
    note: "k=131..160 両側: 実現 9,876・per-k 行 w102 と完全一致・フリップ対 k=137/149/157・k=169 は含まれず (161..170 側)。"
  - path: research/experiments/w105-witness-calculus-fm-f2table-20261203/outputs/w105_full_161_170.txt
    role: data
    note: "k=161..170 両側 (新規 out-of-sample): 実現 3,876・alive 側 LDC 一致 736/736・D 違反 0・定理 W・FM 違反 0・k=169 (13²): collapse 20/40 でフリップ対なし (定理 FM: 合成数)・フリップ対なしのチャンク (1mod4 素数が 161..170 に存在しない)。"
  - path: research/log/2026-12-03-w105-witness-calculus.md
    role: log
scope: "f=1 パターン (NPGL/GSPLIT 両側・k ≥ 4) の witness 素数 (繊維全類が p 成分で非平方) の特徴付けと Merge-Lemma フリップ対の存在基準。定理 W・FM は全称、f=2 表 (k=37..170) と機械検証 (k=4..170・39,593 実現パターン) は有限計算。merge 後の多項式数は K1573 と同じく単射性に条件付き。"
evidence: "(1) **定理 W (全称証明・proof.md §2)**: 繊維二分法。補題 D (CRT 繊維構成): p unpinned かつ p ∤ k なら任意の ρ ≢ 1 (mod p) が繊維に現れ (p ≥ 5 で QR(p)∖{1} ≠ ∅ → 非 witness)、p unpinned かつ p | k なら任意の ρ ≢ ±1 (mod p) が現れる (p ≥ 7 で QR(p)∖{±1} ≠ ∅ → 非 witness)。pinned は ε_p = +1 → ρ=1 (平方)、ε_p = −1 → ρ=−1 (p≡3 mod 4 で非平方 → witness、ns-on pin d が p|d|k と forcing を付与)。p=3,5 は QR(p)∖{±1} = ∅ で二分法の例外となり、3 は tw3 (A_3 off 円筒が ρ≡1 を掃引)、5 は tw5 (A_5∧B_5 off 円筒が QR(5)={±1} を全掃引) に帰着。3|k では (Z/3)*={±1} のため実現パターンの 3 は必ず pinned。(2) **定理 FM (全称証明・proof.md §3)**: 障害 — k 合成 (真約数 d≥3 の B_d がフリップで強制変更され非実現化)、4|k (s≡−1 (mod 4) が非平方)、k≡2 (mod 4) (k/2≥3 が真約数)、p≡3 (mod 4) (−1 非平方)。存在 — p≡1 (mod 4): all-A-on は alive で (1,0)、フリップは t′≡t (mod Λ′)・(t+Λ′u)²≡−1 (mod p) (判別式 −4Λ′²、−1∈QR(p)) で QR クラスとして実現。逆方向は判別式 4Λ′² (常に平方) で全単射。(3) **機械検証 (k=4..170 両側・39,593 実現パターン)**: wit2⟺tw2・wit3⟺tw3・wit5⟺tw5・p≥7 witp⟺(ε=−1∧p≡3 mod 4)・witness-p(p≥7)→forcing・witness-p(p≥5)→p|k・飢餓 witness ⊆ {2,3,5}・tw*→dead・フリップ対 = a10 = a20 (17 個の 1mod4 素数)・非 1mod4 素数・合成数は 0 対 — 全て違反 0。(4) **回帰**: w102 per-k 行 314/314 完全一致 (k=4..160・独立実装)、w95b/K1576 崩壊数・周期 66/66、フリップ対 k=5:1/1・13:2/2・17:4/6・29:6/6、飢餓 witness 分布 k=4..100 一致。"
---

# witness calculus (定理 W) と flip-merge 存在基準 (定理 FM)

## 命題

NPGL/GSPLIT 両側・k ≥ 4・M = L / 2L・実現パターン P・素数 p | M とする
(規約・記号は K1581 継承: tw2/tw3/tw5、pin (j_p, ε_p)、witness-p、forcing)。

1. **定理 W (witness calculus・全称)**:
   - p = 2: witness-2 ⟺ tw2 (K1578 命題 W・K1581 C(i) の再援用)。
   - p = 3: witness-3 ⟺ tw3 (K1581 C(ii) と整合する独立証明)。
   - p = 5: **witness-5 ⟺ tw5 ⟺ (5 | k ∧ 5 unpinned)**。5 ∤ k なら witness-5 は発生しない
     (K1583 と独立の繊維二分法による証明)。
   - p ≥ 7: **witness-p ⟺ (p pinned ∧ ε_p = −1 ∧ p ≡ 3 (mod 4))**。このとき P は forcing かつ p | k。
   - 系 W1: 飢餓死 (非 forcing 死) の witness はすべて {2, 3, 5} (w102 定理 L″ の独立再導出)。
   - 系 W2: witness-p (p ≥ 5) ⟹ p | k。
2. **定理 FM (flip-merge 存在基準・全称)**: K1573 Merge Lemma のフリップ
   ((A_k,B_k) = (1,0)↔(0,2)・GSPLIT (ε^s_k,ε^n_k) = (1,0)↔(0,1)、k 奇数) が
   alive パターンの対として実在するのは **k が素数 ≡ 1 (mod 4)** のときかつそのときに限る。
   そのときフリップは alive-(1,0) と alive-(0,2)/(0,1) の全単射で、対数 = a10 = a20 ≥ 1
   (all-A-on パターンとそのフリップが必ず対をなす)。
3. **f=2 崩壊数・最小周期表の拡張 (有限計算・k=37..170 両側)**: collapse_f2 = #alive
   (K1576 定理 Q)。最小周期は座標別実効モジュラス (effA: 2^a a≤3 と 3^1 を strip・
   2^a→2^(a−1) (a≥4)・他 p^b。effB: 4|m か p≡3 (mod 4)|m で定数 0・他は p≡1 (mod 4) の p^b)
   の lcm (周期補題・公表 66 周期と完全一致)。ハイライト: k=121: 24/48・71995/575960、
   k=169: 20/40 (フリップ対なし・定理 FM)、フリップ対は 17 個の 1mod4 素数のみ
   (5,13,17,29,37,41,53,61,73,89,97,101,109,113,137,149,157)。
4. **LDC 独立再現**: k=4..160 両側 314 per-k 行が w102 公表 output と完全一致
   (実装は独立: w102 はクラス文字列保持・w105 は増分集計)。k=161..170 は out-of-sample
   (alive 側 LDC 736/736・D 違反 0・B 型キラー 0)。

## 根拠

実験 research/experiments/w105-witness-calculus-fm-f2table-20261203/
(proof.md: 定理 W・FM の全称証明と周期補題・w105.js 検証器・outputs k=4..170)。
定理は全称証明つき。機械検証は独立した有限確認 (k=4..170・39,593 実現パターン・全違反 0)。

## 限界・次の課題

- merge 後の多項式数 (merged) の予言には K1573 と同じく単射性 (k ≥ 29 未証明) が必要。
  本項が確定するのは alive フリップ対の数 (a10 = a20) まで。
- 定理 FM の対数 a10 の閉形式は未予想 (k=5:1, 13:2, 17:4, 29:6, 37:8, 41:4, 53:4, 61:4,
  73:4, 89:4, 97:12, 101:12, 109:6, 113:8, 137:12, 149:6, 157:8 — ℓ=(p−1)/2 と非単調)。
- 定理 W の d 次元版・r 人対戦版への移植 (繊維二分法は on/off 円筒構造のみを使用)。
- 11×11 盤面探索への直接的効果なし (PGL(2,q) 軌道理論レーン・全時点 UNKNOWN・verdict 不消費)。