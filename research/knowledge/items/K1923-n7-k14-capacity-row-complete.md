---
id: K1923
title: "7×7 容量行（k=14=K_7）の完全列挙: 2軌道・16配置・全配置ρ=2・minb=3・最大τ=4 — 2026-10-17予備測定（16配置・2軌道・ρ=2）の確定、7×7行表はk=10..13を残すのみ"
kind: proposition
status: computed
topics: [maximal-safe, exhaustive-enumeration, rho-census, capacity-row, n7]
aliases: [n7 k14 row, 7x7 capacity row enumeration, 16 configurations rho 2]
relations:
- type: depends_on
  target: K1903
  note: 検証済み全列挙ソルバsearch2.js（4バグ修正済み・全ノード不変条件検証）による行列挙
- type: related
  target: K1917
  note: ρ/minb/τ/bセンサス定義と17行（+K1918 addendum 2で18行）体系へのk14行の追加。ρ=2行は5×5 k=9・6×6 k=10/11に次ぐ4行目
- type: related
  target: K1918
  note: guard二分法。k14行は全空点でτ≥2（G=∅）であり二分法は自明に成立
- type: related
  target: K1907
  note: 7×7行表のk=8行（3,722軌道・29,752配置）。本項は同じ行表の最上行
- type: related
  target: K1919
  note: 7×7行表のk=9行（162,015軌道・1,295,820配置・全軌道ρ=1）。本項はその上の容量行で全軌道ρ=2
- type: related
  target: K0031
  note: 7×7 k=6=0・k=7=2軌道。行表の下位行
artifacts:
- path: research/experiments/maximal-exhaustive-validation-20261208/output/maximal_n7_k14.json
  role: data
  note: 行結果（2証人・軌道ヒストグラム{8:2}・16配置・depthNodes・prunes）
- path: research/experiments/maximal-exhaustive-validation-20261208/output/rho_n7k14.json
  role: data
  note: ρ/minb/τ/bセンサス（全16配置ρ=2・minb=3・τ分布{2:7,3:33,4:30}・b最大10）
- path: research/experiments/maximal-exhaustive-validation-20261208/output/verify_rho_n7k14.log
  role: verifier
  note: 独立Python検証（整数同次座標の曲線構成・カタログ不使用）VERIFY PASS
scope: >-
  標準7×7盤・q=4共円ゲームの14石極大安全配置（容量行・K_7=14）の
  完全列挙とρ/minb/τ/b・guard構造の確定。有限盤の全数結果。
---

## 命題（有限確定値）

7×7盤の14石極大安全配置は**ちょうど2つのD4軌道**（いずれもサイズ8・
安定化群位数1）で**合計16配置**。探索: 22,477,828節点・2,288.1秒・
prunes F=10 skip=1117 force=0 canon=10,344,590・
depthNodes [1,10,171,2397,25930,204481,1099717,3711197,7116237,6896789,
2934998,463397,22229,272,2]。

証人（点番号 x+7y）:
- W1 = {0,1,5,8,9,19,20,24,26,28,38,39,41,42}
- W2 = {0,1,6,11,12,15,17,21,23,34,37,38,44,48}

## 検証スタック（3独立実装）

1. **verify_maximal_row.js**（カタログ照合・search2.js内部に非依存）:
   2証人とも安全+極大・D4非同値・ヒストグラム{8:2}・16配置・
   安定化群位数1（全16配置）・ALL PASS。
   特徴量: triples {6:8, 9:8}・directions {5:8, 6:8}・sides {4:16}・
   corners {2:8, 3:8}。
2. **rho_census.js**（カタログベース）: maxRho=2・rhoOrbits={2:2}・
   minbOrbits={3:2}・maxTau=4・maxB=10。
3. **verify_rho_census.py**（独立・カタログ不使用・整数同次座標で
   3点組の直線/円を構成して全点照合）: **VERIFY PASS**
   N=7 K=14 orbits=2 rho_orbit={2:2} minb_orbit={3:2} maxrho=2。

## ρ・τ・b構造（新規データ）

- **全16配置がρ=2**（2026-10-17予備測定の「16配置すべてρ=2」を
  完全列挙で確定）。ρ=2行は5×5 k=9（2軌道）・6×6 k=10/11（各21軌道）
  に次ぐ4行目で7×7では初。
- **全空点でτ≥2**（τ=1点なし）: τ分布（2軌道代表の70空点）=
  {2:7, 3:33, 4:30}。τ=4は2Dでは6×6 k=9/10/11（9/126/38点）に続く出現
  （3D小箱のセンサスではまだτ≤3・K1922）。
  K1918二分法のτ≥2⟹G=∅と整合（全空点G=∅・universal guardなし）。
- minb=3（両軌道）・b分布 {3:2, 4:3, 5:11, 6:13, 7:15, 8:8, 9:15, 10:3}
  （b最大10も行最大級）。
- 容量行の特徴: 7×7の下位行（k=7: 2軌道・k=8: 3,722軌道・
  k=9: 162,015軌道）と逆に、容量に近づくと軌道数が激減し
  最上行はわずか2軌道。**s_7=7・K_7=14で行はk=7..14**、
  残る未確定行はk=10..13（予備測定ではk=13が244軌道・k=12が
  19,097軌道と予想）。

## エピステミック状態

- 本項は有限盤（7×7・k=14行）の完全列挙による確定値。k=10..13行への
  外挿なし。予備測定（2026-10-17）との一致は16配置・2軌道・ρ=2の3点。
- check.py/build.py未実行（repo checkoutなし・慣例開示）。

## 追記（2026-12-09）: k=13行の確定により残行はk=10..12に

同一ソルバ・同一検証スタックで7×7 k=13行が完全列挙された
（**244軌道・1,952配置・ρ軌道{1:173, 2:71}・minb {1:82, 2:114, 3:45, 4:3}・
τ最大5・b最大13**。2026-10-17予備測定の244軌道を確定）。詳細は**K1924**を参照。
これにより本項の「残る未確定行はk=10..13」は**k=10..12**に縮小。
行表: k=7: 2軌道・k=8: 3,722・k=9: 162,015・k=13: 244・k=14: 2（本項）。

補足観測: k=13行のdepthNodesは本項のk=14行と深さ11まで完全一致
（22,477,825 vs 22,477,828節点・深さ12で22,228 vs 22,229の1差・
深さ13で272同値）。F-bound・coverage伝播の枝刈りが浅い深さでは
kにほぼ依存しないことの観測（一般定理としては主張しない）。
