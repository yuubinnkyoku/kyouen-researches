---
id: K2908
title: "F_3 の 2 つの witness の 27 直線への Frobenius 作用を直線の直接数え上げで確認 — F_3/F_9/F_27 で 3,3,3 と 0,0,3 が cycle type 4^6 1^3・6^4 3 の Fix 数と一致。点数の類判定と独立"
kind: verification
status: verified
topics: [geometry, verification]
aliases:
- the number of F_q-rational lines on the F_3 witnesses equals the number of fixed points of the cycle type
- direct line-count verification of the Frobenius class of the F_3 witnesses
relations:
- type: verifies
  target: K2902
  note: "F_3 の 2 witness の類は点数 (t1,t2,t3) から読んだ。本項は 27 直線の #Fix(g^k) で独立に確認"
- type: depends_on
  target: K2904
  note: "witness の係数は output/f3_witness.json・f3_witness_6_4_3.json（K2904 の census 後に発見）"
- type: related
  target: K2904
  note: "cycle type と trace のクラス表（25 類）を使う"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/lines_on_surface.py
  role: solver
  note: "PG(3,F_q) の直線を RREF で全列挙し、F が直線上の全 F_q 点で 0 になるかで判定。q=27 は 552,610 本"
- path: research/experiments/w3q-sixer-stabilizer-20261218/lines_summary.py
  role: verifier
  note: "総数（ガウス二項）・Fermat sanity・Fix 予測・signature の一意性を記録 → output/lines_verification.json"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/lines_on_surface.json
  role: data
  note: "w1/w2 の q=3,9,27 の直線数（3,3,3 / 0,0,3）"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/lines_verification.json
  role: data
  note: "検証のまとめ（予測との一致、signature の一意性）"
---

## 方法

滑らかな三次曲面の Frobenius 類は 27 直線への作用（`W(E6)` の元 `g`）で決まる。
直線 `L` が `F_q`-有理であることは `g` の不動点であることと同値なので

```
#(F_q-rational lines) = #Fix(g).
```

そこで **`PG(3,F_q)` の直線を RREF の 2×4 行列で全列挙**し、`F` がその直線上の全 `F_q` 点で
0 になるかどうかで「面上の直線」を数えた（`lines_on_surface.py`）。3 次式が直線の 4 点で
消えれば直線全体で消えるので、全 `q+1` 点を評価する。

- 直線の総数はガウス二項 `[4 choose 2]_q` = **35, 130, 357, 7462, 552610**（q=2,3,4,9,27）。
  列挙した本数と一致（`lines_summary.py` で確認）。
- sanity: **Fermat 三次曲面 over `F_4` は 27 本**（全直線が有理、正しい）。`F_2` では 3 本（当初 7 本と書いたが、q=2 の直線は 3 点しかなく 3 次式を決められないため過剰に数えていた。`K2914` で修正）。
- `q=27` の 552,610 本は約 80 秒。

## 結果

| witness | 類（cycle type, trace） | `#Fix(g)` 予測 / `#F_3` | `#Fix(g²)` 予測 / `#F_9` | `#Fix(g³)` 予測 / `#F_27` |
|---|---|---|---|---|
| w1 | `(4, 4^6 1^3)`, t=3 | 3 / **3** | 3 / **3** | 3 / **3** |
| w2 | `(6, 6^4 3)`, t=−1 | 0 / **0** | 0 / **0** | 3 / **3** |

すべて一致。`#Fix(g^k)` は cycle type の「k を割る長さのサイクル」の合計で、
たとえば w1 の `4^6 1^3` は `g`, `g²`, `g³` の固定点が 3（1-サイクルだけ）、
w2 の `6^4 3` は `g`, `g²` で 0、`g³` で 3（3-サイクルが恒等になる）。

## signature の一意性

`(Fix g, Fix g², Fix g³)` の組は 25 類のうち **19 通り**（うち 15 が単独、4 組が複数類）。

- `(3,3,3)` は **w1 の類だけ**: `(4, 4^6 1^3)`, t=3。
- `(0,0,3)` は 4 類: `(6,6^4 3)` t=1 (4320), t=2 (720), t=−1 (1440), `(12,12^2 3)` t=0 (4320)。
  w2 の `t_1 = −1`（点数から）を併せると `(6,6^4 3)`, t=−1 に一意。

つまり w1 は**直線の数だけから**、w2 は**直線の数 + `t_1`** から類が一意に決まる。
これまで F3 の witness の類は点数 `(t_1,t_2,t_3)` から読んだだけだった（`K2902`）。
今回は別の幾何的な不変量（27 直線の固定点数）で独立に確認したことになる。

## 検証

- ゲート `LINES/*`、テスト `LinesVerificationTests`。
- 総数・Fermat sanity・予測・signature の一意性は `output/lines_verification.json`。

## 限界

- 見たのは `#Fix(g)`, `#Fix(g²)`, `#Fix(g³)` の 3 つで、**27 直線全体の置換そのもの**ではない。
  `#Fix(g⁴)` まで確認するには `F_81` の直線（[4 choose 2]_81 ≈ 4.4e7 本）が必要でやっていない
  （w1 なら `#Fix(g⁴)=27`）。ただし signature の一意性から、この 3 つ + trace で類は決まる。
- 直線の数は点数の関数でもある（`K2591`）ので完全に独立な情報ではないが、測っている量は
  幾何的（直線の数）で、点数から読み取った cycle type の**予測と一致した**ことが確認。
- witness は 2 つのみ。他の類について直線数を測ってはいない。

## 追記（K2914: q=2 の直線数え上げの訂正）

`count_lines` の「q+1 点で 0 なら直線全体で 0」は q≥3 で正しいが、q=2 の直線は 3 点しか
もたないため過剰カウントだった。q=2 では F_4 点上（5 点）で判定するよう修正した。
Fermat over F_2 の直線数は 7 → **3**。**この項の witness の数値 (q=3,9,27) は q≥3 なので不変**。
