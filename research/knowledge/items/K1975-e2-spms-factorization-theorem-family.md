---
id: K1975
title: "E2分岐のs±因数分解定理族: 分岐上の全整数点で pq(r²−9w²) = σ·2C²(w²+1)（T1、分岐方程式の一行変形）。系としてCの各奇素数冪はr+3wかr−3wの片側を完全に割り（T2、v_ℓ(s⁺s⁻)=2k+v_ℓ(w²+1)≥2k）、2部は v₂(s⁺s⁻)=1+2t+v₂(w²+1)−v₂(pq) が精確で8∤pqなら2^tも片側被覆（T3）。よってneither-side点はCの被覆単位の両側分割か8|pqが必要（T4）: C=1なら全点both、C奇素数冪/C=2^t(8∤pq)ならneither不可能、110分岐中8分岐が理論不可能・102分岐原理可能。ラベル作用(w,r)→(uw+bL·v·r, aL·v·w+u·r)に対し s±' = λ±·s± + σ·2C²·v·w、λ±=u±3pqv は mod C の単元で λ₊λ₋ ≡ 1 (mod C)、ゆえにvalidity class（main/flip/both/neither）とℓ進被覆パターンは軌道不変（T5、K1946のUNIFORM観察の説明、neg分岐は点を持つ限りaL>0が自動成立し全110分岐に適用可）。機械検証: census 668行でT1/T2(1192件)/T3厳密、19掃引分岐122種軌道±6步1586点で軌道定数+対角合同、ゴースト軌道6本はすべてflip-only、二次合同類によるbox内全列挙110/110分岐でcensus main有効点集合と完全一致（K1947の独立再導出）"
kind: proposition
status: proved
topics: [circle-4, branch-structure, master-equation, pell-equation, reconstruction, flip-dichotomy, census, orbit-invariance]
aliases: [s plus minus factorization identity, odd prime power covering, 2-part valuation, neither-side obstruction, diagonal congruence, orbit invariance of validity class, census independent rederivation]
relations:
- type: extends
  target: K1974
  note: 統一判定 C|(r+3w) の上に s± = r±3w の因数分解構造を構築。K1974次課題「一般分岐でのneither-side点の存在」にT4で理論的枠組みを与え（被覆単位≥2か8|pqが必要）、kitの全列挙で初の実例を発見（K1977）。K1946のUNIFORM観察（ゴースト軌道のreconstructing数が一定）をT5軌道不変性で説明
- type: related
  target: K1946
  note: 掃引ログ19分岐のunit（簡約→ラベル変換、g=aL/aR∈{1,2}でv/gまたは2乗繰り返し）とゴースト軌道6種を再利用しゴーストが全てflip-only（T2予測）を機械確認。完全掃引6分岐の窓内neither=0
- type: related
  target: K1947
  note: census 668行が110分岐表と一意マッチ・#pts一致。二次合同類（Tonelli-Shanks+Hensel+2進Hensel+CRT）によるbox内全列挙（類法107+unitウォーク2+約数対1、スキップ0）でmain有効点集合が全110分岐でcensusと集合一致 = 完全に独立な方法によるcensusの再導出
- type: related
  target: K1944
  note: ラベル形分岐方程式（pos/neg記号対称）の上の因数分解。neg(5,4)=分岐Cのneither不可能（K1974系2）はT2のC=3²特例として一般化
artifacts:
- path: research/experiments/e2-split-flip-20261209/scripts/e2_split_flip.js
  role: verifier
  note: S0-S11+S10b（ピン・分岐方程式+census一意マッチ・T1精確恒等式・統一判定+閉形式d2・Prop F・ダイコトミー表19/89/2+アンカー5件・T2/T3・T4分類・T5軌道ウォーク・完全掃引neither・box内全列挙+census再導出+neither探索+neither軌道ウォーク・neg符号構造）。15396アサーション TOTAL_BAD=0、2回実行byte-identical、決定論的
