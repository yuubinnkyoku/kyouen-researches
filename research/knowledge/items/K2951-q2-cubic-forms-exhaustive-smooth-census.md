---
id: K2951
title: "q=2 の三次形式 2^20−1 の全数走査: 滑らかな形式は 322,560 個 (=|GL4(F2)|·2^4) で、類別は (7/18)|C|P_C(2) と 25 類すべてで厳密一致。一方 (t1..t4) キー一致は滑らかさを意味しない — 候補 515,895 のうち 193,335 は特異 (F2: 192,375・F8: 960) で、模倣は C15・C23・C25 にだけ現れる。滑らか ⟺ キー一致 かつ F2,F4,F8,F16 で偏微分の共通零点なし"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "exhaustive enumeration of all cubic forms over F_2: 322560 smooth forms"
- "the (t1,t2,t3,t4) class-key match is not a smoothness test"
- "singular cubic forms that mimic a Frobenius class key at q=2"
- "F_2 の三次形式全数走査と滑らかな形式の完全な類別"
relations:
- type: extends
  target: K2912
  note: "K2912 は exact formula の和則から滑らかな形式の割合 |GL4(F_q)|q^4/q^20 を予測し census と比較した。本項は q=2 で全 2^20−1 形式を走査し、滑らかな形式がちょうど |GL4(F2)|·2^4=322,560 個であること、類別が exact に一致することを全数で確かめる"
- type: depends_on
  target: K2591
  note: "(t1,t2,t3,t4) が Frobenius 類を決めること (class key)。q=2 では t1=(#F2−5)/2, t2=(#F4−17)/4, t3=(#F8−65)/8, t4=(#F16−257)/16"
- type: related
  target: K2900
  note: "F2 census の「不整合 8 個」(partial-smooth だが類キーに一致しない, t=(1,3,1,3)) は本項のキー一致候補には入らない。5 個の保存形式は滑らかな集合に含まれないことを確認"
