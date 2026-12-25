---
id: K3263-emxen-cycobs
kind: theorem-package
status: proved
topics: oddq, code, cyclic-code, product-code, automorphism-group, weight-enumerator, permutation-invariant, polynomial-factorization, invariant, classification, gcd
aliases: [LEM-CYCEQ full N-cycle in Aut iff cyclic-equivalent, CYC-OBS weight enumerator obstruction, DIM-OBS dimension obstruction, E_4xE_6 not cyclic Aut-free, E_6xE_6 not cyclic, E_3xE_9 not cyclic, E_9xE_9 not cyclic, E_4xE_8 not cyclic, E_8xE_8 not cyclic, E_6xE_9 not cyclic, E_5xE_10 not cyclic, E_4xE_10 not cyclic, E_3xE_12 not cyclic, E_6xE_8 not cyclic, E_4xE_12 not cyclic, gcd>1 product noncyclic 15-case Aut-free sweep, cyclic candidate enumeration complete via irreducible factorization]
relations:
  - type: resolves-open
    target: K3256
    note: "K3256 open「E_4×E_6 の cyclic 判定（G_6 に 24-cycle なしは確定済みだが full Aut 未知）」を解決: CYC-OBS により E_4×E_6 は非 cyclic。Aut を一切列挙せず（G_6 の外も含む full Aut に 24-cycle が存在しないこと）、K3256 の G-NO24 を full Aut に強化。|Aut(E_4×E_6)| の完全同定は引き続き open（本判定には不要だった）。"
  - type: resolves-open
    target: K3254
    note: "K3254 open「残りの gcd>1 積ケース（E_4×E_6・E_6×E_6・E_3×E_9 等）の cyclic 判定」を解決: m,n ≥ 3・gcd > 1 の 15 ケース（(3,3),(3,9),(5,10),(9,9),(4,4),(3,6),(4,6),(4,8),(6,6),(3,12),(6,8),(4,12),(4,10),(6,9),(8,8)）がすべて非 cyclic と確定。手法は Aut-free（CYC-OBS/DIM-OBS）で、K3254 の懸念「AGL(4,2) 列挙は N=16 が実用上限・E_4×E_6 は N=24 で完了法が重い」を回避。(4,4)・(3,6) は K3254 の Aut 列挙判定の独立再証明。"
  - type: related
    target: K3223
    note: "K3223 の判定原理「Aut に full N-cycle なし ⟹ いかなる置換でも cyclic にならない」を LEM-CYCEQ として両向きの同値形に整理（full N-cycle ∈ Aut ⟺ cyclic 同値）。K3223 の (3,3) 判定（|Aut|=72・9-cycle なし）に DIM-OBS による独立 Aut-free ルートを追加。"
  - type: related
    target: K3259
    note: "K3259/K3260 の full N-cycle 論（C_G(c)=⟨c⟩・単一共役類・EQUAL-CHAR）の適用範囲が LEM-CYCEQ で特徴づけられる: full cycle を含む Aut ⟺ cyclic 同値符号。非 cyclic 同値符号（m,n ≥ 3・gcd > 1 の全掃引ケース）では #full = 0 で |Aut|/N 論は空しか適用されない。"
  - type: related
    target: K3265
    note: "本項目の open_questions（未掃引ケース (3,15)・(5,15)・m,n ≥ 11 の最小例）は K3265（emxen-cycobs-ext）で解決: EDF（trace による Φ_7/Φ_15/Φ_45/Φ_49/Φ_75 の 2 分割）を実装し、dim ≤ 20 の全ケース（本項目の 15 + 新規 21 = 36）を掃引してすべて非 cyclic と確定。本項目の 15 ケースも K3265 検証器で独立再検証（ハードコード因子分解表と derive-from-scratch が一致）。"
  - type: related
    target: K3276
    note: "本項目の主 open「m,n ≥ 3 ∧ gcd > 1 ⟹ 非 cyclic の全称証明」を K3276 THM-GCD-NONCYC が解決: Aut 分類の完成（K3258 THM-ODD-CLASS・K3273 AUT4N-COMPLETE・K3274 BOTHEVEN-AUT・K3255 SQAUT・K3254 E44）と K3253 GRID-CLASS をアセンブリした全称証明。本項目の CYC-OBS/DIM-OBS 36 ケースは独立 Aut-free ルートの計算証拠としての価値が残る。"
  - type: related
    target: K3277
    note: "CYC-OBS（重量枚挙子妨害）と同型の重量分布ルートが thread B の K3234 S8（23 ペア・x^N+1 約数候補列挙）で先行使用されていた（K3277 で対応を記録）。LEM-CYCEQ は K3234 の冒頭の同値定義と同一。"
