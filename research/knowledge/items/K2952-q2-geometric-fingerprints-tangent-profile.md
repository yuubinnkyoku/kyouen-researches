---
id: K2952
title: "q=2 の 36 同型類の有理幾何と完全不変量: 有理点 P ごとの接平面型 (T_P に含まれる有理直線数, T_P に含まれる有理点数) の多重集合が 36 類を 36 通りに分離する。F2-有理直線規約の Eckardt 点は (3,7)・split 三角形三接平面の頂点は (3,6)。C16 (Aut=720) は全 15 点が Eckardt でプロファイル {(3,7):15}; C17 (Fermat) は {(3,7):1,(1,3):6}。Eckardt 数と star/triangle 内訳は類関数でない (C7, C18)。幾何的 star centre は X(F2) 内に 58 点。分離数: 類 18 → (類,Aut) 30 → 接平面プロファイル 36"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "tangent-plane profile is a complete invariant for smooth cubic surfaces over F_2"
- "rational-geometric census of the 36 isomorphism classes over F_2"
- "Eckardt points and tritangent splitting of the 36 cubic surfaces over F_2"
- "q=2 の三次曲面 36 類の接平面プロファイルと Eckardt 点"
relations:
- type: extends
  target: K2950
  note: "K2950 の 36 同型類 (GL4(F2) 軌道) のそれぞれについて、F2-有理幾何 (点・直線・接平面・三接平面・Eckardt 点) を計算。36 類を完全に分離する不変量を得た"
- type: depends_on
  target: K2946
  note: "F2-有理三接平面の総数 T は K2946 の類関数 (fixed_planes)。分裂するもの (3 有理直線の和) を直接数え、残りを非分裂とした"
- type: depends_on
  target: K2945
  note: "有理 sixer 数は K2945 の類関数 (fixed_sixers)"
- type: related
  target: K2914
  note: "q=2 では直線の 3 有理点だけでは直線全体の零点を判定できない (3 次形式が 3 点で消えても消えない) → F4 上の 5 点で判定した (q=2 の罠)"
