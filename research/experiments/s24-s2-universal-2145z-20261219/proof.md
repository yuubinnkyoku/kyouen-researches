# s=2 の全称定理化 (K2671 帰着) と s ∈ {2,4} の B ≤ 600 恒等式バッテリー (fast lane s11, 2145z)

K2683 (s24-structure-2135z) が [COMPUTED 1156 spot] として残した
s ∈ {2,4} の 3 分類のうち **s=2 行を全称定理に昇格**する。
K2671 (定理 k2map、k=2 の D(t) 全称記述) の certificate が
s=2 レジーム全体を単一部分区間で覆うことを用い、D の値・
達成集合がちょうど 2 つ (q0 族 + y 鏡像) であることまで
すべての s=2 spot で [PROVED] になる。あわせて K2683 の 3 分類・
全恒等式を B ≤ 600 (114,680 spot、約 100 倍規模) で再確認し、
K2681 s24probe との交差検証 (190/190) を第三実装で実行した。

判定ラベル: **[PROVED]** = 手証明または既存の機械検証付き全称証明
(K2671) への厳密な帰着、**[COMPUTED]** = 有限範囲の厳密計算、
**[OBSERVED]** = 数値・構造記録。

## 0. 結果

記号は K2680–K2683 kit と共通: t = A/B > 1 有理、φ = atan(B/A)、
s = round(π/(2φ))、k = s/2+1、M = (A²+B²)^k、N = A²+B²、
ep = sφ − π/2、D = min box over C(4k+2, 5) (u = x−y, v = x+y)、
D(T) = 2M sin2φ(cos e + sin e) (e = |ep|、K2680 の TOP3 値)。
点ラベルは model index 規約 (K2683 §0 と同一):
q0± = (0, ±M) (index 0/1)、P{type}@r = (sx·x_r, sy·H_r)
(index 2+4(r−1)+type、type a/b/c/d = (sx,sy) =
(1,1),(1,−1),(−1,1),(−1,−1))、x_r = −M sin2rφ、H_r = M cos2rφ
(ともに符号付き。Pa@r の x 座標は負になり得る)。

**定理 S2-univ [PROVED]**: s=2 family spot (⟺ t ∈ (1, cot(π/5))、
k=2、n=10) において、以下が**すべての実数 t ∈ (1, cot(π/5))**
(有理 spot に限らない) で成立する:

1. **D(t) = x₁+x₂−h₁+h₂** (k2map 座標: x₁ = 2t³+2t、h₁ = t⁴−1、
   x₂ = 4t³−4t、h₂ = |t⁴−6t²+1|)。整数形 (B⁴ 倍) では
   **D = 2A·N^(k−2)·(A+B)·(2AB−(A−B)²)**
   = **2M cosφ(sin3φ−cos3φ)** (K2683 §3.2 の閉形式と同一式。
   積和公式: sin2φ+sin4φ = 2sin3φcosφ、cos2φ+cos4φ = 2cos3φcosφ)。
2. **D 達成集合はちょうど 2 つ**: q0 族 {q0+, Pa@1, Pc@1, Pb@2, Pd@2}
   とその y 鏡像 {q0−, Pb@1, Pd@1, Pa@2, Pc@2}
   (K2683 の q0 族定義と同一集合)。
3. **box(T±) = M(1+sin4φ−cos4φ) = D(T)**。ここで T± =
   {Pa@1, Pb@1, Pa@2, Pb@2, q0±} (y 鏡像対 rung 1・2 + single rung 0、
   §2.4)。すなわち D(T) 値は T± によって常に達成される
   (s=2 では K2683 §4 の言う「rung 0 をペアに取る T 構成」は
   存在しないが、single を rung 0 に取る本構成が代わりに D(T) を
   達成する)。
4. **D(T) − D = 2A(A−B)·N^(k−1) > 0** (A > B)。よって
   **SHARP-core (D = D(T)) は s=2 全域で失敗**する。

**系 [PROVED]**: K2683 定理 S24 の s=2 行 (D の値・勝者 q0 族
2 集合・D(T) 値の達成) が [COMPUTED 413 spot] から全称 [PROVED]
に昇格。K2683 残課題「s=2 の K2671 k2map による全称定理化」完了。
SHARP-core (K2681) の s ≥ 6 境界の s=2 側も最適。

