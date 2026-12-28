# 10×10 K_10 決定攻撃: 完全サポート制約 MILP + 大規模 SLS + 2-swap 修復完全排除 (2026-12-28 高速レーン 1835z)

## 位置づけ

`K_10 ∈ [19,23]` (K0035・K0141)。K0141 の next steps に挙げられていた
「SAT/ILP with stronger cuts」「stochastic local search」を本キットで実行した。
本キットの新規性は既存 SLS 記録 (n10-twenty-stone-sls-20261115, ~3.5×10^5 moves) に対して
約600倍の SLS 規模 (2.16×10^8 moves)、および初めての**完全サポート制約 MILP**
(12,324 本の line/circle 制約をすべて入れた直接 max Σx 定式化) である。

## 幾何モデルの三重検証 (制御、すべて PASS)

bad 4-set 体系を3系統で独立に構築し完全一致を確認した:

1. **方法A (geometry.py)**: Fraction 外心による triple 列挙。
   154 直線 (≥4点) + 12,170 円 (≥4点)。
   line size hist {10:22, 9:4, 8:4, 7:4, 6:4, 5:52, 4:64}、
   circle size hist {4:10868, 5:400, 6:600, 7:16, 8:261, 10:16, 12:9}。
2. **方法B (indep_bad4.py)**: 全 C(100,4)=3,921,225 組の整数 4×4 行列式
   |x²+y², x, y, 1| 直接判定。n_bad4 = 54,441 (collinear 5,928 + concyclic 48,513)。
3. **突き合わせ**: bad 4-set がどのサポートにも含まれないもの 0件、
   サポートの4点部分集合で bad でないもの 0件 → ALL MATCH。

これは K0057 の F_10=54,441 の第4・第5の独立再現であり、
repo 既刊 census (s11-minimal-maximal-8-9-decision-20261121 の census_catalog_n10.txt) とも一致。
出版19石証人 T=[9,15,16,18,20,22,30,36,44,58,62,65,67,70,71,87,91,93,97] (x+10y) は
本キットの幾何モデルでも安全 (0/3,876 違反)。

`output/supports.json` (552KB, 単一行) は方法Aの生成物。本キットには含めない
(サイズ制約のため)。SHA-256 は MANIFEST-sha256 に記録、
`python3 scripts/geometry.py` で同一内容を約31sで再生成できる。
再生成物の sha256 が MANIFEST と一致することで検証できる。

## MILP (milp_k10.py, scipy.optimize.milp = HiGHS)

定式化: x_p ∈ {0,1} (100点)、全 12,324 サポート (154 line + 12,170 circle) に対して
Σ_{p∈S} x_p ≤ 3。max Σ x_p。サポート制約は bad 4-subset 制約を支配するため、
これは安全20石存在問題の厳密な直接定式化である (対称性除去なし)。

- LP 緩和値: **29.142857** (85分数点、構造は既刊 LP 調査と一致)。
  方向ペア共円カットの線形化を追加しても LP 値は不変 (分数最適解にはカットが効かない)。
  したがって 23 という上界は本定式化では本質的に整数性に依存する。
- 本体: time_limit 2400s, mip_rel_gap 0。**結果 (打ち切り、未決着)**:
  status=1 (HiGHS Status 13: Time limit reached)。
  **incumbent = 19** (安全19点集合 [0,2,8,26,35,38,39,42,47,58,64,67,70,73,87,89,91,93,94]、
  出版 T とは別の集合。本キットの幾何モデルと独立 det4 判定の両方で 0/3,876 違反を確認)。
  **dual bound = 28.0** (K_10 ≤ 28、solver 実行中下界。既刊上界23より弱く上界改善なし)。
  つまり HiGHS は2400sで20石を発見できず、また19以下への収束も証明できなかった。
  LP=29.14 と整数最適値 (≤23) の間の大きな integrality gap が branch-and-bound の
  進行を困難にしているという定量的観測として記録する。

注意: HiGHS の dual bound は solver の信頼できる実行中下界 (max問題では K_10 の上界) であり、
2400s 打ち切り時点の値。打ち切り前に終了した場合のみ最適性証明となる。

## SLS キャンペーン (sls_k10.js, 決定論的)

アニーリング (min-conflicts 的 swap move + Metropolis 受容)。
エネルギー E(S) = 4点以上選ばれているサポート数 (E=0 が安全)。
swapDelta は支持集合の増分正確評価 (違反カウンタ O(deg))。
PRNG は xorshift128 系、seed 固定で bit 再現可能。

2×10^6 moves/run。k=20 が主目標 (36 runs: T0∈{1.5,3,5} × init∈{witness(T+乱択),random} × seed 1..6)、
k=19 が較正 (18 runs)、k=21..23 が困難度プローブ (18 runs each)。

