# proof.md — k8bounds: C8 の 6 境界の厳密認証

主張者: s11 高速レーン 1030z claim（2026-12-19）。すべての検証は
`scripts/k8bounds.py`（Python 3・stdlib のみ・int/Fraction 演算のみ）で機械実行。
float は候補特定のみに使用し、すべての数値的主張は整数/Fraction 演算で厳密。

## 0. 設定と用語

- モデル: z_j = (t−i)^{16−j}(t+i)^j（k=8、j=0..8）。点集合 B(t) は 4k+2 = 34 点:
  r=0: (0, ±H₀)、r≥1: (±x_r, ±H_r) 4 符号。H_r = Re 部、x_r = Im 部
  （z_{8−r} の）。W(t) = 5 点部分集合の max(xspan, yspan) の最小値、
  D(t) = u,v 座標系での同種の最小値。
- 既知（K2660）: float 地図で failure（W=D）集合は 3 区間 + 孤立点 √3。
  6 境界 t* は k8map.json の transitions に記録。
- 交差構造: 境界の直外では W-winner は特定の pair（xspan）または
  window（band 内の y 順 5 連続の yspan）候補で値 Q(t)。直内では
  W = D = 2|x_r|（rung r の水平ペア）。境界は Q(t) = 2|x_r(t)| の根。

## 1. 主張（すべて機械検証済み・6/6）

各境界 Bi（i=1..6）について:

(T1) 交差多項式: P = Q − s·2x_{vr}（s ∈ {±1}、Q・x は整数係数多項式）は
     整数係数で、P(t*) は float で 0 に近い（スケール相対）。
(T2) Sturm: P は (t*−1e-5, t*+1e-5) と (t*−1e-3, t*+1e-3) の各区間に
     根をちょうど 1 つ持つ（Sturm 列・Fraction 端点）。
(T3) スポット符号: t*±2e-6 の 2 つの有理点で P の符号は厳密に反対。
(T4) 内側スポット（failure 側）: WD_int（斉次化整数評価）で
     W = D = 2|x_{vr}| が整数として厳密に成立（failure）。
(T5) 外側スポット: gap = D − W > 0 が整数として厳密に成立。
(T6) 分離区間: 幅 2e-12 の厳密有理区間で境界根を分離（P 上の二分法）。
(T7) 因子分解: P = (初等因子の積)·C。初等因子の census は
     Re/Im((t+i)^n)（n=1..30）、t²+1、t²−2、t²−3。
(T8) 余因子 C: 境界根は C の根（C の bracket 内 Sturm 根数 = 1）。
     C は Q 上既約（下の証明書）、有理根なし（完全な有理根定理）。
     ゆえに境界根の代数的次数 = deg C。

境界と構造（t* は k8map.json の float 境界、enter/exit は区間への出入り）:

| 境界 | t* | 外側候補 Q | 内側値 | sign | P の因子分解 | deg(t*) |
|---|---|---|---|---|---|---|
| B1-enter | 1.4436908030 | window(12,3) = −H₁−H₄ | 2x₈ | + | Re2·Re4·C10 | 10 |
| B2-exit | 1.4575458950 | window(12,3) = −H₁−H₄ | 2x₅ | + | (t²+1)³·C10 | 10 |
| B3-enter | 2.3010506096 | pair(20,30) = x₈+x₅ | 2x₈ | − | t·C14 | 14 |
| B4-exit | 2.5444478463 | pair(28,32) = x₇−x₈ | 2x₈ | + | t·C14 | 14 |
| B5-enter | 4.6093334902 | pair(22,0) = −x₆ | 2x₈ | + | t·(t²−1)·C12 | 12 |
| B6-exit | 4.8095465186 | pair(2,30) = x₈−x₁ | 2x₇ | − | t·Im3·Im7·C6 | 6 |

（点 index: 0,1 = (0,±H₀)、r≥1 は 2+4(r−1)+q、q=0..3 = (+,+),(+,−),(−,+),(−,−)。
window(a,b) は y-順 5 連続の下端 a・上端 b。pair(a,b) は x-extreme の下端 a・上端 b。）

## 2. 既約性証明書

### 2.1 1-prime 証明書（B1, B3, B4, B6）

