---
id: K3348
title: "K63-K2SHAPE（全称）: k=2 クラス（type M I4R1・M = 625q・q ≡ 1 mod 12 素数）の2点幾何の完全決定。π_q = a+bi（正準表示）の奇数座標 c_odd ≡ 3 mod 6・偶数座標 c_even に対して: (T1) Re(p₁) − Re(p₃) = κ·σ·30·c_odd（κ = ±1 が kx=1/5、σ = +1 が π_q ≡ (3,2),(4,3) mod 6・−1 が (3,4),(2,3)）⟹ 90 | re-gap・|re-gap| = 30·c_odd は M レベル定数。(T2) |Im(p₁) − Im(p₃)| = 30·c_even（3c_even < 4c_odd）/ 40·c_odd（3c_even > 4c_odd）⟹ 30 | im-gap（等号は q = 25t² で不可能）。(T3) G := N(gcd(p₁,p₃)) = 25q / 625 が同じ不等式で二分され、G = 25q ⟺ ε(p₁) = ε(p₃)（同じ q 共役方向）。閾値 3/4 は π5² = 3+4i の係数由来。(T4) im-gap = 30·c_even ⟺ G = 25q（相関が完全）。証明: K3347 O1 の強制 unit 有限表（kx=5 は符号反転）+ O2（軌道内 re 不変）で gap が ±30·c_odd の一次形式に落ち、im 形式は各サブケースで「定符号（±(3c_even+4c_odd)）→ ε 固定」と「自由（±(3c_even−4c_odd)）→ ε が大小で決定」に恰好分割され、生き残りの UFD 分解で gcd が 5π_q（25q）/ 5π5²,5π5c²（625）に確定する。K3346（fam1・k=3・Dx=3）と合わせ I4R1 のクラス点構造は k=3 type R non-fam1（Dx=0）を残すのみ。K3320 shape の k=2 拡張として (re-gap, im-gap, G) 三つ組を提案"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- sum-of-two-squares
- gaussian-integers
- orbit-structure
aliases:
- K63-K2SHAPE (proved, universal): for k=2 type-M I4R1 classes (M = 625q, q = 1 mod 12 prime, q >= 13, pi_q = a+bi canonical, c_odd = coordinate == 3 mod 6, c_even = the other), with p1 (orbit 1), p3 (orbit 3) the two class points of C_kx: (T1) Re(p1)-Re(p3) = kappa*sigma*30*c_odd, kappa=+1 for kx=1 / -1 for kx=5, sigma=+1 if pi_q=(3,2),(4,3) mod 6, -1 if (3,4),(2,3); hence 90 | re-gap, |re-gap| = 30*c_odd is M-level constant. (T2) |Im(p1)-Im(p3)| = 30*c_even if 3*c_even < 4*c_odd, else 40*c_odd; hence 30 | im-gap (equality 3*c_even=4*c_odd forces q = 25*t^2, impossible). (T3) G = N(gcd(p1,p3)) = 25q if 3*c_even < 4*c_odd else 625, M-level constant; equivalently G = 25q iff eps(p1) = eps(p3) (same q-conjugation direction); threshold 3/4 = |Im(pi5^2)|/Re(pi5^2). (T4) im-gap == 30*c_even iff G == 25q. PROOF: per sub-case pi_q mod 6 in {(3,2),(4,3),(3,4),(2,3)} the forced units u1 (base (1,1) = 5*pi5c^2*pi_q), u3 (base (3,1) = 5*pi5^2*pi_q) for kx=1 come from the K3347 O1 mod-6 table (kx=5 units are the negatives by O1 uniqueness); O2 makes Re(p1), Re(p3) candidate-independent, so gap(kx=1) = 5*[Re(u1*pi5c^2*pi_q) - Re(u3*pi5^2*pi_q)] is a linear form in (a,b) equal to +-30*c_odd (sigma rule), and gap(kx=5) = -gap(kx=1); the raw im forms split per sub-case into one definite-signed form +-(3*c_even + 4*c_odd) (survivor eps FIXED: raw>0 -> the (.,1)-base candidate survives -> eps=1, raw<0 -> its conjugate -> eps=0) and one free form +-(3*c_even - 4*c_odd) (eps settled by the inequality); survivors factor as p1 in {u*5*pi5c^2*pi_q, u*5*pi5^2*pi_qc}, p3 in {u'*5*pi5^2*pi_q, u'*5*pi5c^2*pi_qc}, and pairwise Gaussian gcds are 5*pi_q (norm 25q, same eps) or 5*pi5^2 / 5*pi5c^2 (norm 625, opposite eps) using gcd(pi5^2, pi5c^2) = 1 (machine-checked) and coprimality of pi_q from pi5 (N = q prime != 5); checking all 4 sub-cases gives eps1 = eps3 iff 3*c_even < 4*c_odd, uniformly. Per-M constancy of G across kx: both raw im forms negate for kx=5, both survivors flip to conjugates, both eps flip, the eps-relation is preserved. MACHINE: subcase mode = finite proof core (forced units, gap forms (+-6,0)/(0,+-6) on the odd axis, fixed/free im-form classification with FIXED_EPS {(3,2):(orb3,0), (3,4):(orb3,1), (4,3):(orb1,0), (2,3):(orb1,1)}, kx=5 unit negation, gcd(pi5^2, pi5c^2) = unit, 4x4 survivor-base gcd grounding on smallest real instance per sub-case) ALL PASS; sweep q<1e6: 9,804 classes (19,608 point pairs) fully enumerated, K3347 gate (k=2, orbits {1,3}) + T1-T4 + fixed/free eps rules + kx=5 eps flip + G per-M constancy, 0 violations (G=625: 3,998 = 40.8%, G=25q: 5,806 = 59.2%; im-gap 30*even 11,612 = 2*5,806, 40*odd 7,996 = 2*3,998, confirming T4 exactly); oos sweep q in [1e6, 1.6e6): 5,296 classes, 0 violations.
relations:
- type: depends_on
  target: K3347
  note: 軌道構造（k=2・通過軌道 {1,3}・O1 強制 unit・O2 共役ペアリング）を土台に使用。生き残りの基底分解と gap/im の一次形式は K3347 の有限表の直接の帰結
