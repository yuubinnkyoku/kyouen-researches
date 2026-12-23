---
id: K3064
title: "**E6 ルート系・double-six スキーム: 72 sixers ≅ 72 E6 roots、36 double sixes ≅ 36 ±root pairs**: 27-line 置換から NS 上の線形写像を復元し e6.roots() の 72 ルートへ作用させると **root cycle type = sixer cycle type (25/25 一致)**。36 double sixes (partner sixer: 各直線が相手の 5 本と交わる一意な sixer; 36 対, generic disjoint 720 対は profile (2,2,2,5,5,5)) の cycle type は 36 ±root pair と 25/25 一致。**π36 = 1 + χ15'(row8) + χ20(row11)**、**π72 = π36 + χ6(row3) + χ30(row15)**。double-six zeta は 24 型 (C5/C18 のみ衝突)、36 と 45 の 2 スキームで 25 類を分離。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "72 sixers are isomorphic as a W(E6)-set to the 72 roots of E6; root cycle types equal sixer cycle types for all 25 classes"
- "36 double sixes correspond to the 36 antipodal root pairs {+alpha,-alpha}; cycle types agree for all 25 classes"
- "double-six permutation character pi36 = 1 + chi15' + chi20; pi72 = pi36 + chi6 + chi30"
- "double-six zeta has 24 distinct types with sole collision C5/C18; (36,45) separates all 25 classes"
relations:
- type: extends
  target: K3062
  note: "72-sixer zeta (K3062) の概念的理由: sixer スキーム = E6 root 系 (72 roots); root fixed counts = sixer fixed counts"
- type: extends
  target: K3063
  note: "π36 = 1+χ15'+χ20 (ATLAS index36 と一致) と π72 = π36+χ6+χ30; 45-plane 分解と合わせる"
- type: related
  target: K3054
  note: "root 固定点数は g^n の eigenvalue-1 重複度を読む; χ_C の cyclotomic profile (K3054) と整合"
- type: related
  target: K3061
  note: "sixers≅roots, double sixes≅±root pairs の文献同定 (Schläfli graph, Manivel); sixer 分離性は先行研究なし (muse)"
- type: related
  target: K3055
  note: "zeta は Frobenius 類を決めるが F_q-同型類は決めない (K3055) — 置換スキームでも同様"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/root_double_six_zeta.py
  role: solver
  note: "25 類代表の 27-line perm から NS 線形写像を復元し 72 roots/36 root pairs に作用; 36 double-six を partner 条件で構成し sixer 作用から cycle type; π36/π72 分解; zeta 型"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/root_double_six_zeta.json
  role: data
  note: "rows 25 (cycle_type_72_roots, cycle_type_36_doublesix, cycle_type_72_sixers, cycle_type_36_rootpairs, zeta, fixed), character_decompositions, disjoint_sixer_pair_profiles, distinct_doublesix_zeta_types 24, collisions [[C18,C5]], pair_36_45_distinct 25, checks 10 all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/root_double_six_zeta.log
  role: log
  note: "実行ログ: root==sixer True, rootpair==doublesix True, pi36, pi72, disjoint profiles, ds distinct 24, pair36+45 distinct 25"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "ROOTDS/* ゲート"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/opencode_scheme_muse_answer.md
  role: verifier
  note: "muse が独立に root cycle type = sixer, root-pair = double-six, π36=1+15'+20 を計算; 文献 (Schläfli graph, Manivel, ATLAS index36) を照合"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/opencode_scheme_ds_answer.md
  role: verifier
  note: "deepseek 独立計算は 3 scheme の範囲; root/double-six は別途確認 (追記)"
---

## 設定

E6 ルート系: e6.roots() は E6 格子 h^⊥ の 72 ルート (v.v=−2, v.h=0) を返す。
± で閉じており、反対称ペア {±α} は 36 個。

- **72 sixers** (6 本の pairwise skew な直線) と **72 E6 roots** は W(E6)-集合として
  同型 (文献: Brouwer の Schläfli graph page は 72 個の 6-clique が E6 root system を
  成すと述べる; Manivel math/0507118 は double sixes ↔ ±root pairs を述べる)。
- **36 double sixes**: sixer S に対し、S の各直線が T の 5 本と交わる (1 本と skew)
  ような sixer T が一意に存在する (partner)。36 対 {S,T} が double sixes。
  全部の disjoint sixer 対は 756 対で、profile (5^6) が 36 対 (partner)、
  残り 720 対は profile (2,2,2,5,5,5) (muse の計算と一致)。

