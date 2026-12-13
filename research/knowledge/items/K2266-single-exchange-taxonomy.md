id: K2266
title: "単一2交換の完全分類（taxonomy・全称）: 最小ノルムwitness（window-minus-hole）上の任意の単一2-exchangeは (A)両側ギャップ型 inc=2p(2d−a−b+p)・(B)hole+右ギャップ型・(C)hole+左ギャップ型のちょうど3型のどれか（同側2点追加は和保存で不可能）。系としてk=0分支・d≥5では単一交換のみでμ₂..μ₇安定形6値集合{4d, 8d−4, 8d, 8d+4, 12d−12, 12d−6}が決定（値側は全称・被覆側は単一交換に限り全称）。さらにm=1・m=2分支（d≥6）も単一交換値集合が決定（μ₂(m=2)=4は全d≥2で全称）"
kind: proposition
status: proved
date: 2026-12-13
experiment: research/experiments/parabola-ddim-moment-curve-s0-allbranch-1045z-20261213/
topics: [geometry, parabola, d-dimensional, number-theory, spectrum, exchange-graph]
aliases:
- single 2-exchange taxonomy (universal proposition; paper proof + machine cross-check): d>=2, k in [0,2d], s0=(d-k) mod 2d. The minimal-norm witness W_1 (K2250 Theorem A) is the window [−d,d] minus one hole h=−d+k (k=0: W_1=[−d+1,d] single block, h=−d is the endpoint). Every single 2-exchange on W_1 (remove {x,y}⊂W_1, add {u,v}∉W_1∪{x,y}, x+y=u+v, inc=u²+v²−x²−y²>0) is exactly one of: (A) both-sides-gap type, u=−d+a−p, v=d−b+p with a∈[1,2d], b∈[0,2d], p>=max(a+eps,b+1), eps=1 (k>=1) / 0 (k=0), closed form inc=2p(2d−a−b+p), strictly increasing in p; (B) hole+right-gap type (k>=1), {u,v}={h,d+t}, 1<=t<=2d−k, forced x+y=k+t, inc=(d−k)²+(d+t)²−x²−y²; (C) hole+left-gap type (k>=1), {u,v}={h,−d−t}, 1<=t<=k−1, forced x+y=k−2d−t, same inc form (reduces to k²+t²−a²−a'² when a+a'=k−t). Same-side two-point additions are impossible: both added points right give u+v>=2d+2>x+y (<=2d), both left give u+v<=−2d−1<x+y (>=−2d+2 if k=0, >=−2d if k>=1). Proof: added points lie outside W_1, i.e. in (−inf,−d−1]∪{h}∪[d+1,inf) (k=0: also −d); sum preservation excludes same-side pairs; at most one added point can be the single hole h; without h the addition is one-left-one-right (type A), with h the partner point must be >d (B) or <−d (C). Machine cross-check T1: d=2..12 all 165 registers, parametric type-A/B/C value set (<=CAP=13d+40) == brute-force full single-exchange enumeration (window [−4d−10,4d+10]) — ALL PASS
- corollary k0-branch (universal, single-exchange side, d>=5): for k=0, W_1 is a single block so types B/C are empty and the single-exchange values are exactly the type-A values inc=2p(2d−a−b+p) with p>=p0=max(a,b+1) (minimal at p=p0). All type-A values <=12d−6 are exactly {4d, 8d−4, 8d, 8d+4, 12d−12, 12d−6} (strictly increasing for d>=5). Proof: p0=1 forces (a,b)=(1,0) -> 4d; p0=2 gives {8d+4, 8d, 8d−4}; p0=3 gives {12d, 12d−6, 12d−12}; p0>=4: a+b<=min(2p0−1, 2d−1); for p0<=d the convex quadratic 2p0(2d+1−p0) is minimized at an endpoint giving >=16d−24 (p0=4), and p0>=d+1 forces y−x=1 giving inc=2p0(1+p0)>=2(d+1)(d+2); both exceed 12d−6 for d>=5. Hence the k=0 stable mu2..mu7 values are all spectrum values universally (explicit (a,b,p) constructions (1,0,1),(1,1,2),(2,1,2),(1,0,2),(3,2,3),(2,2,3)); the covering statement (no smaller spectrum value) is universal over single exchanges; covering over multi-exchanges is machine-verified d<=70 only (K2267)
- corollary m1-branch (universal, single-exchange side, d>=6): for k=1 (register m=1, mirror 2d−1), h=1−d, type C empty (t<=k−1=0). Type A (p>=max(a+1,b+1), a≠1): p=1 -> (a,b)=(0,0) -> 4d+2; p=2 -> {8d+8, 8d+4} > 8d+2; p=3 -> a∈{0,2}, b<=2, a+b<=4 -> inc >= 6(2d−1) = 12d−6 > 8d+2; p>=4, p<=d -> a+b<=2p−2 -> inc >= 2p(2d+2−p) >= 16d−16 > 8d+2; p>=d+1 -> y−x>=1 -> inc >= 2(d+1)(d+2) > 8d+2. Type B ({u,v}={h,d+t}, 1<=t<=2d−1, x+y=1+t; fixed sum maximizes x²+y² at the ends, so parametrize y=d−c, x=1+t−d+c, 2c<=2d−2−t): inc(t,c)=2t(2d−1)+2c(2d−c−t−1), monotone increasing in c on the valid range; inc<=8d+2 forces t<=2; t=1: c=0 -> 4d−2, c=1 -> 8d−8, c>=2 -> >=12d−18 > 8d+2 (d>=6); t=2: c=0 -> 8d−4, c>=1 -> >=12d−12 > 8d+2 (d>=4). Hence Ê(k=1) ∩ [1,8d+2] = {4d−2, 4d+2, 8d−8, 8d−4}; the remaining stable values 8d−2 and 8d+2 are supplied universally by F_U1/F_U2 (K2267 symbolic S1–S4b). So the m=1 stable set {4d−2, 4d+2, 8d−8, 8d−4, 8d−2, 8d+2} is universally determined (value side and single-exchange covering) for d>=6. Machine cross: corollary_m12_check.py d=6..70 violations=0
- corollary m2-branch (universal, single-exchange side, d>=6): for k=2 (register m=2, mirror 2d−2), h=2−d. Type C (t<=k−1=1): t=1 only, x+y=1−2d with x,y in [−d,d]∖{h} forces x<=1−d (from y>=−d), so the unique unordered pair is {−d, 1−d} (both always occupied: −d≠h, 1−d≠h=2−d), inc=(d−2)²+(d+1)²−d²−(d−1)²=4 — hence μ₂(m=2)=4 for ALL d>=2 universally by this single witness. Type B (x+y=2+t, y=d−c, x=2+t−d+c, 2c<=2d−3−t): inc(t,c)=t(4d−4)+2c(2d−2−t−c); t=1: c=0 -> 4d−4, c=1 -> 8d−12, c>=2 -> >=12d−24 > 8d−8 (d>=5); t=2: c=0 -> 8d−8, c>=1 -> >=12d−18 > 8d−8 (d>=3); t>=3 -> >=12d−12 > 8d−8. Type A (p>=max(a+1,b+1), a≠2): p=1 -> (0,0) -> 4d+2; p=2 -> {8d+8, 8d+4, 8d} all > 8d−8; p=3 -> a<=1, b<=2, a+b<=3 -> inc >= 12d > 8d−8; p>=4 -> >=16d−16 > 8d−8 (d>=2). Hence Ê(k=2) ∩ [1,8d−8] = {4, 4d−4, 4d+2, 8d−12, 8d−8}; the remaining stable value 4d+8 is supplied universally by F_V1 (K2267). So the m=2 stable set {4, 4d−4, 4d+2, 4d+8, 8d−12, 8d−8} is universally determined for d>=6. Machine cross: corollary_m12_check.py d=6..70 violations=0
- subsumption of K2264: the universal witness families J/H/I/R of K2264 and the known families (b-family, 4d+2) are all single exchanges of the taxonomy, i.e. contained in Ê — e.g. the k=0 SB family is type A with (a,b)=(1,0), p=1 (value 4d). The taxonomy is the exhaustive counterpart to K2264's existence theorems
relations:
- type: depends-on
  target: K2250
  note: "分類対象は K2250 定理A の最小ノルム witness W_1 の構造（window-minus-hole）"
