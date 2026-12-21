# PROOF — h_hi 側 O(1/j) 補定数の閉形式と T_hi 二次交差定数 γ_hi（K2778）

## §0 設定と記法

K2756/K2759/K2761/K2762/K2763 と同一の設定。

- t* = τ = 0.17915978850248609…・α* = π/(4τ)（τα* = π/4 厳密）・
  S = sin(π/4+2τ) = √(2√2−2)・A = π/4+τ・B = τ・
  c₀ = 7.08115900013084562…・chi0 = α*+1（厳密）・
  γ = H(c₀)/G′(c₀) = 0.93990088737540188…（K2761）・
  C_step = −G′(c₀) = 2τS/α* = 0.07439578859306267685…（K2763）。
- T_lo(j,k) = cos(2u−π/4)+2sin((j+2)u+π/4)sin((2j+1)u/2)・u = π/(4k−3)。
- **T_hi(j,k) = cos(w−π/4)+2sin((j+2)w/2+π/4)sin(jw/2)・w = π/(2k−2)**。
- 実交点 x*(j): T_lo(j,x*) = 1・x* = α*j+c₀−γ/j+d₂/j²+O(j⁻³)（K2761/K2762）。
  K_lo′ = ⌊x*⌋・frac := x*−K_lo′・k := K_lo′+1。
- h_hi margin（K2758 の BAD 定義の第 2 条件）:
  K_lo′ 偶（BAD_c）: m_hi = cos(w)−T_hi(j,k)・w = π/(2k−2)。
  K_lo′ 奇（BAD_s）: m_hi = cos(w/2)−T_hi(j,k)。
- bandwin-0630z の観測量: pred_hi = C_step·(1−frac+c₀−chi0)/j・
  rel_hi = (m_hi/pred_hi−1)·j → −1.762 偶 / −1.381 奇（frac 依存:
  −1.461 at frac≈0.697・−1.641 at frac→0・−1.390 at frac=0.958）。

## §1 T_hi の二次漸近展開

k = α*j+c（c 固定・j → ∞）とおくと 2k−2 = 2α*j+2(c−1) より

    w = π/(2k−2) = (2τ/j)·(1 + b_w/j + b_w²/j² + O(j⁻³)),  b_w := (1−c)/α*

（π/(2α*) = 2τ）。T_lo（K2761・u = (τ/j)(1+b/j+…)・b = (3−4c)/(4α*)）と
同じ構造で、変数が b → b_w、振幅が u → w（2 倍角）に変わるだけ。
cos(w−π/4) = (√2/2)(cos w+sin w) と sin の Taylor 2 次までを機械展開すると

    T_hi(j, α*j+c) = 1 + G_hi(c)/j + H_hi(c)/j² + O(j⁻³)   （c コンパクト上一様）

    G_hi(c) = √2·τ + 2τ·(sinA·cosB·b_w + cosA·sinB·(2+b_w))     （一次）
    H_hi(c) = (√2/2)(r₂ − r₁²/2) + 2(sinA·Y2 + X1·Y1 + X2·sinB) （二次）
      p1 = τ(2+b_w), q1 = τ·b_w, p2 = τ(b_w²+2b_w), q2 = τ·b_w²
      r1 = 2τ, r2 = 2τ·b_w
      X1 = cosA·p1, Y1 = cosB·q1, X2 = cosA·p2 − sinA·p1²/2,
      Y2 = cosB·q2 − sinB·q1²/2

G_hi の c 係数は −2τ(sinA cosB+cosA sinB)/α* = −2τS/α* = G′（T_lo と同一。
K2756 追補2「G−G_hi は c 非依存」の再導出）。c = chi0 では b_w = −1 で

    G_hi(chi0) = √2τ + 2τ(−sinA cosB + cosA sinB) = √2τ − 2τ·sin(A−B)
               = √2τ − √2τ = 0

（A−B = π/4）。**chi0 = α*+1 が G_hi の根として再導出**された
（K2756 追補2 の恒等式の別経路導出）。

## §2 三つの精確恒等式

**恒等式 1: H_hi(chi0) = −2√2·τ²。**
b_w = −1 では p1 = τ, q1 = −τ, p2 = −τ, q2 = τ, r₂ = −2τ で

    H_hi(chi0) = −√2τ(1+τ) + 2[τ·sinA·cosB − τ²·sinA·sinB − τ²·cosA·cosB
                 − τ·cosA·sinB − (τ²/2)·sinA·sinB − (τ²/2)·sinA·sinB]

τ² の sinA·sinB 項は同数の正負で相殺し

    H_hi(chi0) = −√2τ(1+τ) + 2[τ·sin(A−B) − τ²·cos(A−B)]
               = −√2τ − √2τ² + √2τ − √2τ² = −2√2·τ²

（sin(A−B) = cos(A−B) = √2/2）。よって **T_hi 側の二次交差定数は**

    γ_hi := −H_hi(chi0)/C_step = 2√2·τ²/C_step = π/(2√2·S) = π/(4·√(√2−1))
          = 1.22033122553794584751261489259089047433620911704239846019121…

