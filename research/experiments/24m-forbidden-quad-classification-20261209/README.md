# B(2,4,m) 禁止4点組の完全分類: E1閉形式（全称）と E2のPell-10無限族（無限性証明）

実験日: 2026-12-09 (s11高速レーン)
対象: 3D箱 B(2,4,m)（x∈2, y∈4, z∈m）の禁止4点組（共円4点組）総数 Q(2,4,m) の
成分 E1（一般位置 2+2）・E2（同一x平面 1+1+1+1）の完全決定。

## 成果

### 1. E1(m) 閉形式（全称定理・機械検証済み）

一般位置2+2パターン36集合（13 V4軌道）の各 P4（b,c,h4 判別式の首項斉次4次形式）は
**2つの有理円錐曲線の積に因数分解される**。全13軌道で因数分解成功:
解を持つ側の因子は分解型双曲線（N=±1..±4、約数対列挙で完全）または2直線、
もう片側は常に「正定値2次形式＋正定数」で**実零点を持たない**（負定値の場合は
q→−q で正定値化して厳密な固有値半径評価、境界8〜9、cap警告なし）。
ペル型・放物線型因子は存在しない。よって各軌道の解集合は完全列挙される:
直線（単位正方形型の軸 b=0/c=0、00-03-11-12 の b=0 と b=3c）+ 孤立点（span 2,3,6）。

**E1(m) = 14m² − 6m + 4·Σ_{t≥1}(m−3t)⁺ + 24(m−2)⁺ + 40(m−3)⁺ + 8(m−6)⁺**（∀m≥1）

検証: 軌道解集合モデル vs 分類器 m=1..40 ALL_MATCH、独立閉形式実装 vs comp表
m=1..40 ALL_MATCH（E1(40)=25812, E1(4)=292, E1(1)=8）。

### 2. E2 ランプ公式と off-line 点集合の無限性（Pell-10族・全称証明）

同一x平面1+1+1+1の共円条件は並進不変3次式
**D(d1,d2,d3) = (d1²+1)(2d3−3d2) + (d2²+4)(3d1−d3) + (d3²+9)(d2−2d1) = 0**
（d_i = z_i − z_{i−1}）。面上の2直線（台形線 (d,d,0)・共線線 (t,2t,3t)）を除く
**off-line点**に対し:

**E2(m) = 2[m² − m + Σ_{p∈Off}(m − span(p))⁺]**（span = max(0,d1,d2,d3)−min(0,d1,d2,d3)）

検証: e2ランプ vs 全列挙 m=1..26 ALL_MATCH、E2閉形式 vs comp表 m=1..40 ALL_MATCH。

**off-line点集合は無限**である。厳密な証明:
ε = 19+6√10（Pell x²−10y²=1 の基本単位）、aₙ+bₙ√10 = εⁿ。
Lucas-38漸化式 xₖ₊₁ = 38xₖ−xₖ₋₁（特性根 ε^{±1}）の列
p:(−1,5), q:(−1,11), P:(2,68), Q:(2,62), a:(1,19), b9:(0,54)=9b,
A′:(−2,−8), C′:(−2,−14), B′:(1,43), D′:(1,49)
に対し、16個の点族
- F+: (x,y) ∈ {p,P}×{q,Q}, z ∈ {aₙ, 9bₙ}（root pair (aₙ,9bₙ) の2×2 fiber grid）
- F−: (x,y) ∈ {A′,B′}×{C′,D′}, z ∈ {−aₙ, 9bₙ}（root pair (−aₙ,9bₙ)）

の各々について D(xₙ,yₙ,zₙ) = 0 を n=1..7 で厳密検証（BigInt）→ 全ゼロ。
Lucas列は xₙ = αεⁿ+α′ε⁻ⁿ と書け、D(xₙ,yₙ,zₙ) は c_m ε^{mn} (m=−3..3) の7項和。
n=1..7 でゼロ + ノード ε^m の Vandermonde可逆性 → 全 c_m = 0 → **∀n≥1 で D=0**。
除外線（台形・共線）ヒット0、spanは厳密増加（〜εⁿ）→ Off は無限。

n=1,2 の族点は span 19,54,62,68 / 721,2052,2354,2582 のセンサス点と完全一致。
n=3 は span 27379（センサス一致）+ 77922, 89390, 98048（span>30000で不在が正しい）。
n=4: 1039681, 2958984 等（fiber存在を e2_fiber_solve.js で確認）。

### 3. off-line センサス（span ≤ 30000・完全）

二段階（double候補絞り+BigInt厳密検証）で span≤30000 を完全列挙: **192点**。
span分布: 2:4 3:8 8:4 14:4 19:4 54:4 62:8 68:16 111:4 302:4 437:4 530:4 691:4 721:4
818:4 834:4 1658:4 1864:4 2052:4 2354:8 2582:16 2835:4 3684:4 9343:4 10920:4 11143:4
11346:4 11468:4 12228:4 12248:4 13439:4 17354:4 18440:4 19614:4 20126:4 21124:4
23268:4 27379:4 28254:4。

