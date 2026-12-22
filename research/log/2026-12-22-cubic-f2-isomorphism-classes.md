# 2026-12-22 q=2 の三次曲面の同型類 census (新ゴール round 2)

前ラウンド: `research/log/2026-12-22-cubic-field-of-definition.md` (K2948, K2949)。
その「限界」に書いた「同型類の個数や Aut の分布は別問題」を、q=2 の全数走査で決着させた。

## 発端

- exact formula は**形式**の数を数える: `#forms in C = |PGL4|·|C|/51840·P_C(q)`。
  一方、同型類 (GL4 軌道) に分けると `#forms = |G|·Σ_{orbits} 1/|Aut|`。よって mass 公式
  `Σ_{[X]∈C} 1/|Aut(X)| = |C|P_C(q)/51840` が従う (muse の提案した「mass rigidity」)。
  しかし 36 個の同型類そのもの・Aut の実測は repo になかった。
- q=2 は三次形式が 2^20 = 1,048,576 個しかないので**全数走査**が可能。

## やったこと

1. **`f2_iso_scan.cpp`** (新規, C++, g++ -O3, 30 s): 全 2^20−1 形式を走査。
   - 点数 `#X(F2), #X(F4), #X(F8), #X(F16)` を、各点・各関数 (F, ∂F/∂x_i) の
     20-bit 重みを 10-bit ずつに分割した事前計算表 (`lo[c&1023]^hi[c>>10]`) で高速評価。
   - トレースキー `(t1..t4)` の prefix で早期枝刈り。25 類のキー (`output/f2_class_keys.txt`,
     ラベルは `field_spectrum.json` の `t_prefix`) に一致したものを**候補**とする。
   - 候補のうち 4 偏微分が F2/F4/F8/F16 のいずれかで共通射影零点を持つものを特異として除外。
     (標数 2 では `Σ x_i ∂_i F = 3F = F`。)
   - 出力: `output/f2_smooth_forms.txt` (322,560 行: form 20-bit, 類ラベル),
     `output/f2_iso_scan_stats.txt`。
2. **`iso_classes_f2.py`** (新規): GL4(F2)=PGL4(F2) (20160) の作用 `x→Mx` を 20 次元
   形式空間に実装 (monomial の像 = 多項式を F2 上で展開)。生成元 2 個
   `(4,5,14,6), (14,13,5,7)` の closure が 20160 を確認し、BFS で軌道分割。
   軌道 = F2-同型類。Aut 位数 = 20160/軌道サイズ。
   検証: mass 公式を全 25 類で Fraction 比較; 全 36 軌道代表の stabilizer 直接数え上げ;
   Burnside (全 20160 元の固定部分空間を列挙し `Σ_g #(slip smooth form)` = 725,760 → 36)。
3. **独立検証** (subagent `verifyiso`): 別生成元・別実装で軌道を再計算 → `output/verify_f2_iso.json`。
   **Aut 群の構造** (subagent `autstruct`): 36 軌道の stabilizer の構造 → `output/f2_iso_aut_structures.json`。
4. **opencode CLI** に iso-class ブリーフ (`opencode_brief_iso_20261222.md`) を投げ、
   muse-ember-1.1-free / deepseek-v4.1-flash-free に 36 の妥当性・落とし穴・次の問いを相談。

## 結果

