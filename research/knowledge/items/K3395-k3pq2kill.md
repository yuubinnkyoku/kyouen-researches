---
id: K3395
title: "PQ2-AC-DEATH・PQ2-FORM・FAM-PARITY・FAM-KILL（全称）: M = p·q² の gap-8 は (A,C) 死・(A,B)/(B,C) は族 {|r|,|s|} = {2,t}・q = t²+4・|2m±tn| = 2 に強制、族の k=3 は 4|n、正規化フレーム 2m−tn=2 の閉形式点から D_x=2 ⟺ (tn>0 なら (p,q)=(C,A)) ∨ (tn<0 なら (p,q)=(A,B))・z = −t(t−2)n−2t / (t−2)(1−t|n|)・D_y=0・z ≤ −11（sharp は (3,−4,−5,41,13)）で q0=4 kernel 3 形 (−2,2,0),(−1,2,0),(−3,2,0) が全滅。K3330 の pq² OPEN 3 項目（非標準パターン・|s|∈{1,4}・(A,B)/(A,C) ペア型）を閉鎖。合成定理 EQ-LOW（偶 q0 帯の k=3 クラスで D ≥ 4）が K3328/K3329/K3330/K3331/K3341/K3344 との合成で証明確定"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- sum-of-two-squares
- parity
aliases:
- PQ2-AC-DEATH (proved, universal): in the m-odd frame of M = p*q^2 (reps w_A = pi-bar*rho-bar^2, w_B = q*pi-bar, w_C = pi-bar*rho^2), the (A,C) conjugate pair never carries gap-8: Re(w_A) - Re(w_C) = -4rsn gives |rsn| = 2, forcing |n| = 2 and |r| = |s| = 1, i.e. q = 2 (not 1 mod 4); Re(w_A) + Re(w_C) = 2m(r^2-s^2) is odd (m odd, r^2-s^2 odd) and never +-4. Machine: pq2check B=24/40, acPairs = 0 over 1,468,800 classes.
- PQ2-FORM (proved, universal): in the m-odd frame all three reps have odd Re (Re(w_B) = qm, Re(w_A) = m(r^2-s^2) - 2nrs, Re(w_C) = m(r^2-s^2) + 2nrs, each odd), so every class point has A = +-Re_f and the gap-8 condition between different pairs reduces to exactly 6 equations |Re_f +- Re_g| = 8. Their factorizations -2s(ms+nr), 2r(mr-ns), 2s(nr-ms), 2r(mr+ns), -4rsn, 2m(r^2-s^2) with parity (m odd, n even, r,s of opposite parity) kill all cases except |s| = 2 (r odd) and |r| = 2 (s odd), forcing q = t^2+4 (t odd >= 1) and |2m +- tn| = 2. This closes K3330's OPEN items: non-standard point patterns (all sign choices are absorbed into the 6 equations by the |.| symmetry), the |s| in {1,4} families (parity death), and the (A,B)/(A,C) pair types ((A,C) dead by PQ2-AC-DEATH). The r<->s and s->-s swaps only exchange the A/C pair labels (rho -> i*rho-bar resp. rho -> rho-bar), so WLOG rho = t + 2i. Machine: pq2check B=24/40, nonFamily = 0 (all 2,944 gap-8 instances in-family).
- FAM-PARITY (proved, universal): a family class with k = 3 satisfies 4 | n: pair B (w_B = q*pi-bar, Im = -qn, q odd) contributes a point only if S = |qn| = 0 (mod 4); n = 2 (mod 4) leaves pair B inert and k <= 2. Machine: famshape proof P5, 15,250 params with n = 2 (mod 4), k != 3 for both w0x, 0 failures.
- FAM-KILL (proved, universal): by the class symmetries (m,n)->(-m,-n) and (m,n)->(m,-n) (both preserve the candidate point sets) every family class is enumerated, with shape statistics, by the normalized frame 2m - tn = 2 (m = (tn+2)/2), t odd >= 1, n = 4Z\{0}, rho = t + 2i. The closed-form class points (eps = +1; eps = -1 is the x-mirror with identical shape statistics, w0x-invariant, machine-verified) are A_A = [tn(t^2-12)+2(t^2-4)]/2, A_B = [t^3n+2t^2+4tn+8]/2, A_C = [tn(t^2+4)+2(t^2-4)]/2, S_A = |n(4-3t^2)-4t|, S_B = q|n|, S_C = |qn+4t|, with the identities A_B - A_C = 8, A_A - A_B = -8(tn+1), A_A - A_C = -8tn (machine I1: 453,000 checks, 0 failures). The pairwise x-gaps are 2, 2(tn+1), 2tn, so a 6-configuration case analysis of D_x = X - (x_p - x_q) = 2 gives: D_x = 2 iff (tn > 0 and (p,q) = (C,A)) or (tn < 0 and (p,q) = (A,B)); at t = 1 both configurations are impossible (p = B when tn > 0, q = C when tn < 0), so D_x = 2 requires t >= 3. In the two surviving configurations, z = aa_p - bb_q evaluates to z = -t(t-2)n - 2t (tn > 0) resp. z = (t-2)(1 - t|n|) (tn < 0), and p, q are exactly the top-two y points, so D_y = 0. Hence z <= -11 (tn > 0: <= -18; tn < 0: <= -11 with equality only at (t,n,m,p,q) = (3,-4,-5,41,13), M = 6929 - sharp) and D_y = 0 for every family D_x = 2 class. No q0 = 4 kernel shape (z in {-2,-1,-3} with D_y = 0, or (z,D_y) = (-1,1)) is realizable. COROLLARY (FAM-KILL-D11, proved): by the K3320 identity D = 2*max(D_y, D_x+z) - z with D_y = 0 and z <= -11, every family Dx=2 class has D = -z >= 11, with equality only at (t,n,m,p,q) = (3,-4,-5,41,13) (M = 6929); the kernel-side true bound at q0 = 4 is D >= 11, not just D >= 4 (machine: all 3,001 Dx=2 classes of the full parameter scan satisfy D = -z exactly, min D = 11). Machine: famshape proof P1 452,999 / P2,P3,P4 3,001 / scan 453,000 params 0 kernel hits, z closed form 3,001/3,001; verify 2,198 classes brute vs closed form 0 mismatches; pq2fam 74,496 classes (p prime) 0 kernel hits.
- EQ-LOW-PROVED (synthesis, proved): combining K3328 EQ-LOW-SPACE (D <= 3 on even q0 forces one of 13 shapes), K3329 (8 endpoint shapes dead), K3330 (K42c (-1,2,1) dead + FORM-REDUCTION M in {p^5, p^6, p*q^2} + INERT-FREE), K3331 (P56-DEATH: p^5/p^6 carry no gap-8), K3341+K3344 ((-3,3,0)@q0=6 dead), and this item's FAM-KILL ((-2,2,0), (-1,2,0), (-3,2,0)@q0=4 dead), all 13 shapes are excluded: every k=3 class on the even-q0 band has D >= 4. Consistent with the E-EQ-LOW census (M <= 2e7, 141,946 even-q0 classes, min D = 4, only the 10 known violators with D in {4,5}) and with M = 6929 being the smallest known Dx=2 kernel-side class (z = -11, D = 11).
relations:
- type: depends_on
  target: K3330
  note: FORM-REDUCTION（q0=4・k=3・D_x=2 ⟹ M ∈ {p⁵,p⁶,pq²}）・INERT-FREE・EQ-4 構造（各ペア 1 点寄与）を継承。本項目が PQ2-FAMILY の OPEN 3 項目（非標準パターン・|s|∈{1,4} 族・(A,B)/(A,C) ペア型）を閉鎖し族内 z ≤ −11 を全称化
