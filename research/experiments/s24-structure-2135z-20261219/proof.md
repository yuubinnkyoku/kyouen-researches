# s ∈ {2,4} の D 構造の完全決定: q0 族の勝利と ep 符号による s=4 の分離 (fast lane s11, 2135z)

K2681 s24probe が [COMPUTED] で残した「s ∈ {2,4} では 130/190 spot で
D ≠ D(T)」観察の構造的原因を完全に決定する。s ∈ {2,4} の全
family spot (k = s/2+1、n = 4k+2 = 10 または 14) は C(n,5) 全列挙
(252 / 2002 集合) が自明に可能であり、1156 spot (有理 B <= 60、
A <= 500、gcd = 1) で D・勝者集合・第 2 値・第 2 値達成集合を
BigInt 厳密に計算した。結果は 3 分類に完全に分離し、
非自明な 2 つの閉形式が得られた。

判定ラベル: **[PROVED]** = 手証明、**[COMPUTED]** = 有限範囲の
厳密計算、**[OBSERVED]** = 数値・構造記録。

## 0. 結果

記号は K2680-K2682 kit と共通: t = A/B > 1 有理、φ = atan(B/A)、
s = round(π/(2φ)) ∈ {2,4}、k = s/2+1 (s=2: k=2, n=10; s=4: k=3, n=14)、
M = (A²+B²)^k、ep = sφ − π/2、e = |ep|、
D = min box over C(n,5) (u = x−y, v = x+y 座標)、
D(T) 値 = 2M sin2φ(cos e + sin e)、minV 値 = 2M sin(2φ+e)。
点ラベル: q0± = (0, ±M) (idxOf 0/1)、P{type}@r = rung r の
(sx·x_r, sy·H_r) (idxOf 2+4(r−1)+type、type a/b/c/d =
(1,1),(1,−1),(−1,1),(−1,−1))、x_r = −M sin2rφ、H_r = M cos2rφ。

**q0 族 (本 kit で新規定名)**: 5 点集合
{q0+, Pa@1, Pc@1, Pb@k, Pd@k} とその y 鏡像 {q0−, Pb@1, Pd@1, Pa@k, Pc@k}。
すなわち q0+ と rung 1 の x 鏡像対 (y = H_1 > 0 側)、rung k の
x 鏡像対 (y = −H_k > 0 側) の 5 点。全点が y > 0 (鏡像は y < 0)。
(x,y) → (−x, y) (x 鏡映) に関して q0+ は不動、2 対は交換するので、
(u,v) → (−v, −u) 対称 (反対角線対称) を持ち **u-span = v-span が自動成立**
(u 値多重集合 = −v 値多重集合)。box は正方形。

**定理 S24 (3 分類) [COMPUTED 1156/1156]**: s ∈ {2,4} family spot は
ep 符号で完全に 3 分類される (s=2 は t > 1 より 2φ < π/2 で常に
ep < 0):

| クラス | spot 数 | D | 勝者集合 | 第 2 値 | 第 2 値達成 |
|---|---|---|---|---|---|
| s=4, ep<0 | 369 | D(T) | T 族 4 集合 | minV | 8 集合 |
| s=4, ep>0 | 374 | **2M sin2φ** | q0 族 2 集合 | D(T) 値 | 12 集合 |
| s=2 (ep<0) | 413 | **2M cosφ(sin3φ−cos3φ)** | q0 族 2 集合 | D(T) 値 | 22 集合 |

- s=4, ep<0 では s >= 6 の family 法則 (K2680: D = D(T)、勝者 4、
  第 2 値 = minV、達成 8) が**そのまま**成立する。
- s=4, ep>0 と s=2 では T は最適でない (D < D(T))。勝者は q0 族
  (ちょうど 2 集合 = y 鏡像対) で、**T の値 D(T) が第 2 値になる**
  (s=4 ep>0: 374/374、s=2: 413/413)。
- minV 値は s=4 ep>0 では D < minV < D(T) に厳密にはさまれ
  (374/374)、s=2 では minV = 2M < D (413/413)。いずれも
  どの 5 点集合にも達成されない (達成されていれば第 2 値が
  minV 以下になるはず)。s=4 ep<0 では minV は第 2 値として達成。

