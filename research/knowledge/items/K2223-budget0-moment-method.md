---
id: K2223
title: "放物線零和盤の budget-0 モーメント補題（紙証明）: 素朴鳩の巣の予算がちょうど0の盤（外点数 = C(k,3)、k ≡ 1 (mod 4) にのみ存在・n₀(k) = (C(k,3)+k−1)/2）では、飽和集合 T の全単射構造（外点 ↔ 3点組）から第1モーメントで sum(T) = 0、第2モーメントで sum(t²) = 2n(n+1)(2n+1)/(3((k−2)(k−3)+2)) = 4(1²+⋯+n²)/(k²−5k+8) が強制される。非整数ならその盤に飽和 k 点集合は存在しない。証人素数規則（奇素数 p | k²−5k+8、p ∉ {23} はつねに非整除性を証言・23はHensel鎖の分離で解析・純2冪はNagellの定理で k=5,93 のみ）への紙還元と3層機械走査（直接走査 k≤10⁶・survivor走査 k≤10⁸・指数方程式 x²+7=23·2^c のc≤400走査）により、k ≡ 1 (mod 4)、9 ≤ k（上限なし）のすべての budget-0 盤（k=9 n=46・k=13 n=149・k=17 n=348・k=21 n=675・k=25 n=1162…）が飽和集合なしと決定（k=5 n=7 のみ整数例外・完全列挙で飽和5点集合なしと整合。k の上限は 2026-12-13 0300z に K2229 が x²+7=23·2^c の完全解で撤廃）"
kind: proposition
status: proved
date: 2026-12-13
experiment: research/experiments/parabola-budget0-moment-0200z-20261213/
topics: [geometry, maximal-safe, counting-bounds, verification, parabola]
aliases:
- budget-0 moment lemma for saturated sets on the parabola board
- second-moment integrality obstruction at pigeonhole-tight boards
- saturated k-sets impossible at n0(k) = (C(k,3)+k-1)/2 for all k = 1 mod 4, k >= 9 (upper bound lifted by K2229)
- witness prime rule for D = k^2-5k+8 (odd p != 23 always witnesses)
relations:
- type: refines
  target: K2200
  note: "K2200 §2 の素朴鳩の巣 m−k ≤ C(k,3) の「ちょうどタイトな盤」（budget-0）において、単射の全単射化という構造を使い第1・第2モーメントの紙証明による必要条件を導出。k=9 n=46（0100z residue pigeonhole が機械でkill）を含む全 budget-0 盤を紙証明でkill"
- type: related
  target: K2220
  note: "下界側の先験的主張。k=13,17,21 の連鎖（n ≥ 148/346/673 で s ≥ 14/18/22）は本項の紙証明のみでも成立する（k=12..21 の機械killは K2224）"
- type: related
  target: K2229
  note: "本項の明示的残課題（k > 2^200 の全称には x²+7 = 23·2^c の完全解が必要）を K2229 が閉じた。完全解（解は (±4,0),(±19,4),(±27,5) のみ）により survivor 候補 D = 2^a·23 は k ∈ {12,16}（両方 k ≢ 1 mod 4 = budget-0 族外）のみで、全称killの量化範囲から上限が撤廃された（2026-12-13 0300z amend）"
artifacts:
- path: research/experiments/parabola-budget0-moment-0200z-20261213/README.md
  role: proof
  note: "補題M・命題W（証人素数規則）・23解析・Nagell還元の証明と3層機械走査の説明"
- path: research/experiments/parabola-budget0-moment-0200z-20261213/scripts/moment_scan.mjs
  role: verifier
  note: "直接 BigInt 整除判定: k ≡ 1 (mod 4)、9 ≤ k ≤ 10⁶ の 249,998 盤すべて非整数（例外 k=5 のみ）"
- path: research/experiments/parabola-budget0-moment-0200z-20261213/scripts/survivor_scan.mjs
  role: verifier
  note: "紙還元後の survivor 候補（k ≡ 85 (mod 92)・D = 2^a·23）の全数走査: k ≤ 10⁸ で 0 個"
- path: research/experiments/parabola-budget0-moment-0200z-20261213/scripts/eq23_scan.mjs
  role: verifier
  note: "指数方程式 x²+7 = 23·2^c の直接走査（c ≤ 400・k ≲ 2^200）: k ≡ 1 (mod 4) の解 0 個（解は x=19,27 のみで k=12,16・族外）"
- path: research/experiments/parabola-budget0-moment-0200z-20261213/scripts/rule_check.mjs
  role: verifier
  note: "紙還元（命題W・23解析・Nagell）の kill/survive 予測が 9 ≤ k ≤ 20000 の 4998 盤で直接計算と完全一致（不一致 0・証人規則不成立 0）"
- path: research/experiments/parabola-budget0-moment-0200z-20261213/scripts/sanity_k5n7.mjs
  role: analysis
  note: "唯一の整数例外 k=5 n=7（Σt²=70）の完全列挙（C(15,5)=3003）: 飽和5点集合は存在せず（safe 2244 個中 0）、例外は空振り（K2200 §4 の slack 盤 n=7 と整合）"
