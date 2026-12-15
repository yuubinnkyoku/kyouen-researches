---
id: K2467
title: "移送 t: C_H → C^H は軌道基底で対角（生きた軌道 O の成分は |H|/|O|、死んだ軌道は 0）で、不変微分と余不変微分は軌道サイズの対角ゲージで移り合う — |O|·A[W][O] = |W|·d^H[W][O]、ker t は K2464 の modulus 部分、coker t は ⊕Z/(|H|/|O|)、L は C^H の部分複体。この同定から指数上界 ord(x) | |H|·ord(t_*x) が証明でき（(Z--8-->Z) で鋭い）、exp(tor H_n(C_H)) | |H| は格子複体では偽（反例2件）。H(3,4)/M/G の Z/9 と Z/6 の差はゲージ因子 2/3 で、3 は軌道サイズ 8640 由来"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- "the norm map t: C_H -> C^H is diagonal in the orbit bases of a complex with an H-invariant basis permuted up to sign: t_k = diag(|H|/|O|) on the live orbits and 0 on the dead ones, its section is s_k = diag(|O|), and s t = t s = |H| in every degree because a dead orbit forces an even stabiliser, so |H| already kills the modulus part"
- "consequently the live-to-live block of the coinvariant differential and the invariant differential are related by a diagonal gauge: |O|*A[W][O] = |W|*dH[W][O] for every live W in degree k-1 and live O in degree k; when both matrices are square, det dH_k = (prod |O| / prod |W|) * det A_k"
- "the transfer is the orbit-size divisor: ker t_k is exactly the modulus part (Z/2)^#{dead orbits} and coker t_k is exactly (+)_{O live} Z/(|H|/|O|), which sharpens K2114/K2420's 'kernel and cokernel are annihilated by |H|' to an identification"
- "round 104's D and L are kernel and image of the transfer: 0 -> D -> C_H -> C^H -> Q -> 0 is exact with D = ker t and Q_k = (+)|H|/|O|, and L = C_H/D is a subcomplex of C^H, not only a quotient of C_H. D being a subcomplex proves that the dead-to-live block vanishes identically; the live-to-dead block does not, it is nonzero in 28 of 142 gated degrees, so the sequence does not split"
- "for a torsion class x of order m in H_n(C_H), m divides |H|*ord(t_* x), hence exp(tor H_n(C_H)) divides |H|*exp(tor H_n(C^H)); the bound is attained by C_2 acting trivially on (Z --8--> Z), where 8 = 2*4"
- "exp(tor H_n(C_H)) | |H| is not a fact about such complexes: C_2 acting trivially on (Z --4--> Z) gives Z/4 with 4 not dividing 2, and C_2 on (Z[C_2] --(2+t)--> Z[C_2]) gives Z/3 with 3 not dividing 2, where the module is free and t is the identity because every orbit has size |H|"
- "on H(3,4)/M/G degrees 5 and 4: A = [[-3,-1],[0,3]] with det -9 and dH = [[-3,-3],[0,2]] with det -6; orbit sizes are 2880,8640 above and 2880,12960 below, so prod|O|/prod|W| = 2/3 and -9*2/3 = -6. The Smith forms are (1,9) -> (1,6), so Z/9 versus Z/6 is the gauge factor and the 3 comes from the orbit size 8640 = 2^6*3^3*5"
- "on H(3,4)/delta/G the same degrees give A = [[-3,-1,0],[0,3,-2],[0,0,2]] with det -18 and dH = [[-3,-3,0],[0,2,-2],[0,0,5]] with det -30; sizes 2880,8640,12960 above and 2880,12960,5184 below give 5/3 and -18*5/3 = -30, Smith forms (1,1,18) -> (1,1,30)"
- "round 104's Ah is diag(|W|)*dH = diag(|O|)*A: the live-to-live block with its columns scaled by the orbit sizes, which is why its determinant was 2880*8640*(-9) = -223948800"
- "移送は軌道基底で対角で、成分は |H|/|O|（死んだ軌道は 0）。s t = t s = |H| が全次数で成り立つ"
- "不変微分と余不変微分は軌道サイズの対角ゲージで移り合う。核は modulus 部分、余核は ⊕Z/(|H|/|O|)、L は C^H の部分複体"
- "Z/9 と Z/6 の差はゲージ因子 2/3。3 は軌道サイズ 8640 由来"
- "指数上界 ord(x) | |H|·ord(t_*x) は証明でき、鋭い。exp(tor H_n(C_H)) | |H| は格子複体で偽（反例2件）"
relations:
- type: extends
  target: K2420
  note: "K2420 は q ∤ |H| で C^H ⊗ Z[1/q] ≅ C_H ⊗ Z[1/q] を示す。本項はその整係数版で、対角ゲージ |O|A = |W|d^H を成分ごとに与える。局所化はゲージの両辺で軌道サイズを可逆にする操作に対応する"
