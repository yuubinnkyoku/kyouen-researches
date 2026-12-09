---
id: K2010
title: "Morse 圧縮 — acyclic matching は複体を Morse 複体へ圧縮し、微分は V-path DAG の逆位相スイープで厳密に計算できる。1 ステップの符号は Schur 補因子 −[f:x][f:pair(f)] で、下向き incidence だけの積は d²=0 を破る"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- Morse compression of the cap complex
- computing the Morse differential by a reverse-topological sweep
- the sign of the Morse differential is the Schur factor
- naive V-path sign fails d squared equals zero
- V-path digraph is acyclic iff the matching is
- モース圧縮
- Morse 微分の符号
relations:
- type: depends_on
  target: K1990
  note: "matching・V-path・acyclic・critical の定義と、critical 数のみを与える証明（本項目はその同じ matching から微分を取り出す）"
- type: extends
  target: K1990
  note: "critical 数（上界）から鎖レベルの Morse 複体へ強化する。K1990 の 2 複体は perfect で微分が 0 のため、符号の検証には使えない"
- type: depends_on
  target: K1900
  note: "圧縮で得た Betti 数を F_2 の既存計算と突き合わせる照合対象として使う"
artifacts:
- path: research/experiments/cap-complex-morse-compression-20261210/compression.py
  role: solver
  note: "path_weights（逆位相スイープ）・incidence・boundary_matrices・rank_mod_p・rank_over_q・torsion_ranks"
- path: research/experiments/cap-complex-morse-compression-20261210/test_compression.py
  role: verifier
  note: "35 テスト。密行列の自作 Gauss 消去、メモ化なしの定義レベル V-path 再帰、13 面の符号反例を含む"
- path: research/experiments/cap-complex-morse-compression-20261210/README.md
  role: proof
  note: "定理・Schur 補因子による符号の導出・圧縮率表・限界"
---

## 命題

有限単体複体 `K` の matching を、各面を高々一度だけ使う codimension 1 の対
`(σ, τ)`（`σ` は `τ` の facet）の集合とし、`low[σ] = τ` と書く。どの対にも
入らない面を **critical** と呼ぶ。`K` の鎖複体を `C_*(K)`、critical 面が
張る部分を `C^M_*` とする。

1. **圧縮（Forman）.** matching が acyclic なら `K` は critical 面を 1 個ずつ
   持つ CW 複体に homotopy 同値で、その cellular 鎖複体（Morse 複体）の
   ホモロジーは任意の係数環 `R` で `H_*(K; R)` に等しい。
2. **微分の計算法.** `p` 次元の面 `x` に対し、`x` の own でない facet `f` で
   `f` が下端点（`f ∈ dom low`）のものを辺 `x → low[f]` とする。この digraph の
   有向閉路は閉 V-path と `low` によるラベル替えを除いて一対一なので、
   acyclic ⇔ DAG。従って V-path の総和は逆位相順の 1 回のスイープで厳密に
   求まり、指数的な経路列挙を必要としない。
3. **1 ステップの符号.** 対 `(f, τ)` の消去は Schur 補で、`f` の他の coface `y`
   の列は `col(y) ← col(y) − ([f:y]/[f:τ]) col(τ)` と置き換わる。よって
   1 ステップの乗数は `−[f:y][f:low[f]]`、すなわち下向き incidence と
   **対の incidence** の積に負号を付けたものである。
   「V-path に沿った incidence の符号付き積」を下向き incidence だけで読むと
   誤りで、`d² = 0` が破れる。
4. **素朴な読みの反例.** 13 面（四面体の 2-骨格から 1 枚の三角形を除いた
   可縮な円板）

       levels  [[1,2,4,8], [3,5,6,9,10,12], [7,11,14]]
       pairs   (1,5) (2,6) (3,11) (8,12) (10,14)

   は critical 数 `(1,1,1)`、`β = (1,0,0)`。下向き積の読みでは `d² = 2`、
   Schur の読みでは `d² = 0` かつ `rank d₂ = 1`（`β` が強制する値）。

## 導出

対 `(f, τ)` の消去は行 `f` と列 `τ` を落とす Schur 補であり、他の coface `y`
の列を上式で更新する。同じ次元の全対を「依存先が先」の順に消去すると、
`p` 次元の面 `y` の残った列 `w(y)` は

    w(y) = Σ_{f ∈ facet(y), f ≠ own(y)}
             [f:y] · ( 1_f                     f が critical
                       −[f:low[f]] · w(low[f])  f が下端点 )

を満たす。`f` が上端点（下向きに pair されている）のときは経路が続かず寄与
しない。この漸化式が `K1990` の V-path の重み付き和と一致することは、次の
1 行で確かめられる。ただし以下の計算は**枝刈り前の列**についてのもので、
実装は零係数を落とし、上端点の面への寄与は書かない（so 上端点は最終結果に
現れない）。下端点 `g` の `w(y)` における係数は、直接項 `[g:y]` と漸化項
`−[g:y][g:low[g]]·w(low[g])[g]` の和である。`w(low[g])` の `g` における
（枝刈り前の）値は `[g:low[g]]` だから漸化項は `−[g:y]`。よって下端点の
係数は必ず消える。すなわち **下端点の係数が消えること**が Schur 補の内容で、
「下向き incidence の積に還元される」のではない（還元先は critical 面への
総和である）。

符号の検証は 2 段で行った。(i) 13 面の反例で 2 つの読みが実際に異なり、
Schur の読みだけが `d²=0` と `β` を満たすこと、(ii) 8 複体すべてで `d² = 0`
かつ Betti 数が `K1900` と一致すること。doily の `Δ` は Morse 微分が恒等的に
0 なので (ii) は検査にならず、(i) と `GQ(2,4)` が効いた。圧縮微分の台が
critical 面に収まることは漸化式の構成から自動的に成り立つので、これは
数学的な検査ではなくコードの不変条件である（当初これをゲートとして数えたが
誤り。素朴な読みでも台は critical 面に収まる）。

## 検証

- `GQ(2,4)` の `Δ` と `M` で下向き積の読みは `d² = 14` / `12`、Schur の読みは
  両方 `0`。
- `doily`・`GQ(2,4)`・`W(3,3)`・`H(3,4)` の `Δ`/`M` 計 8 複体で `d² = 0`、
  そして Betti 数が `K1900` の値と全次数で一致。
- 正例の対照：6 頂点の `RP²` 三角形分割に 14 対の acyclic matching があり、
  圧縮微分は `Z --0--> Z --2--> Z`。同じ実装が `β_Z = (1,0,0)` と
  `β(F_2) = (1,1,1)` を返すので、`β(F_2) = β_Z` は「torsion を検出できない
  実装」の副産物ではない。
- テストのオラクルは実装から独立：密行列の Gauss 消去を scratch から書き、
  疎な modular/rational rank と比較。V-path はメモ化なしの素朴な再帰で
  同じ値を再現（DAG 順序とメモ化を検査し、符号は 13 面の反例が担う）。

## 限界

- 圧縮は matching に依存する。`K1991` の 6 複体の matching は greedy で、
  最適ではない。Morse cancellation は実装していないので、より小さい
  matching の存在は否定していない。
- 符号の主張は頂点を bit 位置で順序付けた単体複体の境界規約
  `∂x = Σ_j (−1)^j (x ∖ v_j)` の下での statement。別の orientation 規約では
  鎖複体が対角符号で共役になるだけで、`d²=0` の成否は変わらない。
- 圧縮が与えるのは鎖レベル模型であって homotopy type そのものではない。
  wedge 型を結論するには `K1990` の単一次数条件が別に要る。
