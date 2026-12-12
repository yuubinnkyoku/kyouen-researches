---
id: K2194
title: "2D 強制分割軌跡の全称特性化: minΣC(T,a,b) = 2b−3 ⟺ T ∈ {a+2b−3 (1≤2b−3≤a)} ∪ {(3a+2b−3)/2 (a奇数・a<2b−3≤3a)}（紙証明）+ 両オリエンテーション センサス: 未確定面で pinnable は 0 面（K2188 未解決②の否定的決着）+ (7,10)@19・(7,11)@20 ルートの定量（35,380/28,478 分割実例）+ K2166 は軌跡の T=3a スライス"
kind: theorem
status: proved
topics: [circle-4, collinear-4, 2d-grid, capacity, pair-sum, pigeonhole, forced-partition, locus, paper-proof, stabilization-length]
aliases: [forced partition locus, minSigmaC closed form, branch A branch B, K2166 unification, census both orientations, 7x10 route 19, 7x11 route 20]
relations:
- type: extends
  target: K2188
  note: "K2188 未解決②（強制分割条件を満たす他の未確定面の探索）を否定的に決着: Published 表の全未確定面（両オリエンテーション）で T=lo+1 が軌跡に入る面は 0。K2188 の a=3 行 4面は軌跡の T<3a スライスの既知实例。"
- type: related
  target: K2199
  note: "未解決①（機械キル探索）を K2199 locus kill engine が解決・一般化: (7,10)@19・(7,11)@20 は完全強制分割列挙で UNSAT（cap(7,10) ≤ 18・cap(7,11) ≤ 19）、(8,9)/(9,9)/(9,10) へ拡大。count モード計数は本項の分割計数 6/24/24/0 と完全一致。"
- type: related
  target: K2159
  note: "三分法の整理: minΣC(T) > 2b−3 は K2159 上界（⌊(3a+2b−3)/2⌋ 等）の正体、= は本項・K2188 の強制分割、< はスラック。K2159 の tight 15 面のうち (2,6)/(3,7)（=(6,2)/(3,7) 転置向き）は強制分割でもある。"
- type: related
  target: K2166
  note: "K2166 パリティ族の前提 3a = 2b−3 は軌跡の T=3a スライスと正確に一致（a≤20・b≤40 で機械確認）。K2166 の b≡0 mod 6 は分割不存在（偶奇性）側の条件。"
- type: related
  target: K2177
  note: "センサスの確定面表は K2177 の行 a=1..6 完結表・K2180/K2163 の a=7 行・K2160 の対角線下限に基づく。"
artifacts:
- path: research/experiments/2d-forced-partition-census-1250z-20261212/README.md
  role: proof
  note: 軌跡特性化の紙証明・三分法・センサス表・機械検証の全体記録
- path: research/experiments/2d-forced-partition-census-1250z-20261212/scripts/census_forced.js
  role: code
  note: 閉形式検証（1,080ケ・0不一致）・軌跡検証（168対・0不一致）・両向きセンサス・分割計数DP（K2188 出版値と4面一致）
- path: research/experiments/2d-forced-partition-census-1250z-20261212/output/census_forced.json
  role: data
  note: 全出力（確定強制面・未確定面 route・a7row 軌跡・分割実例数）
scope: >-
  曲線4点ゲーム（q=4）2D格子 a×b 盤。強制分割条件
  minΣC(T,a,b) = 2b−3 を満たす (a,b,T) 全体の閉形式特性化（全称・紙）と、
  Published 容量表に対するセンサス（有限計算・両オリエンテーション）。
---

## 主定理（軌跡特性化・紙証明）

b ≥ 2・S = 2b−3（常に奇数）に対し、強制分割条件

```
minΣC(T,a,b) = S      （プロファイル最小 ΣC がペア和予算 S とちょうど一致）
```

は