（C_step = 2τS/α* = 8τ²S/π を使用。3 つの表示は 60 桁で一致・mode 1）。

**恒等式 2: H_hi_b(−1) = −2τS（⟹ H_hi′(chi0) = C_step が精確）。**
dH_hi/db_w を b_w = −1 で評価すると (X1·Y1)′ 項は 2b_w+2 = 0 で消え、

    H_hi_b(−1) = √2τ + 2·sinA·(−2τ·cosB + τ²·sinB) + 2·(−sinA·τ²)·sinB
               = τ(√2 − 4·sinA·cosB) = τ(√2 − (2S+√2)) = −2τS

（4 sinA cosB = 2sin(A+B)+2sin(A−B) = 2S+√2）。c 微分に換算すると
H_hi′(chi0) = H_hi_b(−1)·(−1/α*) = 2τS/α* = C_step。**T_hi の二次係数の
chi0 での傾きは一次係数の傾き C_step と精確に一致する**。

**恒等式 3: H_hi_bb = 4τ(S+τ(√2−1))（b_w 非依存）。**
H_hi は b_w の二次多項式なので H_hi_bb は定数:

    H_hi_bb = 2[sinA(2τcosB−τ²sinB) + 2τ²cosAcosB + (2τcosA−τ²sinA)sinB]
            = 4τ·sin(A+B) + 4τ²·cos(A+B) = 4τS + 4τ²(√2−1)

（cos(π/4+2τ) = √2−1 は F = 1 条件 √2/2+2sinA sinB = 1 の言い換え・mode 1）。

## §3 交点の二次化と出生点の精密化

T_hi の実交点 x_hi（T_hi(j,x_hi) = 1）は §1 の展開と §2 の恒等式 1 で

    x_hi(j) = α*j + chi0 − γ_hi/j + O(j⁻²)

（K2756 追補2 の x_hi = α*j+chi0+O(1/j) の次項確定）。K_hi(j) =
min{k ≥ 2j+5: T_hi(j,k) < 1} = ⌊x_hi⌋+1（K2756）なので、**出生点の
漸近式が二次まで閉形式で確定**した（K2757 の出生 cover 議論への
直接的な素材）。Newton 検証（mode 3・j = 1e4..1e8）:

    γ_hi_j := −j(x_hi − α*j − chi0) → γ_hi,  (γ_hi_j−γ_hi)·j → −1.220331…

(γ_hi_j−γ_hi)·j の収束先が −γ_hi に 7 桁一致 ⟹ **d2_hi = +γ_hi 候補**
[COMPUTED・次課題。三次展開 K_hi(c) の交点方程式 j⁻³ 係数比較で証明可能]。

## §4 margin の組立（主結果）

k = K_lo′+1 は交点 x_hi から D := c₀−chi0+1−frac ∈ (1.697, 2.697) だけ
右にあり（k−x_hi = D+(γ_hi−γ)/j+O(j⁻²)）、T_hi は交点で減少なので

    1−T_hi(j,k) = ∫_{x_hi}^{k}(−T_hi′(x))dx
    −T_hi′(x)|_{x=αj+c} = C_step/j − H_hi′(c)/j² + O(j⁻³)

を区間 c ∈ [c_hi, c_k]（長さ D+O(1/j)）で積分して

    1−T_hi(j,k) = (C_step/j)·D + [C_step(γ_hi−γ) − (H_hi(chi0+D)−H_hi(chi0))]/j²
                + O(j⁻³)

H_hi は二次多項式で、恒等式 2・3（H_hi′(chi0) = C_step・H_hi_bb 定数）から

    H_hi(chi0+D)−H_hi(chi0) = C_step·D + H_hi_bb·D²/(2α*²)

が精確。cos 側は w·j → 2τ より

    (1−cos φ)·j = Φ/j + O(j⁻²),  Φ = 2τ²（偶・φ = w）・τ²/2（奇・φ = w/2）

よって **h_hi margin の二次形式**:

    m_hi·j = C_step·D + R/j + O(j⁻²)
    R = C_step(γ_hi−γ−D) − H_hi_bb·D²/(2α*²) − Φ

bandwin-0630z の相対補正 rel_hi = (m_hi/pred_hi−1)·j では
（pred_hi = C_step·D/j）

    **rel_hi·j → Λ_hi(frac, parity) = (γ_hi−γ)/D − 1 − κ·D − Φ/(C_step·D)**
    D = c₀−chi0+1−frac,  κ := H_hi_bb/(2α*²·C_step) = (S+τ(√2−1))/(α*·S)
      = 0.24671227469601909530946359195996690909113922185031470655863…

- 定数項 −1 は恒等式 2 による**精確値**。
- **パリティギャップは精確**: Λ_even−Λ_odd = −(2τ²−τ²/2)/(C_step·D)
  = −(3τ²/2)/(C_step·D)。frac→1 では −0.38128233689287119…
  = 観測（−1.762）−（−1.381）= −0.381 に一致。
- 極限値: Λ_even(frac→1) = −1.761925・Λ_odd(frac→1) = −1.380643・
  Λ_odd(0.697373) = −1.461072・Λ_odd(frac→0) = −1.641487。
  bandwin-0630z の観測 −1.762/−1.381/−1.461/−1.641 はすべてこの閉形式の
  j 有限値だった。
