---
id: K1477
title: "W(3,5) の K(s) ラダー — 全行確定（K(1)=18・τ=29・K(5)=127）、LP/θ 上界は q²+1 で飽和し役に立たない"
kind: computation
status: computed
topics: [geometry, maximum-safe, search-methods, statistics]
aliases:
- K(s) ladder of W(3,5)
- blocking number of W(3,5) is 29
- LP and theta bounds saturate at q^2+1
relations:
- type: related
  target: K1476
  note: m-ovoid の完全国勢（s=2,3,4,6 の天井達成はこれで確定）
- type: related
  target: K1472
  note: 天井 s(q²+1) の達成条件（CIS）
- type: depends_on
  target: K1465
  note: 奇 q の古典的下界 τ > q²+1+(q−1)/3
- type: related
  target: K1475
  note: モーメント筛と LP/GF(2) が決着しないこと
- type: resolved_by
  target: K1487
  note: τ = 29 の完全判定（28 点 blocking set 完全非存在・Lagrangian 双対下界つき完全 DFS）により K(5)=127 が確定し、ラダーは全行確定
- type: related
  target: K1489
  note: τ = 29 の健全再証明（K1487 出版コードの 3 欠陥を修復した直線分岐列挙・2 実装・9 軌道代表ペア EXHAUSTED）。K(5)=127 の根拠が二重化された
artifacts:
- path: research/experiments/w35-movoid-class-20261201/independent_ladder5/result.json
  role: data
  note: ラダー、18 点 partial ovoid の証明書、29 点ブロッキング集合、τ=27 の結合則
- path: research/experiments/w35-close-k1-tau-20261201/independent_lpbound/result.json
  role: verifier
  note: LP・Lovasz theta・ブロッキング LP がすべて q²+1 に飽和することの証明
- path: research/experiments/w35-close-k1-tau-20261201/output/w35_ladder_bounds_check.json
  role: data
  note: 18 点証明書のヒストグラム {0:48,1:108}、余剰 6、Hoffman 上界 26 の検証
- path: research/experiments/w35-tau29-dual-bound-dfs-20261130/PROOF.md
  role: proof
  note: K1487 による τ=29 の完全証明（28 点非存在・簡約・双対下界）。erratum は K1489 参照
- path: research/experiments/w35-tau29-sound-repair-and-census-20261201/PROOF.md
  role: verifier
  note: K1489 による τ=29 の健全再証明の全文（直線分岐・軌道論証・W(3,3) 外部検証・K29 部分国勢調査）
scope: W(3,5) = GQ(5,5)（156 点、156 直線、各直線 6 点）の K(s) = max{|S| 全直線で高々 s 点} の全ラダー、ブロッキング数 τ、最大 partial ovoid、および LP/θ 上界の飽和。
evidence: 天井 s(q²+1) の達成は全直線がちょうど s 点を含むことと同値なので、m-ovoid の完全国勢（K1476 で m=0,2,3,4,6 が存在、m=1,5 は不存在）から s=0,2,3,4,6 は確定。s=1 は K(1) = 18（縮約 MILP による上界 18 と 18 点明示証明書）。s=5 は K(5) = 156 − τ で、τ = 29 は K1487 の完全探索（28 点 blocking set の完全非存在・29 点 witness）で確定し K(5) = 127。τ = 29 はさらに K1489 によって健全な独立経路（直線分岐列挙・9 軌道代表ペア 2 実装 EXHAUSTED）で再証明されている。LP（直線制約付き独立集合）と Lovasz θ はどちらも q²+1 = 26 に飽和し、K(1) 側では上界として緩すぎ（真値 18 に対し 26）、τ 側では下界として緩すぎる（真値 29 に対し 26）。
---

# W(3,5) の K(s) ラダー（全行確定）

## ラダー

| s | 天井 26s | K(s) | 達成 | 根拠 |
|---:|---:|---|---|---|
| 0 | 0 | **0** | ✓ | 空集合 |
| 1 | 26 | **18** | ✗ | 18 点証明書 + 上界 18（後述の縮約で証明） |
| 2 | 52 | **52** | ✓ | 4,950,000 個の 2-ovoid |
| 3 | 78 | **78** | ✓ | 605,800,000 個の 3-ovoid |
| 4 | 104 | **104** | ✓ | 3-ovoid の補集合 |
| 5 | 130 | **127** | ✗ | `156 − τ`、`τ = 29`（K1487 の 28 点完全非存在証明・K1489 の健全再証明） |
| 6 | 156 | **156** | ✓ | 全点集合 |

