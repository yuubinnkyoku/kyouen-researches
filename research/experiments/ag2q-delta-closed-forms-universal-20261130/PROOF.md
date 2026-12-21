# K1452 PROOF: 正則 hyperoval 4 点部分集合の対角線 δ(S) の全称閉形式と補題V・1直線あたり計数の全称証明

日付: 2026-11-30 / ステータス: **PROVEN (全称・任意 q=2^h)**
kit: probe_delta_forms.py (125 checks PASS) + verify_delta_forms.py (15 checks ALL_OK・独立実装)、
決定的・乱数不使用 / out/*.json。両スクリプト2走 byte 同一。

## 0. 設定

K1444/K1449/K1450/K1451 と同一の正規形: q=2^h、
H = {P(t)=(t²,t,1) : t∈GF(q)} ∪ {INF=(1,0,0), N=(0,1,0)}。
S ⊂ H は 4 点部分集合 (H 上は任意の 4-subset が完全四角形)。
カテゴリ: par2 (放物線2点+INF+N) / par3+N (放物線3点+N) / par3+INF (放物線3点+INF) / par4 (放物線4点)。
基礎直線 (char 2):
- 弦: P(u)P(v) の直線 = (1, u+v, uv)  (u≠v)
- N–P(t) = P(t) の接線 = (1, 0, t²)  (N は conic の nucleus・全接線が通る)
- INF–P(t) = (0, 1, t)
- INF–N = Z=0 (直線 z=0)
対角点の記号: S={A,B,C,D} に対し X=AB∩CD, Y=AC∩BD, Z'=AD∩BC、δ(S)=これらを通る直線
(char 2 では 3 対角点が常に共線・K1445 定理D)。

## 1. 定理A (δ のカテゴリ別全称閉形式) [PROVEN]

**par4**: S = {P(a),P(b),P(d),P(e)}。対角点は
- X = chord(a,b)∩chord(d,e) = (**σ₃**, ab+de, **σ₁**)
- Y = chord(a,d)∩chord(b,e) = (σ₃, ad+be, σ₁)
- Z'= chord(a,e)∩chord(b,d) = (σ₃, ae+bd, σ₁)
(σᵢ = {a,b,d,e} の初等対称関数、同行の計算は機械恒等式 S1 で確認)。
すなわち **3 対角点は x 座標 σ₃ と z 座標 σ₁ を共有し、y 座標だけが
σ₂ の 3 つの対分割 (ab+de, ad+be, ae+bd) で異なる**。
- 共線性は自明 (y 方向の平行移動で結ばれる) = char 2 対角点共線性 (K1445) の
  par4 構成的証明。
- 3 点が相異なる ⟺ (ab+de)+(ad+be) = (a+e)(b+d) ≠ 0 (distinct)。
- よって **δ(S) = (σ₁, 0, σ₃)** (直線 σ₁·x + σ₃·z = 0)。∎

**par3+INF**: S = {P(a),P(b),P(d),INF}。対角点は
- X = chord(a,b)∩INF-P(d) = (σ₂', d, 1)
- Y = chord(a,d)∩INF-P(b) = (σ₂', b, 1)
- Z'= chord(b,d)∩INF-P(a) = (σ₂', a, 1)
(σᵢ' = {a,b,d} の初等対称関数)。3 点は x 座標 σ₂'・z 座標 1 を共有し
y 座標が a,b,d。よって **δ(S) = (1, 0, σ₂')** (直線 x + σ₂' z = 0)。∎

**par3+N**: S = {P(a),P(b),P(d),N}。対角点は
- X = chord(a,b)∩N-P(d) = ((a+b)d², ab+d², a+b)
- Y = chord(a,d)∩N-P(b) = ((a+d)b², ad+b², a+d)
- Z'= chord(b,d)∩N-P(a) = ((b+d)a², bd+a², b+d)
であり、機械恒等式 (S3) により
**δ(S) = (b+d)·(A, B, C)**、
A = σ₁'²+σ₂', B = σ₁'σ₂'+σ₃', C = σ₂'²+σ₁'σ₃'。
古典恒等式 σ₁'σ₂'+σ₃' = (a+b)(a+d)(b+d) (char 2) より B = (a+b)(a+d)(b+d)。∎

**par2**: δ(P(s),P(t),INF,N) = (1, s+t, s²+st+t²) は K1451 §2 [PROVEN] のまま
(本 kit の S4 で記号的再導入)。

## 2. 補題V の全称証明 [PROVEN・全カテゴリ] (K1451 残務 (a) の閉鎖)

放物線点 P(u) ∈ δ ⟺ δ·P(u) = 0 を各カテゴリで計算する。

- **par4**: δ·P(u) = σ₁u² + σ₃。u=a を代入すると
  σ₁a²+σ₃ = a³ + a²(b+d+e) + a(bd+be+de) + bde = **(a+b)(a+d)(a+e)**。
  distinct なら ≠0。u=b,d,e も同様 (対称性)。∎
- **par3+INF**: δ·P(u) = u² + σ₂'。u=a: a²+ab+ad+bd = **(a+b)(a+d)** ≠ 0。
  INF ∈ δ ⟺ δ·INF = 1 = 0 は偽 (INF は S の頂点)。∎
- **par3+N**: δ·P(u) = A u² + B u + C。u=a: A a²+Ba+C = **((a+b)(a+d))²**
  (= (a²+ab+ad+bd)²・機械恒等式 S4) ≠ 0。
  N ∈ δ ⟺ δ·N = (b+d)B = (a+b)(a+d)(b+d)² ≠ 0。∎
- **par2**: K1451 §1 [PROVEN] (δ·P(s) = (s+t)² ≠ 0 など)。

これで補題V は全カテゴリ・任意 q=2^h で全称証明された
(K1451 の EXHAUSTIVE q≤64 からの昇格)。

## 3. 定理C (δ の像の直線クラス) [PROVEN・全称]

- **par4 → tangent family (N を通る全 q+1 本)**: δ = (σ₁,0,σ₃) の y 係数は
  0 なので δ は常に N を通る。σ₁ = 0 ⟺ δ = (0,0,σ₃) = **Z=0**
  (σ₁=0 のとき σ₃ = (a+b)(a+d)(b+d) ≠ 0・distinct)。
  σ₁≠0 なら有限接線 x + (σ₃/σ₁) z = 0 (P(√(σ₃/σ₁)) の接線)。
- **par3+INF → 有限接線のみ**: δ = (1,0,σ₂') は常に有限接線で Z=0 ではない。
- **par3+N → external [h奇] / chords∪INFlines [h偶]**:
  B = (a+b)(a+d)(b+d) ≠ 0 (distinct) なので δ は N を通らない
  (tangent family・Z=0 は排避)。x 係数 A = σ₁'²+σ₂' について
  x:=a+b, y:=a+d と置くと **A = x²+xy+y² (a に依存しない)**。
  A = 0 ⟺ (x/y)² + (x/y) + 1 = 0 ⟺ x/y ∈ μ₃∖{1} ⟺ 3 | (q−1)
  ⟺ **h 偶数** (y≠0・x≠y は distinct から自動)。
  A = 0 ⟺ δ = (0,B,C) = INFline。
  A ≠ 0 のとき δ と放物線の交わりは Au²+Bu+C = 0 の根で、
  2 次方程式の標準判定で根が存在 ⟺ Tr(CA/B²) = 0。
  **トレース補題 [PROVEN]**: (a,x,y) 座標で B = xy(x+y), A = x²+xy+y²,
  C = x²y² + a²A + aB と書け、
  CA/B² = 1 + xy/(x+y)² + aA/B + (aA/B)²。
  Tr(u) = Tr(u²) (全称) より Tr(aA/B) + Tr((aA/B)²) = 0 であり、
  v := x/(x+y) と置くと xy/(x+y)² = v²+v で Tr(v²+v) = 0。
  よって **Tr(CA/B²) = Tr(1) = h mod 2**。
  - h 奇数: Tr = 1 → δ は放物線と無共有点 → **external のみ** (INFline も chord も不可)。
  - h 偶数: Tr = 0 → δ は常に弦 → **chord または INFline** (external は不可)。∎
- **par2 → external [h奇] / chords [h偶]**: K1451 §2 [PROVEN]。

## 4. 定理E (1直線あたり δ-count の全称閉形式) [PROVEN]

**補題W**: 任意の c∈GF(q) について
#{(a,b,d) ordered distinct : σ₂'(a,b,d) = c} = (q−1)(q−2)。
証明: a≠b を固定すると d(a+b) = c+ab は d を一意に定める。
d≠a ⟺ c≠a²、d≠b ⟺ c≠b²。平方写像は全単射なので √c はただ一つであり、
√c を両座標に避ける ordered pair (a,b), a≠b は (q−1)(q−2) 個。∎

**補題Y**: σ₂'(a,b,d) = c なる distinct triple は √c を含まない。
証明: a = t = √c とすると σ₂' = t(b+d)+bd = t² = c ⟺ (b+t)(d+t) = 0
⟺ b=t または d=t で distinct に反する。∎

**par3+INF の計数**: δ = (1,0,σ₂') なので有限接線 x+cz=0 の count は
σ₂' = c なる unordered triple の数 = (q−1)(q−2)/6 (**全 c で一様**)。
Z=0 は 0。∎

**par4 の計数**: Z=0 ⟺ σ₁ = 0。ordered distinct (a,b,d) を自由に選ぶ
(q(q−1)(q−2) 通り) と e = a+b+d は自動的に distinct
(e=a ⟺ b+d=0 ⟺ b=d など) なので Z=0 の unordered count =
**q(q−1)(q−2)/24**。有限接線 x+cz=0 (c = σ₃/σ₁, σ₁≠0):
条件 σ₃ = cσ₁ は e について 1 次方程式
abd + eσ₂' = c(s+e) (s = a+b+d) であり、σ₂'≠c なら e は一意。
このとき σ₁ = s+e = (a+b)(a+d)(b+d)/(σ₂'+c) ≠ 0 (自動)。
e∉{a,b,d} ⟺ c∉{a²,b²,d²} (例: e=a ⟺ (b+d)(c+a²)=0)。
よって有効な (a,b,d) は「distinct・√c を含まない (補題Yより σ₂'=c の
triple は自動的に √c を含まない)・σ₂'≠c」で、
(q−1)(q−2)(q−3) − (q−1)(q−2) = (q−1)(q−2)(q−4) 個 (ordered)。
unordered で **(q−1)(q−2)(q−4)/24 (全 c で一様)**。∎
(検算: q(q−1)(q−2)/24 + q·(q−1)(q−2)(q−4)/24 = C(q,4) ✓)

**par3+N の計数**: INFline (h 偶数) — δ = (0,B,C)、A=0 は x/y ∈ {ω,ω²}
(ω は 1 の原始 3 乗根)。INFline のパラメータ n = C/B = xy/(x+y) + a
(C = x²y²+a²A+aB, A=0 より C = x²y²+aB)。
各比 ρ∈{ω,ω²} と y∈GF(q)* に対し a = n + xy/(x+y) が一意に定まり
distinct は自動 (x,y≠0, x≠y)。n は a により全値を取るので
ordered count = 2(q−1) (**全 INFline で一様**)、unordered = **(q−1)/3**。∎

**par3+N の external/chord**: x = a+b, y = a+d, ρ = x/y, z = x+y と置く。
B = mA (m = 直線 (1,m,n) の y 係数) から y = m(ρ²+ρ+1)/(ρ(ρ+1)) が
各 ρ について一意 (ρ∉{0,1} は distinct から、h 偶数ではさらに
ρ ∈ μ₃∖{1} = {ω,ω²} を除外 → 有効 ρ は h 奇数で q−2 個、h 偶数で q−4 個)。
C = nA は a の 2 次方程式
A a² + B a + (x²y²+nA) = 0 ⟺ a² + ma + [m²(ρ²+ρ+1)/(ρ+1)² + n] = 0。
μ := ρ/(ρ+1) と置くと (ρ²+ρ+1)/(ρ+1)² = μ²+μ+1 なので
k/m² = μ²+μ+1+n/m²、Tr(k/m²) = Tr(μ²+μ) + Tr(1) + Tr(n/m²)
= 0 + (h mod 2) + Tr(n/m²)。
- external (Tr(n/m²)=1): h 奇数 → Tr(k/m²)=0 → 各 ρ で a はちょうど 2 解
  → ordered 2(q−2) (**全 external 直線で一様**)、unordered **(q−2)/3**。
  h 偶数 → Tr=1 → 0 解 (external に par3+N は寄与しない ✓ 定理C)。
- chord (Tr(n/m²)=0): h 偶数 → Tr(k/m²)=0 → 2 解/ρ → ordered 2(q−4)、
  unordered **(q−4)/3**。h 奇数 → 0 解 (chord に寄与しない ✓)。∎

**par2**: external [h奇] / chords [h偶] 各 1 (K1451 全単射)。

## 5. 系F (クラス別総計一様性・K1451 §4 の全称昇格) [PROVEN]

δ-count(ℓ) = N3(ℓ) (K1445 定理D・K1451 §5) と定理E から:

| 直線クラス | N3 = δ-count | 根拠 |
|---|---|---|
| external 全 C(q,2) 本 [h奇] | (q+1)/3 = 1 + (q−2)/3 | par2 全単射 + par3+N |
| external [h偶] | 0 | 寄与カテゴリなし |
| tangent family (N を通る全 q+1 本) | q(q−1)(q−2)/24 = (q−1)(q−2)/6 + (q−1)(q−2)(q−4)/24 | par3+INF + par4 |
| Z=0 | q(q−1)(q−2)/24 | par4 のみ |
| chords 全 C(q,2) 本 [h偶] | (q−1)/3 = 1 + (q−4)/3 | par2 + par3+N |
| INFlines 全 q 本 [h偶] | (q−1)/3 | par3+N |

- **K1451 のクラス一様性表が EXHAUSTIVE q≤64 から全称 [PROVEN] に昇格**
  (K1451 §4 の全行)。
- **K1450 観察E (external N3 一定) が全称化**: (q+1)/3 [h奇] は
  par2 の全単射 (各1) と par3+N の (q−2)/3 の和として全称証明された。
- 総和恒等式: (#ext)·(q+1)/3 + (q+1)·q(q−1)(q−2)/24 + (#nonN secant)·(q−1)/3
  = C(q+2,4) [h偶]、h 奇数では external/chord の役割が入れ替わる
  (probe N4・verify V4 が h≤6/h≤5 で数値確認)。

## 6. 検証

- probe_delta_forms.py: S1–S5 (GF(2)[a,b,d,e] 記号恒等式・疎多項式エンジン) +
  N1–N5 (GF(2^h), h=1..6 の全数値検証: 公式同値・補題V・A=0 二分法
  (h偶数 2q(q−1)・h奇数 0)・トレース二分法・1直線計数・クラス総計)。
  **125/125 PASS**、2走 byte 同一 (out/probe_delta_forms.json sha256 800a501a…)。
- verify_delta_forms.py (独立実装):
  - 異なる既約多項式 (h≥3: x³+x²+1, x⁴+x³+1, x⁵+x²+1, x⁶+x⁵+1) +
    log/exp 表による演算 (probe は carry-less 表)・原始元を全サイクル探索で検証
    (試し割りによる既約性検査は probe と別実装)。
  - 対角点を 2×3 線形系のガウス消去で計算 (probe は外積)・δ を別の
    対角点ペア (X,Z') で構成・Y の δ 上にあることを独立確認。
  - 記号恒等式の全点評価: GF(4)⁴ (256点) と GF(8)³/GF(4)³ で
    δ の閉形式比例・補題V の零点座標を検証
    (各変数の次数 < q なので全点消滅 ⟺ 多項式として恒等 — 帰納法による
    標準論法・縮退配置では δ が (0,0,0) になりうるため零点座標は
    distinct に限る開示)。
  - h=2..5 で直接 δ 経由の 1直線計数・tangent family 総計・二分法を再現。
  **15/15 ALL_OK**、2走 byte 同一 (out/verify_delta_forms.json)。
- 両スクリプトとも決定的・乱数不使用・出力は sort_keys JSON。

## 7. 開発バグの開示 (出版前に検出・修正)

1. probe: par4 補題V ループのアンパックミス (5 変数期待で 4 値) → 修正。
2. probe: h=1 (q=2) で triple が存在しない場合の空集合チェックが
   「値が一致しない」と FAIL する問題 → 真空 (vacuous) パスに修正
   (par3+N external・tangent family の 2 check)。
3. verify: 既約性試し割りの次数範囲バグ (range(1<<(k-1),1<<k) が
   次数 k−1 の多項式を列挙し d=1 がすべてを割る) → 修正。
4. verify: 原始元のサイクル長条件の off-by-one (n−1 vs n−2) → 修正。
5. verify: V1 全空間評価で縮退配置 (a=b 等) の δ=(0,0,0) が
   補題V 零点座標チェックを汚染 → distinct に制限
   (閉形式比例 identity は全空間のまま維持)。
6. verify: 開発中のプレースホルダ行 (cr/prod) による TypeError → 削除。

## 8. K1451 からの昇格まとめ

| K1451 の主張 | 旧 status | 新 status |
|---|---|---|
| 補題V (全カテゴリ) | EXHAUSTIVE q≤64 (par2 は PROVEN) | **PROVEN・全称** |
| par3+INF 像 (有限接線) と (q−1)(q−2)/6 | EXHAUSTIVE | **PROVEN・全称** |
| par4 像 (tangent family・Z=0) と 2 つの閉形式 | EXHAUSTIVE | **PROVEN・全称** |
| par3+N 像 (external/chords∪INFlines の二分法) と 3 つの閉形式 | EXHAUSTIVE | **PROVEN・全称** |
| クラス別総計一様性 (N3 の全行) | EXHAUSTIVE | **PROVEN・全称** (系F) |
| K1450 観察E (external N3 一定) | EXHAUSTIVE q≤64 | **PROVEN・全称** (K1452 系F 経由) |

新規の未解決 (次の K 候補):
- LS / monomial hyperoval への拡張 (正則 hyperoval 正規形のどの性質が
  nucleus の存在のみに依存するかの分離)。
- ≥5 点部分集合への拡張 (対角線は 4 点固有だが secant/held 構造は一般化可能)。
- external N3=(q+1)/3 の軌道論的導出 (Stab(H)≅PGL(2,q) の作用と
  本項の組合せ計数の関係の整理)。
- N5/N6 側 (K1449/K1450 の external 集計) の δ-閉形式経由の再導出。

## 標準 11×11 に関する規約

標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・S2・
全 closure class は全時点 UNKNOWN・verdict 不消費。本成果は有限幾何の
bookkeeping のみで探索状況には影響しない。