- path: research/experiments/e2-split-flip-20261209/scripts/e2_w_census_span16m.log
  role: input
  note: K1947 census正本と同一bytes（sha256 ef6249ba）
- path: research/experiments/e2-split-flip-20261209/scripts/branches_110.txt
  role: input
  note: K1947の110分岐表repo正本と同一bytes（sha256 e9935149）
- path: research/experiments/e2-split-flip-20261209/scripts/sweep_branches.log
  role: input
  note: K1946掃引ログ（sha256 60fd1601、19分岐のunit・ゴースト軌道・TOTAL）
- path: research/experiments/e2-split-flip-20261209/output/run1.log
  role: log
- path: research/experiments/e2-split-flip-20261209/output/run2.log
  role: log
- path: research/experiments/e2-split-flip-20261209/README.md
  role: derivation-record
---

# E2分岐のs±因数分解定理族（K1975）

## 記号

K1974と同じ: 原始分岐 M:N = p²:q²、C = |p−q| [pos] / p+q [neg]、ラベル形
aL·w² − bL·r² = cL（pos: aL=9pq+2C², bL=pq, cL=−2C² / neg: aL=9pq−2C², bL=pq, cL=+2C²）。
s± := r±3w。main ⟺ C|s⁺、flip ⟺ C|s⁻（K1974）。gcd(C, pq) = 1。

## T1（精確因数分解、証明）

分岐方程式から pq·r² = aL·w² − cL = (9pq+σ2C²)w² + σ2C²。よって

**pq·(r² − 9w²) = σ·2C²·(w²+1)**　（σ = +1 pos / −1 neg）

つまり (r+3w)(r−3w) = σ·2C²(w²+1)/(pq) は整数。∎

## T2（奇素数冪被覆、証明）

ℓ^k ‖ C（ℓ 奇素数）とする。gcd(ℓ,pq)=1 より v_ℓ(s⁺s⁻) = 2k + v_ℓ(w²+1) ≥ 2k。
s⁺ も s⁻ も ℓ^k を割らないとすると v_ℓ(s⁺)+v_ℓ(s⁻) ≤ 2(k−1) < 2k。矛盾。∎

系: C = ℓ^k（奇素数冪）なら ℓ^k は s⁺ か s⁻ のどちらかを完全に割る。ℓ^k | s⁺ なら
main有効、ℓ^k | s⁻ なら flip有効。よって全点が main か flip（または両方）の
どちらかで有効となり、**neither は不可能**（K1974系2のneg(5,4) C=9特例の一般化）。

## T3（2部、証明）

T1の両辺の v₂: v₂(s⁺s⁻) = 1 + 2t + v₂(w²+1) − v₂(pq)（2^t ‖ C）が**精確**。
w 偶数なら v₂(w²+1)=0、w 奇数なら =1。8 ∤ pq（v₂(pq) ≤ 2）なら
v₂(s⁺s⁻) ≥ 2t−1 > 2t−2 なので 2^t は片側を完全に被覆（T2と同じ議論）。∎

## T4（neither構造障害、証明）

C = ∏ ℓ_i^{k_i} の素因数ごとの被覆単位を考える。各奇単位は片側を、2単位は
8∤pqなら片側を被覆する。neither（C ∤ s⁺ ∧ C ∤ s⁻）には、少なくとも1つの単位が
s⁺側にのみ、別の単位がs⁻側にのみ被覆する分割（または8|pqによる2被覆の崩壊）
が必要。よって:

- C = 1: 全点 both（s⁺ ≡ s⁻ ≡ 0 mod 1 は自明に両側…実際は C|6w が常に成立）
- C 奇素数冪: neither 不可能
- C = 2^t, 8∤pq: neither 不可能
- それ以外（被覆単位 ≥2 または 8|pq）: 原理可能