- type: depends_on
  target: K3331
  note: P56-DEATH（p⁵/p⁶ は gap-8 を持たない）で pq² が強制されている前提を継承。本キットの p56 系モードは K3331 の独立相互検証（48 方程式版・フレーバー一様性非依存）
- type: depends_on
  target: K3328
  note: EQ-LOW-SPACE の 13 形オープンコア・EQ-CONF（D_x=2 ⟹ q0=4・gap-2 x ペア ⟹ gap-8 A ペア）を継承し、残り 3 形を排除して EQ-LOW を合成証明
- type: related
  target: K3329
  note: 8 端点形排除（EQ-LOW-ENDPT）との合成で 13 形が全滅
- type: related
  target: K3341
  note: q0=6 側 (−3,3,0) の排除（K3344 と合わせ）との合成で EQ-LOW の両レーンが完了
- type: related
  target: K3393
  note: 番号衝突解消（2026-12-26 0830z）: w37 round9 が 07:27:52Z（commit 201ac93a）に K3393-automorphic-a24-trade-switch-1670-new-m4-covers.md を出版済みだったのに対し、本項目は 07:45Z push の後着。AGENTS.md 後着改番規約により K3393 → K3395 へ改番（旧 K3393-k3pq2kill.md は削除・claim/log/K3328/K3330/K3331 の参照は更新済み・kit README 内の旧番号表記は MANIFEST-sha256 整合性のため歴史的記録として残す）
artifacts:
- path: research/experiments/k3pq2kill-0745z-20261226/README.md
  role: experiment-report
  note: PQ2-AC-DEATH・PQ2-FORM・FAM-PARITY・FAM-KILL・EQ-LOW-PROVED の全文書（6 方程式の因数分解と偶奇場合分け・閉形式点導出・6 配置の場合分け表・z/D_y 閉形式・sharp 例・検証体制表）
