# 2026-12-22 F2 → F128 底変換: 18 F128-Frobenius 類、点 16129–17025 (新ゴール round 15)

前ラウンド: `research/log/2026-12-22-cubic-f64-tangent-profiles.md` (K2963)。
底変換の続きとして **F128 = F_{2^7}** を計算した (F128 の部分体は F2 のみ)。

## やったこと

- **`f128_point_engine.cpp`** + **`f128_base_change_geometry.py`** (新規):
  - F128-Frobenius = g⁷。`#X(F128) = 16385 + 128·t7` (t7 = trace(g⁷))。
    t7 は field_spectrum に無いので **PG(3,128) の 2113665 点すべてで F を直接評価**
    (C++ エンジン, 36 代表, 4.8 s) → t7=(#X−16385)/128。
  - **g⁷ のクラス同定**: どの元の位数も 7 を割らない (1..6,8,9,10,12) → g⁷ の
    cycle type は g と同じ; field_spectrum の 25 類は (trace, cycle type) で一意
    → (t7, cycle type) でクラスを同定。位数保存も確認。
    order≤6 のクラスは power map (7 mod ord) と直接比較: **20/20 一致**。
  - **#F128 直線 = c1 + 7·c7** (公式のみ)。
  - subagent verifyf128 に独立検証を依頼。

## 結果

- **F128-Frobenius 類: 18 類** (sizes: C6:1, C7:3, C8:2, C11:1, C12:1, C13:4,
  C14:2, C15:2, C16:1, C17:1, C18:2, C19:1, C20:6, C21:1, C22:2, C23:2,
  C24:2, C25:2)。
  **全クラスで class_f2 → class_f128 は同じラベル** (g⁷ は g と同クラス) →
  F128-Frobenius 類は F2-Frobenius 類 (18 個) と一致。
- **#X(F128)** 直接評価: 16129(1), 16257(3), 16385(8), 16513(11), 16641(9),
  16769(2), 16897(1), 17025(1); t7∈{−2,…,5}。
- **#F128 直線**: 0(14), 1(11), 2(2), 3(5), 5(2), 9(1), 15(1)。
  **27 直線の軌道なし** (F128 で split する軌道なし)。
- → **18 ≤ #F128-同型類** (下界のみ; 上界なし)。

## つまずき・注意

- F128-Frobenius は g⁷ で、g⁷ はどの元でも g と同クラス (18 ラベル同一) だった。
- t7 は既存データに無いので直接点カウントで取得。2113665 点×36 = 76M 評価を
  C++ で 4.8 s。
- F128 直線は公式のみ (列挙は xpts ~16000 でペア ~1.3 億/代表 → 未実施)。

## 検証

- ゲート `F128BASE/*` 2 個 + `VERIFYF128/*` 2 個、テスト `F128BaseChangeTests` 2 個。
- #X の定義・位数保存・cycle type 一致・power map 20/20 一致を assert。
- subagent verifyf128: `verify_f128_geometry.py` → `output/verify_f128_geometry.json`:
  **all_checks_pass true, discrepancies []**。別 GF(128) モデル + 独自 C++ で 36 行の
  #X(F128) 一致、W(E6) 51840 元の群計算で g⁷ のクラスを直接確認 (位数 8,9,10,12 も)、
  直線ヒストグラム・下界 18 も再現。

## 残る問い

- F64 の候補 G1・G2 (19 ≤ N_F64 ≤ 21) は未決のまま。
- F128 の同型類数 (18 以上)・接平面プロファイル、F256 以降、Aut、twist。

## ファイル

- 新規: `f128_point_engine.cpp`, `f128_base_change_geometry.py`
- 出力: `output/f128_base_change_geometry.json`, `output/f128_base_change_geometry.log`,
  `output/verify_f128_geometry.json`
- 更新: `run.py` (F128BASE/*), `test_sixer.py` (F128BaseChangeTests)
- 知識: `K2964`
