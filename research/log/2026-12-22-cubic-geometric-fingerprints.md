# 2026-12-22 q=2 の 36 同型類の有理幾何と接平面プロファイル (新ゴール round 3)

前ラウンド: `research/log/2026-12-22-cubic-f2-isomorphism-classes.md` (K2950, K2951)。
36 個の F2-同型類の算術的な census が出たので、今度は**それぞれの曲面の F2-有理幾何**を
調べ、同型類を完全に分離する不変量を探した。

## 発端

- 36 類のうち、同じ (Frobenius クラス, |Aut|) を共有する軌道が 5 群残る
  (C13/aut2, C14/aut1, C15/aut1, C20/aut1, C20/aut2)。それらを幾何で見分けられるか?
- opencode の muse の提案「Eckardt 点・27 直線の Aut 作用・Hessian などで
  (class, |Aut|) 衝突を分離する」を試した。

## やったこと

1. **`q2_geometric_fingerprints.py`** (新規): 36 軌道代表それぞれについて
   - 有理点 `|X(F2)|`, F2-有理直線 (PG(3,2) の 35 直線を F4 の 5 点で判定 — q=2 の罠),
     接平面 `T_P X = {Q : ∇F(P)·Q = 0}` (char 2 の Euler で ∇F(P)·P=0),
   - **接平面プロファイル**: P∈X(F2) ごとの (T_P に含まれる有理直線数, T_P に含まれる有理点数) の多重集合,
   - **Eckardt 点** (3 有理直線が通る有理点), **split 三接平面** (3 有理直線の和; star=共点, triangle=非共点),
     F2-有理三接平面の総数 T (K2946 のクラス関数) との差で**非 split** を分離,
   - 有理 sixer 数 (K2945 のクラス関数), **Aut 作用プロファイル** (X(F2) 上のサイクル型),
   - 分離数 (36 軌道上の distinct 数) の比較.
2. **subagent `verifygeom`**: 独立再実装で接平面プロファイル・恒等式・分離を検証.
3. **subagent `geomsep`**: どの単純統計が分離に効くか・残る衝突の分離特徴の解析.
4. **opencode CLI** (muse-ember-1.1-free / deepseek-v4.1-flash-free): 幾何的解釈と次の問いを相談.

## 結果

- **接平面プロファイルは 36 軌道で 36 通りに異なる → q=2 の F2-同型類の完全不変量**
  (有理点・有理直線・接平面だけからなる内在的な有理幾何不変量)。
  - 分離数: クラス 18 → クラス+Aut 30 → 接平面プロファイル 36。
  - (n_points,n_lines) 15; (n_points,n_lines,n_eckardt,n_split,n_nonsplit) 20;
    直線入射プロファイル 18 (=クラス関数); Aut 作用プロファイル 26。
  - クラス+Aut で残る 5 衝突群:
    C13/aut2 {68185,68189}, C14/aut1 {70193,72226}, C15/aut1 {69936,73248},
    C20/aut1 {70192,78091}, C20/aut2 {67928,68105,68109}。
- **接平面型の意味**: (3,7) = Eckardt 点 (star 三接平面); (3,6) = 三角形三接平面の頂点
  (3 点/三角形); `#(3,7)=n_eckardt=n_stars`, `#(3,6)=3·n_triangles` が全 36 行で成立。
- **分布**: Eckardt 点 {0:29, 1:4, 2:1, 4:1, 15:1} (≥1 は 7 軌道);
  split 三接平面 {0:28,1:4,2:2,6:1,15:1} (≥1 は 8);
  非 split {0:11,1:15,2:2,3:6,6:1,9:1} (≥1 は 25);
  有理 sixer {0:26,2:5,4:2,6:1,12:1,30:1}。
- **C16 (Aut=720, x0²x3+x0x3²+x1²x2+x1x2²)**: プロファイル `{(3,7):15}` の一点のみ。
  **全 15 有理点が Eckardt 点**、15 有理直線、15 split 三接平面 (すべて star)、30 有理 sixer。
