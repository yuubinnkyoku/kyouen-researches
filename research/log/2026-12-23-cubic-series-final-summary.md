# 立方曲面 64 体タワー / Frobenius gcd 構造シリーズ 最終総括 (2026-12-23)

対象: F2 上の滑らかな三次曲面 36 同型類の底変換タワー (q=2..2^64 他, 64 体) と
W(E6) の Frobenius クラス構造、および関連する rationality / twist / キャラクタ理論。
K 項目: K2977–K3038 (62 項目)。索引: `research/log/2026-12-23-cubic-tower-series-index.md`。

## 到達点

1. **64 体タワー** (K2977–K3002): F2 の 36 同型類を 64 体へ底変換し、Frobenius 類数・
   点/直線ヒスト・closure・bounds を確定。`output/tower_summary.json`。
2. **gcd(d,360) 型構造** (K3003–K3007):
   - class(g^d) は gcd(d,360) のみに依存し **24 型** (360 の約数)。
   - d=1..64 で 19 型、未出現 5 型を d=72,90,120,180,360 で実現 (K3004)。
   - 細分順序 = 360 の約数束 (46 covers, K3005); 合成は map_d∘map_e = map_{gcd(de,360)} の
     可換モノイド (K3007; units {1}, zero {360}, idempotents 8 個)。
3. **不変量表** (K3006) と **Aut** (K3000/K3006): n_blocks, n27, |Aut|;
   Aut_F(66880) = 25920 (d 偶数) / 720 (d 奇数) 全 d≥1。
4. **gcd 型不変量の一般論** (K3015, K3016): 直線数・trace 分布・任意のクラス関数が gcd 型;
   d=3..6 未カバー等の限界を明記。
5. **rationality** (K3009–K3014, K3017–K3019):
   - 「全 g で class(g^d) が gcd(d,|g|) のみに依存」⇔ G rational。
   - rational: S_n, W(B_n) n≤7, W(D_n) n≤7, F4, E6, E7 (全数計算), W(E8) (文献定理)。
   - 非 rational: H2=I2(5), H3, H4, A_n, D5, D7..D12。
   - H4 では gcd 型性が破れる (18 sigs vs τ(60)=12; d=1 vs 7, K3017); small groups 統計 (K3018)。
   - 用語訂正: 「指数」は最大位数だった (K3013); E8 char-poly サンプリングは vacuous → 撤回 (K3014)。
   - **W(E8) は文献 (MO 134581; Humphreys §8.10 引用) の定理「結晶的 Weyl 群は全て rational」で決着** (K3019)。
6. **twist 数** (K3020): Frobenius 類ごとの F_q 同型類数 (q=2..64)。
7. **mass 公式** (K3021): q=2 全 18 類で Σ1/|Aut_F2| = |C|P_C(2)/51840、全 mass 16=q⁴。
   **Aut_F2 位数分布** (K3027): rigid 形 181440 (56.25%) 等。
8. **W(E6) キャラクタ理論** (K3022–K3038):
   - t = 1 + χ₆ (反射表現; K3022); t_prefix = trace(g^k) 検証と FS indicator (K3023)。
   - χ_k (k≥2) は virtual (K3029) — K3023 の分解記述を撤回; χ₂ = 1 + χ₂₀ − ψ₁₅ (K3030)。
   - 27 直線置換キャラクタ π = 1 + χ₆ + χ₂₀ (K3025)。
   - sixers_fixed = 1 + χ₆ + χ₁₅' + χ₂₀ + χ₃₀ (K3026, K3034)。
   - abcd 係数から χ₁₅'=−a, χ₈₁=b, χ₃₀=f−π+a (K3034; K3031 から再採番)。
   - sign キャラクタ = C16..C25 で −1 (K3035); sign twist で新既約 7 個。
   - **完全既約キャラクタ表 (25 既約)** をキャラクタ環 closure で再構成 (K3036):
     degrees [1,1,6,6,10,15×4,20×3,24×2,30×2,60×3,64×2,80,81×2,90],
     Σd²=51840, Σd=892 (involutions), 正規直交。
   - 検証 (K3037): 行・列直交, FS indicator 全 1, sign-twist 対合 (固定 5 = deg 10,20,60,80,90)。
   - クラス構造定数 N_{ij}^k (25³=15625) が全て非負整数 (K3038)。
9. **訂正・再採番**: K3013, K3014, K3023→K3029, K3031→K3034 (別レーンとの K 番号衝突)。
10. **掃除**: __pycache__ 削除、disk 空き ~7.9GB 維持。

## 数値 (最終)

- ゲート: **793 ゲート 0 失敗** (`uv run --locked python run.py`, ~110 s)
- テスト: **472 テスト OK** (`uv run --locked python -m unittest test_sixer`, ~30 s)
- 知識 validation: common.validate エラー 0 (対象 K 項目)。
- 新規 K 項目: K2977–K3038 (62 項目)。新規ゲート 約 800。

## 残る未解決

- 他の 35 クラスの Aut (66880 のみ全 d で確定)。
- bounds 改善 (q≥128 は上下界のみ; 例 F63 11..30, F60 3..18 等)。
- twist/descent の群論的記述 (K3020 は数え上げのみ; H^1 記述は未)。
- 完全キャラクタ表の教科書表との照合。

## 注記

- サブエージェント (opencode CLI, deepseek v4.1 flash / muse ember) は free usage limit と
  PI_AI_ERROR のため序盤以降は lead 計算のみ。各 K 項目・ログに「subagent なし」を明記。
- W(E8) の rationality は web の二次情報に基づく (原典 Humphreys は未確認)。

---

## 追記 (2026-12-24, 新ゴール round 1 / 丸 304–309): zeta 関数方向への展開

新ゴールの最初のラウンドで、zeta 関数 / cyclotomic Weil 多項式の方向を開拓した。
K 項目 **K3054–K3061 (8 項目)** を追加 (K3053 は並行レーンの class-collapse 項目)。

- K3054: 25 類の χ_C=∏Φ_n、L_C (次数 7, cyclotomic, 使用位数 {1,2,3,4,5,6,8,9,12},
  lcm 360)、自己相反 L_C(u)=−det(g)u⁷L_C(1/u)、**25 個の L_C は相異なる**。
- K3055: zeta は Frobenius 類を決定; 36 F2 形は 18 zeta 型
  {1:7,2:8,3:1,4:1,6:1}; 最大 isospectral 族 C20 の 6 形 (明示式 6 個)。
- K3056: 点カウント t₁..t₄ で 25 類を分離 (t₁..t₃ は C5/C20 を分離せず);
  18 F2 類は t₁..t₃; 6 点カウントから Newton で χ_C 復元 36/36。
- K3057: 69 field×36 = 2484 行で 0 不一致; 直接数え上げは q=2..256 の 8 field/288 行、
  他 61 field/2196 行は formula-only の整合; q=2 直線は F2[t] 制限多項式で判定。
- K3058: 24 gcd 型の base-change collision table; 初合流 d 分布 (最大 90);
  630 ペア中 32 は q=2 で isospectral。
- K3059: M_k(q)=μ_k+Σc_{k,j}q^{-j}; M₁=1, M₂=2−q⁻³, M₃=4−3q⁻³+q⁻⁴;
  μ_k (k=0..10)=[1,1,2,4,10,27,83,281,1059,4400,20114]。
- K3060: #forms(C)=|PGL4(q)|·|C|P_C(q)/51840; q=2,3,4,5,7,8,16,32,64 で全 225 形数整数;
  total=|PGL4(q)|q⁴。
