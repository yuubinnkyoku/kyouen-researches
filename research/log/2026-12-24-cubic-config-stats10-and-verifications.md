# 10 自然集合の配置点数統計・共分散と round4 検証完了 (新ゴール round 5 / 丸 326–328, 2026-12-24)

round 5 は (A) 10 自然 W(E6)-集合の配置点数統計・共分散構造 (K3070) と
(B) round4 census および F4/G2 の独立検証 (DSH subagent) を完了した。

## K3070: 10 集合の配置点数統計と共分散構造 (config_stats_10sets.py)

X_S=#S(F_q) (10 自然集合; K3069)。Das P_C(q) による形重み (stack) モーメントを計算。

### 平均 (係数 [q⁰,q⁻¹,q⁻²,q⁻³,q⁻⁴])

- lines 1; ds 1−q⁻¹; tri 1; sixers 1−q⁻¹+q⁻⁴;
  int135 1; skew216 1−q⁻¹+q⁻⁴; pairs351 2−q⁻¹+q⁻⁴; flags135 1;
  sixerline432 = dsline432 = 1−q⁻¹+q⁻²−q⁻³+2q⁻⁴。
- 2 次モーメント・E[tX] の係数は JSON/log に full table 保存。
  例: int135 E[X²]=[8,−13,37,−62,48], E[tX]=[2,0,1,−4,4]; skew216
  E[X²]=[10,−37,92,−164,147]; sixerline432 E[X²]=[26,−113,371,−690,558];
  pairs351 mean=[2,−1,0,0,1], E[X²]=[32,−94,245,−434,377]。
- 平均の閉形式は Das 係数 a_j (K3065: a1=−χ15(8), a2=χ81(23),
  a3=−χ15(6)−χ80(21)−χ90(24), a4=χ10(4)+χ30(14)+χ30(15)+χ80(21)) と
  π_S の共有成分から説明できる (π135 は a1,a2,a3 と共有なし → mean 1;
  πskew216 は χ15'(8) を共有 → 1−q⁻¹; πsixerline432 は χ6,χ15',χ15,χ81? 等で
  1−q⁻¹+q⁻²−q⁻³+2q⁻⁴)。

### 全 55 対の cross moment と Haar 共分散・相関

- E[X_S X_T] = Σ_C |C| P_C(q) π_S(C)π_T(C)/(51840q⁴) を 55 対すべて計算
  (u⁰..u⁴)。Cov = E[X_SX_T]−E[X_S]E[X_T] は u⁰..u⁸。
- **Haar 共分散は全 55 対で非負、Haar 相関はすべて正**:
  min corr = **1/(2√2) ≈ 0.3536** (tri45–sixers72)。
  - 例: lines–ds .50; lines–sixers .71; lines–int .80; ds–tri .50;
    tri–sixers .35; tri–int .80; sixers–skew .83; int–skew .76;
    int–pairs .93; skew–pairs .94; pairs–sixerline .91。
  - **相関 1**: int135–flags135 (同変同型), sixerline432–dsline432 (同変同型)。
  - int135–pairs351 = 13/14 ≈ 0.929。
- **q=2 stack 平均 vs 一様-over-iso 平均**:
  lines 1 vs 16/9; ds 1/2 vs 13/9; tri 1 vs 9/4; sixers 9/16 vs 11/6;
  int 1 vs 13/4; skew 9/16 vs 28/9; pairs 25/16 vs 229/36;
  flags 1 vs 13/4; sixerline 3/4 vs 91/18; dsline 3/4 vs 91/18。
- 検証: 24 q 値 (2..128) で mean/second/cross 係数公式 = 直接評価 (mismatches 0);
  q=2 は 36 orbit size 重みで全対一致 (q2_mismatches 0); Haar 同変同型相関 1。

## round4 census・F4/G2 の独立検証 (DSH subagent; opencode free 枠は枯渇)

