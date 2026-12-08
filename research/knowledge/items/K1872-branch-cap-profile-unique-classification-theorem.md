---
id: K1872
title: branch cap プロファイル一意分類定理（全称）— branch 予算値 T = 2b+2m−3 (2 ≤ m ≤ b+1) における feasible 行プロファイルはちょうど 1 つ (0, 2m−3, 2b−2m+3, 0)（Sum2-perfect・3点行なし・空行なし・2点行ちょうど 2m−3・1点行ちょうど 2b−2m+3）・m ≥ b+2 では 0 個（branch 値は Sum2 予算で到達不能 → K1755 branch 境界 m ≤ b+1 の独立導出・K1869 帰結 3 の双対）・K1869 と併せて cap 値のプロファイル分類が全 m ≥ 2 で完結・K1849 L1 構成はこの一意プロファイルを slack 0 で実現
kind: proposition
status: proved
topics: [circle-4, 3d-box, capacity, budget-theorem, row-profile, sum2, necessary-conditions, packing, transpose-symmetry]
aliases: [branch cap unique profile theorem, regime 1 profile uniqueness, K1755 branch boundary sum2 derivation, sum2-perfect no-3-rows structure]
relations:
- type: depends_on
  target: K1755
  note: 行対和予算定理の branch 分支 T = 2b+2m−3 (m ≤ b+1)。本定理はこの分支の feasibility 構造を完全に決定し、分岐境界 m = b+1 を Sum2 予算のみから独立に導出
- type: depends_on
  target: K1759
  note: 行サイズ ≤ 3（プロファイル空間の定義に必要）
- type: depends_on
  target: K1848
  note: 全行 Sum2 pairwise disjoint ⊆ [1, 2m−3]（予算 U = 2m−3 の根拠・一意性の中核）
- type: extends
  target: K1869
  note: K1869 は線形 cap (m ≥ b+2) の 2 分類。本定理は branch cap (2 ≤ m ≤ b+1) の 1 分類で、全域 (m ≥ 2) の cap 値プロファイル分類を完結させる。K1869 帰結 3 (線形値が m ≥ 3b+3 で Sum2 到達不能 → 6b 境界) の branch 側の双対
- type: related
  target: K1849
  note: K1849 L1 (regime 1 の明示構成) は対和 [1,2m−3] を隙間なく一意に覆う 2m−3 対ペア + 2b−2m+3 シングルトンで、本定理の一意プロファイル (0, 2m−3, 2b−2m+3, 0) とちょうど一致。一意 feasible プロファイルが構成により slack 0 で実現される → regime 1 の全セルで Sum2 条件のみからは予算−1 を導けない (K1849 T3) 上に、任意の regime-1 cap witness の行構造が L1 型に確定する
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/verify_branch_profile_thm.py
  role: code
  note: 定理の独立機械検証器（定理予測 vs 早期打ち切りなし列挙・b=1..15 × m=2..b+6・cap と cap−1 の両 T 値・m=b+2 接合検査・K1849 L1 整合検査を内蔵）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/verify_branch_profile_thm.json
  role: verifier
  note: 検証結果 (cells_checked=390・mismatches=0・gluing 15/15・k1849_L1_profile_consistency=true・verdict=PASS)
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/profile_closedform_check_r30.json
  role: verifier
  note: 補助検証 (profile_closedform_r30.py)。cap 値 T* = min(3b+m−2, 2b+2m−3, 6b) における 4 領域閉形式 (branch 一意 + K1869 線形 3 域) が b=2..15 × m=2..45 の 616 セルで全一致
- path: research/log/2026-12-08-dimcirc-round30-b7-m15-decided-handover-hunt.md
  role: log
  note: 発見経緯（K1869/K1870 との重複分離 → branch 領域の代数証明 → 機械検証）
scope: >-
  共円4点ゲームの 3D 箱 B(2,b,m) の容量研究における行プロファイル分類
  の全称定理 (K1869 の branch 補完)。安全 T-集合の必要条件 (K1759 行
  サイズ ≤ 3・K1848 全行 Sum2 pairwise disjoint ⊆ [1, 2m−3]・行数 2b・
  総数 T) を満たす行サイズプロファイル (n3,n2,n1,n0) の集合を、
  branch 予算値 T = 2b+2m−3 において完全に決定する。2 ≤ m ≤ b+1 では
  ちょうど 1 プロファイル (Sum2-perfect・3点行なし・空行なし) で
  あり、m ≥ b+2 では空 (branch 値は Sum2 予算で到達不能)。これにより
  K1755 の 3 分支のうち branch 分支の境界位置が Sum2 予算のみから
  独立に導かれ、K1869 (線形↔6b 境界) と併せて cap 値のプロファイル
  分類が全 m ≥ 2 で完結する。
---

## 命題（branch cap プロファイル一意分類定理）

b ≥ 1・m ≥ 2 とし、T = 2b+2m−3（K1755 branch 分支の予算値）・
U = 2m−3・R = 2b とする。次の (i)–(iv) を満たす整数 4 つ組
(n3, n2, n1, n0) の集合を P_b(b, m) とする:

