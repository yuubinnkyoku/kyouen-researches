---
id: K2286
title: "s0放物線モーメント曲線 V族（窓拡張族）: H(1;・)/L/M/K/L′/R の6族統一・m=100 cap 20m 残余4値の閉包 (18m−4, 20m−12, 20m−8, 20m−4)・μ₄₉以降の block-sporadic モデル（K2284普遍性のsharp境界）"
kind: proposition
status: computed
date: 2026-12-13
topics: [s0-parabola-moment-curve, mu-spectrum, value-model, family-unification]
aliases: [V-family, window-extension-family, block-sporadic-model]
relations:
  - type: extends
    target: K2285
    note: "L′/R を含む上位統一族 V を特定。cap 20m 被覆の m=100 残余4値を閉包"
  - type: depends_on
    target: K2283
    note: "J/K/L/M/N の族定義・merged μ-index 表・census手順を土台に使用。L/M/K が V に状態identityで包含されることを確認"
  - type: depends_on
    target: K2284
    note: "μ₂..μ₄₈ 普遍性 (m≥50) の sharp 境界を μ₄₉ で確認"
  - type: related
    target: K2282
    note: "包含族の到達可能性は census BFS と同一の単位交換規則で検証"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-v-family-2050z-20261213
    role: experiment-kit
    note: "V族検証器 v_family_check.py (V1..V6 ALL PASS x2 byte-identical) + 探索プローブ8本 + ログ3本・MANIFEST-sha256"
  - path: research/experiments/parabola-ddim-moment-curve-s0-v-family-2050z-20261213/scripts/v_family_check.py
    role: verifier
    note: "V1 公式/和保存 333状態 / V2 包含identity 632x8 / V3 到達可能性 72状態 / V4 被覆 / V5 block-sporadic 11m / V6 witness identity"
---

# V族（窓拡張族）: 6族統一と cap 20m 被覆閉包・μ₄₉以降の構造

## 1. 対象と経緯

K2285 で L′/R 族を出版後、K2283 §6 残課題「cap 20m 被覆完全性」を再検査した。
m ∈ {33,50,58,64} は L′/R 込みで完全被覆だったが、**m=100 にのみ4つの
未説明値 [1796, 1988, 1992, 1996]** が残存（JK/LMN/L′R を pmax=60、
model を pmax=100 に拡張しても未説明）。witness 解析から V族を特定した。

## 2. V族の代数（proved・全称・A-自由）

d=2m、W = candidate(2m, m) = [A, B] \ {H}（A = −2m, H = −m, B = 2m、
A相対で A=0, H=m, B=4m）。**V(i,j;b,c)**（i,j ≥ 1）:

- 状態: X = [0, 4m] \ {a, m−b, 4m−c} ∪ {−i, 4m+j}、**a = b + c + j − i**
- 増分: **inc = (8j + 2b + 8c)·m + (i² + j² − a² − b² − c²)**
- 有效性: 3穴相異なり窓内（0 ≤ a ≤ 4m 等）。和保存は a の制約から自動。
- 機械検証 V1: box (i,j ∈ [1,4], b ∈ [−2,8], c ∈ [0,8])・m ∈ {13,25,33,50,58,64,100,125}
  の333有効状態で inc 公式・和保存・|X| = 2d 違反0。
  さらに v_reach_check で m ∈ {33,50,58,64,100} の182状態も違反0。

## 3. 6族統一（proved・状態identity）

既知族の remove/add 集合と V の穴/拡張が**要素レベルで完全一致**する:

| 既知族 | V表現 | 備考 |
|---|---|---|
| L(p) | V(p,p;1,0) | GA = L(1) = V(1,1;1,0) |
| M(p) | V(p,1;1,p−2) | GC = M(2) = V(2,1;1,0) |
| K(p,c) | V(p,p+c;−c,0) | |
| L′(p) | V(p,1;1,p−1) | K2285 |
| R(p) | V(p,p;−2,2) | K2285 |
| H(1;x1) | V(1,1;x1,0) | 値identity（状態identityは H(1;1)=L(1) のみ確認済み） |

