# Adams / power-map operators と負 base-change 相関の起源 (新ゴール round 9 / 丸 334–336, 2026-12-24)

round 9 は K3074 の負 base-change 相関の構造を、W(E6) の類関数空間上の
**Adams / power-map 作用素 T_d: f(C)↦f(C^d)** の既約分解で説明した (K3075)。

## K3075: Adams power-map decomposition

- T_d (d=2..12) の像サイズ/rank (25 次元類関数空間):
  {2:11,3:13,4:7,5:23,6:6,7:25,8:6,9:12,10:10,11:25,12:4}; fixed classes
  {2:6,3:12,4:6,5:23,6:2,7:25,8:6,9:12,10:5,11:25,12:2}。
- 既約指標 χ_i への作用 A_d (25×25 整数; T_d χ_i=Σ_j A_d[i][j]χ_j):
  - **A_e A_d = A_{de}** (d,e≥2, de≤12; 12 pairs, 両順序) を確認。
  - **rank A_d = image size** (Q 上; verifier は mod two primes でも)。
  - d=7,11 は A_d=I (gcd(d,30)=1; K3073)。
- lag-d permutation character `T_d π_S = Σ_j n_d(S)[j] χ_j` は**負係数**を持つ:
  - negative coeff 数 (10 集合合計): d=2:74, 3:43, 4:109, **5:40**, 6:93, 7:0,
    8:108, 9:67, 10:90, 11:0, 12:71。
  - **d=5 は全 10 集合で 4 個ずつ negative**: 担い手は **row12,13 (χ24,χ24) と
    row19,20 (χ64,χ64)**; 最小値 −31,−55,−55,−29。
  - d=9 carriers: rows 9,10,11 (20×3), 16,17,18 (60×3), 21 (80)。
  - d=10 carriers: rows 6,9,10,12,13,15,16,19,21,23,24。
  - A_d の負エントリ数: {2:123,3:89,4:209,5:88,6:181,7:0,8:215,9:136,10:162,11:0,12:162}。
- **Cov_d(S,T) = Σ_{j≠triv} m_1(S)[j]·n_d(T)[j]** (triv=row1):
  - 全 **1100 対** で K3074 の exact Haar covariance と一致 (0 mismatch)。
  - trivial multiplicity n_d(S)[1] = M_d(S) が K3073 の Haar mean と 110 件一致。
  - d=2 は負係数 74 個でも d=2 の 100 対は全て正相関 (min 0.3288) → 負係数あるだけ
    では負相関にならない。**dot product の符号が本質**。
- **最負相関ケースの内訳**:
  - d=5 tri45→sixers72 (corr −0.2869, Cov −9): 非自明項
    row11 (χ20): 1×(+1)=+1; row13 (χ24): 1×(−10)=−10 → −9。
    (trivial row1: 1×11=+11 は相殺項。)
  - d=5 tri45→skew216 (Cov −26): row11 +2, row13 −28。
  - d=5 int135→sixers72 (Cov −7): row3(deg6) +5, row11 +2, row13 −10, row20 −4。
  - 注意: **最負相関**は tri45→sixers72 (−0.2869)、**最負共分散**は −52
    (tri45→sixerline432/dsline432)。絶対値と相関は別。
- **DSH subagent adams-verifier 独立検証**: CONFIRMED — all seven claims & every stored
  numerical field reproduce with 0 mismatches; 12 A_eA_d pairs both orders;
  rank(Q and mod primes); 1100 cov & 110 mean; cases exact。
- gate 名の軽微修正: `ADAMS/image_size_rank_fixed_composition_12pairs` (旧 24pairs 表記)。

## 検証・数値

- **835 ゲート 0 失敗** (前回 832 + ADAMS 3)、**512 テスト OK** (前回 509 + 3)。
- K3075 knowledge validation エラー 0。
- 新規 K: **K3075**。
- 新規 script: `adams_power_map.py`, `verify_adams_power_map.py`;
  出力: `output/adams_power_map.{json,log}`,
  `output/subagent_adams_verify_report.md`,
  `output/subagent_adams_verify_results.json`, `output/run_round9_checks.log`。
- opencode deepseek/muse は free usage limit 継続; 独立検証は DSH adams-verifier。

## 残る問い・次の方向

1. **負相関の一般的特徴づけ**: `Cov_d(S,T)=Σ_{j≠triv} m_1(S)_j n_d(T)_j` の符号を
   d=5,9,10 で決める構造; d=2 の positive との対比; d の一般パターン。
2. **Adams 像の負担い手 (χ24,χ64)**: なぜ d=5 で 2 個の 24 次・2 個の 64 次が負に
   なるか; 表現論的解釈 (symmetric/exterior powers? 指標環の関係)。
3. **有限 q の符号**; d=2..30 の cross scan。
4. 他 18 F3 クラス・45 接平面/72 sixers 直接カウント (K3072 拡張)。
5. E7/E8 signed rootct, Gassmann/分離能, zeta pullback。
6. twist/H¹, 他 35 クラス Aut, bounds 改善。

## ファイル

- `adams_power_map.py`, `verify_adams_power_map.py`
- `output/adams_power_map.{json,log}`, `output/subagent_adams_verify_report.md`,
  `output/subagent_adams_verify_results.json`, `output/run_round9_checks.log`
- K: `research/knowledge/items/K3075-adams-power-map-decomposition.md`
