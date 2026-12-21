---
id: K1826
title: "W(3,q) の被覆数（点集合を partial ovoid で分割する最小個数）: χ(2)=4・χ(3)=6 を厳密決定、χ(5) ∈ [9,11]。Hoffman 彩色 = ovoid 分割（fan）は全 q で不可能で χ ≥ q+2、q=5 では μ の厳密値から出る詰め込み界 9 が古典界 7 を上回る"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- "the covering number of W(3,q) by partial ovoids is 4 for q=2 and 6 for q=3, and lies in [9,11] for q=5"
- "chi(W(3,q)) = q+1 is equivalent to a fan of W(3,q), i.e. a partition of the points into q+1 ovoids, and no such fan exists for any q"
- "chi(W(3,q)) >= q+2 for every q, with equality at q=2"
- "the packing bound ceil((q+1)(q^2+1)/mu(q)) dominates the Hoffman bound q+1 for q=5 (9 against 7)"
- "W(3,2) has exactly 6 ovoids and every two of them meet in exactly one point, so no ovoid partition exists"
- "the collinearity graph of W(3,2) is the Kneser graph K(6,2), so Lovasz's theorem gives chi = 4"
relations:
- type: depends_on
  target: K1824
  note: "本項の詰め込み界 χ ≥ ⌈v/μ⌉ は μ(q)（最大 partial ovoid）の厳密値を入力にする。μ(2)=5, μ(3)=7, μ(5)=18 は K1824 の厳密計算（q=5 は complete=true の全探索）で、本項は再計算せず引用する。本項の増分は μ を“上界”ではなく“別の不変量の下界”として使う点。"
- type: related
  target: K1518
  note: "K1518 は K(s) = s-safe 集合の最大サイズという梱包側のラダーを持つ。本項はその被覆側の双対 Λ(s)（s-safe 集合で点集合を覆う最小個数）の s=1 段を扱う。Λ(1) が本項の χ。K1518 の未決段 s=1 の K(1) は q=7 で [33,43] のままで、そこから χ(7) ≥ ⌈400/43⌉ = 10 が出る（本項は q=7 を計算していない）。"
- type: related
  target: K1600
  note: "K1600 は W(3,5) のラダーで K(1)=18 を記録した。本項はその 18 を詰め込み界に使い、W(3,5) の被覆数を 9 以上に押し上げる。古典的な Hoffman 界（= q+1 = 6）と fan 不存在界（q+2 = 7）では 9 に届かない。"
- type: related
  target: K1716
  note: "K1716 は W(3,q) と Q(4,q) の双対で m-cover と m-ovoid を対応させる。本項の ovoid 分割（fan）は同じ双対で「Q(4,q) の直線集合の spread への分割（parallelism / resolution）」に対応する。したがって本項の「fan は存在しない」は「Q(4,q) の直線は spread に分解できない」の言い換え。"
- type: related
  target: K1519
  note: "K1519 は m-ovoid の存在状況をまとめ、Q9.1（W(3,7) の 3-ovoid）を含む。本項は Q9.1 を決めない。ただし m=1 の場合（すなわち ovoid 分割）が全 q で不可能であることを、Q9.1 とは独立な被覆不変量の側から記録する。"
- type: related
  target: K1513
  note: "K1513 の W(3,7) の 33 ≤ K(1) ≤ 43 から χ(7) ≥ ⌈400/43⌉ = 10 が出る。本項は q=7 の被覆数を計算していないので、これは本項が与える唯一の q=7 の情報。"
artifacts:
- path: research/experiments/w3q-cover-chromatic-20261208/cover.py
  role: source
  note: "W(3,q) の自己完結模型（点 = 1 次元部分空間、共線 ⟺ B(x,y)=0、直線 = 全等方 2 空間）。共線グラフを 64 bit 相当の int bitmask で持ち、色分けの検証は bitmask ではなく双線形形式 B を直接使う別経路で行う。"
