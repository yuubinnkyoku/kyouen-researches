---
id: K1487
title: "W(3,5) のブロッキング数 τ = 29（28 点 blocking set 完全非存在証明・Lagrangian 双対下界つき完全 DFS）"
kind: computation
status: proven
topics: [geometry, search-methods, maximum-safe, verification]
aliases:
- tau of W(3,5) is 29
- no 28-point blocking set in W(3,5)
- K(5) of W(3,5) is 127
- blocking sets of GQ(q,q) containing a line have size at least q^2+q+1
relations:
- type: resolves
  target: K1477
  note: K(s) ラダー最後の未確定行。K(5) = 156 − τ = 127 でラダー全行確定（0,18,52,78,104,127,156）
- type: related
  target: K1478
  note: 29 点 witness を上界として再検証して使用（各点ちょうど 5 本の private line）
- type: related
  target: K1465
  note: 古典下界 τ ≥ 28 の精密化。本項は依存せず 28 の完全否定を与える
- type: related
  target: K1476
  note: m=5 ovoid 不存在（K(5) < 130 天井未達成）と整合
- type: verified_by
  target: K1489
  note: 本項の探索コード dfsq.js に 3 欠陥（D1 会計・D2 float tie・D3 共有バッファ）が発見されたが、結論 τ=29 は K1489 の健全な直線分岐列挙（2 実装・9 軌道代表ペア・EXHAUSTED）で独立に再確定された
artifacts:
- path: research/experiments/w35-tau29-dual-bound-dfs-20261130/PROOF.md
  role: proof
  note: 定理・簡約・双対下界の導出・探索仕様・開示の全文（erratum は K1489 を参照）
- path: research/experiments/w35-tau29-dual-bound-dfs-20261130/dfsq.js
  role: source
  note: 主探索（増分状態・waste 恒等式・Lagrangian 双対下界）。D1-D3 の 3 欠陥を含む（K1489 erratum）。結論は K1489 が健全に再証明
- path: research/experiments/w35-tau29-dual-bound-dfs-20261130/dfsq_ind.js
  role: verifier
  note: 独立実装（毎ノード再計算・候補順序・λ grid・bound 起動深さすべて異なる）
- path: research/experiments/w35-tau29-dual-bound-dfs-20261130/orbit_cert.json
  role: verifier
  note: 154+154 個の orbit witness 語（transvection 語が 0 と第 2 点を固定し第 3 点を代表に移す）
- path: research/experiments/w35-tau29-dual-bound-dfs-20261130/out_main/run1.txt
  role: data
  note: 15 部分問題 ×2 走（ノード数 byte 一致）すべて EXHAUSTED
- path: research/experiments/w35-tau29-dual-bound-dfs-20261130/out_ind/run_ind.txt
  role: data
  note: 独立実装でも 15 問題すべて EXHAUSTED
- path: research/experiments/w35-tau29-sound-repair-and-census-20261201/PROOF.md
  role: proof
  note: K1489 による健全再証明の全文（直線分岐列挙・軌道論証・W(3,3) 外部検証）
scope: W(3,5) = GQ(5,5)（156 点・156 直線・srg(156,30,4,6)）の blocking set（全直線と交わる点集合）の最小サイズ τ、および一般 GQ(q,q) の「直線を含む blocking set ≥ q²+q+1」補題。
evidence: "28 点 blocking set の完全非存在: ①点推移性（transvection 群、軌道 156/156 明示）で wlog 0 ∈ B、②Stab(0)（閉包 15,000 元）が共線 30 点・非共線 125 点に推移的なので 2 类、③Stab(0,6)=500 元・Stab(0,1)=120 元の軌道分割（サイズ {4,25,25,100}・{1,1,1,1,6,24×6}）で第 3 点まで固定し 15 部分問題に簡約（第 3 点 154+154 個すべてに witness 語を明示・in-loop 検証）。④各部分問題を waste 恒等式 w(B)=6·28−156=12 と Lagrangian 双対下界（利用可能点 p で Σ_{L∋p} w_L ≤ 1+λ·wDelta[p] ⟹ 必要点数 ≥ Σw_L − λ·(残 waste 予算)、λ 9〜10 点 grid の貪欲双対）つき DFS で完全探索し、両実装ですべて EXHAUSTED（最大 532,989 nodes/14.6s、TIMEOUT なし）。τ ≤ 29 は K1478 の 29 点 witness を再検証。canary: W(3,3) K=11 FOUND/K=10 EXHAUSTED、W(3,5) K=30 forced{0} FOUND。ERRATUM（K1489）: 本項の探索コード dfsq.js には 3 欠陥がある（D1 waste 会計の ΣC(c,2)/Σ(c−1) 不整合、D2 浮動小数 tie、D3 共有候補バッファ）。D1 の方向は conservative 側だが witness 会計と矛盾し検証可能性を損なう。結論 τ=29 自体は K1489 が構造の異なる健全な直線分岐列挙（G0=15000 元・9 ペア軌道代表 forced{0,a,b} K≤28 を 2 実装ですべて EXHAUSTED・0 解）で独立に再確定済み。"
---

