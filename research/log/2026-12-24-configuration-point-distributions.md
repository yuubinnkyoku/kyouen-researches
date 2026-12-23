# 配置点数の完全分布 (新ゴール round 11 / 丸 338–340, 2026-12-24)

round 11 は、10 自然 W(E6)-集合の配置点数 X_S=π_S(Frobenius) の**全分布**を
u=1/q の確率多項式として厳密計算した (K3085)。K3065/K3070 の平均・2 次モーメントを
全次数・全値へ拡張。

※ 当初 K3077 として作成 → main 上で他レーンの K3077
(`K3077-oddq-zkill-deck-involution.md`)・K3078 と衝突 → K3079 へ再採番 →
さらに他レーンの K3079 (`K3079-line-side-class-collapse.md`) とも衝突したため
**K3085 に再採番** (他レーンの K3077/K3078/K3079 は変更しない)。

## K3085: exact distributions (config_point_distributions.py)

- 各値 k: P(X_S=k;q)=Σ_{C:π_S(C)=k}|C|P_C(q)/(51840q⁴)=Σ_{j=0}^4 c_j(k) u^j。
- **support 数**: lines 9, ds 10, tri 12, sixers 7, int 12, skew 9, pairs 11,
  flags 12, sixerline 8, dsline 8。
  - lines 値 {0,1,2,3,5,7,9,15,27}; sixers {0,2,4,6,12,30,72}; 等。
- **P(X=0)** (q=2 vs Haar):
  lines 19/45 (.422) vs 371/810 (.458); ds 121/192 (.630) vs 1183/2592 (.456);
  tri 289/720 (.401) vs 19/45 (.422); sixers 9079/11520 (.788) vs 34469/51840 (.665);
  int/flags 449/720 (.624) vs 271/405 (.669); skew 1631/2304 (.708) vs 6385/10368 (.616);
  pairs 121/288 (.420) vs 143/324 (.441); sixerline/dsline 4787/5760 (.831) vs
  43049/51840 (.830)。
- **TV distance to Haar** (q=2/q=4/q=8/q=128):
  lines .0620/.0250/.0103/.0005; ds .1738/.0743/.0349/.0021;
  tri .0442/.0241/.0119/.0007; sixers .1271/.0646/.0324/.0020;
  int/flags .0809/.0396/.0192/.0012; skew .0965/.0426/.0200/.0012;
  pairs .1191/.0471/.0213/.0012; sixerline/dsline .0301/.0182/.0094/.0006。
  q=2 で最も近い sixerline (.030), 最も遠い ds (.174); q=128 で全 < .003
  (max ds36 0.002076)。
- **Haar moments E[X^k], k=1..4**:
  lines [1,3,15,116]; ds [1,3,16,152]; tri [1,3,17,198];
  sixers [1,5,55,1345]; int/flags [1,8,173,10043]; skew [1,10,474,56546];
  pairs [2,32,2252,411921]; sixerline/dsline [1,26,3066,825516]。
  q=2 moments 1..4 も JSON; k=1,2 は K3070 と一致。
- 検証: coefficient sums = [1,0,0,0,0]; 24 q 非負・和 1; q=2 分布 = 36-orbit census;
  flags=int, sixerline=dsline。
- **DSH subagent dist-verifier**: PASS — all eight claimed items, no discrepancies;
  10/10 arrays sum, 2352 probabilities nonnegative, 240/240 sums, 240 TV,
  40 Haar moments, 40 q2 moments match; 1212/1212 leaf values; symmetry exact。

## 検証・数値

- **841 ゲート 0 失敗** (前回 838 + CFGDIST 3)、**518 テスト OK** (前回 515 + 3)。
- K3085 validation エラー 0。
- 新規 K: **K3085**。
- 新規 script: `config_point_distributions.py`,
  `verify_config_point_distributions.py`; 出力:
  `output/config_point_distributions.{json,log}`,
  `output/subagent_dist_verify_report.md`,
  `output/subagent_dist_verify_result.json`, `output/run_round11_checks.log`。
- opencode deepseek/muse は free usage limit 継続; 独立検証は DSH dist-verifier。

## 残る問い・次の方向

1. **分布の漸近展開**: TV(q) の q→∞ での rate (1/q? 1/q²?); P(X=0) の
   1/q 展開 (今回の zero_prob_coeffs で可能)。
2. **g=45 の担い手・g=20/40 cross-only** の Adams 解釈 (K3075/K3076 の続き)。
3. **他 18 F3 クラス・45 接平面/72 sixers 直接カウント** (K3072 拡張)。
4. E7/E8 signed rootct, Gassmann/分離能, zeta pullback。
5. twist/H¹, 他 35 クラス Aut, bounds 改善。

## ファイル

- `config_point_distributions.py`, `verify_config_point_distributions.py`
- `output/config_point_distributions.{json,log}`,
  `output/subagent_dist_verify_report.md`, `output/subagent_dist_verify_result.json`,
  `output/run_round11_checks.log`
- K: `research/knowledge/items/K3085-configuration-point-distributions.md`
