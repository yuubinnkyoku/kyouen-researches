---
id: K2667
title: "定理 B10（k=10 C10 境界認証 8/8: 4 区間 × 8 境界すべて厳密認証・Sturm 唯一性（±1e-5/±1e-3 の両 bracket で根数 1）・厳密スポット検査（内側 W = D = 2|x_vr| 斉次化整数で厳密成立・外側 gap = D − W > 0）・分離区間幅 2e-12（分数表記）・交差構造 pair×5・window×3・交差多項式 P は 7 本が次数 19 = 2k−1（B3 のみ 20）・因子分解で 8/8 非初等・非崩壊・境界根の代数的次数 16/16/12/15/16/19/16/10・B6 は P 自身が Q 上既約の素次数 19（初等因子ゼロは k=9 B4 の C17 に次ぐ 2 例目）・B4 は崩壊四次式 Q4A = 5t⁴−10t²+1 = Im5 が境界 P を割る（ラダー初・ただし境界根は C15 側で崩壊点ではない）・B3 は (t−1)²·(t²+4t+1)·(t²+1)²（ラダー初の重複 1 次因子・t²+4t+1 は Re6 の因子で根は負）・B8 は t·Im9·C10（Im9 = (3t²−1)(3t⁶−27t⁴+33t²−1) と完全分解）・新規 quartic-composite w-ansatz 既約性証明書（B5: z-side ノルム N_ab = 2³⁸/3² が有理平方で inconclusive・s-side mod-p パターンは p ≤ 2000 の 303 good prime で (2,2,2,2)/(4,4)/(1,1,1,1,2,2)/(1⁸) の 4 型のみで原理的に決着不能・W = B(S²) reducible ⟺ β* ∈ Q(β*)² ⟺ w = p(S²)+S·q(S²)・p(x)²−x·q(x)² = λB(x) の同次系を Q 上で完全探索（正規化 a₂=1・λ=1/B₄・a₀=±√(B₀/B₄)・a₁ は陽 4 次式の有理根定理）して解なし ⟹ W 既約 ⟹ deg t* = 16）・整数 failure t=2,3,6・交換点 cot(5π/34)/cot(π/19)・区間内崩壊点 cot(π/5)/cot(π/10) はすべて境界ではなく区間内部で K2666 予想 C10 と完全整合）"
kind: theorem
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- eps1
- k10-failure
relations:
- type: depends_on
  target: K2666
  note: 予想 C10 の 4 区間 × 8 境界（outputs/k10map.json の float 二分値）を認証対象として使用。8 境界の位置・内側値 rung（2x₁₀ 単独 ×2・2x₇→2x₁₀・2x₁₀→2x₉）・交換点・区間内崩壊点・整数 failure の配置がすべて厳密に確認された（C10 の境界部分が float から厳密に昇格）
- type: depends_on
  target: K2665
  note: k9bounds（C9 の 6 境界認証）の手法の k=10 版。Sturm・因子分解 census・1-prime/Dedekind パターン細分・回文タワー+ノルム（z-side/s-side）証明書を機械変換し、決着不能な B5 に对新する新規 w-ansatz 証明書を追加
- type: related
  target: K2664
  note: Theorem CG（k-ladder 崩壊分類）。k=10 で崩壊四次式 Q4A = 5t⁴−10t²+1 が初めて境界交差多項式 B4 の因子になるが、境界根は C15 側で非崩壊（崩壊点 cot(π/5) は区間 1 内部・CG 予測と整合）。どの余因子 C も Q4A/Q4B で割れない