f ∈ Z[x] が素数 p で f mod p が（p ∤ lc かつ）既約なら f は Q 上既約（Gauss）。
機械検証は F_p 上の Frobenius テスト（x^{p^n} ≡ x mod f、および各素因数 q | n に
対する gcd(x^{p^{n/q}} − x, f) = 1）+ squarefree 検査。
- B1: C10 mod 5 既約。
- B3: C14 の u 多項式（deg 7）mod 5 既約、かつ C14 自身も refinement で既約
  （primes 5,7）→ deg(t*) = 14。
- B4: 同様（primes 3,5）→ deg(t*) = 14。
- B6: C6 の u 多項式（deg 3）既約、C6 自身も既約（primes 3,7,11）→ deg(t*) = 6。

### 2.2 Dedekind パターン細分証明書（B2・新規手法）

f ∈ Z[x]、p ∤ lc(f)、f mod p が squarefree（= good prime）とする。
f = ∏F_i（Q 上既約分解、次数 n_i）なら、Dedekind の定理により f mod p の
既約因子次数の多重集合は (n_1, …, n_r) の細分（各 mod-p 因子はただ一つの
F_i に属し、F_i に属するものの次数和は n_i）。

よって: 有理根なし（→ n_i ≥ 2）の仮定下で、次数 n のすべての分割
（各部 ≥ 2）のうち、観測したすべての good-prime パターンを細分として
許容するものを列挙し、それが自明分割 (n) だけなら f は Q 上既約。

- B2 の C10: p=3 でパターン [5,5]、p=17 で [2,8]（いずれも good）。
  - 分割 5+5: [2,8] は 2 と 8 を 2 つの 5 に割り当てられない → 否定。
  - 分割 8+2, 7+3, 6+4, およびそれ以外の部 <5 を含む分割: [5,5] の
    各 5 次因子は部 ≥ 5 のただ一つの F_i に属し、2 つの 5 は両方とも
    部 5 未満には入らない → 2 部とも ≥5 の分割は 5+5 のみ → 否定済み。
  - 残る候補: (10) のみ → C10 は Q 上既約。
- 注意: B2 の C10 は試行したどの素数でも mod-p 既約にならない（Galois 群が
  10-サイクルを含まない）。単一素数証明書が使えない最初のケースであり、
  パターン細分証明書が必要になった。

機械検証: `_irred_cert`（k8bounds.py）が good-prime 列挙・パターン計算
（F_p 上の distinct-degree factorization）・細分可能性（exact bin packing）を
実行し、feasible_partitions を JSON に記録。

### 2.3 回文タワー+ノルム次数証明書（B5・新規手法）

B5 の余因子 C12 は偶多項式: C12 = u(t²)、u は 6 次で Q 上既約
（refinement、primes 3,7）。さらに u は回文的: u(x) = x³·v(x+1/x)、
v = 11z³−318z²+1924z−2984（3 次・Q 上既約・有理根なし）。
h(y) := v(y²−2) = H(y²)、H = 11s³−384s²+3328s−8192（3 次・既約）、
h も Q 上既約（primes 3,5）。

記号: t* = 境界根、r* = t*²、z* = r* + 1/r*（v の根）、y* = t* + 1/t*
（h の根、y*² = z* + 2）、K = Q(r*)、F = Q(z*)。

補題（機械検証可能な各ステップとともに）:
(L1) deg(r*) = 6（u 既約）。r* は X² − z*X + 1 の根として F 上 2 次 →
     deg(z*) = 3、[K:F] = 2（v 既約と整合、機械検証: v の既約性）。
(L2) deg(y*) = 6（h 既約）、y*² = z*+2 ∈ F → [Q(y*):F] = 2。
(L3) t* は X⁴ − z*X² + 1 の根（t*² + t*⁻² = z*）→ [Q(t*):F] ≤ 4。
     deg(t*) = 3·[Q(t*):F] ∈ {3,6,12}。6 | deg(t*)（Q(r*) ⊆ Q(t*)）より
     deg(t*) ∈ {6, 12}。