- path: research/experiments/k3pq2kill-0745z-20261226/scripts/k3gap8.js
  role: computation
  note: 5 モード検証器（p56: 48 方程式の因数分解 grid 検査と完全解・p56scan: 直探索交差検証・p56class: p ≤ 400 形式掃引・pq2check: gap-8 の族一致と (A,C) 死の全数検査・pq2fam: 族の p 素数フィルタ付き全数掃引）
- path: research/experiments/k3pq2kill-0745z-20261226/scripts/famshape.js
  role: computation
  note: 3 モード検証器（verify: brute 形状 vs 閉形式形状・scan: 全パラメータ空間の kernel hit 掃引・proof: FAM-KILL 証明ステップ I1/I2/P1/P2/P3/P4/P5 の機械検証）
- path: research/experiments/k3pq2kill-0745z-20261226/outputs/famproof-301-6000.json
  role: data
  note: proof モード結果（453,000 パラメータ・全ステップ 0 失敗・sharp 例 (3,−4,−5,41,13)）
- path: research/experiments/k3pq2kill-0745z-20261226/outputs/famshape-301-6000.json
  role: data
  note: scan 結果（D_x=2 3,001 類・z ≤ −11・D_y = 0・D ≥ 4・kernel hit 0・z 閉形式 3,001/3,001）
- path: research/experiments/k3pq2kill-0745z-20261226/outputs/pq2fam-300-6000.json
  role: data
  note: 族の p 素数フィルタ付き掃引（74,496 クラス・D_x=2 2,264 類・kernel hit 0・gap-8 ペアは常に (B,C)/(C,B)）
- path: research/experiments/k3pq2kill-0745z-20261226/outputs/pq2check-40.json
  role: data
  note: B=40 全数検査（1,468,800 クラス・gap-8 2,944 件すべて族内・acPairs = 0・kernel hit 0）
scope: PQ2-AC-DEATH・PQ2-FORM・FAM-PARITY・FAM-KILL は手証明（初等・全称・m 奇フレームとクラス対称性による正規化は候補集合の一致で正当化）。EQ-LOW は K3328/K3329/K3330/K3331/K3341/K3344 と本項目の合成定理（各依存先はすべて proved）。census（M ≤ 2×10⁷）は有限観測で証明の一部ではない。k3gap8.js の p56 系モードは K3331 の独立相互検証であり、p56 側結論の優先権は K3331 にある。系（FAM-KILL-D11）: q0=4・D_x=2 のクラスは D = −z ≥ 11（等号は M = 41·13² = 6929 のみ）で、q0=4 の kernel 側の真の下界は 11。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）
evidence: 手証明（PQ2-AC: 2 方程式の偶奇死・PQ2-FORM: 6 方程式の因数分解と 4 場合分け・FAM-PARITY: ペア B の S ≡ 0 (mod 4) 条件・FAM-KILL: 閉形式点と 3 恒等式・6 配置の場合分け・z/D_y の符号確定計算）+ 決定的機械検証（famshape proof: I1/I2 453,000・P1 452,999・P2/P3/P4 3,001・P5 15,250 すべて 0 失敗・verify: 2,198 クラス brute vs 閉形式 0 不一致・scan: kernel hit 0・z 閉形式 3,001/3,001・pq2check B=24/40: nonFamily 0・acPairs 0・pq2fam: kernel hit 0・全モード別 cwd 再実行で byte-identical）・決定的・stdlib のみ
---

# K3395: pq² 族の gap-8 構造と FAM-KILL

## 問い

K3331 で p⁵/p⁶ が死に、EQ-LOW の q0=4 kernel 3 形は pq² 側に還元された。
K3330 PQ2-FAMILY は標準パターン族内では z ≤ −11 を示したが、
非標準点パターン・|s| ∈ {1,4} 族・(A,B)/(A,C) ペア型が OPEN のまま残り、
族自体の必然性（gap-8 ⟹ 族）が証明されていなかった。本項目は
pq² 側を完全に閉じ、EQ-LOW を合成定理として確定する。

## PQ2-AC-DEATH〔全称・初等〕

M = p·q²・m 奇フレーム（class(m,n) = class(n,m) は π ↦ iπ̄ が
reps を w'_A = −i·w̄_C・w'_B = −i·w̄_B・w'_C = −i·w̄_A とすることで
候補集合が一致することによる）。reps w_A = π̄ρ̄²・w_B = qπ̄・w_C = π̄ρ²。