aliases:
- THEOREM B10 (8/8 exact C10 boundary certification, 1430z): each of the 8 boundaries of the 4 k=10 failure intervals (K2666 conjecture C10) is exactly certified: crossing polynomial P = Q - s*2x_vr (integer coefficients, deg 19 = 2k-1 for 7 boundaries, deg 20 for B3), Sturm uniqueness in both (t*+-1e-5) and (t*+-1e-3) brackets, exact opposite signs at t*+-2e-6, exact homogeneous-integer spot checks (INSIDE: W = D = 2|x_vr| exactly, OUTSIDE: gap = D - W > 0), exact isolating intervals of width 2e-12 (recorded as Fractions). Crossing structures: pair-xspan 5 (B1 pair(36,26), B2 pair(22,32), B5 pair(24,38), B7 pair(30,0), B8 pair(2,38)), window-yspan 3 (B3 window(16,31), B4 window(16,34), B6 window(24,28)). Factorizations: B1/B2/B5/B7: t*(t^2-1)*C16, B3: (t-1)^2*(t^2+4t+1)*(t^2+1)^2*C12, B4: Im5*C15, B6: C19 (P itself), B8: t*Im9*C10. ALL 8 cofactors C are irreducible over Q (certificates below) with no rational roots, so deg(t*) = 16/16/12/15/16/19/16/10. All 8 boundaries are NON-elementary and NON-collapse (elementary gcd census includes Re/Im((t+i)^n) n<=34, t^2+1, quadratic collapse polys t^2-2/t^2-3, and for the first time the k=10 QUARTIC collapse polys Q4A = 5t^4-10t^2+1, Q4B = t^4-10t^2+5). NEW PHENOMENON (B4): the collapse quartic Q4A (= Im5) DIVIDES the boundary polynomial P of B4-exit — first time in the ladder a collapse polynomial divides a boundary P; the boundary root is on the C15 side, so the boundary is NOT a collapse point (cot(pi/5) = 1.3764 lies inside interval 1). NEW PHENOMENON (B3): (t-1)^2 is the first repeated linear factor of a boundary P in the ladder; t^2+4t+1 (factor of Re6, roots negative) and (t^2+1)^2 also appear; P has degree 20 (the other 7 have 19). NEW PHENOMENON (B6): P itself is irreducible over Q of PRIME degree 19 (second case of zero elementary factors after k=9 B4 C17; degree 17 -> 19). Boundary count 8 is the first increase in the ladder (k=7..10: 6, 6, 6, 8). Consistency with K2666: exchange points cot(5pi/34) = 2.008270726 (interval 2) and cot(pi/19) = 5.992671459 (interval 4), interval-internal collapse points cot(pi/5) (interval 1) and cot(pi/10) (interval 3), integer failures t=2 (interval 2), t=3 (interval 3), t=6 (interval 4) all lie strictly inside, none is a boundary.
- NEW METHOD: quartic-composite w-ansatz irreducibility certificate (B5, first use): the palindromic-tower z-side norm certificate is INCONCLUSIVE at B5 because N_ab = 2^38/3^2 = (2^19/3)^2 is a rational square (z* - 2 = s*^2 makes N(z*-2) always a square, first both-sides-square case in the ladder), and the s-side mod-p pattern method is ALSO structurally undecidable: over p <= 2000 the 303 good primes give only the 4 patterns (2,2,2,2)/(4,4)/(1,1,1,1,2,2)/(1^8), each of which admits a partial sum 4, so no Dedekind refinement can exclude a (4,4) split; the [8] pattern (1-prime) never occurs. Resolution: W = B(S^2) is reducible over Q iff beta* is a square in Q(beta*) iff W = w(S)w(-S) with w = p(S^2) + S*q(S^2), p(x)^2 - x*q(x)^2 = lambda*B(x) (p deg 2, q deg 1, q != 0, lambda != 0). After normalization a2 = 1, lambda = 1/B4, a0 = +-sqrt(B0/B4) (B0/B4 = 256 = 16^2), a1 ranges over the rational roots of an explicit quartic: eps=+1 branch 27a1^4 - 22656a1^2 - 282624a1 - 593920 = 0 has rational roots a1 in {-8/3, -40/3}, both rejected (c1^2 in {320/9, 128/9} not squares); eps=-1 branch 27a1^4 - 12288a1^2 + 524288 = 0 has discriminant 94371840 = 2^21*3^2*5 (not a square), no rational roots. Hence W is irreducible, so (a)+(b)+(c) give deg t* = 16 and C16 is irreducible. Both directions machine-verified in selftest: synthetic reducible B_syn = (x^2+2)^2 - x(x+3)^2 recovers w = S^4+S^3+3S+2 with w(S)w(-S) = B(S^2) checked as a product, and x^4-x-1 (B0/B4 = -1) is immediately irreducible.
artifacts:
- path: research/experiments/k10-bounds-1430z-20261219/scripts/k10bounds.py
  role: proof
  note: 認証本体（8 境界の Sturm・スポット・分離区間・因子分解 census・既約性証明書 1-prime/Dedekind/タワー z-side/s-side + 新規 quartic-composite w-ansatz・selftest 15 項目・整数/Fraction 演算のみ・stdlib only・決定的・実行 1.2 秒・k9bounds.py の直接一般化。kit k10-prelim-1330z-20261219 の scripts/k10prelim.py・outputs/k10map.json に依存）
