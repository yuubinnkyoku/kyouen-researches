---
id: K1944
title: "E2 off-line点集合のmaster方程式とPell分岐分類（全称）: 対合定理 ι_r:(d1,d2)→(r−d2,r−d1) が各fiberを保存・w=d1−d2による判別式閉形式 disc=(r²−9w²)(r²−w²+8)・(M,N)約数対パラメタ化 MN=16(w²+1)²・分岐C（Pell w²−10u²=9, r=3u）が第2の無限構造（鎖S1: span 8,302,11468,435482,… 鎖S2: span 14,530,20126,764258,…、(3,0)軌道は族(3aₙ,9bₙ)の再解釈）でスポラディック集合は無限・全212クラスが平方比分岐 p²:q²→一般化Pell (9pq∓2(p±q)²)w²−pq·r²=∓2(p±q)² に乗る（65分岐、非平方比ゼロ）・w-センサス（|w|≤10⁶,|r|≤2×10⁶、span無制限の完全列挙）420点・212クラス・87span（最大3723242=P₄）・span>60000の新規スポラディッククラス37個（span 76393,79386,…,1720493、span 988268に4クラス集中）・E2(m≤60001)は不変"
kind: theorem
status: proved
topics: [circle-4, number-theory, cubic-surface, pell-equation, involution, discriminant-factorization, divisor-pair-parametrization, generalized-pell, infinite-family, census, w-parametrization, 24m]
aliases: [E2 master equation, fiber involution theorem, branch C Pell-9 second infinite family, sporadic set infinite, w-census divisor method, square-ratio branch classification]
relations:
- type: related
  target: K1943
  note: 直接の後続。K1943がE1閉形式+E2のPell-10族（Lucas-38）による無限性を確立。本項はE2の支配曲面D=0の完全な構造解明: 対合・master方程式・約数対パラメタ化でK1943の族とスポラディックを統一し、スポラディック無限性（K1943ハンドオフ未解決①）を分岐Cで解決。E2(m≤60001)はK1943のまま不変
- type: related
  target: K1938
  note: 3D箱quad計数の閉形式化パラダイム（成分分解→ランプ公式→Pell/擬多項式）のE2側理論基盤を強化
artifacts:
- path: research/experiments/e2-master-equation-branches-20261209/scripts/e2_master_verify.js
  role: code
  note: T1対合恒等式（208点+2000乱数）・T2判別式閉形式（208点）・T3 MN=16c²（208点）・T4companion閉包（208点、自己companion 4点）・T5分岐C鎖S1/S2×5ステップのD=0 BigInt厳密検証。全PASS
- path: research/experiments/e2-master-equation-branches-20261209/scripts/e2_w_census.js
  role: code
  note: (w,r)約数対センサス。篩（sqrt(-1) mod p はTonelli-Shanks）でw²+1を因数分解→MN=16c²約数対（両符号）→r²=(M+N)/2+5w²−4完全平方→d2積分性→BigInt D=0検証。|w|≤W,|r|≤Rでspan無制限の完全列挙。W=20000でspan-60000センサス192点を完全再現（実装検証）
- path: research/experiments/e2-master-equation-branches-20261209/scripts/e2_branch_table.js
  role: code
  note: 全クラスの(M,N)既約化・平方比(p,q)抽出・分岐Pell方程式導出・分岐別集計。212クラス→65分岐・非平方比ゼロを確認
- path: research/experiments/e2-master-equation-branches-20261209/scripts/e2_sporadic_scan.js
  role: code
  note: root掃引d1方向（quartic disc、d1²係数26r²+36）。handoff候補(456,4215,2052)反証・bₙ倍root仮説死滅・スポラディックroot閉鎖
- path: research/experiments/e2-master-equation-branches-20261209/scripts/e2_sporadic_scan_y.js
  role: code
  note: root掃引d2方向
- path: research/experiments/e2-master-equation-branches-20261209/scripts/e2_census_big2.js
  role: code
  note: span≤60000センサス（disc<0ガード）。208点、旧192点完全再現
- path: research/experiments/e2-master-equation-branches-20261209/output/e2_master_verify.log
  role: data
  note: T1〜T5全PASS + 分岐C鎖の全点座標とspan（435482, 764258, 16536848, 29021678の予言点を含む）
- path: research/experiments/e2-master-equation-branches-20261209/output/e2_w_census_1m.log
  role: data
  note: w-センサス W=10⁶ R=2×10⁶: 420点（87 span、最大3723242）
- path: research/experiments/e2-master-equation-branches-20261209/output/e2_branch_table_1m.log
  role: data
  note: 212クラスの分岐表（span|(w,r)|M:N|分岐|Pell方程式）+65分岐サマリー
- path: research/experiments/e2-master-equation-branches-20261209/output/e2_census_60000.log
  role: data
  note: span≤60000完全センサス208点（E2はm≤60001厳密のまま）
---

# E2 off-line点集合のmaster方程式とPell分岐分類

K1943で確立したE2の支配構造 — 3次曲面 D(d1,d2,d3)=0（D=(d1²+1)(2d3−3d2)+(d2²+4)(3d1−d3)+(d3²+9)(d2−2d1)）の除外線外整数点（off-line点）— を、w=d1−d2 による新座標で完全に解明した。

## 定理群（全て代数恒等式の展開証明+機械検証、全称）