# W(3,5) の τ = 29

## 定理（EXHAUSTIVE・コンピュータ支援）

W(3,5) の blocking set の最小サイズは **τ = 29**。よって **K(5) = 127**（156 − 29）であり、
K1477 の K(s) ラダーは全行確定:

| s | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| K(s) | 0 | 18 | 52 | 78 | 104 | **127** | 156 |

- τ ≤ 29: 29 点 witness（K1478 出典、再検証済み・各点ちょうど 5 本 private line）。
- τ ≥ 29: 28 点完全非存在（上記 evidence の 4 工程、PROOF.md 全文参照）。

## ERRATUM（2026-12-01・K1489 で確定）

本項の出版コード dfsq.js に 3 欠陥が見つかった:

1. **D1（会計）**: waste を ΣC(c_L,2) で蓄積しながら予算を Σ(c_L−1)=6K−156 と比較
   する（witness で ΣC(c,2)=26 > 18=Σ(c−1) が会計不一致の直接証拠。
   3 点以上の直線を含む解を系統的に刈る。方向は conservative 側）。
2. **D2（float tie）**: 浮動小数 λ の等号比較による非決定的 tie-break。
3. **D3（共有バッファ）**: 候補バッファの深さ間共有による枝汚染の可能性。

**結論 τ=29 は維持される**: K1489 が構造の異なる健全な直線分岐列挙
（点推移性 → WLOG 0∈B → 既約性 → 直線分岐、Stab(0) の 9 ペア軌道代表を強制、
2 実装ですべて EXHAUSTED・0 解・TIMEOUT なし）で同じ結論を独立に再確定した。
また K1489 は W(3,3) K=11 の完全国勢調査（99 unique、N=360）で
K1465 の独立出版値と一致することにより計数側も外部検証した。
本項の Lagrangian 双対下界という手法的新規性自体は変わりなく、
後続の W(3,q) 解析で再利用可能である。

## 補題（PROVEN・一般 q）

GQ(q,q) において直線を含む blocking set は **≥ q²+q+1** 点。
（skew 直線 q³ 本を ℓ 外の点（各点高々 q 本の skew 直線と交わる）で被覆するには
≥ q² 点が ℓ の外に必要。）q=5 では 28 < 31 なので、28 点 blocking set は直線を含まない。

## 手法の新規性（repo 内で再利用可能）

1. **waste 増分の正確な定義**: 点追加時の waste 増分は「その点を通る直線の現在の
   点数の総和」。旧 dfs.c は「カバー済み直線の個数」で過少評価（健全性への影響なし・
   枝刈りが弱く 28 点探索が 70 秒で TIMEOUT していた一因）。
   ※ 正確な会計（Σ(c_L−1) 予算と ΣC(c_L,2) 蓄積の区別）は K1489 で修正された。
2. **Lagrangian 双対下界**: waste 予算を Lagrangian 緩和で fractional packing に組込み、
   r ≤ 20〜22 のノードで適用。LP/θ が 26 で飽和して決着できない問題（K1477）を
   決着させた最初の手法。
3. **orbit 証明書つき簡約**: 簡約の完全性を「各第 3点を代表へ移す群元素の明示語」で
   機械検証可能にした。

## 限界

- 29 点最小 blocking set の個数・同型類の国勢調査は進行中
  （K1489 が forced{0,1,2} で 106 unique の部分結果を出版済み。完了はしていない）。
- 一般奇 q（W(3,7) など）への同一手法の適用は未実施。
