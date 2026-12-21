# badscan-dd 0405z PROOF — BAD_c/BAD_s の DD certified 拡張スキャンと Diophantine 構造

対象: K2758 次課題2（j > 2×10⁶ 分布スキャン）・次課題3残件（j > 2×10⁶ の s 側
グレージング監視）。倍精度限界（~2×10⁶）を超える j ≤ 2×10⁷ を
double-double（DD・~106 bit）certified で全走査し、全イベントを 60 桁区間演算で
厳密検証。**最初の BAD_s 反例 j = 2781506 を発見**（s 側修正式が初めて非自明に）。

## §0 記法（K2753/K2756/K2758 と共通）

- u = π/(4k−3)・w = π/(2k−2)
- T_lo(j,k) = cos(2u−π/4) + 2 sin((j+2)u+π/4) sin((2j+1)u/2)
- T_hi(j,k) = cos(w−π/4) + 2 sin((j+2)w/2+π/4) sin(jw/2)
- K_hi = min{k ≥ 2j+5: T_hi < 1}・K_lo′ = max{k: T_lo > 1}
  （T_lo・T_hi は k について厳密減少 [K2756 §1 PROVED] → 二分探索正当）
- BAD_c(j) := [K_lo′ 偶 ∧ T_lo(j,K_lo′+1) > cos(7u/4) ∧ T_hi(j,K_lo′+1) < cos(w)]
  （u,w は k = K_lo′+1）→ c_max = ⌈K_lo′/2⌉
- BAD_s(j) := [K_lo′ 奇 ∧ T_lo(j,K_lo′+1) > cos(3u/4) ∧ T_hi(j,K_lo′+1) < cos(w/2)]
  → s_max = ⌊K_lo′/2⌋+1−j
- window-cover（K2756 (1)(a)・k = K_lo′）: 偶: T_hi(K_lo′) < cos(3w/2)・奇: T_hi(K_lo′) < cos(w)
- birth-cover（K2757・k = K_hi・偶 K_hi のみ）: T_hi(K_hi) < cos(w/2)
- 発火側符号規約: h_lo margin = T_lo − cos(位相)（>0 で発火）・
  h_hi margin = cos(位相) − T_hi（>0 で発火）。

## §1 DD 演算と certified 誤差境界

- DD = (hi, lo) ペア（Knuth TwoSum + Dekker TwoProd・正確な誤差項捕捉）。
  有効仮数 ~106 bit（相対 ~1e-32）。
- π = 4(atan(1/2)+atan(1/3))（atan 交代級数・打ち切り < 1e-40）→ π 相対誤差 ≤ 1e-39。
- sin/cos: Taylor 18 次（COSC[n] = (−1)ⁿ/(2n)!・SINC[n] = (−1)ⁿ/(2n+1)!・
  Horner）。|x| ≤ 1.2 → |剰余| ≤ 1.2³⁸/38! ≈ 2.6e-43。
- 引数は π-DD と小整数の正確 DD 積 → 引数相対誤差 ≤ 1e-39。
- 1 margin あたりの DD 演算 ~200 個。各演算の切り捨て ≤ 2⁻¹⁰⁴×結果スケール、
  線形蓄積で ≤ 200·2⁻¹⁰⁴ ≈ 1.3e-29。dd_mul の A[1]·B[1] 落ち（~2⁻¹⁰⁴ 相対）も
  同程度。合計 certified 誤差 ≤ **1e-27**（保守評価・Taylor 剰余はさらに3桁小）。
- **判定規則**: |margin| > TH_UNDEC = 1e-26 → 決定的（誤差に対し ≥ 10 倍安全）。
  |margin| ≤ 1e-26 → UNDECIDED 記録 → 60 桁区間演算で厳密検証。
- K_lo′/K_hi 同定: 倍精度二分探索（単調性 PROVED）+ GUARD = 1e-12
  （|T−1| < 1e-12 なら DD ±2 再チェック。DD で |T−1| ≤ 1e-26 なら
  CROSS-UNDECIDED 記録）。実測 CROSS-UNDECIDED = 0・UNDECIDED = 0
  （全 j の全イベントが DD で決着）。
- 決定性: 時間・乱数不使用。2 回実行で結果 12 行が byte 一致
  （md5 fadcd5ad4b63322a403cd0601aaf0e71・wallS 計時行のみ相違）。

## §2 スキャン結果（j ≤ 2×10⁷・DD certified・outputs/badscan-dd-20m-run{1,2}.txt）

