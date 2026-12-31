---
id: K8291
title: "CAPS クロス除数問題 m=4 行: (2,2,2) は退出しない (命題EXIT222-never) + d=3 側 below 地図の完成"
kind: proposition
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, m4-row, below-tier, universal-theorem]
relations:
  - extends K8287
  - extends K8289
  - extends K8290
  - related K8086
  - related K8166
artifacts:
  - research/experiments/caps-m4row-exit222-20261231/README.md
  - research/experiments/caps-m4row-exit222-20261231/scripts/verify_exit222.py
  - research/experiments/caps-m4row-exit222-20261231/output/exit222_verification.json
  - research/experiments/caps-m4row-exit222-20261231/MANIFEST.sha256
scope: |
  全称 (grade: universal, 手証明 + 機械対照): 命題EXIT222-never —
  d=3 クラス (2,2,2) は t ≥ 4, w ≥ 4 の全域で below-Φ(5)。退出点なし。
  V(2,2,2) = 3C(N−5,t−2)+3C(N−5,t−1)+15 ≥ 21 ≥ 1
  (u = t(w−2) ≥ 8 ⟹ t−1, t−2 ≤ N−5 ⟹ 両二項係数 ≥ 1)。
  系 (組立・全称): d=3 側3主要図形の below 状態地図 —
  (1,1,4) は t ≤ e(v) (K8289)、(1,2,3) は t ≤ f(v) (K8290)、
  (2,2,2) は常に below (本項目)。e < f < ∞ で、任意の (t,w) で
  d=3 側 below ティアは非空。
  観察 (grade: observation, 検証未実施で主張しない): 退出時刻の
  最深欠損単調性パターンの候補。
  スコープ外: 行内位置、11×11 判定、ゲーム勝敗、w=3、q ≤ 3、
  d=3 側の他図形 ((1,1,a) a≠4 等)。
evidence: |
  検証器 verify_exit222.py (標準ライブラリのみ、fail-closed、4.1秒):
  G1 engine回帰 824 / G2 不等式鎖 10,641 / G3 engine end-to-end
  (v=2..39 × t=4..119 全点 below) 8,816 / G4 d=3 地図組立
  (3図形 vs 3閉形式、38,574)。計 58,855 チェック・0 失敗。
  手証明は3行 (正規化 V + ドメイン条件 + 二項係数の下界)。
  check.py / build.py は未実行 (PC 到達不可)。
---

# K8291: CAPS m=4 行 (2,2,2) は退出しない + d=3 側 below 地図

K8287 残課題③ (退出境界の閉形式) の完結編。K8289 ((1,1,4)、周期3格子)・
K8290 ((1,2,3)、単一2次式) に続き、d=3 クラス3主要図形の最後 (2,2,2) は
**退出点が存在しない**ことが確定し、d=3 側 below 状態の全称地図が完成した。

## 命題EXIT222-never (全称)

```
V(2,2,2) = 3C(N−5,t−2) + 3C(N−5,t−1) + 15
u = t(w−2) ≥ 8 ⟹ t−1 ≤ N−5 かつ t−2 ≤ N−5
⟹ V ≥ 3+3+15 = 21 ≥ 1 ⟹ below-Φ(5) (t ≥ 4, w ≥ 4 の全域)
```

K8287 正規化テーブルの V(2,2,2) が負項を一切持たない (最深欠損 2) ため、
(1,1,4)/(1,2,3) で必要だった Pascal 比・単峰性・端点符号の全機構が不要。

## 系: d=3 側 below 地図 (全称、K8289+K8290+K8291 の組立)

| 図形 | below ⟺ | 退出時刻 | 構造 |
|------|---------|---------|------|
| (1,1,4) | 4 ≤ t ≤ e(v) | e(v) = v²+⌊(6v+55)/9⌋−δ₁₁₄ ~ v² | 周期3格子 (K8289) |
| (1,2,3) | 4 ≤ t ≤ f(v) | f(v) = 3v²+3v+5−δ₁₂₃ ~ 3v² | 単一2次式+4例外 (K8290) |
| (2,2,2) | 常に真 | 存在しない | — (本項目) |

各幅での様相: t ≤ e で3図形とも below、e < t ≤ f で (1,2,3)・(2,2,2)、
t > f で (2,2,2) のみ。d=3 側 below ティアは任意の (t,w) で非空
(K8287 系ティア常在と整合)。

## 構造コメント

退出順序 (e < f < ∞) は最深欠損の順 (4 < 3 < 2) と一致。「最深欠損 a の
図形の退出時刻は a について単調減少」というパターン候補は観察grade
(他図形で未検証、主張しない)。

## K8287 残課題④ (組立定理M4) への接続

d=3 側候補3図形の below 領域がすべて閉形式化され、残るは d=1 側公式
(K8287 で全称確定済み)・d=2 側候補 (L(j)・(a,b) 族) の min ceil(V/d) 構造と
勝者比較 ρ₅ < δ₄ (残課題①②)。

## 訂正ノート

- 初版検証器で二項係数の単調方向を誤実装 (C(n,k) は k ≤ (n+1)/2 で
  増加であり、C(N−5,t−2) ≤ C(N−5,t−1) になり得る)。命題に比較は不要で
  両方 ≥ 1 で足りる。engine grid の最初の点で即 FAIL 検出・修正。