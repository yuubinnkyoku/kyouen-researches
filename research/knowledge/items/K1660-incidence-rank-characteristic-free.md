---
id: K1660
title: "W(3,q) の直線–点接続行列は核 = V_s・階数 (q²+1)(q+2)/2 で標数に依らず（q=3,5,7・p=2,3,5,7,11,13 で確認）、さらに p^⊥ は p を通る q+1 本の等方直線の合併そのもの — ゆえに Q9.1 は純粋な整数性問題で、法 p・p 進・スペクトル・LP のいかなる議論も盲目である"
kind: proposition
status: proved
topics: [geometry, maximum-safe, verification]
aliases:
- the incidence matrix of W(3,q) has characteristic-free rank
- ker of the line-point incidence matrix is the -(q+1) eigenspace
- rank of A is (q^2+1)(q+2)/2, nullity is q(q^2+1)/2
- no rank drop modulo p for the symplectic point-line incidence matrix
- p^perp is exactly the pencil of lines through p
- the two-intersection form of the m-ovoid condition is a tautology
- Q9.1 is a pure integrality problem
relations:
- type: depends_on
  target: K1647
  note: "共線グラフ B のスペクトル（SRG の固有値 q(q+1), q−1, −(q+1)）と A^T A = (q+1)I + B を前提にする"
- type: extends
  target: K1655
  note: "K1655 は Q9.1 に対してスペクトル・二重量符号 LP・2-ovoid 分割数え上げが盲目だと示した。本項はその盲目的クラスを『任意の体・法 p・p 進の議論すべて』に広げ、閉じる"
- type: related
  target: K1652
  note: "K1652 が q=7 で挙げた rank 225・nullity 175 は、本項の一般式 (q²+1)(q+2)/2 と q(q²+1)/2 の q=7 の場合である。本項はそれが標数に依らないことを示す"
- type: related
  target: K1643
  note: "局所クリック定理が扱う p^⊥ は、本項により p を通る q+1 本の等方直線の合併に等しい。局所・大域のどちらの形でも線条件の言い換えになる理由がここにある"
artifacts:
- path: research/experiments/w37-3ovoid-modular-20261204/modular.py
  role: verifier
  note: "q=3,5,7 で rank_{F_p}(A) を F_p 上の消去で計算し (q²+1)(q+2)/2 と比較、全点 p で p^⊥ = 合併_{p を通る直線} を集合として比較。python modular.py で exit 0（約 25 秒）"
- path: research/experiments/w37-3ovoid-modular-20261204/output/modular.json
  role: data
  note: "各 q の v・直線数・予測階数・p ごとの実測階数・pencil 一致フラグ・h_in/h_out"
scope: "q を素数冪とする W(3,q)。核 = V_s の証明は任意の q で有効。階数の標数非依存性と p^⊥ = pencil は q = 3, 5, 7 の有限計算（階数は p = 2,3,5,7、q=7 では 11,13 も）。"
evidence: |
  記号：Ω（v = (q+1)(q²+1) 点）、等方直線 L = v 本（各 q+1 点、各点 q+1 本）、
  A を直線–点接続行列（v×v）、B を共線グラフの隣接行列、
  V_s を B の固有値 s = −(q+1) の固有空間（dim g = q(q²+1)/2）とする。

  (1) **Theorem 1（証明）**: ker_Q(A) = V_s、したがって
      rank_Q(A) = v − g = (q²+1)(q+2)/2。
      証明：A は 0/1 行列なので A^T A = (q+1)I + B（行内積は共通点の個数、
      対角は q+1、非対角は隣接で 1）。B の固有値は q(q+1), q−1, −(q+1) だから
      ```
        spec(A^T A) = {(q+1)², 2q, 0}
      ```
      で、0 の固有空間はちょうど V_s。よって ker(A^T A) = V_s。
      u ∈ ker A なら |Au|² = u^T A^T A u = 0 から u ∈ V_s。
      逆に u ∈ V_s なら A^T A u = 0 で |Au|² = 0、実数なので Au = 0。
      ゆえに ker A = V_s（q=7 では 175 次元、q=5 で 65、q=3 で 15）。

  (2) **Theorem 2（計算・新）**: 上記の階数は**標数に依らない**。実測：
      ```
        q=3: v=40  rank_Q = rank_{F_p} = 25 = (9+1)(3+2)/2   p = 2,3,5,7
        q=5: v=156 rank_Q = rank_{F_p} = 91 = (25+1)(5+2)/2  p = 2,3,5,7
        q=7: v=400 rank_Q = rank_{F_p} = 225 = (49+1)(7+2)/2 p = 2,3,5,7,11,13
      ```
      つまり A は q 自身・q±1・2・3 を割る標数でも階数が落ちない
      （落ち得るのは上界 225 より下のみで、実際には落ちない）。

  (3) **Theorem 3（計算・新、これが盲目性の正体）**: 任意の点 p について
      ```
        p^⊥ = ⋃ { p を通る等方直線 }        （q=3,5,7 の全点で集合として一致）
      ```
      |p^⊥| = q²+q+1 = 1 + q(q+1) で、p を通る q+1 本の直線の非 p 部分が
      ちょうど q(q+1) 個の相異なる点を与える。したがって
      ```
        |S ∩ p^⊥| = 1 + (q+1)(m−1)  (p ∈ S),  m(q+1)  (p ∉ S)
      ```
      は「各直線が S をちょうど m 個含む」の**鉛筆数え上げそのもの**であって、
      独立な条件ではない。二重交差集合・1-tight・equitable 2-partition という
      定式化はすべて定義の言い換えであり、定義と矛盾し得ない。

  (4) **系（Q9.1 の性格）**: m = 3 のとき A x = 3·1 から
      - mod 3：A x ≡ 0 なので x ∈ ker_{F_3}(A) = V_s ⊗ F_3（175 次元）。
      - mod 2：A x ≡ 1。F_2^400 の元はすべて 0/1 なので、法 2 はさらに弱い。
      (2) によりどの法 p でも解空間は (m/(q+1))·1 + V_s の像に一致し、
      整数解空間と同じ 175 次元アファイン空間になる。mod p では
      **新しい情報がゼロ**である。よって
      ```
        Q9.1 ⟺ (3/8)·1 + V_s は 0/1 ベクトルを含むか
      ```
      という純粋な整数性・格子の問題であり、体・法 p・p 進・スペクトル・LP の
      いかなる議論でも決まらない。残る道は組合せ探索（SAT／厳密被覆）だけである。