- K3061: 文献照合 (Swinnerton-Dyer 1967; Manin; Trepalin Table 3; Niblo–Plymen–Wright;
  Loughran–Trepalin; Das 2020; 原典は lead 未確認)。

検証: **803 ゲート 0 失敗 / 480 テスト OK**。opencode CLI の 2 subagent
(deepseek-v4.1-flash-free 独立計算 31 checks pass; muse-ember-1.1-free 文献・理論 411 行) が復活。
詳細: `research/log/2026-12-24-cubic-zeta-weil-polynomials.md`。
残る問い: odd q 直接点カウント、sixer/tritangent スキームの zeta、他 Weyl 群の collision、
trace モーメントの文献照合、twist/H¹。

---

## 追記 (2026-12-24, 新ゴール round 2 / 丸 312–315): W(E6) 置換スキームの zeta 関数

有限 W(E6)-集合 (27 lines / 72 sixers / 45 tritangent planes / 36 double sixes /
72 E6 roots) に zeta 関数を定義し、全 25 類の cycle type と分解を計算した
(K3062–K3064)。詳細: `research/log/2026-12-24-cubic-scheme-zeta-functions.md`。

- K3062: 27/72/45 の完全 cycle type; 有限スキーム zeta
  Z=∏(1−T^m)^{−c_m} = (−1)^{#orbits}∏Φ_d^{−e_d}; 分離能 **27:20 / 72:25 / 45:24**
  (72-sixer が全クラス分離; 27 衝突 4 群, 45 は C18/C19); 固定数は K3015/K3026/K2946 と一致。
- K3063: π27=1+χ6+χ20, π72=1+χ6+χ15'+χ20+χ30, **π45=1+χ20+χ24** (ATLAS index45 と一致);
  396 (class,n,scheme) 有理点数チェック 0 不一致; fixed counts 一致。
- K3064: **72 sixers ≅ 72 E6 roots** (root cycle type = sixer 25/25);
  **36 double sixes ≅ 36 ±root pairs** (25/25); π36=1+χ15'+χ20,
  π72=π36+χ6+χ30; double-six zeta は 24 型 (C5/C18), (36,45) で 25 類分離。
- 検証: **811 ゲート 0 失敗 / 488 テスト OK**; K3062–K3064 validation エラー 0。
  deepseek 独立再計算 (489 field checks 0 discrepancy) + muse 文献・批判レビュー
  (ATLAS index 27/36/45 照合, 符号 (−1)^{#orbits} の修正, present 制限 table) を反映。

---

## 追記 (2026-12-24, 新ゴール round 3 / 丸 316–318): 配置点数統計と Weyl 群 root cycle type

詳細: `research/log/2026-12-24-cubic-stats-and-weyl-root-separation.md`。

- K3065: 全 F_q 立方曲面の配置点数 X_S (27 lines,36 double sixes,45 tritangents,
  72 sixers) の形重み平均・2 次モーメント・trace 共分散。**平均 = 1, 1−q⁻¹, 1,
  1−q⁻¹+q⁻⁴**; E[X²] 各係数 (K3059 の trace moments の配置版)。Das 係数 a_j は
  ±既約キャラクタ (a1=−χ15(8), a2=χ81(23), a3=−χ15(6)−χ80(21)−χ90(24),
  a4=χ10(4)+χ30(14)+χ30(15)+χ80(21)) で、共有成分から平均が説明できる。
  形重み (stack) 平均であり、q=2 の同型類一様平均 (16/9,13/9,9/4,11/6) とは異なる。
- K3066: signed root cycle type vs reflection charpoly (A4,A5,B4,B5,B6,D4,D5,D6,
  E6)。**signed rootct は全 8 群で charpoly を refine** (A4,A5,D4 は一致);
  分離は A4,A5,D5,E6 が全類、B4 20→17, B5 36→32, B6 65→56, D4 13→9, D6 37→32
  は衝突残留。root-line ct ははるかに粗く cross-cut。E6 は signed (72 sixers) 25/25、
  line (36 double sixes) 24。**初版 (丸316) は canon で ± を同一視し root-line を
  計算していた (muse が指摘; 丸318 で修正)**。F4 (25/17/18/12), G2 (6/5/5/3; line は muse 5→f4-g2-checker 訂正) は
  muse 計算。
- 検証: **817 ゲート 0 失敗 / 494 テスト OK**; K3065–K3066 validation エラー 0。
  subagent: muse round3 review (21.6KB; Das 係数分解, canon 欠陥指摘, F4/G2,
  Carter 文献), deepseek 独立検証 (完了: K3065 全一致; K3066 E6 flag の誤りを指摘 →
 丸 320 で修正; D4/Carter check)。

---

## 追記 (2026-12-24, 新ゴール round 4 / 丸 322–324): W(E6) 自然集合 10 種の分離能 census

詳細: `research/log/2026-12-24-we6-set-separation-census.md`。

- K3069: 27 lines,36 double sixes,45 tritangent planes,72 sixers,135 intersecting pairs,
  216 skew pairs,351 all pairs,135 line-in-plane flags,432 sixer-line flags,
  432 DS-line flags の cycle type を全 25 類で計算。
  distinct 数 = 20,24,24,**25**,23,23,20,23,20,20 → **単独で全類分離するのは 72 sixers のみ**;
  45 対中 24 対が分離。**135 flags ≅ 135 int pairs** ((l∈P={l,m,n})↦{m,n})、
  **432 sixer-line ≅ 432 DS-line**、351 pairs=135⊔216。
  π135=1+6(3)+2·20(11)+24(13)+64(20), π216=1+6(3)+15(8)+2·20(11)+30(15)+60(17)+64(20),
  π351, π432 の分解を確定; 有限スキーム zeta も保存。
- 検証: **820 ゲート 0 失敗 / 497 テスト OK**; K3069 validation エラー 0。
- opencode free 枠: round4 は deepseek/muse が "Free usage limit reached" で途中終了;
  代替として `opencode/flint-v1.1-free` に独立検証を依頼したが完全再計算は未完 (部分確認のみ)。

---

## 追記 (2026-12-24, 新ゴール round 5 / 丸 326–328): 10 集合の配置点数統計・共分散と round4 検証完了

詳細: `research/log/2026-12-24-cubic-config-stats10-and-verifications.md`。

- K3070: 10 自然集合の X_S について、平均・2 次モーメント・E[tX]・全 55 対の
  E[X_S X_T] を厳密計算。平均は全て閉形式 (lines 1, ds 1−q⁻¹, tri 1,
  sixers 1−q⁻¹+q⁻⁴, int 1, skew 1−q⁻¹+q⁻⁴, pairs 2−q⁻¹+q⁻⁴, flags 1,
  sixerline/dsline 1−q⁻¹+q⁻²−q⁻³+2q⁻⁴)。**Haar 共分散は全 55 対で非負、
  Haar 相関は全て正 (min 1/(2√2) ≈ 0.354 at tri–sixers)**; flags–int と
  sixerline–dsline は相関 1; int–pairs = 13/14。q=2 の stack vs uniform 平均も。
- **round4 census 独立検証完了** (DSH subagent census-verifier): 250/250 cycle types、
  distinct/collision/pair separation、char 分解、同変同型 (全 51840 元) すべて confirmed。
  caveat: census JSON の zeta 文字列は 6 incidence schemes のみ; 4 primary sets は
  companion outputs (K3069 修正済み)。
- **F4/G2 独立検証** (DSH subagent f4-g2-checker): F4 17/18/12 confirmed;
  **G2 line rootct は 5→3 に訂正** (muse の誤り; K3066 修正済み)。
- 検証: **823 ゲート 0 失敗 / 500 テスト OK**; K3066/K3069/K3070 validation エラー 0。
- opencode deepseek/muse は round 5 も free usage limit; DSH subagent が検証を担当。

---

## 追記 (2026-12-24, 新ゴール round 6 / 丸 328–330): q=3 直接幾何検証と K3070 独立検証

詳細: `research/log/2026-12-24-oddq-direct-check-and-stats10-verification.md`。

- K3072: F3 上 explicit smooth 立方曲面 4 例 (classes C4,C9,C5,C10) で
  N_3,N_9,N_27,N_81 を直接再計算し t_d=tr(g^d|NS) と一致; F3 有理直線数
  (3,0,1,0) が π27(C)=1+χ6+χ20 と一致; F9 有理直線数 (3,0,7,0) が π27(C²) と一致。
  odd characteristic での zeta/L 予言の具体曲面上の直接確認。
  (K3071 は他レーンが取得 → 本項目は K3072 に再採番。)
- DSH stats10-verifier: K3070 を 65/65 checks で独立確認 (24 q・q=2 orbit・Haar 55 対)。
  **追加**: 有限 q でも全 55 共分散 >0・全相関 >0 (min cov 5/16 at q=2 ds–tri;
  min corr ≈0.218404 at q=3 tri–sixers)。
- 検証: **826 ゲート 0 失敗 / 503 テスト OK**; K3070/K3072 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 7 / 丸 330–332): base-change autocorrelation と rational classes

詳細: `research/log/2026-12-24-base-change-autocorrelation.md`。

- K3073: 10 自然集合 × d=2..12 の M_d(S)=E[π_S(C^d)] と
  A_d(S)=E[π_S(C)π_S(C^d)] を厳密計算。W(E6) は全既約指標が整数 (rational classes),
  exponent 360; **gcd(d,30)=1 (d=7,11) で power map が全 25 類を固定** → corr=1。
  **負相関 9 ケース**: d=5 の tri45/int135/flags135/pairs351、d=9 の
  lines27/int135/flags135/pairs351、d=10 の tri45; d=9 ds36・tri45 は corr=0
  (110 cases: 99 pos, 2 zero, 9 neg)。d=5 非固定類は C15,C25 のみ;
  tri45/int135/flags はそこでの π=0 のため A_5=E[X²] だが Cov<0 (M_5>1)。
  q=2 でも負符号を確認。
- DSH bc-verifier: all_ok True, 47/47 checks, 220 coefficient arrays 一致;
  「非負 101」のうち 2 zero を指摘 → K3073 修正済み。
- 検証: **829 ゲート 0 失敗 / 506 テスト OK**; K3073 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 8 / 丸 332–334): base-change cross-scheme correlations

詳細: `research/log/2026-12-24-base-change-cross-correlations.md`。

- K3074: K3073 の same-scheme を全 100 順序対 (S,T) に拡張、d=2..12 の
  A_d(S,T)=E[π_S(C)π_T(C^d)] を計算 (1100 cells)。**993 pos / 14 zero / 93 neg**;
  負相関は **d=5 (38), d=9 (45), d=10 (10)** のみ。d=5 は tri45/int135/flags135 が
  全列負・pairs351 が 8 列; d=9 は lines27 全列・ds36 8 列など; d=10 は tri45 全列。
  最負は d=5 tri45→sixers72 **−0.2869**。d=7,11 は K3070 Haar 相関と一致。
- DSH bc-cross-verifier: verdict PASS (all seven facts), failed_checks []。
- 検証: **832 ゲート 0 失敗 / 509 テスト OK**; K3074 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 9 / 丸 334–336): Adams power-map operators と負相関の起源

