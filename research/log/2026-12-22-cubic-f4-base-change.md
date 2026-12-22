# 2026-12-22 F2 → F4 底変換: 36 類 → 25 F4-同型類 (新ゴール round 4)

前ラウンド: `research/log/2026-12-22-cubic-geometric-fingerprints.md` (K2952)。
36 の F2-同型類を F4 に底変換し、Frobenius 平方クラス・F4 有理幾何・F4 同型類への
合流を決定した。opencode の muse/deepseek 両者が前ラウンドで「次は F4 への base change」
と勧めたのが発端。

## やったこと

1. **`f4_base_change_geometry.py`** (新規): 36 代表を F4 上で読み直し、
   - F4 Frobenius クラス = 平方 (`power[2]`) → 36 が **10 平方クラス** に分割
     (C1:2, C2:3, C4:6, C6:7, C8:2, C9:4, C11:2, C12:4, C14:2, C15:4)。
   - PG(3,4) の 85 点・357 直線で F4 有理点/直線、F4-Eckardt、F4 接平面プロファイル。
   - 検算: `#X(F4)=17+4t2`, `#F4直線=1-サイクル数+2·(2-サイクル数)` が全 36 行で一致。
2. **`f4_isom_search.py`** (新規): F4 同型 M の **frame search** 全数探索。
   基底 P0..P3∈X_S(F4) (F4 独立) の像 = X_T(F4) の順序付き独立 4 組 Q と
   対角スケール c∈(F4*)⁴; `M=[c_iQ_i][P_i]^{-1}`; 3 点フィルタ; 係数比例 &
   PG(3,4) 全 85 点で検証。未発見なら F4 同型なし。
3. **`f4_isom_summary.py`** (新規): 11 個の同型 (9 transvection + 2 frame search) を
   再検証し union-find → `f4_isomorphism_classes.json`: **25 F4-同型類**。
4. **`f4_two_point_invariant.py`** (新規; muse 提案の検証): 順序対 (P,Q) ごとの
   `|X(F4)∩T_P X∩T_Q X|` の多重集合 → **25 値** (25 F4-同型類と一致)、
   衝突群=合流群、73248/73250 を分離 (非同理の計算機検証可能な証拠)。
5. subagent `verifyf4` (独立検証) と opencode (muse/deepseek) にコメント依頼。

## 結果

- **36 F2-同型類 → 10 平方クラス** (F4 Frobenius 類; 同型類ではない)。F4 点・直線数も
  クラスごとに: C1:45/27, C2:29/7, C4:29/3, C6:33/9, C8:17/1, C9:21/0, C11:9/0,
  C12:25/0, C14:21/0, C15:25/2。
- **F4 接平面プロファイルは 24 値** (10 衝突群: 単独 14, 2 群 9, 4 群 1) — q=2 で 36 類を
  完全分離した不変量だが F4 では完全でない。
- **9 衝突群は F4 同型** (20 軌道 → 9 類): 8 対 + 4 重 {66912,66913,66920,66921}
  (C6,C7,C7,C8)。大半は transvection x0→x0+2x2 または x0→x0+2x3 (λ=1);
  66912→66920, 66882→66891 は frame search (M は K2953 参照)。
- **未合流の衝突は 1 対だけ**: {73248 (C15, aut1), 73250 (C25, aut1)}。
  frame search 全数 (303,600 順序 4 組 ×81 対角; 490 s; timeout なし) で同型なし。
  2 点接平面不変量が分離: 73248 `{0:78,1:196,2:234,3:52,5:32,8:8}` vs
  73250 `{0:74,1:200,2:238,3:48,5:32,8:8}`。
- **F4-同型類は 25 個** (9 合流群 + 16 単独; 36 − 11 減)。F4 プロファイル 24 値なので
  「24 < 25」の差は 73248/73250 のみ。