**B ≤ 600 バッテリー [COMPUTED]**: s=2 41,211 spot +
s=4 73,469 spot (ep>0 36,979 + ep<0 36,490) = 114,680 spot で
K2683 の 3 分類・全恒等式を再確認 (§4)。例外なし。

**交差検証 [COMPUTED]**: K2681 s24probe 190 行 (Bmax=24) と
D = D(T) 判定 190/190 一致 (第三の独立実装による再現)。

## 1. 対象ドメイン

s=2 ⟺ π/(2φ) ∈ [1.5, 2.5) ∩ t > 1 ⟺ φ ∈ (π/5, π/4) ⟺
t ∈ (1, cot(π/5))、cot(π/5) = √(1+2/√5) ≈ 1.3763819205。
k = 2、n = 10、C(10,5) = 252。s=4 は K2683 と同一レジーム
(t ∈ (cot(π/9), cot(π/7)] = (2.0765, 2.7475]、k=3、n=14、C(14,5) = 2002)。

## 2. 定理 S2-univ の証明

### 2.1 K2671 certificate への帰着 (D の値と達成集合)

K2671 (定理 k2map、[PROVED]: Sturm 根分離 + Fraction 全列挙
リフトによる機械検証付き全称証明) の certificate
`k2-trichotomy-1230z-20261219/outputs/k2walk.json` の領域 A
(h₂ 分岐 (1, α)、α = 1+√2) 第 1 部分区間は

  (1, t*),  t* = 122643846329503456220944176068810084628715 /
              87112285931760246646623899502532662132736
            ≈ 1.4078823098

であり、この区間上で **D = x₁+x₂−h₁+h₂** (aD_expr
"(x1-h1)-(-x2-h2)")、**winners_D = {0,2,4,6,8}, {1,3,5,7,9}**
(達成集合ちょうど 2 つ)、fail = false が証明されている
(サンプルでの 252 全列挙一致が「クラス vs 候補 piece 差の
根なし」により全区間へリフト。達成集合の切替えは差の根を
要求するので、リフト条件は達成集合の区間内一定性も保証する)。

**s=2 ドメインの包含**: cot(π/5) < t* は厳密に確認できる。
cot²(π/5) = (1+cos72°)/(1−cos72°) = 1+2/√5 (cos72° = (√5−1)/4
を代入・有理化) で、√5 ∈ (2.2360679, 2.2360680) より
cot²(π/5)·10⁹ ∈ (1894427190, 1894427191)。一方
t*²·10⁹ = 1982132598 (整数厳密計算) > 1894427191。
よって t* > cot(π/5) (∧ ともに > 1)。∎

したがって s=2 全域 (1, cot(π/5)) ⊂ (1, t*) で K2671 の
証明内容がそのまま適用され、D の値 (主張 1) と達成集合
ちょうど 2 つ (主張 2 の index 部分) が全称成立する。

### 2.2 k2map index ↔ model ラベルの対応 [PROVED]

k2map の 10 点は (0,±H₀), (±x₁,±h₁), (±x₂,±h₂)
(H₀ = (t²+1)²、x₁,h₁,x₂,h₂ > 0、index 2r{+,-}…は
winner_labels_D の r{0,1,2}{±}{±} 記法)、model の 10 点は
(0,±M), {(sx·x_r, sy·H_r)} で**点集合として同一**
(model の 4 符号組は (±|x_r|, ±|H_r|) を走査)。
u,v span は点集合の関数なので D・達成点集合は一致し、
違いはラベル付けのみ。s=2 分岐 (φ ∈ (π/5, π/4)) では
sin2φ > 0、cos2φ > 0、sin4φ > 0、cos4φ < 0 より
x₁ = M sin2φ、h₁ = M cos2φ、x₂ = M sin4φ、h₂ = −M cos4φ。
座標の符号付き比較 (例: model Pa@1 = (x₁^s, H₁) = (−M sin2φ, M cos2φ)
= k2map (−x₁, +h₁) = index 4) により:

  k2map {0,2,4,6,8} = model {q0+, Pc@1, Pa@1, Pd@2, Pb@2}
                    = q0 族 {q0+, Pa@1, Pc@1, Pb@2, Pd@2}
  k2map {1,3,5,7,9} = model {q0−, Pb@1, Pd@1, Pa@2, Pc@2}
                    = y 鏡像