詳細: `research/log/2026-12-24-adams-power-map-and-negative-covariance.md`。

- K3075: T_d f(C)=f(C^d) の類関数作用素 (d=2..12)。image/rank
  {2:11,3:13,4:7,5:23,6:6,7:25,8:6,9:12,10:10,11:25,12:4}; 既約基底の
  整数行列 A_d は A_eA_d=A_{de} (de≤12), rank A_d=image。
  **T_d π_S の既約分解 n_d(S) は負係数を持つ**: d=5 は全 10 集合で 4 個ずつ、
  担い手は row12,13 (χ24×2), row19,20 (χ64×2)、最小 −31,−55,−55,−29。
  **Cov_d(S,T)=Σ_{j≠triv} m_1(S)_j n_d(T)_j** が全 1100 対で厳密成立;
  最負相関 d=5 tri45→sixers72 は χ20(+1)+χ24(−10)=−9。
  d=2 は負係数 74 個でも全 100 対正相関 (min 0.3288) → dot product の符号が本質。
- DSH adams-verifier: CONFIRMED (all seven claims, 0 mismatch; 12 A_eA_d pairs;
  1100 cov, 110 means)。最負共分散は −52 (tri45→sixerline/dsline) と追記。
- 検証: **835 ゲート 0 失敗 / 512 テスト OK**; K3075 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 10 / 丸 336–338): base-change 相関の gcd-divisor 分類

詳細: `research/log/2026-12-24-gcd-divisor-base-change-classification.md`。

- K3076: W(E6) は rational classes / exponent 360 ⇒ C^d=C^{gcd(d,360)}。24 divisors
  g について same/cross 相関の符号を分類。
  **負の same は g∈{5,9,10,15,18,45,90} のみ**、**負の cross は
  g∈{5,9,10,15,18,20,40,45,90} のみ**; **g=20,40 は cross のみ負 (各6 cells)**。
  **g=45 が最負** (same −0.250, cross −0.2949 at tri45→sixerline432);
  g=360 は cross cov 全 0; g=1,2,3,4,6,8,12,24,30,60,120 は全て正。
  K3073/K3074 の d=2..12 と完全整合。
- 検証: **838 ゲート 0 失敗 / 515 テスト OK**; K3076 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 11 / 丸 338–340): 配置点数の完全分布

詳細: `research/log/2026-12-24-configuration-point-distributions.md`。

- K3085: 10 自然集合の X_S の全値確率 P(X_S=k;q) を u=1/q の 4 次多項式で厳密計算。
  (当初 K3077 → 他レーン K3077/K3078 と衝突し K3079 → さらに他レーン K3079 と
  衝突し K3085 に再採番。)
  support 9,10,12,7,12,9,11,12,8,8。**P(X=0)** q=2 vs Haar (例 sixers 9079/11520 vs
  34469/51840; lines 19/45 vs 371/810; sixerline 4787/5760 vs 43049/51840)。
  **TV to Haar**: q=2 で .030 (sixerline) 〜 .174 (ds); q=128 で全 < .003
  (max ds36 .002076)。Haar moments E[X³],E[X⁴] を全 10 集合で算出 (例 sixers
  55,1345; int 173,10043; sixerline 3066,825516)。
- DSH dist-verifier: PASS — all eight items; 2352 probs nonnegative; 240/240 sums;
  240 TV, 40 Haar + 40 q2 moments; 1212/1212 leaf values; symmetry exact。
- 検証: **841 ゲート 0 失敗 / 518 テスト OK**; K3085 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 12 / 丸 342–344): incidence operators の rank と整数 spectrum

