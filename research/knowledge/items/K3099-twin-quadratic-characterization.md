---
id: K3099
title: "双璧 t 値の2次特徴付け(奇数 q ノルム模型): 双璧 M-対の t 値はちょうど χ_q(t²−N(m²))=+1 を満たす t であり、h=(q+1)/2 個の非対称(ペア)値 t_P は χ_q(t²−N(m²))=−1 側。ここで N(m²)=m²·(m²)^q∈GF(q) は非平方元(相異なる t_P の計数から証明)。補題 MU: K3071 のパートナー定数は μ=ζ^d=m̄²/m²(d=Klog(τ²) mod (q+1))と同定され、トレース写像 v↦Tr(m²v) のノルム 1 トーラス上のファイバーは quadric ペア軌道 {j,d−j} そのもの(非退化円錐とアフィン直線の交点 ≤2)。これより閉形式 t_P=Tr(m²ζ^{i(P)})/2 と t_P の相異なる性(R4)の別証明が得られる。K3071 Thm 4.1 が GF(q)∖{t_P} として暗黙にしか与えていなかった双璧/非対称の分割を、単一の2次指標で明示化したもの。K3077 Thm SZ(線レベルの σ 二分法)の t 値レベル対応"
kind: proposition
status: proved
topics: [geometry, number-theory]
aliases:
- Lemma MU (mu = zeta^d): the partner-class constant of K3071 equals zeta^d = conj(m^2)/m^2 (proof: d = Klog(tau^2) mod (q+1) gives (tau^2)^{q-1} = zeta^d = conj(m2)/m2); hence Tr(m2 zeta^j) = Tr(m2 zeta^{d-j}) (orbit-constant trace), and the trace fibers on the norm-1 torus are exactly the quadric-pair orbits {j, d-j}: three distinct torus elements with equal trace would put two of them on an affine line meeting the nondegenerate conic N(x)=x^{1+q}=1 in >=3 points, impossible (on the line the norm is a genuine quadratic in the parameter). Consequences: t_P = Tr(m2 zeta^{i(P)})/2 (trace form of the K3071 formula) and the h values t_P are distinct (R4, alternative to the K3071 s+mu/s injectivity)
- Lemma TWIN (quadratic characterization): with N = N(m^2) = m2*conj(m2) in GF(q): (i) chi_q(t^2-N) = -1 implies t is an asymmetric value (the roots v = t +- s of v^2-2tv+N have s = tau_K*c for a nonsquare discriminant, conj(s) = -s, so N(v) = N and v = m2*u with u in the torus); (ii) N is a NONSQUARE (if N were a square, t = +-sqrt(N) would give two extra asymmetric values via v = t, contradicting the h distinct t_P; counting uses the classical Jacobi sum sum_x chi(x^2-c) = -1, c != 0, already used in K3071); (iii) chi_q(t^2-N) = +1 implies t is a twin (an asymmetric t would force the discriminant 4(t^2-N) to be a square and v in GF(q), making N = v^2 a square). So twins = {chi_q(t^2-N) = +1} (count (q-1)/2) and asymmetric = {chi_q(t^2-N) = -1} (count h), square-free
scope: 全奇素数 q、W(3,q) ノルム模型の非拡散 M-対。証明は初等(円錐交点計数 1 つ・古典的指標和 1 つ)で有限計算に依存しない。A²+BC(K3077 デッキ対合判別式)と t²−N(m²) の平方類の正確な関係は本項目では証明しない(K3111 で閉じ済み)。
evidence: research/experiments/oddq-twin-char-2115z-20261223/(キット一式・英語証明 notes/twin-quadratic.md)。機械検証 verify_cl_theorem.py の P1-P4 が本項目本体: q∈{3,5,7,11,13,17,19,23} フル PASS、q∈{29,37} ライト PASS(P1-P7・P11)。P5-P11 は並走 2100z 出版の CL 定理成分の独立実装による再検証。zkill の sigma_t 表(σ=−1 ⟺ 双璧、q≤31)とも整合。
relations:
- type: refines
  target: K3071
  note: t_P のトレース閉形式・μ=ζ^d の同定・R4(t_P distinct)の別証明。Thm 4.1 の双璧集合 GF(q)∖{t_P} を2次指標 χ_q(t²−N(m²)) で明示化
