# 2026-12-22 三次曲面 Frobenius 類の定義体スペクトルと最小体 witness (新ゴール round 1)

前回までの capstone: `research/log/2026-12-22-cubic-surface-classes-handover.md`
(K2940, K2945, K2946)。新しいゴールの round 1 として、分布統計ではなく
**「どの体でどの類が存在するか」** の層を掘った。

## 発端

- exact formula `Pr[C](q) = |C| P_C(q)/(51840 q^4)` (K2910, K2917) の `P_C(q)` を
  **存在の判定式**として読むと、`C が F_q 上実現 ⟺ P_C(q) > 0`。
  零点の場所 → 最小体 → 「全ての q≥7 で全 25 類」が一気に決まる。
- 以前の witness 表 (K2943) は C2 を F5、C3 を F9 で実現しており、最小体ではない
  2 類が残っていた (K2922 の注記)。ここを最小体 (F4) で埋める。
- 新方向のヒントに opencode CLI の muse-ember-1.1-free と deepseek-v4.1-flash-free を
  使い、ブリーフ (`opencode_brief_20261222.md`) の批判と新方向の提案を得た
  (`output/opencode_field_answers_20261222.md`)。とくに「q≠3 は Das の仮定ではない」、
  「P_C は表では因数分解形」の指摘を確認した。

## やったこと (subagents と分担)

1. **fieldspec** (subagent): `field_spectrum.py` / `output/field_spectrum.json`。
   25 個の P_C の整数因数分解、零点、q≥7 の正値性 (7..100 全数 + 係数包絡の証明)、
   最小体、q=4 の確率、q=2/q=3 census との照合。
2. **c3f4** (subagent): `search_c3_f4.py` / `output/c3_f4_witness.json` / ログ。
   F_4 上の C3 (2^12 1^3, trace −1, size 45) の探索。**12,409 形式**で発見。
3. **verifybc** (subagent): `verify_minimal_witnesses.py` / `output/verify_minimal_witnesses.json`。
   C18/F2 witness を F_4 で読むと C2 になることの独立検証と、零点・最小体の再計算
   (135/135 checks)。
4. こちら: `minimal_field_witnesses.py` (25 行の最小体 witness 表)、
   `class_power_map.py` (べき乗写像・底変換)、ゲート 25 個・テスト 8 個、K2948・K2949。
5. 決定的な洞察: **C3 は F2 から 2 次底変換で来ない**。C3 の平方根は W(E6) で C4 のみ、
   C4 は `P_C4(2)=0` なので F2 に存在しない。C2 は C18 (F2 在) の平方なので底変換で来る。
   C3 は F8 へは C7/C12 の 3 乗として底変換で来る。

## 結果

- **判定定理**: 任意の素数べき q で `C が F_q 上実現 ⟺ P_C(q) > 0`。
  q=3 も含む (K2910 に制限なし; K2911 の F3 検定; K2917 の零点列照合)。
- **P_C の完全分解** (25 個すべて 1・2・3 次因子; 3 次既約残差は C9, C12 のみ)。
- **零点**: q=2: C1,C2,C3,C4,C5,C9,C10 (7); q=3: C1,C2,C3 (3);
  q=5: C1 のみ; q=4 と q≥7: なし。
- **存在類数**: q=2: 18, q=3: 22, q=4: 25, q=5: 24, q≥7: 25。
- **最小体**: 18 類 q=2; C4,C5,C9,C10 が q=3; C1,C2,C3 が q=4。q=5 初出はない。
- **C1**: `P_C1=(q−2)(q−3)(q−5)^2` → 分割類は q=4 または q≥7 のときだけ存在
  (K2586 の 6-arc 閾値と一致; q=5 は Segre)。
- **q=4 の最稀**: C1 `1/6635520`, C3 `1/147456`, C16 `1/6144`, C2 `25/24576`,
  C9 `17/6912`, C11 `425/165888`。
