---
id: K3254-emxen-gcd-cyclic
kind: theorem-package
status: proved
topics: oddq, code, cyclic-code, product-code, grid, reed-muller, automorphism-group, complete-enumeration, element-order, line-graph, gcd, classification, boundary
aliases: [E4xE4 is RM(1,4), E4 equals RM(1,2) n=4 singularity, Aut E4xE4 is AGL(4,2), no order-16 element in AGL(4,2), E4xE4 not cyclic, E3xE6 min words 18 column pairs plus rows, Aut E3xE6 is S3xS6, no 18-cycle in S3xS6, E3xE6 not cyclic, gcd>1 product cyclic classification update, variable-separated affine functions fill RM(1,4), n=4 even-weight equals affine singularity]
relations:
  - type: resolves-open
    target: K3225
    note: "K3225「積の cyclic 分類の現状」の残 open「E_4×E_4・E_3×E_6 等は未解決 (次課題)」を解決。両ケースとも Aut の完全列挙により full N-cycle が存在しないことを確定し非 cyclic と判定。E_4×E_4 はさらに RM(1,4) と word-by-word 同型（relabel (i,j) ∈ Z_4×Z_4 ↦ F₂²×F₂²）で、Aut = AGL(4,2)（位数 322560・列挙全要素アフィン）。E_3×E_6 は最小語 18 個（列ペア 15 + 行 3・交差パターンで区別・ペアグラフ = L(K_6)）から Aut = S_3×S_6（自然 grid 作用・4320・列挙全要素 grid 形）。分類現状: gcd=1 は cyclic（K3225）・gcd>1 は E_2×E_n のみ cyclic、E_3×E_3・E_4×E_4・E_3×E_6 は非 cyclic。"
  - type: related
    target: K3223
    note: "K3223 の E_3×E_3 完全列挙（|Aut|=72・9-cycle なし・非 cyclic）と同じ論法（Aut に full N-cycle なし ⟹ いかなる置換でも cyclic にならない）を E_4×E_4・E_3×E_6 に適用。検証器は K3223 アンカー（72・9-cycle 0）を回帰として含む。"
  - type: related
    target: K3222
    note: "K3222（奇×奇・CRT 対角シフト）の機構を回帰として直接検証（E_2×E_3・E_3×E_5 で対角シフトが 6/15-cycle で符号保存）。gcd=1 側は cyclic のまま。"
  - type: related
    target: K3224
    note: "K3224（同サイズ直和の cyclic 分類）と合わせて積・直和両側の cyclic 現状が確定。E_4×E_4 = RM(1,4) 同定により RM 側の既知不変量（重量枚挙子 {0:1,8:30,16:1}・自己直交性・復号）が積符号に転写可能に。"
  - type: related
    target: K3221
    note: "E_m×E_n 積符号の基本設定（dim = (m−1)+(n−1) − [m偶][n偶]）を踏襲。E_4×E_4 は dim 5・32 語・E_3×E_6 は dim 7・128 語で検証一致。"
  - type: related
    target: K3263
    note: "本項目の open「残りの gcd>1 積ケースの cyclic 判定」を K3263 が Aut-free（CYC-OBS 重量枚挙子妨害・DIM-OBS 次元妨害）で解決: m,n ≥ 3・gcd > 1 の 15 ケースすべて非 cyclic。本項目の懸念「AGL(4,2) 列挙は N=16 が実用上限・E_4×E_6 は N=24 で完了法が重い」を回避する手法。(4,4)・(3,6) は K3263 で独立 Aut-free 再証明済み。"
  - type: related
    target: K3276
    note: "本項目から K3263 に移管した全称予想を K3276 THM-GCD-NONCYC が全称証明。E44-NOCYC（AGL(4,2) に位数 16 なし）はその正方 m=4 の場合としてアセンブリに寄与。"
  - type: related
    target: K3277
    note: "E_4×E_4 = RM(1,4)・Aut = AGL(4,2)・E_3×E_6 の Aut = S_3×S_6 は thread B の K3234（grid 記法・0245z 先行）の (4,4) 行・m=3 行と一致（K3277 R5/R8 で照合・数値完全一致）。"