- **census-verifier** (`output/subagent_census_verify_report.md`,
  `verify_census.py`, `output/subagent_census_verify_results.json`):
  - W(E6) 再列挙・独自の共役類 25 類・NS action の trace/det 再計算; sixers/planes を
    skew/intersection graph から再構成; **10 集合 × 25 類 = 250 cycle types 全一致**。
  - distinct/collision/pair separation (24 対; 内訳: sixers72 を含む 9 対 + 含まない 15 対)、
    char 分解 10 個すべて一致; flags135↔int135, sixerline432↔dsline432 の
    W-同変同型を **全 51840 元**で確認; pairs351=int135⊔skew216 も確認。
  - zeta 文字列: census JSON の 6 incidence schemes 150/150; companion outputs
    (scheme_zeta_functions.json / root_double_six_zeta.json) の残り 4 集合
    125/125 一致。**caveat**: `we6_set_census.json` 自体には 6 incidence schemes の
    zeta しか入っていない (4 primary sets は companion outputs)。K3069 の記述を修正。
  - よって K3069 の主要数値 (250 cycle types・分離能・分解・同型) は完全独立確認。
- **f4-g2-checker** (`output/subagent_f4g2_verify_report.md`, `verify_f4.py`,
  `verify_g2.py`, `output/subagent_f4g2_f4.json`, `subagent_f4g2_g2.json`):
  - **W(F4) confirmed**: 2 通りの生成法 (simple-root closure / B4+half-root
    reflection closure) で 1152 元・25 類; charpoly 17, signed rootct 18,
    line rootct 12; signed strictly refines charpoly (one pair split, 7 pairs remain);
    18<25 で非分離。
  - **W(G2) corrected**: 6 類, charpoly 5, signed rootct 5 は確認;
    **line rootct は 3 (muse の 5 は誤り)**。line 作用の核 Z(W(G2))={I,−I}、
    像 S3 (2 個の 3 点ブロック) で cycle type は 3 種のみ。
    Q(√3) matrix model と D12 の 2 モデルで一致。
  - → K3066 の G2 line rootct を 5→3 に修正し、訂正履歴・検証を追記。
  - F4/G2 の verify script/JSON を repo にコピー。

- **opencode 無料枠**: round 5 時点でも deepseek-v4.1-flash-free /
  muse-ember-1.1-free は "Free usage limit reached" (probe で確認)。
  round 4 の検証は DSH subagent で完了。flint-v1.1-free の部分確認ログは
  `zeta_round4` にあったが scratch は削除 (結果は本ログに反映)。

## 検証・数値

- **823 ゲート 0 失敗** (前回 820 + CFGSTAT10 3)、**500 テスト OK** (前回 497 + 3)。
- K3066/K3069/K3070 の knowledge validation エラー 0。
- 新規 K: **K3070**; K3066 修正 (G2 line 3); K3069 検証追記。
- 並行レーン K 番号: round 5 開始時 origin に K3070 なし; K3069 は本シリーズ。
  作業中 origin が進むため push 前に fetch/merge を継続。

## 残る問い・次の方向

1. **K3070 の独立再計算** (DSH or round 6 opencode 復活後): cross moments 55 対・
   Haar 相関行列の再現。入力 π は census-verifier が確認済み。
2. **E7/E8 の signed rootct**: E7 2.9M, E8 696M は直接列挙困難; Carter 表/ GAP /
   subgroup データで 60/112 類を扱う方法を検討。
3. **Gassmann 同値・分離能の理論**: signed rootct⇒charpoly の一般証明; 72 sixers の
   特異性; 異なる W(E6)-集合で同じ permutation character を持つ非同型の例。
4. **odd q の直接幾何検証** (F3/F5/F7); 10 集合の配置点数を直接数える。
5. **高次モーメント・joint distribution** (K3070 の 2 次までを 3 次以上へ)、
   base-change 相関 E[π_S(C)π_S(C^d)]。
6. twist/H¹, 他 35 クラス Aut, bounds 改善。

## ファイル

- スクリプト: `config_stats_10sets.py`, `verify_census.py`, `verify_companion_zeta.py`,
  `verify_f4.py`, `verify_g2.py`
- 出力: `output/config_stats_10sets.{json,log}`,
  `output/subagent_census_verify_report.md`, `output/subagent_census_verify_results.json`,
  `output/subagent_f4g2_verify_report.md`, `output/subagent_f4g2_f4.json`,
  `output/subagent_f4g2_g2.json`, `output/run_round5_checks.log`
- K 項目: `research/knowledge/items/K3070-*` (新), K3066/K3069 (更新)