(検算: t=4/3 で q0 族の u 値は −625, −775, 425, −863, −191、
u-span = 425−(−863) = 1288 = D ✓。整数検証も §4 の
all_D_k2map_piece・all_winner_sigs_expected で 41,211/41,211。)∎

### 2.3 閉形式の同一性 [PROVED]

k2map piece の三角化: x₁+x₂−h₁+h₂ =
M sin2φ + M sin4φ − M cos2φ − M cos4φ
(s2 分岐で h₂ = −M cos4φ)
= M[(sin2φ+sin4φ) − (cos2φ+cos4φ)]
= 2M cosφ (sin3φ − cos3φ) (積和公式)
= K2683 §3.2 の閉形式と同一。整数化 (sinφ = B/√N、cosφ = A/√N
を代入して通分) も K2683 と同一の
2A·N^(k−2)·(A+B)·(2AB−(A−B)²) に帰着。∎

### 2.4 box(T±) = D(T) [手証明]

s=2 での TOP3 構成 (computeDT: p1 = s/2 = 1、{p2,p3} は
β_r = dist(2rφ, π/2 mod π) 比較で {2, 0} — β₂ = 4φ−π/2 <
π/2 = β₀ (4φ ∈ (4π/5, π)) — より p2 = 2, p3 = 0):
**T± = {Pa@1, Pb@1, Pa@2, Pb@2, q0±}** (rung 1・2 の
y 鏡像対 (type a/b = 同じ x 符号・反対 y) と single rung 0)。

分岐上の事実 (φ ∈ (π/5, π/4)、記号は
f̃ = sinθ−cosθ、g̃ = sinθ+cosθ):
- f̃₁ = sin2φ−cos2φ ∈ (0.642, 1) > 0
  (2φ ∈ (2π/5, π/2)、sin2φ > cos2φ)。
- g̃₁ = sin2φ+cos2φ ∈ (0.951, 1.31)。
- sin4φ−cos4φ ∈ (0.809, 1.397)。**sin4φ−cos4φ > g̃₁ > 1**:
  (sin4φ−cos4φ) − g̃₁ = (sin4φ−sin2φ) − (cos4φ+cos2φ)
  = 2cos3φ(sinφ−cosφ) = −2cos3φ(cosφ−sinφ) > 0
  (3φ ∈ (3π/5, 3π/4) で cos3φ < 0、cosφ > sinφ)。
  g̃₁ > 1 ⟺ 2φ ∈ (0, π/2) ✓。
- |sin4φ+cos4φ| < 1: sin4φ+cos4φ = √2 sin(4φ+π/4)、
  4φ+π/4 ∈ (21π/20, 5π/4) で sin ∈ (−1, −0.156)。

T− の v 値 (= x+y、/M): q0+: +1、Pa@1: −sin2φ+cos2φ = −f̃₁、
Pb@1: −g̃₁、Pa@2: cos4φ−sin4φ = −(sin4φ−cos4φ)、
Pb@2: −(sin4φ+cos4φ) = |sin4φ+cos4φ| ∈ (0.156, 1)。
max v = 1 (q0+。他は負 or < 1)、
min v = −(sin4φ−cos4φ) (§の事実の 3 番目より最大)。
**v-span = 1 + sin4φ − cos4φ**。

T− の u 値 (/M): q0+: −1、Pa@1: −g̃₁、Pb@1: −f̃₁、
Pa@2: −(sin4φ+cos4φ) = |sin4φ+cos4φ|、
Pb@2: −(sin4φ−cos4φ)。
max u = |sin4φ+cos4φ|、min u = −(sin4φ−cos4φ)。
**u-span = |sin4φ+cos4φ| + sin4φ − cos4φ = −2cos4φ = 2|cos4φ|**。

u-span < v-span ⟺ 2|cos4φ| < 1+sin4φ−cos4φ ⟺
|sin4φ+cos4φ| < 1 ✓ (上の事実)。よって