```
K_lo' even/odd: 9999997/10000003  gap K_lo'-K_hi: {0: 6052532, 1: 13947468}
BAD_c fires: 3 [375, 5013, 52404]        <- 新規なし（対数則のまま）
BAD_s fires: 1 [2781506]                 <- ★初の s 側反例
UNDECIDED: 0
h_lo margins: cLo min -2.91674892e-8 (j=375)   closest-nonfire +6.22636926e-16 (j=17216060)
              sLo min -8.51196841e-16 (j=2781506)  closest-nonfire +2.55066838e-16 (j=12404542)
h_hi fire margins (positive=fire): cHi min 6.31581749e-9  sHi min 6.31496955e-9  <- 全 j 発火
window-cover at k=K_lo': min margin 2.59472662e-9 (j=19997561)  fails 0
birth-cover at k=K_hi (even): min margin 1.24615060e-16 (j=19181152)  fails 0
eta/s1 max 0.9999999882 (j=2781506)      <- 全域新 max（発火そのもの）
log-law: total fires 4 / ln(2e7) = 0.2379
```

- **BAD_c は j ≤ 2×10⁷ で新規発火なし**（ちょうど 3件のまま）。
- **gap ∈ {0,1} を 2×10⁷ まで拡張**（K2756 の gap 法則・分布 {0: 30.3%, 1: 69.7%}）。
- h_hi 側は全 2×10⁷ j で発火（K2758 の 2×10⁶ 結果を拡張・min margin 6.3e-8 → 6.3e-9）。
- window-cover (1)(a) は全域成立（min margin 2.59e-9・60桁検証済み）。
- birth-cover は全域成立するが min margin が 2e5 で 2.7e-12 → 2e7 で
  **1.25e-16**（j=19181152・60桁検証済み・4桁タイト化）。傾向監視継続推奨。

## §3 新反例 j = 2781506 [PROVED級・60桁区間演算]

verify-dd.py（decimal 62 桁・Machin π・Taylor 剰余・全区間誤差 ≤ 1e-50・
verify375.py 方式・K_lo′/K_hi は倍精度 seed + 境界対厳密検証で単調性から確定）:

```
K_hi = 12193533 = K_lo'  gap 0  parity(K_lo') = odd
eta = 2.6746573561e-8  s1 = 2.6746573876e-8  eta/s1 = 0.9999999882
BAD_s h_lo: T_lo - cos(3u/4) = +8.5119684085e-16   rigorous fire: True
BAD_s h_hi: cos(w/2) - T_hi   = +4.5398911561e-8   rigorous fire: True
BAD_s FIRES: True
witness k = 12193534 = K_lo'+1, r = 6096767 = k/2, s = 3315261, sForm = 3315260, exceed = 1
validity: r >= floor(K_lo'/2)+1: True (等号); r <= min(floor(k/2), k-j-3): True (等号)
window-cover (odd): cos(w) - T_hi(K_lo') = +1.8652334939e-8  holds: True
birth-cover: n/a (odd K_hi -> unconditional member, K2757)
```

帰結（K2758 EXCEED-EVENT 還元 [PROVED] を適用）:
**s_max(j) = ⌊K_lo′/2⌋−j は j = 2781506 で反例**。
witness (k, r) = (12193534, 6096767) は h_lo ≤ 0 ∧ h_hi > 0 の条件付き
メンバー（両 margin 60桁厳密）で s = r−j = 3315261 = sForm+1。
したがって s_max(2781506) ≥ 3315261 = ⌊K_lo′/2⌋+1−j。
修正式 s_max = ⌊K_lo′/2⌋−j+BAD_s(j)（K2758）の BAD_s 項が初めて非自明に。
注意: s_max(2781506) の**厳密値**（= 3315261 かどうか）には k > K_lo′+1 側の
tail 中間帯（3.4j < m < k_death ≈ π(2j+3)²/4）の非超過が必要で、本 j では
未検証（K2758 の j=52404 と同じ状況・tailblock 方式の適用が次課題）。
反例としての主張（s_max ≥ sForm+1 > 形式値）は witness のみで完結する。

## §4 Diophantine 構造 [COMPUTED + 一次漸近説明]

K2756 追補2 の閉形式定数（60桁・analysis.py mode0）:

```
t*   = (pi/4 + asin(1-sqrt2))/2 = 0.17915978850248609...
alpha* = pi/(4t*)               = 4.38378594863405866...
c0   = alpha*+3/4+alpha* sin(pi/4+t*) cos t*/(2 sin(pi/4+2t*)) = 7.08115900013084562...
chi0 = alpha*+1 (EXACT)          = 5.38378594863405866...
c0 - chi0 = 1.69737305149678695...  (実gap・K2756 追補2 と一致)
```

**二次補正定数 γ（新・経験則）**: 実交点 x*(j)（T_lo(x*)=1・frac(x*) = η/s₁）
に対し x*(j) = α*j + c₀ − γ/j + o(1/j) が 9 点（j = 375 … 1.7×10⁷・4桁の
スケール）で

```
gamma = -j*(x*(j) - x_lo(j)): 0.936090 (375) / 0.939627 (5013) / 0.939871 (52404)
  / 0.939871 (2781506) / 0.939850 (1156027) / 0.939997 (17216060)
  / 0.939024 (12404542) / 0.939569 (4406985) / 0.939365 (9218503)
  -> gamma -> 0.9399 (収束・j=375 の 0.936 は O(1/j^2) 末項)
```

