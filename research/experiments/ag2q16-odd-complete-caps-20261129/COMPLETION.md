# COMPLETION — AG(2,16)/AG(2,32) 奇数サイズ完全 cap と q=16 錐パリティ崩壊の有限反例 (高速レーン 2026-11-29)

宣言: DECLARATION.md (commit `d6efd903`, HEAD pin `eb04d94c`, publish-then-execute)。
kit: commit `fb7615c6` (16 file)。fetch-back: sha `fb7615c6` 指定で 16/16 byte 一致。

## 結果 (宣言と完全一致)

1. **K1408 予想「全偶数 q で極大 cap が偶数サイズ」の反例 (板全体・有限確定)**:
   - AG(2,16): 奇数サイズ完全 cap k=9, 11, 13 (witness ids は DECLARATION.md / out/witnesses.json)。
   - AG(2,32): k=15, 17, 19。
   全 witness が impl A (行テーブル) で cap かつ complete、impl B (log/exp GF・第一原理外部点全走査)
   で collinear_triples=0・unattacked_external=0、impl C (多項式タプル長除算 GF) で同様に 0/0。
   q=4/8 の較正分布は全サイズ偶数で K1408 の極大サイズ集合 {4,6}/{6,8,10} と正確一致。
2. **錐 (F 開始) の終端パリティ**: q=8 は 4000 試行全て偶数終端 {6:955, 8:568, 10:2477}。
   q=16 は奇数終端 k=11 (ids [0,1,16,52,54,82,93,119,123,163,209])、q=32 も k=17。
   → K1408 全称補題の前提「終端全偶数」は q=16 で崩壊。
3. **錐パリティ崩壊 G(S)=|S| mod 2 の q=16 有限反例 (厳密計算)**:
   T = [0, 1, 16, 30, 45, 52, 57, 148, 167, 174, 221] (k=11, 奇数終端, F ⊂ T)、
   S = T \ {(14,1)} = [0, 1, 16, 45, 52, 57, 148, 167, 174, 221] (k=10, F ⊂ S, 錐内位置)。
   S の着手可能点はちょうど {(14,1)}、唯一の子 T は終端 → G(S)=mex{G(T)}=mex{0}=1 ≠ 10 mod 2 = 0。
   subtree DP: states=2, terminals=1 (out/coneG_q16.json)。
   impl C の独立検証: T complete (triples=0, unattacked=0)、S の addable 集合 = {(14,1)} (追加点と一致)。

## ゲート成否

- G1 PASS: 全 6 witness impl A cap+complete (lines_over2=0, unattacked=0)。
- G2 PASS: impl B 全 witness 0/0 + sechist 閉公式 hist[1]=k(q+1)−2C(k,2), hist[2]=C(k,2) 一致。
- G3 PASS: impl C 全 witness 0/0、S addable={[(14,1)]}、T complete。
- G4 PASS: coneG DP states=2/terminals=1/G(S)=1/k=10/collapse_holds=false。
- G5 **未実行 (開示)**: 第 4 実装 capverC.c (C, zig cc 0.13.0) のビルドが本実行環境で
  反復的にハング (3 回試行、うち 1 回は別環境で正常ビルド実績あり)。
  宣言 G5 はオプションと事前登録済み。kit 同梱 (scripts/capverC.c, scripts/capver_driver.py)。
  実行時は `./zig/zig cc -O2 -o capverC capverC.c && python3 capver_driver.py`
  (zig 0.13.0 tarball pin d45312e61ebcc48032b77bc4cf7fd6915c11fa16e4aad116b66c9468211230ea)。

## fresh 一致

宣言後 fresh 再実行 (out/fresh_run.log) の 5 JSON が宣言事前登録 sha256 と完全一致:
witnesses.json `3c2b48c6…`、verifyB_results.json `a1fc0aa0…`、cone_terminals.json `807d98a3…`、
coneG_q16.json `9132c131…`、verifyC_results.json `e5bcc5ee…`。
fresh_run.log の timing 行は bookkeeping として除去 (分布行は事前登録どおり)。

## 開示

- 宣言前に同一 pipeline を 3 回実行 (2 回は実行環境リセットで作業 tree 消滅。値は全回完全一致)。
- 本実行環境で 3 度の sandbox リセットが発生 (bash timeout・zig cc ハング)。
  成果は全て publish 済み (宣言 d6efd903 → kit fb7615c6) なので失われていない。
- 「完全 cap」= これ以上点を追加できない極大 cap (AG 内)。PG(2,q) への言及なし。
  K1408 が「予想」と記録した全称命題の有限反例であり、K1408 自体の q=4,8 有限結果は不変。

## 11×11

標準 11×11 空盤・19 central-reply roots・二石 root {60,27}・第三手 {100,108}・S2・
全 closure class は全時点 UNKNOWN・verdict 不消費 (本成果は bookkeeping のみ)。

## 次課題 (高速レーン候補)

1. AG(2,16) 完全 cap の最小サイズ (現時点の観測最小 9・奇数 witness 最小 9) の確定。
2. 錐パリティ崩壊の伝播構造: 奇数終端を部分木に含む位置での G と |S| mod 2 の乖離の
   記述 (S のような「唯一子が奇数終端」位置は必ず乖離。より上位での挙動は要 DP)。
3. PG(2,q) 完全 arc との対応: 外部直線を持つ PG 完全 arc ⟺ 同サイズ AG 完全 cap
   (射影変換) の形式的整理と、k-arc の外部直線数 q²+q+1−C(k,2)−k(q+2−k) の二重計数証明の項目化。
4. q=16 錐全体の DP (caps ⊇ F の列挙) は状態数が膨大で本 lane 手法では未着手。
