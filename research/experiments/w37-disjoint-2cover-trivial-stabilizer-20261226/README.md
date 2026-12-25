# w37-disjoint-2cover-trivial-stabilizer-20261226

`Y0` と素な直線側 2-cover の対称性・不変量に関する新しい有限計算。

- **K3293**: `Y0` と素な 100 直線 2-cover が存在すれば、その
  `Aut(W(3,7)) = PGSp(4,7)`（位数 276,595,200）内の安定化群は自明。
- **K3294**: 順序 4 の擬対合（射影位数 2、`g^2=-I`、相似倍率 +1）に不変な
  直線側 2-cover は実在する。240 秒の打ち切りまでに相異なる **1,428 個**を
  全件検証し、`Y0` との重なりは最小 **9**（0 なし）。外側対合不変の 2-cover は
  全数探索で **0 個**。

## 1. 記号と入力

`W(3,7)` は 400 点・400 等方直線。`Y0` は K2903 の 100 直線 2-cover
（`research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json`）。
直線側 2-cover は 100 直線からなり、各点がちょうど 2 直線に載る。`Aut(W(3,7))` は
`PGSp(4,7)`（位数 `276,595,200 = |Sp(4,7)|`）。`PSp(4,7)` は指数 2 の部分群。

## 2. 安定化群が自明になる理由（K3293）

対立仮説: `Y0` と素な 2-cover `Z` が自明でない安定化群 `Stab(Z) <= Aut(W)` を持つ。

1. 有限群 `Stab(Z)` は素数位数 `p ∈ {2,3,5,7}` の元 `g` を持つ（Cauchy、群位数の
   素因数は 2,3,5,7 のみ）。`Z` は `g`-不変。
2. **素数位数元の全クラス**:
   - `p=2`: K1770 の 4 類（内部対合 A、擬対合 B `g^2=-I`, c=+1、外部対合 C
     `g^2=I`, c=-1、第4類 D `g^2=-I`, c=-1）。内部は非中心対合の代表2個、
     他は K1770 の代表を使用。
   - `p=3`: K1734/K1735 の 2 類。
   - `p=5`: 1 類。
   - `p=7`: K1734/K1735 の 6 類。
   計 14 代表元（内部対合を2代表にしたので4類+重複1）。
3. 各代表 `g` に対し、直線上の `<g>`-軌道を変数 `x_O ∈ {0,1}` とする。
   `g`-不変な 2-cover は
   ```
     Σ_{O∋L} |O∩L| x_O = 2   （各点 L、または点軌道代表で一つの式）
     Σ_O |O| x_O = 100
   ```
   を満たす。`Z ∩ Y0 = ∅` なら、`Y0` の直線を含む軌道は選択できないので
   **その変数はすべて 0 に強制**される。残った縮約 0/1 系を解く。
4. 結果は 14/14 で解なし。内訳:
   - p=2 の A(2代表), B, C, D と p=3 の2類: `scipy.optimize.milp`（HiGHS）が
     **INFEASIBLE** を返す。係数は 0/1 の小整数、変数は自由138,138,123,118,137,61,63個。
   - p=5 の1類と p=7 の6類: 強制0だけで、ある点の式の右辺2に対し自由変数の
     最大寄与が0または1（あるいはサイズ式 100 に対し自由容量6,50,67,35）となり、
     **根での容量矛盾**。MILP不要の明示的排除。
   - 参考として既存の C 全数器 `quotient_search（w37-quotient-exact-20261206）` でも
     同じ14セルを全数探索し、すべて `status exhausted, solutions 0, capped0`。
     内訳は `output/c_quotient_enumeration.json`。
   独立 Python 実装 `trivial_stabilizer_audit.py`（既存 `quotient.py` の幾何・軌道
   構築のみ再利用し、求解は C を使わず NumPy/SciPy）の結果が
   `output/independent_audit.json` と `output/independent_audit.log`。
5. よって `Stab(Z)` に素数位数元は存在せず、`Stab(Z)=1`。
   系として、そのような `Z` が存在すればその `Aut(W)`-軌道は
   **276,595,200 個**の相異なる 2-cover からなる。

**注意** これは条件付き排除。`Y0` と素な任意の 2-cover の非存在は証明しない。
また K3292 の Hamming 球内に解がないこととも独立（球外の対称解も排除する）。

### 14 代表元の監査表

`trivial_stabilizer_audit.py` 出力（`wall_s` は除く）。全代表元で
`M^T J M = cJ`, `c∈{1,2,4,6}`、表示の射影位数を再計算済み。

| cell | 射影位数 | c | 直線軌道数（軌道長） | Y0と交わる軌道=強制0 | 自由変数/容量 | 根矛盾行 | 判定 |
|---|---:|---:|---|---:|---:|---:|---|
| A_inner_diag_a | 2 | 1 | 232 (1:64, 2:168) | 94 | 138/228 | 0 | HiGHS infeasible |
| A_inner_diag_b | 2 | 1 | 232 (1:64, 2:168) | 94 | 138/228 | 0 | HiGHS infeasible |
| B_pseudo | 2 | 1 | 204 (1:8, 2:196) | 81 | 123/240 | 0 | HiGHS infeasible |
| C_outer | 2 | 6 | 205 (1:10, 2:195) | 87 | 118/228 | 0 | HiGHS infeasible |
| D_class4 | 2 | 6 | 225 (1:50, 2:175) | 88 | 137/233 | 0 | HiGHS infeasible |
| p3_00 | 3 | 1 | 140 (1:10, 3:130) | 79 | 61/167 | 0 | HiGHS infeasible |
| p3_01 | 3 | 1 | 144 (1:16, 3:128) | 81 | 63/165 | 0 | HiGHS infeasible |
| p5_02 | 5 | 1 | 80 (5:80) | 62 | 18/90 | 28 | 根矛盾 |
| q7_211a | 7 | 1 | 64 (1:8, 7:56) | 58 | 6/6 | 106 | 根矛盾 |
| q7_211b | 7 | 1 | 64 (1:8, 7:56) | 58 | 6/6 | 106 | 根矛盾 |
| q7_22a | 7 | 1 | 58 (1:1, 7:57) | 50 | 8/50 | 53 | 根矛盾 |
| q7_22b | 7 | 1 | 70 (1:15, 7:55) | 51 | 19/67 | 38 | 根矛盾 |
| q7_4a | 7 | 1 | 58 (1:1, 7:57) | 53 | 5/35 | 52 | 根矛盾 |
| q7_4b | 7 | 1 | 58 (1:1, 7:57) | 53 | 5/35 | 52 | 根矛盾 |