(L4) deg(t*) = 6 ⟺ t* ∈ K ⟺ r* が K の平方元。
     証明: t* ∈ K ⟺ t*² = r* が K で平方。r* = (z*+δ)/2（δ = √(z*²−4)、
     K = F(δ)）と書けば、r* が K の平方元 ⟺ a := √(z*+2) ∈ K
     （a ∈ K なら s := (a+δ/a)/2 ∈ K で s² = r*。逆に s ∈ K なら
     a := s + 1/s ∈ K で a² = z*+2）。a ∈ K ⟺ Q(y*) = K
     （y*² = z*+2、いずれも F の 2 次拡大で、y* ∉ F は h 既約による）。
(L5) F の 2 次拡大 F(√α) = F(√β) ⟺ αβ ∈ F²（α, β ∉ F²、char 0）。
     ここで α = z*²−4（K = F(√α)、α ∉ F² は r* ∉ F による）、
     β = z*+2（Q(y*) = F(√β)、β ∉ F² は y* ∉ F による）。
(L6) ノルム計算（Fraction 演算で厳密）: N_{F/Q}(z*−2) = 320/11、
     N(z*+2) = 8192/11、N(z*²−4) = 2621440/121、
     N((z*²−4)(z*+2)) = 21474836480/1331 = 2³²·5/11³。
     これは Q の平方数でない（分子 2³²·5・分母 11³）。
     αβ ∈ F² なら N(αβ) = N(w)² ∈ Q² となり矛盾 → αβ ∉ F² →
     Q(y*) ≠ K → t* ∉ K → deg(t*) = 12 → C12 は Q 上既約（t* の最小多項式
     は C12 と同次数）。

機械検証: `_palindrome_tower`（回文抽出・再構成で恒等的検証）、
`_irred_cert`（u, v, H, h の既約性）、`tower_degree_cert`（ノルム計算・
平方判定）が JSON にすべての値を記録。

## 3. 非初等性（6/6）

初等因子の census（Re/Im((t+i)^n)、n=1..30、t²+1、t²−2、t²−3）を P から
反復除去しても C にはどの初等因子も残らない（gcd 反復、6/6）。t* は C の根
（C の bracket 内 Sturm 根数 1）なので、t* は n ≤ 30 のいずれの
cot 値でも ±i でも √2, 1+√2, √3 でもない。k=7（K2659）で 6 境界すべてが
非初等になった転換は k=8 でも維持される。

## 4. 開示・限界

- float 探索（k8bounds_explore.py）は候補特定のみ。すべての数値的主張は
  k8bounds.py の int/Fraction 演算で厳密。
- 本 kit は「failure 集合 = 3 区間 + √3」の全称証明を含まない（k8full 課題）。
  認証されるのは 6 境界の局所構造と代数的同定。
- **k8prelim バグ開示**: `k8prelim._rational_roots_none` は (a) c0=0 のとき
  根 0 を見逃す、(b) 分母 q>1（q | lc）の有理根をテストしない。
  出版済み k8exchcot.json の第 1 交換点の `no_rational_roots: true`
  （Re13 について）は誤り: t=0 は Re((t+i)^13) の有理根（Re(i^13) = 0）。
  第 2 交換点（Im15）は完全検査でも有理根なし（正しい）。交換点の同定
  （bracket 内 Sturm 一意性・cot 一致 2e-16）には影響しない。
  k8bounds.py の `_rational_roots_exact` は完全な有理根定理を実装し、
  selftest で Re13 → {0} を明示的に検証する。
- k8bounds.py 変換時の own-bug: 初回 selftest に k=7 モデル固有の恒等式
  （x2+x7 = 2·Im9·Re5）が残っていた（k=8 では不成立）。k=8 で有効な
  5 恒等式（gcd(Im10,Re5)、Re4 分解、H0=(t²+1)^8、x0=0、Im16=−x8）に
  置換済み。出版物への影響なし（selftest は実行時に検証される）。

## 5. 再現

```
# kit の scripts/ に k8prelim.py（k8-prelim-0930z-20261219 kit）を置いて
python3 k8bounds.py            # selftest 12 項目 → 6 境界認証 → outputs/k8bounds.json
python3 k8bounds_explore.py    # float 候補特定（参考）
```

決定性: fresh 2 回実行で stdout・出力 JSON byte 一致を確認済み。