**E2(m) は m ≤ 30001 で厳密**（m ≤ 251 からの120倍改善）。Pell族spanは
19,54,62,68,721,2052,2354,2582,27379,77922,89390,98048,1039681,2958984,...
（〜38倍刻みで無限に続く）ため、**E2(m) は無限個のブレークポイントを持ち
最終的に擬多項式にはならない**。

補足: 点対を結ぶ直線で D≡0 になるものは0件（off-line点は直線上に並ばない）。
「56孤立点で有限」という旧予想（span≤250センサスに基づく）は反例: span 302以降
も点が続出し、Pell-10族により無限と確定。単一根のスポラディック点（span 8,14,111,
302,437,530,691,818,834,1658,1864,2835,3684,9343,10920,...）の有限性は未解決。
一時的に有望だった「38倍座標写像」Φ(d)=(38d+ε) は次世代で不成立（e2_phi38_verify.js
に失敗記録）。正しい構造は fiber 単位の Lucas-38 列。

### 4. 全体定理 Q(2,4,m) = A + A′ + B + C + E1 + E2

- A = 8·C(m,4)（同一x列4点）
- A′ = 2m + 4·Σ_{d≥1}(m−3d)⁺（x平面内傾き線）
- B = 28·Σ_s N_s², N_s = #{0≤a<b≤m−1: a+b=s}（2+2対和一致）
- C = F1mid+F2edge+F3+F4+F5（同一xスライス2+1+1、K1933/36スタック）
- E1, E2: 上記

較正: Q(2,4,4) = 808 = 公表センサス値 ✓、full m=1..10 ALL_EXACT ✓、
comp表 m=1..40 全成分再構成 ALL_MATCH ✓。よって **Q(2,4,m) は m ≤ 30001 で厳密**
（E1/E2以外の成分は全称閉形式）。

## ファイル

| ファイル | 役割 |
|---|---|
| scripts/factor_e1_e2_24m.js | E1因数分解・解列挙・閉形式チェック（負定値楕円の正定値化修正込み）+ E2 span250版 |
| scripts/e2_census_span.js | E2 off-line センサス（double版、span≤3000用） |
| scripts/e2_census_big.js | E2 センサス（二段階厳密版、span≤30000、192点） |
| scripts/e2_structure_analysis.js | 直線ペア検査・fiber(複数d3根)解析 |
| scripts/e2_fiber_solve.js | root pair指定で conic∩cubic の整数fiberを全解 |
| scripts/e2_pell_family_verify.js | **16ファミリー D=0 の n=1..7 厳密検証（無限性証明の有限検証部）** |
| scripts/e2_phi38_verify.js | 38倍写像予想の反例記録（negative result） |
| scripts/verify_e1_e2_closed_forms.js | E1/E2閉形式 vs comp表 m=1..40 独立照合 |
| output/*.log | 上記の全出力 |

## 再現

```
node scripts/factor_e1_e2_24m.js e1        # E1 因数分解・ALL_MATCH (~40s)
node scripts/e2_census_big.js 30000        # E2 センサス 192点 (~31s)
node scripts/e2_fiber_solve.js 27379 77922 # gen-3 fiber grid
node scripts/e2_pell_family_verify.js      # 16族 n=1..7 全ゼロ検証
node scripts/verify_e1_e2_closed_forms.js  # comp表 m=1..40 ALL_MATCH
```

## MANIFEST-sha256

```
3f3d72386d47c174d45838c3e0c52cd94a5387785075e75bcbc9f9e96b9f7b04  scripts/factor_e1_e2_24m.js
f65887c20e39098c0035ccaca739ad3d766310782b43d3b50ce63542d831336a  scripts/e2_census_span.js
b6ddd8ae80dc635e1d2b8943f9ec628a006527bb687f5c8c5112ed19c1841319  scripts/e2_census_big.js
67e86f7bb8947e8d5862012a890e3b78b780d5c1a6b94c7d7a8270297d2a2652  scripts/e2_structure_analysis.js
2b3a4392ddfcc1e29184c1b55d1b003bfc4112ea9a03e4bb9e92433bebe985fc  scripts/e2_fiber_solve.js
159c60dbb792615afacec3362c4e796eca9b3cdf4edc75c032119e071c07df16  scripts/e2_pell_family_verify.js
68ce68d9cdbf13522151da89443000f19f24d77975abcd0529d9bc35493afe43  scripts/e2_phi38_verify.js
3a73893be12492fc7325c52960ddb98cfe9d9cdb1fb62c0db5a66a6797332033  scripts/verify_e1_e2_closed_forms.js
6b4fbd89ce61e98d4a99d753f654194695b06ddb5669197e9ecd63bb3dcf12ae  output/factor_e1_24m.log
0ed0cad5a77096234ff9657dc115e7ccb20610a6eeca7e10e301c7c4e0262b97  output/e2_census_30000.log
b62bae1c4bd01a4d5ad45b1fcde4caccf708602d4d74fd69717ec131ccfc29e7  output/e2_structure_analysis_30000.log
29a4591a44ef7f4cf8e297a389d18fafb7d487ecb965c394ed0ef4dd8eb91c31  output/e2_pell_family_verify.log
3d994a1072df49d15ab8f7cd1f869ace454719125d861b4dc175594a27ad6c9e  output/verify_e1_e2_closed_forms.log
```