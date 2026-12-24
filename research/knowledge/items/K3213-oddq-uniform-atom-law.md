---
id: K3213
title: "UNIFORM-ATOM LAW (computed・16/16): 影例外の ker B(E_q) は h 列 (pair classes) を m 個の同サイズ原子 (サイズ h/m) に完全分割し (零パターンクラスなし)、縮約コード K_atom ⊂ GF(2)^m (dim = dim ker B = 2k) は 3 型のいずれか: (a) E_{2k+1} 型 (偶重量コード・双対は反復・k=1 全例外 m=3 と 109/149 (m=5)・167 (m=7)・233 (m=9))、(b) (E_3)^k 型 (直和・双対は rep^k・59/107/131/179 (k=2, m=6))、(c) q=89 (k=3, m=15) のみ重量分布 {0:1, 6:25, 8:30, 10:3, 12:5} で古典 [15,6,6] 符号と一致 (E3K の ker ≅ (E_3)^k 原子構造は q=89 では不成立)。実現則 (観察): 3k | h なら (E_3)^k・(2k+1) | h なら E_{2k+1} (q=89 は 9|45 なのに [15,6,6] で「3k|h ⟹ (E_3)^k」の反例)"
kind: proposition
status: computed
topics: oddq, cprime, shadow, kernel, atoms, code, e3k, weight-enumerator, uniform-partition
aliases: [uniform atom law, contracted kernel code, E_{2k+1} family, (E_3)^k family, q89 [15,6,6] code, atom dichotomy]
relations:
  - type: extends
    target: K3163
    note: "E3K (ker ≅ (E_3)^k・原子 3k 個) の原子レベル構造の精密化: (E_3)^k 型は 4 例外 (59,107,131,179) で確認したが、k=1 の 7 例外は E_3 = E_{2k+1} で両型の交わり、q=89 (k=3) は m=15 で (E_3)^3 (m=9) でも E_7 (7∤45) でもなく [15,6,6]。原子数系列 3·(1,2,5) (K3209) は m 系列 3,3,3,6,3,15,6,5,3,6,3,5,7,6,3,9 に置き換えられる"
  - type: depends_on
    target: K3211
    note: "q ≤ 250 センサスの 16 例外の kernel 基底から計算 (atom_structure.py・重量分布の全列挙で型同定)"
  - type: related
    target: K3209
    note: "標的精緻化の実測結果: q=107 は k=6/9 でなく k=2 (m=6, (E_3)^2)・q=179 は k=5 でなく k=2 (m=6)・q=113 は k=1 (m=3)・q=137 は k=1。k=4 は q=233 で初実現 (m=9, E_9) だが 12 ∤ 234 で補題 A の前提が反証 (K3212 (4))"
  - type: related
    target: K3206
    note: "q=89 の原子明示形 {i,23−i,60+i} + {24+j,54+j,59−j} (15 atoms of size 3) の縮約コードが [15,6,6] 型と判明。m=15 = 2^4−1 だが パターン集合は xor 閉でない (部分空間でない) ので [15,4] simplex 型ではなく、重量分布 1+25x⁶+30x⁸+3x¹⁰+5x¹² での同定"
artifacts:
  - path: research/experiments/oddq-light-census-2100z-20261224/scripts/atom_structure.py
    role: verifier
    note: "原子パターン解析 (kernel 基底の列パターンで分類・閉包性・span 次元)"
  - path: research/experiments/oddq-light-census-2100z-20261224/outputs/atom_structure.json
    role: data
    note: "16 例外の原子リスト・K_atom 重量分布 (全 2^dim 語を列挙)・型同定・1_M ∈ ker"
  - path: research/experiments/oddq-light-census-2100z-20261224/notes/notes-2100z.md
    role: log
    note: "型同定の詳細 (C(m,2j) との厳密一致・(E_3)^k 畳み込みとの厳密一致)"
date: 2026-12-24
---

# UNIFORM-ATOM LAW と縮約カーネルコード

## 主張 (computed・16/16)

影例外 q (dim ker B(E_q) = 2k > 0) に対し:

1. **一様分割**: kernel 基底の列パターンは h 列を m 個の同サイズ
   原子 (サイズ h/m) に完全分割する。零パターンの列はない
   (16/16)。パターンは GF(2)^{2k} を張る (span dim = 2k・16/16)。
2. **縮約コード**: 原子を 1 座標に縮約したコード
   K_atom ⊂ GF(2)^m は dim 2k で、次の 3 型のいずれか:

| 型 | 条件 (観察) | 例外 | m |
|---|---|---|---|
| E_{2k+1} (偶重量・双対 = 反復) | (2k+1) \| h | 11,17,41,83,113,137,227 (k=1)・109,149 (k=2)・167 (k=3)・233 (k=4) | 2k+1 |
| (E_3)^k (直和・双対 = rep^k) | 3k \| h | 59,107,131,179 (k=2) | 3k |
| [15,6,6] 型 | – | 89 (k=3) | 15 |

型同定は重量分布の全列挙 (2^{2k} 語) による厳密一致:
- E_m 型: wdist = {2j: C(m,2j)} (例: 233 は {0:1, 2:36, 4:126,
  6:84, 8:9} = C(9,2j))。
- (E_3)^k 型: wdist = E_3 wdist {0:1,2:3} の k 回畳み込み
  (k=2 で {0:1, 2:6, 4:9})。
- q=89: {0:1, 6:25, 8:30, 10:3, 12:5} は古典的な [15,6,6]
  符号の重量分布と一致 (双対は [15,9,4]・min weight 6・
  1 ∈ K^⊥)。E3K の (E_3)^3 (m=9) でも E_7 (7 ∤ 45) でもない。

3. **k=1 は両型の交わり** (E_3 = E_{2k+1} = (E_3)^1)。

## 実現則 (観察・conjectured)

3k | h なら (E_3)^k、そうでなく (2k+1) | h なら E_{2k+1}。
ただし **q=89 は 3k=9 | 45 を満たすのに (E_3)^3 でない** ので
「3k | h ⟹ (E_3)^k」は十分条件でない (最初の反例が q=89 自身)。
q=179 は 3k=6 | 90 と 2k+1=5 | 90 の両方を満たし (E_3)^2 を
実現 (m=6)。族の選択機構は未解明。

## E3K との関係

K3163 の「ker ≅ (E_3)^k」は (E_3)^k 型の 4 例外 (k=2) と k=1
(自明に E_3) では成立するが、q=89 (k=3) では原子分割レベルで
不成立 (m=15 ≠ 9)。抽象符号としての (E_3)^k 主張は長さが
異なるため K_atom では支持されない。dim = 2k・偶数性は 16/16
で生存 (K3211)。

## 次の判別機会

- q=251 (≡11 mod 24・陽性): h=126 = 2·3²·7。k が 3 なら
  3k=9 | 126 で (E_3)^3 か [15,6,6] 型かの判別 (q=89 と同じ
  整除条件)、k=6 なら 18 | 126 で (E_3)^6 (m=18) の初候補。
- E_{2k+1} 型の k=5 (E_11, m=11): 11 | h = (q+1)/2 で
  q ≡ 21 mod 22 の最初の影例外候補。

## エピステミック状態

computed (16 例外の有限確定・重量分布は全列挙)。実現則は
conjectured (有限支持)。[15,6,6] 同定は重量分布一致による
(同型性の厳密証明ではない・符号としての同値は重量分布と
既知の一意性による候補)。全称主張なし。11×11 空盤 UNKNOWN
不変・verdicts 不消費・check.py/build.py 未実施 (repo checkout
なし・慣例開示)。
