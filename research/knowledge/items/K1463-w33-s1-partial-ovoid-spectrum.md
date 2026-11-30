---
id: K1463
title: "W(3,3) の s=1 ゲーム（partial ovoid ゲーム）の完全 Grundy スペクトル — 40,055 局面、最大 2、G=2 は非等方 2-空間内の 360 三つ組"
kind: computation
status: computed
topics: [grundy, geometry, statistics, maximum-safe]
aliases:
- W(3,3) partial ovoid game spectrum
- complete Grundy spectrum of GQ(3,3) s=1
- Grundy 2 triples are the triples of non-isotropic 2-spaces
relations:
- type: related
  target: K1461
  note: 同じ s=1 でも GQ(2,2) は完全パリティ、W(3,3) は Grundy 2 が出る対照
- type: supports
  target: K1298
  note: 極大サイズ 4 と 7 のパリティ混在から Grundy 2 以上の存在が予告され、実際に 360 個現れる
- type: related
  target: K1462
  note: doily 盤の完全スペクトルと小盤カタログ
- type: related
  target: K1358
  note: 盤ごとの極大パリティと最大 Grundy の総括表
artifacts:
- path: research/experiments/w33-ovoid-20261201/scripts/w33_s1_game.py
  role: solver
  note: W(3,3) 盤の構成、partial ovoid の全列挙、Grundy の完全計算
- path: research/experiments/w33-ovoid-20261201/output/w33_s1_spectrum.json
  role: data
  note: 40,055 局面のサイズ別 Grundy 分解
- path: research/experiments/w33-ovoid-20261201/scripts/w33_identify.py
  role: verifier
  note: 非等方 2-空間と極大 4-ovoid の同定、G=2 三つ組の特徴づけ
- path: research/experiments/w33-ovoid-20261201/output/w33_identify.json
  role: data
  note: 同定結果（90 と 360 の一致）
- path: research/experiments/w33-ovoid-20261201/independent_maximal/result.json
  role: certificate
  note: 独立実装による極大 partial ovoid の全数（4 が 90、7 が 2,880）
- path: research/experiments/w33-ovoid-20261201/independent_altmodel/result.json
  role: certificate
  note: Q(4,3) の双対模型（別構成）による極大 partial ovoid の再計算（90 と 2,880）
- path: research/experiments/gq22-spread-blocking-20261201/independent_kitem_audit/AUDIT.md
  role: verifier
  note: 数値主張の成果物照合（初回の食い違い 2 件と未検証 2 件は修正済み）
- path: research/experiments/w33-ovoid-20261201/scripts/w33_signature.py
  role: solver
  note: 極大拡大サイズ E(S) の分布とパリティ一様性の検査
- path: research/experiments/w33-ovoid-20261201/output/w33_signature.json
  role: data
  note: サイズ別の E(S) 分布と局所パリティ則の照合
scope: W(3,3) = GQ(3,3) の s=1 ゲーム。点は F_3^4 の 40 個の 1 次元部分空間、直線は 40 個の等方 2-空間（各 4 点）。安全集合はどの 2 点も共線でない集合、すなわち partial ovoid。
evidence: シンプレクティック形式で盤を構成し（40 点 40 直線、1 直線 4 点、1 点 4 直線、共線相手 12）、安全位置を全列挙したところ 40,055 個だった。サイズ別に 1, 40, 540, 3,240, 9,450, 13,824, 10,080, 2,880。Grundy は {0,1,2} で総数は g=0 が 19,714、g=1 が 19,981、g=2 が 360。極大集合はサイズ 4 が 90（非等方 2-空間の点集合と一致）とサイズ 7 が 2,880。G=2 の 360 個はこの 90 個の 3 点部分集合と完全に一致し、各三つ組は一意に含まれる。極大 partial ovoid の全数は独立実装でも 90 と 2,880 で一致した。
---

# W(3,3) の s=1 ゲームの完全スペクトル

## 盤

点は `F_3^4` の 1 次元部分空間 40 個、直線はシンプレクティック形式
`B(x,y) = x_0 y_1 − x_1 y_0 + x_2 y_3 − x_3 y_2` に関する等方 2-空間 40 個（各 4 点）。
点 `u`, `v` が共線とは `B(u,v) = 0` のこと。検証値は 40 点、40 直線、1 直線 4 点、
1 点 4 直線、共線対 240（1 点あたり 12）、2 点が共有する直線は高々 1 本。

