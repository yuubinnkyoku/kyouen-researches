# W91: 知識統合ラウンド2(W80〜W90 の結果を K 項目化)
- 日付: 2026-12-17
- 作業場所: full clone(カレントディレクトリ)
- 位置づけ: W79 統合(K1730〜K1733)の後続。W80/W81/W82/W83/W84/W85/W86/W87/W88 と W76 を K 項目へ統合する。W89(k=93..96)・W90(p≈10000 帯)は別作業・稼働中として対象外。
- 方針: 既存の反証 status は維持し、新しい有限計算・機構・構造解析を独立 K 項目と相互参照で反映した。数値は **実測 / 仮定 / 推定 / 予想** を区別し、UNKNOWN を UNSAT と書かない。push はしない。
- 採番: 新規は **K1958・K1959・K1960** の 3 件。K1730 が既に参照していた K1959 を正式化し、参照切れを解消した。

## 0. 要旨(結論を先に)
1. **制限版 C1 は k=4..92 の計算依存部分まで拡張済み。** W80(k=85..88, p=10459)と W83(k=89..92, p=11411)のテンプレートコア UNSAT(DRAT VERIFIED)・実 CNF UNSAT(DRAT VERIFIED)・`p0` 表を K1731 に統合した。K1731 は既に W83 までの内容へ更新されていた(本ラウンドで確認)。
2. **C2 の mod 4 分離機構を K1958 として新規追加。** `A=4^{-1} mod p` の整数代表によるキャリー条件 `w(w+1)≥p−A` から、境界式 `(2k+1)²≥3p`(p≡3 mod 4) と `(2k+1)²≥p`(p≡1 mod 4)、漸近定数 `√3/2≈0.866025` と `1/2` が導かれる。20 素数+6 素数+2 素数の計 **28 素数**で `k*` が一致し、P3/P5 は支持された(p≈19991/19993 のグローバル `K1_contig` は UNKNOWN)。K1732 を更新し、p≡3 支持を 13 点・p≡1 を 6 点に反映した。
3. **W* プラトーを K1959 として新規追加。** p=2207 の `W*(k)` は k=9 で ∞、k=10..12 で 1081(DRAT VERIFIED 3 点)、k=13 で 11(DRAT VERIFIED)。1081 の 3 連続プラトーは **p=2207 固有**(閾値対 t=22 が一定)であり、k=13 の `W*=11` は p=2531/2647/3251 でも共通の p 非依存近傍 core。他 3 素数の k=10..12 は約 1100–1490 の巨大窓(UNSAT はソルバ判定のみ、DRAT 未生成)。W82 の「τ_B=∞」は全窓で有限に訂正された。
4. **candidate-B witness 構造を K1960 として新規追加。** p=2207 SAT 7 点の witness はすべて空対 3 個の極大独立集合。補集合 1105/1105 点がブロックされ、空対を埋める 6+8=14 通りはすべて不安全。よって equality 形へ局所昇格できない。K1733 に他素数 100k grid 33/33(SAT 0、UNSAT 26 DRAT VERIFIED、UNKNOWN 7)と、W82/W85 の 1M/2M 未回収(UNKNOWN)を追記した。
5. **`check.py`**: 本ラウンド前は 715 items / 2390 errors(K1730→K1959 の参照切れ 1 件を含む)。本ラウンド後は **716 items / 2389 errors / 0 warnings** で、新規 K 項目・更新に由来するエラーは **0**。既存 2389 errors は本作業前から存在するもの(dict 型 alias、artifact 欠落、broken local link 等)で触れていない。詳細は §3。
6. **push 案**: 5 バッチ・**442 ファイル・約 1.30 MiB**(添付の W91 ログ込み)。巨大 edge / DRAT proof / CNF / コンパイル済みバイナリは除外する(§4)。

## 1. 新規・更新 K 項目

| K | 種別 | kind / status | 内容 |
|---|---|---|---|
| K1958 | 新規 | proposition / computed | C2 の `4^{-1}` キャリー境界・mod 4 別境界式・漸近定数・28 素数一致・P3/P5 支持 |
| K1959 | 新規 | proposition / computed | `W*=τ_B` の厳密値、1081 プラトーは p=2207 固有、k=13 は 4 素数共通 `W*=11`、k=10..12 は非局所 core |
| K1960 | 新規 | proposition / computed | candidate-B SAT witness は空対 3 の極大独立集合(補集合 1105 全ブロック、14 通り不安全) |
| K1732 | 更新 | proposition / refuted | W81/W86 の 10 素数を追加、p≡3 full 走査 13 点・p≡1 6 点、K1958/K1959 へ参照追加 |
| K1733 | 更新 | proposition / refuted | W76 の他素数 100k grid 33/33、W82 の未回収 UNKNOWN、K1959/K1960 を追記 |
| K1731 | 既存(確認) | proposition / refuted | W80/W83 の k=85..92 が既に統合済み(k=4..92)。本ラウンドでは追記なし |
| K1730 | 既存(参照先解決) | proposition / needs-review | 参照していた K1959 を正式化。本文は変更なし |

### 1.1 K1958: C2 mod 4 機構(実測と導出)

- **導出**: `(h+1)²≡4^{-1} mod p`。`A` を `4A≡1 mod p`、`0<A<p` の整数代表とすると、
  キャリー条件は `w(w+1)≥p−A`。p≡3 mod 4 は `A=(p+1)/4` で `(2w+1)²≥3p`、
  p≡1 mod 4 は `A=(3p+1)/4` で `(2w+1)²≥p`。`√−1` は導出に不要。
- **有限監査(実測)**: W84 の 20 素数(既存 13+新規 7)で `k*` が予測式に一致。
  W86 の 6 素数(p=2609,2621,2659,2663,8009,8011)で `K1_contig=k*−1`、
  mod 8 の 4 類すべてで分裂なし、p=8009 は 0.491658→1/2、
  p=8011 は 0.860295→√3/2。W88 の p=19993(`k*=71`)・p=19991(`k*=122`)は
  局所窓が `k*−1` で完全一致し `k*` で `only_model=4`。計 28 点で反例なし。
- **K1732 側の更新**: p≡3 full 走査は W81 の 3011(47, 0.85653)・
  3163(48, 0.85348)・3371(49, 0.84395) と W86 の 2659/2663/8011(44/44/77)で
  13 点。p≡1 は 3037(27, 0.48994) と W86 の 2609/2621/8009(25/25/44)で
  6 点、帯は 0.4746–0.4917 に揃う。**文字どおりの C2(p≥2000)は反証のまま。**
- **限界**: P2 は全称予測で未証明。p≈20000 のグローバル `K1_contig` は UNKNOWN。
  W86 の 8009/8011 edge は `opt` 版のみ(`fast` との byte 一致なし)。

### 1.2 K1959: W* プラトーと非局所 core(実測)

| p | h | k=10 | k=11 | k=12 | k=13 | DRAT |
|---:|---:|---:|---:|---:|---:|---|
| 2207 | 1103 | 1081 | 1081 | 1081 | 11 | 4 点 VERIFIED |
| 2531 | 1265 | 1201 | 1222 | 1222 | 11 | 未生成 |
| 2647 | 1323 | 1109 | 1123 | 1111 | 11 | 未生成 |
| 3251 | 1625 | 1487 | 1472 | 1469 | 11 | 未生成 |

