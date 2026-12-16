---
id: K2487
title: "4 盤とその補グラフの臨界群を厳密に決定し、等スペクトルな W(3,3) と Q(4,3)（どちらも srg(40,12,2,4)、|K|=2^81·5^23、exponent 160、5-part (Z/5)^23）が 2-part で分かれることを見つけた — 2 は両方の固有値を割るので Ducey らのパラメータ定理が届かない唯一の素数。doily の Γ は KG(6,2) として (Z/5)^3+Z/15+(Z/45)^4、GQ(2,4) の Γ̄ は Schläfli として 2-part (Z/2)^14+(Z/8)^6 で、どちらも公表値の独立再現。臨界群は Δ の homotopy 不変量ではない（C_5 と C_6 はどちらも円で Z/5 と Z/6）ので、Betti・torsion・カップ積・等変分解のどれからも出ない"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- the critical groups of the four cap-complex boards and their complements
- W(3,3) and Q(4,3) are isospectral with different 2-primary critical groups
- the sandpile group is not a homotopy invariant of the cap complex
- the doily cap complex is torsion free but its point graph's critical group has order 3^9 5^8
- the collineation action is rank 3, not 2-transitive
- 4 盤の臨界群
- 等スペクトルな W(3,3) と Q(4,3) の 2-part の相違
- サンドパイル群はホモトピー不変量ではない
relations:
- type: related
  target: K2486
  note: "本項の 9 行 × 25 素数の表は K2486 の等式の検査データ。K2486 が等式と証明、本項が値・等スペクトル対・先行研究の再現と分離"
- type: verifies
  target: K2011
  note: "doily の Δ の整ホモロジー (1,0,10,0,0) を本ラウンドの Smith 標準形（最小絶対値ピボット）で独立に再計算して一致。全次数で torsion が空であることも確かめた。本項の分離主張の片側（Δ 側に torsion がない）の根拠"
- type: related
  target: K2484
  note: "第 113 ラウンドは等変マッチングが等サイズ対しか消せないことを示して等変 Morse の道を塞いだ。本項は Morse ではなく Laplacian の Smith 標準形で、H_* を経由しない不変量を足す。同じ『corpus の道具では届かない』だが理由が違う"
- type: related
  target: K2481
  note: "K2481 は Δ の欠陥 cap のスペクトル（サイズ別に単一軌道）を与える。本項は同じ 4 盤の点グラフ側で、Δ の面ではなく 1-骨格の臨界群を測る。対象が違うので依存しない"
artifacts:
- path: research/experiments/w3q-sandpile-20261216/sandpile.py
  role: solver
  note: "snf（最小絶対値ピボット + 順列再試行 + 段数上限）、det_bareiss、nullity_mod_p、critical_group、srg_parameters、srg_eigenvalues、srg_multiplicities、annihilates_spectrum、pair_orbits、factorise"
- path: research/experiments/w3q-sandpile-20261216/run.py
  role: solver
  note: "4 盤 × 2 グラフ + 等スペクトル対（W(3,3)/Q(4,3)）のドライバ。ゲートは det・スペクトル・消滅多項式・余因子・削除頂点の Smith 一致・等式・公表値の再現・2-part の相違"
- path: research/experiments/w3q-sandpile-20261216/output/sandpile.json
  role: data
  note: "canonical JSON、時刻を含めず 2 回連続実行で byte 一致。9 グラフの不変因子・位数・因子分解・support prime・25 素数の等式表・軌道サイズ・等スペクトル対の比較"
- path: research/experiments/w3q-sandpile-20261216/test_sandpile.py
  role: verifier
  note: "35 テスト。C_n = Z/n、K_n = (Z/n)^{n-2}、木は自明、蝶ネクタイは Z/3×Z/3、連結でないグラフの拒否、P5 での正則形の失敗、C_5/C_6 の分離、公表値 2 件の再現、等スペクトル対の 2-part、exponent = θ1θ2、最小盤でのパイプライン再実行"
- path: research/experiments/w3q-sandpile-20261216/mutate.py
  role: verifier
  note: "14 mutation、14 捕捉。PYTHONDONTWRITEBYTECODE=1 と per-mutant timeout"
- path: research/experiments/w3q-sandpile-20261216/README.md
  role: proof
  note: "定理・9 行の表・等スペクトル対・公表値の再現・分離・ゲート・性能測定・限界・監査・参考文献"
- path: research/experiments/w3q-sandpile-20261216/output/oc-deepseek.txt
  role: prose
  note: "deepseek-v4.1-flash-free の監査。8 盤で exponent = θ1θ2 が成立すること、4 盤をまとめた文献は見当たらないこと、Lorenzini/Brouwer–van Maldeghem 等の参照"
