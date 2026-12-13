id: K2266
title: "単一2交換の完全分類（taxonomy・全称）: 最小ノルムwitness（window-minus-hole）上の任意の単一2-exchangeは (A)両側ギャップ型 inc=2p(2d−a−b+p)・(B)hole+右ギャップ型・(C)hole+左ギャップ型のちょうど3型のどれか（同側2点追加は和保存で不可能）。系としてk=0分支・d≥5では単一交換のみでμ₂..μ₇安定形6値集合{4d, 8d−4, 8d, 8d+4, 12d−12, 12d−6}が決定（値側は全称・被覆側は単一交換に限り全称）"
kind: proposition
status: proved
date: 2026-12-13
experiment: research/experiments/parabola-ddim-moment-curve-s0-allbranch-1045z-20261213/
topics: [geometry, parabola, d-dimensional, number-theory, spectrum, exchange-graph]
aliases:
- single 2-exchange taxonomy (universal proposition; paper proof + machine cross-check): d>=2, k in [0,2d], s0=(d-k) mod 2d. The minimal-norm witness W_1 (K2250 Theorem A) is the window [−d,d] minus one hole h=−d+k (k=0: W_1=[−d+1,d] single block, h=−d is the endpoint). Every single 2-exchange on W_1 (remove {x,y}⊂W_1, add {u,v}∉W_1∪{x,y}, x+y=u+v, inc=u²+v²−x²−y²>0) is exactly one of: (A) both-sides-gap type, u=−d+a−p, v=d−b+p with a∈[1,2d], b∈[0,2d], p>=max(a+eps,b+1), eps=1 (k>=1) / 0 (k=0), closed form inc=2p(2d−a−b+p), strictly increasing in p; (B) hole+right-gap type (k>=1), {u,v}={h,d+t}, 1<=t<=2d−k, forced x+y=k+t, inc=(d−k)²+(d+t)²−x²−y²; (C) hole+left-gap type (k>=1), {u,v}={h,−d−t}, 1<=t<=k−1, forced x+y=k−2d−t, same inc form (reduces to k²+t²−a²−a'² when a+a'=k−t). Same-side two-point additions are impossible: both added points right give u+v>=2d+2>x+y (<=2d), both left give u+v<=−2d−1<x+y (>=−2d+2 if k=0, >=−2d if k>=1). Proof: added points lie outside W_1, i.e. in (−inf,−d−1]∪{h}∪[d+1,inf) (k=0: also −d); sum preservation excludes same-side pairs; at most one added point can be the single hole h; without h the addition is one-left-one-right (type A), with h the partner point must be >d (B) or <−d (C). Machine cross-check T1: d=2..12 all 165 registers, parametric type-A/B/C value set (<=CAP=13d+40) == brute-force full single-exchange enumeration (window [−4d−10,4d+10]) — ALL PASS
- corollary k0-branch (universal, single-exchange side, d>=5): for k=0, W_1 is a single block so types B/C are empty and the single-exchange values are exactly the type-A values inc=2p(2d−a−b+p) with p>=p0=max(a,b+1) (minimal at p=p0). All type-A values <=12d−6 are exactly {4d, 8d−4, 8d, 8d+4, 12d−12, 12d−6} (strictly increasing for d>=5). Proof: p0=1 forces (a,b)=(1,0) -> 4d; p0=2 gives {8d+4, 8d, 8d−4}; p0=3 gives {12d, 12d−6, 12d−12}; p0>=4: a+b<=min(2p0−1, 2d−1); for p0<=d the convex quadratic 2p0(2d+1−p0) is minimized at an endpoint giving >=16d−24 (p0=4), and p0>=d+1 forces y−x=1 giving inc=2p0(1+p0)>=2(d+1)(d+2); both exceed 12d−6 for d>=5. Hence the k=0 stable mu2..mu7 values are all spectrum values universally (explicit (a,b,p) constructions (1,0,1),(1,1,2),(2,1,2),(1,0,2),(3,2,3),(2,2,3)); the covering statement (no smaller spectrum value) is universal over single exchanges; covering over multi-exchanges is machine-verified d<=70 only (K2267)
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