- **C17 (Aut=48, Fermat)**: `{(3,7):1,(1,3):6}`; 7 点・3 直線・Eckardt 1・T 7 (split 1 + 非 split 6)。
- **C6**: `{(3,7):4,(3,6):6,(1,5):3}`; 13 点・9 直線・Eckardt 4・split 6 (star 4+triangle 2)・非 split 0。
- **Eckardt 数・split 型はクラス関数でない**: C7 (aut2: 0 vs aut4/12: 1)、C18 (aut2: 1 vs aut16: 2)。
  正確にはクラス関数でないのは **star/triangle の内訳**で、`n_tritangents_split` の総数・
  有理直線数・sixer 数はクラス関数。直線入射プロファイルも実はクラス関数でない
  (C7, C18 で変化; distinct 数がたまたま 18 だった)。
- **分離に効く成分 (geomsep)**: b=|T_PX∩X(F2)| の周辺分布だけで 35/36 (唯一 C14/72226 vs
  C20/68105)、a の周辺分布は 21/36、両方で 36。残る 5 衝突群はすべて b で分かれ、
  単一スカラー **#(0,3) 点** が全 5 群を分離 (C13/2 3→1, C14/1 3→4, C15/1 1→2,
  C20/1 2→1, C20/2 [67928,68105,68109]=[2,3,1])。最小分離セット {class,aut_order,#(0,3)}。
- **幾何的 star centre の注意 (verifygeom)**: この項の「Eckardt」は F2-有理直線 3 本が通る点。
  F̄2 幾何的な 3 直線 star centre は X(F2) 内に 58 = 25 ((3,7)) + 22 ((1,3): 有理直線 1 本 +
  F4 共役対) + 11 ((0,1): F8 共役 3 直線)。三角形頂点も (3,6) の 12 点 + 非 split の
  有理頂点 8 点 = 20。三接平面 81 = split 29 (star 25 + triangle 4) + 非 split 52、
  非 split 52 = 30 (1 有理直線 + F4 対) + 22 (F8 共役 3 直線)。
- **独立検証 (verifygeom)**: 36 行 ×12 フィールド 432 比較不一致 0。T をクラス関数なしで
  15 平面の平面三次曲線の F4/F8 分解から直接再計算し全 36 行一致 (81 = 29 + 52)。
  PG(3,4) の 85 点・357 直線の別ルートで F2-有理直線 64 本を再確認。q=2 の罠を定量化:
  3 点だけの判定なら 187 本 (真値 64) に過大評価。全 258 点の接平面型総数も確認。

## つまずき・注意

- q=2 の直線判定は 3 有理点でなく F4 の 5 点 (K2914 の罠) — 本計算でも使用。
- 接平面: char 2 では `∇F(P)·P = F(P) = 0` なので `T_P X = {Q: ∇F(P)·Q=0}`。
  ∇F は 4 個の 2 次式 (各 ∂_i F は i 以外の変数について 2 次)。
- 「平面上に有理直線が 2 本」は起きない (残りの 1 本も有理になる) — ゲートで確認。
- star 三接平面の中心 = Eckardt 点; triangle 三接平面は頂点 3 点が (3,6) を与える
  (非頂点の点は接平面が別の平面)。`#(3,6)=3·n_triangles` で確認。
- 分離「数」だけでなくどれが効くかは geomsep の解析を参照。
- 当初「line_incidence_profile は 18 値だからクラス関数」と書いたが誤り
  (distinct 数が 18 なだけで C7/C18 で変化する; verifygeom の class_function_analysis で判明)。

## 残る問い

- 36 類の Dickson/Karaoğlu normal form との対応付け。
- F4 への底変換: 36 類の base change が F4 でどう合流するか (C16, C17 → Fermat 等)。
- F4 上の Eckardt 点・有理直線・三接平面 (F2-有理でないもの) を含む幾何。
- 接平面プロファイルの理論的意味 (なぜ完全に分離するのか; 27 直線配置との関係)。
- q=3 以上の同型類。

## ファイル

- 新規: `q2_geometric_fingerprints.py`, `opencode_brief_geom_20261222.md`,
  `verify_geom_f2.py` (subagent), `geom_separation_analysis.py` (subagent)
- 出力: `output/q2_geometric_fingerprints.json`, `output/verify_geom_f2.json`,
  `output/geom_separation_analysis.json`, `output/opencode_geom_answers_20261222.md`
- 更新: `run.py` (GEOM2/* 8 ゲート), `test_sixer.py` (Q2GeometricFingerprintTests 3 テスト)
- 知識: `K2952`