本項目は、27-line permutation から NS (rank 7) 上の線形写像を復元して root と
root-pair に作用させ、sixer / double-six の cycle type と比較する。

## 結果 (root_double_six_zeta.py)

### 1. roots と sixers の cycle type 一致 (25/25)

27 本の直線ベクトル (7 次元 NS) のうち独立な 7 本で 7×7 線形写像 M を復元
(M·line_i = line_{perm(i)}; 全 27 直線で検証)。この M を 72 ルートに作用させると:

- **root cycle type = sixer cycle type: 25/25 クラスで一致** (25/25; 不一致 0)。
- fixed root 数 = fixed sixer 数 (全 25 類); 重み付き和 Σ_C |C|·fixed = 51840。
- したがって 72-root scheme の zeta は K3062 の 72-sixer zeta と同一
  (25 型、全クラス分離)。「sixer zeta が分離する」ことの概念的理由は
  root 固定点数が g^n の eigenvalue-1 重複度 (χ_C の cyclotomic profile, K3054) を
  読むことにある (muse の説明)。

### 2. double sixes と ±root pairs の cycle type 一致 (25/25)

- 36 ±root pair の cycle type = 36 double-six の cycle type: **25/25 一致**。
- double-six fixed 数 (q=2): C1:36, C2:8, C16:16, C17:4, C18:2, C19:6, C5:2,
  C20:0, C13:0。重み付き和 Σ|C|·fixed = 51840。
- double-six zeta 型: **24 種**、唯一の衝突 **C5/C18** (両者同じ cycle type
  [4⁷,2]; fixed 2)。π45 は C5/C18 を分けるので、**36 と 45 の 2 スキームで 25 類を
  完全分離** (pair_36_45_distinct = 25)。27-line の 4 衝突は 45 で解ける。
- zeta 例: C1 Z36=(1−T)^−36; C16 Z36=(1−T)^−16(1−T²)^−10;
  C20 Z36=(1−T⁴)^−3(1−T⁸)^−3; C13 Z36=(1−T⁶)^−2(1−T¹²)^−2。

### 3. 置換キャラクタの関係

- **π36 = 1 + χ15'(row 8) + χ20(row 11)** (degree 36; ATLAS U4(2).2 の index 36 行
  1a+15b+20a と一致; muse 照合)。multiplicity-free。
- **π72 = π36 + χ6(row 3) + χ30(row 15)** (character として全 25 類で成立;
  これは K3063 の π72=1+χ6+χ15'+χ20+χ30 と同値)。
- 幾何的説明 (muse): partner involution は W(E6)-同変なので
  C^72 = C^36_sym ⊕ C^36_anti、C^36_sym ≅ π36 (double sixes への pullback)、
  anti 部分の character は π72−π36 = χ6+χ30。これが π72 の形の最もきれいな導出。
- π45 = 1+χ20+χ24 は K3063; (36,45) の組で 25 類を分離。

## 検証

- ゲート `ROOTDS/*` (run.py)、テスト `RootDoubleSixTests`。
- lead 計算: e6.enumerate_group による 25 類代表、M 復元、root/root-pair の作用、
  double-six partner 構成、character 内積分解。
- opencode muse が独立に root/root-pair/double-six の cycle type と π36 を計算し
  本項目と一致 (muse answer §3.4–3.5)。文献 (Brouwer Schläfli graph, Manivel,
  ATLAS index36) も照合。
- opencode deepseek の独立計算は 3 scheme (K3062) が範囲; root/double-six は
  muse と lead の二重計算 (必要なら追加 subagent 確認; 追記)。

## 限界

- roots≅sixers の同型は、本項目では「全 25 類で cycle type が一致」までを有限計算で
  確認した; 明示的な全単射の構築は行っていない (文献の同定に依拠)。W(E6) は
  位数 51840 の群で、両方とも次数 72 の推移的集合; 一致は強い証拠。
- double-six の partner 条件は「S の各直線が T の 5 本と交わる」で定義した
  (36 対; generic disjoint 720 対と区別)。これは tritangent の「3 直線が 1 点で
  交わる」ではなく、class sum による characteristic-free な定義 (muse の注意)。
- 分離能は 25 抽象クラス; 固定 q では present 制限 (K3062 の 1b) — q=2 では
  45-plane zeta は 17 型 (C18/C19), sixer zeta は 18 型。
- 文献の a/b (ATLAS 24a/24b, 15b) と row 12/13, row 8 の正確な対応は未確定 (muse)。
