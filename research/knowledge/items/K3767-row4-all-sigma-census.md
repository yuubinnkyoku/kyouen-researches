---
id: K3767
title: "Row_4 all-σ 予想の有限センサス (C クラス t≤−3): C = {t<0 ∧ τ₂<0} かつ t≤−3 の全組成で Row_4(X,·) = H(y+B−4, X, y) は all-σ。0915z kit 592 組成 (s≤22, y≤110) + 0910z xcheck 978 組成 (s≤24, y≤120) で non-AS ゼロ。境界外側の child-region センサスでは P0/P1 形が出現し all-σ は t≤−3 で止まる。全称証明未遂 (K3764 U1 の d=3 ケース・U2 R3 側は open)"
kind: proposition
status: computed
date: 2026-12-29
topics:
  - grundy
  - stabilization
  - diagonal-coordinates
  - all-compositions
  - census
aliases:
  - Row_4 all-sigma conjecture
  - fourth row census
relations:
  - type: supports
    target: K3764
    note: K3764 R3 (t≤−3 ⟹ Row_4 all-σ、d=3 不可能の機構) の有限観測を s≤22 から s≤24 へ独立拡張。全称証明ではない
  - type: related
    target: K3766
    note: C 内 d≥3 ⟺ t≤−3 (K3766 系) と組み合わせると、C 内 d≥4 ⟺ Row_4 all-σ ⟺ t≤−3 が予想として一つの行にまとまる。Row_4 側の全称証明が次の目標
  - type: related
    target: K3763
    note: d≥2 クラス (t<0 ∧ τ₂<0) の定義と τ₂ パラメータを共有
artifacts:
  - path: research/experiments/row3-xcheck-0910z-20261229/verify_row3_xcheck.py
    role: verifier
    note: X10 層: C & t≤−3 全組成 s≤24, y≤120 の Row_4 all-σ センサス (0915z s≤22/y≤110 の独立拡張)
  - path: research/experiments/row3-xcheck-0910z-20261229/output/verify_row3_xcheck.txt
    role: output
  - path: research/experiments/row3-master-0915z-20261229/output/row4-conjecture-census.txt
    role: output
    note: 一次センサス 592 組成 + child-region センサス (A1/B1/C1)
  - path: research/experiments/row3-master-0915z-20261229/verify_row3.py
    role: verifier
    note: on-main リビジョンは破損 (無効 UTF-8 バイト + 未定義参照、実行不能)。センサス数値の根拠は byte-exact な出力ファイルと 0910z xcheck の再計測
experiment: research/experiments/row3-xcheck-0910z-20261229/
---

# K3767: Row_4 all-σ 予想 (C クラス t≤−3) の有限センサス

**スコープ**: pinned engine model 447f639d セマンティクス内。
Row_4(X,y) = H(y+B(X)−4, X, y)。σ = s mod 2。C = {t<0 ∧ τ₂<0}
(K3763 の d≥2 クラス、k≥3 を強制)。11×11 空盤は管轄外。

## 予想 (未証明)

C かつ t≤−3 の全組成で Row_4(X,·) は all-σ (すべての y で値 σ)。
K3766 系 (C 内 d≥3 ⟺ t≤−3) と組み合わせると、これは
**C 内 d≥4 ⟺ t≤−3** 予想に等しい。

## センサス (有限・厳密値、標本ではない)

- 0915z kit (row3-master-0915z): C & t≤−3, s≤22, y≤110 の全 592 組成、
  Row_4 形式 {AS: 592}、all-σ 違反 0。出力は git blob 94da3615… で
  byte-exact 公表済み。
- 0910z xcheck (本項): 独立実装エンジンで C & t≤−3, s≤24, y≤120 の
  全組成を再計測 (X10 層)。組成数・non-AS 形式は output 参照
  (0915z の 592 組成・範囲を上回る拡張)。
- child-region センサス (0915z、s≤19, y≤80): all-σ は t≤−3 で止まる。
  A1 (k≥5, t≤−4, τ₂≤0): {AS: 338, P0: 6}、B1 (k≥5, t≤−2, τ₂≤−2):
  {AS: 190}、C1 (k≥4, t≤−1, τ₂≤−1): {P1: 7, P0: 6, AS: 323}。
  境界の外側では P(0)/P(1) 形が出現し、t≤−3 境界の意味付けが非自明。

## 限界・次の課題

- 全称証明未遂。K3764 U1 (d≢3 mod 4) の d=3 不可能性側は本予想の
  全称化を要する。U2 の Row_4 側も open。
- 次の目標: Row_4 master classification。A1/C1 の P0/P1 出現位置から
  τ₄ の候補 (子領域則) を推定し、K3766 と同じ「実験→予想→全称証明」
  の経路を踏む。child-region の P0 6 例・P1 7 例の特定組成は
  0915z output に記録済み。

pinned engine model 447f639d セマンティクス内のみ。11×11 空盤は管轄外
(UNKNOWN 不変)。verdicts 不消費。全行 adoption-pending scratch。WIN/LOSS
判定は chain owner 専権。check.py/build.py 未実行 (PC 到達不可・scheduled task)。