- path: research/experiments/k10-bounds-1430z-20261219/scripts/k10bounds_explore.py
  role: doc
  note: float 探索（pair/window 候補と内側 rung の特定のみ・すべての数値的主張は k10bounds.py が厳密に検証）
- path: research/experiments/k10-bounds-1430z-20261219/outputs/k10bounds.json
  role: evidence
  note: 8 レコード（交差多項式・Sturm 根数・符号・厳密スポット W/D・分離区間（分数）・因子分解・余因子の既約性証明書・タワー z-side/s-side/w-ansatz 証明書・b_method）
- path: research/experiments/k10-bounds-1430z-20261219/proof.md
  role: proof
  note: 主張・方法・検証プロトコル・限界・own bug 開示（README.md は同内容の日本語要約）
- path: research/experiments/k10-bounds-1430z-20261219/MANIFEST-sha256.txt
  role: doc
  note: 全 5 ファイル sha256
---

## 命題

### 定理 B10（厳密・機械検証 8/8）

K2666 予想 C10 の 4 区間の 8 境界 B1..B8 すべてについて、以下が
整数/Fraction 演算で厳密に成立（float は候補特定のみ）:

- (T1) 交差多項式: P = Q − s·2x_{vr} は整数係数・次数 19（B3 のみ 20）。
  外側候補 Q は pair-xspan（B1 pair(36,26)・B2 pair(22,32)・B5
  pair(24,38)・B7 pair(30,0)・B8 pair(2,38)）または window-yspan
  （B3 window(16,31)・B4 window(16,34)・B6 window(24,28)）。
- (T2) Sturm: P は (t*±1e-5) と (t*±1e-3) の両区間で根をちょうど 1 つ。
- (T3) t*±2e-6 の符号は厳密に反対。
- (T4) 内側スポット: W = D = 2|x_{vr}| が斉次化整数として厳密成立。
- (T5) 外側スポット: gap = D − W > 0 が厳密成立。
- (T6) 幅 2e-12 の厳密有理分離区間（分数表記・JSON に記録）。
- (T7) 因子分解: P = (初等因子積)·C。census は Re/Im((t+i)^n)
  （n ≤ 34）・t²+1・崩壊二次式 t²−2, t²−3・**k=10 崩壊四次式
  Q4A = 5t⁴−10t²+1・Q4B = t⁴−10t²+5**（区間内崩壊点のため必須）。
- (T8) 余因子 C は Q 上既約（下記証明書）・有理根なし
  （完全有理根定理）⟹ 境界根の代数的次数 = deg C。

| 境界 | t* | 構造 | 内側値 | deg(t*) | 因子分解 | 証明書 |
|---|---|---|---|---|---|---|
| B1 | 1.3467247467 | pair(36,26) | 2x₁₀ | 16 | t·(t²−1)·C16 | Dedekind (p=5,7,11,13) |
| B2 | 1.4115847748 | pair(22,32) | 2x₁₀ | 16 | t·(t²−1)·C16 | z-side N_ab=2⁴²·3²/17³ 非平方 |
| B3 | 1.9975392376 | window(16,31) | 2x₇ | 12 | (t−1)²·(t²+4t+1)·(t²+1)²·C12 | 1-prime (mod 5 [12]) |
| B4 | 2.0182345866 | window(16,34) | 2x₁₀ | 15 | **Im5·C15（Im5 = Q4A）** | Dedekind (p=3,5,7) |
| B5 | 2.9594907078 | pair(24,38) | 2x₁₀ | 16 | t·(t²−1)·C16 | **s-side + w-ansatz（新規）** |
| B6 | 3.1948723433 | window(24,28) | 2x₁₀ | 19 | **C19（P 自身既約）** | Dedekind (p=3,7,13,17) |
| B7 | 5.8930320188 | pair(30,0) | 2x₁₀ | 16 | t·(t²−1)·C16 | z-side N_ab=2⁴⁰·3/7³ 非平方 |
| B8 | 6.0980394236 | pair(2,38) | 2x₉ | 10 | t·Im9·C10 | Dedekind (p=5,11,13,17) |

**8/8 非初等・非崩壊**（k=7/8/9 に続き維持）。交換点
cot(5π/34) ∈ (B3,B4)・cot(π/19) ∈ (B7,B8)、区間内崩壊点
cot(π/5) ∈ (B1,B2)・cot(π/10) ∈ (B5,B6)、整数 failure
t=2 ∈ (B3,B4)・t=3 ∈ (B5,B6)・t=6 ∈ (B7,B8) はすべて区間内部で
K2666 と完全整合。

