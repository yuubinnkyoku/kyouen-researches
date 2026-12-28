---
id: K3679
title: "bound−7 対角線 (d−z = s−9) の census と CK3 法則 — K3678 の (5,1^k) 異常の一般化"
kind: observation
status: computational
topics: [grundy, residual-games]
aliases: [bound-7 diagonal, CK3 law, E6 family, BMK8, TT7, E2 spike, c=k-3 diagonal]
relations:
- type: extends
  target: K3678
  note: bound−6 census の次 rung。**K3678 の「(5,1^k) 異常 (孤立・未解決)」を CK3 法則として解決**: c=d−z=k−3 対角線上の (m,1^k) は k=1 で z*=m−2、k≥2 で z*=m+2−2k のサンドイッチ (m∈[5,9] 全てで 420 セル BAD=0)。m=5 が bound−6 の異常、m=6 が bound−7 census の (6,1^k) 例外
- type: related
  target: K3658
  note: Σ′=s−n=6 組成は bound−7 上でちょうど GU の C 対角線 c=n−3 に一致。E6=(2,2,2,2,2,2,1^k) w*=6 等 12 族 657 セルが w* サンドイッチに一致 (X6)。K3677 X1 (Σ′=4)・K3678 X5 (Σ′=5) に続く 3 番目のスライス
- type: related
  target: K3661
  note: bound−7 は (8,1^k) の BMK 自己対角線 c=k−1 (z*=8−2k、62 セル)。一般に bound−B 上の BMK rider は (B+1,1^k)、GU rider は (B,1^k)、TT rider は (B,2,1^j) (z*=B−3−2j)
- type: related
  target: K3677
  note: TT 観察 §7 の (7,2,1^j) が bound−7 上で自己対角線 c=j に乗り z*=4−2j (TT7、41 セル)
artifacts:
- path: research/experiments/mw7-bound7-census-1910z-20261228/NOTES-mw7.md
  role: notes
  note: census 8,053 セル中 356 非 σ (mixed 316 / no-1s 40)、s≥13 で 39 セル一定。CK3 法則・族分解表・rider パターン・次課題
- path: research/experiments/mw7-bound7-census-1910z-20261228/census7.py
  role: code
  note: bound−7 census 生成 (s∈[4,17], z∈{0..6})
- path: research/experiments/mw7-bound7-census-1910z-20261228/checks7.py
  role: verifier
  note: X6 (GU Σ′=6 スライス 657) + BMK8 (62) + CK3 (420) + TT7 (41) + E2 (153) + E2neg (167)、TOTAL BAD=0
- path: research/experiments/mw7-bound7-census-1910z-20261228/engine.py
  role: code
  note: pin 447f639d (mw6/mw5 キットと同一 blob)
- path: research/experiments/mw7-bound7-census-1910z-20261228/output/census7_scan.txt
  role: output
  note: census 全非 σ セルの組成別リスト
date: 2026-12-28
---

## bound−7 対角線の census と CK3 法則 (計算観察)

X を multi-token、σ = s mod 2、d = s−9+z ≥ 1、z ∈ {0..6} とする。
engine pin 447f639d (純再帰) で s ∈ [4,17] を完全走査:

- 総 8,053 セル中 **非 σ は 356 セル** (mixed 316 / no-1s 40)。
- per-s の非 σ は s≥13 で 39 一定。族パターンは s ≥ 13 で k 一様に安定。

### CK3 法則 (K3678 異常の解決、主結果)

(m,1^k) を対角線 **c = d−z = k−3** (BMK 自己対角線 c=k−1 の 2 本下、
bound−(m+1) 行) 上で走査すると、**m ∈ [5,9] の全て**で:

- **k = 1**: サンドイッチ z* = m−2。prefix 1⊕σ は domain 下端 (z ≥ 3) まで。
- **k ≥ 2**: サンドイッチ z* = m+2−2k (BMK 位置 +2)。

420 セル BAD=0。m=5 は bound−6 の (5,1^k) 異常セル
((k,z)=(1,3),(2,3),(3,1) + prefix (2,2)) を正確に再現し、m=6 は bound−7
census の (6,1^k) 例外を正確に予測する。K3678 で「孤立」と記録した異常は
実は c=k−3 行の一般法則の m=5 インスタンス。全称証明は次課題
(A 子は CK3(m−1)、B 子は δ=−3 行、C 子は同線 z−1 に落ちる)。

### GU Σ′=6 スライス (X6, 657 セル BAD=0)

Σ′=6 組成は bound−7 上でちょうど GU (K3658) の C 対角線 c=n−3 に一致:
E6=(2,2,2,2,2,2,1^k) w*=6、A6=(3,2,2,2,2,1^k)・B6=(3,3,2,2,1^k)・
C6=(3,3,3,1^k) w*=4、D6=(4,2,2,2,1^k)・(4,3,2,1^k)・(4,4,1^k) w*=2、
(5,2,2,1^k)・(5,3,1^k) w*=0、(6,2,1^k) w*=−2、(7,1^k) w*=−4 (後二者は純 σ)。

### riders (bound−B の一般パターン、B=6,7 で実例確認)

bound−B 上: GU rider (B,1^k) (w*=−(B−3) → 純 σ)、BMK rider (B+1,1^k)
(z*=B+1−2k)、TT rider (B,2,1^j) (z*=B−3−2j)。bound−7 では
(7,1^k)・(8,1^k) (62 セル)・(7,2,1^j) (TT7, 41 セル)。

### E2 (Σ′=2) スパイク

(2,2,1^k) (k≥4) と (3,1^k) (k≥5) は bound−7 で sandwich z*=2
(153 セル BAD=0)。**bound−8 への持続なし** (k∈[1,12] 全行純 σ、167 セル)。
bound−6 の W6 ((2,1^k) スパイク z=3) も bound−7 では消滅。

### no-1s 例外 (40 セル)

(2,2,2)@z4, (3,3)@z4..6 (z*=6), (4,2)@z4, (2,2,2,2)@z2, (4,4)@z2,
(3,3,3)@z1..4, (4,3,2)@z1,2, (6,3)@z1,2, (7,2)@z1..4 (=TT7(0)),
(6,2,2)@z0 (孤立), (3,3,2,2)@z0..4 (=B6(0)), (4,2,2,2)@z0..2 (=D6(0)),
(3,2,2,2,2)@z0..4 (=A6(0)), (2,2,2,2,2,2)@z0..6 (=E6(0))。
小 s の mixed スポラディックは census ファイル参照
(bound−6 より s ≤ 12 帯が濃い)。

### 境界と次課題

本項は有限計算観察であり全称定理を含まない。次課題:
(1) CK3 の全称証明 (δ=−3 行 c=k−4 の走査が鍵)、
(2) MW6/L5 定理化 (K3678 log)、(3) rider パターンの全称化、
(4) bound−8 census (Σ′=7, E7 予想)。

## 備考

11×11 には関与しない。verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS 判定は chain-owner 専権・check.py / build.py 未実行
(PC 到達不可・scheduled task)。