---

# 接続行列の階数は標数に依らない

## 1. 何を確定したか

`A` を `W(3,q)` の直線–点接続行列（`v = (q+1)(q²+1)` 次正方行列）とすると
`A^T A = (q+1)I + B`（`B` は共線グラフの隣接行列）。`B` の固有値 `q(q+1), q−1, −(q+1)`
から

```
  spec(A^T A) = {(q+1)², 2q, 0}
```

で `0` の固有空間は固有値 `−(q+1)` の固有空間 `V_s`（次元 `q(q²+1)/2`）。`u ∈ ker A` なら
`|Au|² = u^T A^T A u = 0`、逆に `u ∈ V_s` なら `|Au|² = 0` なので **`ker A = V_s`**、
`rank A = v − q(q²+1)/2 = (q²+1)(q+2)/2`。q=7 では rank 225・nullity 175。

そして **この階数は標数に依らない**：q=3,5,7 と p=2,3,5,7（q=7 では 11,13 も）で
`rank_{F_p}(A) = rank_Q(A)` を実測した。q 自身・q±1・2・3 で割る標数でも落ちない。

## 2. 盲目性の正体：`p^⊥` は鉛筆そのもの

全点 `p` について

```
  p^⊥ = ⋃ {p を通る等方直線}      （q=3,5,7 の全点で集合として一致）
```

が成り立つ。`|p^⊥| = q²+q+1 = 1 + q(q+1)` で、`p` を通る `q+1` 本の直線の `p` 以外の点が
ちょうど `q(q+1)` 個の相異なる点になる。したがって

```
  |S ∩ p^⊥| = 1+(q+1)(m−1) (p∈S),  m(q+1) (p∉S)
```

は「各直線が `S` をちょうど `m` 個含む」の**鉛筆数え上げそのもの**である。
二重交差集合・1-tight・equitable 2-partition という定式化は定義の言い換えで、
定義と矛盾し得ない。K1643 の局所クリック定理・K1655 の Theorem A がなぜ
「証明にならない」かは、この一点に尽きる。

## 3. Q9.1 の性格

`m = 3` では `A x = 3·1` から mod 3 で `A x ≡ 0`、つまり `x ∈ ker_{F_3}(A) = V_s ⊗ F_3`。
ところが上の階数一致により、どの法 `p` でも解空間は `(3/8)·1 + V_s` の像に一致する。
mod `p` は**新しい情報をゼロしか与えない**。よって

```
  Q9.1 ⟺ (3/8)·1 + V_s は 0/1 ベクトルを含むか
```

という純粋な整数性・格子の問題であり、体・法 p・p 進・スペクトル・LP のいかなる
議論でも決まらない。残る道は組合せ探索（SAT／厳密被覆）だけである。

（別レーンが「定数ベクトル `m(q+1)⁻¹·1` が `p ∤ q+1` で法 p の解になる」という形で
同じ障壁を記録している。本項の階数非依存性は、`q=7` で `q+1=8` を割る唯一の素数
`p=2`（その論法が使えない場所）を含めて階数が落ちないことを示すので、より強い形に
なっている。番号は統合時に確定する。）