**T1（対合定理）** 各rに対し ι_r: (d1,d2)→(r−d2, r−d1) は D(·,·,r) を保存する。よって各fiber F_r の整数点はcompanion対 (d1,d2)↔(r−d2,r−d1) をなす（w不変、d2+d2′=r−w）。自己companion点はd1+d2=r上（span-3の4点）。208点全てでcompanion閉包を確認。

**T2（master方程式）** D(d2+w, d2, r) は d2 の二次式で、判別式は disc(w,r)=(r²−9w²)(r²−w²+8) と閉形式因数分解される。off-line点⟺discが完全平方かつ根が整数。

**T3（(M,N)約数対）** X=r²−9w², s=√disc, c=w²+1 に対し (X+4c−s)(X+4c+s)=16c²。M·N=16(w²+1)²、r²=(M+N)/2+5w²−4、s=(N−M)/2。これにより各wについて約数対列挙だけで|w|≤W,|r|≤Rの全クラスをspan無制限で完全列挙できる（w-センサス）。

**T4（分岐C=第2の無限構造）** Pell w²−10u²=9 の各解（w符号は3|(u+w)に選ぶ、Pell式mod 3から必ず可能）に対し ((4u+w)/3,(4u−2w)/3,3u), ((5u+2w)/3,(5u−w)/3,3u) が D=0 上にある（disc=81(u²+1)²が自動完全平方）。x²−10y²=9は3軌道 (3,0)·εⁿ（=族(3aₙ,9bₙ)の再解釈）, (7,2)·εⁿ（鎖S1: span 8,302,11468,435482,16536848,…）, (7,−2)·εⁿ（鎖S2: span 14,530,20126,764258,29021678,…）で無限。**よってoff-line点集合はLucas-38族とは独立な第2の無限構造を持ち、スポラディック集合は無限**（K1943ハンドオフ未解決①の解決）。鎖の10ステップ全点をBigInt厳密検証。

## 分岐分類（有限観測）

w-センサス（W=10⁶, R=2×10⁶）の全212クラスの M:N は**全て平方比 p²:q²**（非平方比ゼロ）。各クラスは正平方比なら (9pq+2(p−q)²)w²−pq·r²=−2(p−q)²、負平方比なら (9pq−2(p+q)²)w²−pq·r²=+2(p+q)² の一般化Pell（分岐）に乗る。65分岐: 分岐C（neg(5,4), 30クラス）、族A（pos(1,2), r²−10w²=1, 18クラス）、族9b（pos(1,37)/(37,1405)/(1405,53353) — (p,q)=(Lₙ,Lₙ₊₁)、L=1,37,1405,53353はLucas-38列）、span-111分岐（neg(52,29): 450w²−1508r²=13122、3メンバーペア spans 111,117307,148939）、ほか。唯一の有限分岐は w²−r²=8（4クラス）。各分岐は不定型なので解を持てば無限鎖になる（一般化Pellの古典論）。全ての(w,r)解が平方比を取るかは未証明のまま（有限観測）。

## w-センサス（新手法）

各wでc=w²+1を篩因数分解（p≡1 mod 4はTonelli-Shanksで√(−1)を計算、p≡3 mod 4はスキップ、残余は単一素因数）し、MN=16c²の約数対（両符号・M≥N）からr²完全平方判定→d2積分性→BigInt D=0検証。**spanに依存しない窓**で、span-60000センサスの盲点（小w・大spanクラス）を補う: W=20000で192点完全再現+新規32点、W=10⁶で420点・212クラス・87span（最大3,723,242=P₄、族n=4・分岐C予言点435482/764258を含む）。span>60000の新規スポラディッククラス37個（76393, 79386, 84587, 102486, 112741, 117307, 135204, 148939, 173717, 216791, 240246, 266604, 305646, 311094, 331723, 335732, 360739, 364860, 403557, 480904, 493397, 533206, 536443, 639533, 739186, 756559, 821679, 828860, 891686, 897804, 988268, 995923, 1345059, 1414441, 1670008, 1694520, 1720493）。span 988268には4クラスが集中（(w,r)∈{±812301,±96582}×{±756559,±311094}の格子構造）。

## E2への含意

E2(m)=2[m²−m+Σ_off(m−span)⁺]（K1943）はm≤60001で厳密のまま（新規クラスは全てspan>60000）。次のブレークポイントはspan 76393（w=9282, root 50975）。E2の全ブレークポイント集合は「族 + 分岐C鎖 + 残り分岐の鎖」の合計で、無限個（K1943の結論を強化: 族だけでなく分岐構造全体が寄与）。

## root掃引（ハンドオフ片付け）

handoff候補(456,4215,2052)は反証（D≠0）。全25スポラディックroot+6族rootを|d|≤10⁶で両方向掃引: スポラディックrootのfiberは既知のみ、族rootは族fiberのみ。bₙ倍root仮説（18,36,72,108,228,456,684,1368,8658,17316）は完全空。

## 未解決（次回へ）

1. 全ての(w,r)解が平方比M:Nを取るか（分岐Cのmod-3論法の一般化）。
2. 65分岐の各々のd2積分性の全称保証と、次メンバーの系統的予言（span-111分岐の第4メンバー等）。
3. w-センサスのW・R拡張（W=10⁷は篩+約数対で~20分と推定）。Rの上限2.9w²の理論的意味。
4. E2(m)のブレークポイント密度の漸近（分岐構造を使ったランプ項の密度評価）。