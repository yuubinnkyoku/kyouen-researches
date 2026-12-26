---
id: K3447
title: "K-2ADIC（全称・初等: 原始 (−h,h,0) 三点点組は h 奇 ⟺ k ≡ 0 (mod 4)・h 偶 ⟺ k ≡ 1 (mod 4) の完全双対を満たし k ≡ 2,3 (mod 4) は大域的に不可能・k ≥ 4 は全称）+ KSCAN-EQUIV（kscan 方程式の整数解（k | tb 付き）⟺ MN 系正整数解・disc 平方・y3 = kh−y2・Case A すべて自動）+ FAMA（Family A = k=h+1 の帰着 (t+h+1)(b+h+1)=(h+1)(2h²+2h+1) と必要条件 h ≡ 3 (mod 4)・h ≤ 200 で witness 84 個・うち 33 個は h ∈ {127..191} の新 witness・非 witness 幾何反例 4 件）"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- difference-of-squares
- parity
- search-procedure
- 2-adic-structure
aliases:
- K-2ADIC (proved, universal, elementary; the main theorem): every primitive (-h,h,0) triple (standard configuration, ANY class size) satisfies: h odd ⟹ k ≡ 0 (mod 4), and h even ⟹ k ≡ 1 (mod 4). In particular k ≡ 2 (mod 4) and k ≡ 3 (mod 4) are globally impossible, k = 2, 3 are impossible, and k >= 4 universally (k >= 4 with h odd, k >= 5 with h even). Components: (K-EVPAR) h odd ⟹ k even — A1 = tb + h^2 odd forces t, b both even, whence P ≡ Q ≡ kh (mod 2(k-1)) and PQ = kh^2*C_k gives (k-1)*kh^2*(2k-1) ≡ 0 (mod 2(k-1)) ⟺ h even, contradiction; (K-EVEN2MOD4) k ≡ 2 (mod 4) impossible — parity forces P ≡ Q (mod 2), v2(PQ) = 1 + 2v2(h) >= 1 forces P, Q both even hence h even, hence t, b even and A1 ≡ 0 (mod 4), contradicting the odd-center theorem; (K-CONG3MOD4) k ≡ 3 (mod 4) impossible — k odd forces h even (K-EVPAR), then with m = (k-1)/2 odd, P/2 ≡ Q/2 ≡ kh1 + m (mod 2m) gives P'Q' ≡ h1^2 + m^2 (mod 2m) versus P'Q' = k*C_k*h1^2 ≡ h1^2 (mod 2m), whence 2m | m^2, contradicting m odd; (K-C0MOD4-hEVEN) k ≡ 0 (mod 4) with h even impossible — same v2 chain as K-EVEN2MOD4 gives t, b even and A1 even. Machine-checked on all 1831 published witnesses: 0 violations, distribution exactly {h-odd, k ≡ 0: 884} ∪ {h-even, k ≡ 1: 947}.
- KSCAN-EQUIV (proved, universal lemma): for h >= 1, k >= 2, t ≡ b (mod 2), the following are equivalent: (L) the MN system m + n = (t+h)(b+h), mn = 2h^2*tb has a positive integer solution with k = tb/m; (K) k | tb and the kscan equation ((k-1)t + kh)((k-1)b + kh) = k*h^2*(2k^2-2k+1). The map is m = tb/k, n = 2kh^2, and disc = (n-m)^2 (automatic square), y3 = kh - y2 (automatic integer), and m < 2h^2 (Case A automatic — the kscan world excludes Case B entirely) all follow from (K) alone. Hence the kscan equation with k | tb is a COMPLETE structural description of the MN reduction, and the remaining filters (primitivity, ordering, class size exactly 3) are exactly the extra layers of verifyTB. Machine check h in {2..60}: mscan-type candidate set = kscan-type t-scan set (k <= 200) with 0 mismatches both directions; forward direction verified BigInt-exact on every candidate.
- FAMA-STRUCT (proved, universal): Family A (k = h+1) reduces to (t+h+1)(b+h+1) = (h+1)(2h^2+2h+1) =: N_h (the h^2 of the kscan equation cancels; note N_h = (h+1)(h^2+(h+1)^2) is a near-square, which drives the band structure of FAMA-COVERAGE). Every divisor split N_h = F*G (F < G) with t := F-h-1 > h, b := G-h-1 > t, (h+1) | tb reconstructs an MN solution via KSCAN-EQUIV, and conversely.
- FAMA-NEC (proved, universal): a Family A witness requires h ≡ 3 (mod 4). h even: N_h odd ⟹ F, G odd ⟹ t, b even ⟹ A1 = tb + h^2 ≡ 0 (mod 4) even, violating the odd-center theorem. h ≡ 1 (mod 4): v2(N_h) = v2(h+1) = 1 ⟹ F, G of opposite parity ⟹ t ≢ b (mod 2). Only h ≡ 3 (mod 4) survives (consistent with K-2ADIC: h odd ⟹ k = h+1 ≡ 0 mod 4).
- FAMA-COVERAGE (finite computation, h ≤ 200): Family A candidates exist at exactly 27 bands, all ≡ 3 (mod 4): {11,15,23,31,43,55,59,67,71,75,83,91,95,103,107,119,127,131,143,151,155,159,163,171,175,179,191}; 86 candidates, 84 verify as kernel D=h k=3 witnesses. The 51 witnesses with h ≤ 120 all appear in the published complete roster (independent cross-check of ROSTER-EXACT, 0 missing). The 33 witnesses at bands {127,131,143,151,155,159,163,171,175,179,191} are NEW, beyond the roster range h ≤ 120, extending the witnessed range of KERNEL-DMIN-EQ to h = 191 (existence only; no completeness claim beyond 120). 4 candidates (127,848,4136), (127,1824,2004), (163,206,23534), (163,414,15006) pass ALL universal/geometric filters but fail verifyTB at class size (target class has 4 or 6 good pairs) — the first explicit examples showing Family A membership does not imply witness.
- KLOW-EMPIRICAL (finite computation): within k ≤ 11, the staged raw scan (h in {2..300}, complete t-scan) shows stage-2 = 0 (parity + A1-odd kills everything; stage names S0..S4 are the kstage kit's internal filter stages, unrelated to the root-2-integrality "R2" of K3438–K3440) for k in {2,3,6,7,10,11} exactly as the four universal theorems predict; for the remaining open cases k in {4,8} (h odd only) and k in {5,9} (h even only), primitivity kills all stage-2 survivors except k=9 which has exactly ONE full-geometric survivor in h in {2..2000}: (h,t,b) = (2,5,9), which fails at class size 4 (consistent with the empty h=2 roster of ROSTER-EXACT/DMIN-DICHOTOMY). Hence no k ≤ 11 witness exists for h ≤ 2000; the observed k >= 12 remains unbroken, and the universal barrier is k >= 4 (k >= 5 if h even). Independent modular verification: the congruence system (kscan equation mod M + parity + k|tb + A1 odd + partial primitivity) is EMPTY for k in {2,3,6,7,10,11} at M = 16, 24, 48, 168, 80, 440 respectively (finite exhaustive enumeration; any integer solution induces a residue solution, so emptiness is a universal kill), confirming the hand proofs by machine.
relations:
- type: depends_on
  target: K3433
  note: K-DIV（kscan 方程式・k = tb/m・y3 = kh−y2）と ROSTER-EXACT（h ≤ 120 完全名簿・1831 witness）が本項の全前提。K3433 の k ≥ 2 を k ≥ 4 に改善し、「k ≥ 12 観測下界は未証明」の状況を k ∈ {4,5,8,9} の残存ケースまで押し下げた。K3433 scope 行を本項で更新
- type: depends_on
  target: K3432
  note: MN-REDUCE・CASEA-WINDOW・mscan 完全列挙データ・Family A 観測 {11,15,23,55,59,…} が前提。K3432 の K-PARAM エイリアス行と未解決リストの Family A 記述を本項（FAMA-STRUCT・FAMA-NEC・FAMA-COVERAGE）へ移譲して更新
- type: related
  target: K3434
  note: K-PARAM の p-付値独立証明（K3434 K-PARAM-ALG）と本項の K-2ADIC は手法が独立（p-付値 vs 2-付値・パリティ）。K3434 が順方向（MN→k 方程式）のみ扱ったのに対し本項は逆方向（KSCAN-EQUIV・kscan→MN の完全同値）を証明。K3434 未解決の「k の構造特徴付け」に K-2ADIC（mod 4 完全合同制約）と FAMA-STRUCT（Family A 側の完全特徴付け）を供給（Family A 以外の族は OPEN のまま）
- type: depends_on
  target: K3418
  note: EQ-GAP2-GEN が K-DIV 経由で前提
- type: related
  target: K3422
  note: (2,5,9) が h=2 の非 witness 幾何生存者（クラスサイズ 4）として DMIN-DICHOTOMY の実例側を補強
artifacts:
- path: research/experiments/kfam-1113z-20261226/README.md
  note: 定理 1–7 の完全証明（初等）・FAMA-COVERAGE 表・kstage 表・再現手順
- path: research/experiments/kfam-1113z-20261226/scripts/kfam.js
  note: equiv（KSCAN-EQUIV 機械検証）/fama（Family A 候補列挙+verifyTB）/klow（k ≤ 11 幾何走査）の 3 モード
- path: research/experiments/kfam-1113z-20261226/scripts/kmod.js
  note: 合同系の有限全列挙（モジュラー撃滅の独立機械検証）
- path: research/experiments/kfam-1113z-20261226/scripts/kstage.js
  note: 生の双一次解の段階別集計（R0..R4）
- path: research/experiments/kfam-1113z-20261226/scripts/duality.js
  note: 1831 witness への K-2ADIC 双対性検査（違反 0）
- path: research/experiments/kfam-1113z-20261226/scripts/famacross.js
  note: Family A witness（h ≤ 120・51 個）と published 完全名簿の完全一致検査（missing 0）
- path: research/experiments/kfam-1113z-20261226/scripts/whyks.js
  note: published ksolve.js v2 + whyTB 失敗段階トレーサ（classSize 反例 5 件の診断に使用）
- path: research/experiments/kfam-1113z-20261226/outputs/equiv-2-60.json
  note: h ∈ {2..60} 両方向 0 不一致・allPass
- path: research/experiments/kfam-1113z-20261226/outputs/fama-2-200.json
  note: 27 帯 86 候補・84 witness・帯別明細
- path: research/experiments/kfam-1113z-20261226/outputs/kstage-2-300.json
  note: k ∈ {2..11} の R0..R4 段階表・(2,5,9) 唯一生存
- path: research/experiments/kfam-1113z-20261226/outputs/kstage-open-2-2000.json
  note: h ≤ 2000 で残存 4 ケースの R4 は (2,5,9) のみ
- path: research/experiments/kfam-1113z-20261226/outputs/kmod-targeted.json
  note: k ∈ {2,3,6,7,10,11} は M = 16,24,48,168,80,440 で EMPTY・k ∈ {4,5,8,9} は残留
- path: research/experiments/kfam-1113z-20261226/outputs/duality-1831.json
  note: 1831 witness・違反 0・分布 {h奇 k≡0: 884, h偶 k≡1: 947}
- path: research/experiments/kfam-1113z-20261226/outputs/famacross.json
  note: checked 51・missing 0・16 帯すべて allInRoster
- path: research/experiments/kfam-1113z-20261226/outputs/nonwitness-why.json
  note: 非 witness 反例 5 件（Family A 4 件 + (2,5,9)）の失敗段階 = classSize
- path: research/experiments/kfam-1113z-20261226/outputs/klow-4-2000.json
  note: k ∈ {2..11}・h ∈ {4..2000} 幾何生存者 0
scope: 定理 K-2ADIC（4 構成定理 K-EVPAR/K-EVEN2MOD4/K-CONG3MOD4/K-C0MOD4-hEVEN を含む）・KSCAN-EQUIV・FAMA-STRUCT・FAMA-NEC は全称（初等証明・前提は K3418/K3422/K3423/K3432/K3433 の出版済み全称定理のみ・クラスサイズ 3 は不問）。FAMA-COVERAGE・KLOW-EMPIRICAL・kstage・kmod は有限計算で全称主張ではない。k ∈ {4,5,8,9} の全称撃滅と k ≥ 12 の全称化は K3448 で解決（K-DIV-H: k = jh+1・27 対の完全列挙で k ≤ 11 全滅・全 witness で k ≥ 12）。Family A の h > 200 被覆と h ∈ {121..200} の witness 完全性は未調査（33 新 witness は存在定理として範囲 h ≤ 191 を拡大するのみ）。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）
evidence: 手証明 7 本（KSCAN-EQUIV・K-EVPAR・K-EVEN2MOD4・K-CONG3MOD4・K-C0MOD4-hEVEN・FAMA-STRUCT・FAMA-NEC・すべて初等）+ 1831 witness 双対性違反 0 + KSCAN-EQUIV 両方向機械一致（h ∈ {2..60}・BigInt）+ モジュラー撃滅 6 ケース EMPTY（M = 16,24,48,168,80,440・手証明と独立）+ kstage 段階表（S2=0 が撃滅 6 ケースで定理どおり）+ Family A 84 witness（うち 33 新規）と 4 非 witness 反例の whyTB 診断 + fama-roster 完全一致（51/51）+ (2,5,9) の特定とクラスサイズ説明 + 決定性（乱数不使用）
---

## K-2ADIC の証明の骨格（詳細はキット README）

- **K-EVPAR**: h 奇 ⟹ A1 奇 ⟹ tb 偶 ⟹ t,b 偶（パリティ）。
  k 奇と仮定すると (k−1)t ≡ 0 (mod 2(k−1))（t 偶）より
  P ≡ Q ≡ kh (mod 2(k−1)) ⟹ PQ ≡ k²h²。一方 PQ = kh²C_k なので
  kh²(k−1)(2k−1) ≡ 0 (mod 2(k−1)) ⟺ 2 | h。矛盾。
- **K-EVEN2MOD4**: k 偶 ⟹ t ≡ P (mod 2)（奇数除算の偶奇保存）より
  パリティ ⟺ P ≡ Q (mod 2)。v₂(PQ) = 1 + 2v₂(h) ⟹ P,Q とも偶
  ⟹ h 偶 ⟹ t,b 偶 ⟹ A1 ≡ 0 (mod 4) 偶。奇中心に矛盾。
- **K-CONG3MOD4**: k ≡ 3 mod 4 ⟹ h 偶（EVPAR）。P/2 = mt + kh₁
  （m = (k−1)/2 奇）とおくと A1 奇 ⟹ t,b 奇 ⟹ P/2 ≡ kh₁+m (mod 2m)。
  平方比較で P′Q′ ≡ h₁²+m² vs ≡ h₁² (mod 2m) ⟹ 2m | m² ⟹ m 偶。矛盾。
- **K-C0MOD4-hEVEN**: v₂(PQ) ≥ 4 + 2v₂(h) ⟹ P,Q とも偶 ⟹ t,b 偶
  ⟹ A1 偶。奇中心に矛盾。
- **系（K-2ADIC）**: h 奇 → k ≡ 0 (mod 4)、h 偶 → k ≡ 1 (mod 4)。
  k = 2, 3 不可能 ⟹ k ≥ 4。

## FAMA の骨格

- k = h+1 を kscan 方程式に代入すると左辺 = h²(t+h+1)(b+h+1) となり
  h² が約分: **(t+h+1)(b+h+1) = (h+1)(2h²+2h+1)**。
  被覆帯の一覧・非 witness 反例は FAMA-COVERAGE 参照。
- h 偶: N_h 奇 ⟹ F,G 奇 ⟹ t,b 偶 ⟹ A1 偶（不可）。
  h ≡ 1 (mod 4): v₂(N_h) = 1 ⟹ F,G 混合偶奇 ⟹ パリティ違反（不可）。
  よって **h ≡ 3 (mod 4) が必要**。被覆帯 27 はすべてこれに一致。

## 検証

- 1831 witness 全件で K-2ADIC 双対性: 違反 0（h 奇 884 個すべて
  k ≡ 0 mod 4、h 偶 947 個すべて k ≡ 1 mod 4）。
- KSCAN-EQUIV: h ∈ {2..60} で mscan 型候補と kscan 型 t-走査候補が
  (t,b) 完全一致（順方向 BigInt 直接照合・逆方向不一致 0）。
- モジュラー独立検証: 撃滅ケース k ∈ {2,3,6,7,10,11} の合同系が
  M = 16,24,48,168,80,440 で EMPTY（有限全列挙）。手証明と独立。
- kstage 段階表: 撃滅ケースは S2 = 0（定理どおり）、残存ケースは
  原始性で全滅、k=9 のみ (2,5,9) が完全幾何生存（クラスサイズ 4）。
- Family A: h ≤ 200 で 27 帯 86 候補 84 witness。h ≤ 120 の 51 個は
  published 完全名簿に全件含まれる（famacross・missing 0）。
  4 件の非 witness 反例はすべて classSize 段階で失敗（whyTB 診断）。
- 決定性: 全スクリプト乱数不使用・再実行で同一出力。

## 未解決（次課題）

1. （K3448 で解決済み）k ∈ {4,5,8,9} の全称撃滅と k ≥ 12 の全称化は
   K-DIV-H（h | k−1・k = jh+1）+ 27 対完全列挙で完了。残るは
   (h,j) 平面の被覆構造と j ≥ 2 の族の帯構造（K3448 の未解決参照）。
2. Family A の h > 200 被覆（被覆帯の密度・Number theory of
   N_h = (h+1)(h²+(h+1)²) の near-square 因子）。
3. h ∈ {121..200} の witness 完全性（mscan 延長 or Family A 以外の
   family の構造解析）。33 新 witness は存在のみ保証。
4. FAMA 非 witness 反例の一般条件（クラスサイズ > 3 になる
   Family A 分裂の特徴付け）。
