---
id: K3519
title: "UNIVERSAL ROWS: 行 z<=s-1 の [0,z+1] 窓は全マルチセットで普遍パターン (0,2,0,2,...,1)・補題AB (A/B子の普遍値 2(u mod 2)) による降下完結・L1(s) 全称・MERGE-GENERAL 全称証明の完成 (K3510 を proved へ昇格)"
kind: proposition
status: proved
topics: [grundy, residual-games]
aliases:
  - "UNIVERSAL ROWS (2026-12-27 0645z, PROVED universal by hand): for EVERY multiset X of tokens >=1 with |X|>=2, s=sum(X), and EVERY z with 0<=z<=s-1: H(t;X;z) = 2*(t mod 2) for all 0<=t<=z, and H(z+1;X;z) = 1. The [0,z+1] window of every row is a completely X-independent universal pattern (the window does not even involve s beyond s>=z+1). Key Lemma AB (proved): every A-child (token decrement) and every B-child (remove a 1, z+1) of (t;X;z) with t<=z+1, z<=s-1, takes the universal value 2*((t-1) mod 2) — via S(s-1)(c) rows (z<=s-2), pre-merge PM-NEAR rows (z=s-1 for A, z=s-2 for B), merge rows v(s-1,s,u) (z=s-1 for B), and K0832 regimes for single-token B-children (X=(x,1)). The mex then collapses to {2(u mod 2), 1 XOR w_{z-1}(u)} and regenerates the pattern from row z-1 alone; the bottom z=0 is mex{0}=1 since all children have R=0. COROLLARY L1-UNIVERSAL (proved): rho=H(.;X;s-1) satisfies L1(s) for every X — in the stronger form rho(t)=2(t mod 2) for t<=s-1 and rho(s)=1 for BOTH parities of s. This was exactly the remaining gap of the K3511 descent program. COROLLARY PM-NEAR-UNIVERSAL (proved, via K3511 Theorem N): row z=s equals PM(s,.) on [0,M(s)] for every X. COROLLARY MERGE-GENERAL-UNIVERSAL (proved, via K3511 Theorems R/F/G + K3510 Theorem A/Lemma T, strong induction on s with the K0832 base): H(R;X;z)=v(s,z,R) for ALL X (|X|>=2), ALL z>=s+1, ALL R>=0 — K3510's main conjecture is now PROVED universally (sum-invariance: the fiber collapses to a single token of height s). REMAINING OPEN (not covered): the far structure beyond the universal window — PM-EXACT-IF-1 (1 in X => row s = PM everywhere) and the general far-2 count rule K=floor((min+s%2-1)/2) remain conjectural for |X|>=3 (s<=18 complete verification stands; Theorem F reduces positions to rho's far region t>=s+1, outside the window; the TWO-TOKEN case is PROVED unconditionally in K3512 by K3502 extraction, and the general case is a theorem conditional on the PM-COLLAPSE conjecture per K3512). Machine: 364k pts bad 0 (U1 complete s=3..18 all 1576 multisets + spots s=19,20; U2 Lemma-AB all A/B children s<=12; U2b symbolic ingredients s<=40; U3 mex-step; U4 L1; U5 PM-NEAR; U6 merge rows s=19,20 beyond old scope; U7 all-ones CF cross), independent Python implementation 18,459 pts bad 0, tamper 5/5 detected, deterministic byte-identical audit"
relations:
- type: depends_on
  target: K0832
  note: 単一トークン閉形式v(x,z,R) (proved)。帰納の基底・B子単一トークン (X=(x,1)) の全レジーム値・c_s(t)=v(s-1,s,t) の正体
- type: depends_on
  target: K3510
  note: 同項目内の手証明済み部品 Theorem A (pre-merge行制約⟹merge行 z=s+1) と Lemma T (merge行の鎖) を証明の組み立てに使用。主予想MERGE-GENERALの証明部品として依存 (証明自体は本項目が閉じる)
- type: depends_on
  target: K3511
  note: 手証明済み還元定理群 R (ROW-RECURSION)・F (FAR-ZONE値域)・N (NEAR-EQUIV: L1⟺行sの近傍PM一致)・G (merge at s-1+L1+遠方値域⟹MERGE-GENERAL at s) を組み立てに使用
- type: proves
  target: K3510
  note: K3510の主予想MERGE-GENERAL (任意マルチセット|X|>=2・z>=sum+1でH=v(sum,z,R)) を全称で証明。conjectured→proved昇格。PM-EXACT-IF-1・far-2位置個数はK3510内で引き続き予想
- type: related
  target: K3511
  note: 同項目の降下プログラム (L1→L2→...→行1) を補題ABで直接完結。L1(s)・PM-NEAR・MERGE-GENERAL還元がすべて無条件化。far-2個数規則・PM-EXACT-IF-1 (遠方を含む完全形) は普遍窓[0,z+1]の外で引き続き予想