- p=2207 k=9 は全窓 W=1103 が SAT(大域 witness 投射、節検査違反 0)で `W*=∞`。
- **1081 の 3 連続は p=2207 固有**(t=22 一定)。p=2531 の k=11,12 は
  t=43 で 1222 の 2 連続、p=2647/3251 は 3 点とも異なる。
- k=13 は 4 素数共通で 386 節・12 対・conflicts=618、相対ラベル model_sha 同一。
- W82 の W=1050/1080 SAT・W=1103 UNSAT により、k=10..12 の UNSAT は
  窓幅 1,050 超の非局所 core。W76 の `τ_B=∞` は W≤120 の観測だった。
- 他 3 素数の W* は Cadical195 の UNSAT 判定のみ(DRAT 未検証)。

### 1.3 K1960: candidate-B witness 構造(実測)

- SAT 7 点(k=7,8,9,41..44)はすべて 1102 点、contains_0、B=1(d=h−k)、N=3、
  禁止四つ組 0。空対位置・L/H 選択は 7 点間で大きく異なり共通テンプレートなし
  (共通点は 9 点、和集合 2199 点)。
- 補集合 1105/1105 点がブロックされ、空対 1 個を埋める 6 通りは 0/6、
  3 空対を各 1 側で埋める 8 通りは 0/8 が安全。equality 形(空対 0)へ
  局所昇格できない。
- 他素数 100k grid 33/33 は SAT 0、UNSAT 26(DRAT VERIFIED)、UNKNOWN 7。
  p=2207 の SAT 辺境は 100k では再現しない。
- W82 の detached 1M/2M 7 点は receipt なしで **UNKNOWN**(SAT witness 0)。
- 構造解析は p=2207 の 7 点のみ。他素数で SAT なしのため横断比較はできない。

## 2. 数値の区別

- **導出(代数的)**: キャリー条件 `w(w+1)≥p−A` と境界式。
- **実測**: W80/W83 の k=85..92 コア/実 CNF UNSAT・DRAT、W84/W86/W88 の
  `k*` 一致、W85/W87 の W* と SAT model 節検査、W76 の witness 構造と
  補集合ブロック、W76 の 100k grid、W82 の広窓 SAT/UNSAT。
- **DRAT VERIFIED**: p=2207 の W=1081(k=10,11,12)と W=11(k=13)、
  W80/W83 のコア・実 CNF、W76 の他素数 100k UNSAT 26 点。
- **ソルバ判定のみ(DRAT 未生成)**: p=2531/2647/3251 の W* の UNSAT 側。
- **推定/予想**: `K1_contig=k*−1` の一般化、p≈20000 のグローバル K1、
  P2 の全称予測、`W*=h−t` の一般化。
- **UNKNOWN**: W86 の 12000 帯・10007/10009、W88 のグローバル K1、
  W82 の未回収 1M/2M 7 点、他素数の SAT 不在(1M 未測定)。

## 3. check.py の結果

- 作業前: `715 items; 2390 errors; 0 warnings`。内 1 件は
  `ERROR: K1730: unknown relation target: K1959`(本ラウンドで K1959 を作成して解消)。
- 新規項目作成・既存更新後: **`716 items; 2389 errors; 0 warnings`**。
  新規・更新に由来するエラーは 0、エラー集合は作業前の既存 2389 件と同一。
- 途中で K1732/K1959 の YAML で `mapping values are not allowed here` が
  2 件出たが、`scope`/`evidence` の引用符を付けて解消済み。
- 既存エラーは本作業の範囲外(dict 型 alias、artifact 欠落、broken local link 等)。
- `build.py` は実行していない。既存 errors により生成段階へ進めないため。
  生成物(`research/knowledge/generated/`, root `README.md`)は未変更。

## 4. push 案

### 4.1 方針

- 5 バッチに分割。各バッチは 0.08–0.65 MiB 程度、合計 **441 ファイル・1355061 バイト(1.292 MiB)**(本ログを含む)。
- Git 管理外の巨大ファイルは除外する:
  - **禁止四つ組 edge テキスト**(`edges_*.txt`): w80 `edges_10459.txt`
    275,680,582 B、w83 `edges_11411.txt` 333,438,976 B、
    w81 4 素数 ~22–28 MB ずつ、w86 6 素数 ~16–160 MB ずつ、
    w81-restriction 21.9 MB。合計 ~1.1 GB。理由: 数式から再生成可能な
    中間データで、push サイズ制限を大きく超える。
  - **DRAT proof / CNF 本体**: w85 の `proof.drat.gz`(55.5/40.1/16.2 MB)と
    `input.cnf`/`input.cnf.gz`、w76 の `*-drat/proof.drat.gz`・`input.cnf`・
    `input.cnf.gz` など(除外計 ~205 MB)。理由: 再生成可能な大容量証明・入力で、
    検証結果は `receipt.json` と `drat-trim.log` に残す。
  - **コンパイル済みバイナリ**(`forbidden_edges`, `fast_forbidden_edges2`,
    `verify_edges`, `forbidden_edges_fast`, `forbidden_edges_opt`):
    ソース(.cpp)を同梱するため除外。
- **W89(k=93..96)・W90(p≈10000 帯)は対象外**。`research/experiments/w89-*`,
  `w90-*`, `research/log/2026-12-17-c1-template-k93-96-omp.md`,
  `k97-100` は含めない。
- 巨大除外ファイルはローカルに残るが、push 対象には含めない。
  再生成手順は各 log の「受領書」節に記載。

### 4.2 バッチ概要

| バッチ | 内容 | ファイル数 | サイズ(bytes) |
|---|---|---:|---:|
| B01 | K 項目 7 件(新規 K1958–K1960、更新 K1732/K1733、既存 K1730/K1731)と W79/W91 統合ログ | 8 | 83065 |
| B02 | 制限版 C1: W80 k=85..88 と W83 k=89..92 のスクリプト・出力(巨大 edge 除外) | 47 | 102416 |
| B03 | C2 mod 4 機構: W81 制限版追加素数/W84 境界式/W86 予測検証/W88 大素数(巨大 edge 除外) | 42 | 138440 |
| B04 | C4 witness 構造と非局所 core: W76/W82(W76 の DRAT proof/CNF 本体を除外) | 248 | 352331 |
| B05 | W* プラトーと他素数: W85/W87(DRAT proof 本体を除外) | 96 | 678809 |
| **合計** | | **441** | **1355061** |

### 4.3 バッチ別ファイル一覧

各バッチは `git add -- <下記パス>` の想定。パスはすべて repo 相対。

#### B01 (8 files, 83065 bytes, 0.079 MiB)