- type: generalizes
  target: K2264
  note: "K2264 の J/H/I/R 族（存在定理）は全て taxonomy の特定パラメータの単一交換として Ê に包含。taxonomy は単一交換の完全分類（網羅側）を与える"
- type: related
  target: K2258
  note: "層別BFS（単位シフト交換）と taxonomy（全単一交換）の関係: K2258 は μ witness の到達可能性、taxonomy は1ステップ交換の値の閉形式"
artifacts:
- path: research/experiments/parabola-ddim-moment-curve-s0-allbranch-1045z-20261213/scripts/model_check.py
  description: "T1 taxonomy 交叉検証（parametric Ê vs brute-force 全単一交換列挙・165レジッド）を含む主検証器"
- path: research/experiments/parabola-ddim-moment-curve-s0-allbranch-1045z-20261213/output/model_check.log
  description: "T1–T5 ALL PASS（T1 taxonomy 交叉を含む）"
- path: research/experiments/parabola-ddim-moment-curve-s0-allbranch-1045z-20261213/README.md
  description: "定理T・系T-k0 の主張と証明・3型の閉形式一覧"
- path: research/experiments/parabola-ddim-moment-curve-s0-allbranch-1045z-20261213/scripts/corollary_m12_check.py
  description: "系T-m1/系T-m2 の機械交叉（d=6..70・violations=0）"
- path: research/experiments/parabola-ddim-moment-curve-s0-allbranch-1045z-20261213/output/corollary_m12_check.log
  description: "系T-m1/系T-m2 交叉検証ログ（violations=0）"