**閉形式 (整数厳密式) [COMPUTED 1156/1156 + 導出は §3 で手証明]**:
N = A²+B² とおくと (k = s/2+1):

- **s=2**: D = 2A·N^(k−2)·(A+B)·(2AB − (A−B)²)
  (= M·2cosφ(sin3φ − cos3φ) = M·2√2 cosφ sin(3φ−π/4))。
  例 t=4/3 (A=4,B=3,k=2): D = 2·4·7·23 = 1288、M = 625。
- **s=4, ep>0**: D = 4AB·N^(k−1) (= M·2sin2φ)。
  例 t=7/3 (A=7,B=3,k=3): D = 4·21·58² = 282576、M = 58³ = 195112。
- **s=4, ep<0**: D = D(T) = 4AB·N^(k−3)·[4AB(A²−B²) + (A²−B²)² − 4A²B²]。
- 第 2 値の整数式: s=2: D(T) = 4AB(A²−B²+2AB)·N^(k−2)。
  s=4 ep>0: D(T) = 4AB·N^(k−3)·[4AB(A²−B²) − (A²−B²)² + 4A²B²]
  (ep>0 では cos e + sin e = sin4φ − cos4φ となることに注意)。
  s=4 ep<0: minV = 2(A²−B²)·N^(k−1) (= 2M cos2φ)。

**交差検証 [COMPUTED]**: K2681 s24probe (Bmax=24、190 spot、独立実装
sharp_s6.js) の全 190 行と本 census の D = D(T) 判定が 190/190 一致
( probe の 60 達成 spot はすべて本分類の s=4 ep<0、130 不達成は
s=2 または s=4 ep>0)。

## 1. 対象ドメイン

有理 B = 1..60、A = B+1..500、gcd(A,B) = 1、s = round(π/(2φ)) ∈ {2,4}。
s=2 ⟺ B/A ∈ (tan(π/5), 1) = (0.7265, 1)、s=4 ⟺ B/A ∈ (tan(π/9), tan(π/7)] =
(0.3640, 0.4816]。計 1156 spot (s=2: 413、s=4: 743 = 374 ep>0 + 369 ep<0)。
n = 4k+2 (10 または 14)、部分集合数 C(10,5) = 252、C(14,5) = 2002。
すべての box 計算は BigInt 厳密。float は φ・e・D/M 等の診断のみ。

## 2. q0 族の (u,v) 値と反対角線対称

q0+ = (0, M) ⟹ (u,v) = (−M, M)。rung r の点 (sx·x_r, sy·H_r) の
(u,v) = (sx·x_r − sy·H_r, sx·x_r + sy·H_r)。x 鏡映 (x,y) → (−x,y) は
(u,v) → (−v,−u) を誘導する。q0 族の 5 点のうち 4 点が x 鏡映対
(Pa@1 ↔ Pc@1、Pb@k ↔ Pd@k) で q0+ = (0,M) は不動 (u = −v)。
よって u 値多重集合 = −v 値多重集合 となり u-span = v-span、
box = u-span (正方形)。これは s ∈ {2,4} の全クラスの q0 族で
構造的に自動成立する (§3 の閉形式導出で u-span のみ計算すればよい)。

## 3. 閉形式の導出 [PROVED]

### 3.1 s=4, ep>0: D = 2M sin2φ

ブランチ: φ ∈ (π/8, π/7] (ep > 0 ⟺ 4φ > π/2)。2φ ∈ (π/4, 2π/7]、
f̃₁ := sin2φ − cos2φ >= 0、g̃₁ := sin2φ + cos2φ > 1.4、
cos4φ <= 0。rung 3 (k=3): s₃ := sin6φ、c₃ := cos6φ
(6φ ∈ (3π/4, 6π/7] ⊂ (π/2, π)、s₃ > 0、c₃ < 0)。

q0 族 {q0+, Pa@1, Pc@1, Pb@3, Pd@3} の u 値 (/M):
q0+: −1、Pa@1: −g̃₁、Pc@1: f̃₁、Pb@3: c₃−s₃、Pd@3: s₃+c₃。