- type: depends_on
  target: K2114
  note: "移送対の定理（N: C_P -> C^P、kernel と cokernel は |P| で消える）。本項はその kernel と cokernel を次数ごとに同定する: ker = modulus 部分 (Z/2)^dead、coker = ⊕Z/(|H|/|O|)"
- type: related
  target: K2464
  note: "K2464 の 0 -> D -> C_H -> L -> 0 は無傷。本項は D = ker t、L = im t ⊆ C^H と同定し、C^H/L = ⊕Z/(|H|/|O|) を加える。D が部分複体であることから dead→live ブロックが恒等的に消える（測定ではなく証明）。live→dead ブロックは消えず 28 次数で非零なので分裂しない"
- type: related
  target: K2465
  note: "K2465 は不変微分の読みを確定し、18 行が exp(tor H_k(C_H)) | |H| を満たしつつ K2463 の仮定を破ると記録した。本項はその観測を格子複体の定理に格上げできないと示す（反例2件）。また K2465 が残した 18 行の |H| 上界は移送の定理（ord(x) | |H|·ord(t_*x)）からは出ない（m' > 1 のため）"
- type: related
  target: K2463
  note: "round 103 の条件つき定理の仮定は H_*(C^H) の捻れ無しで、これは t_* が捻れを殺すことに相当する。本項はその仮定を『格子複体であること』に弱められないと示す"
- type: related
  target: K2142
  note: "非初等捻れ Z/4, Z/9 の機構が未同定とされていた。本項は Z/9 対 Z/6 の差をゲージ因子として同定するが、Z/9 自体の導出ではない（Q の微分と連結準同型は未計算）"
- type: verifies
  target: K2138
  note: "ブロック形 d = [[A,0],[B,E]] の dead→live ブロックが 0 であることを、測定ではなく t が鎖写像であることの帰結として示す。live→dead ブロックは 28/142 次数で非零（測定）"
artifacts:
- path: research/experiments/w3q-transfer-gauge-20261216/gauge.py
  role: solver
  note: "疎な不変微分（参照セル読み、dense を確保しない）、全群を走査する stabiliser 和、ゲージ判定 gauge_scan（台の和集合だけを見る厳密版）、掃引（4盤×2面×全部分群）、Bareiss 行列式、抽象反例（自明作用・自由加群）。HOMOLOGY_LIMIT と DET_LIMIT で重い行を制限し、制限した事実と未検査次数を記録する"
- path: research/experiments/w3q-transfer-gauge-20261216/test_gauge.py
  role: verifier
  note: "統制17件。出荷述語 gauge_scan を直接駆動する成分ごとのゲージ等式、摂動を弾くこと（非零位置を1つ動かして違反1件を確認）、|O|≠|W| の位置が実在すること、疎読みと round 105 の dense 読みの一致（実装照合）、dead→live ブロック零、自明部分群でゲージが A=dH に潰れること、全群 stabiliser 和が |H|/|O| に一致、死んだ三角形の辺、Bareiss、Z/9→Z/6 と Z/18→Z/30 の型、反例2件（うち1件は倍数を列挙して像の位数を独立に計算）"
- path: research/experiments/w3q-transfer-gauge-20261216/output/gauge.json
  role: data
  note: "32行。ゲージ違反・移送違反・Cブロック違反・割り算違反・行列式違反、per_degree（pairs/checked/unequal_sizes/b_block_nonzero）、b_block_failures の次数、skipped_degrees、18行の H_*(C^H) と H_*(C_H/D)"
- path: research/experiments/w3q-transfer-gauge-20261216/README.md
  role: source
  note: "定理1（対角形と5行証明、s t = t s = |H|）、系2（完全列と D=ker t, L=im t, dead→live=0 の証明）、系3（ゲージ等式と行列式形）、『この等式は何であり何でないか』、定理4（指数上界と鋭さ）、反例2件、掃引と統制、限界"
- path: research/experiments/w3q-transfer-gauge-20261216/run.log
  role: log
  note: "掃引の実行ログ。行ごとの検査位置数・|O|≠|W| 数・B ブロック非零数・違反数・未検査次数"
- path: research/experiments/w3q-transfer-gauge-20261216/output/oc-deepseek.txt
  role: log
  note: "opencode（deepseek-v4.1-flash-free）による独立検算の記録。非自由作用・軌道サイズの異なる次数・死んだ辺の3例で主張1と主張2を再現"