- path: research/experiments/w3q-sandpile-20261216/output/oc-muse.txt
  role: prose
  note: "muse-ember-1.1-free の監査。証明の 2 つの誤り、定義の誤り、C_4 の型不一致、Ducey らの Example 3.6 と KG(6,2) の同定、Q(4,3) を次に測るべきという提案（本項で実施）"
---

# 計算

9 個のグラフ（4 盤の共線・非共線 + 等スペクトル対の Q(4,3)）の臨界群 `K = coker(L')` を
厳密に決めた。`n ≤ 45`、整数の Smith 標準形。

| 盤 | グラフ | n | k | λ | μ | \|K\| | 因子分解 |
|---|---|---|---|---|---|---|---|
| doily | 共線 | 15 | 6 | 1 | 3 | 7,688,671,875 | 3^9 5^8 |
| doily | 非共線 | 15 | 8 | 4 | 4 | 518,400,000,000 | 2^14 3^4 5^8 |
| GQ(2,4) | 共線 | 27 | 10 | 1 | 5 | 5,129,015,115,539,641,837,921,875 | 3^43 5^6 |
| GQ(2,4) | 非共線 | 27 | 16 | 10 | 8 | 1,409,852,939,643,675,077,467,378,286,592 | 2^32 3^43 |
| W(3,3) | 共線 | 40 | 12 | 2 | 4 | 2^81 5^23 | |
| W(3,3) | 非共線 | 40 | 27 | 18 | 18 | 2^66 3^39 5^23 | |
| Q(4,3) | 共線 | 40 | 12 | 2 | 4 | 2^81 5^23 | |
| H(3,4) | 共線 | 45 | 12 | 3 | 3 | 3^62 5^23 | |
| H(3,4) | 非共線 | 45 | 32 | 22 | 24 | 2^64 3^62 5^23 | |

非自明な不変因子（残りは 1）:

```
doily   共線 : 5 x3, 15, 45 x4
doily   非共線: 2 x2, 10 x4, 60 x4
GQ(2,4) 共線 : 9 x13, 45, 135 x5
GQ(2,4) 非共線: 2, 18 x13, 72, 216 x5
W(3,3)  共線 : 10 x8, 40, 160 x14
W(3,3)  非共線: 3 x6, 30 x8, 60, 240 x4, 720 x10
Q(4,3)  共線 : 2 x6, 10 x8, 40, 80 x6, 160 x8
H(3,4)  共線 : 3 x6, 15 x4, 45 x5, 135 x14
H(3,4)  非共線: 2, 6 x6, 30 x3, 60, 180 x5, 1080 x14
```

# 本項の増分: 等スペクトル対 W(3,3) と Q(4,3)

`Q(4,3)` は `W(3,3)` の双対 quadrangular なので、その点グラフは `W(3,3)` の**直線**グラフ
（corpus が `ladj` として保持しているもの）。両方とも `srg(40,12,2,4)` で、スペクトルも最小
多項式も `|K|` も一致する。

| | W(3,3) | Q(4,3) |
|---|---|---|
| Laplacian スペクトル | `0, 10^24, 16^15` | 同じ |
| \|K\| | `2^81 5^23` | `2^81 5^23` |
| exponent | `160` | `160` |
| 不変因子 | `10 x8, 40, 160 x14` | `2 x6, 10 x8, 40, 80 x6, 160 x8` |
| 5-part | `(Z/5)^23` | `(Z/5)^23` |
| 2-part | `(Z/2)^8 + Z/8 + (Z/32)^14` | `(Z/2)^14 + Z/8 + (Z/16)^6 + (Z/32)^8` |

位数はパラメータで強制され（Kirchhoff とスペクトル）、exponent も強制され（Hung–Yuen:
exponent = `θ1θ2 = 160`）、5-part も強制される（5 は一方の固有値だけを割る = Ducey らの
Theorem 3.1 の範囲）。**2 は両方の固有値を割るのでその定理の範囲外で、そこで 2 つのグラフが
分かれる。** つまり「臨界群は SRG のパラメータで決まる」という最も強い形の予想の反例が、
パラメータでは区別できない 2 つの古典幾何の間にある。

主張は「この 2 グラフの測定」に留める。等スペクトルな SRG の任意の対がある素数で分かれるかは
主張しない。

# 公表値の再現（本項の値ではない）

