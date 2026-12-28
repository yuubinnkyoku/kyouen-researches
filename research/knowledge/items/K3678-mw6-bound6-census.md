---
id: K3678
title: "bound−6 対角線 (d−z = s−8) の census と族構造 — W6/E5/A5/B5/C5/D5/T32/TT/BMK(7)・(5,1^k) 異常"
kind: observation
status: computational
topics: [grundy, residual-games]
aliases: [bound-6 diagonal, W6 family, E5 family, T32 spike, BMK(m) generalization, 5-1k anomaly]
relations:
- type: extends
  target: K3677
  note: bound−5 (L4+MW5) の次 rung の census。A 子は bound−5 に落ちるため層閉包は MW5/L4 で成立するが、本項は有限計算観察のみで MW6/L5 の定理化は含まない
- type: related
  target: K3658
  note: Σ′=s−n=5 組成は bound−6 上でちょうど GU の C 対角線 (c=n−3) に一致。E5/A5/B5/C5/D5/(5,2)/(6,1) の 7 族 409 セルが w* サンドイッチ (w*=5/3/3/1/1/−1/−3) に一致 (X5)。K3677 X1 (Σ′=4) の次スライス
- type: related
  target: K3661
  note: BMK の (m,1^k) 自己対角線 c=k−1 上のサンドイッチ (スパイク z*=m−2k) が m∈[2,9] 全てで成立することを 424 セルで確認。K3661 は m=6 の 1 スライス。m=7 では bound−6 がこの自己対角線と一致し (c=m+k−8=k−1)、BMK(7) が bound−6 census の例外族として現れる
- type: related
  target: K3646
  note: TT 観察 (K3677 §7) の (6,2,1^j) は bound−6 上で自己対角線 c=j に乗り z*=3−2j (35 セル一致)
artifacts:
- path: research/experiments/mw6-bound6-census-1744z-20261228/NOTES-mw6.md
  role: notes
  note: census 6,954 セル中 227 非 σ (mixed 207 / no-1s 20)、s≥11 で非 σ 22 セル一定。族分解表・no-1s 20 セルの所属・次課題
- path: research/experiments/mw6-bound6-census-1744z-20261228/census6.py
  role: code
  note: bound−6 census 生成 (s∈[4,17], z∈{0..5}, mixed+no-1s multi-token)
- path: research/experiments/mw6-bound6-census-1744z-20261228/checks6.py
  role: verifier
  note: X5 (GU Σ′=5 スライス 409 セル) + W6 (69) + BMK(m) m∈[2,9] (424) + TT (35)、TOTAL BAD=0
- path: research/experiments/mw6-bound6-census-1744z-20261228/check_t32.py
  role: verifier
  note: T32 (3,2,1^k) z*=5−2k、k∈[0,10] の 56 セル BAD=0
- path: research/experiments/mw6-bound6-census-1744z-20261228/check_offdiag.py
  role: verifier
  note: P1: (m,1^k) m∈[2,12] の 736 セル、m∈{3,4,6,8,9,10,11,12} 純 σ ネガティブ + m=2 (W6) + m=7 (BMK(7)) + m=5 異常。P2: 2 部行 251 行サンドイッチ形状 ALL PASS
- path: research/experiments/mw6-bound6-census-1744z-20261228/engine.py
  role: code
  note: pin 447f639d (mw5-bound5-1728z キットと同一 blob)
- path: research/experiments/mw6-bound6-census-1744z-20261228/output/census6_scan.txt
  role: output
  note: census 全非 σ セルの組成別リスト
date: 2026-12-28
---

## bound−6 対角線の census (計算観察)

X を multi-token、s = s(X)、σ = s mod 2、d = s−8+z ≥ 1、z ∈ {0..5} とする
(single / all-ones は AO/ST ドメイン扱いで対象外)。engine pin 447f639d
(純再帰、定理スタック不使用) で s ∈ [4,17] を完全走査した結果:

- 総 6,954 セル中 **非 σ は 227 セル** (mixed 207 / no-1s 20)。
- per-s の非 σ は s=4:0, 5:2, 6:3, 7:4, 8:18, 9:22, 10:24, **s≥11: 22 で一定**。
  族パターンは s ≥ 10 で k について一様に安定。

### mixed 例外の族 (checks6/check_t32/check_offdiag で BAD=0)

- **W6**: (2,1^k) はスパイク z=3 一意 (z<3→1⊕σ, z=3→2, z>3→σ)。
  bound−5 の z∈{1,3} 二重構造が単純化。
- **GU Σ′=5 スライス (X5, 409 セル)**: E5=(2,2,2,2,2,1^k) w*=5、
  A5=(3,2,2,2,1^k) w*=3、B5=(3,3,2,1^k) w*=3、C5=(4,2,2,1^k) w*=1、
  D5=(4,3,1^k) w*=1、(5,2,1^k) w*=−1 (純 σ)、(6,1^k) w*=−3 (純 σ)。
  Σ′=5 組成は bound−6 上でちょうど GU (K3658) の C 対角線 c=n−3 に一致。
- **T32**: (3,2,1^k) は z*=5−2k (k=0: z5, k=1: z3, k≥2: 純 σ)。56 セル。
- **TT**: (6,2,1^j) は z*=3−2j (K3677 §7 の自己対角線 c=j = bound−6)。35 セル。
- **BMK(7)**: (7,1^k) は z*=7−2k の完全サンドイッチ。bound−6 は m=7 の
  BMK 自己対角線 c=k−1 と一致。
- **(5,1^k) 異常 (未解決)**: スパイク (k,z) = (1,3), (2,3), (3,1)、
  k=2 は prefix z2=1⊕σ 付き、k≥4 は非 σ なし。BMK(5) (z*=5−2k) は k=1 のみ、
  z*=7−2k は k≥2 のみ一致。m∈[2,12] 走査で同型なし (孤立)。
- **スポラディック**: (5,3)@s=8 は z1=2 のみ (z0 は d<1 で不可視)。
  (5,3,1^k) k≥1 は純 σ。

### no-1s 例外 (20 セル)

全て mixed 族の k=0 core と (5,3): (3,2)=T32(0), (3,3,2)=B5(0),
(4,2,2)=C5(0), (6,2)=TT(0), (3,2,2,2)=A5(0), (2,2,2,2,2)=E5(0), (5,3)。
s ≤ 10 の固定組成のみ。

### BMK(m) 一般化 (K3661 の拡張観察)

(m,1^k) を自己対角線 c=k−1 (bound−(m−1)) 上で走査すると、スパイク
z*=m−2k・prefix 1⊕σ・suffix σ が **m∈[2,9] 全て** (各 53 セル、計 424) で
成立。K3661 は m=6 の 1 スライスだった。全称証明は未遂 (次課題)。

### ネガティブ結果 (check_offdiag P1, 736 セル)

(m,1^k) の bound−6 対角線 (c=m+k−8) は、m=7 で BMK 自己対角線、
m=6 で GU C 対角線に一致し、それ以外では **m∈{3,4,6,8,9,10,11,12} は
全行純 σ**。スパイクを持つのは m=2 (W6)・m=7 (BMK(7))・m=5 (異常) のみ。
2 部行 (a,b,1^k) 251 行はすべてサンドイッチ形状に適合
(観測 z*: (3,2,1^k): 5−2k, (4,3,1^k): 1, (6,2,1^j): 3−2j, 他は純 σ)。

### 境界と次課題

本項は s ∈ [4,17]・z ∈ {0..5} の有限計算観察であり、MW6/L5 の全称定理を
含まない。次課題: (1) MW6/L5 定理化 (例外族が T32/TT/BMK(7) で交差し MW5
より重い)、(2) BMK(m) の全称証明、(3) (5,1^k) 異常の解明、
(4) bound−7 census (Σ′=6, E6 予想)。

## 備考

11×11 には関与しない。verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS 判定は chain-owner 専権・check.py / build.py 未実行
(PC 到達不可・scheduled task)。