- path: research/experiments/w3q-cover-chromatic-20261208/colour.py
  role: solver
  note: "彩色数ソルバ。DSATUR 貪欲、TabuCol（Hertz–de Werra、種固定で決定的）、そして厳密分枝限定（動的 DSATUR 順、容量つき詰め込み枝刈り、クラスサイズ下界 min_class）。枝刈りは「未配置点は既存クラスの空き容量に入るか、さもなくば ⌈不足/α⌉ 個の新クラスが要る」という健全な形だけを使う。"
- path: research/experiments/w3q-cover-chromatic-20261208/test_cover.py
  role: verifier
  note: "ランダムグラフ 300 例（n=5..10、種 20261208）で厳密解を素朴な全探索（独立集合は全列挙、彩色数は k についての素朴なバックトラック）と比較。不一致 0。α には真値を渡すので容量枝刈りも exercised。"
- path: research/experiments/w3q-cover-chromatic-20261208/run_all.py
  role: solver
  note: "決定的な driver。q=2,3,5 の表、q=2 の ovoid 全数（C(15,5) の全列挙）、q=2 の K(6,2) への同型写像の構成と辺の照合、各 witness の形式非依存検証、を output/cover.json に書く。時刻・乱数なし、sorted keys。"
- path: research/experiments/w3q-cover-chromatic-20261208/output/cover.json
  role: data
  note: "q=2,3,5 の記録。χ(2)=4 と χ(3)=6 は exact=true（探索が尽きた）、q=5 は exact=false で [9,11]。witness の点添字クラス分け、クラスサイズ、先頭クラスの直線ヒストグラム、K(6,2) 同型写像を含む。"
scope: "W(3,q)、素数 q、q = 2,3,5 の計算。χ(q) の厳密決定は q=2,3 のみ（q=5 は [9,11] の区間、q=7 は未計算で K1513 経由の χ ≥ 10 だけ）。α = μ(q) の値は K1824 からの入力であって本項では再計算していない。χ_f = v/α は頂点推移的グラフ一般の定理（Scheinerman–Ullman Prop 1.3.4）で、本項の計算ではない。「fan は全 q で存在しない」は文献の定理で、本項はそれを再証明していない：q 偶数側は Payne–Thas 2009 Thm 3.4.1(i) を Kiermaier 2022 p.10 の引用として確認しただけで原文は未読、q 素数側は Ball–Govaerts–Storme 2006 Cor. 1 を同じ p.10 の引用として確認、q 奇数一般は W(3,q) に ovoid が存在しないことから従う。χ(2)=4 は Lovász の Kneser 彩色定理でも出る（本項は W(3,2) の共線グラフが K(6,2) であることを同型写像の構成で確認した）。一般の q について新しい定理は主張しない。"
---

## 1. 設定: 梱包の双対としての被覆

`S ⊆ 点(W(3,q))` が partial ovoid とは、どの 2 点も共線でないこと、同値にはどの直線とも高々 1 点で交わること。`μ(q)` をその最大サイズとする（K1824）。

本項はその**被覆側**を扱う。すなわち

```
χ(q) = 点集合を partial ovoid に分割するのに要する最小個数
     = 共線グラフ（点を頂点、共線を辺とするグラフ）の彩色数
```

を測る。平面の `K(s)` ラダー（K1518: `s`-safe 集合の最大サイズ、梱包側）に対する被覆側のラダー `Λ(s)`（`s`-safe 集合で点集合を覆う最小個数）の `s=1` 段が `χ(q)` である。

**初等的な同値（本項で使う中心命題）。** `v = (q+1)(q²+1)`、ovoid の大きさは `q²+1`、partial ovoid は `q²+1` 点以下。よって `q+1` 個の partial ovoid が点集合を分割するなら、`(q+1)(q²+1)` 点を `q+1` 個で覆う以上どのクラスもちょうど `q²+1` 点、すなわち各クラスは ovoid である。逆は自明。したがって

```
χ(q) = q+1  ⟺  W(3,q) は q+1 個の互いに素な ovoid に分割できる（= fan をもつ）
```