- **doily の共線グラフは `KG(6,2)`**（点 = 6 集合の duad、共線 = 交わらない）。Ducey–Hill–Sin の
  `(Z/5)^3 + Z/15 + (Z/45)^4` がそのまま出る。
- **GQ(2,4) の非共線グラフは Schläfli グラフ `srg(27,16,10,8)`** で、2-part
  `(Z/2)^14 + (Z/8)^6` は Ducey–Duncan–Engelbrecht の Example 3.6 と一致する（全体はこの 2-part
  に奇数部 `9 x13, 9, 27 x5` を掛けたもの）。

どちらもキャリブレーションせずに一致した独立再現で、テストで固定してある。

# 分離: 臨界群は homotopy 不変量ではない

`Δ` は非共線グラフの clique 複体なので、`Δ` の 1-骨格はそのグラフであり、臨界群は `Δ` の関数。
しかし homotopy 型の関数ではない: `C_5` と `C_6` は連結で、どちらも自分の 1-骨格の clique 複体
（つまり `Δ` 自身）で、どちらも円（`H_* = (1,1)`）だが `K` は `Z/5` と `Z/6`。
（`C_4` は corpus の規約では使えない: `C_4` の補グラフは 2 個の互いに素な辺で、`Δ(C_4)` は円に
ならない。初稿はここを取り違えていた。）

この盤での最も鋭い実例: doily の `Δ` は整ホモロジー `(1,0,10,0,0)` で torsion を持たない
（K2011、本ラウンドで独立に再導出）が、その点グラフの臨界群は位数 `3^9 5^8`。Betti 数も
torsion もカップ積も等変分解も、これを「見ない」。

# 作用は rank 3 で 2 重推移ではない

実測: 4 盤すべてで順序対の軌道は 2 個、非順序対の軌道も 2 個。共線対・非共線対それぞれに推移的
だが 2 重推移でも 2 重均質でもない。2 重推移を仮定すると標準加群が既約で「p ねじれの本数は 0 か
n-1」という 2 分法が出るが、データが仮説を否定した。代わりに残るのが K2486 の等式。

# ゲート

1. `|K|` = 簡約 Laplacian の行列式（Bareiss、Smith 標準形を通さない）。
2. `|K|` = `(k-r)^{m_r}(k-s)^{m_s}/n`（重複度はトレースの 2 式から）。
3. `(A-kI)(A-rI)(A-sI) = 0` を整数行列の恒等式として確認。
4. 全余因子 = `tau`（`n ≤ 27` は全頂点、広い盤は 5 頂点の固定標本。Bareiss の成分が行列式の
   大きさまで育つため）。
5. `n ≤ 27` で削除頂点を変えても Smith 標準形が同じ。
6. K2486 の等式を 97 以下の 25 素数で。doily の `Δ` の整ホモロジー再導出。exponent = `θ1θ2` が
   9 行すべてで成立。公表値 2 件の再現。等スペクトル対の 2-part の相違。

負の対照: 非正則グラフ（道 P5）で `nullity_p(A-2I)` を使うと 5 以上の全素数で不一致、非連結
グラフは拒否、`C_5` と `C_6` は一致しない。

# 道具

最小絶対値ピボットの Smith 標準形。`integral.smith` は `GQ(2,4)` の 26×26 簡約 Laplacian を
90 秒で終えず、本実装は同じ行列を 0.002 秒、45×45 を 0.2 秒で終える。ピボット順依存は残り、
`H(3,4)` の 1 余因子は自然順で停止しない。行・列の置換は Smith 標準形を変えないので、段数上限
と決定論的な置換再試行で回避し、2 通りの順序の一致と `|det|` の一致を要求する。
**幅 216 や 6844 で安くなったという主張ではない。**

# 限界

- 評価は Smith 標準形から。K2486 は個数だけを与える。
- `Δ` の torsion や `M` については何も言わない。臨界群は 1-骨格の不変量で、`H_*(Δ)` の精密化
  ではない。
- 等スペクトル対の相違は 1 組の測定。一般の等スペクトル SRG 対が必ずどこかの素数で分かれるかは
  主張しない。
- 不変因子が「少数の値の大きな重複」になる理由は本項では証明しない（`p` が一方の固有値だけを
  割るときの局所冪等分解が標準的な説明）。
- 先行研究は本ラウンドで再現した 2 件と、監査が挙げた文献（Lorenzini 2008、
  Brouwer–van Eijl 1992、Ducey ら 2021、Hung–Yuen 2022）に限る。
  「4 盤をまとめた文献は見当たらない」は deepseek 監査の所見で、本項もその範囲でしか主張しない。