詳細: `research/log/2026-12-24-incidence-operators-spectra.md`。

- K3086: 11 個の W-同変 incidence/overlap 演算子について rank と A=M^TM の
  整数スペクトルを trace powers で検証。
  **rank21 maps は image = 1 ⊕ χ20**: L→P 15¹,6²⁰; L→DS 192¹,12²⁰;
  S→P overlap 1440¹,36²⁰; P→DS overlap 2880¹,72²⁰; F135→P 75¹,30²⁰;
  SF432→P 240¹,96²⁰。S→L 96¹,36⁶,6²⁰ (full27); I135→P 3⁴⁵;
  F135→L 5²⁷; SF432→L 16²⁷; SF432→S 6⁷²。
- 検証: **844 ゲート 0 失敗 / 521 テスト OK**; K3086 validation エラー 0。
  DSH incidence-verifier: PASS (no discrepancies; exact ranks/traces/equivariance;
  14/14 structural cross-checks)。

---

## 追記 (2026-12-24, 新ゴール round 13 / 丸 344–346): incidence operators の Smith normal form と torsion

詳細: `research/log/2026-12-24-incidence-snf-cokernel-torsion.md`。

- K3087: K3086 の 11 maps の整数 SNF。**非自明 torsion は 4 maps のみ**:
  L→DS `(Z/2)^14⊕Z/4`; S→L `(Z/3)^5⊕Z/18`; S→P 同 torsion (+free Z^24);
  P→DS `(Z/2)^15⊕(Z/6)^5⊕Z/36`。他 7 maps は invariant factors 1 (torsion-free)。
  同じ rank21/image 1+χ20 でも L→P torsion-free・L→DS 2-torsion。
- 検証: **847 ゲート 0 失敗 / 524 テスト OK**; K3087 validation エラー 0。
  DSH snf-verifier: PASS (206/206; sympy independent; unimodular SMT checks)。

---

## 追記 (2026-12-24, 新ゴール round 14 / 丸 348–350): TV 漸近展開と modular ranks

詳細: `research/log/2026-12-24-tv-asymptotics-and-modular-ranks.md`。

- K3088: K3085 の分布から **TV_S(q)=D1/q+D2/q²+D3/q³+D4/q⁴** が全 24 q (2..128) で
  厳密一致。D1: lines 1/16, ds 229/864, tri 79/864, sixers 895/3456,
  int/flags 43/288, skew 511/3456, pairs 5/32, sixerline 259/3456;
  D2..D4 も表。**q に依らない値** = skew X=1, pairs X=6。
- K3087 addendum: rank mod p (2,3,5,7,11,13) を計算; P→DS overlap は全エントリ偶数
  (mod2 rank0); rank drop = p で割れる invariant factors 数 が全 11 maps で一致。
- 検証: **851 ゲート 0 失敗 / 528 テスト OK**; K3087/K3088 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 15 / 丸 350–352): 25×10 fingerprint matrix の rank/SNF

詳細: `research/log/2026-12-24-character-fingerprint-matrix.md`。

- K3089: π_S(C) の 25×10 matrix は **rank7**, SNF **[1⁵,2²]**, cokernel torsion
  **(Z/2)²**。独立な整数関係はちょうど 3 本 (pairs=int+skew, flags=int,
  dsline=sixerline)。7-column basis も SNF 1⁵2²; 重複度行列は rank7, SNF 1⁷。
  rank mod2=5, mod3/5/7/11/13=7。10 irreps が現れるが span は 7 次元。
- 検証: **854 ゲート 0 失敗 / 531 テスト OK**; K3089 validation エラー 0。
  DSH fingerprint-verifier: CONFIRM (all 5 claims; sympy independent)。

---

## 追記 (2026-12-24, 新ゴール round 16 / 丸 352–354): fingerprint lattice の parity と saturation

詳細: `research/log/2026-12-24-fingerprint-lattice-parity-saturation.md`。

- K3090: rank_F2(M)=5; all-even columns は sixers72/sixerline432/dsline432;
  mod2-only 関係 sixers72≡0, sixerline432≡0 が (Z/2)² torsion の源。
  w1=π_sixers/2, w2=π_sixerline/2 が明示的 torsion generators
  (B 座標で 1/2 のみ); saturated basis は (lines,ds,tri,int,skew,
  sixers/2, sixerline/2) で SNF 1⁷、index4。
- 検証: **857 ゲート 0 失敗 / 534 テスト OK**; K3090 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 17 / 丸 354–356): W(E6) 指標表の mod p rank と parity

詳細: `research/log/2026-12-24-char-table-modular-ranks.md`。

- K3091: 25×25 指標表の rank_Fp: p=2:6, p=3:12, p=5:23, p≥7:25
  = **p-regular classes 数** (Brauer 理論の直接確認); nullity 19,13,2,0,0,0。
  全固定点数が p で割れる scheme は p=2 で sixers72/sixerline432/dsline432 のみ
  (K3090), p=3,5 では無し。multiplicity vector mod p ∈ left nullspace ⟺ all div p
  を 10 schemes×6 primes で確認。
- 検証: **860 ゲート 0 失敗 / 537 テスト OK**; K3091 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 18 / 丸 356–358): mod-p fixed-point congruence と p-regular part

詳細: `research/log/2026-12-24-modp-fixed-point-congruence.md`。

- K3092: 任意の permutation character で **π_S(g)≡π_S(g_{p'}) mod p** を示し、
  10 集合×25 類×p=2,3,5,7,11,13 で例外 0。mod-p fingerprint row は p-regular
  part のみに依存: fibers 6,12,23,25,25,25; distinct rows 6,11,22,24,24,24;
  p-regular collisions: p3 {C3,C4}, p5/7/11/13 {C12,C13}。
  **Z 上 fixed-count rows は 24 値 (C12=C13)** だが cycle type は 25 類分離
  (sixers ct が C12/C13 を区別); fingerprint 分離能と cycle-type 分離能の区別。
- 検証: **863 ゲート 0 失敗 / 540 テスト OK**; K3092 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 19 / 丸 358–360): C12/C13 separation gap

詳細: `research/log/2026-12-24-c12-c13-separation-gap.md`。

- K3093: π_S(C12)=π_S(C13) 全 10 schemes (tri45=1, 他0) だが **全 10 schemes の
  cycle type は C12≠C13** (sixers [6¹²] vs [12⁶] 等) → cycle-type 分離 25/25 は
  fixed-count 分離 24/25 より強い。δ_i=χ_i(C12)−χ_i(C13) は gcd2・18/25 非零・
  全 10 multiplicity vector と直交 (dim18 orth complement)。対照: C3/C4 mod3
  collision は π 差12 (ds,tri,int,pairs,flags)・column gcd4 (not3)。
- 検証: **866 ゲート 0 失敗 / 543 テスト OK**; K3093 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 20 / 丸 360–362): k-subset schemes

詳細: `research/log/2026-12-24-subset-scheme-separation.md`。

- K3094: k-subset fixed count F_{S,k}(C)=[t^k]∏(1+t^L); k=1=basic π_S (24 distinct)。
  basic+F_{S,k} が 25 類分離 ⟺ F_k(C12)≠F_k(C13); min k = lines6, ds3, tri2,
  sixers6, int3, skew6, pairs3, flags3, sixerline6, dsline6 (tri k2:4vs0;
  sixers k6:12vs0; int k3:5vs1)。全 k union = cycle-type 分離能
  (20,24,24,25,23,23,20,23,20,20; sixers のみ25)。power set 2^{#cycles} も
  C12/C13 分離 (distinct 9..23)。
- 検証: **869 ゲート 0 失敗 / 546 テスト OK**; K3094 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 21 / 丸 362–364): W(E6) 指標表の SNF

