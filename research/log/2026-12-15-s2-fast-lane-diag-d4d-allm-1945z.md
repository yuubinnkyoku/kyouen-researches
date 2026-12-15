# 2026-12-15 S2 fast-lane: D4d族の全m一括censusと奇数m全称決定 (D4D-ALLM) 19:45Z

## 実行環境

Vibe Work・scheduled task・repo外kit（check.py/build.py なし・fast-lane
慣例）。PCには到達不可。kitは K2405 census機構（lines 1-1157 verbatim）
+ D4d driver。3回実行で byte-identical・121084 checks・failures=0。

## 対象と経緯

K2415（D4D-ORTH・同日18:53Z出版）で偶数mの直交分解と奇数mの有限census
（m∈{3..13}）が確定した D4d族 L'_m = D4 + Z(1/m)δ の後続。K2415の
次課題(a)（奇数m rel=26の全称証明）と(b)（rho²公式の全称証明）に直接
着手。Hadamard変換 T(x)=Hx/2 による正準化 T(L'_m) = D4+(2/m)Ze_1 を
軸に、census拡張（偶数m∈{2..28}全14値・奇数m∈{3..19}9値）と
Theorem O の全称証明を同一kitで実施。

## 確定成果

1. **Theorem H（Hadamard構造）**: T は等長・対合で T(L'_m)=D4+(2/m)Ze_1。
   census基底 SB={2e_1, m·b_1, m·b_2, m·b_3}, det=-2m³。偶数mは矩形格子
   (2/m)Z×Z³ に崩壊、奇数mは (1/m)Z×Z³ の指数2部分格子
   （χ=(j+z_2+z_3+z_4) mod 2）。
2. **Theorem E（偶数m≥2・全称）**: rel=8, rho²=3/4+1/m², f=(16,32,24,8),
   ach={2,4,8,16}, 16 hypercube/点, minNorm²=4/m²。※K2415が直交分解に
   よる全称証明を先取。本セッションはHadamard経由の独立再導出
   （優先権はK2415）。
3. **Theorem O（奇数m≥3・全称・主成果）**: rel=26閉形式（T座標）=
   {±(2/m)e_1} ∪ {±(e_i±e_j): 2≤i<j≤4} ∪ {±((σ/m)e_1+τe_j)}、
   rho²=3/4+1/(4m²)、minNorm²=4/m²。証明: 2Λ剰余類16類（zero+13 strict
   +2 tied）のm非依存config解析（C2・辞書式補題9>4・窓int≤3完備性
   3+4/9<4）、rho²下界=box隅x*のon-set偶パリティ8頂点（D1・
   m∈{3..201}）、上界=26半空間→max恒等式→2レジーム解析（D2・
   m∈{3..399}）。K2415次課題(a)を決着、(b)のrho²部分を決着。
4. **統一公式**: rho²(L'_m)=3/4+1/lcm(2,m)²（全m≥2）。
5. **census**: RAN 28・SKIPPED 4（奇数m∈{21,23,25,27}はxm guard・onset
   R2dサイト・基底非依存）。偶数m∈{2..28}全14値（新規pin: 14,18,22,26,28）、
   奇数m∈{3..19}9値（新規pin: 15,17,19）全て閉形式一致。
   f=[56,144,114,26], ach=[2,3,4,5,8], cells={5,10,10,5:40, 8,24,32,16:16}
   （奇数はcensus pinのみ・全称は残置）。Hermite基底交叉検証
   m∈{2,4,8,3,9}全OK+原始座標閉形式rel集合等号。K2405 published pins
   D4d{2,4,8,16}一致。
6. **ach規約差の注記**: 本censusのach=Voronoi facet上の最近接点集合
   サイズ≥2（K2405慣例）、K2415のwitnesses {1,2,4,5,8}は
   bisectorcount基準。矛盾ではなく規約差（文書統合は次課題）。

## K番号

K2466（D4D-ALLM・proposition・proved）。push前にK2466/K2467の
未使用をsearch_commits・search_codeで再確認済み。

## 検証

- kit: scripts/diag_d4d_allm.js（80,792 bytes・sha256 248276e1…・
  blob SHA 79dcdd23…）。
- 3回 byte-identical・決定論的・float不使用・BigInt Frac・自己sha256。
- CLASSMIN 199/199・HOLE 100/100・UBOUND 199/199。
- pin: K2405 published D4d{2,4,8,16} 全一致。
- 11×11 空盤は UNKNOWN（不変）・verdicts 不消費。

## スコープ区別（過大主張なし）

- 全称（手証明+機械検証）: Theorem H/E/O（rel・rho²・minNorm²・
  偶数mのbox構造・奇数mの隅on-set構造）。
- 有限census pinのみ: 奇数mの f・ach・胞型（m∈{3..19}の9値）。
- t3, t4, t5 第二ノルム頂点の全称分類は残置。
- kit docstring の暫定番号 K2414 は歴史的（検証チェーン保持のため不変）。
- check.py/build.py は repo checkout なし（fast-lane慣例・開示）。

## 次課題

(a) 奇数mの f・ach・胞型の全称決定（census pin 9値→一般m）
(b) t3, t4, t5 第二ノルム頂点の全称分類（K2415次課題(b)の残り）
(c) ach規約（facet最近接点サイズ vs bisectorcount）の文書統合
(d) 11×11への構造供給は長期レーン

## 11×11接続

本レーンの成果は11×11に直接は影響しない（variants系）。ただし
Theorem HのHadamard正準化とTheorem Oの2Λコセット解析は、幾何系
（4点共円・格子近傍）の一般化（r人対戦・d次元版のD4↔D_d・
Hadamard H_d）にそのまま流用可能な形で整理されている。