恒等式 (積和公式より直ち):
- g̃₁ − (s₃−c₃) = −2 cos4φ·f̃₁
- f̃₁ − (s₃+c₃) = −2 cos4φ·g̃₁

ブランチ上 cos4φ <= 0、f̃₁ >= 0、g̃₁ > 0 より
s₃−c₃ <= g̃₁、s₃+c₃ <= f̃₁。また c₃−s₃ >= −g̃₁ (前式)、
−1 ∈ [−g̃₁, f̃₁] (g̃₁ > 1)。よって min u = −g̃₁、max u = f̃₁、

**u-span = f̃₁ + g̃₁ = 2 sin2φ**。v-span も等しい (§2)。∎

### 3.2 s=2: D = 2M cosφ(sin3φ − cos3φ)

ブランチ: t > 1 より φ ∈ (π/5, π/4) (s=2 かつ t>1)。2φ ∈ (2π/5, π/2)、
f̃₁ = sin2φ − cos2φ ∈ (0.64, 1)、4φ ∈ (4π/5, π)。
s₄ := sin4φ、c₄ := cos4φ (s₄ > 0、c₄ < 0、s₄+c₄ < 0)。
3φ ∈ (3π/5, 3π/4) ⊂ (π/2, π) より cos3φ < 0、cosφ−sinφ > 0。

q0 族 {q0+, Pa@1, Pc@1, Pb@2, Pd@2} の u 値 (/M):
−1、−g̃₁、f̃₁、c₄−s₄、s₄+c₄。v 値はその符号反転 (§2)。

- max u = f̃₁: f̃₁ > 0 > s₄+c₄ (s₄+c₄ = √2 sin(4φ+π/4)、
  4φ+π/4 ∈ (21π/20, 5π/4) で sin < 0) かつ f̃₁ > −1。
- min u = c₄−s₄: c₄−s₄ <= −1 (⟺ s₄−c₄ >= 1 ⟺ √2 sin(4φ−π/4) >= 1
  ⟺ 4φ >= π/2 ⟺ φ >= π/8 ✓)、
  c₄−s₄ <= −g̃₁ (⟺ (s₄−c₄) − g̃₁ = −2cos3φ(cosφ−sinφ) > 0、
  cos3φ < 0、cosφ > sinφ)、c₄−s₄ <= s₄+c₄ (⟺ c₄ <= 0 ✓)。

**u-span = f̃₁ − (c₄−s₄) = (s₄−c₄) + f̃₁**
= (sin4φ − cos4φ) + (sin2φ − cos2φ)
= [sin4φ + sin2φ] − [cos4φ + cos2φ]
= 2 sin3φ cosφ − 2 cos3φ cosφ
= **2 cosφ (sin3φ − cos3φ)**。v-span も等しい (§2)。∎

整数化: cosφ sin3φ = AB(3A²−B²)/N²、cosφ cos3φ = A²(A²−3B²)/N²
(sinφ = B/√N、cosφ = A/√N を代入して通分) より
D = 2N^k·[AB(3A²−B²) − A²(A²−3B²)]/N²
= 2A·N^(k−2)·(A+B)(2AB − (A−B)²)
(最後の因数分解は 3A²B−B³−A³+3AB² = (A+B)(2AB−(A−B)²) を展開確認)。

### 3.3 s=4, ep<0: D = D(T) は閉形式というより K2680 法則の延伸

s=4 ep<0 では census が D = D(T) (4 集合 T 族)、第 2 値 = minV
(8 集合) を与える [COMPUTED]。s >= 6 の証明 (K2680/K2681) の
s 依存部 (機械不等式・C5b) が s=4 でどう動くかは本 kit では未解析
(残課題 §7)。

### 3.4 ep<0 での q0 族 box と交叉点 (addendum) [PROVED]

s=4 ep<0 ブランチ (φ ∈ (π/9, π/8)) での q0 族の box:
2φ ∈ (2π/9, π/4) より f̃₁ < 0、6φ ∈ (2π/3, 3π/4) より
s₃+c₃ = √2 sin(6φ+π/4) ∈ (0, 0.37) > 0 > f̃₁ なので
max u = s₃+c₃。min u = −g̃₁ (恒等式
g̃₁−(s₃−c₃) = −2cos4φ·f̃₁ > 0 (cos4φ > 0、f̃₁ < 0) より
−g̃₁ < c₃−s₃、g̃₁ > 1 より −g̃₁ < −1)。
よって

