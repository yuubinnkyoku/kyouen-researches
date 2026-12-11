---
id: K2116
title: "固定複体の鏡 — 符号付き作用の不変部分は死んだ軌道を捨て、余不変部分は Z/2 に変える。両者のホモロジーは有理的に一致し（階数対称）、0 次の torsion は軌道グラフの重み付き接続行列の余核として説明できる"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- "C^H has one free generator per live orbit, C_H has a free generator per live orbit and a Z/2 per dead orbit"
- "rank H_k(C_H) equals rank H_k(C^H) because averaging is an isomorphism over Q"
- "the degree-0 torsion of the fixed complex is the cokernel torsion of a weighted incidence matrix whose column entries are signed orbit-edge counts"
- "C^H は生存軌道ごとに Z、C_H は生存軌道ごとに Z・死んだ軌道ごとに Z/2"
- "階数対称: rank H_k(C_H) = rank H_k(C^H)"
- "0 次 torsion は重み付き接続行列の余核"
relations:
- type: depends_on
  target: K2112
  note: "C^H = Hom_{ZH}(Z,C)、符号付き作用 g.s = sign(g,s) g s、生存/死んだ軌道の判定は round 85 の方式。本項はその鏡と、そこから出る 0 次の構造"
- type: related
  target: K2113
  note: "round 85 が C^G の torsion を報告した。本項はその出所を 0 次について特定する（重み付き接続行列）"
artifacts:
- path: research/experiments/w3q-coinvariant-lattice-20261211/quotient.py
  role: solver
  note: "軌道・生存判定（固定群の直接検査と全群不動点の二経路）・不変鎖・重み付き接続行列・整数 Smith 標準形・F_2 階数・ホモロジー計算。round 84–86 のコードは盤のセル模型以外に輸入しない"
- path: research/experiments/w3q-coinvariant-lattice-20261211/test_quotient.py
  role: verifier
  note: "20 テスト。1 点固定の辺（死んだ軌道）で不変鎖が消えること、位数 3 の回転で 3 辺の係数が全部同じにはならないこと、doily/Sylow3 の 0 次 torsion が d_1^H だけで Z/3 になること"
---

# 命題

`H` を有限群、`C` を有限単体的複体の整セル鎖複体とし、`C` は**符号付き**作用
`g∘s = sign(g,s)·g s` で `H`-加群とする（`d` が同変になる唯一の作用）。軌道 `O` の
固定群 `K` に、`s` の頂点集合の置換として奇な要素があるとき `O` を**死んだ**軌道、
そうでないとき**生存**軌道という。

**A（加群構造）.** `C^H_k ≅ Z^{♯生存}`、`C_H,k ≅ Z^{♯生存} ⊕ (Z/2)^{♯死}`。

*証明.* テンソル関係は `sign(h,s)[h s] = [s]`。生存軌道では一貫した符号関数
`coeff(s)`（`coeff(ref)=1`、`coeff(gs)=sign(g,s)coeff(s)`）が存在し、不変鎖は
`x_O = Σ_c coeff(c)c` で、`(C_k)^H` は各生存軌道で階数 1 なので `Z`。死んだ軌道では
`h∘s = −s` かつ `h∘s = s` となり `2s = 0`、符号は意味を失うので生成元は位数 2。
死んだ軌道に不変鎖は存在しない（`coeff` が矛盾する）。∎

**B（階数対称）.** `|H|` が係数体で可逆なら平均写像
`x⊗1 ↦ (1/|H|)Σ_h h.x` は `(C_k)_H → C_k^H` の同型。したがって
`rank H_k(C_H) = rank H_k(C^H)`（すべての `k`）。有理的には両者は一致し、差は
すべて torsion である。

**C（0 次の欠損）.** 生存 1-軌道 `O` の代表辺 `e={u,v}` に対し `d(x_O)` の非零成分は
高々 2 個で、頂点軌道 `W` 上の成分は「`O` の辺のうち参照頂点に接するものの符号付き
個数」である。したがって `d_1^H` は軌道グラフの**重み付き**接続行列で、成分は
軌道サイズの比ではなく「参照頂点に接する軌道内の辺の個数」であり、1 を超えうる
（実測で最大 32）。死んだ 1-軌道は両端点が同一頂点軌道に入る
ので列は 0 になる。余核 `H_0(C^H)` はこの行列の torsion を持ちうる。

*証明.* `d(x_O)` は不変鎖なので、生存な標的軌道 `W` 上では `x_W` の倍数であり、
その倍数は参照セルでの値に等しい（`x_W` はそこで 1）。参照セルは `O` の辺の端点に
なる頂点なので、寄与する行は高々 2。死んだ 1-軌道では `K` が両端点を入れ替えるので
`|K_u|=|K_v|`、2 つの寄与が同じ行で打ち消える。∎

# 反例を作らないための注意

* 無符号の「幾何学的商」`C/H`（代表の面を係数 `+1` で足す）は `C_H` ではない。
  代表の取り替えで差が出るので**複体にならない**ことがあり（32 行中 23 行で `d²≠0`、
  `H(3,4)/Δ` の Sylow 5 で `d²=36564`）、複体になる 9 行でも階数対称を 5 行で破る
  （doily/全体群で `b_2(C/H)=1` 対 `b_2(C^G)=0`）。死んだ軌道を `Z/2` にすることが
  階数対称の必要十分な中身である。
* 「全軌道が生存なら `C/H` は複体」は本 round の 32 行では**空虚**（全軌道生存の行が
  1 行もない）。証拠として数えない。

# 有限計算で確認したこと

* 24 行（Sylow 部分群）すべてで `d_1^H` の列の非零成分は高々 2（`widest_column_max=2`）。
* 成分の絶対値は 1 から 32 まで現れる（`H(3,4)` の Sylow 2 で 32）。これは「重み」が
  実際に 1 でないことの直接の証拠。
* 独立に組み直した `d_1^H` の余核 torsion は round 86 の固定した `H_0` torsion と
  24 行すべてで一致する（K2117）。

# 範囲

A・B・C は任意の有限単体的複体と有限群についての命題である。有限計算は上の
8 複体 32 行に限る。`C_H` のホモロジーそのもの（生存部分の微分に標的側の符号を
入れること）は本 round では完成していない。そこは開いている。
