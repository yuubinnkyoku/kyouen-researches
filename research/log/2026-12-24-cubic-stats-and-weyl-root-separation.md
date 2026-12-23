# 配置点数の算術統計と Weyl 群 root cycle type (新ゴール round 3 / 丸 316–318, 2026-12-24)

round 3 は 2 つの方向を追加した: (A) 全 F_q 立方曲面上の配置点数 X_S の平均・
2 次モーメント・trace 共分散の厳密計算 (K3065)、(B) signed root cycle type と
reflection charpoly の比較 (K3066; signed/line の区別を修正)。K3065–K3066 を追加。

## K3065: 配置点数の算術統計 (config_point_statistics.py)

X_S = #S(F_q) for S = 27 lines, 36 double sixes, 45 tritangent planes, 72 sixers;
形重み (stack/mass) 平均 E[X_S^k] = Σ_C |C|P_C(q)π_S(C)^k/(51840q⁴)。P_C は 4 次なので
各モーメントは q⁰..q⁻⁴ の整数係数で厳密に書ける (variance は u⁸ まで)。

- **平均 (全 q)**:
  - E[#lines] = 1; E[#tritangents] = 1
  - E[#double sixes] = 1 − q⁻¹
  - E[#sixers] = 1 − q⁻¹ + q⁻⁴
- **E[X²] coefficients [q⁰,q⁻¹,...,q⁻⁴]**:
  - lines: [3,−1,1,−2,3]
  - double sixes: [3,−6,4,−1,1]
  - tritangents: [3,−2,4,−4,1]
  - sixers: [5,−10,11,−16,23]
- **E[tX] coefficients**: lines [2,0,0,−1,1]; DS [1,−1,0,0,2]; tri [1,0,0,−1,2];
  sixers [2,−2,1,−1,3]. E[t]=1 なので Cov(t,X)=E[tX]−E[X]:
  lines 1−q⁻³+q⁻⁴; DS 2q⁻⁴; tri −q⁻³+2q⁻⁴ (=0 at q=2, negative for q>2); sixers
  1−q⁻¹+q⁻²−q⁻³+2q⁻⁴.
- **Variance** (exact, u=1/q): lines [2,−1,1,−2,3]; DS [2,−4,3,−1,1];
  tri [2,−2,4,−4,1]; sixers [4,−8,10,−16,21,2,0,0,−1] (u⁰..u⁸).
- **Haar 極限** (q→∞, order lines,DS,tri,sixers): E[X]=1; E[X²]=(3,3,3,5)=‖π_S‖²;
  E[tX]=(2,1,1,2)=⟨t,π_S⟩。
- **平均の説明 (muse の指摘; lead 検証)**: Das 係数は ±既約キャラクタ:
  a1=−χ15(row8), a2=χ81(row23), a3=−(χ15(6)+χ80(21)+χ90(24)),
  a4=χ10(4)+χ30(14)+χ30(15)+χ80(21). E[X_S]=Σ_j q^{-j}⟨a_jπ_S,1⟩ と π_S の
  共有成分だけが残る: q⁻¹ は χ15(8) が π36,π72 にのみ; q⁻⁴ は χ30(15) が π72 にのみ。
  これで 4 つの平均の閉形式がすべて従う。文献に明示的記載は見つからず (muse 検索,
  [unverified] negative); Das Table 1 + Frame/Carter 表からの orthogonality corollary。
- **重みの注意**: 形重み (stack) 平均であり、F_q-同型類の一様平均ではない。
  q=2 の一様平均 (36 orbit 等重み) は lines 16/9, DS 13/9, tri 9/4, sixers 11/6
  (形重みは 1, 1/2, 1, 9/16) で大きく異なる。
- 検証: 24 q 値 (2..128) で係数公式 = 直接評価 (mismatches 0); q=2 は 36 orbit の
  size 重み (322560 forms) と一致; variance は u⁰..u⁸ で直接 E[X²]−E[X]² と一致。
- opencode muse の批判・文献レビューを反映; deepseek の独立検証完了 (下記 追記)。

## K3066: signed root cycle type vs reflection charpoly (weyl_root_separation.py)

E6 では reflection charpoly (K3054) と 72 signed roots (=72 sixers, K3064) の
cycle type がともに 25 類を分離する。古典的 Weyl 群 W(A4),W(A5),W(B4),W(B5),W(B6),
W(D4),W(D5),W(D6) で比較した。

**初版 (丸 316) の誤り**: `action_signed` が `canon(gv)` で ± を同一視し、signed root
ではなく root-line (Φ/{±}) の cycle type を計算していた (写像も非全単射)。
muse が指摘 (canon 欠陥) → 丸 318 で signed と line を別実装で再計算。

修正後の表 (classes / charpoly / signed rootct / line rootct):

| group | order | classes | roots | charpoly | signed rootct | line rootct |
|---|---:|---:|---:|---:|---:|---:|
| A4 (=S5) | 120 | 7 | 20 | 7 | 7 | 7 |
| A5 (=S6) | 720 | 11 | 30 | 11 | 11 | 9 |
| B4 | 384 | 20 | 32 | 14 | 17 | 12 |
| B5 | 3840 | 36 | 50 | 24 | 32 | 18 |
| B6 | 46080 | 65 | 72 | 40 | 56 | 35 |
| D4 | 192 | 13 | 24 | 9 | 9 | 5 |
| D5 | 1920 | 18 | 40 | 16 | 18 | 14 |
| D6 | 23040 | 37 | 60 | 28 | 32 | 13 |
| E6 | 51840 | 25 | 72 | 25 | 25 | 24 |

- **signed rootct は全 8 群で charpoly を refine** (A4,A5,D4 は一致;
  B4,B5,B6,D5,D6 は strict refinement)。signed rootct が全類分離するのは
  A4(7/7), A5(11/11), D5(18/18), E6(25/25); 残りは衝突残留
  (B4 20→17 [2,2,2], B5 36→32 [2,2,2,2], B6 65→56 [2×9], D4 13→9 [3,3],
  D6 37→32 [3,2,2,2])。
- **root-line ct ははるかに粗く**、B4/B5/B6/D6 では charpoly と cross-cut。
  A5,D4 では charpoly が line rootct を細分。E6 の line rootct は ±root pair =
  double sixes の 24 型 (K3064) と一致。
- **D4**: charpoly 9 型 (衝突 [3,3]), signed rootct も 9 型 (同じ [3,3]) → Carter
  Lemma 27 の A3 型 3 類 (2 つの 3 類衝突) は signed root 固定点数でも区別できない。
  line rootct は 5 型 ([5,3,2,2])。
- **E6 の位置づけ**: signed rootct は charpoly を refine する一般傾向の上で 25/25
  分離; sixers≅72 signed roots (K3064) なので sixer zeta の分離 (K3062) と整合。
  「signed rootct が分離するのは E6 だけ」ではない (A4,A5,D5 も)。
- **追加群 (muse 計算; DSH f4-g2-checker が独立検証)**: F4: 25 類, charpoly 17, signed rootct 18,
  line 12 (signed strict refine; 18<25 で分離せず)。G2: 6 類, charpoly 5,
  signed 5, line 3 (muse 当初 5; f4-g2-checker が訂正; 2 reflection 類が衝突)。
- 検証: 位数・類数・root 数・和=群位数; 既知類数と一致; muse の corrected table と
  8 群全一致; deepseek の独立再検証完了 (下記 追記)。

## 検証・数値

- **817 ゲート 0 失敗** (前回 811 + CFGSTAT 3 + WEYLROOT 3)、**494 テスト OK**
  (前回 488 + 6)、K3065–K3066 の knowledge validation エラー 0。
- 新規 K: **K3065, K3066**。
- 並行レーンが K3065/K3066 を一時取得したが、向こうが K3067/K3068 に再採番
  (origin で確認)。本シリーズの K3065/K3066 はそのまま。
- subagent: muse (round 3 review, 21.6KB; Das 係数分解・uniform vs stack・canon 欠陥・
  F4/G2・Carter 文献) と deepseek (独立検証; 完了) を利用。

## 残る問い・次の方向

1. **signed rootct ⇒ charpoly の一般証明**: 古典型の combinatorics で証明可能か;
   E7/E8 の Carter 類 (60/112 類) で signed rootct が衝突を分離するか
   (Lemma 27 の E8 A7 型 2 類など)。反例/証明のどちらも価値。
2. **uniform-over-isomorphism-classes 統計**: 形重みではなく F_q-同型類一様の
   平均・分散; q=2 は 36 orbit で可能 (16/9,13/9,9/4,11/6); 一般 q は twist/Aut が必要。
3. **joint moments**: E[π72·t^k], E[π72(C)π72(C^d)] (base change 相関),
   π_S と line count の相関 (K3065 は 2 次まで; 高次は q⁻⁴ より高次も出る)。
4. **odd q の直接幾何検証** (前回からの持ち越し): F3/F5/F7 の具体的曲面上で
   lines/sixers/tritangents を幾何的に数える。
5. 135 intersecting pairs / 216 skew pairs の incidence zeta (muse 予備計算:
   各 23 型, collisions [C9,C11],[C10,C12])。
6. 旧来の残課題: twist/H¹, 他 35 クラス Aut, bounds 改善。

## ファイル

- スクリプト: `config_point_statistics.py`, `weyl_root_separation.py`
- 出力: `output/config_point_statistics.{json,log}`,
  `output/weyl_root_separation.{json,log}`,
  `output/opencode_round3_muse_answer.md`, `output/run_round3_checks.log`
- K 項目: `research/knowledge/items/K3065-*`, `K3066-*`

## 追記 (2026-12-24, subagent 検証完了 / 丸 320)

- **deepseek-v4.1-flash-free 独立検証** (`output/opencode_round3_ds_answer.md`,
  `round3_independent_ds.py`, `output/round3_independent_ds.json`):
  - K3065: 4 schemes の mean/E[X²]/E[tX]/variance 係数、24 q 値、q=2 orbit 平均を
    独立再計算し全一致。all numeric tables match。
  - K3066: 8 群の 17 summary fields すべて一致 (corrected signed/line table);
    E6 参照の **`charpoly_refines_line_rootct` が False は誤り (True が正しい)**
    と指摘 → 丸 320 で修正 (charpoly 25 型全て異なるため定義上 True)。
  - D4/Carter Lemma 27 の structural check: x⁴−1 の charpoly 衝突は 3 つの
    order-4 サイズ 24 類 (signed cycle type (1,+)(1,-)(2,-) と (4,+) の 2 split 類);
    3 類とも signed rootct [4⁴,2²] / line rootct [4²,2²] で区別不能。
- **muse-ember-1.1-free レビュー** (`output/opencode_round3_muse_answer.md`):
  - K3065: Das 係数 a_j の ±既約キャラクタ分解、平均の orthogonality 導出、
    stack/form 平均 vs 一様-over-iso 平均 (q=2: 16/9,13/9,9/4,11/6)、文献 status。
  - K3066: 旧 script の canon 欠陥 (signed ではなく root-line を計算) を指摘。
    corrected table (signed vs line)、F4 (25/17/18/12)・G2 (6/5/5/3; line は muse 5→f4-g2-checker 訂正)、
    Carter Lemma 27 の解釈。
- 丸 320 で E6 flag を修正し、deepseek/muse の成果を repo に統合。
  最終: **817 ゲート 0 失敗 / 494 テスト OK**; K3065–K3066 validation エラー 0。