s=1 は「どの直線とも高々 1 点」なので、安全集合は**どの 2 点も共線でない**集合、
すなわち partial ovoid に他ならない。

## 到達可能集合だけを数える

盤の部分集合は `2^40 ≈ 1.1×10^12` あるが、安全集合は 40,055 個しかない。
安全族を列挙してサイズの降順に mex を取れば、全スペクトルが厳密に求まる
（`scripts/w33_s1_game.py`、実測 1.1 秒、2026-12-01 の単一実行）。

| k | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `N_k` | 1 | 40 | 540 | 3,240 | 9,450 | 13,824 | 10,080 | 2,880 |
| g=0 | 0 | 40 | 0 | 2,880 | 90 | 13,824 | 0 | 2,880 |
| g=1 | 1 | 0 | 540 | 0 | 9,360 | 0 | 10,080 | 0 |
| g=2 | 0 | 0 | 0 | 360 | 0 | 0 | 0 | 0 |

- 局面数は 40,055。Grundy の総数は g=0 が 19,714、g=1 が 19,981、**g=2 が 360**。
- `Grundy(∅) = 1` なので空盤面は先手必勝。
- 極大安全集合はサイズ **4 が 90 個**、**7 が 2,880 個**。サイズ 5, 6 は存在しない。
  極大サイズのパリティが混在するので、K1298 の定理より Grundy 2 以上が必ず存在する。
  実際に現れるのは 2 だけで、3 以上は現れない。
- **W(3,3) にサイズ 10 の ovoid は存在しない**（最大 partial ovoid は 7 = `q²−q+1`）。
  q=2 の doily（W(3,2)）では ovoid がちょうど `q²+1 = 5` 点で存在したのと対照的である。
  一般の奇 q で最大が `q²−q+1` になるかは本計算の範囲外（q=3 のみ確認）。

## 構造の同定（G=2 の正体）

- サイズ 4 の極大 partial ovoid 90 個は、**非等方 2-空間 90 個の点集合**と完全に一致する。
  非等方 2-空間の 4 点はどの 2 点も `B ≠ 0` なので partial ovoid で、
  これ以上点を加えられない（4 点で全 40 点のうち共線でない点を尽くす）。
- `G = 2` になるのはサイズ 3 の 360 個だけで、その全体は
  **上の 90 個の 3 点部分集合の全体と一致**する。各三つ組はちょうど 1 個に含まれる
  （`90 × C(4,3) = 360`、重複なし）。
- したがって `G(S) = 2` の特徴づけは「3 点の partial ovoid で、非等方 2-空間の
  点集合に含まれるもの」である。
- k ≤ 2 でも値は `(7−k) mod 2` になるが、これはパリティ一様性からではなく偶然である。
  実際 `E(S) = {4,7}` で混在している。2 点は必ず 90 個の極大 4-ovoid のいずれかに含まれ、
  `90 × C(4,2) = 540` は**非共線な 2 点対の総数**（全 780 対から共線 240 対を除いた数）に一致する。
- E(S) が一色になるのは k=3 の 2,880 個（`E={7}`）、k=4 の 90 個（`E={4}`）と 9,360 個（`E={7}`）、
  および k≥5 の全位置で、いずれも K1298 の局所形 `G=(p−|S|) mod 2` に一致する。
  同一サイズ内で複数の Grundy 値が出るのは k=3（360 個が G=2）と k=4（極大 90 個が G=0、
  残り 9,360 個が G=1）だが、**k=4 の 2 値は E の違いで説明できる**（E={4} なら 0、E={7} なら 1）。
  局所パリティ則で説明できない逸脱は k=3 の 360 個だけである。

## 独立検証

- `independent_maximal` が別実装（Bron–Kerbosch と全数検証）で極大集合を
  4 が 90、7 が 2,880 と再現。最大クリーク 7 も branch-and-bound で確認。
- 本項のスペクトルは `scripts/w33_s1_game.py` が出力し、
  `scripts/w33_identify.py` が同定（90 と 360）を検査する。両方とも決定的。

## 限界

- W(3,3) の s=2, s=3 は安全族が巨大で、この方法では全スペクトルが取れない。
  s=3（直線を含まない）は補集合がブロッキング集合なので、極小ブロッキング集合の
  列挙に還元できるが未計算。
- `q²−q+1` が一般の奇 q で最大 partial ovoid サイズになるかは本計算の範囲外。
