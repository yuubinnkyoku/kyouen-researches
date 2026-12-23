# 立方曲面の zeta 関数と cyclotomic Weil 多項式 (新ゴール round 1 / 丸 304–309, 2026-12-23 23:32 – 2026-12-24)

新ゴール (2026-12-23 23:32 開始) の最初のラウンド。前シリーズ (K2977–K3038) の
「点カウント・Frobenius 類・W(E6) キャラクタ表」の上に、**zeta 関数 / Weil 多項式**
という新しい切り口を立てた。K 項目 **K3054–K3061 (8 項目)** を追加。

※ 並行レーンが K3053 (`K3053-class-collapse.md`, 奇数 q ノルム模型) を取得したため、
本ラウンドの 8 項目は **K3054–K3061** に再採番した (丸 307)。K3053 は他レーンの項目。

## 新方向: zeta 関数 = cyclotomic Weil 多項式

F_q 上の滑らかな立方曲面 X の Frobenius を g ∈ W(E6) とすると

    Z_X(T) = 1 / [(1−T)(1−q²T) · L_C(qT)],
    L_C(u) = det(1 − u g | Pic) = (1−u)·u⁶·χ_C(1/u),
    χ_C(x) = det(x − g | E6) = x⁶ + c₁x⁵ + … + c₆.

χ_C は有限位数の g の charpoly なので cyclotomic 多項式の積。したがって L_C は
次数 7 の整数多項式で、全ての根は単位根 (Frobenius 固有値は q×単位根)。
K3036 の 25 キャラクタ表・class_power_map から全 25 類の χ_C, L_C, cyclotomic
profile を計算した。

### 主な結果

- **K3054 (zeta と cyclotomic L_C)**:
  - χ_C = ∏Φ_n^{m_n}; 使用位数は **{1,2,3,4,5,6,8,9,12}**, lcm **360** (Φ10 は現れない)。
  - L_C(u)=(1−u)^{m₁+1}∏_{n>1}Φ_n(u)^{m_n}, 次数 7, L_C(0)=1,
    **自己相反 L_C(u)=−det(g)·u⁷L_C(1/u)**。
  - det(g)=+1 が C1–C15, −1 が C16–C25 (K3035 の sign キャラクタと一致)。
  - **25 個の L_C は全て相異なる** → zeta 関数は Frobenius 類 C を一意に決定。
  - 反射キャラクタの同定: `w_e6_character_table` の degree-6 行のうち
    χ(C)=t(C)−1 を満たす index 3 が反射表現; index 2 は sign twist (C16 で −4)。
    det は同じなので関数方程式では誤りを検出できない → trace への anchoring が必要。
- **K3055 (zeta は Frobenius 類を決定; isospectral 族)**:
  - 36 F2 同型類の zeta 型は **18 群**、多重度分布 **{1:7, 2:8, 3:1, 4:1, 6:1}**
    (q=2 twist 数 K3020 と一致)。
  - 最大 isospectral 族は **C20 の 6 形** (66904, 67928, 68105, 68109, 70192, 78091)。
    F2 上有理点 7 個・有理直線 1 本・sixer 0; 6 形は互いに非同型だが zeta が同じ。
    明示式 6 個を K 項目に記載。
  - zeta が決めるのは Frobenius 類だけで、F_q-同型類・Aut は決めない。