- path: research/experiments/w3q-transfer-gauge-20261216/output/oc-muse.txt
  role: log
  note: "opencode（muse-ember-1.1-free）による反例探索の記録。自由加群の反例 Z[C_2] --(2+t)--> Z[C_2]（|H|=2 で Z/3）を提示"
---

# 移送は軌道サイズの対角写像である

## 命題

有限群 `H` が、`H` 不変な `Z` 基底を符号を除いて置換する鎖複体に作用するとする
（`H`-単体的複体の単体的鎖複体はこの場合にあたる）。`C_H = C ⊗_{ZH} Z`、`C^H` を固定鎖、
`t: C_H → C^H` をノルム写像 `[m] ↦ Σ_g g.m`、`s: C^H → C_H` をその断面とする。
次数 `k` の軌道 `O` の代表を `r_O`、固定部分群を `Stab_O` とし、`g.r_O = σ_O(g) r_O`
（`σ_O` は指標）と書く。`O` が生きた軌道とは `σ_O` が自明なこと。

`C_{H,k}` の自由部分の基底 `{[r_O] : O 生}` と `C^H_k` の基底 `{x_O : O 生}` に関して

```
t_k = diag(|Stab_O|) = diag(|H|/|O|)   （生きた軌道）
t_k = 0                                （死んだ軌道）
s_k = diag(|O|)                        （生きた軌道）
s t = t s = |H|·id                     （全次数）
```

死んだ軌道では `s t = 0` だが `|H| = 0` でもある（死んだ軌道は位数 2 の向き反転を
固定部分群に持つので `2 | |H|`）。よって両辺は一致する。
とくに、生きた `W`（次数 `k-1`）と生きた `O`（次数 `k`）に対して

```
|O|·A[W][O] = |W|·d^H[W][O]
```

（`A` は `C_H` の微分の live→live ブロックを代表で読んだもの。余不変微分全体は死んだ軌道に
`Z/2` を持つ `[[A,0],[B,E]]` で、`d^H` は不変鎖基底での不変微分）。両者が正方の次数では

```
det d^H_k = (Π_{O∈live_k}|O| / Π_{W∈live_{k-1}}|W|)·det A_k .
```

## 証明

`t` はノルムが誘導するので `t([r_O]) = Σ_g g.r_O`。细胞基底で展開すると `c = h r_O` の
係数は `Σ_{g: g r_O = c} σ(g,r_O)` で、`g = h x`（`x ∈ Stab_O`）と書けば
`σ(h,r_O)·Σ_x σ(x,r_O)`。内側の和は指標が自明なら `|Stab_O|`、そうでなければ `0`。
よって生きた `O` で `t([r_O]) = |Stab_O|·x_O`、死んだ `O` で `0`。
`s(x_O) = Σ_c x_O(c)[c]` で、余不変の関係 `[c] = σ(h,r_O)[r_O]` と `x_O(c) = σ(h,r_O)`
から積が `1` になり `s(x_O) = |O|[r_O]`。`|Stab_O|·|O| = |H|`。∎

## 系（完全列と K2464 の D, L の正体）

`t` は鎖写像なので `D := ker t` は部分複体、`im t` は部分複体で

```
0 → D → C_H →^t C^H →^π Q → 0        （完全）
D_k = (Z/2)^{死んだ軌道数},  Q_k = ⊕_{O 生} Z/(|H|/|O|),  C_H/D ≅ im t ⊆ C^H
```

`D` は K2464 の modulus 部分そのもので、`L` は `C^H` の部分複体である（K2464 は `C_H`
の商としか言えなかった）。`D` が部分複体であることから、死んだ軌道の列は死んだ行にしか
出られない。すなわち K2138 の dead→live ブロックは恒等的に 0（測定ではなく証明）。
逆向きの live→dead ブロックは消えない: 142 次数のうち 28 次数で非零。よって `C_H` は
本当に上半三角 `[[A,0],[B,E]]` で、`0 → D → C_H → L → 0` は分裂せず、
`H_n(C_H) = H_n(L) ⊕ H_n(D)` も成り立たない。

## この等式は何であり何でないか

`t d_H = d^H t` を 2 通りの正規化で書いたものである。`t` が鎖写像なのはノルムの自然性に
よる。差は基底の正規化（余不変は `[r_O]`、不変は `x_O(r_O) = 1`）だけなので、正規化を
変えると同じ定理は `Ah = diag(|W|)·d^H` と読める（K2464/K2465 の行列そのもの）。
したがって基底に依らない中身は `t` の対角形と `ker t = D`、`coker t = ⊕Z/(|H|/|O|)`、
`L ≅ im t` の同定であり、291,440 の成分検査はその実装照合であって予想の証拠ではない。
行列式ゲートも同じ次数の成分等式の言い換えで、独立の事実ではない。