**box(T−) = M(1+sin4φ−cos4φ)**。

D(T) 側: D(T) = 2M sin2φ(cos e+sin e)、e = π/2−2φ (s=2 は
常に ep < 0) より cos e+sin e = sin2φ+cos2φ なので
D(T) = 2M sin2φ(sin2φ+cos2φ) = M(1−cos4φ+sin4φ)
= M(1+sin4φ−cos4φ)。また computeDT の式では
D(T) = g[2]−f[0] = M(sin4φ+|cos4φ|) − (−M) = M(1+sin4φ−cos4φ)
(f[0] = |x₀|−|H₀| = −M、g[2] = M(sin4φ+|cos4φ|))。
**box(T±) = D(T)** (T+ は T− の y 鏡像で box 不変)。∎

### 2.5 gap の整数恒等式 [PROVED]

D(T) − D = M(1+sin4φ−cos4φ) − M(sin2φ+sin4φ−cos2φ−cos4φ)
= M(1 − sin2φ + cos2φ)
= M·(N − 2AB + A²−B²)/N = M·2A(A−B)/N
= **2A(A−B)·N^(k−1)** (k=2 で N^(k−1) = N) > 0 (A > B)。∎

K2683 addendum (§3.4) の gap 恒等式 (413 spot BigInt 検証)
と同一式。本 kit ではこれが「真の D」に対する全称主張として
成立すること (D の minimality が K2671 由来) が新しい。

## 3. s=4 側: B ≤ 600 での再確認と整数判定 [COMPUTED]

K2683 の 3 分類の s=4 側を B ≤ 600 (73,469 spot) で再確認
(いずれも有限計算、minimality の全称証明は含まない):

- **ep 符号の整数判定**: ep > 0 ⟺ 4φ > π/2 ⟺ t > 1+√2 ⟺
  **(A−B)² > 2B²** (t²−2t−1 > 0)。境界 t = 1+√2 は
  tan(π/8) = √2−1 が無理数なので有理 spot を持たない。
  B ≤ 600 で ep>0 36,979 / ep<0 36,490、**split_consistent**
  (ep>0 ⟺ D < D(T)、ep<0 ⟺ D = D(T)) 例外なし。
- **ep>0 側**: D = 4AB·N² = 2M sin2φ (K2683 閉形式と同一)、
  勝者 = q0 族 {q0+, Pa@1, Pc@1, Pb@3, Pd@3} + y 鏡像
  (36,979/36,979 で sig 一定)。独立検算: t=7/3 で勝者 index
  {0,2,4,11,13}, {1,3,5,10,12}、D = 282576 (K2683 §0 の例と
  一致)。D(T)−D = 4AB·[4AB(A²−B²) − (A²−B²)² + 4A²B² − N²]
  (整数恒等式、36,979/36,979)。
- **ep<0 側**: D = D(T)、勝者 = T 族 4 集合
  ({Pa@1,Pa@2,Pa@3,Pb@2,Pb@3} の鏡像軌道)、
  box(T±) = D(T) (36,490/36,490)。
- **s=4 の minimality は未解決のまま** (K2683 残課題。
  k=3 は rung 0..3 のみで C(14,5) = 2002 の場合分け構造証明が
  次課題)。

## 4. 機械検証 [COMPUTED]

- **verify B ≤ 600** (`outputs/verify-B600.json`):
  s=2 41,211 spot で (1) D(T)−D = 2A(A−B)N、(2) D = k2map piece
  (整数形 x₁=2ABN, x₂=4AB(A²−B²), h₁=(A²−B²)N,
  h₂=|(A²−B²)²−4A²B²|)、(3) box(T±) = D(T)、(4) 勝者 sig =
  q0 族 + y 鏡像 (K2683 規約) — すべて 41,211/41,211。
  s=4 73,469 spot で上記 §3 の全恒等式・sig 一定・split 一致、
  nBad = 0。実行 約 25 秒。
- **census B ≤ 120** (`outputs/census-s2-B120-digest.json`,
  `census-s4-B120-digest.json`): s=2 1,649 / s=4 2,950 spot。
  全行で WD_core (band 枝刈り) と C(n,5) 全列挙 (252/2002) の
  D が一致 (不一致なら throw)。full 出力の sha256 を digest 参照。
