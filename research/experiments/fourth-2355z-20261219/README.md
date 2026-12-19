# fourth-2355z: 第四値の構造 (Y 族 / apex 族) + 系 FOURTH (q0 rank ≥ 5) + s=6 ep>0 rank = 4 sharp (K2688)

K2687 の順位構造 (q0 rank ≥ 4) を第四値まで進める。

## 成果

1. **第四値達成族の特定** [COMPUTED]
   - s≥8: **Y 族** = {a(k−3), a(k−2), b(k−2), a(k−1), b(k−1)} (ep>0) /
     {a(k−3), a(k−2), a(k−1), b(k−1), a(k)} (ep<0) とその鏡像、16 集合。
     すべて corner block {r(k−3)..rk}×{a,b} の 5 点部分集合 (または x-鏡像)。
   - s=6: **apex 族** = {apex±, a(k−3), c(k−3), b(k), d(k)} (ep>0) /
     {apex±, a(k−3), c(k−3), a(k−2), c(k−2)} (ep<0) の 2 集合。
2. **第四値の閉形式** [COMPUTED, 794 spot 完全列挙 + 9154 spot pin]
   - s≥8 両分岐で統一: **Fourth = M·[g(2φ−e) − f((s−4)φ)]**
     (整数形: ep>0: N²[Re+Im](z^{s−2}) − N³[Im−Re](z^{s−4})、
     ep<0: [Im−Re](z^{s+2}) − N³[Im−Re](z^{s−4}))
   - s=6 ep<0: **Fourth = 2N²·Im(z^{s−2})** (u-span = v-span = 2sin4φ)
   - s=6 ep>0: **Fourth = box_q0 = 2·Im(z^{s+2})**
3. **系 FOURTH [PROVED]**: q0 族は第四値にもならない (**q0 rank ≥ 5**)。
   偶数 s ∈ [8,30] 両分岐 + s=6 ep<0。chain:
   - ep<0: D < minV < V_X < Y < box_q0 (Lemma XY は単調性のみで全称、
     I4 は機械区間認証)
   - ep>0: D < min{minV,F4} < max{minV,F4} < Y < box_q0
     (I1/I2/I3 機械区間認証、I1 は積和公式で (s−4)φ 項が崩壊)
   - s=6 ep<0: D < minV < V_X < apex4th < box_q0
     (I7 は ∫₀^e g(2φ−t)dt ≥ 5e/4 > 0 の積分論法、e→0 でも正)
4. **s=6 ep>0: q0 rank = 4 exactly [COMPUTED]** →
   **系 THIRD (K2687) の rank ≥ 4 は sharp**。
   161 spot すべて fourth = box_q0、達成集合は apex 族のみ。
5. **block containment [COMPUTED]**: s≥8 では第一〜第四値がすべて
   corner block の 56 部分集合の box 値に一致 (first-4 containment)。
   s=6 は第一〜第三値のみ (第四値は apex 族が block 外から達成)。

## ファイル

- `proof.md` — 証明メモ (§0 記法 → §11 慣例開示)
- `scripts/model.js` — 2150z kit から verbatim (cipow, rung_coords, model_points, box5)
- `scripts/fourthrank.js` — 検証器 (enum / sweep / factor / certify の 4 モード)
- `outputs/fourth-enum.json` — 794 spot 完全列挙 (s=6,8,10,12)
- `outputs/fourth-sweep.json` — 9154 spot pin (B≤60 A≤1200, 偶数 s 6..30)
- `outputs/fourth-factor.json` — 576 点 float factor grid
- `outputs/fourth-certify.json` — 412 項目の厳密有理数区間認証
- `MANIFEST-sha256.txt` — 上記の sha256

## 実行方法

```sh
node scripts/fourthrank.js enum     # 794 spot 完全列挙 (s=6,8,10,12)
node scripts/fourthrank.js sweep    # 9154 spot pin (B≤60 A≤1200)
node scripts/fourthrank.js factor   # 576 点 float grid
node scripts/fourthrank.js certify  # 412 項目の厳密有理数区間認証
```

各モード allOK を出力。決定性: 2 回実行で byte 一致を確認済み。

## 制約・慣例の開示

- repo checkout なし (check.py/build.py 未実施)、PC 到達不可 (scheduled task)。
- 11×11 空盤 UNKNOWN 不変、verdicts 不消費、手証明の形式検証未実施。
- 第四値法則・達成族特定・block containment・s=6 ep>0 rank=4 は有限列挙
  [COMPUTED]。系 FOURTH は s ∈ [8,30] 両分岐 + s=6 ep<0 に限定した
  [PROVED] (s>30 は主張しない)。
- Lemma Y1 の一部比較と u<v は機械区間認証 (s∈[8,30]) に依存する
  [PROVED-machine-certified]。s=6 ep<0 の I7 は積分論法による手証明
  (point 定数 3 件のみ機械認証)。