- (i) 3n3 + 2n2 + n1 = T（総点数）
- (ii) 3n3 + n2 ≤ U（Sum2 予算・K1848）
- (iii) n3 + n2 + n1 + n0 = R（行数）
- (iv) n3, n2, n1, n0 ≥ 0（行サイズ ≤ 3 は K1759）

このとき:

1. **2 ≤ m ≤ b+1**: P_b(b,m) はちょうど 1 元
   **(0, 2m−3, 2b−2m+3, 0)**。
   - **3点行なし (n3 = 0)・空行なし (n0 = 0)**。
   - 2点行ちょうど 2m−3 個・1点行ちょうど 2b−2m+3 個。
   - Sum2 使用 = 3n3+n2 = 2m−3 = U **ちょうど** (Sum2-perfect・
     slack 0)。全 2 点行の対和は [1, 2m−3] を隙間なく一意に覆う。
2. **m ≥ b+2**: P_b(b,m) = ∅。すなわち branch 値 2b+2m−3 を満たす
   安全集合は必要条件レベルで存在し得ない。

## 証明

(i)–(iii) より n1 = T−3n3−2n2・n0 = R−n3−n2−n1 = 2n3+n2−(2m−3)。
Sum2 使用を σ = 3n3+n2 と書くとキー恒等式

**n0 = σ − n3 − U**　(U = 2m−3)

が成り立つ。(ii) より σ ≤ U なので n0 ≤ −n3 ≤ 0。(iv) の n0 ≥ 0 と
合わせて **n3 = 0・n0 = 0・σ = U** が強制される（等号条件）。よって
n2 = σ = 2m−3・n1 = T−2n2 = 2b−2m+3。非負性は n1 ≥ 0 ⟺ m ≤ b+1
（整数）のみ。m ≤ b+1 ならこの値が唯一の feasible プロファイル、
m ≥ b+2 なら n1 < 0 で P_b = ∅。∎

（3 行しかない証明である点が K1869（線形側・n3 の 2 値狭窄）と対照的:
branch 値では Sum2 予算が行構造を完全に釘付けにする。）

## 独立機械検証

verify_branch_profile_thm.py が定理予測と早期打ち切りなし列挙を
b = 1..15 × m = 2..b+6 の 195 セル (cap と cap−1 で 390 チェック) で
比較: **mismatches = 0・verdict = PASS**
(verify_branch_profile_thm.json)。あわせて:

- 補助検証: cap 値 T* = min(3b+m−2, 2b+2m−3, 6b) での 4 領域閉形式
  (本定理の branch 域 + K1869 の線形 3 域) が b=2..15 × m=2..45 の
  **616 セルで全一致** (profile_closedform_check_r30.json)。
- **K1849 L1 整合**: L1 構成 (対ペア 2m−3 + シングルトン
  2b−2m+3・slack 0) のプロファイルは本定理の一意プロファイルと
  b=1..15 全セルで一致 (検証器内蔵チェック・true)。

## 帰結

1. **regime-1 cap witness の行構造完全決定（全称）**: m ≤ b+1 の
   予算 witness が存在すれば、その行構造は 2m−3 個の 2 点行
   （対和は [1, 2m−3] の隙間ない一意被覆）と 2b−2m+3 個の 1 点行
   に確定し、3 点行・空行を持たない。例: (2,7,8) cap 27 の witness
   は (0, 13, 1, 0)。(2,8,7) cap 27 は (0, 11, 2, 0)。
2. **K1755 branch 境界の独立導出**: m ≥ b+2 では branch 値が Sum2
   予算で到達不能 (P_b = ∅)。両分支は m = b+1/b+2 で
   2b+2m−3 = 4b−1 < 4b = 3b+m−2 として切り替わる。K1869 帰結 3
   （線形値が m ≥ 3b+3 で到達不能 → 6b 分支への切替）と対称で、
   K1755 の min の両切替位置が Sum2 予算のみから導かれる。
3. **cap 値プロファイル分類の完結（m ≥ 2 全域）**: K1869 と本定理を
   併せると、K1755 cap 値における feasible プロファイルは
   2 ≤ m ≤ b+1: 1 つ (branch)・b+2 ≤ m ≤ 3b: 2 つ (gen + full-cover)・
   m = 3b+1/3b+2: 1 つ (gen)・m ≥ 3b+3: 0、と全域で決定。
4. **探索戦略への含意**: branch セルの cap 探索は full-cover/gen の
   2 プロファイル被覆 (線形領域の戦略) と異なり、**Sum2-perfect な
   対ペアパッキング (L1 型) のみがターゲット**。cold any2 は 3 点行を
   作り得るため一意プロファイルから外れやすく、L1 型 warm start が
   branch セルでは本質的（K1849 L1 がその warm の決定論的生成器）。
5. **m=1 の周辺**: U = 2m−3 < 0 で予算形式が退化するため本定理の
   対象外 (m ≥ 2 にスコープ)。m=1 は平面 2×b に帰着し別扱い。

## エピステミック整理

本定理は必要条件空間の分類であり witness の存在には言及しない。
証明は K1759・K1848（証明済み）を前提とする。機械検証は代数証明の
検査であり、証明の本体は上記の導出。11×11 空盤・19 roots は全時点
UNKNOWN・verdict 不消費。check.py/build.py 未実行 (sandbox に repo
checkout なし・慣例開示)。
