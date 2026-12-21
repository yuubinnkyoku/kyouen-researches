# diag-d4d-odd-sym-1930z-20261215 (K2423): D4d族奇数mの全称構造 — (b,t)座標によるrel/rho²/頂点/on-setの全称機械証明

## スコープ

D4d_m = D4 + Z·(1/m)δ（δ=(1,1,1,1), m奇数 ≥ 3）のVoronoi構造を、
K2415（D4D-ORTH・奇数mはm∈{3..13}の有限censusで閉形式は予想）の次課題
(a)(b)を決着する形で**全奇数mに対して**機械証明する。並走の
K2466（D4D-ALLM・diag-d4d-allm-1945z）がTheorem O として rel 26 と rho² を
全称決定済み（(a)決着・(b)のrho²部分決着・**t3/t4/t5第二ノルム頂点の
全称分類は明示的に残置**）なので、本kitの位置づけは:

1. **残置課題の決着**: K2466(b) t3/t4/t5第二ノルム頂点の全称分類
   （本kit S2: 5型56頂点の全称頂点性・tight数・rank-4・norm²恒等式）。
2. **新規全称定理**: 頂点on-set {5:40, 8:16} の全称決定（S5。
   K2466は「f/ach/cells for odd m are census-range pins, not universal
   claims」と明示・その次課題(a)への寄与）。
3. **独立再証明・相互検証**: rel=26・rho²=3/4+1/(4m²) を(b,t)座標という
   独立経路で再証明（K2466は2Λコセットconfig解析+max恒等式、本kitは
   パターン列挙+区間実行可能性+双変数多項式恒等式）。
4. **census拡張**: m∈{21,23,25}は新規（K2466/D4D-ALLMは固定幅算術の
   xm guard でm≥21をSKIPPED・本kitのBigInt Fracはm非依存に正確）。
   m∈{15,17,19}はD4D-ALLM出版値と一致（相互検証）。

## 手法: (b,t)座標（本kitの中心的道具）

b₁,b₂,b₃（K2415と同一の正規直交系）に u=δ/2 を加えた4次元正規直交基底で
x ↦ (β, τ)（β_i = x·b_i, τ = x·u）。**格子の特徴づけがm非依存**:

  x ∈ D4d_m ⟺ β ∈ Z³, τ = j/m, j ≡ β₁+β₂+β₃ (mod 2)

（K2413のZ4d奇数mと違いχクラス不要・単一メンバーシップパターン。
K2466のHadamard T座標では指数2部分格子のcoset不変量 χ が必要になるのと
対照的）。u = 1/m² と置くと全relevance制約が**uの線形**になり、
Sturm型の解析（K2413で必要だった）が不要になる。

## 全称機械証明（S0〜S6・m非依存のパターン引数）