```text
research/knowledge/items/K1730-lemma-s-local-core-width-tau-b.md	5722
research/knowledge/items/K1731-c1-template-determinant-boundary-refuted-restricted.md	10585
research/knowledge/items/K1732-c2-k1-contig-conjecture-refuted-mod4-restricted.md	7471
research/knowledge/items/K1733-c4-candidate-b-2207-status-restricted.md	9910
research/knowledge/items/K1958-c2-mod4-carry-boundary-asymptotics.md	6874
research/knowledge/items/K1959-taub-wstar-plateau-nonlocal-core.md	6925
research/knowledge/items/K1960-candidate-b-witness-maximal-independent-set.md	5898
research/log/2026-12-17-knowledge-integration-w59-w78-omp.md	29680
```

#### B02 (47 files, 102416 bytes, 0.098 MiB)

```text
research/experiments/w80-c1-template-k85-88-omp-20261217/fast_forbidden_edges2.cpp	2895
research/experiments/w80-c1-template-k85-88-omp-20261217/output/edge_validity_recheck.log	126
research/experiments/w80-c1-template-k85-88-omp-20261217/output/edges_10459.err	0
research/experiments/w80-c1-template-k85-88-omp-20261217/output/equality.log	3562
research/experiments/w80-c1-template-k85-88-omp-20261217/output/extend.json	1207
research/experiments/w80-c1-template-k85-88-omp-20261217/output/extend.log	1027
research/experiments/w80-c1-template-k85-88-omp-20261217/output/full_drat.json	559
research/experiments/w80-c1-template-k85-88-omp-20261217/output/full_drat.log	444
research/experiments/w80-c1-template-k85-88-omp-20261217/output/minimal_width_check.json	335
research/experiments/w80-c1-template-k85-88-omp-20261217/output/minimal_width_check.log	272
research/experiments/w80-c1-template-k85-88-omp-20261217/output/prime.json	517
research/experiments/w80-c1-template-k85-88-omp-20261217/output/prime.log	517
research/experiments/w80-c1-template-k85-88-omp-20261217/output/validate.json	248
research/experiments/w80-c1-template-k85-88-omp-20261217/output/validate.recheck.log	106
research/experiments/w80-c1-template-k85-88-omp-20261217/verify_edges.cpp	2567
research/experiments/w80-c1-template-k85-88-omp-20261217/w80_extend.py	8916
research/experiments/w83-c1-template-k89-92-omp-20261217/fast_forbidden_edges2.cpp	2895
research/experiments/w83-c1-template-k89-92-omp-20261217/output/edge_validity.json	126
research/experiments/w83-c1-template-k89-92-omp-20261217/output/edge_validity.log	0
research/experiments/w83-c1-template-k89-92-omp-20261217/output/edge_validity_recheck.log	126
research/experiments/w83-c1-template-k89-92-omp-20261217/output/edge_validity_self.log	126
research/experiments/w83-c1-template-k89-92-omp-20261217/output/edges_11411.err	0
research/experiments/w83-c1-template-k89-92-omp-20261217/output/equality.json	8043
research/experiments/w83-c1-template-k89-92-omp-20261217/output/equality.log	4140
research/experiments/w83-c1-template-k89-92-omp-20261217/output/equality.recheck.log	3658
research/experiments/w83-c1-template-k89-92-omp-20261217/output/equality.recheck2.log	3036
research/experiments/w83-c1-template-k89-92-omp-20261217/output/equality_newp_self.log	155
research/experiments/w83-c1-template-k89-92-omp-20261217/output/extend.json	1203
research/experiments/w83-c1-template-k89-92-omp-20261217/output/extend.log	1023
research/experiments/w83-c1-template-k89-92-omp-20261217/output/extend.recheck.log	1066
research/experiments/w83-c1-template-k89-92-omp-20261217/output/extend.recheck2.log	1068
research/experiments/w83-c1-template-k89-92-omp-20261217/output/full_drat.json	559
research/experiments/w83-c1-template-k89-92-omp-20261217/output/full_drat.log	488
research/experiments/w83-c1-template-k89-92-omp-20261217/output/full_drat.recheck.log	488
research/experiments/w83-c1-template-k89-92-omp-20261217/output/full_drat.self.log	488
research/experiments/w83-c1-template-k89-92-omp-20261217/output/minimal_width_check.json	335
research/experiments/w83-c1-template-k89-92-omp-20261217/output/minimal_width_check.log	272
research/experiments/w83-c1-template-k89-92-omp-20261217/output/minimal_width_check.recheck.log	316
research/experiments/w83-c1-template-k89-92-omp-20261217/output/prime.json	517
research/experiments/w83-c1-template-k89-92-omp-20261217/output/prime.log	517
research/experiments/w83-c1-template-k89-92-omp-20261217/output/prime.recheck.log	561
research/experiments/w83-c1-template-k89-92-omp-20261217/output/validate.json	248
research/experiments/w83-c1-template-k89-92-omp-20261217/output/validate.recheck.log	106
research/experiments/w83-c1-template-k89-92-omp-20261217/verify_edges.cpp	2567
research/experiments/w83-c1-template-k89-92-omp-20261217/w83_extend.py	8932
research/log/2026-12-17-c1-template-k85-88-omp.md	17521
research/log/2026-12-17-c1-template-k89-92-omp.md	18538
```

#### B03 (42 files, 138440 bytes, 0.132 MiB)

