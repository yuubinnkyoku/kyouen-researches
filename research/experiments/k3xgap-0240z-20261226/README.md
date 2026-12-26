# k3xgap-0240z-20261226: XGAP 補題と bad-config の純化 (K3322)

K3320 (RED-BAD)・K3321 (K3-KERNEL) の続き。弦方程式の系
**XGAP** を明示化し、bad config B1–B4 の残り形を一斉に純化した。

## XGAP（弦方程式の系・全称）

奇 q0 ≥ 3 のクラス（type d 上弧）の任意の 2 点の x 距離 g について
**q0 | g**。

証明: Q3-C と同じ弦方程式 c = [2g·x₁ − y₁² + y₂² + g²]/(2g)
（分子は整数）に c = w0x/q0 既約を代入すると q0 | 2g、q0 奇より
q0 | g。∎

系（XGAP-SPLIT）: D_x = (x_max − x_p) + (x_q − x_min) ≥ 1 なら
split (a, b) の a ≥ 1 の成分は距離 a ペアを生成するので q0 | a
（b も同様）。よって **0 < D_x < q0 は実現不可能**、
**D_x = q0 なら split は (q0, 0)/(0, q0) のみ**。

## XGAP-BAD（bad config の純化・主結果）

奇数帯 k=3 type d 類の bad config（K3320 の B1–B4 表）に
XGAP-SPLIT を適用すると:

- **B4 (z=−4, D_x ∈ 1..4, D_y=0): 全形不存在（閉包）**。
  D_x = 1, 2, 4 は XGAP で即排斥（3 ∤ D_x・q0=3 では
  a + b = D_x ≢ 0 mod 3 で 3|a ∧ 3|b が不可能）。D_x = 3 は
  K3321 の grind で排斥。q0 ≥ 5 では 0 < D_x ≤ 4 < q0 で全排斥。
- **B3 (z=−2, D_x ∈ 0..3, D_y ∈ 0..1): 残る (0,1), (3,1) のみ**。
  (1,0),(2,0),(1,1),(2,1) は XGAP で排斥（D_x ∈ {1,2}）、
  (3,0) は K3321、(0,0) は K3320 L-CONC。
- **B2 (z=2, D_x ∈ 0..1, D_y ∈ 0..3): 残る (0,1),(0,2),(0,3) のみ**。
  (1,·) は XGAP、(0,0) は L-CONC。
- **B1 (z=4, D_x=0, D_y ∈ 1..4): 残る (0,1),(0,2),(0,3),(0,4) のみ**
  （対称枝 y_p = y_q は K3320 で閉包済み）。

**K3-RED 不等式の残課題は「D_x = 0 端点形（B1/B2/B3 の (0, D_y)）と
B3 (3,1)」に純化**された。B3 (3,1) は距離 3 ペア ⟹ Q3-C ⟹ q0 = 3
⟹ K3321 と同じ M = p²q カーネルに帰着（shape 条件のみ異なる）。

注意: XGAP は D_y に依らず (2,1)/(1,2) split を排斥するので、
K3321 の SPLIT-RED（L-DIST/L-CONS による (1,2)/(2,1) 排斥）の
D_y = 0 仮定を除去する独立の強化にもなっている。

## E-XGAP（数値確認・独立実装）

M ≤ 1e6 の全 q0=3 k=3 クラス（M = p²q・p ≡ 5 mod 12・q ≡ 1 mod 12・
2510 クラス）で:

- 全ペア x 距離が 3 の倍数: **fail 0**（k3xgap.js）。
- 実現 D_x 値の分布: **{0, 3, 6, 9, 12, ...} すべて 3 の倍数**、
  D_x ∈ {1, 2, 4} は出現 0（k3xgap2.js）。
- badCfg 0（min D = 6 は (z, D_x, D_y) = (2, 0, 4) 形が M = 325 で
  緊達・K3320 観測と整合）。

## スクリプト

| ファイル | 役割 |
|---|---|
| `scripts/k3xgap.js` | 全 k=3 クラスの XGAP 確認（全ペア x 距離 mod 3）+ shape 分布 |
| `scripts/k3xgap2.js` | D_x 値分布の抽出（D_x ∈ {1,2,4} ゼロ確認） |
| `scripts/k3endpt.js` | 残り bad 形のサーベイ（B3 (3,1) 出現ゼロ・D_x=0 形の min D_y） |

## 再現

```sh
MMAX=1000000 node scripts/k3xgap.js   # classes 2510, xgapFail 0, badCfg 0
MMAX=1000000 node scripts/k3xgap2.js # Dx values all multiples of 3
MMAX=10000000 node scripts/k3endpt.js # 20434 classes, shape31 zero, dyMinAt0
```

## エピステミック状態

XGAP・XGAP-BAD は全称・初等証明（弦方程式のみ）。E-XGAP は独立実装
による有限数値確認（M ≤ 1e6）で証明の代替ではない。K3-RED 不等式
（D ≥ 6）自体は未証明: 残る D_x = 0 端点形（B1 (0,1..4)・B2 (0,1..3)・
B3 (0,1)）と B3 (3,1)、および偶数帯。11×11 空盤は UNKNOWN 不変・
verdicts 不消費・check.py/build.py 未実施（checkout なし）。
