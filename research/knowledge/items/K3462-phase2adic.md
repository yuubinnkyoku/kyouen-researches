---
id: K3462
title: "PHASE-2ADIC: (h mod 4, j mod 4) 16 セルの完全 2-進フェーズダイアグラム（3 障害補題 + 2 許容構造・すべて初等証明付き）"
kind: proposition
status: proved
topics:
  - 2-adic
  - family-equation
  - parity
  - phase-diagram
  - complete-enumeration
aliases:
  - PHASE-2ADIC
  - PARITY-EMPTY-INTERIOR
  - A1ODD-EVEN-FORCED
  - PARITY-VALUATION-CONTRADICTION
relations:
  - depends_on K3448
  - depends_on K3449
  - depends_on K3452
  - depends_on K3461
artifacts:
  - research/experiments/phase2adic-1310z-20261226/
scope:
  jMax: 8
  hMax: 240
  cells: 16
evidence:
  - type: hand-proof
    claims: [PHASE-2ADIC]
  - type: full-enumeration
    tool: phase-diagram.js (j 1..8 x h 4..240, 16-cell theory check, theoryOK=true)
---

# PHASE-2ADIC: (h mod 4, j mod 4) 完全フェーズダイアグラム

## 記号（K3448/K3461 と共通）

k = jh+1, R = k² + (k−1)², N = kR。族 j の候補は N の除数分割
F < G（F ≡ G ≡ k mod j）で、t = (F−k)/j, b = (G−k)/j。
パイプライン: window（t > h > 0, b > t）→ parity（t ≡ b mod 2）→
A1-odd（A1 = tb + h² 奇）→ primitivity → 幾何ラダー。
J-FAM-AUTO-KDIV/MN（K3461）により k | tb と MN 恒等式は自動。

## 障害補題（いずれも全称・初等・証明済み）

### O1: PARITY-EMPTY-INTERIOR（h, j とも奇・jh ≡ 1 (mod 4)）

k = jh+1 ≡ 2 (mod 4) なので v₂(k) = 1。R は奇（k² 偶 + (k−1)² 奇）。
j 奇・k 偶より t ≡ F, b ≡ G (mod 2) で、パリティは F ≡ G (mod 2)。
N = kR 偶数なので F ≡ G (mod 2) ⟺ F, G とも偶 ⟺
2 | F かつ 2 | G ⟺ 4 | FG = N。しかし v₂(N) = v₂(k) = 1（R 奇）で
4 ∤ N。よってパリティを通過する候補は存在しない。∎

### O2: A1ODD-EVEN-FORCED（h 偶・j 奇）

k = jh+1 は奇（jh 偶）。R = k² + (k−1)² = 奇 + 偶 ≡ 奇。N 奇 →
すべての除数 F, G は奇。t = (F−k)/j: F−k = 奇−奇 = 偶で j 奇より
t 偶。同様に b 偶。よって全候補がパリティを自動通過し（t ≡ b ≡ 0）、
tb ≡ 0 (mod 4) かつ h² ≡ 0 (mod 4) より A1 = tb + h² は偶。
A1-odd が全候補を排除する。∎

### O3: PARITY-VALUATION-CONTRADICTION（h 奇・j 偶・j = 2^a j'・a ≥ 1）

h 奇より v₂(k−1) = v₂(jh) = a、かつ R − k = (k−1)(2k−1) で
2k−1 奇より v₂(R−k) = a。
- (t, b とも偶): v₂(F−k) ≥ a+1 かつ v₂(G−k) ≥ a+1 ⟺
  F ≡ G ≡ k (mod 2^{a+1}) → FG ≡ k² (mod 2^{a+1}) →
  k(R−k) ≡ 0 (mod 2^{a+1}) → R ≡ k (mod 2^{a+1})（k 奇・可逆）。
  これは v₂(R−k) = a と矛盾。
- (t, b とも奇): F = k + 2^a u, G = k + 2^a v（u, v 奇）と書け、
  k(R−k) = FG − k² = 2^a k(u+v) + 2^{2a} uv = 2^a[k(u+v) + 2^a uv]。
  左辺の v₂ は v₂(k) + v₂(R−k) = 0 + a = a。右辺は u+v 偶より
  括弧内が偶で v₂ ≥ a+1。矛盾。
よって t ≡ b (mod 2) を満たす候補は両奇・両偶とも存在せず、
パリティが全候補を排除する。∎

## 許容構造（証明済み）

### S1: 奇奇許容セル（(1,3), (3,1)・jh ≡ 3 mod 4）

k ≡ 0 (mod 4)。O1 と同じ変形でパリティ ⟺ F, G とも偶 ⟺
**1 ≤ v₂(F) ≤ v₂(k) − 1**（2-進内部・FAMA-PARITY-2ADIC の
A → k への一般化）。t, b 偶・h 奇より A1-odd は自動。

### S2: 偶偶許容セル（(0,0), (0,2), (2,0), (2,2)）

k 奇・N 奇。h 偶より A1 奇 ⟺ tb 奇 ⟺ t, b とも奇。t 奇 ⟺
v₂(F−k) = v₂(j) = a（正当付値）・b 奇 ⟺ v₂(G−k) = a。よって
パリティ・A1-odd を通過する候補は「t, b とも奇」に完全特徴付け
される（合同 F ≡ k (mod 2^a) だが 2^{a+1} には合同でない）。

## PHASE-2ADIC（主定理）

(h mod 4, j mod 4) 平面の 16 セルのうち、許容は
(1,3), (3,1), (0,0), (0,2), (2,0), (2,2) の 6 セル（HJ-CENSUS
の支持セルと一致）。残る 10 セルはそれぞれ
- (1,1), (3,3): O1（パリティ・空内部）
- (0,1), (2,1), (0,3), (2,3): O2（A1-odd・偶強制）
- (1,0), (3,0), (1,2), (3,2): O3（パリティ・付値矛盾）
で候補が全滅する。これは J-PARITY-DUAL（K3452・j ≡ h mod 2）と
J-PARITY-NEC の mod 4 精緻化（K3449・h 奇 ⟹ jh ≡ 3 mod 4）を
除数レベルで完全に説明する。∎

## 実測（phase-diagram.js・j ∈ {1..8}・h ∈ {4..240}）

16 セルすべて理論予測と一致（theoryOK = true）:
- 許容セル witness: (0,0)=90・(0,2)=44・(1,3)=114・(2,0)=71・
  (2,2)=47・(3,1)=174、総数 540 = J-COVERAGE + J8-CROSS-240 総和。
- O2 セル: A1-odd が全候補を排除（142/142・104/104・149/149・90/90）。
- O1/O3 セル: パリティ通過 0。
- S1 セル: killedA1 = 0（A1-odd 自動の確認）。

## 未解決・次課題

1. 許容セル内部の primitivity・ラダーの一般理論（K3461 未解決
   1, 2 と共通）。
   → K3463 で進展: primitivity は PRIM-CHAR で除数論的に解決
   （j=1 は完全・一般 j は p ∤ j）。残る謎は幾何ラダーのみ。
2. S2 の正当付値条件の更なる構造化（許容偶偶セルの多重度理論）。
3. 多重度の非有界性（K3452 未解決 2・K3461 未解決 3）。
4. 11×11 空盤は UNKNOWN 不変・verdicts 不消費。