- type: related
  target: K3509
  note: 全1族CF (proved) との交差検査 (U7: CF=pattern=engine・k<=20)。全1族merge閾値 z>=k+1 はMERGE-GENERAL全称の特殊例
- type: related
  target: K1312
  note: T-CSUM tail定理 (proved)。U6電池のmerge行走査範囲 R<=s+z+n-2 の完全性の根拠 (証明本体には不使用)
- type: related
  target: K3513
  note: 1-free族のband (2トークンbody支配・全域R) と本定理の普遍窓 (低t限定・全族) は補完的。band内の行の値の普遍窓部分が本定理で説明される
- type: related
  target: K3520
  note: 同日続編 (addendum)。c_s–PM恒等式 (1点例外・機械が検出)・HAS-1還元・FAR-EQUIV・ODD-EXACT (奇数和のPM-EXACT-IF-1全称証明)・EVEN-EXACT (偶数和・1が2個以上) が本定理を土台に証明された。例外点c_s(s)=0がODD-EXACTの証明の要
artifacts:
- path: research/experiments/universal-rows-0645z-20261227/verify.js
  role: verifier
  note: 主検証器 (U0-U7・TAMPL・fail-closed・決定的)。約36.4万点 bad 0・改ざん5種全検知
- path: research/experiments/universal-rows-0645z-20261227/report.md
  role: proof
  note: 正本記録 (定理U・補題ABの完全手証明・系の組み立て・電池・限界)
- path: research/experiments/universal-rows-0645z-20261227/xcheck.py
  role: verifier
  note: 独立Python実装 (別コード経路) による交差検証。18,459点 bad 0
- path: research/experiments/universal-rows-0645z-20261227/output/audit.json
  role: data
  note: verify.js実測値正本 (ALL-PASS・2回実行byte-identical・sha256 d8959c1f...)
- path: research/experiments/universal-rows-0645z-20261227/output/xcheck.txt
  role: data
  note: Python交差検証正本 (18,459点 bad 0)
- path: research/experiments/universal-rows-0645z-20261227/engine.js
  role: verifier
  note: 生残余エンジン (K3511キットとsha256一致 865b2f71...)
- path: research/experiments/universal-rows-0645z-20261227/vtoken.js
  role: verifier
  note: K0832閉形式vの転写 (K3511キットとsha256一致 0be18a3d...)
- path: research/experiments/universal-rows-0645z-20261227/cf.js
  role: verifier
  note: K3509全1族CF (U7交差検査用・K3511キットとsha256一致 cc006de0...)
- path: research/experiments/universal-rows-0645z-20261227/MANIFEST-sha256
  role: data
  note: kit全ファイルsha256正本
- path: research/log/2026-12-27-universal-rows.md
  role: log
  note: 実行記録 (発見経緯・証明組み立て・教訓)
scope: >-
  κ=1残余ゲームH(R;X;z)の任意マルチセットX (|X|>=2) について (1) UNIVERSAL ROWS:
  すべての z<=sum(X)-1 で行zの[0,z+1]窓がX非依存の普遍パターン
  (H(t;X;z)=2(t mod 2) for t<=z・H(z+1;X;z)=1) になるという全称定理 (手証明・proved)、
  (2) 補題AB (A/B子の普遍値2(u mod 2)・全ケース分け手証明)、(3) 系としてのL1(s)全称・
  PM-NEAR全称・MERGE-GENERAL全称証明 (K3510主予想の昇格・出版済み手証明部品
  K3510 Theorem A/Lemma T・K3511定理R/F/N/G + K0832によるs強帰納)、(4) 機械検証
  (s<=18完全+スポット・独立Python実装・改ざん電池・決定性)。far-2位置・個数規則・
  PM-EXACT-IF-1 (遠方を含む完全形) は普遍窓の外で予想のまま。
  標準11×11の空盤・二石rootは範囲外かつUNKNOWNのまま。
