---
id: K1510
title: "二重平面の外側の点は損をする（q²+q−1+f）— 強制点規準・辺直線補題・構造定理は予想と同値で偶数 q では偽"
kind: proposition
status: proved
topics: [geometry, maximum-safe, certificates]
aliases:
- forced point criterion for pencil unions
- edge line lemma for double planes
- outside points cost in double-plane blocking sets
- structure theorem equivalent to tau = q^2+q-1
relations:
- type: extends
  target: K1483
  note: 二重鉛筆定理の外側・内側の評価を精密化する
- type: related
  target: K1509
  note: 鉛筆族の飽和の理論的説明（1 鉛筆 = q²+q、3 本以上でも利得なし）
- type: related
  target: K1484
  note: τ(W(3,5)) = 29 の文脈
artifacts:
- path: research/experiments/tau-q7-and-w35-census-20261202/independent_theory/PROOF.md
  role: proof
  note: 定理 A–J の証明・反例・検証表
- path: research/experiments/tau-q7-and-w35-census-20261202/independent_theory/verify_theory.json
  role: verifier
  note: 強制点・辺直線・鉛筆 1 本の最小値の機械検証（q=2,3,5）
- path: research/experiments/tau-q7-and-w35-census-20261202/independent_theory/verify_constrained.json
  role: verifier
  note: 外側 f=0,1,2 の ILP 厳密値（q=2,3,5 で q²+q−1+f）と q=4 の反例
scope: W(3,q)（q 任意、ILP 検証は q=2,3,4,5）の二重平面 D(x,y) = perp(x) ∪ perp(y)（x ~ y）と、その外側の点を加えた集合に含まれるブロッキング集合の最小サイズ。および「≤ q²+q−2 点のブロッキング集合は二重平面に入る」という構造定理 ST の位置づけ。
evidence: 定理 A（強制点規準）は「S = ⋃_{x∈X} perp(x) に含まれるブロッキング C に対し、p ∈ S が中心を 1 つも含まない直線 M 上にあれば p ∈ C」で、鍵は「GQ の直線 M と z ∉ M に対し M ⊄ z^⊥」（M = M^⊥ から）。系 A′ として |{x ∈ X ：x ~ p}| ≤ q なら p は強制。定理 B（辺直線補題）は z ∉ D(x,y) のとき z を通り U と W を共線対で結ぶ直線がちょうど q 本で、各 K_{q,q} 成分に 1 本ずつ入る完全マッチングになること。定理 C は C ⊆ D(x,y) ∪ Z、f = |C ∩ Z| として f ≤ q−1 なら |C| ≥ q²+q−1+f で、外側の点は「1 点あたり 1 点の損」。系 C′ として等号 q²+q−1 の集合は外側の点を使えない（K1483 の等号分類が安定）。構造定理 ST（≤ q²+q−2 は二重平面に入る）は τ = q²+q−1 と同値で、q ≤ 5 では空虚、偶数 q ≥ 4 では偽（q=4 の 17 点 ovoid はどの二重平面にも入らず、二重平面内の最小は 19）。q=7 への系：二重平面に入らない 53/54 点集合は 11,200 個の全ての二重平面の外側に 7 点以上を持つ。ILP（HiGHS、全て status 0）は f=0,1,2 で 5,6,7（q=2）、11,12,13（q=3）、29,30,31（q=5）を与え、いずれも q²+q−1+f と一致。
---

# 二重平面の外側の点は損をする

## 定理 A（強制点規準、証明つき）

`X` を点集合、`S = ⋃_{x∈X} perp(x)`、`C ⊆ S` をブロッキング集合とする。
`p ∈ S` が中心を 1 つも含まない GQ 直線 `M` 上にあれば `p ∈ C`。

