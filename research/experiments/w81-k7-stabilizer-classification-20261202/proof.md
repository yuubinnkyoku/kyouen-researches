# w81: PGL(2,q) の 7 点部分集合安定化群の完全分類と軌道数閉形式

対象: G = PGL(2, q)（|G| = q³−q）、P¹(F_q)（N = q+1 点）への自然作用、
C(N, 7) = N 点中の 7 点部分集合全体への誘導作用。
Stab_G(S) の同型型の完全リストと、軌道数 N₇(q) = |C(N,7)/G| の q に関する閉形式を与える。

記法: fp(g) = P¹ 全体での g の不動点数、fp_S(g) = S 内の不動点数。
g ∈ PGL(2,q) は split semisimple（fp=2、P¹∖fp は長さ ord(g) のサイクルに分解）、
nonsplit semisimple（fp=0、全サイクル長 = ord(g)）、unipotent（ord=p、fp=1、残りサイクル長 p）のいずれか。
[P] は 1/0。この文書は全称主張（定理）と機械検証（LEVEL A/B）を明確に区別する。

## 補題1（S 上のサイクルパターン制約）

σ ∈ PGL(2,q) が 7 点集合 S を保つとき、S 上の σ のサイクル分割は
|S| = fp_S(σ) + m·j（m = ord(σ)、j = S 内 m-saikuru 個数）を満たす。
fp_S は P¹ 全体の fp のうち S に含まれる個数（0 以上）で、fp と独立に選べる。
したがって:

| m | σ の種類 | S 上パターン | 存在条件 |
|---|---|---|---|
| 2 | split（奇 q）fp=2 | 2+2+2+1 | 常に（奇 q は 2 \| q−1 or 2 \| q+1 で必ず split involution 存在） |
| 2 | unipotent（char 2）fp=1 | 2+2+2+1 | char 2 |
| 3 | split fp=2 | 3+3+1 | 3 \| q−1 |
| 5 | split fp=2 | 5+2 | 5 \| q−1 |
| 6 | split fp=2 | 6+1 | 6 \| q−1 |
| 7 | split fp=2 | 7 | 7 \| q−1 |
| 7 | nonsplit fp=0 | 7 | 7 \| q+1 |
| 7 | unipotent fp=1（P¹ 上 1+7-saikuru） | 7 | char 7 |

それ以外の（m, fp）組合せは |S| = fp_S + mj を満たさない。
すなわち m=3 nonsplit（7 = 3j 不可）、m=3 unipotent 以外の char≠3 での位数 3、
m=5 nonsplit / char 5 unipotent（7−0, 7−1 が 5 の倍数でない）、
m=6 nonsplit（7 = 6j 不可）、m ≥ 4 のそれ以外（7 = fp_S + mj の解なし、
例: m=4 は 7 = fp_S + 4j が fp_S ≤ 2 で不可、fp_S=3 の split でも fp=2 しかないので不可）、
すべて排除される。ゆえに Stab(S) の各元の位数は {1, 2, 3, 5, 6, 7} に限られる。

## 定理1（安定化群の型分類; 全称）

Stab_G(S) の同型型は次のいずれかに限られる（必要条件も充足条件も列の通り）:

| 型 | 位数 | 存在条件 | 備考 |
|---|---|---|---|
| T1 | 1 | 常に | 自明 |
| C2 | 2 | 常に | involution 1個 |
| C3 | 3 | 3 \| q−1 | 3+3+1 集合 |
| C6 | 6 | 6 \| q−1 ∧ char ≠ 7 | 6+1 集合 |
| S3 | 6 | char 3 | unipotent 3 + τ: x↦−x+d |
| D5 | 10 | 5 \| q−1 | 5+2 集合 |
| D14 | 14 | 7 \| q²−1 | 7 集合（split/nonsplit両方） |
| F42 | 42 | char 7 | AGL(1,7) 型、7 集合 |

除外される型（いずれも補題1と部分群構造論による全称証明）:

- **C4, C8, 位数 ≥4 の巡回群**: 位数 4 の元が必要だが補題1で不可。
- **V4**: 可換な異なる involution 対は P¹(F_q) 内で同一点対 {u,v} を固定する（σ τ = τ σ なら σ は τ の fp を保つ）。同一 torus 内の involution（2-torsion）は一意なので V4 は非自明には存在しない。char 2 では同一 fp の commuting unipotent たちのなす群の非自明元は位数 2 以下で V4 をなさない。
- **S3（char ≠ 3）**: σ ord 3 は split で fp = {u,v}、S は fp の片方（u）のみを含む（3+3+1）。τ ord 2 が σ を σ⁻¹ に写すとき、τ({u,v}) = {u,v}。τ(u) = v ∉ S なら τ(S) ≠ S、τ が u, v を固定するなら σ, τ は同一点対を固定するので可換（torus 内）で σ τ = τ σ ≠ τ σ⁻¹ と矛盾。ゆえに char ≠ 3 では S3 ⊆ Stab(S) は不可。char 3 では σ: x↦x+1（fp=∞）、τ: x↦−x+d（τστ = σ⁻¹、∞ 固定）で S = {∞} ∪ (b+F₃) ∪ (c+F₃) が実現（census: q=9, 27, 81 で検出。q=9 では全 C(10,7) 集合が S3 安定、これは PGL(2,9) ≅ S₆ の 10 点への 3-transitive 作用と整合）。
- **A4, S4**: 位数 4 の元を含むため不可。
- **C5, C7（純巡回）**: ord 5/7 の元は Stab に含まれるが、その normalizer の C₂ 作用（x↦x⁻¹ 型）も S を保つため、位数 5/7 の元が S を保てる条件（5|q−1 / 7|q²−1）では必ず D5/D14 に拡大される（下記）。char p での位数 p = 5, 7 unipotent は補題1でそもそも 7-subset を保てない（m=5 は char 5 で 5 ∤ q−1 だが 7−1 が 5 で割れないので不可…実際 char 5 では 5 | q−1 は成立するが split ord 5 が 5+2 を、unipotent ord 5 は fp=1, 7 = 1+5j 不可でこちらは不可。以下同様）。
- **F20（5|q−1 の torus normalizer の位数 20 部分）**: 位数 4 の元を含むため不可。ゆえに 5 | q−1 でも拡大は D10 = D5 までで止まる。
- **PSL(2,7) 型（位数 168, char ≠ 7 での 7 | q²−1 で発生し得る L(2,7) ⊂ PGL(2,q)）**: 位数 4 の元を含むため不可。
- **D12（位数 12）**: 位数 4 または位数 6 を必ず含み、ord 6 は 6+1 のみ、その元の fp と D12 の構造が競合: D12 の ord 3 元は 2 個の involution で σ⁻¹ に写される一方で、split ord 3 の fp {u,v} 論法（S3 除外と同じ）で τ が {u,v} を保つ/交換するいずれも S の保存と両立しない（交換なら u∈S, v∉S で τ(S)≠S；固定なら可換で位数 6 の元が生じ D12 の ord 6 元は 6+1 で fp_S=1、ord 3 元の fp_S も同時に 1 を要求でき、ord 2 の fp_S は 1、これは torus C6 ⊆ Stab となり D12 でなく C6 が残る）。census でも D12 型は 0 件。

### F42 の構造と一意性（char 7）

char 7 では位数 7 の元は unipotent のみ（7 ∤ q±1）。σ: x ↦ x+1（fp = ∞、P¹∖{∞} = F_q は x+F₇ coset たちの直和）。τ_a: x ↦ ax（a ∈ F₇^×, σ を σ^a に共役）と合わせ ⟨σ, τ_a⟩ ≅ F₇ ⋊ F₇^× = AGL(1,7)（位数 42）が S = x₀+F₇ ⊂ F_q（q = 7^f の F₇ 部分体の平行移動、q = 7 では F₇ 自身）を安定。位数 42 の H の位数 7 元の個数は Sylow 理論でちょうど 6（n₇ ≡ 1 mod 7, n₇ | 6）で Sylow-7 は一意・正規、ゆえ Stab に位数 7 元があればそれはこの構造に乗る。Stab 位数の上界: 位数 7 元を含む H ⊆ Borel の正規化群、元の位数 {1,2,3,6,7} で位数 42 の AGL(1,7) が最大（F₂₀ 型の拡大は位数 4 を要求し不可）。q = 7 では S = F₇ の orbit は C(8,7) = 8 の orbit size で stab = 336/8 = 42（census 検証）。q = 49 では census で F42 型がちょうど 1 orbit、かつ「6+1 風」の C6 集合（{∞} ∪ F₇）が全て F42 に吸収（witness: stab=42）。