- **S1（26パターンの全称relevance）**: rel 26の(b,t)パターン
  T: (0,0,0; ±2)×2, E: (s; 0)（s∈{−1,0,1}³・ちょうど1個ゼロ）×12,
  S: (±e_i; ±1)×12。競合 w=(b_w, j'/m) に対し
  q(w) = |w|² − w·r = K + u·j'(j'−c)、K = |b_w|² − b_w·rb ∈ Z。
  K≥0補題（27×26全ペア）・|j'|≥5ならj'(j'−c)≥15・臨界ケースは
  (c=2,j'=1),(c=−2,j'=−1)のみでK≥1 > u。u ∈ (0,1/9] 全てで q>0。
- **S3（逆包含）**: v relevant ⟹ v/2 ∈ V ⊆ V₂₆（S1による）。
  V₂₆のcollapsed形は |j|≤2・|b_i|≤1 を強制（|b_i| + u|j| ≤ 1+u < 2）。
  grid上で全競合に対する q_v(w) = A + B·u > 0 のu∈(0,1/9]区間実行可能性を
  剛体検査すると、feasible集合はちょうど26パターン。
  ⟹ **rel(D4d_m) = 26 for ALL odd m ≥ 3**（K2466 Theorem O の独立再証明）。
  rel=26とVoronoi理論の標準事実（V = relevant半空間の交わり）により
  V = V₂₆ でもある。
- **S2（56頂点5型の全称頂点性・K2466(b)決着）**: 頂点を
  β = β₀ + β₁u, τ = κh（κ∈{0,±1,±½}）の5型閉形式（t1..t5 = 8+8+8+8+24）
  で表現。26制約（=Vの全制約）はu線形なので端点チェックで全u∈(0,1/9]で
  成立、tight数 {t1,t2:6, t3,t4,t5:4}、各頂点にrank-4のtight組
  （det[rb|c]≠0）、norm²恒等式（iso: 3/4+u/4, secondary: 3/4−u/2+3u²/4）。
  ⟹ t1..t5の56点は全奇数mでVの頂点（40第二ノルム頂点の分類を含む）。
- **S4（上界）**: V₂₆=V上で |x|² ≤ 3/4 + u/4。
  レジーム x=|τ|/h ≤ ½: Σβ² ≤ 3/4（g(p)=3p²−4p+2 は[½,5/9]で単調減少）。
  レジーム x ≥ ½: Σβ² ≤ 3B²（B=(1+u)/2−xu）と
  **F(x) = u(x−½)((3u+1)x−(5+3u)/2) の双変数多項式恒等式**（機械展開で
  検証）・第二因子 ≤ 3(u−1)/2 ≤ 0。x=½代入はuに関する恒等的零多項式として
  機械検証。等号はちょうど16 iso点（|β_i|=½, τ=±h/2）。
  ⟹ **rho² = 3/4 + 1/(4m²) for ALL odd m ≥ 3**（K2466の独立再証明）。
- **S5（頂点on-setの全称決定・新全称定理）**: tie方程式
  A' + uB'' = 0（A' = |b_w|² − 2β₀·b_w ∈ Z≥0,
  B'' = j'² − 2β₁·b_w − 2κj' ∈ Z）。A'≥2は不可（(j'−κ)² ≤ κ²+... < 9
  で|j'|≤4）、A'=0∧B''=0は恒等的tight、B''≠0ならu₀=−A'/B''は
  1/m²（奇数m²の逆数）になり得ない（例外なし・Pell障害なし）。
  iso頂点の8点目は非relevantな同伴点 w* = (σ(1,1,1), σ'h)型。
  ⟹ **頂点on-set sizes {5:40, 8:16} for ALL odd m ≥ 3**。
- **S6**: V₂₆の26個別半空間とcollapsed 3制約形
  {|τ|≤h} ∩ {|β_i|+|τ|h ≤ (1+u)/2} ∩ {|β_i|+|β_j| ≤ 1}
  の同値性（テスト点: 頂点・rel/2・facet中心・辺中点・外部点）。

## per-m census（有限・完全window・exact BigInt）

- m ∈ {3,5,7,9,11,13}: K2415出版ログのpinと全項目一致
  （rel_keys・rho2・secondary・f-vector・onset・cells・ach・orth・face_hist）。
- m ∈ {15,17,19}: D4D-ALLM（K2466）の出版値と一致（rho2・f-vector・rel数・
  頂点on-set {5:40,8:16}）= 並走kit間の相互検証。
- **m ∈ {21,23,25}: 新規census値**（D4D-ALLMはxm guardでSKIPPED）。
  いずれもrho²=(3m²+1)/4m²・f=(56,144,114,26)・on-set {5:40,8:16}・
  cells {5:(5,10,10,5):40, 8:(8,24,32,16):16}・ach witnesses {1,2,4,5,8}
  （K2415規約。K2466のach [2,3,4,5,8]はfacet最近接点サイズ≥2の別規約で
  K2466自身が規約差と明記済み）。

## 検証・実行

- 純JS・依存なし・決定論的・BigInt Frac（float不使用）・自己sha256。
- **205 checks failures=0**。3回実行でstdout・log.jsonともbyte-identical
  （stdout sha256 82db4419…・log.json sha256 cf00c24c…）。
  stderrは環境由来のnode [UNDICI-EHPA]警告のみ（PID部分は実行ごとに
  異なるためerrファイルのsha256はrun間で異なる・内容は警告のみ）。
- rel列挙はambient完全window（K2415手法・シンボリック層と独立）で再計算し
  26パターンと一致。f-vectorは各頂点maskの部分集合のみ列挙する最適化で
  pin値と照合済み。

## スコープの区別（エピステミック）

- **全称機械証明**: rel=26（S1+S3）・rho²=3/4+1/(4m²)と16 iso点（S2+S4）・
  56頂点5型の全称頂点性（S2・⊆方向）・頂点on-set {5:40,8:16}（S5）・
  V₂₆ collapsed形（S6・テスト点検証）。いずれも「u∈(0,1/9]でのパターン
  列挙+整数K+区間実行可能性」によるm非依存の機械的全称論証。
- **有限census**: m∈{3..25}奇数12値のper-m完全列挙（うち6値はK2415 pin・
  3値はD4D-ALLM一致・3値は新規）。
- **per-mのみ（全称未主張）**: f-vector (56,144,114,26)・cells・ach witnesses
  {1,2,4,5,8}・face-center hist・直交既約性（0 splits）・**頂点集合の
  完全性（==方向・他に頂点がないこと）**（m∈{3..25}で確認・全称は残置）。
  ach全決定はopenのまま（K2415(c)残置）。
- 11×11空盤はUNKNOWN（不変）・verdicts不消費・check.py/build.py未実行
  （repo checkoutなし・fast-lane慣例・開示）。PC到達不可（scheduled task）。

## ファイル

- scripts/d4d_odd_sym.js: 検証kit本体（56,032 bytes・sha256 a2260cdc…）
- output/log.json: run1正本（54,401 bytes）+ run{1,2,3}.{log,err}
- MANIFEST-sha256: sha256 manifest