artifacts:
  - research/experiments/emxen-gcd-cyclic-0930z-20261225/README.md
  - research/experiments/emxen-gcd-cyclic-0930z-20261225/scripts/emxen_gcd_cyclic_verify.py
  - research/experiments/emxen-gcd-cyclic-0930z-20261225/outputs/emxen_gcd_cyclic_verify.json
  - research/experiments/emxen-gcd-cyclic-0930z-20261225/outputs/emxen_gcd_cyclic_verify.log
  - research/experiments/emxen-cycobs-1300z-20261225/README.md
  - research/experiments/emxen-cycobs-1300z-20261225/scripts/emxen_cycobs_verify.py
  - research/experiments/emxen-cycobs-1300z-20261225/outputs/emxen_cycobs_verify.json
  - research/experiments/emxen-cycobs-1300z-20261225/outputs/emxen_cycobs_verify.log
open_questions: "[2026-12-25 1300z 更新: 残り gcd>1 積ケース（E_4×E_6・E_6×E_6・E_3×E_9 等 15 ケース）は K3263 CYC-OBS/DIM-OBS で全部非 cyclic と確定（Aut-free・「N=24 で完了法が重い」問題は回避された）。全称予想「m,n ≥ 3 かつ gcd(m,n) > 1 ⟹ 非 cyclic」は 15 ケースの計算証拠で強く支持されるがK3263 open に移管後、K3276 THM-GCD-NONCYC で全称証明済み（2026-12-25 1825z task 4・Aut 分類完成によるアセンブリ証明）。] E_4 = RM(1,2) の n=4 特異性（偶重量語空間 = アフィン関数空間）の他スロットへの応用探索。E_3×E_6 の最小語交差グラフ = L(K_6) 構造の一般化（E_m×E_n の最小語交差グラフが line graph 型になる条件）。"
date: 2026-12-25
session: 2026-12-25 0930z fastlane (1300z update)
---

# E_4×E_4・E_3×E_6 の cyclic 同値判定: RM(1,4) 同定と完全列挙（K3225残openの解決）

（出版時 K3252: 並走セッション（six-row-q7-sharpening・09:29:46Z）が
同一 K番号を同時取得したため K3254 に再掃番。内容は出版時と同一。）

## 主張（proved・全称 + 有限完全列挙）

K3221〜K3225 設定（E_n = 偶重量語・E_m×E_n = 積符号・N = mn・
cyclic 同値 ⟺ ある点置換で cyclic 符号になる）。判定原理は K3223 と
同一: cyclic なら generator shift が Aut の full N-cycle を与えるので、
**Aut の完全列挙で full N-cycle がなければいかなる置換でも cyclic にならない**。

1. **E44-RM（全称）**: E_4×E_4 ≅ RM(1,4)（word-by-word・relabel
   (i,j) ∈ Z_4×Z_4 ↦ F₂²×F₂²）。機構は2段: (a) **E_4 = RM(1,2)**
   （F₂² 上のアフィン関数の語は重量 0,2,4 の 8 個 = 偶重量4語
   1+6+1 = 8 個・非定数アフィン 6 = C(4,2))。**(n=4 のみの特異現象**:
   n=2^a, a≥3 では C(2^a, 2^{a-1}) ≫ 2^{a+1}−2 で一致しない。
   E_8×E_8 は dim 13 ≠ 7 = dim RM(1,6) で RM 同型にならない)。
   (b) 積語 w(x,y) = f(x)⊕g(y) = ℓ₁(x)+ℓ₂(y)+c は変数分離アフィン関数で、
   4変数の線形関数は常に x 側・y 側に分離できるため
   変数分離アフィン = RM(1,4) 全体（dim 5・32 語・重量分布
   {0:1, 8:30, 16:1} 一致）。