- type: related
  target: K2950
  note: "本項の滑らかな形式集合が q=2 同型類 census (36 類) の入力"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/f2_iso_scan.cpp
  role: solver
  note: "全 2^20−1 形式を走査。F2,F4,F8,F16 の点数 (10-bit 分割の事前計算表) → トレースキー一致で候補化 → 4 偏微分の共通零点を F2,F4,F8,F16 で検査 (g++ -O3, 30 s)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f2_smooth_forms.txt
  role: data
  note: "322,560 行 (form 20-bit 整数, 類ラベル C6..C25)。output/f2_class_keys.txt (25 行) が (t1..t4) キー"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f2_iso_scan_stats.txt
  role: data
  note: "total_forms 1048575, candidates 515895, smooth 322560, singular_at_F2 192375, F4 0, F8 960, F16 0, 類別の cand_/smooth_ 数"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f2_isomorphism_classes.json
  role: data
  note: "form_enumeration 節に上記の構造化データ (candidate_counts / smooth_counts / smooth_counts_equal_exact_prediction)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "ISO2/* 10 ゲートのうち form enumeration 関係 (候補数・滑らか数・特異レベル・per-class 一致・F2 witness 18 個の所属)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/exact_smooth_f2_all.py
  role: verifier
  note: "322,560 個の滑らかな形式すべてを exact_smooth.is_smooth(engine='buchberger') で厳密検証 (点スキャンでなく 4 アフィンチャートの unit-ideal)。8 並列で 168 s"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/exact_smooth_f2_all.json
  role: data
  note: "n_forms=322560, all_smooth=true, n_not_smooth=0, linear_engine_sample (200 個) も全部 smooth, 負の対照 (不整合 5 形式) は全部 not smooth"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/exact_smooth_f2_all.log
  role: log
  note: "Buchberger 全数検証の実行ログ"
---

## 設定

`F_2` 上の三次形式 (20 係数, `census.MONO` の順) を 20-bit 整数 `c` で表す。
`c=0` を除く `2^20−1 = 1,048,575` 個を**全数**走査した。

- 点数: `#X(F_{2^k})` (k=1..4) から `t_k=(#X(F_{2^k})−1−2^{2k})/2^k` を計算。
  `q=2` では `t1=(#F2−5)/2`, `t2=(#F4−17)/4`, `t3=(#F8−65)/8`, `t4=(#F16−257)/16`。
- `(t1,t2,t3,t4)` が 25 類の class key (`output/f2_class_keys.txt`, K2591) に一致する形式を
  **候補**と呼ぶ。候補でなければ滑らかでない (滑らかな曲面は必ず class key を持つ)。
- 候補については 4 偏微分 `∂F/∂x0..∂F/∂x3` が `F_2, F_4, F_8, F_16` のどれかに
  共通射影零点を持つか (＝特異点があるか) を検査し、持たないものを「滑らか」とした。
  (標数 2 では `Σ x_i ∂_i F = 3F = F` なので、偏微分の共通零点は自動的に X 上の特異点。)

## 結果

- **候補 (class key 一致) は 515,895 個。そのうち滑らか (F16 まで特異点なし) は 322,560 個。**
- **`322,560 = |GL4(F2)|·2^4 = 20160·16`** で、exact formula の和則による滑らかな形式の
  予測 (K2912) と一致。さらに**類別が全 25 類で `(7/18)|C|P_C(2)` に厳密一致**:

  | 類 | 滑らかな形式数 | 類 | 滑らかな形式数 |
  |---|---|---|---|
  | C6 | 1680 | C18 | 11340 |
  | C7 | 16800 | C19 | 420 |
  | C8 | 15120 | C20 | 75600 |
  | C11 | 840 | C21 | 1120 |
  | C12 | 840 | C22 | 11200 |
  | C13 | 45360 | C23 | 13440 |
  | C14 | 40320 | C24 | 23520 |
  | C15 | 40320 | C25 | 24192 |
  | C16 | 28 | C17 | 420 |

  和 = 322,560。C1–C5, C9, C10 は 0 (`P_C(2)=0`, K2948)。

- **class key 一致は滑らかさを意味しない**: 候補 515,895 のうち **193,335 は特異**。
  特異点の最初の体は F2 が 192,375、F8 が 960、F4・F16 は 0。
  模倣が出るのは **C15・C23・C25 の 3 類だけ**:
  C15: 候補 129,360 / 滑らか 40,320 (差 89,040)、
  C23: 109,335 / 13,440 (差 95,895)、
  C25: 32,592 / 24,192 (差 8,400)。他の 15 類 (存在する類) は候補=滑らか。
- 滑らかな集合は GL4(F2) 作用で閉じている (生成元 2 個で確認)。また
  `minimal_field_witnesses.json` の F2 witness 18 個がすべて滑らかな集合に含まれ、
  ラベルも一致する。K2900 の不整合形式 5 個 (保存分) は滑らかな集合に含まれない。

### 完全性の論法 (厳密検証つき)

`S_our` を上の手続きで得た集合 (322,560 個) とする。

- **`S_smooth ⊆ S_our`**: 任意の滑らかな形式は class key を持ち
  (`(t1..t4)` は K2591 の 25 類のキーのどれか)、どの拡大上にも特異点を持たないので
  `S_our` に含まれる。
- **`S_our ⊆ S_smooth`**: `exact_smooth_f2_all.py` が 322,560 個すべてについて
  `exact_smooth.is_smooth(form, 2, engine="buchberger")` を実行し、**全部 True**
  (n_not_smooth=0; 168 s, 8 workers)。Buchberger は 4 アフィンチャートの
  unit-ideal を完全に判定する (点スキャンではないので高い次数の特異点も見逃さない)。
  対照: 不整合 5 形式は全部 not smooth、`linear` エンジンによる 200 個の標本も全部 smooth。

よって **`S_our = S_smooth`** が両方向で厳密に成り立つ (exact formula の和則
`|S_smooth|=|GL4(F2)|·2^4` は事後的な一致確認になる)。上の類別は q=2 の滑らかな
三次形式の完全な census である。

## 検証

- ゲート `ISO2/*` (10 個) と `EXSMOOTH2F/*` (3 個)、テスト `F2IsoClassesTests` (3 個)・
  `ExactSmoothF2Tests` (2 個)。
- 滑らかな形式の総数・類別は exact formula の独立な予測と一致。
- 322,560 個すべてが Buchberger の厳密な unit-ideal 判定で smooth (点スキャン非依存)。
- 全 18 個の F2 witness が集合に含まれることを確認。
- 候補の特異性は偏微分の共通零点 (F2/F4/F8/F16 の全射影点, 15/85/585/4369 点) で判定;
  特異点を見つけた形式はその点を証人として持つ。

## 限界

- 候補段階の特異性検査は F16 までだが、残った 322,560 個は Buchberger の厳密判定で
  全部滑らかと確認済み (上記)。よって「F16 までで見えない特異点」の心配はない。
- 全数走査は q=2 のみ (2^20)。q=3 は 3^20 で同様の全数は非現実的。
- 「滑らかな集合」の同型類への落とし込みは K2950 (GL4(F2) 作用の軌道)。
- 20 係数の辞書順・20-bit の対応は `census.MONO` に依存する (実装の詳細)。