詳細: `research/log/2026-12-24-character-table-snf.md`。

- K3095: 25×25 character table の整数 SNF invariant factors
  **[1⁶,2⁶,6⁴,12²,24³,72,144,720,51840]**; **|det|=2⁴¹3¹⁹5²**;
  最大 invariant = |W(E6)|=51840。p-divisible 数 = K3091 の nullity (19,13,2,0)。
  transpose も同じ SNF。
- 検証: **872 ゲート 0 失敗 / 549 テスト OK**; K3095 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 22 / 丸 364–366): permutation-character lattice の discriminant 37

詳細: `research/log/2026-12-24-permutation-character-lattice-discriminant-37.md`。

- K3096: H=mᵀm (10 π_S の character inner product Gram) は rank7, **SNF [1⁶,37]**,
  discriminant **37** (37∤|W(E6)|); basis Gram det37; C(10,7)=120 中 10 bases・
  110 dependent; 7×7 minors 370個 ±1, 二乗和 370=10·37; trace124。
- 検証: **875 ゲート 0 失敗 / 552 テスト OK**; K3096 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 23 / 丸 366–368): W(E6) representation ring

詳細: `research/log/2026-12-24-representation-ring-tensor-sym-alt.md`。

- K3097: 全 25 既約 **FS=+1**; tensor table 325対 (nonzero3352);
  **既約 tensor product 51対 = 49 tautological + 2 non-trivial (χ6⊗χ10=χ60)**;
  χ6²=1+15+20, Sym²6=1+20, Λ²6=15; Sym²/Λ² 全25計算。
- 検証: **878 ゲート 0 失敗 / 555 テスト OK**; K3097 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 24 / 丸 368–370): explicit 37-torsion generator

詳細: `research/log/2026-12-24-explicit-37-torsion-generator.md`。

- K3098: g=[10,10,10,10,15,14,29,15,18,18] (primitive); w=[94,79,55,−42,−16,1,0,0,1,0]
  で **H w=37g**; rank_F37(H)=6, rank_F37([H|g])=7 ⇒ g∉im(H);
  SNF [1⁶,37] より [g] が coker(H)_tors=Z/37 を生成。g は scheme 関係を満たす。
- 検証: **881 ゲート 0 失敗 / 558 テスト OK**; K3098 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 25 / 丸 370–372): 120 k-subset scheme characters の格子

詳細: `research/log/2026-12-24-subset-scheme-lattice.md`。

- K3100: 120 個の F_{S,k} を 25 既約に分解 → **rank25**, **SNF [1²⁴,2]**
  (Z^25 の index2 部分格子; rank mod2=24); 唯一の mod2 relation は 17 irreps;
  basic 7-dim span に入るのは 120 中 11 個のみ (k=1 の 10 basic + lines27 k=2
  = pairs351)。
- 検証: **884 ゲート 0 失敗 / 561 テスト OK**; K3100 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 26 / 丸 372–374): multiset schemes と index-2 格子

詳細: `research/log/2026-12-24-multiset-scheme-lattice.md`。

- K3101: 120 multiset characters も **rank25, SNF [1²⁴,2]**; 唯一の mod2 relation は
  subset schemes と同一の R (17 irreps); basic span 11 個も同一。両者同じ格子
  L={v: Σ_{i∈R}v_i≡0 mod2}; e_2 (6次元既約) が 2-torsion generator。
- 検証: **887 ゲート 0 失敗 / 564 テスト OK**; K3101 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 27 / 丸 374–376): R は character table の mod2 relation

詳細: `research/log/2026-12-24-r-mod2-character-relation.md`。

- K3102: index2 parity 集合 R (17 irreps) は **Σ_{i∈R} χ_i(C)≡0 mod2 (全25類)**
  を満たす character table の mod2 left nullspace (dim19) の元。
  complement 8 irreps {0,1,9,18,19,20,22,23}。
- 検証: **890 ゲート 0 失敗 / 567 テスト OK**; K3102 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 28 / 丸 376–378): ordered-tuple schemes の格子

詳細: `research/log/2026-12-24-ordered-tuple-scheme-lattice.md`。

- K3103: `π^k` (all ordered k-tuples) と `(π)_k` (distinct ordered k-tuples) は
  同じ **rank23, SNF [1²¹,3,30], index90** の格子を生成; support all25;
  rank mod p 22,21,22,23,23。subset/multiset の rank25/index2 と対照。
- 検証: **893 ゲート 0 失敗 / 570 テスト OK**; K3103 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 29 / 丸 378–380): 全 exterior/symmetric power schemes

詳細: `research/log/2026-12-24-full-exterior-symmetric-lattice.md`。

- K3104: 全 k=1..|S| (各1881 chars) の exterior/ symmetric powers も **rank25,
  SNF [1²⁴,2]** の同じ index2 格子 (R-parity) のまま; 高次の exterior/symmetric
  power は 2-torsion を消さない。ordered tensor (rank23/index90) と対照。
- 検証: **896 ゲート 0 失敗 / 573 テスト OK**; K3104 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 30 / 丸 380–382): ordered-tuple lattice の直交補空間

詳細: `research/log/2026-12-24-ordered-tuple-orthogonal-complement.md`。

- K3105: rank23 ordered-tuple lattice L_ord の直交補空間 W は dim2; 整数 basis
  v1 (support9), v2 (support21) が primitive; **Gram [[9,9],[9,30]], det=189=3³·7**。
  全 120 π^k・全 120 (π)_k・basic 10 π_S に直交。
- 検証: **899 ゲート 0 失敗 / 576 テスト OK**; K3105 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 31 / 丸 382–384): Hecke algebra 次元 848

詳細: `research/log/2026-12-24-hecke-algebra-dimension.md`。

- K3106: V=⊕_{10 sets} C[S] (dim1881) の既約分解の重複度
  M_i=[11,11,2,6,20,4,7,4,9,2] (10 irreps; Σ=76);
  **dim End_W(V)=ΣM_i²=848** = Gram H の全 entries の和; center dim10。
- 検証: **902 ゲート 0 失敗 / 579 テスト OK**; K3106 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 32 / 丸 384–386): V の isotypic decomposition と center

詳細: `research/log/2026-12-24-isotypic-decomposition-center.md`。

- K3107: isotypic 次元 M_i d_i=[11,66,30,90,400,96,210,240,576,162] (sum1881);
  center dim10 (idempotent rank = isotypic dim); M_1=11 = V 上の W-orbit 数
  (pairs351 のみ2 orbits, 他9 sets transitive)。
- 検証: **905 ゲート 0 失敗 / 582 テスト OK**; K3107 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 33 / 丸 386–388): trace が説明する分散 (η²)

詳細: `research/log/2026-12-24-trace-conditional-variance.md`。

- K3110: E[X_S|t] の相関比 η²: Haar .313–.885, q=2 .412–.967;
  sixerline/dsline 最大 (.885/.967), ds36 最小; 線形 R² はずっと小さい
  (ds/tri Haar 0)。trace との関係は強く非線形。
- 検証: **908 ゲート 0 失敗 / 585 テスト OK**; K3110 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 34 / 丸 388–390): reflection representation の λ-ring

詳細: `research/log/2026-12-24-reflection-lambda-ring.md`。

