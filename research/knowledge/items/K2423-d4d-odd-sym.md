---
id: K2423
title: "D4d族奇数mの全称構造 (D4D-ODD-SYM): (b,t)直交座標により rel=26・rho²=3/4+1/(4m²)・56頂点5型の全称頂点性・頂点on-set {5:40,8:16} を全奇数m≥3で全称機械証明——K2415次課題(a)(b)決着（(a)はK2466と独立2経路・(b)の頂点分類部分は本itemで決着しK2466(b)残置課題の解消）。格子特徴づけ x∈D4d_m ⟺ β∈Z³, τ=j/m, j≡Σβ (mod 2) はm非依存（Z4d奇数mのχクラス・K2466のHadamard T座標のcoset不変量と対照的に単一パターン）で、u=1/m²と置くと全relevance制約がu線形になりSturm型解析が不要。S1: 26パターン（T:(0,0,0;±2)×2, E:(s;0)×12, S:(±e_i;±1)×12）の全称relevance（q(w)=K+u·j'(j'−c), K∈Z≥0のcase分析・臨界は(c=2,j'=1),(c=−2,j'=−1)のみ）。S3: 逆包含（v relevant ⟹ v/2∈V⊆V₂₆ ⟹ |j|≤2,|b_i|≤1 のgrid上でq_v(w)=A+Bu>0のu∈(0,1/9]区間実行可能性・feasible集合==26パターン）⟹ rel=26全称（K2466 Theorem Oの独立再証明・V=V₂₆も従属）。S2: 56頂点5型（β=β₀+β₁u, τ=κh・tight {t1,t2:6, t3,t4,t5:4}・rank-4はdet[rb|c]≠0・norm²恒等式 iso 3/4+u/4・secondary 3/4−u/2+3u²/4）の全称頂点性——K2466が残置したt3,t4,t5第二ノルム頂点40点の全称分類。S4: 上界（レジームx≤½: g(p)=3p²−4p+2単調減少、x≥½: 双変数恒等式 F(x)=u(x−½)((3u+1)x−(5+3u)/2)≤0・x=½代入はu恒等的零多項式として機械検証）⟹ rho²=(3m²+1)/4m²全称・等号はちょうど16 iso点（|β_i|=½, τ=±h/2）。S5: 頂点on-set {5:40,8:16}の全称決定（tie方程式A'+uB''=0・A'≥2不可（(j'−κ)²<9で|j'|≤4）・A'=0∧B''=0は恒等的tight・例外u₀=1/m²なし・iso頂点の8点目は非relevant同伴点w*=(σ(1,1,1),σ'h)型）——K2466が「census-range pins, not universal claims」と明示した項目の全称化で本itemの新規全称定理。S6: V₂₆のcollapsed 3制約形。per-m census: m∈{3..13}はK2415 pin全一致・m∈{15,17,19}はD4D-ALLM出版値と一致（相互検証）・m∈{21,23,25}は新規（D4D-ALLMはxm guardでm≥21をSKIPPED、BigInt Fracは正確）でいずれも閉形式と一致。205 checks failures=0・3回byte-identical"
kind: proposition
status: proved
topics: [geometry, variants, verification, lattices]
aliases: [D4D-ODD-SYM, D4D-REL-26-UNIVERSAL-BT, D4D-RHO2-ODD-UNIVERSAL-BT, D4D-VERTEX-ONSET-UNIVERSAL, D4D-VERTEX-5TYPE-UNIVERSAL, BT-COORDINATES]
relations:
  - {type: proves, target: K2415, note: "次課題(a)『奇数m rel=26の全称証明』を決着（K2466が2Λコセットconfig解析で先に決着済み・本itemは(b,t)座標+S1/S3区間実行可能性という独立2経路目で相互検証）。次課題(b)『奇数m頂点5型・rho²=(3m²+1)/4m²の全称証明』を決着（rho²部分はK2466先取・本itemが独立再証明、t1..t5頂点5型の全称頂点性・とくに40第二ノルム頂点の分類は本itemのS2で決着）。(c) ach全決定は残置（ach witnesses {1,2,4,5,8} はper-m censusのまま）・(d) 11×11接続は長期レーン"}
  - {type: verifies, target: K2415, note: "per-m census m∈{3,5,7,9,11,13} の全pin（rel_keys・rho2・secondary_norm2・f_vector・onset・cells・ach・orth・face_hist）と一致。56頂点5型閉形式はK2415のt1..t5表と同一（本itemはβ=β₀+β₁u表現で全称化）"}
  - {type: extends, target: K2466, note: "K2466(D4D-ALLM)の残置課題を決着・寄与: (b)『t3,t4,t5第二ノルム頂点の全称分類』は本item S2で決着（5型56点の全称頂点性・tight {6,6,4,4,4}・rank-4・secondary norm²恒等式）。(a)『f・ach・胞型の全称決定』へS5が寄与（頂点on-set {5:40,8:16}の全称決定・Delaunay胞の点数構造40単体+16交叉多面体の全称化の前段）。Theorem O（rel 26・rho²）は(b,t)座標という独立経路で再証明（K2466: コセットconfig解析+max恒等式、本item: パターン列挙+区間実行可能性+双変数多項式恒等式）・census m∈{15,17,19}の出版値と数値一致。D4D-ALLMがxm guardでSKIPPEDしたD4d21/23/25をBigInt Fracで新規census（閉形式と一致）。ach規約差（K2466の[2,3,4,5,8] vs K2415規約{1,2,4,5,8}）はK2466自身の注記と整合"}
  - {type: extends, target: K2413, note: "Z4d奇数m（DIAG-VERTEX-ODD）との対比: Z4dはm mod 4でχクラス分かれたSturm型解析が必要だったのに対し、D4d奇数mは(b,t)座標で単一メンバーシップパターン（j≡Σβ mod 2）になり全制約がu線形。族間の解析的難易度差の根源は格子特徴づけのクラス数"}