V2: l_val/m_val/k_val/h_val・K2285 L′/R 公式との一致を m 8値 × 632組で確認、違反0。
**J_c(p,q)/N(p,q) は4穴+3拡張の構造で V外**（Vの一般化は次課題）。
V族は「窓両端拡張+3穴」を共有する第2〜4層の共通上位構造であり、
深層分類の実体的な整理を与える。

## 4. 新4値と m=100 残余の閉包（computed）

- **V(1,1;1,1) = 18m−4**、**V(1,1;2,1) = 20m−12**、
  **V(1,2;2,0) = 20m−8**、**V(2,1;2,1) = 20m−4**。
- m=100 の census witness が4値とも V状態と完全一致（V6）。
- 到達可能性: box内72状態（m ∈ {58,100}）+ 182状態（m ∈ {33..100}）が
  すべて BFS 到達可能（V3・v_reach_check R2、未到達0）。
- m ≤ 64 では4値は pool/G/H 等と偶然一致して吸収され、m=100 で初めて
  偶然が切れる（K2285 の m=58 残余と同一の coincidence-gap 機構）。

## 5. cap 20m 被覆完全性（computed・10サンプル）

stack = pool ∪ 模型 ∪ G/G2/H ∪ J/K ∪ L/M/N ∪ L′/R ∪ V で
**m ∈ {33, 40, 45, 50, 58, 64, 70, 85, 100, 125} すべて unexplained = []**。
第5層（V）までで cap 20m の値分類が閉じる（全称は予想）。
V値側の構成欠損もなし（v_family_probe: 全 V値が census 内、5サンプル）。

## 6. μ₄₉以降の block-sporadic モデル（computed）

K2283 規約（μ_k = vals[k−2]）で:

- **μ₄₉ が最初の非普遍index**（K2284 の μ₂..μ₄₈ 普遍性は sharp）。
  m=50 では sporadic pool 値 688 = 2·8·43、m ≥ 58 では 14m−8。
- **block B = [14m−8, 14m−4, 14m, 14m+4, 14m+8]
  = [H(2;2), J_1(2,1), H(3;1), K(1,1), H(4;0)]**（step 4 の5値）が
  すべての検査 m ≥ 50 で連続して存在。
- **pool sporadic s(m) = 2·8·(m−7) = 16m−112**（K2283 §5 の 688 の一般形）が
  m ≥ 50 で常に census に存在し、block に対して歩行する:
  - m=50: B 手前に挿入（位置47）
  - 奇数 m ∈ [51,59]: 位置 47+(m−49)/2 に挿入（m=51→47, 53→48, 55→49, 57→50, 59→51）
  - 偶数 m ∈ [52,60]: B 要素と値が一致して合流（m=52→B[0], 54→B[1], 56→B[2], 58→B[3], 60→B[4]）
  - m ≥ 61: B の右に退出（位置52）
- したがって **μ₄₉..μ₅₃ = B は偶数 m ≥ 52 と m ≥ 61 で成り立つ**
  （m ∈ {50..59 全, 61, 64, 70, 85, 100, 125} で検証。V5 は
  vals[47:52] == sorted(set(B∪{s}))[:5] を11サンプルで機械検証）。
- μ₅₄以降は 2·8·k 系 pool 値と affine 値の交錯層（mu_index_table 参照）。

## 7. cap 16m 非干渉の維持

16m 以下の V値（V(1,1;b,0) = H(1;b) 等）は検査10サンプルすべてで
既知層（H/pool/F）と一致し、K2285 §6 の cap 16m 非干渉主張に影響しない
（computed）。

## 8. 限界と今後

- V状態の到達可能性の全称証明（box外のパラメータ、大きな b/c/i/j）。
  構成チェーン（K2285 V3 相当）は今回作成していない。
- J/N の4穴一般化族（「W族」）の特定と統一の完成。
- s(m) = 16(m−7) の pool（type A/BC）所属の記号証明と、μ₅₄以降の
  交錯層の特徴づけ。
- H(p;x1)（p ≥ 2）の状態identity（値identityは V2 で確認済み）。
- V族込みでの cap 20m 到達可能状態集合の閉形式（Theorem Q 拡張）。
- 11×11 空盤は UNKNOWN のまま。check.py/build.py は実行していない
  （repo checkout なし・fast-lane慣例。generated 領域には触れていない）。