**box_q0 (s=4, ep<0) = M(s₃+c₃+g̃₁) = M[(sin6φ+sin2φ)+(cos6φ+cos2φ)]
= 2M cos2φ (sin4φ+cos4φ) = cot2φ · D(T)**

(ep<0 では D(T) = 2M sin2φ(sin4φ+cos4φ))。2φ ∈ (2π/9, π/4) で
cot2φ ∈ (1, cot(2π/9)) > 1 なので **box_q0 > D(T) が厳密**、
等号はちょうど ep = 0 (2φ = π/4、cot2φ = 1) で成立する。
これが §4 の ep 符号分離の完全な機構: q0 族は ep = 0 で T と同値、
ep > 0 で勝ち (box_q0 = 2M sin2φ < D(T))、ep < 0 で cot2φ 倍で
負ける。機械検証: 369/369 ep<0 spot で
box_q0·2AB = (A²−B²)·D(T) (BigInt) かつ box_q0 > D(T)
(outputs/q0ep-check.json)。

**s=2 の gap 恒等式 [PROVED]**: D(T) − D = M(1 − sin2φ + cos2φ)
= 2A(A−B)·N^(k−1)。導出: 2cosφ sin3φ = sin4φ+sin2φ、
2cosφ cos3φ = cos4φ+cos2φ (積和公式) を
D(T)−D = M[2sin2φ(sin2φ+cos2φ) − 2cosφ(sin3φ−cos3φ)] に代入すると
sin4φ 項と cos4φ 項が打ち消し合って残るのは −sin2φ+cos2φ+1。
s=2 ブランチ (2φ ∈ (2π/5, π/2)) で 1−sin2φ+cos2φ > 0 (cos2φ > 0 >
sin2φ−1) より D(T) > D が従う。機械検証: 413/413 spot で
DT2 − D2 = 2A(A−B)·N^(k−1) (BigInt)。
(この恒等式は 2145z claim が予告した式と同一。)

## 4. ep 符号による s=4 の完全分離 [COMPUTED]

743 s=4 spot 中、ep>0 の 374 はすべて q0 族勝利・D = 2M sin2φ・
第 2 値 = D(T)、ep<0 の 369 はすべて T 族勝利・D = D(T)・
第 2 値 = minV。例外なし。機構: §3.1 の q0 族 span 条件
(cos4φ <= 0 ∧ f̃₁ >= 0) はちょうど ep >= 0 (4φ >= π/2) と同値で、
ep > 0 で q0 族の box = 2M sin2φ < D(T) = 2M sin2φ(cos e+sin e)
(cos e + sin e > 1)。ep < 0 では f̃₁ < 0 となり q0 族の box は
大きくなり (本 kit では一般式は未導出)、T が勝つ (census による)。

s=2 は t > 1 のとき常に ep < 0 だが、それでも T は最適でない。
これは s=2 では T 構成自体が存在しない (p2/p3 = {s/2±1} = {0,2} の
rung 0 がモデルにない) ことと対応する。ただし D(T) の値は
22 集合で達成される (第 2 値)。

## 5. 機械検証 [COMPUTED]

- **census** (outputs/s24-census.json): 1156 spot。全行で
  D・勝者集合・第 2 値・DcfMatch (整数閉形式との BigInt 一致)・
  winOK (予想勝者族との一致)・secondOK (予想第 2 値との BigInt 一致)。
  checks: s2_DcfMatch 413/413、s2_winOK 413/413、s2_secondOK 413/413、
  s4p_DcfMatch 374/374、s4p_winOK 374/374、s4p_secondOK 374/374、
  s4n_DcfMatch (=D(T) 整数式) 369/369、s4n_winnersAreTfamily 369/369、
  s4n_secondOK (=minV 整数式) 369/369、s4n_nSecond8 369/369。