```text
research/experiments/w81-c2-mod4-omp-20261217/forbidden_edges.cpp	963
research/experiments/w81-c2-mod4-omp-20261217/logs/gen_3011.err	0
research/experiments/w81-c2-mod4-omp-20261217/logs/gen_3011.time	4
research/experiments/w81-c2-mod4-omp-20261217/logs/gen_3037.err	0
research/experiments/w81-c2-mod4-omp-20261217/logs/gen_3037.time	4
research/experiments/w81-c2-mod4-omp-20261217/logs/gen_3163.err	0
research/experiments/w81-c2-mod4-omp-20261217/logs/gen_3163.time	4
research/experiments/w81-c2-mod4-omp-20261217/logs/gen_3371.err	0
research/experiments/w81-c2-mod4-omp-20261217/logs/gen_3371.time	4
research/experiments/w81-c2-mod4-omp-20261217/logs/measure_all.log	1100
research/experiments/w81-c2-mod4-omp-20261217/w81_boundary_fresh.py	5186
research/experiments/w81-c2-mod4-omp-20261217/w81_measure.py	6871
research/experiments/w81-c2-mod4-restriction-omp-20261217/measure_3019.log	444
research/experiments/w81-c2-mod4-restriction-omp-20261217/w81_boundary_fresh.py	5246
research/experiments/w81-c2-mod4-restriction-omp-20261217/w81_measure_w57.py	7294
research/experiments/w84-c2-mod4-mechanism-omp-20261217/check_boundary_table.py	2122
research/experiments/w84-c2-mod4-mechanism-omp-20261217/local_window.py	4607
research/experiments/w84-c2-mod4-mechanism-omp-20261217/output/boundary_formula_check.json	3027
research/experiments/w84-c2-mod4-mechanism-omp-20261217/output/mod8_audit.json	2495
research/experiments/w84-c2-mod4-mechanism-omp-20261217/output/new_primes_audit.json	6239
research/experiments/w84-c2-mod4-mechanism-omp-20261217/output/validate_3037_3011.json	2516
research/experiments/w86-c2-prediction-test-omp-20261217/forbidden_edges_fast.cpp	2843
research/experiments/w86-c2-prediction-test-omp-20261217/forbidden_edges_opt.cpp	3040
research/experiments/w86-c2-prediction-test-omp-20261217/gen_edges.sh	395
research/experiments/w86-c2-prediction-test-omp-20261217/gen_edges_opt.sh	406
research/experiments/w86-c2-prediction-test-omp-20261217/logs/gen_5003.log	25
research/experiments/w86-c2-prediction-test-omp-20261217/logs/gen_5009.log	25
research/experiments/w86-c2-prediction-test-omp-20261217/logs/gen_8009.log	25
research/experiments/w86-c2-prediction-test-omp-20261217/logs/gen_8009_8011_opt.log	330
research/experiments/w86-c2-prediction-test-omp-20261217/logs/gen_8011.log	25
research/experiments/w86-c2-prediction-test-omp-20261217/logs/measure_8009_8011.log	0
research/experiments/w86-c2-prediction-test-omp-20261217/logs/measure_ours.log	277
research/experiments/w86-c2-prediction-test-omp-20261217/logs/measure_small.log	547
research/experiments/w86-c2-prediction-test-omp-20261217/measure_w86.py	6352
research/experiments/w88-c2-large-prime-omp-20261217/forbidden_edges_opt.cpp	3040
research/experiments/w88-c2-large-prime-omp-20261217/logs/run_w88.log	440
research/experiments/w88-c2-large-prime-omp-20261217/measure_w86.py	6352
research/experiments/w88-c2-large-prime-omp-20261217/run_w88.py	6160
research/log/2026-12-17-c2-mod4-restriction-omp.md	15449
research/log/2026-12-17-c2-mod4-mechanism-omp.md	18651
research/log/2026-12-17-c2-prediction-test-omp.md	13562
research/log/2026-12-17-c2-large-prime-omp.md	12370
```

#### B04 (248 files, 352331 bytes, 0.336 MiB)