- type: related
  target: K2943
  note: "代表元 rep は K2950 の軌道代表 (witness 表の形式とは限らない)"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/q2_geometric_fingerprints.py
  role: solver
  note: "36 軌道代表ごとに有理点 (15 点から)・有理直線 (35 直線を F4 の 5 点で判定)・接平面 (grad F)・Eckardt 点・split/非 split 三接平面・接平面プロファイル・Aut 作用プロファイルを計算 → q2_geometric_fingerprints.json"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/q2_geometric_fingerprints.json
  role: data
  note: "rows 36 (rep, class, aut_order, n_points, n_lines, n_eckardt, n_tritangents_total/split/stars/triangles/nonsplit, n_sixers, line_incidence_profile, tangent_profile, aut_point_action_profile, tangent_profile_id), separation, summary, checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "GEOM2/* 8 ゲート"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/verify_geom_f2.json
  role: verifier
  note: "subagent による独立再実装の検証 (36 プロファイル・恒等式・件数)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/verify_geom_f2.py
  role: verifier
  note: "独立再実装 (census.py も q2_geometric_fingerprints.py も import しない): PG(3,2), F4/F8 算術, 5 点直線テスト, 接平面, 平面三次曲線の F4/F8 分解による T の直接再計算, PG(3,4) 全直線ルート"
- path: research/experiments/w3q-sixer-stabilizer-20261218/geom_separation_analysis.py
  role: solver
  note: "分離解析のスクリプト (再計算した分離数・残る衝突群・単一スカラー #(0,3)・最小分離特徴集合の探索)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/geom_separation_analysis.json
  role: data
  note: "分離解析 (どの単純統計が 36 類を分けるか・残った衝突の分離特徴)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/opencode_geom_answers_20261222.md
  role: log
  note: "opencode CLI (muse / deepseek) のコメント"
---

## 設定

K2950 の 36 個の F2-同型類 (GL4(F2) 軌道の代表 `rep`, 20-bit 三次形式) それぞれについて、
`X = {F = 0}` の **F2-有理幾何**を計算する (36 行の `q2_geometric_fingerprints.json` の `rows`)。

- **有理点** `n_points = |X(F2)|` (15 点から `F=0` を数える; クラス関数)。
- **有理直線** `n_lines`: PG(3,2) の 35 直線を、その **F4 上の 5 点**で判定して数える
  (`q=2` では 3 有理点で消えても直線全体で消えないことがある: K2914 の罠)。
  値はクラスの 27 直線型の固定点数 (1-サイクル数) と全 36 行で一致。
- **接平面**: 標数 2 の Euler 恒等式 `Σ x_i ∂_i F = 3F = F` より `P∈X` で
  `Σ ∂_i F(P) P_i = 0`。`T_P X = {Q : ∇F(P)·Q = 0}` (∇F は 4 個の2次式を P で評価)。
- **接平面型** `(a,b)` = (T_P X に含まれる X の F2-有理直線の本数,
  T_P X に含まれる X の F2-有理点の個数)。**接平面プロファイル** = 有理点 P 上の多重集合。
  これは F2-同型不変量 (PGL4(F2) が点・直線・接平面を保つ)。
- **F2-Eckardt 点** (この項の規約) = 3 本の **F2-有理直線**が通る有理点 (滑らかな三次曲面では
  最大 3 本)。F̄2 幾何的な「3 直線が通る点」はこれより多い (下記 2b)。
- **三接平面**: F2-有理三接平面の総数 `T` はクラス関数 (K2946 の fixed_planes)。
  そのうち **split** = 3 本の F2-有理直線の和になっているもの (PG(3,2) の 15 平面を走査)。
  split のうち、3 直線が共点なら **star** (中心が Eckardt 点)、非共点なら **triangle**。
  **非 split** = T − split (1 有理直線 + 共役 2 直線、または 3 共役直線など)。
- **有理 sixer 数** `n_sixers` はクラス関数 (K2945)。
- **Aut 作用プロファイル** = Aut_{F2}(X)=Stab_{GL4(F2)}(rep) の X(F2) 上のサイクル型の多重集合。

## 結果

### 1. 接平面プロファイルは 36 類を完全に分離する

36 個の接平面プロファイルは**すべて異なる** (`separation.tangent_profile.n_distinct = 36`,
collisions = [])。すなわち q=2 の F2-同型類は、有理点・有理直線・接平面だけからなる
**内在的な有理幾何不変量で完全に区別できる**。

| 不変量 (36 軌道上の distinct 数) | 値 |
|---|---|
| クラス (Frobenius) のみ | 18 |
| クラス + |Aut| | 30 |
| (n_points, n_lines) | 15 |
| (n_points, n_lines, n_eckardt, n_split, n_nonsplit) | 20 |
| 直線入射プロファイル (P を通る有理直線数の分布) | 18 (クラス関数ではない; C7/C18 で変化) |
| Aut 作用プロファイル (X(F2) 上のサイクル型) | 26 |
| **接平面プロファイル** | **36** |

クラス + |Aut| で残る衝突は 5 群:
C13/aut2 {68185, 68189}, C14/aut1 {70193, 72226}, C15/aut1 {69936, 73248},
C20/aut1 {70192, 78091}, C20/aut2 {67928, 68105, 68109}。
接平面プロファイルはこの 5 群を含む全ペアを分離する
(どの成分が効くかは `geom_separation_analysis.json` 参照)。

**分離に効く成分 (geomsep の解析)**: 接平面プロファイルの第 2 座標
`b(P)=|T_P X ∩ X(F2)|` の周辺分布だけでも **35/36** を分離する
(唯一の衝突は C14/72226 と C20/68105)。第 1 座標 `a(P)` の周辺分布は 21/36。
両方の周辺分布で 36。残る 5 衝突群はすべて b の分布で分かれ、とくに**単一の
スカラー「(0,3) 点の個数」が全 5 群を分離する**:
C13/2 3→1, C14/1 3→4, C15/1 1→2, C20/1 2→1, C20/2 [67928,68105,68109]=[2,3,1]。
`a` の周辺分布は 5 衝突群の内部で一定 (a だけでは分離できない)。
最小分離セット: `{class, aut_order, #(0,3)}` で 36 (class なしなら
`{aut_order, n_points, n_lines, #(0,3)}`; 接平面型の個数だけなら 6 個必要)。

### 2. 接平面型の意味

- **(3,7)** = 「T_P に 3 本の有理直線が入り、有理点が 7 個 (平面全体)」。
  3 本が共点なら T_P X = その star 三接平面で、P は **Eckardt 点**。
  36 行すべてで `#(3,7) 点 = n_eckardt = n_stars` が成立。
- **(3,6)** = 三角形型三接平面の**頂点** (3 本のうち 2 本が P で交わる)。
  36 行すべてで `#(3,6) 点 = 3 × n_triangles` が成立 (三角形 1 個につき頂点 3 個)。
- `split = stars + triangles = n_eckardt + n_triangles`、`non-split = T − split`
  も全 36 行で恒等的に成立。平面上に有理直線がちょうど 2 本の場合は起きない
  (2 本なら残りの 1 本も有理直線 → 3 本) ことも確認。
- (1,5), (1,4), (1,3): T_P は有理直線 1 本を含む (残りは円錐曲線)。
  (0,k): T_P は有理直線を含まない。

### 2b. 幾何的 star centre・triangle 頂点 (verifygeom の指摘)

この項の「Eckardt 点」は **F2-有理直線 3 本**が通る点に限る。F̄2 幾何的な
「3 本の直線が通る点」を X(F2) の中で数えると**もっと多い** (独立検証の副産物):

- 36 軌道・全 258 個の有理点の接平面型の総数:
  (0,1):11, (0,2):24, (0,3):57, (0,4):28, (1,3):22, (1,4):32, (1,5):47,
  (3,6):12, (3,7):25。
- 幾何的 star centre (3 直線が通る有理点) = **58** = 25 [(3,7): 3 本とも F2-有理] +
  **22** [(1,3): 有理直線 1 本 + F4-共役対] + **11** [(0,1): F8-共役 3 直線]。
  すなわち「(3,7) = Eckardt」は **F2-有理直線規約**でのみ正しい。
- 三角形三接平面の頂点: split triangle の頂点 (3,6) が 12 点 (4 三角形 ×3)。
  これに加えて非 split の F4-三角形の有理頂点 (型 (1,4)) が 8 点、F8-三角形で
  有理頂点なしが 11 個。**有理な三角形頂点の総数は 20**。
- 有理三接平面の内訳: 全 81 = split 29 (star 25 + triangle 4) + 非 split 52。
  非 split 52 = (有理直線 1 本 + F4-共役対) 30 (star 中心が有理: 22, 有理頂点 1 個の三角形: 8)
  + (F8-共役 3 直線) 22 (有理中心の star: 11, 有理点のない三角形: 11)。
- **`n_tritangents_split` の総数はクラス関数** (C7 では全軌道 1、C18 では全軌道 2)。
  クラス関数でないのはその **star/triangle の内訳** (Eckardt 数) である。
  「直線入射プロファイル」も実はクラス関数ではない (C7, C18 で変化; distinct 数が
  たまたま 18 だっただけ)。

解釈の候補 (opencode の deepseek/muse の読み; 未検証): (1,5) は「直線 + 円錐曲線が
P で接する」, (1,4) は「直線 + 円錐曲線が P ともう 1 つの有理点で交わる」,
(1,3) は「直線 + 円錐曲線で有理点は P のみ」, (0,4)/(0,3)/(0,2) はそれぞれ
「非分裂 node」「cusp」「分裂 node」的な平面三次曲線, (0,1) は「P を通る 3 本の
共役直線 (F8 上)」など。ただし (a,b) は良い幾何型ではなく、たとえば (1,4) は
「P を通る直線 + 横断的な円錐曲線」と「P を含まない直線 + P に特異な conic」の
2 通りを混同する (muse の指摘)。古典的な名前は Eckardt 点・star/triangle 三接平面・
bitangent plane・line+conic section などに限られ、(0,k) や (1,·) は有理点的な細分。

### 3. 分布 (36 軌道)

- **Eckardt 点数**: 0 が 29 軌道、1 が 4、2 が 1、4 が 1、**15 が 1** (C16)。≥1 は 7 軌道。
- **split 三接平面数**: 0 が 28、1 が 4、2 が 2、6 が 1、**15 が 1** (C16)。≥1 は 8 軌道。
- **非 split 有理三接平面数**: 0 が 11、1 が 15、2 が 2、3 が 6、6 が 1、9 が 1。≥1 は 25 軌道。
- 有理 sixer 数: 0 が 26 軌道、2 が 5、4 が 2、6 が 1、12 が 1、30 が 1 (クラス関数)。

### 4. 際立つ曲面

- **C16 (Aut=720, rep 66880 = x0²x3+x0x3²+x1²x2+x1x2², K2950)**:
  接平面プロファイルは **`{(3,7): 15}`** の一点のみ。**15 個の有理点すべてが Eckardt 点**、
  15 本の有理直線、15 個の split 三接平面 (すべて star)、30 個の有理 sixer。
  「有理幾何が最も豊かな / 最も対称的な」曲面。
- **C17 (Aut=48, Fermat)**: プロファイル `{(3,7):1, (1,3):6}`。7 点、3 直線、
  Eckardt 1 点、T=7 (split 1 = star、非 split 6)。残り 6 点の接平面は
  「有理直線 1 本 + 有理点 3 個」。
- **C6 (Aut=12)**: 13 点、9 直線、Eckardt 4 点、split 6 (stars 4 + triangles 2)、
  非 split 0、sixer 12; プロファイル `{(3,7):4, (3,6):6, (1,5):3}`。
- **C18**: aut2 は Eckardt 1 (split 2 = star 1 + triangle 1)、aut16 は Eckardt 2
  (split 2 = star 2) — 同じクラスで Eckardt 数が違う。
- **C7**: aut2 は Eckardt 0、aut4 と aut12 は Eckardt 1 — 同じクラスで違う。
- **C21**: プロファイル `{(1,5):9}` (9 点すべて T_P に有理直線 1 本・有理点 5 個)、
  直線 3 本、T=0。
- **C19**: `{(1,3):3}`; **C11**: `{(0,1):1}` (有理点 1 個、直線 0); 等。

### 5. Eckardt 数・star/triangle の内訳はクラス関数ではない

Eckardt 点数と split の star/triangle 内訳は Frobenius クラスだけでは決まらない:
C7 では aut2 の軌道が Eckardt 0、aut4/aut12 が Eckardt 1; C18 では aut2 が 1、aut16 が 2。
一方、`n_tritangents_split` の総数・有理直線数・sixer 数はクラス関数。
Eckardt 数は単独では 5 値、`(eckardt, split, nonsplit)` で 12 値、クラスと合わせても 20 値。
完全分離には接平面プロファイル (型の同時分布) が必要。

## 検証

- ゲート `GEOM2/*` (8 個)、テスト `Q2GeometricFingerprintTests` (3 個)。
- 全 36 行の恒等式: `#(3,7)=n_eckardt=n_stars`、`#(3,6)=3·n_triangles`、
  `split = stars+triangles`、`nonsplit = T − split`、`Σ P を通る直線 = 3·n_lines`、
  `Σ profile counts = n_points`、`split ≤ T`。
- 独立再実装 (`verify_geom_f2.py`, subagent; q2_geometric_fingerprints.py も census.py も
   import しない) による検証 → `output/verify_geom_f2.json`: 36 行 ×12 フィールド
  432 比較で不一致 0。三接平面の総数 T を**クラス関数を使わずに** 15 平面の
  平面三次曲線の F4/F8 分解から直接再計算 (81 = 29 split + 52 非 split、全 36 行一致)。
  F4 側の別ルート (PG(3,4) の 85 点・357 直線) で F2-有理直線数 64 を再確認。
  q=2 の罠: 3 点だけで判定すると 187 本 (真値 64 本) に過大評価。
- 分離解析 (`geom_separation_analysis.py`, subagent) → `output/geom_separation_analysis.json`。
- 有理直線数は K2945 の 27 直線型の固定点数と全 36 行で一致。

## 限界

- q=2 のみ。接平面プロファイルは F2-有理データのみから作る不変量で、F̄2 上の完全な
  幾何 (27 直線配置・Eckardt 点の全数など) ではない。
- 「36 プロファイルが異なる」は、計算で得た代表元 36 個についての事実
  (orbit が同型類を尽くすことは K2950)。profile の一致が同型を意味するかは q=2 では
  36/36 で自明 (両方向: 同型なら一致、36 個中一致するペアなし) なので完全不変量。
- 「Eckardt 点」は F2-有理直線 3 本が通る点の規約 (25 点)。F̄2 幾何的な star centre は
  X(F2) 内に 58 点 ((3,7) 25 + (1,3) 22 + (0,1) 11)、F4 以上で定義されるものも
  含めるとさらに多い (2b)。
- 三接平面の総数 T は K2946 の類関数 (F_{q}-有理三接平面) を信頼。
- 36 類の「名前」(Dickson/Karaoğlu の normal form) との対応はまだ付けていない。
