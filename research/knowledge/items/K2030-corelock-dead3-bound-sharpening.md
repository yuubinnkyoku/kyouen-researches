---
id: K2030
title: コアロック補題 (DEAD3) と neither-orbit 上界の 25,052 への精密化
kind: proposition
status: proved
topics: [geometry]
aliases: [core-lock-lemma, DEAD3]
relations:
  - {type: depends_on, target: K1994, note: 実現点の類契約 (g,z)・単位成分モデル・σ=±3pq 判定}
  - {type: depends_on, target: K2028, note: 命題C (S_p 閉形式)・hardFpp 定義・系D2 (DEAD2, j2=t は非実現)}
  - {type: extends, target: K2028, note: neither-orbit 上界 39,390→37,932 (系D2) を 25,052 へ精密化}
artifacts:
  - {path: research/experiments/e11-corelock-realization-20261210/README.md, role: source, note: 補題の証明と 95 分岐適用・上界の内訳}
  - {path: research/experiments/e11-corelock-realization-20261210/scripts/e11_corelock.js, role: verifier, note: Δ3 列挙・積構造・507 点ロック検証 (E11_TOTAL_BAD=0, 2 実行 byte-identical)}
date: 2026-12-10
---

# コアロック補題 (DEAD3) と neither-orbit 上界 25,052

## 主張

分岐 (sign, p, q)（C=p∓q, P=pq, gcd(C,P)=1）、aL=9P±2C², cL=∓2C²,
N′=aL·cL, Δ′=aL·P。実現点は (E): aL·w²−P·r²=cL を満たし、
X=aL·w, g=gcd(X,r), M=|N′|/g², z≡X₁r₁⁻¹ (mod M), z²≡Δ′ (mod M)
（K1994 の類契約）。

**補題（コアロック）**: 素数 ℓ が

    v_ℓ(aL) > v_ℓ(cL) ≥ v_ℓ(P) かつ v_ℓ(cL) − v_ℓ(P) が偶

を満たすなら、(E) の任意の整数解 (w,r) に対して

    j_ℓ := v_ℓ(g) = (v_ℓ(cL) − v_ℓ(P))/2  かつ  v_ℓ(z) ≥ v_ℓ(aL) − j_ℓ

が成り立つ。ここで g=gcd(aL·w, r)、z は上の類契約の z。

**証明**: v_ℓ(aL)>v_ℓ(cL) より (E) の左辺で ℓ 付値の小さい側が
v_ℓ(P·r²) でなければならず、それがちょうど v_ℓ(cL) に等しい：
v_ℓ(P)+2v_ℓ(r)=v_ℓ(cL)（v_ℓ(aL·w²)>v_ℓ(cL) なら左辺は ℓ で割り切れ
v_ℓ(cL) を超えない）。ゆえ v_ℓ(r)=(v_ℓ(cL)−v_ℓ(P))/2。j_ℓ=v_ℓ(g)=
min(v_ℓ(aL·w), v_ℓ(r)) だが v_ℓ(aL·w)≥v_ℓ(aL)>v_ℓ(cL)−v_ℓ(P)≥v_ℓ(r)
（仮定の偶性より v_ℓ(cL)−v_ℓ(P)≥0、実際 v_ℓ(aL)≥v_ℓ(r)+1 を確認：
v_ℓ(aL)>v_ℓ(cL)≥2v_ℓ(r)+v_ℓ(P)≥2v_ℓ(r) より v_ℓ(aL)−v_ℓ(r)>v_ℓ(r)≥0、
特に v_ℓ(aL·w)>v_ℓ(r)）なので j_ℓ=v_ℓ(r)。次に X₁=X/g, r₁=r/g は
ℓ で X₁ が ℓ^{v_ℓ(aL)−j_ℓ} 以上を持ち、r₁ は ℓ と互いに素。z≡X₁r₁⁻¹
(mod M) で v_ℓ(M)=v_ℓ(N′)−2j_ℓ≥v_ℓ(aL)−j_ℓ+v_ℓ(cL)−v_ℓ(P)≥v_ℓ(aL)−j_ℓ
より v_ℓ(z)≥v_ℓ(aL)−j_ℓ。∎

**適用類型**（95 候補分岐で完全に特徴づけ、e11 で機械確認）:

- **奇コア**: ℓ^V‖aL (V≥2), ℓ∤P, ℓ∤C。このとき v_ℓ(cL)=0=v_ℓ(P)
  なので補題の仮定は (v_ℓ(cL)−v_ℓ(P))/2=0、すなわち **実現点は常に
  j_ℓ=0 かつ z_ℓ≡0 (mod ℓ^V)**。z²≡Δ′ (mod ℓ^V) の解のうち
  z≡0 (mod ℓ^{⌈V/2⌉}) を満たすものは S_ℓ=Σ_{i=0}^{⌊V/2⌋}ℓ^i 個の
  列挙解の中でちょうど 1 個（生存解）。残り S_ℓ−1 個の z 成分を持つ
  クラスは実現点を一切持たない（DEAD3）。
- **core-2**: C 奇・P 偶・v₂(P)=1・A=v₂(aL)≥2。v₂(cL)=1=v₂(P) より
  **j₂=0 かつ z₂≡0 (mod 2^A)**。生存 2 個（z₂∈{0,2^A} mod 2^{A+1}）/
  S₂=Σ_{i=0}^{⌊(A+1)/2⌋}2^i 個。v₂(P)=2 なら aL=9P±2C² の 2 付値解析から
  常に A=1 となり本補題の対象外（95 分岐で確認済み）。
- V=1（奇コア）では z²≡Δ′ (mod ℓ) が z²≡0 (mod ℓ) となり列挙解は
  z≡0 の 1 個のみ（S_ℓ=1）で生存解と一致、Δ=0（自明）。A=1 (core-2)
  も同様に自明。V≥2・A≥2 が非自明な適用範囲。
- 3 単位・2 単位は v_p(aL)≤v_p(cL) のため補題の適用外（K2028 の
  Lemma K′/K″/V が担う）。

**積構造**（系）: heavy コア成分は σ を持たず type/hard 分類と独立
であるため、コアロック違反は type 一様に分布する。heavy コア集合
H を持つ分岐の hardFpp クラスのうち違反クラス数は

    Δ₃ = hardFpp × (1 − ∏_{ℓ∈H} s_ℓ/S_ℓ)

（s_ℓ=生存数: 奇コア 1, core-2 は 2）。e11 で全 20 heavy 分岐について
列挙値と一致（60/60 type 別検査セル）。

## 系（上界の精密化、K2028 系D2 の延長）

neither-orbit クラスは hardFpp（MIXED・両側 cap-hard）に属する
（K2028 の上界妥当性の前提、e11 で window 4 neither 点が 4/4 で確認）。
hardFpp クラスのうち DEAD2（j₂=t, K2028 系D2）と DEAD3（本補題違反）は
実現点を持たないため neither になり得ない。95 分岐の pinned census
（K2029, 117,170 クラス）上で

    #neither ≤ hardFpp − DEAD2 − DEAD3 = 39,390 − 1,458 − 13,190 + 310(重複) = **25,052**

（DEAD2∩DEAD3 の 310 クラスの二重引きを排除した正確な per-branch 和。
単純差 24,742 は過大引き）。live クラス（非DEAD・j₂≠t・ロック適合）は
73,142 → 45,692。heavy コア保有は 20/95 分岐（5²×9, 17², 41², 2²(core-2)×11
など）。最大の寄与: neg(17305348,12046613) 4788→114 (41²),
pos(301729,60817) 5604→896 (5², DEAD2 込み), pos(577,145) 1296→72 (17²),
pos(5473,1) 1716→280 (5²), neg(252601,127513) 360→48 (5²)。

## 根拠と限界

- 補題は上記の付値論証による紙証明（量化は仮定を満たす全分岐・全実現点）。
- Δ₃・上界 25,052 は pinned 95 分岐 universe 上の有限計算
  （K2029 センサスの独立再実装で全列挙、e11 kit・2 実行 byte-identical・
  E11_TOTAL_BAD=0）。実現判定（LMM/PQa による main/flip/both/neither の
  完全決定）は含まず、neither-orbit の全体像は残る。
- 11×11 空盤は UNKNOWN・verdicts 不消費・WIN/LOSS 裁定は chain owner。
- check.py/build.py は repo checkout なし環境のため未実行（慣例開示）。
