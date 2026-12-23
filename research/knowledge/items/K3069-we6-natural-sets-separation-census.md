---
id: K3069
title: "**W(E6) 自然集合 10 種の分離能 census**: 27 lines,36 double sixes,45 tritangent planes,72 sixers,135 intersecting pairs,216 skew pairs,351 all pairs,135 line-in-plane flags,432 sixer-line flags,432 DS-line flags の cycle type を全 25 類で計算。distinct 数: 20,24,24,**25**,23,23,20,23,20,20 — **単独で 25 類を分離するのは 72 sixers のみ**; 45 対中 24 対が分離。**135 flags ≅ 135 intersecting pairs** ((l∈P={l,m,n})↦{m,n})、**432 sixer-line ≅ 432 DS-line**; 351 pairs = 135⊔216。π135=1+6(3)+2·20(11)+24(13)+64(20), π216=1+6(3)+15(8)+2·20(11)+30(15)+60(17)+64(20), πflag=π135, π432=1+2·6(3)+15(6)+15(8)+3·20(11)+2·30(15)+60(17)+2·64(20)+81(23); 有限スキーム zeta も保存。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "separation-power census of 10 natural finite W(E6)-sets; only the 72 sixers separate all 25 classes"
- "135 line-in-plane flags are W(E6)-equivariantly isomorphic to 135 intersecting pairs of lines"
- "432 sixer-line incidences are W(E6)-equivariantly isomorphic to 432 double-six-line incidences"
- "permutation characters of intersecting pairs 135 and skew pairs 216 of the 27 lines"
relations:
- type: extends
  target: K3062
  note: "27 lines/36 DS/45 tri/72 sixers の分離能に、pairs/flags/incidences を追加した census"
- type: extends
  target: K3064
  note: "36 double sixes, 72 roots≅sixers, 432 DS-line flags の同定と整合"
- type: extends
  target: K3066
  note: "signed rootct (=72 sixers) が分離する理由; 他の自然集合は粗い (72 sixers のみ単独分離)"
- type: related
  target: K3063
  note: "π27/π36/π45/π72 の分解に、π135/π216/π351/πflags/π432 を追加"