（gap=1 の j=19181152 は frac が 0.697 の中央帯で 0.886 — 近整数帯と別分枝。）

**発火バンド理論（一次 + γ）**: ε(j) := frac(x_lo(j)) = frac(α*j+c₀) とすると
発火 ⟺ ε·j ∈ (γ−w, γ)（パリティは K_lo′ 偶=c / 奇=s）。ここで
w_c·j = (1−cos(7u/4))/s₁·j ≈ 0.658（c 側）・w_s = (9/49)w_c ≈ 0.121（s 側）。
すなわち c 発火帯 ε·j ∈ (0.282, 0.940)・s 発火帯 ε·j ∈ (0.819, 0.940)。

検証（analysis.py mode1・倍精度候補生成 ε < 2/j → 35 候補 → 倍精度 BAD 再判定）:

- 候補 35 件（一様性期待 2·ln(2×10⁷) ≈ 34 と一致）。
- **j ≥ 375 でバンド理論は完全**: 発火 4/4（375: 0.334・5013: 0.599・
  52404: 0.588・2781506: 0.9067 — 全て帯内・パリティ一致）は全て候補から
  再現され、帯内の非発火 j は 0。失敗は j ≤ 13 のみ（γ/j 補正が帯幅並み・
  渐近の適用範囲外）。
- 候補ルートは DD スキャンと独立なコード・独立な数学（inhomogeneous
  近似）で発火リスト {375, 5013, 52404, 2781506} を完全再現 → 交叉検証。
- near-miss も再現: 1156027 (s, ε·j = 0.677 < 0.819 帯外)・
  12404542 (0.370)・4406985 (0.296)。
- **対数則の精密化**: 発火率 = (w_c+w_s)/2·(1/j)（パリティ因子 1/2・
  K_lo′ 偶奇は 9999997/10000003 で正確に半々）。積分 [375, 2×10⁷]:
  0.3895·ln(2×10⁷/375) = 4.24 予測 vs 観測 4（Poisson 一致）。
  経験定数の正体は (w_c+w_s)/2 ≈ 0.39（帯理論が成り立つ範囲）で、
  小 j で見かけ上 0.21〜0.24 に沈む。
- 発火 j の連分数構造: α* の CF = [4; 2, 1, 1, 1, 1, 6, 1, 1, 12, 1, 25, 24, ...]
  （分母 1, 2, 3, 5, 8, 13, 86, 99, 185, 2319, 2504, 64919, 1560560, 1625479, ...）。
  発火は同次近似の収束分母そのものではなく inhomogeneous 近似
  ||α*j+c₀|| < O(1/j) のイベントで、候補集合に単純な倍数構造は見えない
  （three-gap 統計の問題として残る）。

## §5 エピステミック状態

- DD スキャン判定（発火・非発火・cover・birth-cover・gap・η/s₁）j ≤ 2×10⁷:
  **PROVED級**（certified 誤差 1e-27 vs 判定閾値 1e-26・全イベント決着・
  曖昧 0・決定性 2 回 byte 一致）。sgraze.py（40桁・j ≤ 2×10⁶）と同格の
  方式で 10 倍域へ拡張。
- 新反例 j = 2781506: **PROVED級**（60 桁区間演算・有限検証で十分）。
  s_max(2781506) ≥ 3315261 = sForm+1・witness 妥当性込み。
  s_max(2781506) の厳密値は tail 中間帯未検証（次課題1）。
- window-cover・birth-cover の全域成立（j ≤ 2×10⁷）: PROVED級（上記）。
  birth-cover min margin の単調減少傾向は COMPUTED 観察（2.7e-12@2e5 →
  1.25e-16@2e7・外挿で 1e8 近くで DD 閾値に近づく可能性 → 監視継続）。
- γ 定数・発火バンド・対数則定数 0.39: **COMPUTED + 一次漸近説明**
  （9 点で収束・4/4 予測・0 偽陽性だが全称命題ではない。γ の閉形式は
  二次展開 H(c₀)/G′(c₀)·t* から導出可能見込み・次課題2）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。Lean 形式化未実施。

## §6 次課題

1. j = 2781506 の tail 中間帯格子検証（tailblock.js 方式・g(k) = k−holeR(k) /
   holeL(k) の単調減少）→ s_max(2781506) の厳密値確定。
2. γ = 0.9399 の閉形式導出（T_lo の二次展開 T_lo = F(t)+(t/j)G(c)+(t²/j²)H(c)
   から γ = t*·H(c₀)/G′(c₀)・K2756 追補2 方式の一段先）。
3. スキャンの 10⁸ まで継続（予測 +0.39·ln5 ≈ +0.63 件・sgraze chunk 方式）。
   birth-cover min margin のタイト化監視を併走。
4. 発火バンド理論の厳密命題化（γ 補正の剛性不等式化・K2758 次課題5 と同じ
   「一次漸近を剛性不等式に置換」路線）。
5. 候補生成の three-gap 構造（発火 j の CF 論的特徴付け・inhomogeneous
   Lagrange spectrum との接続）。