110分岐での分類: 不可能8（neg(1,1) C=2, neg(5,4) C=9, neg(52,29) C=81,
neg(436,293) C=729, pos(2,1) C=1, pos(25,2) C=23, pos(257,34) C=223,
pos(16690,593) C=16097）、原理可能102。実例はK1977（pos(89,17) C=72=2³·3²）。∎

## T5（対角性・軌道不変性、証明）

ラベル作用（u² − aL·bL·v² = 1）: w' = u·w + bL·v·r, r' = aL·v·w + u·r。

s±' = r' ± 3w' = u·s± + v(aL·w ± 3bL·r) = **λ±·s± + σ·2C²·v·w**、λ± = u ± 3pqv
（aL·w ± 3bL·r = 3pq·s± + σ·2C²·w を使用）。

λ₊·λ₋ = u² − 9p²q²v² = 1 + σ·2pqC²v² ≡ 1 (mod C) より λ± は mod C の単元。
ゆえ mod C で s±' ≡ λ±·s±、v_ℓ(s±') = v_ℓ(s±)（ℓ|C）。**validity class
（main/flip/both/neither）とℓ進被覆パターンは軌道不変**（逆作用も同様）。∎

K1946のUNIFORM観察（ゴースト軌道のwindow members全てが同一reconstructing数）の
説明。neg分岐は点を持つ限り aL = 9pq−2(p+q)² > 0、すなわち p/q ∈ (1/2,2)
（(2p−q)(p−2q) < 0）が自動成立（全49 neg分岐で機械確認）し、T5は110分岐
すべてに適用できる。K1946掃引の簡約unit (u_R, v_R) からラベルunitへの変換は
g = aL/a_R ∈ {1,2} として v_R % g == 0 なら (u_R, v_R/g)、さもなくば2乗を繰り返す。

## 機械検証（kit e2-split-flip-20261209）

15396アサーション ALL PASS、2回実行byte-identical、決定論的。

- T1/T2/T3: census 668行すべて（T2は1192件の奇素数冪被覆、T3は668行の精確2部付値）
- T5: 19掃引分岐のcensus点+ゴースト種 計122軌道を ±6 step ウォーク（1586点検査）、
  validity軌道定数・対角合同 s± ≡ λ±^k·s±₀ (mod C) が厳密成立
- ゴースト軌道6本（neg(52,29)×2, neg(277,145), pos(25,2), pos(409,13), neg(5,4)）
  はすべて flip-only（T2/T4予測どおり）。完全掃引6分岐の窓内に neither は0
- census独立再導出: 二次合同類による box |w| ≤ 33073696, |r| ≤ 44000000 の全列挙を
  110/110分岐で実行（類法107 + unitウォーク2[pos(2,1), neg(5,4)] + 約数対1[neg(1,1)]、
  スキップ0）。main有効点集合が K1947 census と全分岐で集合一致、flip-only 集合が
  census main-only 行の flip と一致。in-box総計: main-only 220 / flip-only 220 /
  both 116 / neither 4（560点、neither 4点はpos(89,17)、K1977）

## エピステミック状態

- T1〜T5は紙証明つき全称命題（status: proved）。機械検証は補強。
- census再導出の完全性主張は「box内で census = main有効点集合」に限る（box外は対象外）。
  K1947の元の掃引も同一box。
- ゴースト軌道のflip-only確認は窓内全軌道既知の6分岐では完全、INFEASIBLE分岐は
  census近傍±6步に限る。
- check.py/build.py 未実行（repo checkoutなし・パソコン到達不可・慣例開示）。

## 次の課題

- 原理可能102分岐のうち box内に neither 点を持つのは pos(89,17) のみ（box内全列挙で
  他101分岐は0）。box外・窓外の neither 軌道の有無は未解決。neither軌道の密度の
  一般則（T4分割被覆が実現する条件の特徴付け）は open。
- T5の s±' = λ±·s± + σ2C²vw の第2項は mod C で消えるが mod C² では残る。
  C² 上の情報（被覆の「深さ」v_ℓ(s±) の軌道内変動）の活用は未開拓。