### 結果 (output/sls_batch_k*.jsonl, output/sls_summary.json)

| k | runs | E=0 (安全) | best 分布 | 備考 |
|---|---:|---:|---|---|
| 19 | 18 | **13** (witness 9/9, random 4/9) | {0:13, 1:5} | witness 初期化はすべて出版 T を再発見。random 初期化も別の安全19石を4つ発見 |
| 20 | 36 | **0** | {1:3, 2:16, 3:16, 4:1} | E=1 は3本のみ (下記) |
| 21 | 18 | 0 | {4:10, 5:5, 6:2, 7:1} | best=4 |
| 22 | 18 | 0 | {7:7, 8:9, 9:2} | best=7 |
| 23 | 18 | 0 | {11:7, 12:4, 13:6, 15:1} | best=11 |

19→20 で明瞭な相転移。総 move 数 2.16×10^8 は既存 SLS 記録の約600倍、
既存 B&B (243M nodes) と同規模の探索投資である。

**E=1 の20点集合3つ** (T0/seed/init, x+10y):
- T0=3, seed=1, witness: [0,2,16,18,19,21,22,25,32,37,40,59,64,67,74,78,81,83,93,97]
- T0=3, seed=6, witness: [3,4,16,19,20,23,37,39,40,47,51,61,66,72,74,78,81,88,98,99]
- T0=5, seed=3, witness: [2,8,10,11,19,27,40,42,43,50,56,64,71,79,82,85,88,95,96,99]

## 2-swap 修復完全排除 (repair_search.js)

上記3つの E=1 集合それぞれについて、2-swap 近傍 (2点除去+2点追加) を
衝突サポート点を含む除去に絞って**完全列挙** (E=1 から E=0 への到達可能性としては完全):
221,200 / 426,600 / 458,200 候補。**E=0 への到達なし** (best=1 のまま)。
`output/repair_2swap_all.jsonl` 参照。

## 構造観察 (ヒューリスティック、全称主張ではない)

1. **大円ボトルネック**: 既知の E=1 近接20石は4つ (既刊 U と本キットの A/B/C) だが、
   すべて唯一の衝突をサイズ≥10 の円上に持つ:
   - U: 12点円 [25,26,33,38,52,59,62,69,83,88,95,96]
   - A, B: 同一の12点円 [3,4,11,16,30,37,40,47,61,66,73,74]
   - C: 10点円 [2,8,11,19,40,71,79,82,88,95]
   12点円は9本 (中心 (7/2..11/2)² の半整数、r²=25/2 系) で和集合92点、
   10点円は16本 (12本半整数中心 + 4本整数中心 (4,4),(4,5),(5,4),(5,5) の半径5円)。
   A と B が独立の run で同じ12点円に衝突したことは、
   E=1 フロンティアが大円飽和で律速されていることの強い示唆。
2. **19石証人 T の延長障壁 (witness_barrier.py)**: T は321個のサポートをちょうど3点で飽和
   (312円+9直線) させており、81空点すべての追加コスト (新たに4点になるサポート数) は
   最小3 (最小点は (6,0),(8,6),(9,8) の3点のみ)。つまり T から E=1 の20石は
   単一追加では到達不可能であり、T 近傍と SLS が到達した E=1 basin は分離している。

## 結果と限界

- 証人 (E=0 の20点集合) は不獲得 (SLS 2.16×10^8 moves、修復完全排除、MILP 2400s のすべてで)。
  **MILP は未決着**: incumbent 19 (新しい安全19石、独立検証済み)、dual bound 28
  (既刊上界23より弱い)。したがって `19 ≤ K_10 ≤ 23` は本キットでは不変。
  本記録は有界な負の証拠であり `K_10 ≤ 19` を意味しない。
- 有限実験・観測・独立検証・数学的証明の区別を維持する。
  11×11 への波及: supports.json の幾何パイプラインと swapDelta 増分機構は
  n11 のサポート列挙・SAT/SLS 前処理に再利用可能。

## 再現

```sh
. /home/user/skills/data-analysis/python/library/activate.sh  # scipy (HiGHS)
python3 scripts/geometry.py          # output/supports.json 再生成 (~31s)
python3 scripts/indep_bad4.py        # 三重検証 (~13s)
python3 scripts/milp_k10.py 2400     # MILP (2400s)
bash scripts/sls_multi.sh            # SLS 90 runs (~30min, node)
bash scripts/repair_all.sh           # 2-swap 修復完全排除 (~1min)
python3 scripts/sls_summary.py       # output/sls_summary.json
python3 scripts/witness_barrier.py    # T の延長障壁
python3 scripts/big_circles.py        # 大円の構造
```

node v22, Python 3 + scipy 1.16 (HiGHS)。決定論的: seed 固定で bit 再現可能。