2. **E44-AUT（完全列挙）**: Aut(E_4×E_4) = AGL(4,2)・位数 322560。
   決定集合 prefix [(0,0),(0,1),(1,0),(1,1),(0,2),(2,0)] の
   DFS + 一意完了法で完全列挙（322560 個・全要素アフィン）。
   RM(1,4) の Aut = AGL(4,2) は古典的事実だが前提とせず独立確認。
3. **E44-NOCYC（全称）**: AGL(4,2) = V ⋊ GL(4,2) ≅ V ⋊ A_8 に
   位数 16 の元なし（GL(4,2) の元の位数は 1,2,3,4,5,6,7,15 のみ
   （A_8 の偶置換サイクル型制約・4-cycle は奇置換）で、冪単アフィン
   (v,A) の位数は 2·(A の 2-冪位数) ≤ 8。列挙でも max order 15）。
   ⟹ 16-cycle なし ⟹ **E_4×E_4 は非 cyclic**。
4. **E36-AUT（完全列挙）**: Aut(E_3×E_6) = S_3×S_6（自然 grid 作用）・
   位数 4320。最小語（重量 6）はちょうど 18 個 = 列ペア語 15
   （b = 列ペア和・K_6 の辺対応）+ 行ペア語 3（a = 行ペア和）で、
   交差パターンの signature で2類に分離。列ペア語の交差グラフは
   L(K_6)（次数 8 正則・60 辺）で Aut(L(K_6)) = S_6 をバックトラックで
   完全列挙し、(row, star) が点を一意決定することから
   σ ∈ S_3 × ρ ∈ Aut(L(K_6)) の 4320 個を全列挙（全要素 grid 形）。
5. **E36-NOCYC（全称）**: S_3×S_6 の元の位数 ≤ lcm(3,5) = 15 < 18
   ⟹ 18-cycle なし ⟹ **E_3×E_6 は非 cyclic**。

## 検証（computed・有限完全・決定的）

単一ファイル検証器（stdlibのみ・約13秒・再実行 byte-identical 2回確認・
`meta.elapsed_sec` 以外）が 8 ケース ALL PASS:

- (4,4): n_auts 322560（= |AGL(4,2)|）・n_affine 322560・
  16-cycle 0・rm14_isomorphism true・dim 5・
  重量分布 {0:1, 8:30, 16:1}（RM(1,4) と一致）。
- (3,6): n_auts 4320（= |S_3×S_6|）・n_grid_form 4320・
  18-cycle 0・max_order 15・最小語 18 = 15+3・
  ペアグラフ L(K_6)（次数 8・60 辺）・n_pair_graph_auts 720 = 6!。
- 回帰: (3,3) 72・9-cycle 0（K3223 アンカー MATCH）・
  (2,2) 24・4-cycle 6・(2,4) 384・8-cycle 48・
  (2,6) 46080・12-cycle 3840（K3225 E_2×E_n cyclic アンカー MATCH・
  候補空間 τ∈S_n, ε∈F₂^n の構造化完全列挙）・
  (2,3)/(3,5) CRT 対角シフト 6/15-cycle で符号保存
  （K3222/K3225 機構 MATCH）。

## 積の cyclic 分類の現状（更新後）

- **gcd = 1**: cyclic（任意パリティ・K3225）。
- **gcd > 1**: E_2×E_n は全 n で cyclic（K3225・定数語機構）。
  E_3×E_3（K3223）・E_4×E_4・E_3×E_6（本項目）は非 cyclic。
  **[2026-12-25 1300z 追記]** m,n ≥ 3・gcd > 1 の判定済み 15 ケースは
  すべて非 cyclic（本項目 3 ケース + K3263 の 12 ケース・K3263 は
  Aut-free の CYC-OBS/DIM-OBS による）。全称予想は未証明。

## エピステミック状態

E44-RM・E44-NOCYC・E36-NOCYC は全称証明（構成的 relabel + 位数類別 +
S_3×S_6 構造）。E44-AUT・E36-AUT の「Aut 全体の同定」は有限完全列挙
（exhaustive・決定的）で、群への帰着は全要素の形確認による。
回帰ケースは computed。11×11 空盤の勝敗 UNKNOWN は不変・verdicts 不消費。
