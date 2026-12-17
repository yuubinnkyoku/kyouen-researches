---
id: K2588
title: "滑らかな三次曲面の Frobenius 類は F_q, F_{q²}, F_{q³}, F_{q⁴} の 4 個の点数で決まり、3 個では決まらない（具体的な衝突対がある）。有理直線の本数 m は 2 個で決まり、1 個では決まらない。K2587 の『7 個で足りる』は 4 個に締まる"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- four point counts determine the Frobenius class of a smooth cubic surface
- three point counts do not determine the class (a concrete colliding pair of classes)
- two point counts determine the number of rational lines
relations:
- type: extends
  target: K2587
  note: "K2587 は Newton の恒等式で『7 個の点数から類が決まる』ことを示した。本項は類の分離（再構成より弱い）を数え、4 個で足り 3 個では足りないことを示す。特性多項式の再構成に 7 個要るのとは別の話"
- type: extends
  target: K2586
  note: "K2586 は『同じ点数 1+q²+q でも sixer を持つ類と持たない類がある』ことを示した。本項の 3 個衝突対はまさにその 1 組で、片側（(4,2) 型）は K2586 で実現が証明書化済み"
- type: depends_on
  target: K2536
  note: "25 類の代表元と厳密な跡 oracle（e6.py）。t_k = tr(U^k) を累乗で計算する"
- type: related
  target: K2584
  note: "K2584 の 2 曲面（F_5 で同じ点数・F_25 で違う）は k ≥ 2 を強制する幾何的な証人。本項は k = 2 が m に対して十分で、類には 4 が要ることを示す"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/determine.py
  role: solver
  note: "25 類の (t_1..t_7) を計算し、各 k で prefix が類を分離するか・m を決めるかを数える"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/model.json
  role: data
  note: "determine 節に distinct_prefixes（9,19,24,25）・k_min_class=4・k_min_m=2・3 個衝突対の 2 類（t_4 = 7 と −1）"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "DETERMINE/* のゲート（9/19/24/25・k=4・m は 2・衝突対が sixer 実現性で分かれること）"
---

## 主張

`X` を `F_q` 上の滑らかな三次曲面（`char ≠ 3`）、`t_n = #X(F_{q^n})` から定まる
`t_n = (…−1−q^{2n})/q^n = tr(U^n | NS)`（`K2537`）とする。このとき

1. **`(t_1, t_2, t_3, t_4)` は `Frobenius` の `W(E₆)` 共役類を決める。** `t_1, t_2, t_3` では
   決まらない。`k` ごとの分離数は

   | `k` | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
   |---|---|---|---|---|---|---|---|
   | 分離される類の数 | 9 | 19 | 24 | **25** | 25 | 25 | 25 |

   `k = 1` の 9 は `K2537` の 9 値。`k = 3` で 1 組だけ残る。
2. **3 個で衝突する対は具体的に 1 組だけ**で、`(t_1,t_2,t_3) = (1,3,1)` を共有する

   | 位数 | 27 直線上の周期型 | 類のサイズ | `t_4` | sixer 実現 |
   |---|---|---|---|---|
   | 4 | `(4,4,4,4,4,2,2,2,1)` | 3240 | 7 | 可（`K2586` の `(4,2)` 型として証明書あり） |
   | 8 | `(8,8,8,2,1)` | 6480 | −1 | 不可（`S₆` に入らない） |

3. **有理直線の本数 `m` は `(t_1, t_2)` で決まる。** `t_1` だけでは決まらない
   （`t = 1` の類は `m = 0, 1, 3` を取る）。`K2584` の 2 曲面は `t_1 = 1` を共有して
   `m = 3` と `m = 0` なので、`k_m ≥ 2` の幾何的な証人であり、本項は `k_m = 2` を与える。

## なぜ「分離」は「再構成」より早いか

`K2587` は Newton の恒等式で `χ_U` を復元するので 7 個の巾和が要る。しかし類の**分離**は
特性多項式の一致を要求しない。25 類の `(t_1, …, t_k)` を並べると `k = 4` で全部が別れる。
`k = 3` の 1 組は、位数 4 と位数 8 の元で、3 乗までの跡が一致する（4 乗で 7 と −1 に分かれる）。

## 実現について

衝突対の片側 `(4,2)` 型は `K2586` で `F_7` 上の 6 点配置による証明書がある（明示的な実現）。
もう片側 `(8,8,8,2,1)` は `S₆` に入らないので sixer では作れず、長く repo 内に実現が無かったが、
`K2590` が `F_2` 上の明示的な 13 項三次曲面で実現した（`t = 1,3,1,−1,1,3`）。
ただし `(4,2)` 側の実現は `F_7`、位数 8 側は `F_2` なので、**同じ `q` 上で 2 曲面が 3 個一致して
4 個で分かれる例は repo 内にはまだ無い**。本項が確定させるのは「類のレベルで 3 個では足りない」
ことと、両側が（別々の体で）実現することまでである。

## 検証

- ゲート `DETERMINE/*`（`run.py`、全 60 ゲート中 8 個）。分離数 9/19/24/25、`k_min_class = 4`、
  `k_min_m = 2`、`t_1` が `m` を決めないこと、衝突対が sixer 実現性で 2 つに分かれること、
  `t_4` が 7 と −1 で異なること。
- テスト `DetermineTests`（4 個）。
- 25 類の代表元は `K2536` の全 51840 元の列挙から取り、`t_k` は `U^k` の厳密な跡。

## 限界

- 分離は「類が違えばどこかで `t_k` が違う」ことの計算であって、`t_k` から類を復元する
  アルゴリズムではない（復元は Newton で 7 個）。
- `k = 4` が最適であることは 25 類の表に依拠する。類の集合が変われば `k` も変わる。
- 「同じ `q` 上で 3 個一致する 2 曲面」の存在は、両方の類を同じ `q` で実現できて初めて従う。
  片側は証明書があるが、もう片側は repo 内に無い。
- 標数 3 は除く。