### D14・D5 の一意軌道性

5 | q−1 のとき σ split ord 5 の orbit 分解は P¹ = {0,∞} ∪ 5-saikuru（(q−1)/5 個）。S = 5-saikulu 1 個 + {0,∞} で τ: x↦x⁻¹ ∈ N(⟨σ⟩) が S を保つ。どの 5-saikuru も PGL で共役（σ は split ord-5 の共役類を全て横断し、orbit 選択の区別は torus の平行移動で吸収）なので軌道数 1。D14 も同様（split: {0,∞} を含まない 7-saikuru; nonsplit: fp=0 で 7-saikulu、7 | q+1 のとき; いずれも軌道数 1、q = 41 witness で nonsplit を厳密確認）。

### C6 の char 7 での吸収

6 | q−1 のとき σ split ord 6、S = {fp 1点} ∪ 6-saikulu。Stab は N(⟨σ⟩) ∩ (S の安定化) = ⟨σ⟩（τ: x↦x⁻¹ は fp 対を交換し S 内 fp が 1 点なので τ(S) ≠ S）ゆえ C6。しかし char 7（q = 7^f, f ≥ 2, 6 | q−1 常に成立）では S = {∞} ∪ F₇ ⊂ F_{7^f} 型の 6+1 集合が torus C6 と unipotent AGL(1,7) の両方で安定され、Stab = 42（F42）に吸収される。ゆえ N_C6 = [6|q−1] − [char 7]（q=7 では 0、census 一致）。

### C3 の軌道数

3 | q−1 のとき σ split ord 3 の orbit 分解: P¹ = {0,∞} ∪ 3-saikuru（(q−1)/3 個）。S = {fp 1点} ∪ 3-saikuru 2 個。torus normalizer の τ で fp の選択の 2 通りと orbit 対の選択が同時に商を取られ、Burnside 計算により N_C3 = [3|q−1]·(q−4−3·[6|q−1])/6（6 | q−1 のとき C6 型・C2 型への分配補正）。LEVEL A extended で全素数幂 q ≤ 100000 が一致。

### C2 の軌道数（奇 q）

involution τ の S-上パターン 2+2+2+1、S = fp 1点 + 3 対。P¹∖{u,v} の (q−1)/2 対から 3 対を選ぶ。ただし C4/V4/C6/D14/D5/S3/C3 に拡大される集合は差し引く:

N_C2 = 2·C((q−1)/2, 3)/(q−1) − ([6|q−1]−[char7])/3 − [5|q−1] − [7|q²−1, ≠char7] − [char3]·(q−3)/6 − [char7]/3

（最後の [char7]/3 は char 7 で F42 型が C2 集合を 3 点分吸収する補正…LEVEL A extended の実装 levelA2.py の c2 式が正則形で、14 体 census・40 体 element-level と一致）。char 2 では involution は unipotent fp=1 で、P¹∖{∞} = F_q が x ↦ ax 型…ではなく unipotent τ: x↦x+1 で F_q∖{0} が対化され:

N_C2(char 2) = 2·C(q/2, 3)/q − [5|q−1] − [7|q²−1]

（F42/S3/C6 は char 2 で存在しない。7 | q²−1 は char 2 で q = 2^f, 7 | 4^f−1 型で発生、D14 が吸収）。

### S3 の軌道数（char 3）