artifacts:
  - research/experiments/emxen-cycobs-1300z-20261225/README.md
  - research/experiments/emxen-cycobs-1300z-20261225/scripts/emxen_cycobs_verify.py
  - research/experiments/emxen-cycobs-1300z-20261225/outputs/emxen_cycobs_verify.json
  - research/experiments/emxen-cycobs-1300z-20261225/outputs/emxen_cycobs_verify.log
  - research/experiments/emxen-cycobs-ext-1300z-20261225/README.md
  - research/experiments/emxen-cycobs-ext-1300z-20261225/scripts/emxen_cycobs_ext_verify.py
  - research/experiments/emxen-cycobs-ext-1300z-20261225/outputs/emxen_cycobs_ext_verify.json
  - research/experiments/emxen-cycobs-ext-1300z-20261225/outputs/emxen_cycobs_ext_verify.log
open_questions: "[2026-12-25 1825z task 4 更新: 主 open の全称予想は K3276 THM-GCD-NONCYC で全称証明（K3258/K3273/K3274/K3255/K3254 の Aut 分類完成 + K3253 GRID-CLASS のアセンブリ・CYC-OBS の重量枚挙子一般化は分類のためには不要になった）。dim ≥ 21 の未掃引ケースも全て非 cyclic が従い掃引の必要性は消滅。|Aut(E_4×E_6)| の完全同定は K3273 で解決済み（4,423,680 = |G_6|・2026-12-25 1825z task 1）。] 残る趣味課題: CYC-OBS が inconclusive になるケース（候補の重量枚挙子が一致するが非同値）の探索（独立 Aut-free ルートとしての価値は残る）。"
date: 2026-12-25
session: 2026-12-25 1300z fastlane
---

# E_m×E_n 積符号の cyclic 同値判定: 重量枚挙子妨害 CYC-OBS・次元妨害 DIM-OBS（K3254/K3256 open の解決）

（出版時 K3261: 並走セッション（lerch-sign・1315z・0db774b4）が同一
K番号を先に取得していたため K3263 に再掃番。内容は出版時と同一。
K3252→K3254 前例と同じ手順。）

（2026-12-25 同日更新: open_questions の未掃引ケースは K3265
emxen-cycobs-ext で解決。dim ≤ 20 の全 36 ケースが非 cyclic と確定
し、本項目の 15 ケースは同キットで独立再検証済み。）

## 主張（proved・全称論法 + 有限完全適用）

1. **LEM-CYCEQ（全称・初等）**: 長さ N の符号 C について
   **Aut(C) が full N-cycle を含む ⟺ C がある点置換で cyclic 符号と
   同値**。（⟸: cyclic 符号 D の generator shift σ を π で搬送すると
   πσπ⁻¹ ∈ Aut(C) は full N-cycle。⟹: σ ∈ Aut(C) が full cycle なら
   σ-軌道順の座標で C は ⟨σ⟩-不変 = cyclic。）
   K3223 の判定原理の同値形。**full cycle を含む Aut ⟺ cyclic 同値符号**
   として K3259/K3260 の類構造論の適用範囲を特徴づける
   （非 cyclic 同値符号では #full = 0）。
2. **CYC-OBS（全称手法）**: C ≅ cyclic ⟹ W_C = W_D（重量枚挙子は
   点置換不変）。長さ N・dim k の cyclic 符号は生成多項式
   g | x^N+1・deg g = N−k と 1 対 1（F₂[x]/(x^N+1) のイデアルは約数 g
   で一意決定・異なる g は異なる符号）。よって**約数 g を全部列挙して
   重量枚挙子が全不一致なら C は非 cyclic**（Aut の情報を一切使わない。
   K3254 の「N=24 で完了法が重い」問題を回避）。
3. **DIM-OBS（全称手法）**: deg g = N−k なる約数が存在しなければ
   候補なし ⟹ ただちに非 cyclic。