この「点集合の ovoid 分割」は文献では **fan**（Haemers–Tonchev 1996, Prop 3.1）あるいは **Hoffman 彩色**（Hoffman 界 `q+1` を達成する彩色）と呼ばれる。Haemers–Tonchev の Prop 3.1 は、点グラフが Hoffman 彩色をもつことと GQ が fan をもつことの同値を述べている。

## 2. 三つの下界

| 記号 | 内容 | 出所 |
|---|---|---|
| `q+1` | 直線はクリーク（`q+1` 点が互いに共線） | 自明。Hoffman 界も同じ値 |
| `q+2` | fan が存在しないこと | 文献（後述）。**本項の再証明ではない** |
| `⌈v/μ(q)⌉` | 各クラスは partial ovoid なので `μ(q)` 点以下 | 自明な詰め込み界。`μ` の厳密値は K1824 |

第三の界が見かけより強いのは、`μ(q) = q²+1`（ovoid が存在する場合）なら `⌈v/μ⌉ = q+1` に退化するが、**ovoid が存在しない q では `μ(q) ≪ q²+1` なので `q+1` を大きく超える**からである。q=5 では `⌈156/18⌉ = 9` で、古典界 `q+2 = 7` を 2 上回る。

**fan 不存在（文献）。** 文献調査で確認した範囲では、`W(3,q)` はどの `q` でも fan をもたない。

- `q` 偶数: Payne–Thas, *Finite Generalized Quadrangles*, 2nd ed., 2009, Thm 3.4.1(i)（本項は Kiermaier 2022, p.10 の引用として確認。**原文は未読**）。
- `q` 素数: Ball–Govaerts–Storme, *On ovoids of parabolic quadrics*, DCC 38 (2006) 131–145, Cor. 1 により `Q(4,q)` の ovoid はすべて楕円二次曲面で、任意の 2 つは交わる。よって ovoid 分割は不可能（同じ Kiermaier 2022, p.10 経由）。
- `q` 奇数一般: `W(3,q)` に ovoid が存在しないので fan は存在し得ない。

したがって `χ(q) ≥ q+2` がすべての `q` で成り立つ。

## 3. 計算結果

`research/experiments/w3q-cover-chromatic-20261208/output/cover.json`。

| q | v | μ(q)=α | クリーク界 | 詰め込み界 | fan 界 | 下界 | **χ(q)** | 上界 | 厳密か | χ_f = v/α |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 15 | 5 | 3 | 3 | 4 | 4 | **4** | 4 | はい | 3 |
| 3 | 40 | 7 | 4 | 6 | 5 | 6 | **6** | 6 | はい | 40/7 |
| 5 | 156 | 18 | 6 | 9 | 7 | 9 | — | 11 | **いいえ** | 26/3 |

- `χ(2) = 4`。詰め込み界 3 は達成されない。fan 界 `q+2 = 4` が達成される。
- `χ(3) = 6`。今度は詰め込み界 6 が達成され、fan 界 5 は達成されない。witness のクラスサイズは `[7,7,7,7,6,6]` で、先頭クラス（7 点 cap）の直線ヒストグラムは `{0:12, 1:28}` — K1824 の q=3 witness と同じ形。
- `χ(5) ∈ [9,11]`。上界 11 は DSATUR（60 種の種の最良）。`χ = 9` を探す厳密探索は 200 万ノードで尽きず（`exhausted=false`）、TabuCol も `k=9,10` で彩色を見つけられなかった。**これは下界の証拠ではない**（TabuCol の失敗は「探索が弱い」以上の意味を持たない）。

## 4. q=2: 6 個の ovoid は互いに交わる

`W(3,2)`（doily）の ovoid（5 点 cap）は**ちょうど 6 個**で、15 個のペアすべてがちょうど 1 点で交わる（`output/cover.json` の `pairwise_intersection_histogram = {1: 15}`）。したがって 3 個の互いに素な ovoid は存在せず、`χ(2) > 3`。これが「fan 不存在」の最小例で、`χ(2)=4` の幾何的な理由である。