- **順序**: s2: minV = 2M < D < D(T) 413/413、
  s4p: D < minV < D(T) 374/374、s4n: D(T) = D < minV 369/369
  (float 1e-12)。
- **spot モード** (outputs/spot-4-3.json, spot-7-3.json): t=4/3 は
  D = 1288、勝者 2、第 2 値 = 1488 = D(T)、達成 22 集合
  (q0 両方を含む 16 + 片方のみ 6)。t=7/3 は D = 282576、勝者 2、
  第 2 値 = 296016 = D(T)、達成 12 集合 (T 族 4 を含む 6+6)。
- **交差検証**: K2681 s24probe 190 行と D = D(T) 判定 190/190 一致。
- **決定性**: census 2 回実行バイト一致 (md5 a3befcbb…) [OBSERVED]。
- **q0ep** (addendum、outputs/q0ep-check.json): s=4 全 743 spot で
  q0 族 box を直接計算し、ep>0 で 4AB·N^(k−1) (= D)、ep<0 で
  cot2φ·D(T) (整数式 box_q0·2AB = (A²−B²)·D(T)) かつ > D(T) を
  BigInt 検証 (374+369 すべて)。s=2 全 413 spot で gap 恒等式
  DT2−D2 = 2A(A−B)·N^(k−1) を BigInt 検証。決定性 2 回バイト一致。

## 6. 既存結果との関係

- **K2681 (SHARP-core s >= 6)**: s24probe の「s ∈ {2,4} で 130/190
  D ≠ D(T)」は本 kit で構造的に完全説明された (ep 符号分類 +
  q0 族)。SHARP-core の s >= 6 境界は最適である: s=4 ep>0 と s=2
  では q0 族が T を厳密に下回る。s=4 ep<0 は SHARP-core の
  (未証明の) 延伸域で D = D(T) が成立 [COMPUTED]。
- **K2680/K2682 (第 2 値法則)**: second = min{minV, F4box} は
  s >= 6 の法則。s ∈ {2,4} では F4 族が存在せず (rF = s/2−2 < 1)、
  第 2 値は minV ではなく D(T) 値 (s=2・s=4 ep>0) または minV
  (s=4 ep<0、s >= 6 と同じ)。K2682 の法則の s >= 6 境界も最適。
- **K2678 (TOP3/minV)**: minV 値は s=4 ep>0 では達成されない
  (D と第 2 値の間に厳密にはさまれる)。minV 族構成の前提が
  s=4 ep>0・s=2 で壊れる初の実例。

## 7. 残課題

- s=4 ep<0 での D = D(T) の (K2680 型) 証明: s >= 6 証明の
  s 依存部 (機械不等式・C5b) を s=4 に適合させるか、
  n = 14 の全列挙構造を使った別証明。
- ~~ep < 0 での q0 族 box の一般式~~ (addendum で解決: §3.4、
  box_q0 = cot2φ·D(T)、交叉点 ep = 0)。
- s=2 の第 2 値達成 22 集合・s=4 ep>0 の 12 集合の構造整理
  (T 族との関係、both-q0 集合の分類)。
- 11×11 接続: s ∈ {2,4} spot は n が小さく 11×11 には現れないが、
  「T が最適でないレジーム」の実例として D 側探索の設計に資する。

## 8. 制約と未実施

- repo checkout なし (check.py / build.py 未実施、慣例開示)。
- PC 到達不可 (scheduled task)。GitHub は github_app コネクタ経由。
- 11×11 空盤 UNKNOWN 不変。verdicts 不消費。
- §3 の手証明の形式検証 (Lean 等) は未実施。
- 定理 S24 の全称性 (1156 spot を超える s ∈ {2,4} spot でも
  3 分類が成り立つこと) は [COMPUTED] の域を出ない。
  ただし閉形式の導出 (§3.1, §3.2) は条件 (ブランチ上の符号) のもとで
  無限個の spot に対して有効 [PROVED]。
- 環境リセットが本セッション中途で発生 (kit3 ローカル分を喪失)。
  model.js は GitHub 出版済み kit から verbatim 回収
  (sha256 0819e248… 照合)、census は決定的再生成で復旧した。
