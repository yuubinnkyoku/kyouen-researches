---
id: K2905
title: "exact_smooth の linear エンジンは三次の生成元 F を系に入れると切り詰めで偽の単位イデアル証明を出す — 生成元ごとの次数上限に修正し、証明書 1 = Σ c·(m·Q) の直接検証を追加"
kind: verification
status: verified
topics: [verification, geometry]
aliases:
- unit-ideal linear engine truncates cubic generators (spurious certificate)
- the smoothness linear engine was wrong when the surface equation is included
relations:
- type: depends_on
  target: K2601
  note: "exact_smooth の厳密判定器（Buchberger と線形代数の 2 エンジン）"
- type: depends_on
  target: K2602
  note: "標数 3 では曲面の式 F をイデアルに加える。その F（三次）が linear エンジンの切り詰めバグを踏んでいた"
- type: related
  target: K2904
  note: "F_4 判定器を linear エンジンの流用で書こうとして発見した"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/exact_smooth.py
  role: solver
  note: "_has_unit_at_degree の multipliers を生成元ごとの次数上限 deg − deg(Q) に修正"
- path: research/experiments/w3q-sixer-stabilizer-20261218/gf4_smooth.py
  role: solver
  note: "GF(4) 版も同じ修正で実装（F_2 係数 20/20 一致）"
- path: research/experiments/w3q-sixer-stabilizer-20261218/gf4_certificate.py
  role: verifier
  note: "1 = Σ c·(m·Q) の係数を再構成して直接検証する仕組み"
- path: research/experiments/w3q-sixer-stabilizer-20261218/gf4_validation.py
  role: verifier
  note: "output/gf4_validation.json: 証明書 4 チャート deg 4 で verified、F_2 係数 20/20 一致"
---

## 何が起きたか

`F_4` 用の滑らかさ判定器を書くために `exact_smooth` の線形代数エンジン
（`ideal_is_unit_linear` / `_has_unit_at_degree`）を使ったところ、
**滑らか（単位イデアル）と出た形式の点数の接頭辞が 25 類の表に存在しない**という矛盾に
ぶつかった。同じ形式を `F_2` に落として見ると Buchberger エンジンは「特異」、linear は
「滑らか」で食い違った。実際に `F_2` の点 `(1,1,0,1)` で 4 本の partial が消えることを
直接評価で確認し、**Buchberger が正しく linear が誤り**と分かった。

## 原因

`_has_unit_at_degree(gens, deg, nvars)` は

```python
multipliers = monomials_upto(nvars, deg - 2)   # 旧: 全生成元に共通
for q in gens:
    for m in multipliers: ...
        if sum(ee) > deg: continue      # 次数超過の項は黙って切り捨て
```

と、**すべての生成元に `deg−2` の乗数を掛けていた**。これは二次の partial に対しては
正しいが、`K2602` 以降の `smooth_on_surface` は**三次の `F` も生成元に加える**。
F に `deg−2` の乗数を掛けると積の次数は `deg+1` に達し、`sum(ee) > deg` の項が
**切り詰められる**。切り詰めた積はもはやイデアルの元ではないので、
「1 が span に入った」という判定は**偽の証明書**になる。

## 修正

生成元ごとに最高次数 `dq = max sum(e)` を取り、その生成元には `deg − dq` までの乗数だけを
掛ける（`exact_smooth.py` と `gf4_smooth.py` の両方）。これで切り詰めは起きず、
見つかった 1 ∈ span は本物の証明書になる。

**証明書の直接検証**: `gf4_certificate.py` は線形代数の消去の組合せ係数を追跡して
`1 = Σ c_{m,i}·(m·Q_i)` を明示的に再構成し、直接 GF(4) の多項式計算で右辺 = 1 を確認する。
問題の形式では 4 チャートすべて deg 4・44 行で **verified**（`output/gf4_validation.json`）。

## 影響範囲

- `engine="linear"` を**F を入れた系**で使っていたのは、このラウンドの F_4 判定器の試作だけ。
  既存の公開結果は `exact_smooth` の自己テスト（`chart_verdicts`、**partial のみ**）しか
  linear を使っておらず、そこは `deg−2` のままが正しい（乗数の上限は 2 次生成元に一致）ので
  **影響なし**。
- 修正後の `exact_smooth.py` 自己テスト: known-answer 50/50、F_2 40/40、F_3 37/40
  （3 件は既知の解決済み）、F_5 20/20、structured 12/12、engine_disagreements 0。
- 修正後: 問題の F_2 形式は Buchberger・linear とも「特異」; `F_3` の反例
  `Σx_i³ + Σ x_ix_jx_k` はどちらも「滑らか」。`gf4_smooth` は F_2 係数 20/20 一致。

## 教訓

**次数上限を共有する乗数リストは、生成元の次数がそろっているときだけ正しい。**
F を加えた時点で「二次の系」という前提が崩れていた。
数値が「もっともらしい」と感じたら証明書を直接検証する（今回はそれが決め手になった）。