```
T ∈ locus(a,b) = { a+S : 1 ≤ S ≤ a }                    （分岐A・T−a = S）
               ∪ { (3a+S)/2 : a 奇数 ∧ a < S ≤ 3a }      （分岐B・2T−3a = S）
```

と同値（b=1 は S<0 で空。b=2 は c=min(3,b)=2 で分岐B領域が存在せず
閉形式から自動的に除外）。証明は minΣC の区分閉形式（K2159 と同一）の
区間ごとの場合分け。機械照合: 閉形式 vs 全列挙 1,080 ケ 0 不一致・
軌跡閉形式 vs 全列挙 168 対 0 不一致。

## 三分法と既存定理の統一

| minΣC(T) vs S | 意味 | 対応 |
|---|---|---|
| > | プロファイルは存在してもペア和鳩の巣矛盾 → UNSAT | K2159 上界の正体 |
| = | 全有効配置のペア和族が [1,S] の分割（強制分割） | K2188 + 本項 |
| < | スラック（情報なし） | K2188 の (4,4)@8 解析 |

**K2166 統一**: 軌跡の T=3a スライスは 3a = 2b−3、すなわち K2166
パリティ族の前提と一致（b ≡ 0 mod 6 は分割の偶奇性による不存在条件で
軌跡の外側）。K2188（T<3a）と K2166（T=3a）は同一軌跡の別スライス。

## センサス結果（両オリエンテーション・有限計算）

- **確定強制面 6面**: (3,3)@6・(3,4)@7・(3,5)@8・(3,6)@9（K2188 の4面・
  標準向き）+ **(6,2)@7・(3,7)@10（転置向き・新規の構造観察）**。
  後者の2面の cap（6, 9）は K2159 tight 15 面 / ストリップ定理で既に紙。
- **未確定面で pinnable は 0 面**（K2188 未解決②の否定的決着）。
- **route**: (7,10)@19 → 紙上界 cap(7,10) ≤ 18（和レベル 8,380・
  実現レベル 35,380 分割実例・プロファイル一意 (3,3,3,3,3,2,2)）、
  (7,11)@20 → cap(7,11) ≤ 19（13,902 / 28,478 実例）。
  いずれも並走機械 run（(7,10)@17・(7,11)@18）に支配される。
  (7,12)@21 は K2166（DP 再確認: 実例 0）。b=13..15 は軌跡空。
- 分割計数の K2188 交叉: (3,3) 1×6=6配置・(3,4) 4×6=24配置・
  (3,5) 3和/4実現×6=24配置・(3,6) 0——すべて出版値と一致。

## エピステミック状態

- 軌跡特性化: 全称・紙証明。機械照合は補助。
- センサス: 有限計算（Published 表の範囲）。決定的（2回実行 byte-identical）。
- 分割実例数は route 実行可能性の定量値であって UNSAT 証明ではない。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費。check.py/build.py
  未実行（repo checkout なし・慣例開示）・パソコン到達不可
  （scheduled task 実行）。

## 未解決（次回候補）

1. (7,10)@19・(7,11)@20 の機械キル探索 — **K2199 で解決**（完全強制分割
   列挙エンジン kill_forced で両面 UNSAT: cap(7,10) ≤ 18・cap(7,11) ≤ 19。
   (8,9) ≤ 19・(9,9) ≤ 20・(9,10) ≤ 21 へ一般化。残り route face は
   K2199 の sym キューで継続中）。
2. 分岐A（T = a+2b−3・2b−3 ≤ a・背の低い広盤）の強制面の系統探索 —
   1250z の追加分析で独立レーンの価値が薄いと判断: cap の回転対称性
   cap(a,b)=cap(b,a) により b ≤ 6 の分岐A面は既知行（K2177 行 a≤6）に
   帰着し、b ≥ 7 では T = a+2b−3 が汎用上界 hi = 3·min(a,b)−1
   （B ≥ 14 では 3·min）を常に超えるため route/kill としての価値がない。
