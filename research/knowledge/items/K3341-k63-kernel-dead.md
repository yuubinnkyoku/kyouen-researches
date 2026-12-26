---
id: K3341
title: "K63-KERNEL-DEAD（全称）: INERT-FREE M の q0=6 k=3 クラスが D_x=3 を取れば (z, D_y) ≠ (−3, 0)。bad-config カーネル (−3,3,0) は Dx=3 では実現不可能。正準形（u=−1 形・w_L=gα・向き O±: O+ は w_L=(9−tb,3(b+t))・w_S=(−9−tb,3(b−t))、O− は w_L=(9+tb,3(b−t))・w_S=(tb−9,3(b+t))、b>t≥2 強制）の上で、Dy=0 ⟺ {p,q} が上位2個の S であり、p=q は S=9 vs 6|S で死、close pair 内ケース (1,2)/(2,1) は z=−3−b・3−b で b=0/6 ともに死、S3≥3(b−t) なら O+ は case (3,2)/(2,3)・O− は (1,3)/(3,1) に限り、z=−3 は (3,2)O+ と (1,3)O− で V3/U3=∓(t−3)(b−3)（E1: n²=2M−(t−3)²(b−3)²）、(2,3)O+ と (3,1)O− で U3/V3=±((t+3)(b+3)−36)（E3: n²=2M−((t+3)(b+3)−36)²）に還元。E1 は (e1−18)(e2−18)=−54(t+b−3)<0 から e=min(e1,e2)∈{1..17}・t≤99 で完全列挙可能（10解・k=3 は0件）、E3 は m=n−(t−3)(b−3)>0・m(m+2(t−3)(b−3))=216(t+b−3) で t=2 は (m+108)|5616 ⟹ m≤5508、t≥4 は分母<0 が u=1 のみ m∈[19,107]・分母>0 は判別式から m≤36・t≤218 で完全列挙可能（16解・k=3 は M=12325 の z=−4 のみ）。よってカーネル実現は存在しない"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- sum-of-two-squares
- kernel-shape
aliases:
- K63-KERNEL-DEAD (proved, universal): INERT-FREE M (odd, 3 !| M, all prime factors 1 mod 4), q0=6, w0x in {1,5}, k=3 class with D_x=3. Then (z, D_y) != (-3, 0); the bad-config kernel (-3,3,0) is not realizable at Dx=3. Proof chain: (L1 canonical form) gcd is defined up to units and g -> ig, alpha -> -i alpha flips u = +1 to u = -1 while preserving w1 = g*alpha and converting Family R (|Im|=3) to |Re|=3 form, so WLOG u=-1 with w_L = g*alpha (larger A, epsilon signs aligned), g = eps(3+sigma t i), alpha = eps(3+sigma' b i), giving exactly two orientations O+ (w_L=(9-tb,3(b+t)), w_S=(-9-tb,3(b-t))) and O- (w_L=(9+tb,3(b-t)), w_S=(tb-9,3(b+t))), both forcing b > t >= 2 by S > 0; the smaller close-pair S is 3(b-t) in both. (L2 Dy=0 analysis) Dy=0 iff {y_p,y_q} are the two largest y; p=q dies (z=-S_p/3=-3 forces S_p=9 vs 6|S); (1,2)/(2,1) die (z=-3-b resp 3-b forces b=0 resp b=6, both excluded); if S3 >= 3(b-t) then O+ forces case (3,2)/(2,3) and O- forces (1,3)/(3,1); z=-3 then pins the third point's U or V: (3,2)O+ V3=U_L-18=-(t-3)(b-3) and (1,3)O- U3=V_S+18=(t-3)(b-3) give E1: n^2 = 2M - (t-3)^2(b-3)^2; (2,3)O+ U3=V_L+18=36-(t+3)(b+3) and (3,1)O- V3=U_S-18=(t+3)(b+3)-36 give E3: n^2 = 2M - ((t+3)(b+3)-36)^2. (L3 E1 complete) with X=(t+3)(b+3) odd, X^2-n^2=72tb, e1=(X-n)/2, e2=(X+n)/2, e1+e2=X, e1*e2=18tb, (e1-18)(e2-18)=-54(t+b-3)<0 so e=min in {1..17}; b=e(e-3t-9)/(e(t+3)-18t) and b>=t+2 bounds t<=99 (quadratic (18-e)t^2+(36-8e)t+(e^2-15e)<=0 at e=17); complete enumeration: exactly 10 solutions, k in {4,6,8,12,24}, none k=3. (L4 E3 complete) with X'=(t-3)(b-3), n^2-X'^2=216(t+b-3)>0 so m=n-X'>0 satisfies m(m+2X')=216(t+b-3), b=[216(t-3)+6m(t-3)-m^2]/[2m(t-3)-216]; t=2 (u=-1, denominator always negative) gives b=(m-102)/2+5616/(m+108), integrality forces (m+108) | 5616 = 2^4*3^3*13 so m<=5508; t>=4 denominator<0 branch forces u=1 (t=4) and m in [19,107]; denominator>0 branch forces m<=36 (discriminant -8m^3+16m^2+5184m+186624>=0) and t<=218; complete enumeration: exactly 16 solutions, k=3 only M=12325 with shape (Dx,Dy,z)=(3,0,-4), no kernel. Hence kernel (-3,3,0) impossible at Dx=3. Machine: lemma mode verifies the Dy=0 case-orientation bookkeeping on all 148 Dx=3 classes from the K3339 kit scan (148/148 match, cases only (3,2)O+ x71 and (1,3)O- x77, Dy=0 in 137); e1/e3 6000-bounded searches are set-equal to the complete enumerations (10/10, 16/16 including the t=2 m=5508 solution (2,2704)); all4 mode shows the four Diophantines alone (without the Dy=0 gate) already yield no kernel (79 hits, k=3 x5, kernel 0).
relations:
- type: depends_on
  target: K3339
  note: M=(t²+9)(b²+9)・close pair A-gap 18・s=1 生存（t,b 偶・3∤tb）を継承。本定理はその正準形を向き O± まで純化してカーネル排除に使う
