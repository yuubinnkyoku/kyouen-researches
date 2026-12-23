# W(E6) 置換スキーム (27 直線・72 sixer・45 三重接平面・36 double six・72 E6 roots) の zeta 関数 (新ゴール round 2 / 丸 312–315, 2026-12-24)

前ラウンド (K3054–K3061) の zeta 関数の方向を、曲面上の有限配置
(27 lines / 72 sixers / 45 tritangent planes / 36 double sixes / 72 E6 roots) に展開した。
K 項目 **K3062–K3064 (3 項目)** を追加。K3062/K3063 は round 2 中に追加・修正。

## 結果

### K3062 (置換スキームの zeta 関数; 27/72/45)
- W(E6) 51840 元を列挙し、27 lines・72 sixers・45 tritangent planes への作用の
  完全 cycle type を全 25 類で計算 (e6.py の group/lines/meet/sixers/tritangents を使用)。
- 有限エタール F_q-スキームの zeta:
  Z_{S,C}(T) = ∏_m (1−T^m)^{−c_m} = (−1)^{#orbits} ∏_d Φ_d(T)^{−e_d}
  (e_d = Σ_{m:d|m} c_m; 標準 Φ1=T−1)。**符号 (−1)^{#orbits} を muse が指摘 → 修正**
  (`cyclotomic_sign_identity_25x3` check 追加)。
- 分離能 (25 抽象クラス):
  - 27 lines: **20 型** (coll [C10,C12,C23], [C11,C9], [C17,C3], [C19,C5])
  - 72 sixers: **25 型 (全クラス分離)**
  - 45 tritangent planes: **24 型** (coll [C18,C19], 両者 [4¹⁰,2,1³])
  - 任意の 2 scheme で 25 型; 27-line の 4 衝突は 72 でも 45 でも分離。
  - 固定 q の present 制限 (muse): q=2 では 27:17 (coll C12,C23), 72:18, 45:17
    (coll C18,C19); q=3: 18/22/21; q=5: 19/24/23。
  - C18/C19 の 45-collision 理由: 両者 order 4, g²∈C2, g³∼g → 45-profile 一致。
- 固定数: fixed_27 = K3015 の直線数 (q=2)、fixed_72 = K3026 の sixers_fixed、
  fixed_45 = tritangent 保存値; 25/25 一致。重み付き固定数和 = 51840 (Burnside)。
- 全 cycle type・orbit counts・zeta・cyclotomic exponents は
  `output/scheme_zeta_functions.json` の rows 25 にある。
- 用語注 (muse): これは「27 直線の和集合 (27 本の P¹)」の zeta ではなく、
  直線/6 直線集合/3 直線集合をパラメータ化する**有限エタール F_q-スキーム**の zeta。
  「orbit-counting zeta」という語は不適。

### K3063 (置換キャラクタ分解と有理点数拡張)
- 内積分解 (row index 0-based; 全て multiplicity-free):
  - π27 = 1 + χ6(row 3) + χ20(row 11) = 1+6+20 (K3025)
  - π72 = 1 + χ6(row 3) + χ15'(row 8) + χ20(row 11) + χ30(row 15) = 72 (K3026)
  - **π45 = 1 + χ20(row 11) + χ24(row 13) = 45**
    → **ATLAS of Finite Groups の U4(2).2 (≅W(E6)) index 45 maximal subgroup W(F4) の
    置換キャラクタ 1a+20a+24a と一致** (muse が ATLAS / GAP CTblLib で照合)。
    本プロジェクトの寄与は row 13 の χ24 の同定 (ATLAS 24a/24b との対応は未確定)。
  - π72 の printed line は muse 未発見だが Frame/Carter 表から導出可能; K3026 で既出。
- 有理点数拡張: #S(F_{q^n}) = Σ_{m|n} m c_m が π_S(g^n) (固定点数) と
  全 25 類・n=1..order(C)・3 scheme = **396 チェック、不一致 0**。
  (class,n) 組は Σ order(C)=132; 3 scheme で 396。
- fixed counts (n=1) は K3026/K2946 保存値と一致; 直線数は K3015 と一致。
- 検証: deepseek 独立再計算が全て確認 (396 checks 0 mismatch; 489 field comparison
  0 discrepancy); muse が ATLAS 文献照合と present 制限を提供。

### K3064 (E6 roots・double sixes)
- 27-line perm から NS (rank 7) の線形写像 M を復元し、e6.roots() の 72 roots に作用:
  - **root cycle type = sixer cycle type: 25/25 一致** (fixed root 数も一致)。
    文献 (Brouwer Schläfli graph page; Manivel math/0507118) の sixers ≅ 72 roots と整合。
  - **36 double sixes** (partner sixer: 各直線が相手の 5 本と交わる一意な sixer;
    36 対; disjoint sixer 756 対のうち profile (5^6) 36 対、generic (2,2,2,5,5,5) 720 対)
    の cycle type は **36 ±root pairs と 25/25 一致**。
  - double-six zeta: **24 型**、collision [C5,C18] (両者 [4⁷,2]).
  - **π36 = 1 + χ15'(row 8) + χ20(row 11)** (ATLAS index 36 1a+15b+20a と一致);
    **π72 = π36 + χ6(row 3) + χ30(row 15)** (partner involution の説明: C^72 =
    C^36_sym ⊕ C^36_anti; anti char = π72−π36 = χ6+χ30)。
  - **(36,45) の 2 スキームで 25 類を完全分離** (pair_36_45_distinct = 25)。
    C18/C19 は 36 で分離、C5/C18 は 45 で分離する。
- 概念: root 固定点数 = g^n の eigenvalue-1 重複度 (χ_C の cyclotomic profile, K3054)
  を読むため、sixer/root の zeta は 27-line より細かい。ただし他 Weyl 群では
  reflection charpoly の衝突 (Carter Lemma 27) があり E6 固有の有限事実に注意。

## サブエージェント (opencode CLI; 今回は 2 モデルとも動作)

- **deepseek-v4.1-flash-free** (独立再計算; `C:\Users\yuubi\zeta_round2\` で作業,
  成果を repo にコピー): sixer/tritangent 集合・作用・cycle type・zeta・char 分解を
  独自実装。25 類・20/25/24・衝突・π45=1+χ20+χ24・396 checks 0 mismatch・
  参考 JSON との 489 field 比較 0 discrepancy。成果:
  `scheme_independent_ds.py`, `scheme_compare_ds.py`,
  `output/scheme_independent_ds.json`, `output/opencode_scheme_ds_answer.md`,
  `output/scheme_compare_ds.log`。
- **muse-ember-1.1-free** (文献・理論・批判; 619 行): 有限スキーム zeta の定義確認
  (Wan/Poonen), 符号 (−1)^{#orbits} の指摘, ATLAS index 27/36/45 の照合,
  72 sixers ↔ 72 roots / double sixes ↔ ±root pairs の文献, 72-sixer 分離性は
  先行研究なし, present 制限 table, plethysm 計算, フォローアップ提案。
  成果: `output/opencode_scheme_muse_answer.md`。
- brief: `opencode_brief_scheme_ds_20261224.md`, `opencode_brief_scheme_muse_20261224.md`。
- 注意: deepseek は char 表・class label を既存出力から使用 (行直交性は再確認);
  muse は root/root-pair/double-six の cycle type を独立計算して一致を確認。

## 検証・数値

- `uv run --locked python run.py` → **811 ゲート 0 失敗** (前回 803 + SCHZETA 4 + ROOTDS 4)。
- `uv run --locked python -m unittest test_sixer` → **488 テスト OK** (前回 480 + 8)。
- 知識 validation: K3062–K3064 エラー 0。
- 新規 K: **K3062, K3063, K3064** (3 項目)。
- 丸 312–315 を commit/push (最終 HEAD は `git log` 参照; model.json 更新込み)。

## 残る問い・次の方向

1. **odd q の直接幾何検証**: まだ直接点カウントは characteristic 2 のみ。
   F3/F5/F7 の具体的な滑らか立方曲面上で lines/sixers/tritangents を幾何的に
   数え、Z_{S,C} の予言と照合する (muse フォローアップ #2)。
2. **incidence / flag schemes**: 135 intersecting pairs, 216 skew pairs
   (muse 予備計算: 各 23 distinct types, collisions [C9,C11],[C10,C12]);
   line⊂plane flags, plane–sixer incidences; 分離能 census と zeta の整除関係。
3. **他 Weyl 群での root/sixer 分離**: W(D5), W(E7), W(E8) で root cycle type が
   class を分離するか (reflection charpoly 衝突との比較; muse #3)。
4. **arithmetic statistics**: #D(F_q), #S(F_q), #T(F_q) の分布・モーメント・
   直線数との相関 (Das の P_C(q) を使用; muse #1)。
5. 前ラウンドの残り: twist/H¹, 他 35 クラス Aut, bounds 改善。

## ファイル

- スクリプト: `scheme_zeta_functions.py`, `root_double_six_zeta.py`,
  `scheme_independent_ds.py`, `scheme_compare_ds.py`
- データ: `output/scheme_zeta_functions.{json,log}`,
  `output/root_double_six_zeta.{json,log}`,
  `output/scheme_independent_ds.{json,log}`, `output/scheme_compare_ds.log`
- レビュー: `output/opencode_scheme_ds_answer.md`,
  `output/opencode_scheme_muse_answer.md`
- K 項目: `research/knowledge/items/K3062-*`, `K3063-*`, `K3064-*`
