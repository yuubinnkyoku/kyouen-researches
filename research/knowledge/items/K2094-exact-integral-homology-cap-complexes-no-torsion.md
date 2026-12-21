---
id: K2094
title: "cap 複体 6 個（doily・GQ(2,4)・W(3,3) の Δ と M）を Morse 圧縮 + Smith 標準形で整数係数に対角化すると torsion は 1 つも現れない。M(W(3,3)) は 39,964 面が 1,132 critical cells に圧縮され H_* = Z（0,2,4,6 次）、Δ(W(3,3)) は H_3 = Z^89, H_4 = Z, H_6 = Z。第 2 の acyclic matching でも群は動かない"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "exact integral homology of the cap complexes, with no torsion anywhere"
- "H_*(M(W(3,3));Z) is Z in degrees 0, 2, 4, 6"
- "the Smith normal form of the Morse differential of M(W(3,3)) has no invariant factor above 1"
- "cap 複体の整数 homology に torsion はない"
- "M(W(3,3)) の H_* は CP³ のもの"
relations:
- type: depends_on
  target: K2011
  note: "Morse 圧縮（critical cells と圧縮複体）。本項は圧縮された differential を rank でなく Smith 標準形で読む"
- type: depends_on
  target: K2010
  note: "圧縮 differential の Schur 符号。本項の SNF はその符号で作った differential を入力にする（d² = 0 を毎行で再確認）"
- type: depends_on
  target: K2062
  note: "M(W(3,3)) の向き付け可能性と基本類 [M]。H_6 = Z の解釈に使う"
- type: related
  target: K2091
  note: "同じ SNF をリンク 37,084 個に使った版。本項は盤自身（39,964 面）と Δ（40,054 面）に使う。リンク側の素数上限の解消は K2091 が持つ"
- type: related
  target: K2033
  note: "M の f-vector (40,540,3240,9360,13824,10080,2880) と mod 2 環。本項の層別 face 数と critical 数はその f-vector に整合する"
- type: related
  target: K2061
  note: "p ≤ 97 の torsion scan。本項は素数走査を捨て、同じ盤を整数で確定させる"
artifacts:
- path: research/experiments/w33-cp3-homotopy-20261211/cp3.py
  role: solver
  note: "r66 の compression.py と r77 の exact.py を読み込み、exact_model（SNF 1 回で rank と torsion を同時に返す）、mod2_betti、masks_from_facets、simplicial_homology（空 matching で制御用）、model_digest を持つ"
- path: research/experiments/w33-cp3-homotopy-20261211/run.py
  role: solver
  note: "制御 5 個（circle・S²・3×3 grid torus・RP²・RP²∨S¹、期待値は手計算）と 6 行（doily・GQ(2,4)・W(3,3) の Δ と M）を計算し、H(3,4) を予算外として理由つきで記録。第 2 の matching（augment_budget=0, seed=11）が第 1 と一致したら失敗させる"
- path: research/experiments/w33-cp3-homotopy-20261211/output/cp3.json
  role: data
  note: "6 行すべて torsion 空。W(3,3)/M は faces 39964・critical [1,0,48,205,396,359,123]・H_* = Z(0,2,4,6)・第 2 matching は critical [1,0,50,236,467,432,154] で同じ群。W(3,3)/Δ は critical [1,0,43,297,405,354,116]・H_3=Z^89, H_4=Z, H_6=Z。各行に `invariant_factors`（W(3,3)/M は 564 個、すべて 1）と `d2_residual`（全行 0）を残すので、torsion の不在は artifact だけで監査できる。`inputs` 節は π₁・次数・位相多様体性を出所つきで入力として分離し、`cp3` 節の `critical_1_cells = 0` が π₁ = 1 の別経路になる。sha256 b605915d475b53a43ee4745abbc80aaaeb2d32411463c2af3b4ff3866c1a8cc4"
- path: research/experiments/w33-cp3-homotopy-20261211/test_cp3.py
  role: verifier
  note: "24 tests。SNF の 5 例、手計算の制御 5 個（torus は辺多重度が全て 2 であることを先に検査）、RP² の Z/2、第 2 matching の非自明性、artifact hash の pin、round 77 の壊れた torus fixture を固定する test"
---

# 命題

`Δ` と `M` のうち圧縮後の行列が予算内に収まる 6 個を、Morse 圧縮した
differential の **Smith 標準形**で対角化した。結果は次のとおりで、**どの行にも
torsion は現れない**。

| 複体 | 面 | critical | `H_*` |
|:--|--:|--:|:--|
| doily / Δ | 191 | 11 | `Z`, 0, `Z^10` |
| doily / M | 171 | 11 | `Z`, `Z^10` |
| GQ(2,4) / Δ | 2,763 | 55 | `Z`, 0, 0, 0, `Z^26` |
| GQ(2,4) / M | 2,547 | 205 | `Z`, 0, 0, `Z^190` |
| W(3,3) / Δ | 40,054 | 1,216 | `Z`, 0, 0, `Z^89`, `Z`, 0, `Z` |
| W(3,3) / M | 39,964 | 1,132 | `Z`, 0, `Z`, 0, `Z`, 0, `Z` |

