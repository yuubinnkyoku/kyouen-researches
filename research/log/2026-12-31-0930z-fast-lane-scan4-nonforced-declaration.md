# 2026-12-31 0930z fast lane: scan_4@1e10 (K_min=4 非強制 mult の不在拡張・初出探索) 宣言

publish-then-execute 慣行に従い、実行前にスコープを宣言する。

## スコープ

**scan_4@1e10**: 3 行 q=4 固定幅ゲームの span s ≤ 10^10 のうち、
split 素数指数 maxf ≥ 4 を持つもの (mult ≤ 200, D-cap 401) の完全列挙。
engine は出版済み `research/experiments/three-row-q4-absence-ladder-20261231/scripts/ladder_scan.js`
を**不改変**で使用する (`cands 4 10000000000` → `run` → `finish`)。
pbound = (10^20+8)^(1/4) = 100,000 = TRIAL_BOUND ちょうどで、SPLIT_SMALL
(≤ 1e5 の 1 mod 8 素数全て) が候補生成を完全に被覆する。1e11 以上は
TRIAL_BOUND 拡張 (engine 改変) が必要なため本宣言の対象外。

## 対象 (K_min=4 クラス、20 mult)

補題 (本宣言内で検証済み、結果出版時に K item に昇格予定):
**K_min(m) = min(maxprime(2m), maxprime(2m+1)) − 1**
( maxprime = 最大素因子。S=0 側は D=2m の因子分解、S=1 側は D=2m+1 の
  奇因子分解のうち最細 = 素因数分解が max factor を最小化するため。
  K_min ∈ {1,2,4} ∪ {p−1 : p ≥ 7 素数} で 3,5 は不起こる。)
検証: `patternsOf` (K8270 kit, パターン完全列挙) と m ≤ 1000 で完全一致
(0 mismatch)、K8270 の forced 60 mult の K 値とも完全一致、
isAchievableF5(m) ⟺ K_min(m) ≤ 4 も m ≤ 1000 で完全一致。

K_min=4 の mult ≤ 200 は 27 個:
{5, 7, 10, 15, 20, 22, 25, 30, 37, 45, 50, 60, 62, 67, 75, 80, 90, 100,
112, 120, 125, 135, 150, 160, 180, 187, 200}。
うち既発見: 5@6984, 7@73923069, 10@2248083, 15@21123829, 20@3250335,
30@817162480 (census 1e9, K8281)、22@70399707668469 (search11@1e15, K8270)。
残る **open 20 mult**:
{25, 37, 45, 50, 60, 62, 67, 75, 80, 90, 100, 112, 120, 125, 135, 150,
160, 180, 187, 200}
は 10^9 以下に span なし (K8281 census 完全列挙、maxMult=128 により
129..200 も含めて保証; 112 は search6@1e13 で maxf ≥ 6 の span が
175 個 ≤ 1e13 に存在するが正確な初出は未出版)。

主張の形式: scan_4@1e10 完全完了 + K_min(m) = 4 ⟹ ヒットなしなら
mult m は 10^10 以下に span なし (S=0/S=1 両側。S=1 span は s=1 と
Pell member のみ (既証明) で、Pell k ≤ 12 (s ≤ 2.17e9 ≤ 1e10) は
すべて maxf = 2、k=13 は 1.27e10 > 1e10。open 20 mult は pell60
(k ≤ 60, s ≤ 1.21e46) の mult 集合にも含まれない)。ヒットありなら
その最小 s が mult m の正確な初出 (両側)。

## ゲート計画

- engine selftest (search11 dump 205 行, K8270 kit) PASS 必須。
- pell60 再生成 → 出版 pell60_table.json と 60/60 一致。
- engine finish ゲート G1–G4 (G2 は s ≤ 1e10 で vacuous の可能性大、
  G4 は Pell k ≤ 60 の maxf ≥ 4・D ≤ 401 メンバー)。
- 外部ゲート (別スクリプト):
  - G5 (census 交叉): K8281 census_1e9 の 29 個の first-occurrence span
    を本 engine で再因数分解し、maxf ≥ 4 のものがすべて scan_4 hits に
    mult 一致で出現 (独立 engine census_v3.js = root-sieve との交叉)。
  - G2' (正の control): 7@73923069, 14@146335776, 15@21123829,
    28@1953632727, 30@817162480, 40@64888833, 56@9098353151 は
    maxf ≥ 4 なら hits に mult 一致で出現。
  - G3neg (負の control): 出版 hits_10@1e17 (9,480 行) に s ≤ 1e10 の行が
    0 行 (本セッションで firsthand 再確認済み) ⟹ hits のどの行も
    maxf ≤ 9。Pell k ≤ 12 (maxf=2) は hits に不出現。
- 再現性: 完了後の再実行で hits byte-identical。

## 他レーンとの排他性

- 0830z fast lane (commit 816ec577 宣言済み): scan_22@1e30, scan_28@1e36,
  scan_30@1e38, scan_36@1e44, F ≥ 40 pell60 cap 床 = K_min^odd ≥ 22 系。
  本レーン (F=4, K_min=4 非強制) と disjoint。
- 0750z fast lane (K8283): F=6 系 11 mults (35/70/126 + 8 不在)。disjoint。
- 長期レーン (n11 battery 系) は無関係。

## 仮番号

結果は K8284 (仮) として出版予定。統合時に main の番号と衝突すれば
再採番する (AGENTS.md 慣行)。

## 実行コマンド

```
node ladder_scan.js selftest
node ladder_scan.js pell60
node ladder_scan.js cands 4 10000000000
node ladder_scan.js run 4 10000000000 240   # checkpoint 再開可能
node ladder_scan.js finish 4 10000000000
```

候補数見積り ~24.8万 (p=17 leg が主体)。予想ヒット ~5万行。