4. **掃引結果（computed・有限完全）**: m,n ≥ 3・gcd > 1 の 15 ケースが
   すべて非 cyclic:
   - DIM-OBS: **(3,3)**（N=9・dim 4・約数次数は {0,1,2,3,6,7,8,9} のみ
     で 5 は不可能）・**(3,9)**（N=27・dim 10・17 は不可能）・
     **(5,10)**（N=50・dim 13・37 は不可能）・**(9,9)**（N=81・dim 16・
     65 は不可能）。
   - CYC-OBS: **(4,4)**（候補 1）・**(3,6)**（1）・**(4,6)**（4）・
     **(4,8)**（1）・**(6,6)**（4）・**(3,12)**（3）・**(6,8)**（6）・
     **(4,12)**（7）・**(4,10)**（2）・**(6,9)**（1）・**(8,8)**（1）。
     いずれも全候補と W_C 不一致。
   - (4,4)・(3,6) は K3223/K3254 の Aut 列挙による既知判定の
     独立 Aut-free 再証明。**(4,6) は K3256 の resume open の解決**
     （G-NO24 を full Aut に強化）。
5. **正の witness（構的・computed）**: cyclic 既知ケースでパイプラインを
   検証: (2,4) wreath 8-cycle（relabel 符号 = ⟨(x+1)^5⟩ と集合一致）・
   (3,4) CRT 12-cycle（候補 2 中ちょうど 1 個が W 一致・relabel 集合が
   一致候補と集合一致）・(5,4) CRT 20-cycle（候補 1 が W 一致）。
   いずれも σ ∈ Aut を直接確認（σ(C) = C）し、LEM-CYCEQ の ⟸ 方向の
   構成を機械で実演。

## 検証（computed・有限完全・決定的）

単一ファイル検証器（stdlib のみ・決定的・約 0.25 秒・別 cwd 再実行で
log byte-identical・JSON は meta.elapsed_sec 以外 byte-identical）が
**3 checks ALL PASS**:

- **fac_verify**: 16 個の N（8,9,12,16,18,20,24,27,32,36,40,48,50,54,
  64,81）の x^N+1 因子分解を機械検証（各因子の既約性: x^(2^d) ≡ x
  mod f・gcd(f, x^(2^(d/p)) − x) = 1・全因子（重複度込み）の積 =
  x^N+1）。候補列挙の完備性の根拠。
- **cycobs_sweep**: 18 ケース。各ケースで (a) W_C の語列挙と閉形式
  wt = m|v| + n|u| − 2|u||v| の二重計算一致・(b) 期待候補数一致・
  (c) 各候補がちょうど 2^k 語を生成・(d) 候補間で語集合相異・
  (e) 正はちょうど 1 個の W 一致・負（dim）は候補 0・負（enum）は
  全候補 W 不一致・(f) 回帰アンカー（(3,3) {0:1,4:9,6:6}・
  (4,4) {0:1,8:30,16:1}・(3,6) 最小語 18・(4,6) {0:1,8:15,12:96,
  16:15,24:1} 最小語 15）が K3221/K3254/K3256 記録値と一致。
- **pos_witnesses**: (2,4)/(3,4)/(5,4) の σ が full cycle・
  σ(C) = C・relabel 語集合が shift 不変かつ一致候補の cyclic 符号の
  語集合と集合一致。

## 分類の現状（更新後）

- **gcd = 1**: cyclic（任意パリティ・K3222/K3225・CRT 対角シフト）。
- **min(m,n) = 2**: 全 n で cyclic（K3225・wreath）。
- **m,n ≥ 3・gcd > 1**: 判定済み 15 ケースすべて**非 cyclic**
  （本項目・Aut-free）。**K3265 で dim ≤ 20 の全ケース（36）に拡張
  完了・すべて非 cyclic**。全称予想は **K3276 THM-GCD-NONCYC で
  全称証明済み**（2026-12-25 1825z task 4・アセンブリ証明）。

## エピステミック状態

LEM-CYCEQ・CYC-OBS・DIM-OBS は全称（初等・紙）。15 ケースへの適用は
有限完全（因子分解機械検証 + 候補総当たり + 重量枚挙子直接比較）で、
各「非 cyclic」判定は証明済み。正の witness は構成的。
K3265 により計算証拠は dim ≤ 20 の全 36 ケースに拡大（うち 15 は
独立再検証）。全称予想は K3276 THM-GCD-NONCYC で全称証明済み
（2026-12-25 1825z task 4）。
|Aut(E_4×E_6)| 同定は K3273 で解決済み（4,423,680・task 1）。
11×11 空盤の勝敗 UNKNOWN は不変・verdicts は不消費。