### 新規手法: quartic-composite w-ansatz 証明書（B5）

k9bounds の 3 種の証明書が B5 で初めてすべて決着不能:

- z-side: N_ab = 2³⁸/3² = (2¹⁹/3)² は有理平方（z*−2 = s*² のため
  ノルム判定は原理的に使用不能・ラダー初の両側平方）。
- s-side mod-p パターン: p ≤ 2000 の 303 good prime で
  (2,2,2,2)/(4,4)/(1,1,1,1,2,2)/(1⁸) の 4 型のみ。いずれも
  4 の部分和が作れるため Dedekind 細分は (4,4) 分割を排除できない。
  [8] パターンは一度も現れない。

**解決**: W = B(S²) reducible ⟺ β* が Q(β*) の平方元 ⟺
W = w(S)w(−S)・w = p(S²)+S·q(S²)・p(x)²−x·q(x)² = λB(x)
（p deg 2・q deg 1・q ≠ 0・λ ≠ 0）の同次系を Q 上で完全探索。
正規化 a₂=1・λ=1/B₄・a₀=±√(B₀/B₄)（B₀/B₄ = 256 = 16²）後、
a₁ は陽な 4 次式の有理根定理で完全列挙:

- eps=+1: 27a₁⁴−22656a₁²−282624a₁−593920 = 0 の有理根
  a₁ ∈ {−8/3, −40/3} は c₁² ∈ {320/9, 128/9} 非平方で棄却。
- eps=−1: 27a₁⁴−12288a₁²+524288 = 0 は判別式
  94371840 = 2²¹·3²·5 非平方で有理根なし。

⟹ W 既約 ⟹ (a)+(b)+(c) ⟹ deg t* = 16 ⟹ C16 既約。
selftest で合成 reducible（B_syn = (x²+2)²−x(x+3)² から
w = S⁴+S³+3S+2 を復元・積検証）と irreducible（x⁴−x−1）の
両方向を検証。

### 新現象（k=9 になかったもの）

1. **B4: 崩壊四次式 Q4A = 5t⁴−10t²+1 = Im5 が境界 P を割る**
   （ラダー初。ただし境界根は C15 側で崩壊点ではない）。
2. **B3: (t−1)² はラダー初の重複 1 次因子**。t²+4t+1（Re6 の
   因子・根は負）と (t²+1)² も出現。P の次数は 20（他は 19）。
3. **B6: P 自身が Q 上既約の素次数 19**（初等因子ゼロは k=9 B4 の
   C17 に次ぐ 2 例目・次数 17 → 19）。
4. **境界数 8 はラダー初の増加**（k=7..10 で 6, 6, 6, 8・4 区間構造）。
5. **B5: z-side・s-side 両証明書が構造的に決着不能な最初のケース**
   （w-ansatz 導入の動機）。

## 検証プロトコル

- すべての数値的主張は整数/Fraction 演算（float は候補特定のみ）。
- Sturm 列は Fraction 端点で厳密。スポット検査は斉次化整数評価。
- 因子分解は gcd 反復（余りゼロ assert）+ 因子積による P の再構成検証。
- 既約性証明書: 1-prime（mod p で既約）・Dedekind パターン細分
  （可能分割の完全列挙）・回文タワー+ノルム（z-side/s-side）・
  w-ansatz（上記）。selftest 15/15 PASS。
- 決定的・stdlib only・fresh 2 回実行で出力 JSON が byte 一致
  （sha256 = 8bfbf2bd6c13679eb2a39843bc5af4dd7022c91356bc701dbefe43b2a479e971）。
- k9bounds の手法較正: 同一コード経路の k=9 構造（pair/window・
  t·(t²−1) 型因子分解・Dedekind 証明書）が再現。

## 限界

- 認証は 8 境界の同定と局所認証まで。「failure 集合 = 4 区間 +
  2 孤立点」の全称証明は未完了（k10full・候補ごとの全領域 Sturm
  符号解析が次課題。k9full も未）。
- 境界根の代数的次数の主張は余因子 C の Q 上既約性に依存
  （証明書は機械検証可能・Lean 形式化は未実施）。
- B5 の w-ansatz は W = B(S²) の 4 次合成構造に特化
  （一般次数への拡張は未実施）。
- verdicts 不消費・11×11 空盤 UNKNOWN 不変・check.py/build.py
  未実施（repo checkout なし・慣例開示）。