- K3112: **true reflection V=χ6(row3)** の Λ^k V (k=1..6) は全て既約
  (rows [3,6,9,5,2,0] = χ6,χ15,χ20,χ15',χ6',sign); Sym^k V (k=1..6) 分解
  (Sym²=1+χ20 等); 27 lines = V+Sym²V = 1+χ6(row3)+χ20(row11)。
  (初版は誤って row2=sign⊗row3 を使用; hecke-verifier 指摘で row3 修正。
  row2 の odd power は sign twist で rows [2,6,9,5,3,0]。)
- 検証: **911 ゲート 0 失敗 / 588 テスト OK** (row3 修正後も同数; tests OK);
  K3112 validation エラー 0 + hecke-verifier による独立検証 (下記)。

---

## 追記 (2026-12-24, 新ゴール round 35 / 丸 390–392): End_W(V) の中心 idempotents

詳細: `research/log/2026-12-24-central-idempotents-hecke.md`。

- K3113: 全25類 real; 10 既約の e_i=(d_i/|W|)Σ_C|C|χ_i(C)C の class-sum 係数を
  exact rational で保存; support projector 和・character orthogonality・
  rank=M_i d_i を検証。
- 検証: **914 ゲート 0 失敗 / 591 テスト OK**; K3113 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 36 / 丸 392–394): order vs trace 条件付き分散

詳細: `research/log/2026-12-24-order-vs-trace-conditional-variance.md`。

- K3115: Haar で order が trace を上回るのは ds36/tri45 のみ; q=2 では
  ds/tri/int/flags の4つ; joint (trace,order) は21 buckets, η²_joint≥both。
- 検証: **917 ゲート 0 失敗 / 594 テスト OK**; K3115 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 37 / 丸 394–396): Z(C[W]) → End_W(V) の kernel/image

詳細: `research/log/2026-12-24-center-map-kernel-image.md`。

- K3116: center dim25 = image10 + kernel15; absent 15 irreps rows
  [0,2,4,5,7,9,10,12,14,16,18,19,21,22,24]; e_ker=1−e_support の class-sum 係数;
  V 上 rank は present M_i d_i, absent0。
- 検証: **920 ゲート 0 失敗 / 597 テスト OK**; K3116 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 38 / 丸 396–398): reflection V の Schur functors

詳細: `research/log/2026-12-24-reflection-schur-functors.md`。

- K3117: true reflection row3 の S_λ(V), λ⊢n=2,3,4;
  S_(2,1)=χ6(row3)+χ64(row20) (dim70), S_(2,2)=1+χ20+χ24+χ60
  (dim105), S_(3,1)=χ15+χ20+χ30+χ64+χ81 (dim210), S_(2,1,1)=χ15+χ90 (dim105)。
  dims は hook-content formula と一致。K3112 の row3 修正に合わせて n=3 の
  odd-|λ| Schur functors を再計算 (row2 版は sign twist)。
- 検証: **923 ゲート 0 失敗 / 600 テスト OK**; K3117 validation エラー 0。
  (round38 の hecke-verifier が K3112 row2→row3 の訂正を指摘; 修正後 923/600;
  K3113/K3116 CONFIRM; 詳細は `2026-12-24-reflection-lambda-ring.md` 等)

---

## 追記 (2026-12-24, 新ゴール round 39 / 丸 398–400): v1,v2 の Fourier 像

詳細: `research/log/2026-12-24-orthogonal-complement-class-functions.md`。

- K3118: v1 ↦ −9δ_C14; v2 ↦ −36δ_C12+6δ_C13−9δ_C14; W は {C14} と {C12,C13}
  の2方向; C14 は全 π=0, C12/C13 は同一行; |C12|=720,|C13|=4320, 720·36=4320·6。
- 検証: **926 ゲート 0 失敗 / 603 テスト OK**; K3118 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 40 / 丸 400–402): ordered-tuple span の特徴付け

詳細: `research/log/2026-12-24-ordered-tuple-span-characterization.md`。

- K3119: `span_R{π^k,(π)_k} = {f: f(C14)=0 かつ f(C12)=f(C13)}` (rank23, codim2);
  saturation basis 22 e_C + e_C12+e_C13; index90。
- 検証: **929 ゲート 0 失敗 / 606 テスト OK**; K3119 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 41 / 丸 402–404): C12,C13,C14 が不可視な理由

詳細: `research/log/2026-12-24-invisible-classes-signature.md`。

- K3120: C14 は唯一の all-zero fixed-count row; C12,C13 は唯一の重複 row pair。
  ordered-tuple chars は row のみの関数なので C14 無視・C12/C13 不区別;
  subset は tri45 k=2 (4 vs0)・k=3 (C14=3) で分離。
- 検証: **932 ゲート 0 失敗 / 609 テスト OK**; K3120 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 42 / 丸 404–406): 高次 cumulants の正値性

詳細: `research/log/2026-12-24-higher-cumulants-positivity.md`。

- K3121: single κ3,κ4 (Haar/q2) 全て正; 全220 mixed third cumulants が
  Haar・q2 両方で厳密に正 (zeros/negatives 0)。
- 検証: **935 ゲート 0 失敗 / 612 テスト OK**; K3121 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 43 / 丸 406–408): C12,C13,C14 = Coxeter / Coxeter² / regular order9

詳細: `research/log/2026-12-24-c12-c13-c14-coxeter-regular.md`。

- K3122: true reflection V=row3 の charpoly: C13=Φ3Φ12 (Coxeter; order12),
  C12=Φ3Φ6² (C13²=C12; Coxeter²; order6), C14=Φ9=t⁶+t³+1 (regular order9;
  C14³=C11, C14⁹=1)。
- 検証: **938 ゲート 0 失敗 / 615 テスト OK**; K3122 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 44 / 丸 408–410): mixed fourth cumulants の全正値性

詳細: `research/log/2026-12-24-mixed-fourth-cumulants.md`。

- K3123: 全715 mixed fourth cumulants が Haar・q2 両方で厳密に正
  (Haar min57/max811530; q2 min1561/256, max3248251/128); 1–4次 joint cumulants 全正。
- 検証: **941 ゲート 0 失敗 / 618 テスト OK**; K3123 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 45 / 丸 410–412): Coxeter / regular9 の作用プロファイル

詳細: `research/log/2026-12-24-coxeter-action-profiles.md`。

- K3124: C13=Coxeter orbit数 [3,4,7,6,13,18,31,13,36,36]; C12=Coxeter²
  [5,8,13,12,25,36,61,25,72,72]; **C14=regular9 は tri45 以外 free (全cycle長9)**,
  tri45 のみ 9⁴3³; C13/C14 は lines/ds/tri で同じ orbit 数。
- 検証: **944 ゲート 0 失敗 / 621 テスト OK**; K3124 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 46 / 丸 412–414): Coxeter/regular9 の Burnside 検算

詳細: `research/log/2026-12-24-coxeter-burnside-checks.md`。

- K3125: C13/C12/C14 の全 power の固定点数表を計算し、Burnside 平均が
  K3124 orbit 数と全 30 cases で一致。C13 lines fixed powers [27,0,0,3,0,0,3,0,0,3,0,0]。
  row3-verifier に K3112 他再検証を依頼中。
- 検証: **947 ゲート 0 失敗 / 624 テスト OK**; K3125 validation エラー 0。
  row3-verifier partial: K3112/K3117 CONFIRM; then failed before K3118-K3124
  (partial results `subagent_row3_*`; note 参照)。