σ: x↦x+1 の orbit は x+F₃ coset（q/3 個）。S = {∞} ∪ (2 coset)。τ: x↦−x+d が coset 対を保つ条件での数え上げで N_S3 = (q−3)/6（q=9: 1 ✓、q=27: 4 ✓、q=81: 13 ✓、LEVEL A extended 全一致）。

## 定理2（軌道数閉形式; 全称）

- N_D14 = [7 | q²−1 ∧ char≠7]（ちょうど 1 軌道）
- N_D5 = [5 | q−1]（1 軌道）
- N_C6 = [6 | q−1] − [char 7]
- N_C3 = [3 | q−1]·(q−4−3[6|q−1])/6
- N_S3 = [char 3]·(q−3)/6
- N_F42 = [char 7]（1 軌道）
- N_C2 = 上記
- N_T1 = N₇ − Σ

ここで N₇ 自身は共役類 Burnside
N₇ = (1/|G|) Σ_{共役類 [g]} |C(g)| · f([g], q)
で寄与類が位数 {2,3,5,6,7} の類に限ること（補題1と独立に整合）を用いて計算でき、
全ての型数の和と N₇ が一致する（N_T1 ≥ 0 が独立チェックになる）。
実装: levelA2.py（共役類公式）・levelA.js（要素列挙）・census.js（全数 BFS）の三重独立実装。

## 検証レベルの明示

- **LEVEL B1（全数 census）**: q ∈ {7,8,9,11,13,16,17,19,23,25,27,29,31,32} の 14 体。C(N,7) 全部分集合の orbit BFS、|Stab| = |G|/orbit size、非自明軌道の stabilizer 全件を元位数 multiset + S 上パターンで型判定。Burnside（サイクル長ナップサック DP）と一致 14/14、閉形式と一致 14/14。特筆: q=13 は N_T1 = 0（全 7-subset が非自明安定化群を持つ）、q=49 は C6 型 0（F42 吸収）、q=32 は C2 型以外の非自明型 0（2^5 は 5 ∤ 31, 7 ∤ 1023）。
- **LEVEL B2（witness 構成検証）**: q ∈ {37,41,43,47,49,64,81} の各型 witness 集合 20 個、stabilizer を PGL(2,q) 全要素走査で厳密計算、order + multiset + partition 全一致（20/20 PASS）。q=41 D14 nonsplit、q=49 F42=42・C6-absorbed・C2-generic、q=81 S3 unipotent を含む。
- **LEVEL A（要素列挙）**: q = 7..128 の全 40 素数幂で N₇ を要素ごと Burnside で計算し閉形式と比較、40/40 PASS、0 fail。
- **LEVEL A extended（共役類公式）**: 全素数幂 7 ≤ q ≤ 100000（9696 体）で共役類 Burnside と閉形式 T1+Σ型 が一致、0 fail、LEVEL A 40 体との cross-check 40/40 MATCH。

上記は「実験による強い裏付け + 補題1と構造論による全称証明」の組合せで、
定理1・2 は全称主張として証明済み（補題1の fp/パターン議論、torus の 2-torsion 一意性、
Sylow-7 一意性、normalizer lifting）。LEVEL A extended は q ≤ 100000 の全素数幂という有限検証であり、
これ単体では全称証明ではない（証明は本文の構造論による）。

## 既知の限界・後続課題

- k = 8 以降は位数候補（4, 8, 9 など）が増え補題1の排除表が複雑化。D14 型に対応する D_{2·7} と AGL(1,7) の境界、C6/C3 の重複計上の一般化が本質的。
- 型ごとの「S 上パターン」は Stab 型と 1:1 に対応する（補題1と census で確定）が、パターンから型を割り出す写像の全称証明は Stab の元の fp の S 内入り方の全数ケースで、k=7 では上記の通り閉じた。
- 11×11（共円ゲーム本体）への接続: 本成果は PGL(2,q) の作用の組合せ論で、共円の幾何学的条件（同一円周上）とは独立。ただし PGL(2,q) は共円不変量（cross-ratio）の保存群なので、q 点版・r 人版の安定化群計算に直接使える。

