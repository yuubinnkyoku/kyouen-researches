# 2026-12-22 F8 同型類の確定: 36 の F2 類は F8 でちょうど 30 類 (新ゴール round 6)

前ラウンド: `research/log/2026-12-22-cubic-f8-base-change.md` (K2954)。
F8 接平面プロファイルの 5 衝突群 (10 軌道) を、F8 有理幾何で制限した
**structured frame search** で解決した。

## やったこと

1. **`f8_isom_search.py`** (新規): F8 の structured frame search。
   frame search の原理: 基底 P0..P3∈X_S(F8)、任意の F8-同型は X_T(F8) の独立 4 組 Q と
   対角スケール c∈(F8*)⁴ (c0=1) で `M = [c_i Q_i][P_i]^{-1}`。3 点フィルタ →
   係数比例 → homogeneous 全 585 点チェック。
   有理幾何で候補を制限する 4 モード:
   - `eck4`: 4 個の独立 Eckardt 点を基底、Q は T の Eckardt 点 ({66880,67144,69968})
   - `H_out`: 一意 Eckardt 点 E の接平面 H (3 直線の和; 25 点); 基底 E, 線1, 線2, H 外;
     Q も同構造 ({66913,67194}, {66881,67145})
   - `line_type`: 一意 F8 直線 L 上: 型 (1,9) 3 点, (1,17) 6 点; L 外 48 点は (0,9)。
     基底は (1,9) 2 点 + L 外 2 点 ({66891,69969})
   - `G1_plane`: split 曲面 (27 F8 直線): **13 Eckardt 点が全て平面 H に載り**、
     H∩X は中心 C で交わる 3 直線 (25 点); H 外 96 点。
     基底 C, 直線1, 直線2, H 外 ({66912,67195})
2. **`f8_isom_summary.py`** (新規): 6 個の同型の再検証 (homogeneous, 585 点) +
   union-find → `f8_isomorphism_classes.json`: **30 F8-同型類**。
3. subagent `verifyf8iso` (独立検証)、opencode deepseek にコメント依頼。

## 結果

- **5 衝突群すべてが F8-同型** (明示写像、λ∈F8*; 全 585 点で検証):
  | from→to | mode | λ | Q 数 |
  |---|---|---|---|
  | 66880→67144 | eck4 | 1 | 1 |
  | 66880→69968 | eck4 | 6 | 65 |
  | 66913→67194 | H_out | 1 | 52 |
  | 66881→67145 | H_out | 1 | 448 |
  | 66891→69969 | line_type | 6 | 207 |
  | 66912→67195 | G1_plane | 1 | 102 |
- **36 F2-類 → 30 F8-同型類**:
  3 重 {66880(C16), 67144(C22), 69968(C21)};
  2 重 {66913(C7), 67194(C12)}, {66912(C6), 67195(C11)},
  {66881(C17), 67145(C23)}, {66891(C19), 69969(C24)};
  25 単独。36−6=30。
- **F8 接平面プロファイルの 30 値 = 30 F8-同型類** (プロファイルは各類内で一定、
  異なる値なら非同型) → F8 ではこの 30 類の上で完全分離。
- F4-同型と F8-同型は **互いに他を包含しない**: F4-同型だが F8-非同型 (66912/66913)、
  F8-同型だが F4-非同型 (66912/67195) の両方の例がある。
- F8 の 27 直線 split 2 軌道 66912/67195 が同型 (split F8 類の一意性と整合)。

## つまずき・注意

- **F8 の正規化バグ**: 最初の検証で `Fval(T, norm(M p))` を `λ Fval(S,p)` と比較して
  `verified_all_585_points=false` になった。F8* ではスカラー s で 3 次式が s³ 倍され、
  s³≠1 の s がある (F4* では s³=1 が常に成立したため F4 では無害だった)。
  正しくは `Fval(T, M p) = λ Fval(S, p)` (homogeneous, 正規化しない)。
  修正すると全 6 同型が 585 点で一致。
- 探索は「見つかれば同型」なので完全性は不要 (見つかった 6 個で合流は確定)。
  モードの候補制限は「同型なら必ず候補に入る」ように整数の不変量 (Eckardt 点・
  F8 直線・接平面型・13 Eckardt の平面 H・中心 C) で作った。
- eck4 の基底・Q は「独立な 4 個の Eckardt 点」が存在する必要がある
  (66912 の Eckardt 13 点は平面 H に載り rank 3 なので eck4 不可 → G1_plane)。
- H_out の H は E の接平面 = 3 直線の和 (25 点) と確認。
- split 曲面の 13 Eckardt 点が平面 H に載るのは観測 (両方の split 軌道で確認)。
  H∩X = 3 直線 (star) の中心は Eckardt 点。

## 検証

- ゲート `F8ISO/*` 4 個、テスト `F8IsomorphismTests` 2 個。
- 6 同型: 係数比例 + homogeneous 585 点 (homogeneous_bad=0) + M 可逆。
- union-find: 30 類 (5 合流群 + 25 単独)、プロファイル一定、30 値 = 30 類。
- subagent `verifyf8iso`: `verify_f8_iso.py` → `output/verify_f8_iso.json`:
  **31 チェック全通過** (6 同型の独立再検証・union-find 30 類・profile=class の
  全単射・4 モードの構造監査・別基底 6 種テスト・3 重の合成写像・G1 の H/中心/3 直線の
  再構成); discrepancies 0。
- opencode deepseek: `output/opencode_f8iso_answers_20261222.md`:
  「30 値=下界 + 6 同型=上界」の論理構造 (検索完全性は load-bearing でない) を明示;
  scope 限定 (F2 由来 36 類の像のみ) と `class_f8` = Frobenius 類の用語注意。
  K2954 の「5 衝突群 + 26 単独」の算数ミス (正: 11 軌道 + 25 単独) も指摘 → 修正。

## 残る問い

- F16 への底変換 (power[4]: 36 → 7 F16-Frobenius 類; PG(3,16) 4369 点・70161 直線)。
- F8-同型類の Aut の位数。
- twist/descent (H¹) による合流の説明。
- F8 上の全同型類の census (36 軌道の底変換のみが対象)。
- 文献: Karaoğlu 2021 の 20 types と本項の 30 類の対応。

## ファイル

- 新規: `f8_isom_search.py`, `f8_isom_summary.py`, `opencode_brief_f8iso_20261222.md`
- 出力: `output/f8_isom_<mode>_<S>_<T>.json` (6), `output/f8_isomorphism_classes.json`,
  `output/verify_f8_iso.json`, `output/opencode_f8iso_answers_20261222.md`
- 更新: `run.py` (F8ISO/*), `test_sixer.py` (F8IsomorphismTests), K2954 (K2955 参照)
- 知識: `K2955` (新規), `K2954` (更新)