## 盤の上の数値

`H(3,4)/M/G`、次数5→4（上の軌道サイズ `2880, 8640`、下 `2880, 12960`）:

```
A  = [[-3,-1],[0,3]]   det -9   H_4(C_H) = Z/9
dH = [[-3,-3],[0,2]]   det -6   H_4(C^H) = Z/6
Π|O|/Π|W| = (2880·8640)/(2880·12960) = 2/3,  -9·2/3 = -6
Smith 形 (1,9) → (1,6)。3 は軌道サイズ 8640 = 2^6·3^3·5 が成分 A[0][1] = -1 を -3 に変える形で入る
Q_4 = Z/18 ⊕ Z/4 で、その 3-部分は Z/9
```

`H(3,4)/delta/G`、同じ次数（上 `2880, 8640, 12960`、下 `2880, 12960, 5184`）:

```
A  = [[-3,-1,0],[0,3,-2],[0,0,2]]  det -18   H_4(C_H) = Z/18
dH = [[-3,-3,0],[0,2,-2],[0,0,5]]  det -30   H_4(C^H) = Z/30
Π|O|/Π|W| = 5/3,  -18·5/3 = -30,   Smith 形 (1,1,18) → (1,1,30)
```

K2464 の `Ah` は `diag(|W|)·d^H = diag(|O|)·A`、つまり live→live ブロックの列を
軌道サイズでスケールした行列で、`det Ah = 2880·8640·(-9) = -223948800` はその行列式。

## 指数上界（証明でき、鋭い）と、格子複体では偽の上界

`x ∈ H_n(C_H)` の捻れ類の位数を `m`、`t_*(x)` の位数を `m'`（`t_*x = 0` なら `m' = 1`）
とすると `m | |H|·m'`。証明は `s t = |H|` から `|H|x = s_*t_*(x)`、よって
`m'·|H|x = s_*(m'·t_*x) = 0`。したがって
`exp(tor H_n(C_H)) | |H|·exp(tor H_n(C^H))`。

鋭い: `C_2` が `(Z --8--> Z)` に自明に作用すると `H_0 = Z/8`、`t_* = ×2` で像は `Z/4`、
`m/m' = 2 = |H|`。

一方 `exp(tor H_n(C_H)) | |H|` は格子複体の定理ではない:

| 例 | `|H|` | 捻れ | `exp | |H|` |
| --- | --- | --- | --- |
| `C_2` 自明作用 on `(Z --4--> Z)` | 2 | `Z/4` | 偽（`4 ∤ 2`） |
| `C_2` on `(Z[C_2] --(2+t)--> Z[C_2])` | 2 | `Z/3` | 偽（`3 ∤ 2`） |

第2の反例では加群が自由で固定点が無いので全軌道サイズが `|H|`、`t = id`、`t_*` は同型。
移送は何も言わず、指数上界は移送からは出ない。盤の上では最大不変因子 30 に対して
`|H| = 51840 = 2^7·3^4·5` で 1728 倍緩く、締まっているのは `doily/Sylow5`（`|H| = 5`、
指数ちょうど 5）だけ。

## 対象範囲と限界

- 定理1・系・`dead→live = 0`・指数上界は一般の証明。数値（行列・Smith 形・`Q` の成分・
  `B` ブロック）は 4 盤 2 面 全部分群 32 行の有限計算。
- ゲージ等式の掃引は 184 次数のうち 142 次数を検査（残り 42 次数は片側に生きた軌道が
  無く、検査対象が存在しないので `skipped_degrees` として記録）。密な位置 152,289,157、
  検査位置（どちらかが非零）291,440（うち `|O| ≠ |W|` は 3,013）。ゲージ違反 0、
  移送違反 0、dead→live 違反 0、割り算違反 0、行列式違反 0、`B` 非零 28 次数（報告）。
  台の和集合だけを見るのは厳密（両辺は片方が消えるともう片方も消える）。
- `Q` の微分と連結準同型は未計算。したがって `H_4(C_H) = Z/9` の `Z/9` は
  「3 がどこから来られるか」を同定しただけで、導出ではない。
- ゲージは `Z` 上の同型ではない。`C^H` と `C_H` は別の複体のままで、捻れ型も別のまま。
  `p | |H|` で `H_*(C^H)` に入る `|H|`-捻れは未着手。
- `B ≠ 0` は測定（28 次数）。`Z/2` 係数なので `|O| B = 0` は偶数サイズの軌道で自動的に
  成り立ち、`B` の消滅は `s` が鎖写像であることからは出ない。