```text
research/experiments/w76-c4-witness-island-omp-20261217/analyze_extra.py	4049
research/experiments/w76-c4-witness-island-omp-20261217/analyze_more.py	3908
research/experiments/w76-c4-witness-island-omp-20261217/analyze_structure2.py	4803
research/experiments/w76-c4-witness-island-omp-20261217/analyze_witnesses.py	7053
research/experiments/w76-c4-witness-island-omp-20261217/grid_run.log	0
research/experiments/w76-c4-witness-island-omp-20261217/logs/cancelled_1m_note.txt	421
research/experiments/w76-c4-witness-island-omp-20261217/logs/drat_driver.log	134
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2531-k10-b100000.log	183
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2531-k10-drat.log	361
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2531-k11-b100000.log	182
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2531-k11-drat.log	359
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2531-k12-b100000.log	182
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2531-k12-drat.log	360
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2531-k13-b100000.log	179
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2531-k41-b100000.log	178
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2531-k41-drat.log	354
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2531-k42-b100000.log	179
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2531-k42-drat.log	354
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2531-k43-b100000.log	179
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2531-k43-drat.log	354
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2531-k44-b100000.log	178
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2531-k44-b1000000-retry.log	7
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2531-k44-b1000000-w82.log	0
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2531-k44-b1000000.log	979
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2531-k7-b100000.log	178
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2531-k7-b1000000.log	180
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2531-k7-b100k.log	206
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2531-k7-b2000000-w82.log	583
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2531-k8-b100000.log	178
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2531-k8-b1000000.log	180
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2531-k8-b2000000-w82.log	583
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2531-k9-b100000.log	177
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2531-k9-b1000000.log	178
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2531-k9-b2000000-w82.log	583
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2647-k10-b100000.log	180
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2647-k10-drat.log	824
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2647-k10-drat2.log	356
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2647-k11-b100000.log	179
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2647-k11-drat.log	824
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2647-k11-drat2.log	356
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2647-k12-b100000.log	181
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2647-k12-drat2.log	355
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2647-k13-b100000.log	178
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2647-k13-b100k.log	165
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2647-k13-drat2.log	354
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2647-k41-b100000.log	180
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2647-k41-drat2.log	353
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2647-k42-b100000.log	179
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2647-k42-drat2.log	354
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2647-k43-b100000.log	180
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2647-k43-drat2.log	354
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2647-k44-b100000.log	181
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2647-k44-drat2.log	356
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2647-k7-b100000.log	182
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2647-k7-drat.log	931
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2647-k7-drat2.log	360
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2647-k8-b100000.log	181
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2647-k8-drat.log	359
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2647-k9-b100000.log	180
research/experiments/w76-c4-witness-island-omp-20261217/logs/p2647-k9-drat.log	359
research/experiments/w76-c4-witness-island-omp-20261217/logs/p3251-k10-b100000.log	182
research/experiments/w76-c4-witness-island-omp-20261217/logs/p3251-k10-drat2.log	360
research/experiments/w76-c4-witness-island-omp-20261217/logs/p3251-k11-b100000.log	183
research/experiments/w76-c4-witness-island-omp-20261217/logs/p3251-k11-drat2.log	358
research/experiments/w76-c4-witness-island-omp-20261217/logs/p3251-k12-b100000.log	182
research/experiments/w76-c4-witness-island-omp-20261217/logs/p3251-k12-drat2.log	358
research/experiments/w76-c4-witness-island-omp-20261217/logs/p3251-k13-b100000.log	180
research/experiments/w76-c4-witness-island-omp-20261217/logs/p3251-k13-drat2.log	354
research/experiments/w76-c4-witness-island-omp-20261217/logs/p3251-k41-b100000.log	180
research/experiments/w76-c4-witness-island-omp-20261217/logs/p3251-k41-drat2.log	355
research/experiments/w76-c4-witness-island-omp-20261217/logs/p3251-k42-b100000.log	180
research/experiments/w76-c4-witness-island-omp-20261217/logs/p3251-k42-drat2.log	354
research/experiments/w76-c4-witness-island-omp-20261217/logs/p3251-k43-b100000.log	181
research/experiments/w76-c4-witness-island-omp-20261217/logs/p3251-k43-drat2.log	355
research/experiments/w76-c4-witness-island-omp-20261217/logs/p3251-k44-b100000.log	180
research/experiments/w76-c4-witness-island-omp-20261217/logs/p3251-k44-drat2.log	354
research/experiments/w76-c4-witness-island-omp-20261217/logs/p3251-k7-b100000.log	178
research/experiments/w76-c4-witness-island-omp-20261217/logs/p3251-k7-b1000000-w82.log	0
research/experiments/w76-c4-witness-island-omp-20261217/logs/p3251-k7-b1000000.log	17
research/experiments/w76-c4-witness-island-omp-20261217/logs/p3251-k7-b100k.log	207
research/experiments/w76-c4-witness-island-omp-20261217/logs/p3251-k8-b100000.log	178
research/experiments/w76-c4-witness-island-omp-20261217/logs/p3251-k8-b1000000-w82.log	0
research/experiments/w76-c4-witness-island-omp-20261217/logs/p3251-k8-b1000000.log	17
research/experiments/w76-c4-witness-island-omp-20261217/logs/p3251-k9-b100000.log	178
research/experiments/w76-c4-witness-island-omp-20261217/logs/p3251-k9-b1000000-w82.log	0
research/experiments/w76-c4-witness-island-omp-20261217/logs/p3251-k9-b1000000.log	17
research/experiments/w76-c4-witness-island-omp-20261217/logs/run_1m_driver.log	0
research/experiments/w76-c4-witness-island-omp-20261217/logs/run_drat_all.pid	6
research/experiments/w76-c4-witness-island-omp-20261217/logs/run_drat_all_console.log	2181
research/experiments/w76-c4-witness-island-omp-20261217/logs/run_missing_1m.pid	6
research/experiments/w76-c4-witness-island-omp-20261217/logs/run_missing_1m_driver.log	109
research/experiments/w76-c4-witness-island-omp-20261217/logs/tauB_p2207_k7_13_w24.log	49
research/experiments/w76-c4-witness-island-omp-20261217/logs/w82_1m_driver.log	0
research/experiments/w76-c4-witness-island-omp-20261217/logs/w82_driver.out	645
research/experiments/w76-c4-witness-island-omp-20261217/logs/w82_jobs_driver.log	681
research/experiments/w76-c4-witness-island-omp-20261217/logs/w82_jobs_out.log	0
research/experiments/w76-c4-witness-island-omp-20261217/logs/w82_long_driver.log	1100
research/experiments/w76-c4-witness-island-omp-20261217/logs/w82_long_out.log	79
research/experiments/w76-c4-witness-island-omp-20261217/logs/w82_long_p2531-k44-b1000000.log	964
research/experiments/w76-c4-witness-island-omp-20261217/logs/w82_long_p2531-k7-b2000000.log	951
research/experiments/w76-c4-witness-island-omp-20261217/logs/w82_long_p2531-k8-b2000000.log	951
research/experiments/w76-c4-witness-island-omp-20261217/logs/w82_long_p2531-k9-b2000000.log	951
research/experiments/w76-c4-witness-island-omp-20261217/logs/w82_long_p3251-k7-b1000000.log	963
research/experiments/w76-c4-witness-island-omp-20261217/logs/w82_long_p3251-k8-b1000000.log	963
research/experiments/w76-c4-witness-island-omp-20261217/logs/w82_long_p3251-k9-b1000000.log	963
research/experiments/w76-c4-witness-island-omp-20261217/logs/w82_p2531-k44-b1000000-Cadical195.log	16
research/experiments/w76-c4-witness-island-omp-20261217/logs/w82_p2531-k7-b2000000-Kissat404.log	17
research/experiments/w76-c4-witness-island-omp-20261217/logs/w82_p2531-k8-b2000000-Kissat404.log	17
research/experiments/w76-c4-witness-island-omp-20261217/logs/w82_p2531-k9-b2000000-Kissat404.log	17
research/experiments/w76-c4-witness-island-omp-20261217/logs/w82_p3251-k7-b1000000-Cadical195.log	17
research/experiments/w76-c4-witness-island-omp-20261217/logs/w82_p3251-k8-b1000000-Cadical195.log	16
research/experiments/w76-c4-witness-island-omp-20261217/logs/w82_p3251-k9-b1000000-Cadical195.log	16
research/experiments/w76-c4-witness-island-omp-20261217/logs/w82_tau_binary.log	225
research/experiments/w76-c4-witness-island-omp-20261217/logs/w82_tau_k10_1050.log	84
research/experiments/w76-c4-witness-island-omp-20261217/logs/w82_tau_k10_1080.log	84
research/experiments/w76-c4-witness-island-omp-20261217/logs/w82_tau_k10_1095.log	771
research/experiments/w76-c4-witness-island-omp-20261217/logs/w82_tau_k11_1050.log	84
research/experiments/w76-c4-witness-island-omp-20261217/logs/w82_tau_k11_1103.log	771
research/experiments/w76-c4-witness-island-omp-20261217/logs/w82_tau_k12_1050.log	83
research/experiments/w76-c4-witness-island-omp-20261217/logs/w82_tau_k12_1103.log	84
research/experiments/w76-c4-witness-island-omp-20261217/logs/w85_receipt_driver.log	0
research/experiments/w76-c4-witness-island-omp-20261217/logs/w85_receipt_out.log	0
research/experiments/w76-c4-witness-island-omp-20261217/logs/w85_receipt_p2531-k44-b1000000.log	0
research/experiments/w76-c4-witness-island-omp-20261217/logs/w85_receipt_p3251-k7-b1000000.log	0
research/experiments/w76-c4-witness-island-omp-20261217/logs/w85_receipt_p3251-k8-b1000000.log	0
research/experiments/w76-c4-witness-island-omp-20261217/logs/w85_receipt_p3251-k9-b1000000.log	0
research/experiments/w76-c4-witness-island-omp-20261217/lp_window.py	6927
research/experiments/w76-c4-witness-island-omp-20261217/output/extra_analysis.json	6523
research/experiments/w76-c4-witness-island-omp-20261217/output/more_analysis.json	4713
research/experiments/w76-c4-witness-island-omp-20261217/output/p2531-k10-d1255-b100000-drat/drat-trim.log	59
research/experiments/w76-c4-witness-island-omp-20261217/output/p2531-k10-d1255-b100000-drat/receipt.json	1163
research/experiments/w76-c4-witness-island-omp-20261217/output/p2531-k10-d1255-b100000/receipt.json	684
research/experiments/w76-c4-witness-island-omp-20261217/output/p2531-k11-d1254-b100000-drat/drat-trim.log	59
research/experiments/w76-c4-witness-island-omp-20261217/output/p2531-k11-d1254-b100000-drat/receipt.json	1161
research/experiments/w76-c4-witness-island-omp-20261217/output/p2531-k11-d1254-b100000/receipt.json	683
research/experiments/w76-c4-witness-island-omp-20261217/output/p2531-k12-d1253-b100000-drat/drat-trim.log	59
research/experiments/w76-c4-witness-island-omp-20261217/output/p2531-k12-d1253-b100000-drat/receipt.json	1162
research/experiments/w76-c4-witness-island-omp-20261217/output/p2531-k12-d1253-b100000/receipt.json	683
research/experiments/w76-c4-witness-island-omp-20261217/output/p2531-k13-d1252-b100000-drat/drat-trim.log	58
research/experiments/w76-c4-witness-island-omp-20261217/output/p2531-k13-d1252-b100000-drat/receipt.json	1155
research/experiments/w76-c4-witness-island-omp-20261217/output/p2531-k13-d1252-b100000/receipt.json	680
research/experiments/w76-c4-witness-island-omp-20261217/output/p2531-k41-d1224-b100000-drat/drat-trim.log	58
research/experiments/w76-c4-witness-island-omp-20261217/output/p2531-k41-d1224-b100000-drat/receipt.json	1155
research/experiments/w76-c4-witness-island-omp-20261217/output/p2531-k41-d1224-b100000/receipt.json	679
research/experiments/w76-c4-witness-island-omp-20261217/output/p2531-k42-d1223-b100000-drat/drat-trim.log	58
research/experiments/w76-c4-witness-island-omp-20261217/output/p2531-k42-d1223-b100000-drat/receipt.json	1155
research/experiments/w76-c4-witness-island-omp-20261217/output/p2531-k42-d1223-b100000/receipt.json	680
research/experiments/w76-c4-witness-island-omp-20261217/output/p2531-k43-d1222-b100000-drat/drat-trim.log	58
research/experiments/w76-c4-witness-island-omp-20261217/output/p2531-k43-d1222-b100000-drat/receipt.json	1155
research/experiments/w76-c4-witness-island-omp-20261217/output/p2531-k43-d1222-b100000/receipt.json	680
research/experiments/w76-c4-witness-island-omp-20261217/output/p2531-k44-d1221-b100000/receipt.json	679
research/experiments/w76-c4-witness-island-omp-20261217/output/p2531-k7-d1258-b100000/receipt.json	679
research/experiments/w76-c4-witness-island-omp-20261217/output/p2531-k7-d1258-b1000000/receipt.json	681
research/experiments/w76-c4-witness-island-omp-20261217/output/p2531-k8-d1257-b100000/receipt.json	679
research/experiments/w76-c4-witness-island-omp-20261217/output/p2531-k8-d1257-b1000000/receipt.json	681
research/experiments/w76-c4-witness-island-omp-20261217/output/p2531-k9-d1256-b100000/receipt.json	678
research/experiments/w76-c4-witness-island-omp-20261217/output/p2531-k9-d1256-b1000000/receipt.json	679
research/experiments/w76-c4-witness-island-omp-20261217/output/p2647-k10-d1313-b100000-drat/drat-trim.log	58
research/experiments/w76-c4-witness-island-omp-20261217/output/p2647-k10-d1313-b100000-drat/receipt.json	1136
research/experiments/w76-c4-witness-island-omp-20261217/output/p2647-k10-d1313-b100000/receipt.json	660
research/experiments/w76-c4-witness-island-omp-20261217/output/p2647-k11-d1312-b100000-drat/drat-trim.log	58
research/experiments/w76-c4-witness-island-omp-20261217/output/p2647-k11-d1312-b100000-drat/receipt.json	1136
research/experiments/w76-c4-witness-island-omp-20261217/output/p2647-k11-d1312-b100000/receipt.json	660
research/experiments/w76-c4-witness-island-omp-20261217/output/p2647-k12-d1311-b100000-drat/drat-trim.log	58
research/experiments/w76-c4-witness-island-omp-20261217/output/p2647-k12-d1311-b100000-drat/receipt.json	1135
research/experiments/w76-c4-witness-island-omp-20261217/output/p2647-k12-d1311-b100000/receipt.json	661
research/experiments/w76-c4-witness-island-omp-20261217/output/p2647-k13-d1310-b100000-drat/drat-trim.log	58
research/experiments/w76-c4-witness-island-omp-20261217/output/p2647-k13-d1310-b100000-drat/receipt.json	1134
research/experiments/w76-c4-witness-island-omp-20261217/output/p2647-k13-d1310-b100000/receipt.json	658
research/experiments/w76-c4-witness-island-omp-20261217/output/p2647-k41-d1282-b100000-drat/drat-trim.log	58
research/experiments/w76-c4-witness-island-omp-20261217/output/p2647-k41-d1282-b100000-drat/receipt.json	1133
research/experiments/w76-c4-witness-island-omp-20261217/output/p2647-k41-d1282-b100000/receipt.json	660
research/experiments/w76-c4-witness-island-omp-20261217/output/p2647-k42-d1281-b100000-drat/drat-trim.log	58
research/experiments/w76-c4-witness-island-omp-20261217/output/p2647-k42-d1281-b100000-drat/receipt.json	1134
research/experiments/w76-c4-witness-island-omp-20261217/output/p2647-k42-d1281-b100000/receipt.json	659
research/experiments/w76-c4-witness-island-omp-20261217/output/p2647-k43-d1280-b100000-drat/drat-trim.log	58
research/experiments/w76-c4-witness-island-omp-20261217/output/p2647-k43-d1280-b100000-drat/receipt.json	1134
research/experiments/w76-c4-witness-island-omp-20261217/output/p2647-k43-d1280-b100000/receipt.json	660
research/experiments/w76-c4-witness-island-omp-20261217/output/p2647-k44-d1279-b100000-drat/drat-trim.log	58
research/experiments/w76-c4-witness-island-omp-20261217/output/p2647-k44-d1279-b100000-drat/receipt.json	1136
research/experiments/w76-c4-witness-island-omp-20261217/output/p2647-k44-d1279-b100000/receipt.json	661
research/experiments/w76-c4-witness-island-omp-20261217/output/p2647-k7-d1316-b100000-drat/drat-trim.log	59
research/experiments/w76-c4-witness-island-omp-20261217/output/p2647-k7-d1316-b100000-drat/receipt.json	1141
research/experiments/w76-c4-witness-island-omp-20261217/output/p2647-k7-d1316-b100000/receipt.json	662
research/experiments/w76-c4-witness-island-omp-20261217/output/p2647-k8-d1315-b100000-drat/drat-trim.log	59
research/experiments/w76-c4-witness-island-omp-20261217/output/p2647-k8-d1315-b100000-drat/receipt.json	1140
research/experiments/w76-c4-witness-island-omp-20261217/output/p2647-k8-d1315-b100000/receipt.json	661
research/experiments/w76-c4-witness-island-omp-20261217/output/p2647-k9-d1314-b100000-drat/drat-trim.log	59
research/experiments/w76-c4-witness-island-omp-20261217/output/p2647-k9-d1314-b100000-drat/receipt.json	1140
research/experiments/w76-c4-witness-island-omp-20261217/output/p2647-k9-d1314-b100000/receipt.json	660
research/experiments/w76-c4-witness-island-omp-20261217/output/p3251-k10-d1615-b100000-drat/drat-trim.log	59
research/experiments/w76-c4-witness-island-omp-20261217/output/p3251-k10-d1615-b100000-drat/receipt.json	1159
research/experiments/w76-c4-witness-island-omp-20261217/output/p3251-k10-d1615-b100000/receipt.json	680
research/experiments/w76-c4-witness-island-omp-20261217/output/p3251-k11-d1614-b100000-drat/drat-trim.log	58
research/experiments/w76-c4-witness-island-omp-20261217/output/p3251-k11-d1614-b100000-drat/receipt.json	1157
research/experiments/w76-c4-witness-island-omp-20261217/output/p3251-k11-d1614-b100000/receipt.json	681
research/experiments/w76-c4-witness-island-omp-20261217/output/p3251-k12-d1613-b100000-drat/drat-trim.log	58
research/experiments/w76-c4-witness-island-omp-20261217/output/p3251-k12-d1613-b100000-drat/receipt.json	1157
research/experiments/w76-c4-witness-island-omp-20261217/output/p3251-k12-d1613-b100000/receipt.json	680
research/experiments/w76-c4-witness-island-omp-20261217/output/p3251-k13-d1612-b100000-drat/drat-trim.log	58
research/experiments/w76-c4-witness-island-omp-20261217/output/p3251-k13-d1612-b100000-drat/receipt.json	1152
research/experiments/w76-c4-witness-island-omp-20261217/output/p3251-k13-d1612-b100000/receipt.json	678
research/experiments/w76-c4-witness-island-omp-20261217/output/p3251-k41-d1584-b100000-drat/drat-trim.log	58
research/experiments/w76-c4-witness-island-omp-20261217/output/p3251-k41-d1584-b100000-drat/receipt.json	1153
research/experiments/w76-c4-witness-island-omp-20261217/output/p3251-k41-d1584-b100000/receipt.json	678
research/experiments/w76-c4-witness-island-omp-20261217/output/p3251-k42-d1583-b100000-drat/drat-trim.log	58
research/experiments/w76-c4-witness-island-omp-20261217/output/p3251-k42-d1583-b100000-drat/receipt.json	1152
research/experiments/w76-c4-witness-island-omp-20261217/output/p3251-k42-d1583-b100000/receipt.json	678
research/experiments/w76-c4-witness-island-omp-20261217/output/p3251-k43-d1582-b100000-drat/drat-trim.log	58
research/experiments/w76-c4-witness-island-omp-20261217/output/p3251-k43-d1582-b100000-drat/receipt.json	1153
research/experiments/w76-c4-witness-island-omp-20261217/output/p3251-k43-d1582-b100000/receipt.json	679
research/experiments/w76-c4-witness-island-omp-20261217/output/p3251-k44-d1581-b100000-drat/drat-trim.log	58
research/experiments/w76-c4-witness-island-omp-20261217/output/p3251-k44-d1581-b100000-drat/receipt.json	1152
research/experiments/w76-c4-witness-island-omp-20261217/output/p3251-k44-d1581-b100000/receipt.json	678
research/experiments/w76-c4-witness-island-omp-20261217/output/p3251-k7-d1618-b100000/receipt.json	676
research/experiments/w76-c4-witness-island-omp-20261217/output/p3251-k8-d1617-b100000/receipt.json	676
research/experiments/w76-c4-witness-island-omp-20261217/output/p3251-k9-d1616-b100000/receipt.json	676
research/experiments/w76-c4-witness-island-omp-20261217/output/structure2.json	4694
research/experiments/w76-c4-witness-island-omp-20261217/output/w82_model_k10_W960.json	211
research/experiments/w76-c4-witness-island-omp-20261217/output/w82_tau_ext_p2207.json	1239
research/experiments/w76-c4-witness-island-omp-20261217/output/w82_tau_k10_W1050.json	98
research/experiments/w76-c4-witness-island-omp-20261217/output/w82_tau_k10_W1080.json	98
research/experiments/w76-c4-witness-island-omp-20261217/output/w82_tau_k11_W1050.json	98
research/experiments/w76-c4-witness-island-omp-20261217/output/w82_tau_k12_W1050.json	97
research/experiments/w76-c4-witness-island-omp-20261217/output/w82_tau_k12_W1103.json	98
research/experiments/w76-c4-witness-island-omp-20261217/output/w82_tau_wide.json	130
research/experiments/w76-c4-witness-island-omp-20261217/output/witness_analysis.json	129780
research/experiments/w76-c4-witness-island-omp-20261217/output/witness_analysis.txt	3330
research/experiments/w76-c4-witness-island-omp-20261217/output/witness_det_checks.txt	645
research/experiments/w76-c4-witness-island-omp-20261217/output/witness_det_checks_all.txt	1109
research/experiments/w76-c4-witness-island-omp-20261217/run_1m_unknown.sh	781
research/experiments/w76-c4-witness-island-omp-20261217/run_drat_all.sh	922
research/experiments/w76-c4-witness-island-omp-20261217/run_grid.sh	1146
research/experiments/w76-c4-witness-island-omp-20261217/run_missing_1m.sh	742
research/experiments/w76-c4-witness-island-omp-20261217/run_w82_1m.sh	1507
research/experiments/w76-c4-witness-island-omp-20261217/run_w82_jobs.sh	1355
research/experiments/w76-c4-witness-island-omp-20261217/run_w82_long.sh	1289
research/experiments/w76-c4-witness-island-omp-20261217/run_w85_receipts.sh	1261
research/experiments/w76-c4-witness-island-omp-20261217/w76_drat.py	5466
research/experiments/w76-c4-witness-island-omp-20261217/w76_run.py	6671
research/experiments/w76-c4-witness-island-omp-20261217/w82_model_n.py	1282
research/experiments/w76-c4-witness-island-omp-20261217/w82_tau_binary.py	3734
research/experiments/w76-c4-witness-island-omp-20261217/w82_tau_ext.py	4036
research/experiments/w76-c4-witness-island-omp-20261217/w82_tau_one.py	549
research/experiments/w76-c4-witness-island-omp-20261217/w82_tau_probe.py	1034
research/experiments/w76-c4-witness-island-omp-20261217/w82_tau_wide.py	1200
research/log/2026-12-17-c4-sat-witness-structure-omp.md	32030
research/log/2026-12-17-c4-unknown-completion-omp.md	16379
```