- type: related
  target: K3077
  note: Thm SZ(双璧 ⟺ デッキ対合楕円型 ⟺ A²+BC 非平方)の t 値レベル対応。σ と χ_q(t²−N) の符号対応は zkill sigma_t 表で q≤31 にわたり観測済み。平方類の正確な関係式は K3111 で証明済み(χ_q(t²−N(m²))=−χ_q(A²+BC))
- type: related
  target: K3079
  note: CL 分類の m=h 解族 y(t)=1−ρχ_q(t−t*) は双璧 t* で添字づけられる。本項目がその添字集合を明示的に特徴づける
- type: related
  target: K3078
  note: C' DFS の混合ペア宇宙(双璧を除外した非対称ペア集合)は本特徴付けの χ=−1 側
artifacts:
- path: research/experiments/oddq-twin-char-2115z-20261223/scripts/verify_cl_theorem.py
  role: verifier
  note: P1-P11(P1-P4=本項目、P5-P11=CL 成分の独立再検証、SKIP_COLLAPSE=1 でライトモード)
- path: research/experiments/oddq-twin-char-2115z-20261223/notes/twin-quadratic.md
  role: proof-note
  note: 証明本文(英語)
---

# 双璧 t 値の2次特徴付け

K3071 Thm 4.1 は非拡散 M-対 ↔ t ∈ GF(q) の全単射を確定し、非対称 M-対が
{t_P} を、双璧 M-対が GF(q)∖{t_P} を取るところまで証明したが、
「どの t が双璧か」の明示的特徴づけは残っていた(同 item の備考も
「計数で十分」とする暗黙の処理)。本項目はこれを単一の2次指標で閉じる:

- **双璧 ⟺ χ_q(t² − N(m²)) = +1**、非対称 ⟺ = −1。
- N(m²) = m²·(m²)^q ∈ GF(q) は非平方元(これ自体が R4 からの系)。

証明の骨子:

1. **補題 MU**: μ = ζ^d = m̄²/m²。d = Klog(τ²) mod (q+1) の定義から
   (τ²)^{q−1} = ζ^d、一方 m̄²/m² = τ^{2(q−1)}。よってペアの 2 つの
   s 値の積 μ = ζ^d。この対称性から Tr(m²ζ^j) = Tr(m²ζ^{d−j})
   (軌道上でトレース一定)。ファイバーが 3 点を持てば、そのうち 2 点が
   アフィン直線上に乗り、ノルム 1 トーラス(非退化円錐)との交点が
   3 点以上になる矛盾。ゆえファイバー = 軌道 {j, d−j}。
   t_P = Tr(m²ζ^{i(P)})/2 が閉形式として従い、t_P の相異なる性(R4)も
   別証明される(K3071 の s+μ/s 単射性と独立な経路)。
2. **補題 TWIN**: 判別式 t²−N の指標で場合分け。χ=−1 なら判別式の
   平方根 s が τ_K GF(q) 側に落ち、v = t±s が N(v)=N・Tr(v)=2t を
   満たすため t は非対称値。N が平方元なら t=±√N が余分な非対称値を
   作り計数矛盾(R4 より |T|=h)。χ=+1 なら v ∈ GF(q) が強制され
   N=v² が平方元となる矛盾。∎

備考:

- 双璧個数 (q−1)/2・非対称個数 h が、K3071 の計数と独立に
  指標和から落ちる。
- K3077 Thm SZ との接続: 線レベルでは双璧 ⟺ A²+BC 非平方(楕円型)。
  t レベルでは双璧 ⟺ t²−N 平方。両者の平方類の正確な関係式は K3111 で閉じ済み
  (t²−N(m²)=4D²(A²+BC)、4D² は固定非平方)。K3109(2350z proved)
  経由の第2独立証明ルートも完成(K3077 Thm SZ + K3111 + K3109 ⟹
  Lemma TWIN)。
- CL(K3079、2100z で証明済み)の m=h 解族の添字である双璧集合が、
  本項目で初めて明示的に書けた。