証明の鍵は「GQ 直線 `M` と `z ∉ M` に対し `M ⊄ z^⊥`」: `M` は全等方なので `M ⊆ M^⊥`、
`dim M = 2 = dim M^⊥` から `M = M^⊥`。もし `M ⊆ z^⊥` なら `z ∈ M^⊥ = M` で矛盾。
よって `M ∩ perp(x)` は `x ∉ M` のとき 1 点、したがって `M ∩ S` は高々 `|X|` 点。
`M ∩ X = ∅` なら `M ∩ S = {p}` となり、`M` が `C` と交わるには `p ∈ C`。∎

**系 A′（数え上げ形）**: `p ∈ S∖X` かつ `|{x ∈ X で x ~ p となるもの}| ≤ q` なら `p` は強制される。
これで K1483 の「基線の `q−1` 点が強制」も、鉛筆 1 本の最小値 `q²+q` も一行で出る。

## 定理 B（辺直線補題）

`z ∉ D(x,y)` に対し、`z` を通り `U` と `W` を共線対で結ぶ直線はちょうど `q` 本で、
`q` 個の `K_{q,q}` 成分に 1 本ずつ入る（完全マッチング）。

## 定理 C（外側の点は 1 点あたり 1 点の損）

`C ⊆ D(x,y) ∪ Z`、`Z ∩ D = ∅`、`f = |C ∩ Z| ≤ q−1` とすると

```
|C| ≥ q² + q − 1 + f .
```

**系 C′**: `f ≤ q−1` では最小値はちょうど `q²+q−1` で、`f = 0`（= 二重平面内）でのみ達成。
すなわち K1483 の等号分類は安定で、`q²+q−1` 点の集合は外側の点を使えない。

ILP（HiGHS、全 status 0）で `f = 0,1,2` の最小値が `q²+q−1+f` に一致することを確認:

| q | f=0 | f=1 | f=2 |
|---:|---:|---:|---:|
| 2 | 5 | 6 | 7 |
| 3 | 11 | 12 | 13 |
| 5 | 29 | 30 | 31 |

（本ラウンドの独立計算 `dp_plus_one.py` / `dp_plus_m.py` は「+1 点で最小が変わらない」ことを
q=5 の 100 通り・q=7 の 294 通りで示したが、定理 C はそれを「+1 点で必ず 1 増える」に強める。）

## 構造定理 ST の位置づけ（重要な否定的結論）

ST: 「`|C| ≤ q²+q−2` のブロッキング集合は必ずいずれかの二重平面に入る」。

- **ST ⟺ `τ(W(3,q)) = q²+q−1`**。したがって ST は予想そのものであり、
  「τ を出すための補題」にはならない（K1483 + ST で上界と下界が閉じる）。
- **q ≤ 5 では空虚**（τ がすでに `q²+q−1`）。
- **偶数 q ≥ 4 では偽**: q=4 の 17 点 ovoid はブロッキングで、どの二重平面にも入らない
  （全 850 個の共線対で `|O ∩ D| ≤ 9`）。一方 q=4 の二重平面内の最小は 19 = `q²+q−1`。
  つまり ST の証明には「q 奇数」が本質的に要る。

## q=7 への系（定理 E）

定理 C から、二重平面に入らない 53 点・54 点のブロッキング集合は
**11,200 個すべての二重平面の外側に 7 点以上**を持たねばならない。
「二重鉛筆の少しの摂動」で 54 点を作ることは原理的に不可能、という検索フィルタになる。

## その他

- **鉛筆 1 本の最小はちょうど `q²+q`**: `perp(x)∖{x}` の全点が強制（系 A′）。
  本ラウンドの ILP の 30（q=5）・56（q=7）・12（q=3）を説明する。
- **q 依存性**: 総数 `q²+q−1`・等号分類・マッチングの議論は q に依らない。
  `|T| = (q−1)/2` の「釣り合った」member だけが q 奇数を要する。
  偶数 q では二重鉛筆は大域的に（ovoid `q²+1` に）負けるが、二重平面内では決して負けない
  （二重平面に ovoid は入らない）。q=2 では両者が一致し、ovoid が最小二重鉛筆 member になる。