#### B05 (96 files, 678809 bytes, 0.647 MiB)

```text
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/logs/w85_drat_finish.log	0
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/logs/w85_drat_finish_k10.log	0
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/logs/w85_drat_finish_k10_retry.log	51
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/logs/w85_drat_finish_k11.log	0
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/logs/w85_drat_finish_k11_retry.log	0
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/logs/w85_drat_finish_k12.log	43
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/logs/w85_drat_finish_k12_retry.log	275
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/logs/w85_tau.log	2453
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/logs/w85_tau_k10_12.log	1158
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/logs/w85_tau_k10_final.log	13748
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/logs/w85_tau_k10_new.log	2685
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/logs/w85_tau_k11.log	976
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/logs/w85_tau_k11_final.log	13746
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/logs/w85_tau_k11_new.log	2678
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/logs/w85_tau_k12.log	2329
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/logs/w85_tau_k12_new.log	15362
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/logs/w85_tau_k40_44.log	2760
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/logs/w85_verify.log	799
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/logs/w85_verify_k10.log	305
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/logs/w85_verify_k11.log	305
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/logs/w85_verify_k12.log	1273
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/logs/w87_drat_k10.log	278
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/logs/w87_drat_k11.log	876
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/logs/w87_drat_k11_retry.log	824
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/logs/w87_drat_k11_retry2.log	1008
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/output/p2207-k10-W1081-lp-drat/drat-trim.log	60
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/output/p2207-k10-W1081-lp-drat/receipt.json	643
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/output/p2207-k11-W1081-lp-drat/drat-trim.log	59
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/output/p2207-k11-W1081-lp-drat/receipt.json	644
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/output/p2207-k12-W1081-lp-drat/drat-trim.log	59
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/output/p2207-k12-W1081-lp-drat/receipt.json	639
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/output/p2207-k13-W11-lp-drat/drat-trim.log	58
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/output/p2207-k13-W11-lp-drat/receipt.json	623
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/output/w85_boundary_k10_12.json	1716
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/output/w85_probe_cache.jsonl	10820
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/output/w85_probe_cache_k10.jsonl	2273
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/output/w85_probe_cache_k11.jsonl	2193
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/output/w85_probe_cache_k12.jsonl	2216
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/output/w85_small_tau_extra.json	919
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/output/w85_small_tau_scan.json	1199
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/output/w85_smoke/p3251-k9-d1616-b1000/receipt.json	671
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/output/w85_tau_table.json	74540
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/output/w85_tau_table_k10.json	22840
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/output/w85_tau_table_k11.json	22840
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/output/w85_tau_table_k12.json	22843
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/output/w85_tau_table_k13.json	1122
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/output/w85_tau_table_k14_15.json	2239
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/output/w85_tau_table_k40_44.json	1337
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/output/w85_verify.json	1134
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/output/w85_verify_k9.json	263
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/w85_drat_finish.py	5082
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/w85_tau.py	7636
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/w85_verify.py	8604
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/w85_verify_k9.py	2457
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/witness/w85_lp_k10_W1080.json	17648
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/witness/w85_lp_k11_W1080.json	17646
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/witness/w85_lp_k12_W1080.json	17648
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/witness/w85_lp_k13_W10.json	519
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/witness/w85_lp_k14_W10.json	516
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/witness/w85_lp_k15_W10.json	519
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/witness/w85_lp_k40_W16.json	621
research/experiments/w85-taub-nonlocal-wstar-omp-20261217/witness/w85_lp_k9_W1103_global_witness.json	18048
research/experiments/w87-wstar-other-primes-omp-20261217/logs/p2531_main.log	7638
research/experiments/w87-wstar-other-primes-omp-20261217/logs/p2647_main.log	8847
research/experiments/w87-wstar-other-primes-omp-20261217/logs/p3251_finish.log	3070
research/experiments/w87-wstar-other-primes-omp-20261217/logs/p3251_main.log	2509
research/experiments/w87-wstar-other-primes-omp-20261217/logs/p3251_main_final.log	6878
research/experiments/w87-wstar-other-primes-omp-20261217/logs/p3251_main_resume.log	1012
research/experiments/w87-wstar-other-primes-omp-20261217/logs/p3251_main_resume2.log	2769
research/experiments/w87-wstar-other-primes-omp-20261217/logs/p3251_main_retry.log	1706
research/experiments/w87-wstar-other-primes-omp-20261217/output/w87_cache_p2531_main.jsonl	5827
research/experiments/w87-wstar-other-primes-omp-20261217/output/w87_cache_p2531_smoke.jsonl	1046
research/experiments/w87-wstar-other-primes-omp-20261217/output/w87_cache_p2647_main.jsonl	6136
research/experiments/w87-wstar-other-primes-omp-20261217/output/w87_cache_p3251_main.jsonl	6172
research/experiments/w87-wstar-other-primes-omp-20261217/output/w87_probe_cache.jsonl	12004
research/experiments/w87-wstar-other-primes-omp-20261217/output/w87_tau_p2531_main.json	5251
research/experiments/w87-wstar-other-primes-omp-20261217/output/w87_tau_p2647.json	1043
research/experiments/w87-wstar-other-primes-omp-20261217/output/w87_tau_p2647_main.json	5179
research/experiments/w87-wstar-other-primes-omp-20261217/output/w87_tau_p3251_main.json	4949
research/experiments/w87-wstar-other-primes-omp-20261217/w87_scan.py	13376
research/experiments/w87-wstar-other-primes-omp-20261217/w87_tau.py	9678
research/experiments/w87-wstar-other-primes-omp-20261217/witness/w87_lp_p2531_k10_W1200.json	19785
research/experiments/w87-wstar-other-primes-omp-20261217/witness/w87_lp_p2531_k11_W1221.json	20100
research/experiments/w87-wstar-other-primes-omp-20261217/witness/w87_lp_p2531_k12_W1221.json	20098
research/experiments/w87-wstar-other-primes-omp-20261217/witness/w87_lp_p2531_k13_W10.json	531
research/experiments/w87-wstar-other-primes-omp-20261217/witness/w87_lp_p2647_k10_W1108.json	18404
research/experiments/w87-wstar-other-primes-omp-20261217/witness/w87_lp_p2647_k11_W1122.json	18629
research/experiments/w87-wstar-other-primes-omp-20261217/witness/w87_lp_p2647_k12_W1110.json	18435
research/experiments/w87-wstar-other-primes-omp-20261217/witness/w87_lp_p2647_k13_W10.json	532
research/experiments/w87-wstar-other-primes-omp-20261217/witness/w87_lp_p3251_k10_W1486.json	24756
research/experiments/w87-wstar-other-primes-omp-20261217/witness/w87_lp_p3251_k11_W1471.json	24516
research/experiments/w87-wstar-other-primes-omp-20261217/witness/w87_lp_p3251_k12_W1468.json	24467
research/experiments/w87-wstar-other-primes-omp-20261217/witness/w87_lp_p3251_k13_W10.json	531
research/experiments/w87-wstar-other-primes-omp-20261217/witness/w87_p2647_k10_W1108.json	18456
research/log/2026-12-17-taub-nonlocal-wstar-omp.md	15093
research/log/2026-12-17-wstar-other-primes-omp.md	14560
```