- **最小体 witness 25 個**: F2 18 (既存)、F3 4 (既存: C4,C5,C9,C10)、
  F4 3: C1 Fermat / C2 = C18 witness の底変換 / C3 = 新規探索。
  C3 の点数: F4 13, F16 369, F64 4033, F256 67329; t=(−1,7,−1,7);
  直線数 F4 3 本・F16 27 本 → 27 直線型 2^12 1^3 を独立確認。
  sha256(係数) = `375615eafa6497ea545f53952b965fa6a358f3536221b386b6a7357ad2c2275f`。
- **census 照合**: F2 census は 16/18 類 (C16 0.057・C17 0.852 は未標本; 零点類は 0 観測)。
  F3 census の未観測 4 バケット = 零点 3 バケット (7,7),(3,7),(−1,7) + (5,7)=C16 (期待 0.069)。
- **べき乗写像・底変換**: A_2 の平方の像は 10 類
  {C1,C2,C4,C6,C8,C9,C11,C12,C14,C15} → F4 の 25 類のうち 15 類は F2 から来ない。
  A_2 の 3 乗の像 12 類には C3 が含まれる (F8 へは底変換で来る)。
  べき乗写像はモノイド作用 power[n*m]=power[n]∘power[m]。

## つまずき・注意

- `(size, trace)` だけでは二重に衝突する: (1440,−1)=C10/C22、(1440,2)=C7/C21。
  Das 表の **27 直線の cycle type** を併用してラベルを同定 (field_spectrum.py と
  minimal_field_witnesses.py の両方で照合)。
- F_4 → F_16/F_64/F_256 の係数埋め込み: 2→6 / 2→58 / 2→188 (0,1 は同一)。
  整数のまま読むと別の形式の点数になる。c3f4 は埋め込みが体準同型であることを全 16 対で確認。
- q=3 は formula の適用外ではない (K2910 の公式に q≠3 制限なし)。`model.json` の
  `excluded: characteristic 3` は W(E6)/27 直線/sixer 辞典の設定。
- 6-arc 閾値 (q=4 or q≥7) は K2586 の SHAPES ゲートで既知。今回は再発見ではなく、
  P_C1 の因数分解と突き合わせた。
- C3 は S6 類ではない (trace −1 の類は S6 にない; K2945)。sixer 収縮の 6 点配置モデルは
  使えない (muse の提案 1 は S6 類向け; C3 には不適用)。
- 探索は期待 213,900 形式のところ 12,409 形式で当たった (幸運)。C3/F4 の確率は 6.78e-6。
- 最初に有限幾何の 6-arc を手で数えたとき、共線判定の行列式を書き間違えて 2880 と
  誤った (正しい値は 168 hyperovals)。既存 `shapes.classify(4)=168` を正とする。
- 最小体 witness 表の `counts` のキー "1","2","3" は F_{q^k} の k。q=4 は F256 を
  数えない (C3 のみ別途 fast_count で 67329 を確認)。

## 残る問い

- 非 S6 14 類の一般的構成法 (C3/F4 は探索 witness; 構成理論なし)。
- mass 公式 `Σ_{[X]:C} 1/|Aut| = |C|P_C(q)/51840` と同型類の数 (次にやるなら面白い)。
- q=5 の class-level 強化、q≥6 の class-level。
- P_C の因子 (q−2, q+1, q²−q+1 など) の幾何的意味。

## ファイル

- 実験: `research/experiments/w3q-sixer-stabilizer-20261218/`
  - 新規: `field_spectrum.py`, `minimal_field_witnesses.py`, `search_c3_f4.py`,
    `class_power_map.py`, `verify_minimal_witnesses.py`, `opencode_brief_20261222.md`
  - 出力: `output/field_spectrum.json`, `output/minimal_field_witnesses.json`,
    `output/c3_f4_witness.json`, `output/c3_f4_search.log`, `output/class_power_map.json`,
    `output/verify_minimal_witnesses.json`, `output/opencode_field_answers_20261222.md`
  - 更新: `run.py` (FIELDSPEC/* 10, MINWIT/* 7, POWERMAP/* 8 ゲート追加),
    `test_sixer.py` (FieldSpectrumTests, MinimalFieldWitnessTests, PowerMapTests)
- 知識: `K2948` (定義体スペクトル), `K2949` (最小体 witness)