- **K3056 (点カウント決定性と Newton 再構成)**:
  - trace word の prefix: 25 類は **t₁..t₄ (#X over F_q,F_{q²},F_{q³},F_{q⁴})** で分離;
    **t₁..t₃ は C5 と C20 を分離できない** (C5: [1,3,1,7]; C20: [1,3,1,−1,1,3,1,7])。
  - F2 に現れる 18 類 (36 形) は t₁..t₃ (k=3) で分離。k=1: 9/25, k=2: 19/25, k=3: 24/25。
  - q=2..64 の 6 点カウントだけから Newton 恒等式で χ_C を 36 形すべて復元
    (char 表からの χ_C と 36/36 一致, 不一致 0)。
- **K3057 (69 field・2484 行検証)**:
  - 69 field (d=1..64 + d=72,90,120,180,360) × 36 軌道 = 2484 行で
    class(g^d)・#X=q²+1+q·t_d・直線数 π=1+χ6+χ20 の不一致 0。
  - **直接数え上げは d≤8 (q=2..256) の 8 field・288 行**。
    q=2 は本計算で PG(3,2) の 15 点・35 直線を直接評価。
    **直線は 3 点判定では偽陽性** (C16 で 35 本と誤カウント; x y (x+y) 型) →
    F2[t] への制限多項式が恒等的に零かを判定する実装にした。
  - q≥512 (d=9..64) と 5 追加 field は formula-only (N=q²+1+q·t から生成) の
    61 field・2196 行 = 整合チェックのみで独立でない。
  - n27 = #{order | d} の予言が全 69 field 一致; Newton 再構成 36/36。
- **K3058 (base-change collision table)**:
  - 24 gcd 型 g | 360 で 25 類の像数: g=1:25, 2:11, 3:13, 4:7, 5:23, 6:6, 8:6,
    9:12, 10:10, 12:4, 15:11, 18:5, 20:6, 24:3, 30:5, 36:3, 40:5, 45:10, 60:3,
    72:2, 90:4, 120:2, 180:2, 360:1。
  - 18 F2 類 (36 形) の zeta 型数は 18,10,12,7,17,6,6,11,9,4,… で tower の
    Frobenius 類数と全 69 field 一致。
  - 300 類ペアの初合流 d 分布 (最大 90); 36 形 630 ペア中 32 ペアは q=2 で既に
    isospectral (同一 F2 類); 初合流は一過的 (C1/C2 は d=2 で合流, d=3 で分離)。
  - g|h ⇒ partition_h は partition_g より粗い (0 違反)。
- **K3059 (Frobenius trace モーメント)**:
  - M_k(q)=Σ_C|C|P_C(q)t(C)^k/(51840q⁴) = μ_k + c_{k,1}q⁻¹+…+c_{k,4}q⁻⁴。
  - μ_k (Haar モーメント, k=0..10) = [1,1,2,4,10,27,83,281,1059,4400,20114]。
  - **M₁(q)=1 (全 q)**、M₂(q)=2−q⁻³、M₃(q)=4−3q⁻³+q⁻⁴、
    M₄(q)=10−q⁻¹+3q⁻²−15q⁻³+7q⁻⁴。k≤10 の係数は全整数。
  - q=2 は 36 orbit の重み付き直接計算と一致; 24 q 値で恒等式検証 (不一致 0)。
- **K3060 (一般 q の mass 公式と形数)**:
  - #forms(C)=|PGL4(F_q)|·|C|P_C(q)/51840, |PGL4(q)|=q⁶(q²−1)(q³−1)(q⁴−1)。
  - q=2,3,4,5,7,8,16,32,64 の 9 q 値で全 225 類-形数が整数、総和 =
    |PGL4(q)|·q⁴ (q=2: 322560, q=3: 982575360, q=4: 252680601600, …,
    q=64: 20764036385285609829097219188326400)。
  - q=2 の形数分布は f2 census per_class.forms と一致 (C20: 75600, C13: 45360, …)。
  - twist 数 (F_q-同型類数) と形数 (#forms) の混同に注意。
- **K3061 (文献照合; opencode muse subagent)**:
  - L_C 表は Swinnerton-Dyer 1967 / Manin / Carter の 25 Frobenius 型
    (Trepalin 2020 Table 3 の E6 eigenvalue multiset) と class ごとに一致。
  - 25 型の相異性は Niblo–Plymen–Wright 2023 が W(E6) で確認; 一般 Weyl 群では
    Carter Lemma 27 の反例 (E8 の A7 2 類, D4 の A3 3 類等) があり E6 固有。
  - 実現可能性は Loughran–Trepalin 2020: C1 は q=2,3,5 で欠; C2,C3 は q=2,3;
    C4,C5,C9,C10 は q=2; present 数 (18,22,25,24) と一致。5 minimal = C10–C14。
  - 文献の原典 PDF は lead 未確認 (muse の web 照合; [verified]/[unverified] は
    `output/opencode_zeta_lit_muse_answer.md` に明記)。
  - Swinnerton-Dyer 1967 pp.55–71 DOI 10.1017/S0305004100040895; Manin IV.5/IV.9;
    BFL 2019 (arXiv:1606.00300); Rybakov–Trepalin (arXiv:1611.02475);
    Trepalin 2020 (DOI 10.1016/j.ffa.2020.101741); Das 2020 (arXiv:2002.11183)。

## 検証・サブエージェント

- `uv run --locked python run.py` → **803 ゲート 0 失敗** (前回 793 + zeta 系 10)。
- `uv run --locked python -m unittest test_sixer` → **480 テスト OK** (前回 472 + 8)。
- 知識 validation: 本ラウンドの K3054–K3061 はエラー 0。
  (他レーンの K3053-class-collapse には既存の validation エラー (alias/artifact role) があり、
  本ラウンドでは触っていない。)
- **opencode CLI (free 枠が復活; 今回は 2 モデルとも動作)**:
  - `opencode/deepseek-v4.1-flash-free`: 独立計算。独自 script で 31 checks 全 pass;
    25 distinct L, 69 fields×36 = 2484 rows で 0 mismatch, k=4 (C5/C20),
    18 F2 類 k=3, isospectral {1:7,2:8,3:1,4:1,6:1}, 225 形数整数, total=|PGL4|q⁴。
    成果: `zeta_weil_independent_ds.py`, `output/zeta_weil_independent_ds.json`,
    `output/opencode_zeta_ds_answer.md`。
  - `opencode/muse-ember-1.1-free`: 理論・文献・批判レビュー (411 行; web 検索あり)。
    25 profile を独立再計算し Trepalin Table 3 と一致; 反射行の罠、sign-twist coset の
    排除、tower の formula-only 性、用語 (supersingular) の注意などを指摘。
    成果: `output/opencode_zeta_lit_muse_answer.md`。
  - brief: `opencode_brief_zeta_compute_20261223.md`, `opencode_brief_zeta_lit_20261223.md`。
- 再現: 上記脚本は実験ディレクトリ `research/experiments/w3q-sixer-stabilizer-20261218/`
  から `uv run --locked python <script>` で走る。

## 事故メモ (並行レーンとの共有 worktree)

- 作業中、並行レーンが同じ worktree で untracked ファイルを clean したため、
  本ラウンドのスクリプト・K 項目が 2 度消えた。DSH session log から write/apply_patch
  を再生して復元し、以後は小さな単位で commit & push した。最終状態は全て commit 済み。
- K3053 は並行レーンが取得したため、本ラウンドの 8 項目は K3054–K3061 に再採番
  (丸 307; ファイル名・id・相互参照を一括更新)。以前のコミットメッセージ (丸 305) の
  「K3053–K3060」表記は歴史的記録; 現在の正本は K3054–K3061。
- 丸 304/305/306 のコミットは並行レーンの rebase でハッシュが変わったが、
  内容は origin/main に取り込まれている (9b35e41819, a675d88c76 → 現 HEAD 系)。

## 残る問い・次の方向

1. **odd q の直接点カウント検証**: 本ラウンドの直接検証は characteristic 2 (q=2..256) のみ。
   q=3,5,7 の小さな立方曲面を直接数えて zeta 予言 (N=q²+1+q·t) を検証できる。
2. **sixer / tritangent / 直線配置スキームの zeta 関数**: 72 sixers・45 tritangent planes
   などの有限スキームの zeta (Frobenius 軌道) を W(E6) 表現から計算; 本プロジェクトの
   sixer stabilizer 文脈と接続 (muse 提案 #3)。
3. **他 Weyl 群の charpoly collision census**: W(D5), W(E7), W(E8) で反射 charpoly が
   一致する異なる類の数を数え、E6 の分離性がどれだけ特別かを定量化 (Carter Lemma 27)。 
4. **trace モーメントの文献照合**: K3059 の M_k(q)・Haar μ_k を Das/Bergvall–Gounelas の
   既存結果と照合 (重複の確認)。
5. **twist / H¹ の群論的記述** (旧来の残課題), 他 35 クラスの Aut, bounds 改善。
6. **一般 q の zeta 型分布**: K3059/K3060 の #forms(C) から q ごとの zeta 型確率分布を
   整理し、q=2 の isospectral 族分布 (K3055) を一般 q へ拡張。

## 関連ファイル

- K 項目: `research/knowledge/items/K3054-*` … `K3061-*`
- スクリプト: `zeta_weil_polynomials.py`, `zeta_base_change_collisions.py`,
  `zeta_trace_moments.py`, `zeta_weil_independent_ds.py`
- 出力: `output/zeta_weil_polynomials.{json,log}`,
  `output/zeta_base_change_collisions.{json,log}`,
  `output/zeta_trace_moments.{json,log}`,
  `output/zeta_weil_independent_ds.{json,log}`,
  `output/opencode_zeta_ds_answer.md`, `output/opencode_zeta_lit_muse_answer.md`
- 索引/総括: `2026-12-23-cubic-tower-series-index.md` (追記),
  `2026-12-23-cubic-series-final-summary.md` (追記),
  `2026-12-22-cubic-surface-classes-handover.md` (追記)