### 4.4 push 案コマンド例(実行はしない)

```sh
# b01
git add -- <B01 のファイル一覧>
git commit -m "knowledge: W91 integration - K1958 C2 mod4 carry boundary, K1959 W* plateau, K1960 candidate-B witness"
# ... b02..b05 を同様に、または一括で git add して 1 commit でも可
```

巨大ファイルを除く push 総量は約 1.3 MiB で、通常の git push で問題ない。

## 5. 結論

- **新規 K 番号**: **K1958**(C2 mod 4 キャリー境界式・漸近定数・28 素数一致・P3/P5 支持)、
  **K1959**(`W*=τ_B` の厳密値、1081 プラトーは p=2207 固有、k=13 は 4 素数共通 `W*=11`、
  k=10..12 は非局所 core)、**K1960**(candidate-B witness は空対 3 の極大独立集合、
  補集合 1105 全ブロック・14 通り不安全)。
- **更新 K 番号**: K1732(p≡3 13 点・p≡1 6 点、K1958/K1959 参照)、
  K1733(他素数 100k grid 33/33、未回収 UNKNOWN、K1959/K1960 参照)。
  K1731 は W80/W83 の k=4..92 が既に反映済みであることを確認。K1730 の
  K1959 参照切れを解消。
- **check.py**: 716 items / **2389 errors / 0 warnings**。新規エラー 0。
- **push 案**: 5 バッチ(441 ファイル・約 1.29 MiB)。巨大 edge・DRAT proof/CNF・
  バイナリを除外し、W89/W90 は対象外。push 自体は本作業では実行していない。

(完)
