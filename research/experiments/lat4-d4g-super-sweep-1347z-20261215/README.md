# lat4-d4g-super-sweep (LAT4-D4G-SUPER-SWEEP)

K2395（Z4/D4親・index m∈{2,3,4,5}・732格子）・K2399（A4/A4*親・732格子）に続き、
残る小index「G族」親 **D4G = D4 + Z(1,1,1,1)/4** の superlattice 完全族掃引と、
cyclic diagonal 族 Z4+Z(1/m)(1,1,1,1)（m∈{6,7,8,9,10,12,16}）・
D4+Z(1/m)(1,1,1,1)（m∈{8,16}）の census kit。
K2399次課題(a)の「D4Gのような小indexのG族」候補を実施した。

## 構成

- `scripts/superlat_census.js` — 純JS・依存なし・全積2^52ガード・決定論的LCG・
  sha256自己検査・L1-L4認証（K2393と同一枠組）。実行方法:
  `node superlat_census.js RUNIDX FILTER OUTDIR`（FILTERは名前部分一致、
  `REVERIFY`でK2393 repro12のみ）。
- `scripts/crosscheck_k2395.py` — K2395出版CSV
  （`research/experiments/lat4-super-sweep-0911z-20261215/output/lattices-m234.csv`・
  `lattices-m5.csv`）との per-lattice 照合。join key は
  (parent, index_m, (Z/m)^4 内部分群の元集合) で、正準生成子の規約に依存しない。
  `python3 crosscheck_k2395.py <superlat-log.json> <lattices-m234.csv> <lattices-m5.csv>`
- `output/superlat-log.json` — run1 の正本出力（3回 byte-identical・sha256はreceipts）。
- `output/lattices-d4g.csv` — 新64格子（D4G親 i2/i3 55 + diagonal 9）の per-lattice 行。
  カラム構成はK2395 CSVと同一。
- `output/crosscheck-k2395.txt` — 照合結果（576/576一致）。
- `output/run1.log` `run2.log` `run3.log` — 各回の全LAT行・receipts
  （`SUPERLAT_OK checks=... failures=0`・`JSON_SHA256`・`JSON_BYTES`）。
- `output/receipts.txt` — 3回の JSON sha256・実行時間・一致確認。

## スコープ（S1完全性）

index-m superlattice ↔ (1/m)Λ/Λ ≅ (Z/m)^4 の位数m部分群（S1対応）。部分群数は
kit内ハードチェック: m=2は15・m=3は40（(3^4-1)/2）・m=5は156（(5^4-1)/4）・
m=4は cyclic 120 + Klein 35 = 155。よって各親×各mの族は**取りこぼしなし**。

| セクション | 格子数 | 役割 |
|---|---|---|
| K2393 repro12（修正窓） | 12 | 出版表の再現（D4G訂正行含む）|
| Z4親 m∈{2,3,4,5} | 366 | K2395との照合用に同梱 |
| D4親 m∈{2,3,4} | 210 | 同上 |
| **D4G親 m∈{2,3}** | **55** | **新census** |
| **diagonal族（Z4 m=6..16, D4 m=8,16）** | **9** | **新census** |

計652格子・checks=2,978,225・failures=0。

## 窓中心修正（WINDOW-CENTER FIX）

on-set 列挙窓の中心は真の係数座標 y = D·G⁻¹SBᵗx を 2D 倍した
`2D·num/den`（K2395訂正マーカーと同一の修正）。半幅
W_i = isqrt(floor(R²D²Ginv_ii))+1 は従来通り。旧中心 y/(2D) には被覆保証がなく、
K2393のD4G行（3,7,11,14,15 ∈ ach(4) のwitness）は窓外欠損アーティファクトと
確定済み（真値 ach(D4G)={2,4,8,16}・Delaunay細分は16頂点4-cube×16）。
本kitは修正窓で全censusを実行し、repro12で11/12行がK2393出版表と一致、
D4G行は訂正値と一致するpinを課してある。

## 主結果（詳細はitem K2400参照）

1. **{11,13,14,15} は新64格子でも不実現**（open値のnegative censusは
   K2395+K2399の1464格子から1528格子へ拡大）。rank-4 openは不変。
2. D4G親タワーのach union: i2={2,3,4,5,6,8,12,16}・i3={2,3,4,5,6,8,12,16}。
   12を19格子・16を13格子が達成。7/9/10は族内不実現（Z4/D4/A4族との差異）。
3. アンカー: D4Gi2-08（D4G+Z(1,1,1,1)/8）≡ D4d8（D4+Z(1,1,1,1)/8）—
   異なる2構成が同一格子で完全一致（ach・f・rho2・detGram・胞型）。
4. diagonal族の有限観察: Z4+Z(1/m)(1,1,1,1) は m odd（7,9）→{2,3,4,5}・
   m≡2 (mod 4)（6,10）→{2,3,4,5,6}・4|m（8,12,16）→{2,3,4,6,8}。
   D4+Z(1/m)(1,1,1,1) は 2冪 m∈{4,8,16} で一定 {2,4,8,16}（m=4はD4G自身）。
5. **K2395との照合 576/576一致**（ach・f_vector・rho2・detGram・
   relevant_count・cell_types）— K2399の732/732に次ぐ第3の独立実装による確認。
6. 新Delaunay胞型なし（K2395の9型inventory内に留まる）。

## スコープの区別

- 各格子のach(L)はL1-L4認証により**その格子上で全称**。
- 族の完全性はS1+部分群計数により**各親×各mで全称**。
- 「{11,13,14,15}∉族」は**有限census**でありrank-4全体の全称定理ではない。
  11×11空盤はUNKNOWN（不変）。verdicts不消費。
- check.py/build.py未実行（repo checkoutなし・fast-lane慣例・開示）。