- **q=2 の滑らかな三次曲面の同型類はちょうど 36 個**。
  - Aut 位数分布: `1^9, 2^10, 4^4, 5, 6^2, 12^2, 16, 18^2, 24^2, 48^2, 720`。
  - 軌道サイズ: 20160×9, 10080×10, 5040×4, 4032, 3360×2, 1680×2, 1260, 1120×2,
    840×2, 420×2, 28。和 322,560。
  - 最大 Aut **720** は C16 (order 2, trace 5, 15 点, 27 直線型 2^6 1^15) の唯一軌道。
  - 類別: C6:1, C7:3, C8:2, C11:1, C12:1, C13:4, C14:2, C15:2, C16:1, C17:1,
    C18:2, C19:1, C20:6, C21:1, C22:2, C23:2, C24:2, C25:2; 他 7 類は 0。
  - **mass 公式** `Σ_{orbits∈C} 1/|Aut| = |C|P_C(2)/51840` が全 25 類で厳密成立、総和 16=2^4。
  - 独立検証: stabilizer 直接数え上げ一致 (36/36); Burnside = 36 (固定滑らか延べ 725,760;
    固定部分空間次元分布 0:2688, 2:5760, 4:3024, 5:5880, 7:1260, 8:1232, 10:210, 13:105, 20:1);
    全形式 (特異含む) の軌道数 142 (滑らか 36 + 特異 106)。
  - **Aut 群の構造** (autstruct; 位数分布・中心・導来群・共役類数; tentative):
    720 = **S6** {1:1,2:75,3:80,4:180,5:144,6:240}, derived A6, 11 classes, center 1;
    48 は **C2×S4** (C17 = Fermat) と **A4:C4** (C19); 24 = **SL(2,3)** ×2; 18 = **C3×S3**;
    16 = **(C4×C2):C2**; 12 = **D12**; 6 = C6 ×2; 5 = C5; 4 = C4 ×2, V4 ×2; 2 = C2 ×10; 1 ×9。
    Aut=720 の rep 66880 = `x0²x3 + x0x3² + x1²x2 + x1x2²` (#X(F2)=15; Vikulova の式 (1.1))。
    PG(3,2) 全 15 点を通る三次形式の空間は 6 次元 (63 非零)、その滑らかな 28 個がちょうど
    この 1 軌道 (orbit size 28)。Fermat 形式 524809 は C17 に属す (Aut = C2×S4)。
  - **独立検証** (`verify_f2_iso.py`, verifyiso): 107/107 チェック。別生成元 (12 transvection +
    4-cycle), 36 軌道 multiset 一致, 各 BFS 軌道 = 全 GL4 軌道, mass, Burnside,
    exact_smooth 標本 (25 詳細 + 36 reps + 500 random), candidate-singular の特異点証人。
- **滑らかな形式の全数**: 322,560 = |GL4(F2)|·2^4。類別は全 25 類で `(7/18)|C|P_C(2)` に一致。
- **厳密検証**: `exact_smooth_f2_all.py` が 322,560 個すべてを
  `exact_smooth.is_smooth(form, 2, engine="buchberger")` (4 アフィンチャートの
  unit-ideal; 点スキャンでない) で検査 → **全部 True** (168 s, 8 workers)。
  不整合 5 形式は全部 not smooth、`linear` エンジン 200 標本も全部 smooth。
  これで S_our = S_smooth が両方向で厳密 (F16 で見えない高次特異点の懸念を閉じた)。
- **重要な注意**: `(t1..t4)` キー一致は滑らかさを意味しない。候補 515,895 のうち
  193,335 が特異 (F2: 192,375, F8: 960; F4/F16 は 0)。模倣は **C15 (129,360→40,320),
  C23 (109,335→13,440), C25 (32,592→24,192) にだけ**現れる。
  完全性: 滑らか ⊆ S_our (322,560) かつ |S_smooth| = 322,560 (exact formula 和則) → 一致。

## つまずき・注意

- 最初「(t1..t4) が class key に一致すれば滑らか」と仮定しかけたが、サンプルで
  matched の 46/80 しか `is_smooth` でなかった → 全数走査でも 193,335 の模倣。
  「キー一致 = 滑らか」は**誤り** (K2951)。
- 以前の F2 census (K2900) は `is_smooth(extensions=3)` で先に篩ってからキー一致を見ていたため
  模倣に気づかなかった。`cubic.is_smooth` は 52 ms/形式と遅く全数には不向き → C++ の表引き法。
- 点数のトレース写像: q=2 では t1=(#F2−5)/2, t2=(#F4−17)/4, ... (ラベルを間違えない)。
  F2 上の形式を F4/F8/F16 で数えるときは係数 0,1 がそのまま埋め込まれる (0→0,1→1 は OK)。
- 作用 x→Mx の実装: `(Σ a_j x_j)^e` を F2 で展開 (e=2 は Frobenius で二乗、e=3 は 2 乗×1 乗)。
  行ベクトル表現: out[i] = XOR_{k: bit k of A[i]} B[k]。
- 生成元は乱択 (seed 1) で closure 20160 を確認して固定。`verifyiso` が別生成元で再確認。
- mass 公式は「観測」ではなく exact formula と orbit-stabilizer の帰結。実測が一致した。
- 当初 F16 までの点スキャンだけで完全性を主張しかけたが、exact_smooth.py の docstring に
  「F3 で次数 5 の特異点を持つ三次形式がある」とあり、点スキャンは完全でないので
  Buchberger で全数再検証した (全部 smooth)。また exact_smooth の速度は buchberger 3.5 ms,
  linear 35 ms/形式。
- Aut = F2-有理自己同型 (GL4(F2) 安定化群) であって拡大体上の Aut ではない。
- `census.MONO` の順に 20-bit を割り当てている (20 係数の対応は実装依存)。

## 残る問い

- 36 同型類の幾何的分類 (名前・線配置)。Aut 群の構造は invariant match で tentative。
- 文献: Dickson (1914/15) / Karaoğlu (2021) の「36」(muse 指摘, 原典未確認);
  Vikulova (arXiv:2312.17032) の Aut=720 の式 x²t+y²z+z²y+t²x (本項 rep 66880 と一致, 確認)。
- q=3 の同型類 (3^20 は全数不能; Burnside/固定部分空間は |GL4(3)| が 2,400 万で重い)。
- 36 の文献値との照合。
- 全形式 142 軌道のうち特異 106 軌道の分類。

## ファイル

- 新規: `f2_iso_scan.cpp`, `iso_classes_f2.py`, `verify_f2_iso.py` (subagent), `f2_iso_aut_structures.py` (subagent),
  `opencode_brief_iso_20261222.md`
- 出力: `output/f2_smooth_forms.txt`, `output/f2_class_keys.txt`, `output/f2_iso_scan_stats.txt`,
  `output/f2_isomorphism_classes.json`, `output/verify_f2_iso.json`, `output/f2_iso_aut_structures.json`,
  `output/opencode_*_iso_20261222.txt` → 清書 `output/opencode_iso_answers_20261222.md`
- 更新: `run.py` (ISO2/* 10 ゲート), `test_sixer.py` (F2IsoClassesTests 3 テスト)
- 知識: `K2950` (同型類 36), `K2951` (全数走査・smooth census・キー一致の齟齬)

## 追補 (厳密 smoothness・Aut 構造・検証)

- `exact_smooth_f2_all.py` → `output/exact_smooth_f2_all.json` (+`.log`): 322,560 形式すべて
  Buchberger で smooth (168 s, 8 workers)。不整合 5 形式は not smooth、linear 200 標本 smooth。
- `f2_iso_aut_structures.py` → `output/f2_iso_aut_structures.json`: Aut 群の構造。
- ゲート: `ISO2/*` 10 + `EXSMOOTH2F/*` 3 + `VERIFYISO2/*` 4 + `AUT2/*` 5 = 22 追加 →
  合計 **422 ゲート / 245 テスト**。