## τ（ブロッキング数）= 29（K1487 で確定・K1489 で健全再証明）

- `τ ≤ 29`: 明示的な 29 点ブロッキング集合（直線交差 `{1:145, 2:5, 3:5, 4:1}`、
  各点ちょうど 5 本の private line）。K1487・K1489 で再検証。
- `τ ≥ 29`: **28 点 blocking set の完全非存在**（K1487）。対称性簡約
  （wlog 0 ∈ B → 共線/非共線 2 类 → Stab(0,6)/Stab(0,1) 軌道で 15 部分問題、
  orbit witness 証明書つき）と waste 恒等式（28 点で予算 12）+
  Lagrangian 双対下界つき完全 DFS（2 実装・2 走、すべて EXHAUSTED・TIMEOUT なし）。
  古典下界 `τ > q²+1+(q−1)/3 = 27.33`（K1465）は τ ≥ 28 までしか与えず、
  決着には LP/θ の飽和（下記）を超える手法が必要だった。
- **健全再証明（K1489）**: K1487 の出版コード dfsq.js に 3 欠陥（会計・float tie・
  共有バッファ）が見つかったため、K1489 が構造の異なる健全な直線分岐列挙
  （G0=15000 元・9 ペア軌道代表 forced{0,a,b} を 2 実装で完全探索、
  すべて 0 解 EXHAUSTED）で τ ≥ 29 を独立に再確定した。τ = 29 は維持される。
- 追加の構造（K1474 の結合則の q=5 版）: `|C| = 27` なら余剰 6 から共線対がちょうど 6 個、
  各対の片端を除くとサイズ 21 以上の partial ovoid が残る（参考まで残す）。

## K(1) = 18（コンピュータ支援の証明）

- 縮約: Aut(W(3,5)) は点推移的（symplectic transvection で軌道 156/156 を明示確認）なので
  K(1) = 1 + α(H)。ここで H は固定点 p0 と非共線な **125 点**上の誘導グラフ
  （24 正則・1500 辺、位数 125 の Heisenberg 群上の Cayley グラフ）。
- 厳密 MILP（HiGHS）で α(H) = 17（39 秒、Optimal）。よって K(1) <= 18。
- 125 変数の縮約 ILP で k=19..25 がすべて infeasible（26.4 / 9.86 / 4.57 / 10.32 / 2.61 / 3.91 / 3.79 秒、
  いずれも時間切れなし）。156 変数の元の ILP でも x_p0=1, Σx ≥ 19 が 27.97 秒で infeasible。
- したがって **K(1) = 18**。18 点の partial ovoid は少なくとも 2,989 個構成済み
  （衝突率からの推定で約 4×10⁵、完全数は 26 の倍数）。
- 文献では 2q+1 = 11 <= max <= q²−q+1 = 21（Tallini）なので、**18 は文献に記録のない厳密値**。

- 下界 18: 明示証明書（全直線で高々 1 点、ちょうど 108 = 6·18 直線が 1 点）。
  ランダム貪欲＋2-swap 局所探索 300k 回がすべて 18 で頭打ち、W(3,3) では既知の 7 を再現。
- 上界 25: Hoffman `α ≤ 156·6/(30+6) = 26`、`α = 26` は 26 点 ovoid を要求するが存在しない。

## LP と θ は q²+1 で飽和する（負の結果）

| q | K(1) 既知 | LP_A | θ | τ 既知 | LP_C |
|---:|---:|---:|---:|---:|---:|
| 2 | 5 | 5 | 5 | 5 | 5 |
| 3 | 7 | 10 | 10 | 11 | 10 |
| 4 | 17 | 17 | 17 | 17 | 17 |
| 5 | 18 | 26 | 26 | 29 | 26 |

- 直線制約付き LP・Lovasz θ・ブロッキング LP の**すべてが `q²+1` に一致**する。
  偶数 q では ovoid が存在するのでタイト、奇数 q では厳密に緩い。
- したがって **W(3,5) の K(1) と τ を LP/θ で閉じることは原理的に不可能**。
  実際の決着手法は、K(1) 側では誘導グラフ縮約 MILP、τ 側では K1487 の
  Lagrangian 双対下界（waste 予算を組込んだ fractional packing）つき完全 DFS であった。

## 限界と後続課題

- ラダーは全行確定。残る後続課題: 29 点最小 blocking set の個数・同型類の国勢調査
  （K1489 が forced{0,1,2} で 106 unique の部分結果を出版済み・未完、
  canonical branching が次の実行可能課題）、W(3,7) 等への同手法の拡張。