- **corrigendum**: K2763/K2764 が記録した「−1.754 偶」は j = 375
  （frac = 0.998392）の j 有限値（O(1/j) 係数 ~ +3.2/j・frac 0.9984 の
  効果込み）で、偶の真の極限は −1.7619。bandwin の 18 イベント中
  j ≥ 5013 の偶イベントはすべて −1.761/−1.762 を示しており矛盾しない。

## §5 検証（60 桁 Decimal・決定的・mode 構造は hhi.py）

1. **mode 1（精確恒等式 11 件 ALL OK）**: γ_hi の 3 表示
   （−H_hi(chi0)/C_step・2√2τ²/C_step・π/(2√2S)・π/(4√(√2−1))）の一致、
   G_hi(chi0) = 0、F = 1、cos(π/4+2τ) = √2−1、H_hi_b(−1) = −2τS、
   H_hi_bb の 2 形式、κ の 2 形式、parity gap の 2 形式。すべて
   |diff| ≤ 1e-66。
2. **mode 2（G_hi/H_hi の 2 経路）**: T_hi の数値展開（j = 1e4/1e5/1e6・
   Richardson）vs 多項式。c = chi0+{−2,−1,0,+1,+2} の 5 点で
   G_hi は ≤ 2.5e-18・H_hi は ≤ 2.7e-12 で一致（それぞれ使用 j での
   Richardson 打ち切り誤差 O(L/j²) ~ 1e-18・O(M/j) ~ 1e-12 の限界値。
   多項式形の導出誤差があればこれより桁違いに大きく出る）。
3. **mode 3（Newton x_hi）**: j = 1e4..1e8 の 5 点で γ_hi_j が γ_hi に
   1/j 収束（(γ_hi_j−γ_hi)·j → −1.220331・d2_hi 候補の観測）。
4. **mode 4（18 census events・bandwin-0630z と同一リスト）**:
   60 桁で m_hi・rel_hi·j を再計算し Λ_hi(frac, parity) と比較。
   rel_hi·j − Λ_hi = O(1/j)（dev·j ∈ [+2.14, +3.20]・18/18）、
   絶対形式 (m_hi·j−C_step·D)·j vs R の |dR| ≤ 0.0011（18/18・O(1/j)）、
   bandwin 印刷値（−1.754/−1.761/−1.381/−1.461/−1.641/−1.390）の
   全再現。小 j（375/554/982/995）の偏差は O(1/j) 係数（~+2.1..+3.2）
   で定量的に説明される。
5. **mode 5（random-j 12 点）**: j = 123457..99999989・両パリティ・
   frac ∈ [0.0097, 0.8705] の任意 frac で rel_hi·j vs Λ_hi が
   dev·j ∈ [+2.32, +3.54]・|dR| ≤ 0.0001 で一致（12/12）。
   census は frac が特殊帯（≈1・≈0.697・≈0）に偏っているため、
   任意 frac でのこの一致が独立の強い検証。
6. **決定性**: 2 回実行 byte 一致（md5 7a0644804704dfb418d7453935994a18）。

## §6 エピステミック状態

- T_hi 二次展開・γ_hi・Λ_hi・R・κ・Φ・parity gap・定数項 −1:
  **PROVED級導出**（明示的剰余付き Taylor・手証明可能な初等評価・
  c コンパクト上一様・j ≥ j₀ 全称）+ 60 桁 COMPUTED 検証
  （2 経路・Newton・18+12 点・決定性）。O(j⁻³) の剰余定数は非明示。
- d2_hi = +γ_hi 候補・R₂（j⁻³ 係数）の D 線形構造: COMPUTED（次課題）。
- corrigendum（−1.754 → 真の偶極限 −1.7619）: COMPUTED。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）・Lean 形式化未実施。

## §7 次課題

1. **R₂（m_hi·j の j⁻³ 係数）の閉形式**: T_hi の三次展開 K_hi(c)
   （K2762 delta3 方式の T_hi 版）。観測（mode 4/5 の R2est）:
   R₂ は D にほぼ線形（偶 ~0.31·D−0.13・奇 ~0.30·D−0.24・
   parity gap at frac→1 ≈ +0.134）[COMPUTED・粗いフィット]。
2. **d2_hi = +γ_hi の証明**（三次展開の交点方程式 j⁻³ 係数比較）。
   成立すれば x_hi = α*j+chi0−γ_hi/j+γ_hi/j²+… という自己相似形。
3. **剛性不等式への組込み**（K2763 次課題1）: 二次形式
   m_hi·j ≥ C_step·D − |R(D)|/j で h_hi 側の明示的 2 項評価が作れる
   （worst: D = 2.697・偶で R = −0.3775 ⟹ j ≥ 3 で正。O(j⁻³) の
   制御が残件）。
4. h_lo 側の Λ(frac)（K2763）と Λ_hi(frac, parity) の対構造の一般化
   （双方の frac 依存の正体は H′・H_hi′ の c 依存で同型）。