---

## 追記 (2026-12-24, 新ゴール round 47 / 丸 414–416): Coxeter 固定平面と regular9 の 3-cycles

詳細: `research/log/2026-12-24-coxeter-fixed-plane-geometry.md`。

- K3128: C13 は唯一の tritangent plane を固定し line は固定せず;
  lines [12,12,3] の唯一の3-cycle がその平面の3線。C12 も同じ平面。
  C14 は平面/line 固定せず; tri45 [9⁴,3³] の9点は C14³=C11 (tri45=9) の固定点。
- 検証: **950 ゲート 0 失敗 / 627 テスト OK**; K3128 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 48 / 丸 416–418): explicit Coxeter element と固定 plane

詳細: `research/log/2026-12-24-explicit-coxeter-element-fixed-plane.md`。

- K3129: e6 generators の random product p (order12, lines [12,12,3]) が
  **唯一の固定 plane index41 (lines [9,14,15])** を持ち、その3線=唯一の3-cycle;
  p² (C12) も同じ plane; q (order9 regular) は fixed plane 0, q³ が9 planes 固定。
- 検証: **953 ゲート 0 失敗 / 630 テスト OK**; K3129 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 49 / 丸 418–420): tritangent plane 固定点の二重数え上げ

詳細: `research/log/2026-12-24-tritangent-plane-incidence.md`。

- K3130: W は45 planes に推移的; pairs |C|f_C は45で割れ、C13=96/plane, C12=16,
  C11=16, C14=0; Burnside Σ=51840; 固定 plane を持つ類20。
- 検証: **956 ゲート 0 失敗 / 633 テスト OK**; K3130 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 49 追加 / 丸 420–422): tritangent plane graph は SRG(45,12,3,3)

詳細: `research/log/2026-12-24-tritangent-plane-graph.md`。

- K3131: 45 planes の line 共有 graph: 各 line は5 planes; degree12; λ=μ=3;
  A²=9I+3J; edges/triangles=270; trace 0,540,1620; spectrum 12¹3²⁰(−3)²⁴;
  GQ(4,2) point graph。
- 検証: **959 ゲート 0 失敗 / 636 テスト OK**; K3131 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 50 / 丸 422–424): plane41 の局所・距離2部分グラフ

詳細: `research/log/2026-12-24-gq-local-subconstituent.md`。

- K3132: local graph = 3 個の K4 (line9/14/15 の groups); distance2 = 32 vertices,
  9-regular, 144 edges, 288 triangles, common dist {0:16,2:288,3:192}。
  K3131 の GQ 表記を GQ(4,2) に訂正。
- 検証: **962 ゲート 0 失敗 / 639 テスト OK**; K3132 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 51 / 丸 424–426): tritangent graph は distance-transitive (rank 3)

詳細: `research/log/2026-12-24-tritangent-distance-transitive.md`。

- K3137: W(E6) 51840 を列挙、plane41 stabilizer 1152; orbits {1,12,32};
  N=12, distance2=32 に推移的; rank3; intersection array {12,8;1,3}。
- 検証: **965 ゲート 0 失敗 / 642 テスト OK**; K3137 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 52 / 丸 426–428): plane41 stabilizer H≅W(F4), K≅W(D4)

詳細: `research/log/2026-12-24-plane-stabilizer-wf4.md`。

- K3140: H order1152, K order192, image S3 order6; H orbits [24,3], K [8,8,8,1,1,1];
  H order dist = W(F4), K dist = W(D4); classes H25/WF4 25, K13/WD4 13; center2。
- 検証: **968 ゲート 0 失敗 / 645 テスト OK**; K3140 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 53 / 丸 428–430): H の24-line orbit = F4 short roots

詳細: `research/log/2026-12-24-wf4-short-root-identification.md`。

- K3141: H24 の cycle-type 19 types が W(F4) short roots と完全一致;
  K24 の 8 types が long-root W(D4) short roots と一致; orbits 8+8+8。
- 検証: **971 ゲート 0 失敗 / 648 テスト OK**; K3141 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 54 / 丸 430–432): line–tritangent incidence rank21 SNF [1²¹]

詳細: `research/log/2026-12-24-line-tritangent-incidence.md`。

- K3142: B 27×45; rank21, SNF[1²¹]; right kernel24=χ24(row13), left/coker6=χ6(row3),
  image=1+χ20; BBᵀ=5I+Schläfli, spectrum15¹6²⁰0⁶, traces135,945。
- 検証: **974 ゲート 0 失敗 / 651 テスト OK**; K3142 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 55 / 丸 432–434): 10自然集合の line-incidence matrix atlas

詳細: `research/log/2026-12-25-incidence-atlas.md`。

- K3143: ds36 rank21 SNF[1⁶,2¹⁴,4] index2¹⁶; sixers72 rank27 SNF[1²¹,3⁵,18]
  order4374; int/skew/pairs [1²⁶,2]; flags/sixerline/dsline 1²⁷; tri45 1²¹。
- 検証: **977 ゲート 0 失敗 / 654 テスト OK**; K3143 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 56 / 丸 434–436): incidence kernel/cokernel の W(E6)-加群構造

詳細: `research/log/2026-12-25-incidence-kernel-modules.md`。

- K3144: ds36 ker=row8 coker=row3; tri45 ker=row13 coker=row3;
  sixers72 ker=row8+row15; int135/flags ker=row11+row13+row20;
  skew216 ker=row8+11+15+17+20; pairs351/pairs; sixerline=dsline ker。
- 検証: **980 ゲート 0 失敗 / 657 テスト OK**; K3144 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 57 / 丸 436–438): line-incidence の Gram 行列は I,J,A_Schläfli の多项式

詳細: `research/log/2026-12-25-incidence-gram-polynomials.md`。

- K3145: ds36 10I+6J+2A (192¹12²⁰0⁶); tri45 5I+A (15¹6²⁰0⁶);
  sixers72 11I+5J−5A (96¹36⁶6²⁰); int135 10I+A; skew216 15I+J−A;
  pairs351 25I+J; flags 5I; sixerline/dsline 16I; lines I。
- 検証: **983 ゲート 0 失敗 / 660 テスト OK**; K3145 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 58 / 丸 438–440): tritangent graph の clique 構造

詳細: `research/log/2026-12-25-tritangent-cliques.md`。

- K3146: K3=270, K4=135, K5=27; 27 K5 = line の5 planes; maximal cliques は
  27個の K5 のみ; 全 edge が unique K5 に属す。
- 検証: **986 ゲート 0 失敗 / 663 テスト OK**; K3146 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 59 / 丸 440–442): GQ(4,2) の ovoid 200個 と spread 不在

詳細: `research/log/2026-12-25-gq-ovoids-spreads.md`。

- K3148: ovoid 200個; W-orbits 40+160 (stabilizer 1296/324); 各 plane に
  8+32=40 ovoid; spread 0 (exact cover 全探索)。
- 検証: **989 ゲート 0 失敗 / 666 テスト OK**; K3148 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 60 / 丸 442–444): GQ(4,2) ovoid 2 orbit の stabilizer 構造

詳細: `research/log/2026-12-25-ovoid-stabilizers.md`。

- K3149: 40-orbit stabilizer order1296 (plane orbits 9+36), 160-orbit
  order324 (9+9+27); 両方 9 points / 27 lines に推移的; order distributions も記録。
