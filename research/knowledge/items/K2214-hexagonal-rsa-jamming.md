---
id: K2214
title: "六角形 Eisenstein パッチの RSA ジャミング — R=2 平均6.51・R=3 平均8.70 とも sd<0.7 に集中し、最大観測は K に一致する。4盤の RSA 比較では、正方・菱形・六角形の格子盤は「集中型」、放物線盤のみ「拡散型（K2205）」である"
kind: proposition
status: observed
topics: [geometry, maximal-safe, statistics]
aliases:
- RSA jamming on hexagonal Eisenstein patches concentrates like the square board
- lattice boards concentrate under RSA while the parabola board spreads
relations:
- type: related
  target: K2198
  note: "六角形パッチの K・s（R=1: K=s=4、R=2: K=8・s=5、R=3: K=11・s=6）が対照。本項の平均はその間にあり、最大観測は全盤で K に一致する"
- type: related
  target: K2179
  note: "正方盤 RSA（平均約1.43n・sd≈1の集中）との同型性。格子の形状（正方/菱形/六角形）を変えても集中現象は保たれる"
- type: related
  target: K2205
  note: "放物線盤 RSA は平均が約 n^0.55 で伸び sd も広がった（拡散型）。本項の六角形盤の集中との対照が、本項の主たる比較対象である"
- type: related
  target: K2206
  note: "Eisenstein 菱形盤の RSA（平均約1.55n・sd<1の集中）との対照。同じ三角格子で切り取り方だけが異なる盤同士でも集中型で一致する"
artifacts:
- path: research/experiments/eisenstein-hexrsa-20261212/rsa_hex.py
  role: solver
  note: "六角形パッチ RSA の実装。禁止判定は ../eisenstein-hexpatch-20261212/geom_hex.py を共有。固定シード 20261212"
- path: research/experiments/eisenstein-hexrsa-20261212/output/rsa.json
  role: data
  note: "R=1..3 のジャミングサイズ分布。sha256 は experiment README に記載"
scope: "標本に基づく観測（status: observed）。六角形パッチ H_R（R=1: 7点、R=2: 19点、R=3: 37点）、試行数 2000〜3000。各盤2試行について禁止四点リストによる安全・極大を直接検証済み。4盤比較の表は各盤の既存 RSA 測定（K2179/K2205/K2206）の数値の引用であり、サイズの異なる盤同士の直接比較は傾向の対照として読むこと。"
evidence: "六角形パッチ：R=1 平均4.00 (sd 0.00、K=s=4 のため全試行がサイズ4)、R=2 平均6.51 (sd 0.58, min5 med6 max8)、R=3 平均8.70 (sd 0.69, min7 med9 max11)。最大観測は全盤で K に一致する。4盤の RSA 対照：正方盤は平均約1.43n・sd≈1（K2179）、Eisenstein 菱形は平均約1.55n・sd<1（K2206）、六角形は本項のとおり sd<0.7、放物線盤のみ平均約 n^0.55・sd 1.0→4.8 と拡散する（K2205）。格子盤3種はすべて集中型である。"
---

# 六角形パッチの RSA と4盤の比較

## 1. 結果

| R | 点数 | 禁止四点 | 平均 J | sd | 最小 | 中央 | 最大 | K / s |
|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | 7 | 15 | 4.00 | 0.00 | 4 | 4 | 4 | 4 / 4 |
| 2 | 19 | 324 | 6.51 | 0.58 | 5 | 6 | 8 | 8 / 5 |
| 3 | 37 | 3096 | 8.70 | 0.69 | 7 | 9 | 11 | 11 / 6 |

R=1 は K=s=4 のため全ての極大配置がサイズ4であり、分布は退化する。
R=2,3 では sd が 0.7 未満に留まり、最大観測は K に一致する。

## 2. 4盤の RSA 比較

ランダム逐次吸着の終端サイズの振る舞いは、盤の種類で二つの型に分かれる：

| 盤 | 平均の伸び | sd の振る舞い | 型 |
|---|---|---|---|
| 正方盤（K2179） | 約 1.43n | ≈1 に留まる | 集中型 |
| Eisenstein 菱形（K2206） | 約 1.55n | <1 | 集中型 |
| Eisenstein 六角形（本項） | R=3 でも 8.70 | <0.7 | 集中型 |
| 放物線盤（K2205） | 約 n^0.55 | 1.0→4.8 と拡大 | 拡散型 |

- 格子盤では、盤を大きくしてもジャミングサイズは平均の周りに狭く
  集中する（線形平均＋定数オーダーの揺らぎ）。
- 放物線盤では平均の増加が冪的で揺らぎも広がる。
  零和構造では「どの局所配置が先に詰まるか」のばらつきが
  終端サイズに直接残ることが一因と考えられるが、機構の証明は行っていない。
- 三角格子については、切り取り方（菱形/六角形）を変えても集中型で一致する。

## 3. 限界

- 六角形パッチは R≤3 のみ。R が大きい盤での集中の持続は未検証である。
- 4盤比較は各盤の既存測定の引用であり、盤サイズの揃った
  統一条件での再測定ではない。傾向の対照として読むこと。