evidence: >-
  手証明: 定理U (s強帰納+S(s)内z帰納・補題ABでmexが2値に崩壊・下底z=0はmex{0}=1が自動)・
  補題AB (A子: z<=s-2はS(s-1)(c)・z=s-1はpre-merge PM-NEAR。B子: |X''|>=2は
  S(s-1)(c)/PM-NEAR/merge行v(s-1,s,u)・|X''|=1はK0832全レジーム。全ケース2(u mod 2))。
  電池 (node・決定的・fail-closed・2回実行byte-identical): U0 H vs Hraw 770点。
  U1 UNIVERSAL ROWS s=3..18全1,576族・全z・全t: 225,011点 bad 0 + s=19,20スポット14族
  2,822点 bad 0。U2 補題AB (全A/B子の実際の値) s=3..12: 35,507点 bad 0。
  U2b 記号成分 (PM(s-1,u)・v(s-1,s,u)・単一トークンB子v(s-1,z+1,u)) s<=40:
  13,110点 bad 0。U3 mex-step (行再帰の実機確認) s=3..12: 14,360点 bad 0。
  U4 L1系 s=3..18: 24,891点 bad 0。U5 PM-NEAR s=3..18: 26,468点+s=19,20スポット166点
  bad 0。U6 merge行 s=19,20 (旧scope外・R<=s+z+n-2でK1312により完全): 1,140点 bad 0。
  U7 全1族CF交差 k=3..20: 1,743点 bad 0 (CF=pattern=engine)。TAMPL改ざん5種
  (錨1→0・偶奇反転・錨シフト・錨→2・範囲縮小) 5/5検知。独立Python実装 (別コード経路):
  18,459点 bad 0。決定性: audit.json 2回実行byte-identical
  (sha256 d8959c1f3c462db8bff4fe97455a600ebd9245c44ceef1295a1fc7edb710d880)。
  check.py/build.py 未実行 (慣例開示)。
---

# UNIVERSAL ROWS: 行 z<=s-1 の普遍パターンと MERGE-GENERAL 全称証明 (K3519)

## 命題 (全称・手証明・proved)

**定理U.** 任意のマルチセット X (|X|>=2, s=sum(X))・任意の z (0<=z<=s-1) に対して

  (P1) H(t; X; z) = 2·(t mod 2)   (0 <= t <= z)
  (P2) H(z+1; X; z) = 1

行 z の [0, z+1] 窓は X に完全に依存しない (s >= z+1 だけ必要)。

**補題AB (証明の鍵).** (t;X;z) (t<=z+1, z<=s-1) の A/B子はすべて 2·((t-1) mod 2)。
A子: z<=s-2 なら S(s-1)(c) の行・z=s-1 なら sum s-1 ファイバーの pre-merge 行
(PM-NEAR)。B子: |X\\{1}|>=2 なら S(s-1)(c)/pre-merge/merge 行・|X\\{1}|=1
(X=(x,1)) なら K0832 の全レジーム。いずれも u=t-1<=z で 2(u mod 2)。

**系1 (L1 全称).** rho = H(·;X;s-1) はすべての X で L1(s) を満たす (強い形:
rho(t)=2(t mod 2) for t<=s-1・rho(s)=1 が s 奇偶両方で成立)。K3511 降下プログラム
の残ギャップだった「L1(s) 制約の全称証明」がこの形で閉じた。

**系2 (PM-NEAR 全称).** 行 z=s は [0, M(s)] で PM(s,·) と一致 (系1 + K3511 定理N)。

**系3 (MERGE-GENERAL 全称).** すべての X (|X|>=2)・z>=s+1・R>=0 で
H(R;X;z)=v(s,z,R)。s強帰納 (K0832 基底) + K3511 定理R/F/G + K3510 Theorem A/Lemma T。
**K3510 の主予想が全称で proved に昇格** (sum不変性・ファイバーの単一トークン崩壊)。

## 証明の構造

s強帰納で S(s) = {(c) UNIVERSAL ROWS・(n) PM-NEAR・(a) MERGE-GENERAL at s} を
同時に確立する。(c) は z 昇順の帰納法で、各 mex は補題ABにより
{2(u mod 2), 1⊕w_{z-1}(u)} の2値に崩壊し、行 z-1 だけを初期条件として普遍パターンを
再生する。下底 z=0 は子がすべて R=0 (値0) のため mex{0}=1 が自動成立
(K3511 の下底補題と整合するが不要になる)。(n) は (c) の z=s-1 + 定理N、
(a) は (n) + 定理G (+ Theorem A/Lemma T)。

## 検証

約36.4万点 (node) + 1.8万点 (独立Python実装) bad 0・改ざん5種全検知・決定的
byte-identical。正本は [実験report](../../experiments/universal-rows-0645z-20261227/report.md)
と audit.json / xcheck.txt。

## 残る未解決 (普遍窓 [0,z+1] の外)

- rho の遠方構造 (t>=s+1): 2形法則・far-2 位置の源。定理F により
  h_s(R)=2 ⟺ rho(R-1)=(s-1)%2 に還元済み。
- PM-EXACT-IF-1 (1∈X ⟹ 行 s = PM 全域) と一般族の far-2 個数規則
  K=floor((min+s%2-1)/2): 予想のまま (s<=18 完全検証済み)。2トークン族の個数規則は
  K3512 で K3502 抽出により無条件 proved・一般族は PM-COLLAPSE 予想に条件付き (K3512)。
- 標準11×11の空盤・二石rootは本結果から従わずUNKNOWNのまま。
  verdicts不消費・adoption-pending。
- check.py/build.py 未実行 (慣例開示)。