`W(3,3)/M` の最大ブロックは `D_4` の 396×205、`D_5` の 359×396 で、SNF は全体で
1 分弱（マシン依存）。**`H_*(M(W(3,3));Z)` は 0,2,4,6 次に `Z` を持ち、他は 0、torsion なし**で
ある。これは `H_*(CP^3;Z)` と同じ群であり、K2095 の入力になる。

# なぜ rank では足りないか

`β_i(F_p) = β_i(Z) + t_i(p) + t_{i-1}(p)` なので、`Z` の直和因子と素数 `p` の
torsion は `F_p` の rank では区別できない。K2011 と K2061 は `p ≤ 11`（後に
`p ≤ 97`）で走査し、K2011 は rank over Q も計算したが、**有限個の素数で走査する
限り「大きい素数は残る」**。本項は rank ではなく不変因子そのものを読むので、
素数上限は存在しない。実際 `W(3,3)/M` の differential は 6 本 D₁…D₆ で、非零なのは
D₃…D₆ の 4 本（rank 47・158・237・122）、その 564 個の不変因子はすべて
1 で、1 より大きいものは 1 つもない。

# Gates

各 6 行について、次をすべて満たさなければ artifact に書かない。

1. critical vector が K2011 の記録と一致する（同じ matching を圧縮していること）。
2. 圧縮 differential が `d² = 0` を満たす（残差は各 row に `d2_residual` として残す）。
3. `Σ(-1)^i f_i = Σ(-1)^i β_i`。
4. mod 2 Betti が K1900 の値と一致する。
5. SNF から出た rank が K2011 の Betti vector と一致する。**これは独立な検査ではない。**
   不変因子の個数は定義上その行列の rank であり、比較先の `EXPECTED_BETTI` は
   `EXPECTED_BETTI_F2` と 4 board × 2 side の全行で要素ごとに一致する。つまり 4 と
   同じ数を突き合わせているだけで、torsion の不在を別経路から確かめてはいない。
   この round で独立なのは**手計算の制御 5 個**と**第 2 の acyclic matching** の 2 つ。
   ただし f-vector と critical vector の gate は `morse.py` 側が `assert` なので
   `python -O` で消える。そこで `cp3.py` の `check_faces` が f-vector・facet の頂点数・
   maximum cap census を `raise` で言い直している（最大 cap の枚数が変われば別の複体を
   対角化したことになるため）。

# 独立な matching

`M(W(3,3))` を **別の acyclic matching**（`augment_budget=0`, `rng_seed=11`）で
圧縮し直すと critical vector は `[1,0,50,236,467,432,154]` に変わるが、不変因子は
動かない。2 つの matching が一致した場合は driver が失敗するので、この検査は
空回りしない。

# 制御

期待値は実行結果からではなく手計算から置いた。`circle`（`Z`, `Z`）、`S²`
（`Z`, 0, `Z`）、3×3 grid torus（`Z`, `Z²`, `Z`）、`RP²`（`H_1 = Z/2`）、
`RP²∨S¹`（`H_1 = Z ⊕ Z/2`）。torsion を出す 2 つが通るので、同じ pipeline が
39,964 面に対して「torsion なし」と言うことに意味がある。制御は matching を
使わない（空 matching = 単体境界）ので、SNF と組み立てだけを検査する。

# 限界

- `H(3,4)` の 2 行は SNF の予算外（圧縮ブロックが 5,310×2,334、K2011 で rank
  だけで 1 分近い）。ただし **mod 2 Betti がすでに `CP³` と違う**（Δ が
  `(1,0,0,0,387,24,1,0,0)`、M が `(1,0,0,1796,0,0,0,0,0)`）。これは mod 2 の値なので
  自由 rank の**上界**であり、`β_Z ≤ β_F2` から `β₂(Δ) ≤ 0 < 1 = β₂(CP³)`、
  `β₂(M) ≤ 0 < 1` が出る。等号ではなく不等式で除外が正当化される。
- torsion の不存在は素数上限つきの走査ではなく厳密な不変因子の計算である。一方
  これは**有限計算**であって、任意の `q` についての定理ではない。

# 副産物: K2091 の torus 制御の修正

K2091 の `test_torus` は 14 枚の三角形のうち 1 枚が重複し、1 本の辺が 4 枚の
三角形に含まれていた。**閉曲面ですらなく**、期待値も実行結果から写していた。
3×3 grid torus（9 点・27 辺・18 三角形、すべての辺がちょうど 2 枚）に置き換え、
`H_* = Z, Z², Z` を要求する形に直した。`test_cp3.py` は旧 fixture が閉曲面で
ないことを固定するので、同じものが torus の名前で戻ることはない。