Aの2行列はどちらも非中心 Sp 対合で、同じ縮約系を与える。
C,Dの c=6 は非平方なので外側 GSp coset。奇数位数元はすべて PSp に属するため
Sp の素数位数類で尽きる。p3 の2セルだけは根矛盾なしだが、HiGHS と C 全数器が
ともに解なし。

## 3. 擬対合不変の直線側 2-cover（K3294）

代表 `B_pseudo`:
```
g = [[0,0,6,0],
     [0,0,0,6],
     [1,0,0,0],
     [0,1,0,0]]  (mod 7)
```
`g^2=-I`（行列位数4、射影位数2）、`g^T J g=J`。直線への作用は 8 本の固定直線と
196 個の 2 元軌道（計204軌道）を作る。

- 未強制の軌道商を C 全数器で 240 秒（node cap 200,000,000）回すと、
  `status time_limit`、10,980,138 ノード、**1,428 解**を得た。
  `capped=0` だがタイムアウトなので **1,428 は下界であり全数ではない**。
- `analyze_pseudo_enumeration.py` が全 1,428 ビット列を独立に展開・検証:
  すべて 100 本の相異なる直線、全 400 点の荷重がちょうど2、`g`-不変、
  線集合として相異なる。`all_verified=true`。
- `Y0` との重なりヒストグラムは 9 から45（平均付近の20–25に集中）。
  最小は **9** で 2 解。共有直線は `{0,66,78,120,188,247,263,363,397}`。
  **重なり0の解は見つかっていない**（部分列挙なので非存在の証明ではない）。
- 一方、同じ B_pseudo で `Y0` の直線を含む軌道を全て 0 に強制すると、根で
  0 解（上表）。全 pseudo 不変 2-cover の中で Y0 と素なものは **全数で0**。
- 外側対合 C の未強制・直線側 m=2 系は 26.6 秒、1,344,285 ノードで
  **exhausted, solutions 0, capped0**（`output/outer_involution_unconstrained.log`）。
  外側対合不変の直線側2-coverは存在しない。
- K1749 は位数3,5,7の直線側m=2不変解が0であることを既に全数確認している。
  よって素数位数で不変な直線側2-coverは現在、擬対合Bの族だけが正の例。
  C（外側対合）は全数0、Bは1,428個以上の下界。A,D不変の全数個数は本実験では
  未決（強制素での非存在は全クラス証明済み）。

## 4. 限界

- K3293 は「もし素な Z が存在するなら」の安定化群。Z の非存在は示さない。
- K3294 の 1,428 は 240 秒時点の下界。打ち切り後の追加解の有無、全数、
  Aut 軌道数、他位数の不変解数は決めていない。
- pseudo 不変族の min overlap 9 は部分列挙の観測。全 pseudo 族では
  強制素テストにより overlap0 が全数で無いことだけ証明済み。
- 重なり Y0 の min2（K3290）は射影像の話、本実験は非射影・対称な別族の話。

## 5. 再実行

依存: Python 3.14 + numpy/scipy。既存の `w37-quotient-exact-20261206/quotient.py`
（幾何・軌道・モデル）、`w37-quotient-exact-20261206/quotient_search.c`（参考全数探索）。

```powershell
# 独立 HiGHS 監査（C を使わない）
python trivial_stabilizer_audit.py --out output/independent_audit.json
# pseudo 列挙ログの全模型検証
python analyze_pseudo_enumeration.py
# 参考: C 全数器をビルドして強制素システムを回す場合
gcc -O3 -o quotient_search.exe ../w37-quotient-exact-20261206/quotient_search.c -lm
# 強制素入力は scratch 生成時の prime_order_disjoint 出力に基づく。独立監査は
# trivial_stabilizer_audit.py 内で同じ式を再構成するため C 入力ファイルは不要。
```

## 6. ファイル

- `trivial_stabilizer_audit.py`: 代表 matrices の検証、縮約系構築、根矛盾検査、
  HiGHS 0/1 判定、JSON出力。
- `analyze_pseudo_enumeration.py`: pseudo 列挙の全解検証と Y0 重なり分布。
- `output/independent_audit.json`, `.log`: 14 セルの独立監査（全件解なし）。
- `output/c_quotient_enumeration.json`: C 全数器の参考結果（全14 exhausted0）。
- `output/pseudo_full_240.log`: C の240秒列挙生ログ（300,484 bytes、1,428 sol 行）。
  SHA-256 `5535e1b2a2d4d77a14d09c25174e20c57c2e2939ecdeb26b343accdb2fa7ce86`。
- `output/pseudo_involution_scan.json`, `.log`: 1,428 解の独立検証・重なり分布。
- `output/outer_involution_unconstrained.log`: 外側対合 C の全数0解ログ。

旧 `scratch/lead-involution` の探索ログは上記に必要なものを移して削除した。