m 奇・n 偶では 3 rep とも Re が奇（Re(w_B) = qm・Re(w_A) = m(r²−s²) − 2nrs・
Re(w_C) = m(r²−s²) + 2nrs・r²−s² は奇）なので、クラス点の A 座標は
すべて ±Re_f であり、gap-8 条件は 6 本の方程式 |Re_f ± Re_g| = 8 に尽きる。

(A,C) ペア: Re(w_A) − Re(w_C) = −4rsn・Re(w_A) + Re(w_C) = 2m(r²−s²)。
|4rsn| = 8 ⟹ |rsn| = 2 ⟹ |n| = 2・|r| = |s| = 1 ⟹ q = 2 ≢ 1 (mod 4)。
|2m(r²−s²)| = 8 ⟹ 奇×奇 = 偶 4 は不可能。**(A,C) は gap-8 を運ばない**。∎

## PQ2-FORM〔全称・初等〕

残る 4 本: (A,B)/(B,C) の diff/sum は
−2s(ms+nr)・2r(mr−ns)・2s(nr−ms)・2r(mr+ns)。
|s| または |r| が 4 の約数 {1,2,4} に束縛され、偶奇（ms = 奇·偶など）で:

- s 奇（r 偶）: |s| = 1・|ms+nr| = 4 は奇 ≠ ±4 で死
- s 偶（r 奇）: |s| = 4 は偶 ≠ ±1 で死・|s| = 2 は可
- r 奇（s 偶）: |mr∓ns| = 4 は奇 ≠ ±4 で死
- r 偶（s 奇）: |r| = 4 は偶 ≠ ±1 で死・|r| = 2 は可

> **gap-8 ⟹ {|r|,|s|} = {2,t}（t 奇）・q = t²+4・|2m ± tn| = 2**。∎

r ↔ s（ρ ↦ iρ̄）と s ↦ −s（ρ ↦ ρ̄）は A/C ラベル交換のみなので
WLOG ρ = t + 2i。これで非標準パターン（符号全列挙）・|s| ∈ {1,4} 族・
(A,B)/(A,C) ペア型が一斉に閉じる。

## FAM-PARITY〔全称・初等〕

族で k = 3 ならペア B が点を持ち、S = |qn| ≡ 0 (mod 4)（q 奇）より
**4 | n**。n ≡ 2 (mod 4) ではペア B 不活性で k ≤ 2。∎

## FAM-KILL〔全称・初等〕

クラス対称性 (m,n) ↦ (−m,−n)・(m,n) ↦ (m,−n)（候補集合不変）で
正規化フレーム 2m − tn = 2 に落とす。閉形式点と恒等式
A_B − A_C = 8・A_A − A_B = −8(tn+1)・A_A − A_C = −8tn から
ペア間 x 差は {2, 2(tn+1), 2tn}。D_x = 2 ⟺ x_p − x_q = X − 2 の
6 配置場合分けで:

> **D_x = 2 ⟺ (tn > 0 ∧ (p,q) = (C,A)) ∨ (tn < 0 ∧ (p,q) = (A,B))**

（t = 1 は両方不可能 ⟹ D_x = 2 は t ≥ 3 のみ）。この 2 配置で

> z = −t(t−2)n − 2t（tn > 0）・z = (t−2)(1 − t|n|)（tn < 0）・D_y = 0

（p, q がちょうど y 上位 2 点）。4 | n から **z ≤ −11**
（tn < 0 の等号は (t,n,m,p,q) = (3,−4,−5,41,13) のみ・sharp）。

> **族の D_x = 2 クラスは z ≤ −11・D_y = 0 で、q0 = 4 kernel 3 形
> (−2,2,0), (−1,2,0), (−3,2,0) は実現不可能**。∎

## EQ-LOW〔合成定理〕

K3328 EQ-LOW-SPACE（13 形）+ K3329（8 端点形）+ K3330（(−1,2,1)・
FORM-REDUCTION）+ K3331（p⁵/p⁶）+ K3341/K3344（(−3,3,0)@q0=6）+
本項目（pq² 3 形）で 13 形全滅:

> **偶 q0 帯の任意の k = 3 クラスは D ≥ 4**。∎

census E-EQ-LOW（M ≤ 2×10⁷・偶 q0 141,946 類・D ≥ 4・violator 10 類）と
整合。M = 6929 = 41·13² は sharp 例そのもの（z = −11・D = 11）。

## エピステミック状態

PQ2-AC-DEATH・PQ2-FORM・FAM-PARITY・FAM-KILL は手証明（初等・全称）。
EQ-LOW は全依存先 proved の合成定理。機械検証は決定的
（全モード別 cwd 再実行で byte-identical）。K3331 の p56 系は本キットの
p56 モードで独立相互検証済み（優先権は K3331）。
11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
（repo checkout なし・慣例開示）。
