---
id: K2606
title: "偶数q0 L4 センサス（212,108 類・M 奇数 114,772 類は違反ゼロ・最小 slack 1）+ 定理A: ケース3飽和の分類を全 q0≥3 に拡張（A 偶 ⟹ q0=B 奇・A 奇 ⟹ q0=2B かつ M=A²+(2mB−A)²≡2 mod 4・系として M 奇数のケース3飽和は全 q0 で不可能）+ L4 は v₂(M)=1 で偽（反例 16 類・すべて 2·奇²・ケース3 A 奇分支の実現・Python で A/B/M 恒等式数値確認）+ E1 直接/E1 像/E2/L3p の全称化（短証明・センサスで機械検証: 4|M の原始類不存在・v₂=1 の像退化の全称化・M 奇数の像分裂=偶奇部分の点集合同一・ncut5(D)=ndiagMin(部分)/2+1）+ witness 15/15 v₂ パターン（k≡0 mod 4 ⟹ M 奇 8/8・k≡2 mod 4 ⟹ v₂=1 7/7・像は点数<5 でブロック）+ L4 偶数版の唯一の open はケース2飽和（L1 パリティが q0 偶で不成立・ニアミス例 q0=4/M=65 は 4 点で不成立）"
kind: proposition
status: proved
topics:
- doubling
- census
- number-theory
- l4-lemma
- image-degeneration
- first-appearance
aliases:
- even-q0 L4 census (0120z second round): over all primitive classes with >=5 points, even q0 in {4..64}, M in [5,1e6], M not congruent to 0 or 3 mod 4 (212,108 classes = 114,772 odd M + 97,336 v2(M)=1), the L4 inequality ndiagMin <= 2*ncut5-4 holds for EVERY odd-M class (0 violations, min slack 1, 24 classes at slack 1, min case q0=4 M=51145 rho=(0,1) n=74 nd=143) and FAILS for exactly 16 v2(M)=1 classes, all at slack -2 (saturation ndiag = 2n-2), all with the case-3 signature (square bbox, diagonal corner pair in the span-argmin 5-subset), all M = 2*(odd)^2 (84050=2*205^2, 638450=2*565^2, 791282=2*629^2, 949442=2*689^2, all odd prime factors 1 mod 4), q0 in {4,6}, 4 conjugates each; min case q0=6 M=84050 rho=(5,1) n=53 nd=104; hence L4 genuinely requires odd M, not just primitivity (MUT-C on the reduced grid confirms: dropping the primitivity filter lets imprimitive classes violate down to slack -1)
- Theorem A (case-3 saturation classification, all q0 >= 3, hand proof extending K2563): K2563's case-3 machinery (mirror rho across the SW-NE bisector, fixed points <= 1 since two lattice fixed points force q0 | 2w0 hence q0 <= 2 for ANY q0, boundary intersection {SW,NE} since a second boundary point forces tau integer hence a half-integer center hence q0 <= 2, three interior points, and tau = 2(cx-x0) = A/B reduced rational from the fixed point p*) is q0-independent; the new key lemma is primitivity iff the center POINT-denominator equals q0 (gcd(w0x,w0y,q0)=1 iff lcm of reduced coordinate denominators = q0), which pins q0 from tau: A even => both center coordinates have reduced denominator B (B odd) => q0 = B is ODD (and for odd q0, L1 gives m even and M = 2A'^2 - 2mA'B + m^2B^2 even, K2563's original kill); A odd => both coordinates have reduced denominator 2B (2mB-A odd) => q0 = 2B AND M = q0^2 * r^2 = A^2 + (2mB-A)^2 = odd^2 + odd^2 = 2 mod 4, i.e. v2(M)=1
- Corollary A1 (proved): case-3 saturation of a primitive class with ODD M is impossible at EVERY q0 >= 3 (odd q0: K2563's two kills; even q0: A even forces q0 = B odd, contradicting even q0; A odd forces M = 2 mod 4, contradicting odd M). Corollary A2 (machine-confirmed on the 16 counterexamples): the A-odd branch is exactly realized by the v2(M)=1 violations; the independent Python verifier checks A odd, B = q0/2, and M = A^2 + (2mB-A)^2 numerically for all 16 (e.g. q0=6, m=52, A=289, B=3: 289^2 + 23^2 = 84050)
- E1-direct (theorem, one line): M = 0 mod 4 => every rep z has both coordinates even (squares mod 4 in {0,1} summing to 0) => residues mod even q0 are both even => gcd >= 2 => NO primitive class of 4|M exists at any even q0; census machine-check: 12,459 M values in [8,2e5] with reps x q0 in {4..64} even, 0 primitive classes (Python independent recount matches 12,459/0)
- E1-image (theorem, one line, universalizes K2588's (78,156) image degeneration): v2(M)=1 => every rep z has both coordinates odd => (1+i)z = (zx-zy, zx+zy) has both coordinates even => ALL image residues mod 2q0 are imprimitive; census: 97,336/97,336 classes, 0 primitive image residues
- E2 (theorem): for odd M, z = (odd,even) or (even,odd) so (1+i)z is (odd,odd); points P with even Px-Py (part C0) have image reps in the SINGLE residue class -w0' mod 2q0 (w0' = (w0x-w0y, w0x+w0y)) and the image class point set equals T(C0) up to integer translation, where T(x,y) = ((x-y)/2,(x+y)/2); part C1 lands in residue q0 - w0' and equals T(C1) - (1/2,1/2) up to integer translation; image primitivity is also a theorem (an odd p | q0 dividing both image coords would divide w0x, w0y, contradicting primitivity; p=2 excluded by parity); census: 114,772/114,772 point-set exact matches, 0 image-primitivity failures
- L3p (theorem): T rescales the (u,v) = (x-y,x+y) diagonal coordinates by exactly 1/2, so span(T(S)) = ndiag(S)/2 for every 5-subset S, and with E2's translation invariance ncut5(D) = ndiagMin(part)/2 + 1 universally; census: 24,960 admissible image parts checked, 0 failures
- witness analysis (finite observation, 15/15): for every even k in 60..88 the published witness M's primitive classes attain min ncut5 = first(k) exactly; the v2 pattern is perfect: k = 0 mod 4 => witness M odd (8/8), k = 2 mod 4 => v2(witness M) = 1 (7/7); every winner class has positive L4 slack (12..87), splits (Px-Py)-parity into 2+3 or 2+4, and its images are point-count-inadmissible (< 5 points; k = 0 mod 4 images all primitive, k = 2 mod 4 images all imprimitive per the E1-image theorem); conditional consistency note (heuristic, NOT a theorem): if L4-even and the image theorems hold, an odd-M winner at k = 2 mod 4 with an admissible image part would force first(2k) <= first(k)-1, contradicting the dichotomy, so the observed v2=1 winners are the consistent alternative
- fragility quantification: 24,960 admissible (>=5 point) image parts exist in the census (min nD = 22 vs first(8) = 17), so point-count blocking is NOT the general mechanism; all 24,960 satisfy nD >= first(2q0) and all 212,108 classes satisfy n >= first(q0) (120 exactly at first; per-q0 min ncut5 = first(q0) for every even q0 in 4..46 whose winner M lies in the census range)
- the ONLY remaining gap for L4-even (odd M): case-2 saturation ndiag(Q*) = 2n-3 with W = n-1, H = n-2; killed at odd q0 by L1 parity (ndiag always even) but L1 fails at even q0 (u, v parities unconstrained); denominator algebra alone cannot close it: the near-miss q0=4, M=65, w0=(8,1) (primitive, point denominator 4) has its circle through SW=(0,0) and NE=(3,2) of a 3x2 bbox (bisector equation 2m*cx+2h*cy = m^2+h^2 exact) but the class has only 4 points; census: 0 realizations in 114,772 classes (min slack 1)
relations:
- type: extends
  target: K2563
  note: L4（ndiagMin ≤ 2·ncut5 − 4）のケース3分析を全 q0≥3 に拡張（定理A）。K2563 の偶奇 2 殺しを「A 偶 ⟹ q0=B 奇」「A 奇 ⟹ q0=2B かつ M ≡ 2 mod 4」に一般化し、M 奇数ならケース3飽和が全 q0 で不可能（系A1）。q0 非依存の各殺し（固定点・境界点 ⟹ q0 ≤ 2）は q0 偶でも成立することを確認
- type: related
  target: K2598
  note: 偶数側倍加二分法の理論化に L4 偶数版が鍵である点を定量化。E2/L3p の全称化により、残る障害はケース2飽和と winner 類の像部分の ncut5 下界のみ
- type: extends
  target: K2588
  note: (78,156) の像退化（minM(78)=16,492,010・v₂=1）を E1 像定理として全称化: v₂(M)=1 ⟹ (1+i)z は両座標偶 ⟹ 像残差はすべて非原始
- type: extends
  target: K2604
  note: 倍加二分法 15/15 のウィットネス v₂ パターン（k≡0 mod 4 ⟹ M 奇 8/8・k≡2 mod 4 ⟹ v₂=1 7/7）を類解析で確定し、winner 類の像がすべて点数<5 でブロックされることを機械検証
- type: depends_on
  target: K2557
  note: first(82)=66・first(86)=62 と witness M 表（minq-table）がウィットネス解析の入力（first(164)=191 は K2600・first(172)=220 は K2599・winner M 60..88 は K2557/K2600/K2599/K2604 の出版表）
- type: related
  target: K2603
  note: 反例 16 類の M = 2·奇²（twice-square 族）は平方 M センサスの 2 倍族対応物。奇素因数がすべて 1 mod 4 の積（205=5·41・565=5·113・629=17·37・689=13·53）
