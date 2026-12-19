---
id: K2664
title: "定理 CG（k-ladder 崩壊点の全称分類: W = D = 0 ⟺ t = cot(πa/b)・gcd(a,b)=1・1 ≤ a < b/4・2(b/gcd(b,2)) ≤ k・全 k ≥ 1 で手証明全称）+ 系A（位置多重集合の閉形式・11,546 ケース multiset 完全一致）+ 系B（単調性）+ 系C（初出現 k* = 2D・多重度ちょうど 5・位置 (0,±R)・rung {0,D,2D}・275 行）+ 系D（有理 t は全 k で不崩壊・Olmsted）+ 系E（t=1 境界 max 多重度 k+1）+ 備考1（勝者サイズ q 一般化 k*_q = ⌈(q−1)D/2⌉・1,660+308 ケース機械支持）+ 系F（TIE 因子の根はすべて未来の崩壊点・k ≤ 4n・手証明）+ 備考2（σ₁ = cot(3π/16)・τ = cot(π/16) の新厳密同定・k=7/k=9 交換点 6 点は系F のインスタンス・特殊値プールの逆方向は観察）+ k9prelim 予測の独立確認（K2663 COLLAPSE9 = {√3, 1+√2}・√3 の mult 7 軸 {0,3,6,9} は類公式と一致）"
kind: theorem
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- eps1
- k-ladder
- collapse
relations:
- type: depends_on
  target: K2649
  note: 系 Tka（構造定理・4k+2 点・rung モデル z_r = (t−i)^{k+r}(t+i)^{k−r}）の上に構築。W/D の 5 点部分集合意味論も K2655/K2658 と同じ
- type: related
  target: K2655
  note: COLLAPSE6（k=6 で W=D=0 ⟺ √3）は CG の k=6 インスタンス。crosscheck で k=6={√3} を再現
- type: related
  target: K2657
  note: k=6 境界 Sturm 認証・σ₆ = cot(π/11) 同定。CG は境界ではなく崩壊点の分類で相補
- type: related
  target: K2658
  note: COLLAPSE7（k=7 ⟺ √3）・t=1 境界 8 = k+1・交換点 cot(5π/24)/cot(3π/22)/cot(π/13) は CG により k=24/22/26 の崩壊点と判明（備考2）。k=7 クラス構造（{0,3,6} 多重度 5・総 30）を selftest で再現
- type: related
  target: K2660
  note: COLLAPSE8（k=8 ⟺ {√3, 1+√2}）は CG の k=8 インスタンス。crosscheck で再現
- type: related
  target: K2663
  note: k9prelim（1130z・並走）。本 kit の予測 k=9 = {√3, 1+√2} は彼らの COLLAPSE9 で独立実装により確認された（予測→照合の双方向成立）。彼らの観測「√3 は mult 7・軸 rung {0,3,6,9}」は CG の類公式 1+2⌊9/3⌋ = 7（b=6, D=3）と完全一致。彼らの C9 交換点 cot(7π/32)/cot(3π/28)/cot(π/17) も CG の崩壊スケジュール（k=32/28/34）に入る。番号注意: 本項目は当初 K2663 を予定していたが k9prelim が先に使用したため K2664 に再採番（AGENTS.md 慣例）
- type: related
  target: K2651
  note: O8 双子境界 σ₁・τ がそれぞれ cot(3π/16)・cot(π/16) に厳密同定された（q₊/q₋ minpoly 検査つき tower 演算）。k=16 からの崩壊点
- type: related
  target: K2652
  note: k=5 failure 地図の境界 √3・1+√2・2+√3・σ₁・τ はすべて CG の崩壊スケジュールに入る（備考2 の観察の根拠）
- type: related
  target: K2656
  note: TIE 三角法の根（Re/Im((t+i)^n) の根 = cot(mπ/n)）と崩壊プールの一致観察