- type: related
  target: K3346
  note: fam1（k=3・type R・Dx=3）の形状決定と相補。fam1 は type M になり得ない（K3347 C3）ので k=2 クラスは全て non-fam1。I4R1 で形状未決定なのは k=3 type R non-fam1（Dx=0）のみとなる
- type: related
  target: K3320
  note: shape 定義（X, T, z, Dx, Dy・k=3 前提）の k=2 拡張として (re-gap, im-gap, G) 三つ組を提案
- type: related
  target: K3353
  note: XMOD3（Dx ≡ 0 mod 3）と直交。本項目は k=2 の2点幾何で Dx/Dy の類似不変量は re-gap/im-gap
- type: related
  target: K3354
  note: γ 計数理論との接続が次課題（k=2 での γ の値と ε 計数の関係）
artifacts:
- path: research/experiments/k2shape-0645z-20261226/README.md
  role: experiment-report
  note: 定理 T1-T4・証明 Step 1-7（強制 unit 表・一次形式・固定/自由 ε・UFD gcd）・検証設計・次課題
- path: research/experiments/k2shape-0645z-20261226/scripts/k2shape.py
  role: verification
  note: 検証器（subcase / sweep 2 モード・決定的・stdlib のみ・qmin 対応 oos 区間）
- path: research/experiments/k2shape-0645z-20261226/outputs/subcase.json
  role: data
  note: 有限証明核（4サブケースの強制 unit・gap/im 形式・固定 ε・gcd 検証・実インスタンス接地）ALL PASS
- path: research/experiments/k2shape-0645z-20261226/outputs/sweep-1000000.json
  role: data
  note: q < 1e6 全 9,804 クラス検証（違反 0・tally・サンプル）
- path: research/experiments/k2shape-0645z-20261226/outputs/sweep-oos-1600000.json
  role: data
  note: oos q ∈ [1e6, 1.6e6) 全 5,296 クラス（違反 0）
- path: research/experiments/k2shape-0645z-20261226/MANIFEST-sha256
  role: manifest
  note: 上記ファイルの sha256
---
# K63-K2SHAPE

## 主張

M = 625q（q ≡ 1 mod 12 素数・q ≥ 13）の type M クラス（k=2・軌道 {1,3}）
の2点 p₁, p₃ について、π_q = a+bi（正準表示）の奇数座標 c_odd
（≡ 3 mod 6）・偶数座標 c_even を用いて:

- **T1** Re(p₁) − Re(p₃) = κ·σ·30·c_odd。特に 90 | re-gap。
- **T2** |Im(p₁) − Im(p₃)| = 30·c_even または 40·c_odd（3c_even vs 4c_odd で決定）。
- **T3** G = N(gcd(p₁,p₃)) ∈ {625, 25q} で 3c_even < 4c_odd ⟺ G = 25q。
  同値: G = 25q ⟺ ε(p₁) = ε(p₃)。
- **T4** im-gap = 30·c_even ⟺ G = 25q。

いずれも M レベル定数（kx に依らない）。閾値 3/4 は π5² = 3+4i の係数に由来。

## 証明の骨子

K3347 O1 の強制 unit 有限表（kx=5 は符号反転）と O2（軌道内で re が候補
非依存）により、re-gap は ±30·c_odd の一次形式に落ちる。im の raw 形式は
各サブケースで「定符号（ε 固定）」+「自由（3c_even vs 4c_odd）」に恰好分割
され、生き残りの UFD 分解
p₁ ∈ {u·5π5c²π_q, u·5π5²π_qc}、p₃ ∈ {u'·5π5²π_q, u'·5π5c²π_qc}
と gcd(π5², π5c²) = 1・π_q と π5 の互いの素性から G が確定する。
全文は experiment README（Step 1-7）を参照。

## 検証

subcase（有限核）ALL PASS・sweep q<1e6 で 9,804 クラス・oos [1e6,1.6e6)
で 5,296 クラス、いずれも違反 0。T4 は tally の完全一致
（30·even = 2×G=25q 数・40·odd = 2×G=625 数）でも確認。

## 残る課題

k=3 type R non-fam1（Dx=0）の形状閉形式化・I1I5（常時 k=3）への同型解析・
一般 K の type M k=2 拡張・K3354 γ との接続。