独立な確認を 2 つ用意した。

1. **Kneser 同型。** `W(3,2)` の共線グラフが `K(6,2)` であることを、明示的な全単射を構成して辺の照合 0 不一致で確認した。Lovász の Kneser 彩色定理により `χ(K(6,2)) = 6−2·2+2 = 4`。これは探索に依存しない `χ(2)=4` の証明である。
2. **全数え上げ。** `C(15,5)` を全列挙して 6 個の ovoid を確定し、3 分割の不存在を直接確認した。

## 5. 分数彩色数と整数性の隙間

点推移的グラフでは `χ_f = v/α` が厳密に成り立つ（Scheinerman–Ullman, *Fractional Graph Theory*, Prop 1.3.4。本項の計算ではなく一般定理）。

- `q=2`: `χ_f = 15/5 = 3` は**整数**だが `χ = 4`。整数性の隙間が 1。
- `q=3`: `χ_f = 40/7 ≈ 5.71`、`χ = 6`。
- `q=5`: `χ_f = 156/18 = 26/3 ≈ 8.67`、`χ ∈ [9,11]`。

`q` 偶数なら `v/α = (q+1)(q²+1)/(q²+1) = q+1` なので、`q` 偶数では**分数最適値がちょうど `q+1`（Hoffman 界）で、しかもそれは整数**であるのに、整数最適値は `q+1` に到達しない。fan 不存在定理の彩色論的な読みがこれで、`q=2` がその最小の明示例になっている。

## 6. 何が証明で何が計算か

| 主張 | 種別 |
|---|---|
| `χ(q) = q+1 ⟺` fan 存在 | 初等（本項 §1 で証明） |
| fan は全 `q` で存在しない → `χ ≥ q+2` | 文献の定理。本項は二次資料経由で引用（§2） |
| `χ(q) ≥ ⌈v/μ(q)⌉` | 初等。ただし `μ(q)` の値は K1824 の厳密計算に依存 |
| `χ_f = v/α` | 一般定理（Scheinerman–Ullman） |
| `χ(2) = 4` | 有限計算（全探索、Kneser 同型 + Lovász で二重） |
| `χ(3) = 6` | 有限計算（分枝限定が尽きた。ソルバはランダム 300 例で全探索と一致） |
| `χ(5) ∈ [9,11]` | 区間。9 は詰め込み界（K1824 の μ に依存）、11 は DSATUR の witness |
| `χ(7) ≥ 10` | K1513 の `K(1) ≤ 43` からの詰め込み界 |

## 7. 失敗の記録: 「q 偶数なら fan がある」は誤り

本項の出発点では「`q` 偶数なら ovoid が存在するから、その軌道で ovoid 分割も作れるだろう」と想定していた。しかし `q=2` の厳密計算が `χ = 4 > q+1 = 3` を返し、続く全数え上げで 6 個の ovoid が互いに交わることが分かって、この想定は計算の側で先に否定された。その後、文献調査で「そもそも全 `q` で fan は存在しない」という定理（Payne–Thas / BGS）が見つかり、否定が理論的にも裏づけられた。**ovoid の存在は fan の存在を導かない**、が正しい理解である。

## 8. 限界と未決

- `χ(5)` は未決（`[9,11]`）。`k=9` の決定は 200 万ノードで尽きず、`k=10` の非存在も示していない。
- `q=7` は未計算。`χ(7) ≥ 10` は `K(1) ≤ 43` からの詰め込み界のみ。
- `q` は素数に限る（模型が座標ごとの `F_q` 演算を使うため）。`q=4` のような素数冪は扱っていない。
- `μ(q)` の値は K1824 からの入力で、本項では再計算していない。したがって `q=5` の下界 9 は K1824 の厳密性に依存する。
- 一般の `q` について、`χ` の新しい公式や新しい下界は主張しない。