aliases:
- THEOREM CG (hand proof, universal over real t > 1 and all k >= 1, 1005z; K2664 after renumbering, see below): W(t) = D(t) = 0 iff t = cot(pi*a/b) with gcd(a,b) = 1, 1 <= a < b/4 and 2D <= k where D = b/gcd(b,2) (b even: b <= k; b odd: b <= k/2). Proof: Lemma 1 (rung position sets intersect iff (r+-r')phi = 0 mod pi/2 iff r = +-r' mod D; real rung iff D|r; imaginary rung iff 4|b and r = D/2 mod D), Lemma 2 (collapse = some position multiplicity >= 5 forces lattice phi with b <= 4k), Lemma 3 (class decomposition mod D: class 0 gives mult(0,+-R) = 1+2*floor(k/D); class D/2 (4|b) gives mult(+-R,0) = 2*N_{D/2}; generic class {c,D-c} gives 4 positions each of multiplicity N_c = #{r <= k : r = +-c mod D}; classes disjoint), then k >= 2D iff class-0 multiplicity >= 5 (and all classes <= 4 when k < 2D).
- COROLLARY A (explicit multiplicity formula, machine-checked): the full position multiset of the 4k+2 points at t = cot(pi*a/b) is given in closed form by the class decomposition; MULTISET identity vs exact integer census (exponents mod 4b) for all 11,546 candidates (k,a,b), k = 1..30, b <= 4k, both directions (crosscheck all_ok).
- COROLLARY B (monotonicity): C_k subset C_{k+1}; every position multiplicity nondecreasing in k.
- COROLLARY C (first appearance, machine-checked 275 rows): k*(b) = 2D = b (b even) / 2b (b odd); at first appearance the maximum is attained ONLY at (0,+-R) with multiplicity EXACTLY 5, contributed by rungs {0, D, 2D}.
- COROLLARY D (rational t never collapses, universal): t rational > 1 => phi/pi irrational (Olmsted 1945: rational tan at rational multiples of pi is only 0, +-1) => all 4k+2 points distinct for EVERY k. Integer game positions never collapse; collapse is a model-only phenomenon.
- COROLLARY E (t=1 boundary, machine-checked k=1..30): max multiplicity k+1 (k odd at (+-R,0) via odd rungs, k even at (0,+-R) via 1+2*floor(k/2)); the boundary b=4, D=2, 2D=4 <= k matches the collapse schedule continuously.
- REMARK 1 (winner-size-q generalization, hand proof + machine support): collapse_q (some position multiplicity >= q) first happens at k*_q = ceil((q-1)*D/2) for every q >= 2 (q odd: class 0; q even: class D/2 if 4|b else the central generic class c=(D-1)/2). Machine support: closed-form max multiplicity matches census for 1,660 (a,b,k) instances and k*_q matches for 308 (a,b,q), q <= 12. q=5 recovers CG.
- COROLLARY F (TIE-factor roots are scheduled collapse points, hand proof): every root t > 1 of Re((t+i)^n), Im((t+i)^n) or t*Im((t+i)^n) is cot(pi*a/b) with a/b < 1/4, b <= 2n (cot lemma: Re = cos(n phi)/sin^n, Im = sin(n phi)/sin^n), hence by CG a collapse point exactly from k = 2D(b) <= 4n. Instances: sigma_6 = cot(pi/11) (K2657) -> k=22; k=7 exchanges (K2658) -> k=24/22/26; k=9 exchanges (K2663) -> k=32/28/34; k=4/5 map boundaries sqrt3/1+sqrt2/2+sqrt3/sigma_1/tau -> k=6/8/12/16/16. The forward direction of the pool statement is thereby a theorem; the converse (maps draw all special values from TIE roots) remains an observation.
- REMARK 2 (NEW exact identifications + pool observation): sigma_1 = (sqrt2-1)+sqrt(4-2*sqrt2) = cot(3*pi/16) and tau = (1+sqrt2)+sqrt(4+2*sqrt2) = cot(pi/16) (the k=4/k=5 failure-map O8 twin boundaries, K2651/K2652), both collapse points from k=16. Verified by exact tower arithmetic in Q(sqrt2, sqrt(4-+2*sqrt2), i) (a field): Im((t+i)^16) = 0, z = (t+i)/(t-i) has exact order 16, q_+(sigma_1) = 0 / q_-(tau) = 0 (O8 factors), float pin 1e-12. Also: the three k=7 exchange points (K2658) are future collapse points: cot(5pi/24) from k=24, cot(3pi/22) from k=22, cot(pi/13) from k=26; and the three k=9 exchange points (K2663) likewise: cot(7pi/32) from k=32, cot(3pi/28) from k=28, cot(pi/17) from k=34. Observation (NOT a theorem): all published elementary special values of the k-ladder (TIE roots = cot(m*pi/n)) are scheduled collapse points at k = 2D(b); boundaries, exchange points and collapse points appear to draw from ONE countable pool with the collapse schedule.
- REMARK 3 (counting): |C_k| = sum over 2D(b) <= k of #{a : 1 <= a < b/4, gcd(a,b)=1}; sizes k=1..24: 0,0,0,0,0,1,1,2,2,4,4,5,5,8,8,10,10,13,13,15,15,20,20,22 (machine-checked).
- PREDICTION for k9prelim (1130z claim), CONFIRMED: k=9 collapse set = {sqrt3, 1+sqrt2} (exact census, mode predictions); the parallel k9prelim run independently derived COLLAPSE9 = {sqrt3, 1+sqrt2} (K2663).
artifacts:
- path: research/experiments/collapse-general-1005z-20261219/scripts/collapse_general.py
  role: proof
  note: 本体（selftest/crosscheck/published/firstk/numeric/qgeneral/predictions 全モード・int/Fraction・tower 演算・決定的・stdlib only）
- path: research/experiments/collapse-general-1005z-20261219/outputs/collapse-crosscheck.json
  role: evidence
  note: 主検証（k=1..30・b ≤ 4k・11,546 ケース・multiset/max/total/崩壊判定の 4 項目一致・all_ok）
- path: research/experiments/collapse-general-1005z-20261219/outputs/collapse-published.json
  role: evidence
  note: COLLAPSE6/7/8 再現・k=7 構造再現・7 根号同定（σ₁・τ 含む・minpoly つき）・t=1 境界
- path: research/experiments/collapse-general-1005z-20261219/outputs/collapse-firstk.json
  role: evidence
  note: 275 行の初出現検証（k*=2D・多重度 5・(0,±R)）
- path: research/experiments/collapse-general-1005z-20261219/outputs/collapse-numeric.json
  role: evidence
  note: float 第三経路 790 ケース
- path: research/experiments/collapse-general-1005z-20261219/outputs/collapse-qgeneral.json
  role: evidence
  note: 備考1（1,660 mult + 308 k*_q・all_ok）
- path: research/experiments/collapse-general-1005z-20261219/outputs/collapse-predictions.json
  role: evidence
  note: k=1..24 予測表（根号注釈・k9prelim 予測 k=9={√3,1+√2}）
- path: research/experiments/collapse-general-1005z-20261219/outputs/collapse-report.json
  role: evidence
  note: 統合レポート（全モード merge）
- path: research/experiments/collapse-general-1005z-20261219/proof.md
  role: proof
  note: 手証明全文（補題1/2/3・定理CG・系A-E・備考1-3・検証プロトコル・own bug 開示・限界）
- path: research/experiments/collapse-general-1005z-20261219/MANIFEST-sha256.txt
  role: doc
  note: 全 9 ファイル sha256（自己エントリ除外）
---

## 命題

### 定理 CG（厳密・手証明・実 t > 1 と全 k ≥ 1 で全称）

k-ladder モデル（K2649 系 Tka: z_r = (t−i)^{k+r}(t+i)^{k−r}・
rung 0 が 2 点・rung r ≥ 1 が 4 点・計 4k+2 点・
W = 5 点部分集合の min max(xspan, yspan)・D は 45° 回転座標）において

**W(t) = D(t) = 0 ⟺ t = cot(πa/b)**（gcd(a,b)=1・1 ≤ a < b/4・
2D ≤ k・D = b/gcd(b,2)）。

崩壊 ⟺ ある位置の多重度 ≥ 5（5 点の一致が W = D = 0 と同値）。
補題1（rung 位置集合の交差 ⟺ (r±r')φ ≡ 0 mod π/2 ⟺ r ≡ ±r' mod D）
と補題3（mod D クラス分解による多重度の閉形式:
類 0 は 1+2⌊k/D⌋・類 D/2 は 2N・一般類は N_c）から、
k ≥ 2D ⟺ 類 0 の多重度 ≥ 5、k < 2D ⟹ 全類 ≤ 4。

### 系A〜E

- 系A: 4k+2 点の位置多重集合の閉形式（11,546 ケース multiset 完全一致）。
- 系B: C_k ⊆ C_{k+1}（単調）。
- 系C: 初出現 k* = 2D・その時多重度ちょうど 5・位置 (0,±R)・rung {0,D,2D}。
- 系D: 有理 t > 1 はどの k でも崩壊しない（Olmsted 1945）。
  整数盤面では崩壊は起きない（模型のみの現象）。
- 系E: t=1 境界の最大多重度は k+1。

### 備考1（勝者サイズ q 一般化）

k*_q = ⌈(q−1)D/2⌉（全 q ≥ 2）。q 奇数は類 0・q 偶数は
類 D/2（4|b）または中央一般類（D 奇数）が到達。1,660 + 308
ケースの機械支持つき。

### 備考2（σ₁・τ の新同定・特殊値プール観察）

**σ₁ = cot(3π/16)・τ = cot(π/16)**（k=4/5 地図の O8 双子境界・
K2651/K2652）が厳密同定され、いずれも k=16 からの崩壊点。
k=7 の交換点 3 点（K2658）は k=24/22/26 からの崩壊点。
√3・1+√2・2+√3 も含め、出版済み初等特殊値はすべて崩壊
スケジュールに入る。プール統一は観察（定理主張なし）。

## 対象範囲

定理 CG・系A〜E・備考1 は手証明により全称（実 t > 1・全 k ≥ 1・
備考1 は全 q ≥ 2）。機械検証は有限（k ≤ 30・b ≤ 4k・q ≤ 12）だが
双方向で候補空間は補題2により完全。備考2 のプール統一は有限支持の
観察。k9prelim への予測（k=9 = {√3, 1+√2}）は本 kit の exact census
による（相手の独立実装と照合されることが望ましい）。

## 現在の根拠

- 手証明: 補題1/2/3 + 分類（proof.md 全文）。
- 機械: 11,546 ケース multiset 完全一致・275 初出現行・790 float
  第三経路・7 根号同定（tower 演算・位数検査・minpoly・float pin）・
  1,660+308 q 一般化・COLLAPSE6/7/8・K2658 k=7 構造の再現。
- 決定性: 7 出力 JSON が fresh 2 回実行で byte 一致。

## 限界

- failure 地図の区間構造（C6/C7/C8）は未分類（CG は W=D=0 の
  位置のみ）。備考2 のプール統一の構造定理化は長期レーン課題。
- k7full/k8full は未着手（補題1/3 は彼らの構造補題として利用可能）。
- Lean 形式化未実施。check.py/build.py 未実施（repo checkout なし・
  慣例開示）。verdicts 不消費。11×11 空盤 UNKNOWN 不変。