- 検証: **992 ゲート 0 失敗 / 669 テスト OK**; K3149 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 61 / 丸 444–446): GQ(4,2) ovoid stabilizer 2群の group invariants

詳細: `research/log/2026-12-25-ovoid-stabilizer-invariants.md`。

- K3150: S_40 (1296): center1, derived648, C2, 18 classes, exponent12;
  S_160 (324): center1, derived81, C2×C2, 17 classes, exponent9; class sizes も記録。
- 検証: **995 ゲート 0 失敗 / 672 テスト OK**; K3150 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 62 / 丸 446–448): GQ(4,2) ovoid 200個の intersection numbers

詳細: `research/log/2026-12-25-ovoid-intersections.md`。

- K3152: 40-orbit same {1×27,3×12}, other {0×40,2×108,6×12};
  160-orbit same {0×21,1×81,3×30,4×27}, other {0×10,2×27,6×3};
  global 0:3280,1:7020,2:4320,3:2640,4:2160,6:480。
- 検証: **998 ゲート 0 失敗 / 675 テスト OK**; K3152 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 63 / 丸 448–450): 40-orbit ovoids は SRG(40,12,2,4) = GQ(3,3) point graph

詳細: `research/log/2026-12-25-ovoid40-srg.md`。

- K3153: 40-orbit 内 intersection=3 adjacency で degree12, λ=2, μ=4,
  A²=−2A+8I+4J, traces0,480,960, spectrum12¹2²⁴(−4)¹⁵。
- 検証: **1001 ゲート 0 失敗 / 678 テスト OK**; K3153 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 64 / 丸 450–452): SRG(40,12,2,4) の subconstituents

詳細: `research/log/2026-12-25-srg40-subconstituents.md`。

- K3155: local graph = 4K3; distance2 = 27 vertices, 8-regular, 108 edges,
  36 triangles, common dist {0:27,1:108,3:216}; not SRG。
- 検証: **1004 ゲート 0 失敗 / 681 テスト OK**; K3155 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 65 / 丸 452–454): SRG(40) の distance2 graph = Schläfli − 9 line-triangles

詳細: `research/log/2026-12-25-srg40-distance2-schlafli.md`。

- K3157: 27 distance2 ovoids は plane p ごと3個の9 groups; B ≅ Schläfli−9K3
  (explicit bijection witness); degree8, edges108, triangles36, traces0,216,216。
- 検証: **1007 ゲート 0 失敗 / 684 テスト OK**; K3157 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 66 / 丸 454–456): group-preserving distance2 isomorphism はちょうど3個

詳細: `research/log/2026-12-25-srg40-canonical-isomorphism.md`。

- K3158: 各 group p→同じ plane p の3 lines に写す distance2≅Schläfli−9K3 の
  graph isomorphism がちょうど3個 (backtracking); 3個とも bijection/edge iso/group。
- 検証: **1010 ゲート 0 失敗 / 687 テスト OK**; K3158 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 67 / 丸 456–458): 3 iso は order3 W(E6) 要素 (C11) の torsor

詳細: `research/log/2026-12-25-srg40-torsor-order3-c11.md`。

- K3159: pair 合成 s=iso_j∘iso_i^{-1} は order3; {s,s²}; s line 3⁹=O planes,
  9 planes 固定, 45 planes 9fixed+12×3; s∈W(E6), class C11。
- 検証: **1013 ゲート 0 失敗 / 690 テスト OK**; K3159 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 68 / 丸 458–460): Aut(distance2)=Aut(S)=S_40 order1296; 全 isos1296

詳細: `research/log/2026-12-25-srg40-automorphisms.md`。

- K3160: |Aut(B)|=|Aut(S)|=1296=S40; S40 transitive/faitful on 27; total isos
  1296, group-preserving3。
- 検証: **1016 ゲート 0 失敗 / 693 テスト OK**; K3160 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 69 / 丸 460–462): S_40 の200 ovoids への orbits

詳細: `research/log/2026-12-25-s40-orbits-200-ovoids.md`。

- K3161: 7 orbits; (intersection,size)=(9,1),(3,12),(1,27),(2,108),
  (6,12),(0,4),(0,36); intersection0 のみ4+36 split。
- 検証: **1019 ゲート 0 失敗 / 696 テスト OK**; K3161 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 70 / 丸 462–464): 200 ovoids は40個の parallel classes に分解

詳細: `research/log/2026-12-25-ovoid-parallel-classes.md`。

- K3165: 40-orbit O + S40 disjoint 4-orbit = 5 disjoint ovoids (45 planes分割);
  W-orbit で40 classes; 各 class 1×40-orbit+4×160-orbit; 各 ovoid が1 class。
- 検証: **1022 ゲート 0 失敗 / 699 テスト OK**; K3165 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 71 / 丸 464–466): 40 parallel classes は SRG(40,12,2,4) で元の SRG40 と自然同型

詳細: `research/log/2026-12-25-parallel-class-graph-srg40.md`。

- K3166: class間 5×5 pattern typeA 540/typeB 240; typeB graph degree12 λ2 μ4;
  class→40-orbit ovoid の自然 bijection で typeB⇔intersection3。
- 検証: **1025 ゲート 0 失敗 / 702 テスト OK**; K3166 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 72 / 丸 466–468): parallel class SRG40 の GQ(3,3) line system

詳細: `research/log/2026-12-25-parallel-class-lines.md`。

- K3167: K3=160,K4=40,K5=0; maximal cliques 40 K4 only; each vertex4 lines,
  each edge unique K4, 240 edges covered。
- 検証: **1028 ゲート 0 失敗 / 705 テスト OK**; K3167 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 73 / 丸 468–470): GQ(3,3) の alpha7, spread36, W transitive

詳細: `research/log/2026-12-25-gq33-spreads-ovoids.md`。

- K3168: alpha=7 (no ovoid size10); 36 spreads; W orbit [36], stabilizer1440;
  36=double sixes 数と一致。
- 検証: **1031 ゲート 0 失敗 / 708 テスト OK**; K3168 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 74 / 丸 470–472): 36 GQ(3,3) spreads と36 double sixes は W(E6)-同型

詳細: `research/log/2026-12-25-gq33-spreads-double-sixes.md`。

- K3169: permutation characters (25類固定点数) 完全一致; 両者 single orbit36,
  stabilizer1440; W(E6)-同変 bijection が存在 (explicit 未構成)。
- 検証: **1034 ゲート 0 失敗 / 711 テスト OK**; K3169 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 75 / 丸 472–474): 36 spreads ↔ 36 double sixes の explicit equivariant bijection

詳細: `research/log/2026-12-25-gq33-spreads-double-sixes-bijection.md`。

- K3170: |H_S|=|H_D|=1440; g0 H_D g0^-1=H_S を探索; φ(xS0)=x g0 D0;
  bijection36, 6 generators equivariance 検証; g0/φ 保存。
- 検証: **1037 ゲート 0 失敗 / 714 テスト OK**; K3170 validation エラー 0。

---

## 追記 (2026-12-24, 新ゴール round 76 / 丸 474–476): explicit bijection の g0 は reflection (C16)

詳細: `research/log/2026-12-25-g0-reflection.md`。

- K3172: g0 order2; lines 2⁶1¹⁵, tri45 2¹⁵1¹⁵ → class C16; V=row3 charpoly
  (t−1)⁵(t+1), rank(g0−I)=1。explicit bijection は reflection で実装。
- 検証: **1039 ゲート 0 失敗 / 716 テスト OK**; K3172 validation エラー 0。