scope: "放物線零和盤 board(n) = [−n,n] 上のサイズ k の飽和（極大安全）集合に対する budget-0 盤（2n+1−k = C(k,3)）でのモーメント必要条件（全称・紙証明）。survivor 候補 D = 2^a·23 の不存在は K2229（x²+7 = 23·2^c の完全解）により全 k で確定し、全称killは k ≡ 1 (mod 4)、9 ≤ k（上限なし・無条件）"
evidence: "補題Mの証明: budget-0 では各外点 p が sum(τ) = −p（厳密等号）なる3点組 τ ⊆ T を必要とし、相異なる外点が相異なる3点組を必要とすることから（3点組の和は1値）、外点数 = 3点組数により割付けが全単射になる。以後の証明は README §1 参照（第1モーメント: C(k−1,2)·S = S ⟹ S = 0・k ≥ 4。第2モーメント: (k−2)(k−3)/2·Σt² = n(n+1)(2n+1)/3 − Σt²）。機械検証: moment_scan（10⁶）・survivor_scan（10⁸）・eq23_scan（c≤400）・rule_check（20000）の4層。k=9 n=46 のkillは0100z residue pigeonhole（機械 q=2）と本項（紙）の独立系統一致"
solution:
  board: 放物線零和盤 board(n) = [−n,n]（零和4点 = 共円4点と同値・飽和 = 極大安全）
  level: strong
  outcome: proved
  classification: [counting-bounds, maximal-safe]
  coverage: "補題M・命題W・23解析・Nagell還元は全称（紙）。全称killは k ≡ 1 (mod 4)、9 ≤ k（上限なし・K2229 により 2026-12-13 に上限撤廃）。budget-0 盤は k ≡ 1 (mod 4) にのみ存在（k=5,9,13,17,21,25,…）"
  conditions: 標準の飽和・安全定義（K2200 と同一）
  verification: [mathematical-proof, machine-check]
  certificate: 補題M・命題Wの初等証明（README §1–§2）+ 3層の有限完全走査（BigInt 厳密）
  independent_check: "k=9 n=46・k=13 n=149・k=17 n=348・k=21 n=675 は residue pigeonhole（K2224・modpigeon）の機械killと独立一致"
  note: "budget-0 盤は各 k ≡ 1 (mod 4) につき1個（素朴鳩の巣の最後の計数可能盤）。本項により k ≡ 1 (mod 4) の計数可能域は n₀(k) 未満に縮小されることが紙証明で従う。k=5 n=7 は例外だが完全列挙で飽和集合なし"
---

# K2223: budget-0 モーメント補題

## 1. 補題M（全称・紙証明）

T ⊆ board(n) = [−n,n]、|T| = k を飽和集合とし、2n+1−k = C(k,3)
（budget-0）とする。このとき sum(T) = 0 かつ

  sum(t²) = 2n(n+1)(2n+1) / (3((k−2)(k−3)+2)) = 4(1²+⋯+n²)/(k²−5k+8)

が成立する。とくに右辺が非整数なら、その盤に飽和 k 点集合は存在しない。

証明の骨子: 各外点 p は sum(τ) = −p（厳密等号）なる3点組 τ を必要とし、
相異なる外点は相異なる3点組を必要とする（3点組の和は1値）。budget-0 では
外点数と3点組数が等しいため割付けは全単射になり、3点組の和の多重集合は
board ∖ (−T) に一致する。第1モーメント（C(k−1,2)·S = S ⟹ S = 0・k ≥ 4）と
第2モーメント（各点対は k−2 個の3点組に属く）の比較で閉じる。
詳細はキット README §1。

## 2. 全称killの構造

budget-0 盤は k ≡ 1 (mod 4)（k ≥ 5）にのみ存在し n₀(k) = (C(k,3)+k−1)/2。
非整数性の証人は次の紙還元で特徴付けられる（キット README §2・命題W）:

- 奇素数 p | k²−5k+8、p ∉ {23} はつねに証人（p ∤ n, n+1, 2n+1 を剰余計算で示す）。
- 5 と 3 は D を割らない。23 は k ≡ 12 (mod 23) で証人・k ≡ 16 で釣り合い
  （Hensel リフト鎖は f: 361・g: 499 (mod 529) で分離し、v₂₃(D) ≥ 2 なら証人）。
- D = 2^a（純2冪）は Nagell の定理（x²+7 = 2^b の完全解）で k = 5, 93 のみ
  （k=5 は整数例外 Σt²=70・k=93 は2進付値でkill）。
- 残る候補は D = 2^a·23（k ≡ 85 (mod 92)）のみ ⟺ (2k−5)² + 7 = 23·2^{a+2}。

機械走査（moment_scan 10⁶・survivor_scan 10⁸・eq23_scan c≤400・rule_check 20000）
は survivor 0件を確認した。2026-12-13 0300z 追記: K2229 が指数方程式
x²+7 = 23·2^c の完全解（解は (±4,0),(±19,4),(±27,5) のみ・survivor は
2k−5 ∈ {±19,±27} ⟹ k ∈ {12,16} で共に族外）を確定したため、
k ≡ 1 (mod 4)、9 ≤ k の**全** budget-0 盤の kill が上限なしで確定
（残課題なし）。

## 3. 帰結

- k = 9, 13, 17, 21, 25, … の計数可能域は紙証明のみで n₀(k) 未満に縮小。
- k=13/17/21 の先験的下界連鎖（n ≥ 148/346/673 で s ≥ 14/18/22）は
  本項の紙証明のみで成立（K2224 の機械killと独立一致）。
