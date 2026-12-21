# AG(2,16)/AG(2,32) 奇数サイズ完全 cap と q=16 錐パリティ崩壊の有限反例 (高速レーン 2026-11-29)

宣言: DECLARATION.md (commit d6efd903, HEAD pin eb04d94c, publish-then-execute)。
対象: K1408 が予想として残した「全偶数 q で極大 cap が偶数サイズ」と、
その帰結「全偶数 q の錐で G(S)=|S| mod 2」の AG(2,16)/AG(2,32) での決定的反例。

## 記法

- GF(2^4) = GF(2)[x]/(x^4+x+1) (poly 19)、GF(2^5) = GF(2)[x]/(x^5+x^2+1) (poly 37)。
  要素は整数ラベル (bit i = x^i の係数)。点 id = y*q + x。
- F = {(0,0), (1,0), (0,1)} (id 0, 1, q)。着手 = cap を保つ 1 点追加。s=2 キャップゲーム。
- 終端 = 着手不能 = 完全 (極大) cap。外部点 x が「攻撃済み」= x を通る直線に S の 2 点がある。
  **加可能 ⟺ 未攻撃** (cap の定義より) なので、任意の arc は greedy に完全 cap まで延長できる。

## 結果 (有限確定)

1. **K1408 予想の反例**: AG(2,16) に奇数サイズの完全 cap が存在 (k=9, 11, 13 の witness。
   ids は DECLARATION.md と out/witnesses.json 参照)。AG(2,32) でも k=15, 17, 19。
   → 「全偶数 q で極大 cap 偶数サイズ」は q=16 で偽。偶数パリティは q=4,8 固有の小 q 現象。
2. **較正**: q=4, q=8 の greedy 完結分布は全サイズ偶数で、サイズ集合 {4,6}/{6,8,10} は
   K1408 の板全体極大 cap センサスと正確一致。
3. **錐終端パリティ**: F 開始の greedy 完結は q=8 では 4000 試行全て偶数終端
   ({6:955, 8:568, 10:2477})、q=16 では奇数終端 (k=11) を含む → K1408 錐補題の
   前提「終端全偶数」は q=16 で崩壊。
4. **錐パリティ崩壊 G(S)=|S| mod 2 の q=16 反例 (厳密計算)**: F を含む奇数終端
   T (k=11, xy は out/coneG_q16.json) に対し S = T \ {(14,1)} (k=10, F ⊂ S) の
   着手可能点はちょうど {(14,1)} で、唯一の子 T は終端 (G(T)=0)。
   **G(S) = mex{0} = 1 ≠ 10 mod 2 = 0** (subtree DP states=2, terminals=1)。
   → K1408 のパリティ崩壊は錐内でも q=16 では成り立たない。

## 実装と検証 (3 独立実装 + 1 オプション)

- impl A (scripts/ag2.py): GF 乗法表 + 直線テーブル。greedy 完結・行テーブル検証。
- impl B (scripts/verifyB2.py): exp/log GF (原始性検査つき)、外積による共線判定、
  第一原理の外部点全走査、sechist 閉公式の直線掃引一致。
- impl C (scripts/verifyC.py): 多項式係数タプルの筆算長除法 GF。タプル算術で全検証。
- impl D (scripts/capverC.c, オプション): C 実装 (clmul 剰余)。zig cc 0.13.0
  (tarball pin d45312e61ebcc48032b77bc4cf7fd6915c11fa16e4aad116b66c9468211230ea)。
  実行環境のリセット制約でビルドが完了しない場合は COMPLETION.md に開示。

全ゲートの成否は COMPLETION.md、数値は out/ の各 JSON 参照。
再現: `sh scripts/fresh_run.sh` (~9 秒・決定論的 seed)。

## 注意

- 全結果は AG(2,q) 幾何盤の有限計算。標準 11×11 空盤・19 central-reply roots・
  二石 root {60,27}・第三手 {100,108}・S2・全 closure class は全時点 UNKNOWN・
  verdict 不消費 (本成果は bookkeeping のみ)。
