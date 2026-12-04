# W(3,7) の 3-ovoid に対する MILP/SAT 攻撃（2026-12-04）

外部 lane（独立実装）による時間制限付き攻撃。**決定していない。**
詳しい生データは `result.json`、探索ログは `milp_*.log`、幾何は `w37_geom.py`。

## 幾何（一から構成、独立実装）

| 検査 | 結果 |
|---|---|
| 点 | **400** = (q²+1)(q+1) |
| line | **400** |
| 1 line あたりの点 / 1 点を通る line | 8 / 8 |
| 入射数 | 3200 |
| 共線ペア（各ペアが唯一の line 上） | **11,200**（非共線 68,600） |
| line が極大 totally isotropic（L^⊥ = L） | yes |
| 第 2 の独立構成（2 次元部分空間を全列挙） | **2850 = [4 choose 2]₇**、うち 400 が totally isotropic で line 集合が一致 |

## 2-ovoid による配線検証（重要）

`independent_m3_partitions/partition_2ovoids.json` の 4 パーツすべてが、この実装の line リストで
`{2: 400}` を満たし、互いに素で 400 点を覆う。**line リストと点の番号付けが正しいことの証明**になる。

## 生の結果

| 試行 | 時間 | 状態 |
|---|---|---|
| LP 緩和 | 2.3 s | `Optimal`、頂点は一様でない（min 0, max 1） |
| **MILP 制御**（既知 feasible な 2-ovoid 系、k=2, total 100） | **11.8 s**、277 node | **`Optimal`**、gap 0%、解を厳密再検証（サイズ 100、`{2:400}`）。参照ファイルに無い**新しい 2-ovoid** |
| **MILP 本番**（400 バイナリ、402 等式、x_p0 = 1、420 s） | **420 s**、**25,213 node**、2,553,707 LP iter | **`Time limit reached`**（HiGHS 13）、primal bound `inf`、dual bound 0 → **UNKNOWN** |
| SAT | — | 最初は pysat 等が無く、wheel cache から `/tmp/satlib` に隔離導入。ただし k=2 制御を 60.98 s で hard-kill して **UNKNOWN**、k=3 も 150 s で UNKNOWN。符号化の健全性（既知 2-ovoid を受理、全ゼロと任意 150 点集合を拒否）は 3/3 通過 |

`INFEASIBLE` / `UNSAT` はどこにも出ていないので、エスカレーションすべき結果は無い。

## 正直な注記

* pysat の協調的 interrupt が効かず（240 s 予算でも 315 s 時点でまだ解いていた）、上限は子プロセスの kill で
  実装している。**SAT 路線は自作の k=2 制御を通っていないので証拠力ゼロ**として扱う。
* **brief の誤りの訂正**: `x ≡ 3/8` は「唯一の実解」ではない。接続行列は rank 225 / nullity 175
  （F₂, F₃, F₅, F₇, F₁₀₀₀₇ で厳密、SVD も 225 対 175、σ_max = 8）で、LP 多面体は 175 次元アフィン空間。
  1 つの座標がすでに [0,1] 全体を動く。LP が無力なのは「一意だから」ではなく**退化が極端だから**で、
  これは K1520 Theorem A と一致する。

## 結論

**決定していない。** HiGHS は 420 s / 25,213 node で 3-ovoid を 1 つも見つけられなかったが、
時間制限で終了しており、infeasibility 証明書はこのディレクトリのどこにも無い。
Q9.1 はこの攻撃に関して OPEN のまま。