- type: depends_on
  target: K3336
  note: k=(G−σ)/2 計数理論・K63 I型枠組みを継承
- type: depends_on
  target: K3320
  note: bad-config カーネル (−3,3,0) の定義と形状不変量 (z,Dx,Dy) の問題設定を継承
- type: refutes
  target: kernel-shape-(−3,3,0)-at-Dx3
  note: Dx=3 でのカーネル (−3,3,0) の実現可能性を否定（全称）。K3326 以来のカーネル生存可能性問題の Dx=3 レーンを閉じる
- type: related
  target: K3353
  note: Dx≡0 mod 3 のクラス定数性と Dx=3 非零最小性の文脈。本定理は Dx=3 で残る形状を (z,Dy)≠(−3,0) に制限
artifacts:
- path: research/experiments/dx3kernel-0557z-20261226/README.md
  role: experiment-report
  note: 定理チェーンの全文手証明（正準形補題・Dy=0 場合分け・E1/E3 還元・有界化証明・完全列挙結果26解の表）と4経線検証の全文書
- path: research/experiments/dx3kernel-0557z-20261226/scripts/dx3kernel.js
  role: computation
  note: 統合スクリプト（e1/e3/lemma/all4/complete モード・Node.js stdlib のみ・決定的）
- path: research/experiments/dx3kernel-0557z-20261226/outputs/dx3kernel-complete.json
  role: data
  note: E1・E3 の完全列挙結果（10+16解・k・shape・kernel フラグつき）
- path: research/experiments/dx3kernel-0557z-20261226/outputs/dx3kernel-e1-6000.json
  role: data
  note: E1 の6000有界探索（完全列挙と (t,b) 集合一致・e1/e2 因子分解形つき）
- path: research/experiments/dx3kernel-0557z-20261226/outputs/dx3kernel-e3-6000.json
  role: data
  note: E3 の6000有界探索（完全列挙と (t,b) 集合一致・f1/f2 つき・t=2 の4解を含む）
- path: research/experiments/dx3kernel-0557z-20261226/outputs/dx3kernel-lemma-148.json
  role: data
  note: K3339 キット148クラスでの Dy=0 補題簿記検証（148/148・case/orientation 分布つき）
- path: research/experiments/dx3kernel-0557z-20261226/outputs/dx3kernel-all4-2000.json
  role: data
  note: 4方程式 Diophantine 単独の補助比較（79ヒット・k=3 5件・kernel 0）
- path: research/experiments/dx3kernel-0557z-20261226/MANIFEST-sha256
  role: manifest
  note: キット全ファイルの sha256
scope: |
  適用範囲: INERT-FREE M（奇・3∤M・素因数 ≡ 1 mod 4）の q0=6・w0x∈{1,5}・k=3 クラスで Dx=3 のもの。
  結論: (z, Dy) ≠ (−3, 0)。カーネル (−3,3,0) の Dx=3 での実現不可能性（全称）。
  根拠: 手証明（正準形・Dy=0 場合分け・E1/E3 還元・解析的有界化）+ 決定的完全有限列挙
  （E1: e∈{1..17}×t≤99、E3: m≤5600×t≤222、網羅性は有界化定理で保証）。
  有限列挙は k・shape の計算にのみ使用し、列挙範囲の網羅性は手証明である。
  慣例開示: 11×11 空盤は UNKNOWN 不変・verdicts 不消費。check.py/build.py は
  repo checkout なしのため未実施（生成領域には未触達）。
evidence: |
  - scripts/dx3kernel.js complete: E1 count=10 (k3=0, kernel=0), E3 count=16 (k3=1: M=12325 shape (3,0,-4), kernel=0)
  - e1-6000 / e3-6000 bounded searches: (t,b) sets set-equal to complete enumerations (10/10, 16/16)
  - lemma mode on dx3fam-scan-100000000.json: 148/148 match, 0 bad
  - all4-2000: 79 hits, k3=5, kernel=0 (Diophantine alone insufficient, case-match needed — and even then no kernel)
  - reproducibility: e1/e3 modes byte-identical across reruns