- **xcheck** (`outputs/xcheck-probe.json`): K2681 s24probe から
 抽出した 190 行 (`inputs/s24-probe-rows.json`) と
  D = D(T) 判定 190/190 一致 (集計 s=2 67/0・s=4 123/60 も
  出版 digest と一致)。
- **決定性**: verify B ≤ 120 を 2 回実行し byte 一致。
- **ラベル規約の修正開示**: 本セッションの初期出力は
  labelOfPt を絶対座標符号で振る誤りがあり、勝者ラベルが
  model index 規約と食い違っていた (D・DT・box(T±)・勝者の
  index 集合はすべて正しく、probe 190/190 も当初から一致。
  バグは表示ラベルのみに影響)。再検証時に発見・修正し、
  修正後の全出力で K2683 の q0 族・T 族と一致を確認済み。
  xcheck モードにも行分解の誤り ([A,B,t,s,eq] とすべき所を
  [A,B,s,eq] 入力に合わせず) があったため同時に修正
  (修正後 190/190)。

## 5. 既存結果との関係

- **K2671 (定理 k2map)**: 本定理の全称性の源泉。certificate
  領域 A 第 1 部分区間 (1, t*) が s=2 ドメインを丸ごと覆う
  こと、および winners_D の index 対応 (§2.2) が本 kit の
  新しい観察。k2map の D piece x₁+x₂−h₁+h₂ の有効域 (1, √3)
  のうち s=2 レジームでの意味付けが確定した。
- **K2683 (定理 S24)**: s=2 行が [COMPUTED] → [PROVED] に昇格。
  残課題「s=2 の K2671 k2map による全称定理化」を完了。
  s=4 側の 3 分類は B ≤ 600 で 100 倍規模の再確認のみ
  (minimality は残課題のまま)。
- **K2680 (D(T) = TOP3 値)**: s=2 での T± 構成
  (single rung 0 + y 鏡像対 rung 1・2) が box(T±) = D(T) を
  達成することを手証明 (§2.4)。K2683 §4 の「s=2 では T 構成が
  存在しない」は rung 0 をペアに取る構成の話であり、
  single を rung 0 に取る本構成は存在して D(T) を達成する。
- **K2681 (SHARP-core s ≥ 6)**: s=2 全域での SHARP-core 失敗が
  全称 [PROVED] となり、s ≥ 6 境界の s=2 側の最適性が確定
  (s=4 側は K2683 による閉形式 + 本 kit の B ≤ 600 再確認)。

## 6. 残課題

- s=4 の minimality の全称証明 (K2683 残課題。ep>0 側は
  q0 族 box = 2M sin2φ の全称性と「他の全 2001 集合が
 これを下回らない」ことの証明。k=3 の rung 構造
  (0..3) で K2671 方式 (Sturm 臨界分解) の適用が有力)。
- ep<0 での q0 族 box の一般式は K2683 addendum (21:45Z) が
  s=4 で cot2φ·D(T) を証明済み。s=2 は常に ep<0 だが
  q0 族が勝者 (box = D) なので別扱い (§2.3)。
- 第 2 値達成集合 (s=2 22 集合・s=4 ep>0 12 集合) の構造整理
  (K2683 残課題)。

## 7. 制約と未実施

- repo checkout なし (check.py / build.py 未実施、慣例開示)。
- PC 到達不可 (scheduled task)。GitHub は github_app コネクタ経由。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費。
- K2671 の証明は機械検証付き (Sturm + Fraction 全列挙リフト)。
  本定理はその certificate の 1 部分区間への帰着であり、
  帰着部分 (ドメイン包含・index 対応・§2.4 の手証明) は
  本 kit で完結。形式検証 (Lean 等) は未実施。
- 並走セッション (2130z: K2682、2135z: K2683) が同時間帯に
  出版。K2683 が本セッションの claim の s=4 側 (census +
  閉形式) を独立に出版済みのため、本 kit は s=2 全称化と
  B ≤ 600 拡張に絞って出版する (重複回避)。