- type: related
  target: K3065
  note: "配置点数の平均・2次モーメントの π_S として使える (135/216/flag も同様に計算可能)"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/we6_set_census.py
  role: solver
  note: "W(E6) を列挙し 10 自然集合の cycle type を全 25 類で計算; 分離能・衝突・char 分解・W-同変同型・和集合関係・zeta"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/we6_set_census.json
  role: data
  note: "schemes 10, sizes, cycle_types 25x10, distinct_counts, collisions, character_decompositions, single_separating_sets ['sixers72'], pair_separating (24), zeta_functions_of_incidence_schemes, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/we6_set_census.log
  role: log
  note: "実行ログ: 10 sets の distinct/collisions, single separating ['sixers72'], pair count 24, 分解, checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "WE6CENSUS/* ゲート (追加予定)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/opencode_brief_round4_ds_verify_20261224.md
  role: source
  note: "round 4 deepseek brief (free usage limit で回答未完了; 予備 flint が部分確認)"
---

## 設定

立方曲面に付随する自然な有限 W(E6)-集合:
27 lines / 36 double sixes (partner sixers) / 45 tritangent planes / 72 sixers /
135 intersecting line pairs / 216 skew line pairs / 351 all unordered pairs /
135 line-in-plane flags / 432 sixer-line incidences / 432 double-six-line incidences。

各集合 S について全 25 類の cycle type c_m を W(E6) 51840 元の作用から計算し、
- 分離能 (distinct cycle type 数): 25 類を何型に分けるか
- 有限スキーム zeta Z_S(T)=∏_m(1−T^m)^{−c_m}
- 置換キャラクタ π_S の既約分解
- 集合間の W(E6)-同変同型
を調べた。

## 結果 (we6_set_census.py)

### 1. 分離能 census (25 類)

| set | size | distinct cycle types | collisions |
|---|---:|---:|---|
| 27 lines | 27 | **20** | [C10,C12,C23], [C11,C9], [C17,C3], [C19,C5] |
| 36 double sixes | 36 | 24 | [C18,C5] |
| 45 tritangent planes | 45 | 24 | [C18,C19] |
| **72 sixers** | 72 | **25** | **なし (全類分離)** |
| 135 intersecting pairs | 135 | 23 | [C10,C12], [C11,C9] |
| 216 skew pairs | 216 | 23 | [C10,C12], [C11,C9] |
| 351 all pairs | 351 | 20 | 27 lines と同じ 4 衝突 |
| 135 line-in-plane flags | 135 | 23 | 135 intersecting pairs と同じ |
| 432 sixer-line flags | 432 | 20 | 27 lines と同じ 4 衝突 |
| 432 DS-line flags | 432 | 20 | 27 lines と同じ 4 衝突 |

- **単独で 25 類を全分離するのは 72 sixers のみ** (10 集合中)。
  72 roots は sixers と同じ W(E6)-集合 (K3064) なので同じく分離。
- 10 集合の 45 対のうち、**24 対が 2 集合の組で 25 類を分離**する。
  (72 sixers を含む 9 対は当然分離; 残り 15 対が分離。)
- 大きい集合 (135/216/351/432) が必ずしも分離しない: cycle type は
  "g のべきの固定点数" を読むが、charpoly の全固有値は読まないため。
  72 sixers = signed E6 roots がたまたま 25 類を分離 (K3066)。

### 2. 置換キャラクタ分解 (row index 0-based; 全成分 multiplicity-free とは限らない)

| set | decomposition |
|---|---|
| 27 lines | 1 + χ6(3) + χ20(11) |
| 36 DS | 1 + χ15'(8) + χ20(11) |
| 45 tri | 1 + χ20(11) + χ24(13) |
| 72 sixers | 1 + χ6(3) + χ15'(8) + χ20(11) + χ30(15) |
| 135 int pairs | **1 + χ6(3) + 2·χ20(11) + χ24(13) + χ64(20)** |
| 216 skew pairs | **1 + χ6(3) + χ15'(8) + 2·χ20(11) + χ30(15) + χ60(17) + χ64(20)** |
| 351 all pairs | 2·1 + 2·χ6(3) + χ15'(8) + 4·χ20(11) + χ24(13) + χ30(15) + χ60(17) + 2·χ64(20) |
| 135 flags | π135 と同じ |
| 432 sixer-line / DS-line | 1 + 2·χ6(3) + χ15(6) + χ15'(8) + 3·χ20(11) + 2·χ30(15) + χ60(17) + 2·χ64(20) + χ81(23) |

- π135 = πflags135 の一致は下記の W-同変同型から。
- 351 all pairs の分解は π135+π216 (disjoint union) と一致。
- 完全な 25×10 cycle type・zeta 文字列は `output/we6_set_census.json` の
  `cycle_types` / `zeta_functions_of_incidence_schemes` にある。

### 3. W(E6)-同変同型 (生成元で equivariance を検証)

- **135 line-in-plane flags ≅ 135 intersecting pairs**:
  flag (line l in plane P={l,m,n}) ↦ pair {m,n} (other two lines). 全単射かつ
  W(E6)-同変 (生成元で確認; 従って全群) → cycle type・π が一致。
- **432 sixer-line incidences ≅ 432 DS-line incidences**:
  (sixer S, line l∈S) ↦ (S を含む一意な double six {S,S'}, l). 全単射・W-同変。
- **351 all pairs = 135 intersecting ⊔ 216 skew** (cycle type の和集合).
- 36 double sixes = 36 ±root pairs (K3064); 72 sixers = 72 signed roots (K3064).

## 検証

- ゲート `WE6CENSUS/*` (run.py)、テスト `We6SetCensusTests`。
- 全 action の bijectivity、char 分解の整数性・再構成、distinct/collision 数を check。
- **round 4 の subagent 状況**: `opencode/deepseek-v4.1-flash-free` と
  `opencode/muse-ember-1.1-free` は round 4 では **"Free usage limit reached"** で
  回答未完了 (deepseek は data 読み込み途中、muse は文献検索途中)。
  予備の `opencode/flint-v1.1-free` に独立検証を依頼したが、時間・Windows パス
  問題により完全な独立再計算は未完 (集合構成: planes 45, sixers 72, DS partner
  pairs 36, union sizes 12 と `we6_set_census.py` 出力の再現までは確認)。
  従って本項目の数値は lead 計算 + script 内自己チェック (bijection・整数性・
  同変同型・和集合) による; 独立 subagent による完全再計算は次回課題。
- round 1–3 の deepseek/muse 検証資産 (K3054–K3066) は保持。

## 限界

- 「自然な集合」は本項目で選んだ 10 種のみ; W(E6)-集合は他にも多数ある
  (部分群の coset 等)。「72 sixers のみが単独分離」はこの 10 種に限る。
- 分離能は 25 類の有限計算; 固定 q では present 制限 (K3062 の 1b) がある。
- cycle type の計算は W(E6) の 51840 元を直接列挙 (e6.py の group/lines/meet と
  sixer/tritangent 構成を再利用); 独立再計算は round4 では未完 (quota/時間)。
- "分離" は cycle type が異なるという意味 (permutation character の一致だけでは
  分離を意味しない; 例: 135 flags と 135 int pairs は π も cycle type も一致)。