- **C16,C17 → Fermat に合流**: どちらも平方 C1。C1 の mass 1/25920 =
  1/Aut_F4(Fermat) (PSU4(F2), 25920) → C1 の F4 類は Fermat のみ。
  明示写像: x0→x0+2x3 が 66880 → 66881。F4 プロファイルは両方 `{(3,13):45}`:
  45 点・27 直線・全 45 点が F4-Eckardt。Vikulova Thm 1.2/1.4(i) と Cor 1.7(ii)
  (F4 で式 (1.1) ≅ Fermat) を arXiv HTML で確認。
- 2 点接平面不変量は 25 値をとり、25 F4-同型類を完全分離 (必要条件として).

## つまずき・注意

- **F4 有理直線数** = g² の固定点数 = (1-サイクル数) + **2×**(2-サイクル数)。
  最初サイクル数をそのまま数えて 21 等と誤り → 点の数を数えるよう修正 (C16:27)。
- PG(3,4) の直線を点の組から作るとき、正規化 (最初の非零成分を 1 に) を忘れると
  2856 個の偽の「直線」ができる → 正規化して 357。
- F4 の接平面の内積は **XOR (F4 の加法)**。最初 `sum(...)` (整数和) で 2 点不変量を
  計算し、既知の同型群で不変にならず焦った → `ADD` で直したら 25 値に一致。
- 「平方クラス」は F4 Frobenius 類のことで同型類ではない (deepseek の指摘)。
- frame search の対角スケールは 81 通り (全体スカラー倍の重複あり) だが無害。
- 「全 85 点」は PG(3,4) の点総数 (X(F4) の点数ではない; C15 は 25 点、Fermat は 45 点)。
- mass の議論は Aut_F4(Fermat)=25920 (Vikulova) に依拠。明示 transvection だけで
  C16~C17 の合流は独立に示せる。

## 検証

- ゲート `F4BASE/*` 6, `F4ISO/*` 5, `F4PAIR/*` 2; テスト `F4BaseChangeTests` 4。
- 11 同型写像を PG(3,4) 全 85 点で検証 (λ=1)。frame search 303,600 組全数。
- 2 点不変量: 25 値、衝突群=合流群、73248/73250 分離 (数値一致)。
- subagent `verifyf4`: `verify_f4_merge.py` → `output/verify_f4_merge.json`。
- opencode: `output/opencode_f4_answers_20261222.md` (muse: 2 点不変量の数値と
  文献 (Betten–Karaoğlu 2019, Karaoğlu 2021) コメント; deepseek: mass と
  「平方クラス」表現への注意)。

## 残る問い

- 73248/73250 は同じ F4 接平面プロファイル・同じ F4 点/直線数だが非同型。
  F2 の 27 直線型・F4 Aut・より高次の相関で何が違うか; twist の違いか。
- F8 / F16 への底変換 (F8 では g³、F16 では g⁴)。73248/73250 は F16 で合流する?
- F4-同型類の Aut_F4 の位数; twist census (H¹(Gal, Aut_{F̄}))。
- F4 全同型類の census (mass 総和 256 → 256 個以上; 今回は F2 由来の 25 のみ)。
- 36 類の Dickson/Karaoğlu normal form 対応 (Karaoğlu 2021 は F_{2^k} の 36 類を
  扱うとのこと; 未確認)。

## ファイル

- 新規: `f4_base_change_geometry.py`, `f4_isom_search.py`, `f4_isom_summary.py`,
  `f4_two_point_invariant.py`, `opencode_brief_f4_20261222.md`, `verify_f4_merge.py` (subagent)
- 出力: `output/f4_base_change_geometry.json`, `output/f4_isom_66912_66920.json`,
  `output/f4_isom_66882_66891.json`, `output/f4_isom_73248_73250.json`,
  `output/f4_isomorphism_classes.json`, `output/f4_two_point_invariant.json`,
  `output/verify_f4_merge.json`, `output/opencode_f4_answers_20261222.md`
- 更新: `run.py` (F4BASE/*, F4ISO/*, F4PAIR/*), `test_sixer.py` (F4BaseChangeTests)
- 知識: `K2953`