artifacts:
  - {path: research/experiments/diag-d4d-odd-sym-1930z-20261215/scripts/d4d_odd_sym.js, role: verifier, note: "全称機械証明kit（純JS・依存なし・決定論的・BigInt Frac・float不使用・自己sha256）。S0-S6シンボリック層+per-m census 12値。205 checks failures=0・3回byte-identical"}
  - {path: research/experiments/diag-d4d-odd-sym-1930z-20261215/output/log.json, role: data, note: "run1正本（54,401 bytes・universal層のs1/s3/s2/s4/s5詳細+12値のcensus完全データ+pin照合結果）"}
  - {path: research/experiments/diag-d4d-odd-sym-1930z-20261215/output/run1.log, role: data, note: "実行stdout（3回byte-identical・sha256 82db4419…・stderrは環境由来node警告のみ・PIDはrunごとに異なる）"}
  - {path: research/experiments/diag-d4d-odd-sym-1930z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest（script・log.json・run{1,2,3}.{log,err}）"}
---

# D4d族奇数mの全称構造: (b,t)座標によるrel/rho²/頂点/on-setの全称機械証明 (D4D-ODD-SYM)

K2415（D4D-ORTH）はD4d_m = D4 + Z·(1/m)δ の奇数m側をm∈{3..13}の有限
censusで確定し、rel=26・56頂点5型・rho²=(3m²+1)/4m² の閉形式を
**予想**として残した。並走のK2466（D4D-ALLM）がTheorem O として
rel 26・rho² を全称決定した（(a)決着・(b)のrho²部分・**t3/t4/t5第二ノルム
頂点の全称分類は残置**）。本itemは(b,t)直交座標という独立の経路で
(a)(b)を再証明・相互検証するとともに、**残置の頂点分類を決着**（S2）し、
**頂点on-set {5:40, 8:16} の全称決定**（S5・新規全称定理）を加え、
m∈{21,23,25}の新規census（D4D-ALLMは固定幅overflowでSKIPPED）を供する。

## 0. (b,t)座標: m非依存の格子特徴づけ

b₁=(½,½,−½,−½), b₂=(½,−½,½,−½), b₃=(½,−½,−½,½), u=δ/2 は正規直交基底
（K2415と同一のb_i）。x ↦ (β, τ)（β_i = x·b_i, τ = x·u）で
|x|² = |β|²+τ²。

**x ∈ D4d_m ⟺ β ∈ Z³, τ = j/m, j ≡ β₁+β₂+β₃ (mod 2)。**

m非依存（K2413のZ4d奇数mはχクラス、K2466のHadamard T座標はcoset不変量
χ が必要なのと対照的）。h := 1/m, u := 1/m² と置くと、relevance判定
q(w) = |w|² − w·v は全て**整数A + 整数B·u の線形形式**になり、
u ∈ (0, 1/9]（m≥3奇数）での符号は端点論理で確定する。Sturm型解析
（K2413で必要）が不要になるのが本手法の核心。

## 1. rel = 26 の全称証明（S1+S3・K2415(a)・K2466と独立）

**(b,t)パターン**: T: (0,0,0; ±2)×2、E: (s; 0)（s∈{−1,0,1}³・ちょうど
1個ゼロ）×12、S: (±e_i; ±1)×12。ambient座標では
±(1/m)δ・±(e_i−e_j)・±((m−1)/(2m)δ−(e_i+e_j)) と一致（K2415閉形式・
K2466のT座標閉形式と同型）。

- **S1（パターン⟹relevant）**: 競合 w=(b_w, j'/m) に対し
  q(w) = K + u·j'(j'−c)、K = |b_w|² − b_w·rb ∈ Z。K≥0補題（27×26全ペアで
  機械検証）、|j'|≥5 なら j'(j'−c) ≥ 15、よってq>0。|j'|≤4 で j'(j'−c)<0
  になる臨界ケースは (c=2, j'=1), (c=−2, j'=−1) のみで、そこでも
  K≥1 > u。空直径判定を全パターン×全競合グリッドで列挙。
- **S3（relevant⟹パターン）**: v relevant ⟹ v/2 ∈ V ⊆ V₂₆（S1により
  26パターンの半空間は全てuで有効）。V₂₆のcollapsed形（S6）は
  v/2 = (b/2, j/2m) に対し |j|≤2・|b_i| + u|j| ≤ 1+u < 2 ⟹ |b_i|≤1
  を強制。この有限grid（67点）上で、v relevant には全grid競合 wに対し
  q_v(w) = A + B·u > 0（A = |b_w|²−b_w·b, B = j_w²−j_w·j ∈ Z）が必要。
  u ∈ (0,1/9] の区間実行可能性（strict不等式の端点処理含む）を剛体検査
  すると、feasible集合は**ちょうど26パターン**。

⟺ **rel(D4d_m) = 26 for ALL odd m ≥ 3**（m∈{3..25}のambient完全window
censusとも一致）。Voronoi理論の標準事実（V = relevant半空間の交わり）
により **V = V₂₆** であり、以下のS2/S4/S5/S6のV₂₆に関する主張は
Vそのものに関する主張。

## 2. 56頂点5型の全称頂点性（S2・K2466(b)残置課題の決着）

頂点は5型 t1..t5（8+8+8+8+24）の閉形式
β = β₀ + β₁·u, τ = κ·h（κ∈{0,±1,±½}・β₀,β₁ ∈ (1/4)Z³・m=3,5でfitし
m∈{7..25}で検証）。26制約（=Vの全制約）はu線形なので端点チェックで
全u∈(0,1/9]で成立、tight数 {t1,t2:6, t3,t4,t5:4}、各頂点にrank-4の
tight組（det[rb|c]≠0）、norm²恒等式: **iso（t1,t2の16点）3/4+u/4**、
**secondary（t3,t4,t5の40点）3/4−u/2+3u²/4**。

⟹ **t1..t5の56点は全奇数mでVの頂点**。K2466が「t3,t4,t5第二ノルム頂点の
全称分類は残置」としていた部分がこれで決着（K2415(b)の頂点分類部分）。
頂点集合の完全性（==方向・他に頂点がないこと）はper-m census
m∈{3..25}で確認済みだが全称証明は残置（本item次課題(b)）。

## 3. rho² = 3/4 + 1/(4m²) の全称証明（S4・K2466と独立）

V₂₆=V上で |x|² ≤ 3/4+u/4。レジーム x=|τ|/h ≤ ½:
pairwise |β_i|+|β_j| ≤ 1 から Σβ² ≤ 3/4（g(p)=3p²−4p+2 は[½,5/9]で
単調減少、B=(1+u)/2−xu ≤ 5/9）。レジーム x ≥ ½: box |β_i| ≤ B から
Σβ² ≤ 3B²、**F(x) = 3B²+x²u−(3/4+u/4) = u(x−½)((3u+1)x−(5+3u)/2)**
（双変数多項式として機械展開検証・x=½代入はuに関する恒等的零多項式として
機械検証）・第二因子 ≤ 3(u−1)/2 ≤ 0 ⟹ F≤0。

⟹ **rho² = (3m²+1)/4m² = 3/4+1/(4m²) for ALL odd m ≥ 3**、等号は
ちょうど16 iso点（|β_i|=½ ∀i, τ=±h/2・t1,t2型）、40頂点は第二ノルム²
(3m⁴−2m²+3)/4m⁴（差 3(m²−1)/4m⁴）。

## 4. 頂点on-set {5:40, 8:16} の全称決定（S5・新規全称定理）

頂点 x（5型）に対し、relevant w=(b_w, j'/m) がon-set（|w|² = 2x·w）に
入る条件は tie方程式 **A' + u·B'' = 0**:
A' = |b_w|² − 2β₀·b_w ∈ Z≥0, B'' = j'² − 2β₁·b_w − 2κj' ∈ Z。

- A' ≥ 2 は不可: そのとき m²A' = −B'' が必要だが
  (j'−κ)² ≤ κ² + max|2β₁·b_w| < 9 により |j'| ≤ 4、有限caseで矛盾。
- A' = 0 ∧ B'' = 0: 恒等的tight（全u）。t3/t4/t5 は4本（relのみ）、
  t1/t2（iso）は7本 = rel 6本 + **非relevant同伴点 w* = (σ(1,1,1), σ'h)型**
  （A'=0∧B''=0が恒等的に成立する格子点・on-setにはrelevant以外も
  数える定義による8点目）。
- A' = 0 ∧ B'' ≠ 0: u₀ = −A'/B'' = 1/m² となる例外は奇数m²の逆数の
  判定で全て排除（例外なし・Pell障害なし）。

⟹ **頂点on-set sizes は全奇数mで {5:40, 8:16}**（40単体+16交叉多面体の
Delaunay構造と整合）。K2466はこの項目を「census-range pins, not
universal claims」と明示しているため、全称化は本itemが最初
（K2466次課題(a)への寄与）。

## 5. S6: V₂₆のcollapsed形

26個別半空間 ⟺ {|τ|≤h} ∩ {|β_i|+|τ|h ≤ (1+u)/2 ∀i} ∩ {|β_i|+|β_j|≤1
∀i<j}（T/E/Sパターンの符号全組み合わせから導出・テスト点でper-m検証）。
S3のgrid boundとS4の上界で使用。

## 6. per-m census（有限・m∈{3..25}奇数12値）

- m∈{3,5,7,9,11,13}: K2415出版ログのpinと全項目一致。
- m∈{15,17,19}: D4D-ALLM（K2466）出版値と一致（rho2・f-vector・rel数・
  頂点on-set）。並走kit間の相互検証として機能。
- m∈{21,23,25}: **新規**（D4D-ALLMは固定幅算術のxm guardで
  D4d21/23/25/27をSKIPPED。本kitのBigInt Fracはm非依存に正確）。
  rho²=(3m²+1)/4m²・f=(56,144,114,26)・on-set {5:40,8:16}・
  cells {5:(5,10,10,5):40, 8:(8,24,32,16):16}・ach witnesses {1,2,4,5,8}
  （K2415規約・下界のみ）・直交既約性（0 splits）。

## 7. スコープの区別（重要）

- **全称機械証明**: rel=26（S1+S3）・rho²=3/4+1/(4m²)と16 iso点（S4）・
  56頂点5型の全称頂点性（S2・⊆方向）・頂点on-set {5:40,8:16}（S5）・
  V₂₆ collapsed形（S6・テスト点）。すべて「u∈(0,1/9]でのm非依存パターン
  列挙+整数係数線形形式の端点論理」による機械的全称論証。
- **有限census**: m∈{3..25}奇数12値（6値K2415 pin・3値D4D-ALLM一致・
  3値新規）。
- **per-mのみ（全称未主張）**: f-vector (56,144,114,26)・Delaunay cells・
  ach witnesses {1,2,4,5,8}・face-center hist・直交既約性・**頂点集合の
  完全性（==方向）**。**ach全決定はopen**（K2415(c)残置）。
- 11×11空盤はUNKNOWN（不変）。verdicts不消費。check.py/build.py未実行
  （repo checkoutなし・fast-lane慣例・開示）。PC到達不可（scheduled task）。

## 8. 検証

kit: research/experiments/diag-d4d-odd-sym-1930z-20261215/
（scripts/d4d_odd_sym.js 56,032 bytes・output/log.json 54,401 bytes・
run{1,2,3}.{log,err}・MANIFEST-sha256・README.md）。
**205 checks failures=0**・3回実行byte-identical（stdout sha256 82db4419…・
log.json sha256 cf00c24c…）。stderrは環境由来node [UNDICI-EHPA]警告のみ
（PIDはrunごとに異なる・内容は警告のみ）。純JS・依存なし・決定論的・
BigInt Frac・float不使用・自己sha256。

## 9. 次課題

- (a) 奇数m ach の全決定（witnesses {1,2,4,5,8} が全部か。S5の同伴点
  構造・face-center scanの全称化が寄与する見込み。K2415(c)継承）。
  【→ 決着: K2469（D4D-FACE・U4）。重心relint規約でスペクトラム
  {1,2,3,4,5,8}が全称確定しサイズは次元だけで決まる（dim0 5/8・dim1 4・
  dim2 3・dim3 2・内部1）。K2415規約witnesses {1,2,4,5,8}は
  affineHullCenterのGram特異フォールバックを含む混合統計と確定】
- (b) 頂点集合の完全性（==方向）の全称化: V₂₆の頂点がちょうど56点
  （C(26,4)の厳密解のu区間での挙動分類）。
  【→ 決着: K2469（U1 sweep・(β,w)未知数化でviolationsがuアフィン。
  ∞-feasible 232候補は全て56閉形式に恒等・bounded 7,208はmmax≤1。
  falsification 0件・M*=1）】
- (c) f-vector (56,144,114,26)・Delaunay胞 {40単体+16交叉多面体} の全称化
  （S5のon-set構造から導出可能か。K2466(a)と共同）。
  【→ 決着: K2469（U2 tie補題でper-m tight集合==always-tight集合・
  面格子・f-vector・胞型がm非依存。K2466(a)も同時に決着）】
- (d) 直交既約性（0 splits）の一般奇数m拡張（K2415から継承のopen）。
  【→ 決着: K2427（D4D-PARITY・Part O）。676 ordered pairsのS/Rest所属と交叉積が
  整数データでm非依存（[rb|c]のrank・A=rb·rb'∈Z・B=c·c'∈Z・u=1/m²∈(0,1/9]）。
  各ペアの共通零集合をnone/all/単一点u*に剛体分類（Frac厳密演算）し、
  ident_all=0件・u*が1/m²（奇数m²の逆数）となるペア0件。
  ⟹ 0 orth splits for ALL odd m≥3（12値census→全称格上げ）】
- (e) (b,t)座標の偶数m側・D4dH変種（D4D-ALLMのcensusにあり）への適用。
  【→ 決着: 偶数m側はK2427 Part E＋K2474（真射影on-set）。D4dH側はK2475（D4DH-ISOM）: T=H/2が直交involutionでT(D4dH_m)=D4d_mが全m≥2で格子同値（移送係数はm非依存の整数・m依存は係数1の対𝟙/m↔(2/m)e₁のみ）ゆえ全D4d定理がD4dHに移送され、D4D-ALLM kitの5値HERMITE_XCHECK census一致が全称的に説明された】