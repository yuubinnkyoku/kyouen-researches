# W79: 知識統合ラウンド(W59〜W78 の結果を K 項目化)

- 日付: 2026-12-17
- 作業場所: full clone(カレントディレクトリ)
- 位置づけ: W61 の知識化ドラフトを正式な K 項目へ再採番し、W59〜W77 の最新結果を反映する統合ラウンド。W60・W76・W78 は稼働中のため対象外。
- 方針: 既存 K 項目の本文は変更しない。更新は新規項目と相互参照で行う。数値は実測・有限計算・予想を区別し、UNKNOWN を UNSAT と書かない。push はしない(メインがバッチ分割して push する)。

## 0. 要旨(結論を先に)

1. W61 ドラフトの仮 K9001/K9002/K9003 を **K1730/K1731/K1732** に再採番して正式化し、C4 の運用基準反証と 1M 追試を **K1733** として新規追加した。新規 K 項目は 4 件(K1730〜K1733)。
2. `check.py` は **715 items / 2389 errors / 0 warnings**。新規 4 項目に由来するエラーは **0**、エラー集合の差分も **0**(既存 2389 件は本作業前と同一)。既存破損(dict 型 alias、artifact 欠落、broken local link 等)は本作業では触れていない。
3. 本ラウンドで push すべきと判断したファイルは **178 件・約 1.23 MB**。巨大 edge / CNF / DRAT / ソルバ出力 / `__pycache__` は除外候補として明示した(§4)。
4. 8 バッチ(各 10〜24 ファイル、0.10〜0.34 MB)に分割した(§5)。
5. `build.py` は実行していない。既存 2389 errors により `checked()` が先に失敗し、生成まで到達できないため。生成物(`research/knowledge/generated/`、root `README.md`)は未変更で、統合後のメイン側で既存破損を解消してから再生成する必要がある。

## 1. 新規 K 項目

| K | 由来 | kind / status | 内容 |
|---|---|---|---|
| K1730 | W61 仮 K9001 | proposition / needs-review | 補題S(F_d の UNSAT を LP(V,d) の UNSAT から導く、証明済み)と τ_B(局所 core 幅、p=2207/2647/3251 の有限全探索)。τ_B は p=2647・k=13..44 を被覆し、偽陰性 k=7..12 が残る。 |
| K1731 | W61 仮 K9002 | proposition / refuted | C1 の全称版は p=101/503/2003/2011 の SAT で反証。制限版は境界 `(2·max(k,W(k))+1)²<3p` の下で k=4..80 のテンプレートコア UNSAT・DRAT VERIFIED と各ブロックの実 CNF UNSAT・DRAT VERIFIED に支えられる。p0(4,5,6)=41,57,57 の補正を反映。 |
| K1732 | W61 仮 K9003 | proposition / refuted | W47 C2 の `K1=max` 定義は孤立点を拾うため `K1_contig` に修正。p≥2000 の全称版は p=3001/4001(p≡1 mod 4)で反証、p≡3 mod 4 制限版は 7 点(2003,2011,2207,2371,2531,2647,3251)で支持。 |
| K1733 | W64/W65/W73/W74(新規) | proposition / refuted | C4 の 100k 運用基準は p=2207 candidate-B (1,1,3) size 1102 で反証(k=7..12,41..44 UNKNOWN)。1M では k=7,8,9,41,42,43,44 が SAT(witness 独立検証)、k=10..13 が UNSAT(DRAT VERIFIED)。C4(a) の多項式サイズ主張は未証明・未反証のまま。 |

各項目の front matter は `research/knowledge/SCHEMA.md` の必須 field を満たし、artifact はすべて現在 repo 内に実在するファイルを指す。K1733 の SAT 領収書は、実際に存在する k=7 の `final-k7-.../receipt.json` と k=43 の `honest-unit-k43-.../receipt.json` を指すよう修正した(当初候補の `w74-fresh-unit-k7-...` / `w74-fresh-unit-k43-...` には input_unit.cnf しか無い)。

### 1-1. 最新結果の反映

- **C1**: k=45..80 の拡張(W66〜W72・W75・W77)を K1731 に反映。各ブロックの p0 と実 CNF 素数は W66/W67/W68/W69/W70/W71/W72/W75/W77 の結論節から引用した。W78(k=81..84)は稼働中のため **範囲外** と明記。
- **C2**: p=2371(K1_contig=41, 0.8420)、p=3001(26, 0.4746)、p=4001(31, 0.4901)を K1732 に反映。p=4001 の full-CNF 上端(k≥32)は **UNKNOWN のまま**であり、UNSAT と混同していない。
- **C4**: W64 の 100k 掃引、W65 の 1M 追試、W73 の k=43,44 UNKNOWN、W74 の 5 点 SAT 解消を K1733 に時系列で反映。100k 基準の反証と C4(a) 未決着を分離した。
- **補題S/τ_B**: W58 の証明と計算を K1730 に反映。τ_B の UNSAT は有限 CSP 全探索で外部 verifier 未使用のため status は proved ではなく `needs-review` とした。

### 1-2. 既存項目との重複・統合方針

- **K0717 と K0768**: 同一 title「p=2647 サイズ1322 形状クラス (1,1,3) の 100k/d 全 d 掃引は 67 UNSAT・1,256 UNKNOWN・0 SAT で完走した」の併存を確認。K0768 には K0870 の予算ラダー補足と K0735/K0737 への参照追加がある。**今回はどちらも書き換えない。** 新規項目(K1730/K1732/K1733)は K0717 のみを参照し、K0768 との二重依存は作らない。統合(片方を superseded にするか、K0768 を正本化するか)はメイン側の別判断とする。
- **K1729**: p=2647 の A≤1321 を LRAT で確立した検証項目。K1730 の τ_B 被覆対象(p=2647 の K0717 掃引)とは範囲が異なるため依存を張らず、K1731 の等号不達成参照も既存の K0693/K0702/K0706/K0708 のままにした。
- **K0101/K0097**: C1 全称命題の既存項目は書き換えず、K1731 の `depends_on` からのみ参照した。

## 2. check.py の結果

実行コマンド:

```sh
uv run --locked python tools/knowledge/check.py
```

結果:

- 本作業前: **711 items / 2389 errors / 0 warnings**
- 本作業後: **715 items / 2389 errors / 0 warnings**
- 新規 K1730〜K1733 に起因するエラー: **0 件**(`grep -E 'K173[0-3]'` が空)
- エラー集合の差分: **空**(`diff` で before/after の `ERROR:` 行を比較)
- 終了コードは既存エラーにより 1。本作業の追加分はエラーを増やしていない。

既存エラーの代表例(本作業の対象外・未修正):

- `K0693`, `K0708` などの artifact missing(旧実験ディレクトリ・DRAT が現 clone に無い)
- `K0867` などの broken local link
- dict 型 alias に由来する schema エラー
- `research/log/2026-12-01-113-completion-knowledge-draft-omp.md` などの broken local link

**切り分け**: 上記は本作業前から存在する 2389 件と同一集合であり、新規項目・新規ログの追加による regression ではない。ただし今回追加したログのローカルリンクは、最終確認のためログ作成後に再度 `check.py` を実行して確認した(§6)。

`build.py` について: 上記の既存エラーにより `checked(include_generated=False)` が `SystemExit` するため、生成は実行できない。`research/knowledge/generated/` と root `README.md` は変更していない。メイン側で既存破損を解消した後に `uv run --locked python tools/knowledge/build.py` を実行する必要がある。

## 3. UNKNOWN / 未完了の扱い

- W78(k=81..84)は稼働中のため K1731 の対象外。W60・W76 も稼働中で、成果物ログが無いため統合していない。
- C4 の C4(a)(多項式サイズの DRAT 証明)は未証明・未反証。K1733 の status は「100k 運用基準の反証」に対して `refuted` であり、C4(a) 全体の反証ではない。
- p=4001 の full-CNF 上端(k≥32)、p=2371 の予算外上端などは UNKNOWN / 予算外として記録し、UNSAT と書いていない。
- W62 の既存 `w62_k1_receipt.json` は `s.conf_budget = 10` の属性代入で予算が適用されておらず、K1732 の artifact には含めない(W62 log の注記どおり)。

## 4. untracked ファイルの棚卸しと push 判断

`git status --short` の untracked をディレクトリ単位で集計した(サイズは実ファイルの合計)。W57〜W78 と本統合に関係するディレクトリのみ抜粋する。

| ディレクトリ | files | size | 判断 |
|---|---:|---:|---|
| `research/experiments/cross-prime-k-window-20261118` | 133 | 3.45 MB | **一部 push**: W62 の K1 スキャン JSON・集約領収書・local_cnf.py・wstar_law.json のみ |
| `research/experiments/w57-c1-c2-attack-omp-20261206` | 22 | 0.30 MB | **一部 push**: スクリプトと集約 JSON/ログ(<0.1 MB) |
| `research/experiments/w59-c1-template-determinant-omp-20261208` | 2 | 0.00 MB | **push**(探索スクリプト) |
| `research/experiments/w59-c1-template-determinant-omp-20261209` | 3 | 0.01 MB | **push**(D_table・crosscheck・実装) |
| `research/experiments/w62-untested-primes-omp-20261206` | 121 | 514.46 MB | **一部 push**: 生成器・測定スクリプトのみ。edge/CNF/ソルバ出力は除外 |
| `research/experiments/w63-independent-recompute-omp-20261214` | 13 | 0.13 MB | **一部 push**: recompute/extend/full_drat JSON と実装。`_tmp/t.cnf`・pyc は除外 |
| `research/experiments/w64-c4-encoding-independence-omp-20261213` | 156 | 73.77 MB | **一部 push**: summary JSON・生成器・検証スクリプト。CNF/DRAT/edge は除外 |
| `research/experiments/w64-c4-encoding-independence-omp-20261214` | 32 | 15.46 MB | **一部 push**: sweep スクリプトのみ |
| `research/experiments/w65-c4-unknown-1m-*` 各ディレクトリ | 6〜55 | 0.01〜2878 MB | **一部 push**: 実行スクリプト・witness 検証器のみ。proof/CNF/巨大ログは除外 |
| `research/experiments/w66-c1-template-k45-48-omp-20261214` | 10 | 0.01 MB | **push**(extend.json・実装) |
| `research/experiments/w67-c1-template-k49-52-omp-20261214` | 12 | 33.21 MB | **一部 push**(extend.json・実装のみ) |
| `research/experiments/w68-c1-template-k53-56-omp-20261214` | 12 | 44.41 MB | **一部 push**(extend.json・実装のみ) |
| `research/experiments/w69-c1-template-k57-60-omp-20261215` | 38 | 173.72 MB | **一部 push**(extend.json・実装のみ) |
| `research/experiments/w70-c1-template-k61-64-omp-20261215` | 25 | 221.84 MB | **一部 push**(extend.json・実装のみ) |
| `research/experiments/w71-c1-template-k65-68-omp-20261215` | 25 | 210.74 MB | **一部 push**(extend.json・実装のみ) |
| `research/experiments/w72-c1-template-k69-72-omp-20261215` | 13 | 127.93 MB | **一部 push**(実装のみ) |
| `research/experiments/w72-c1-template-k69-72-omp-20261216` | 50 | 418.05 MB | **一部 push**(extend.json・実装・edge 監査コードのみ) |
| `research/experiments/w73-c4-k43-44-recovery-omp-20261216` | 21 | 4013.13 MB | **一部 push**(run_one.py のみ)。proof/CNF は除外 |
| `research/experiments/w74-c4-k44-sat-repro-omp-20261216` | 205 | 59.01 MB | **一部 push**: SAT 領収書 5 件・witness_points・独立検証スクリプト・実行スクリプト。CNF/proof は除外 |
| `research/experiments/w75-c1-template-k73-76-omp-20261216` | 23 | 152.17 MB | **一部 push**(実装のみ) |
| `research/experiments/w75-c1-template-k73-76-omp-20261217` | 28 | 152.19 MB | **一部 push**(extend.json・実装のみ) |
| `research/experiments/w77-c1-template-k77-80-omp-20261216` | 23 | 187.14 MB | **一部 push**(extend/full_drat JSON・実装のみ) |
| `research/experiments/w76-c4-witness-island-omp-20261217` | 266 | 100.65 MB | **除外**(稼働中・未統合) |
| `research/experiments/w78-c1-template-k81-84-omp-20261217` | 21 | 227.51 MB | **除外**(稼働中) |
| `research/experiments/w73-c1-template-k73-76-omp-20261217` | 20 | 152.16 MB | **除外**(本ラウンドの K 項目から参照しない重複ディレクトリ) |

既存の他ラインの untracked 実験(例: `parabola-p2207-no-equality-witness-20261107` 11.6 GB / 10,553 files、`parabola-ternary-selection-20261109` 5.9 GB / 906 files、W47 系)は本ラウンドの対象外。push 判断はメイン側の既存計画に委ねる。

ログ類:

- 本ラウンドで push 対象とするログ: W59, W62, W63, W64, W65, W66, W67, W68, W69, W70, W71, W72, W73, W74, W75, W77 の各ログ、W61 ドラフト、本ログ。合計 18 件(このうち W61 ドラフトは untracked)。
- W57/W58 のログは既に tracked のため push 対象外。
- W78 のログ、W60/W76 のログ(存在しない)は対象外。
- root の `lp3251.txt` は 125 bytes のスクラッチで、push 対象外。

### 4-1. 除外の基準

以下は push 候補から機械的に除外した。

- 単一ファイル 200 KB 超の `edges_*.txt`、`*.cnf`、`*.drat`、`*.proof`、ソルバ出力の巨大ログ
- `__pycache__/`、`*.pyc`、`_tmp/`、実行バイナリ
- W65/W73/W74 の proof/CNF/witness を含む巨大 run ディレクトリ(領収書・witness 点・検証スクリプトのみ残す)
- W62 の 514 MB の edge/CNF 群(スクリプトのみ push)
- 稼働中(W78/W76)と未参照の重複ディレクトリ

## 5. push バッチ分割案

選択規則: (a) K1730〜K1733 の artifact、(b) 上記 18 ログ、(c) 関連実験ディレクトリ内の `.py/.sh/.cpp`(200 KB 以下)、(d) 新規 K 項目 4 件。既 tracked のファイルは除外。合計 **178 files / 1.23 MB**、**8 バッチ**(各 10〜24 files、単一ファイル最大 58 KB、16 MiB 上限に対して十分小さい)。

| batch | files | size | 主内容 |
|---|---:|---:|---|
| B01 | 24 | 0.34 MB | W62 集約 JSON、W57 スクリプト・集約 JSON |
| B02 | 24 | 0.12 MB | W59 実装、W62 スクリプト群、W63 full_drat 実装 |
| B03 | 24 | 0.12 MB | W63 出力、W64/W65 スクリプト |
| B04 | 24 | 0.10 MB | W65 各 run のスクリプト・検証器 |
| B05 | 24 | 0.10 MB | W65 残り、W66〜W72 の extend.json と実装 |
| B06 | 24 | 0.12 MB | W72 edge 実装、W73/W74 の領収書・検証スクリプト |
| B07 | 24 | 0.19 MB | W75/W77 の出力・実装、新規 K 項目 4 件、ログ(W59〜W66) |
| B08 | 10 | 0.14 MB | 残りログ(W67〜W77)と本ログ |

各バッチの完全なファイル一覧は付録 A に置く。push はメインが行い、本作業では実行しない。

## 6. 検証

- `check.py`: 715 items / 2389 errors / 0 warnings。新規 K 項目のエラー 0、エラー集合差分 0(ログ作成後に再実行して確認)。
- artifact 実在確認: K1730〜K1733 の全 artifact が repo 内に存在することを `load_items()` で確認済み。
- 実験の再実行はしていない。本ラウンドは知識統合であり、W59〜W77 の数値は各ログの結論節からの引用である。
- `build.py` は既存エラーで停止するため未実行。生成物は未変更。

## 7. 結論

- **新規 K 番号**: K1730(補題S+τ_B、needs-review)、K1731(制限版 C1 と全称版反証、refuted)、K1732(C2 の K1_contig 修正と反証、refuted)、K1733(C4 の 100k 運用基準反証と 1M 追試、refuted)。
- **check.py**: 715 items / 2389 errors / 0 warnings。新規項目のエラー 0。既存 2389 件は本作業前と同一で、未修正。
- **push バッチ案**: 8 バッチ、178 files、約 1.23 MB。巨大 edge/CNF/DRAT と稼働中 W76/W78 は除外。
- **未完了**: W60・W76・W78 は稼働中のため未統合。C4(a) の多項式サイズ主張、C2 の mod 4 制限の必然性、K0717/K0768 の統合は未決着。
- **生成物**: `build.py` は既存エラーで実行不能のため、`generated/` と root `README.md` は未変更。統合後の再生成が必要。

## 付録 A: push バッチの完全なファイル一覧

### B01（24 files, 0.34 MB）

- `research/experiments/cross-prime-k-window-20261118/checks/local_cnf.py`
- `research/experiments/cross-prime-k-window-20261118/output/w62_c2_untested_final.json`
- `research/experiments/cross-prime-k-window-20261118/output/w62_k1_scan_2003_w57.json`
- `research/experiments/cross-prime-k-window-20261118/output/w62_k1_scan_2371_w57.json`
- `research/experiments/cross-prime-k-window-20261118/output/w62_k1_scan_3001_w57.json`
- `research/experiments/cross-prime-k-window-20261118/output/w62_k1_scan_4001_w57.json`
- `research/experiments/cross-prime-k-window-20261118/output/wstar_law.json`
- `research/experiments/w57-c1-c2-attack-omp-20261206/actual_refutations.py`
- `research/experiments/w57-c1-c2-attack-omp-20261206/check_template.py`
- `research/experiments/w57-c1-c2-attack-omp-20261206/common_core.py`
- `research/experiments/w57-c1-c2-attack-omp-20261206/full_cnf_scan.py`
- `research/experiments/w57-c1-c2-attack-omp-20261206/k1_scan.py`
- `research/experiments/w57-c1-c2-attack-omp-20261206/k1_scan_extra.py`
- `research/experiments/w57-c1-c2-attack-omp-20261206/lib.py`
- `research/experiments/w57-c1-c2-attack-omp-20261206/output/divergence_scan.log`
- `research/experiments/w57-c1-c2-attack-omp-20261206/output/full_2003_2011.json`
- `research/experiments/w57-c1-c2-attack-omp-20261206/output/full_scan.json`
- `research/experiments/w57-c1-c2-attack-omp-20261206/output/full_small.json`
- `research/experiments/w57-c1-c2-attack-omp-20261206/output/k1_scan_extra.json`
- `research/experiments/w57-c1-c2-attack-omp-20261206/output/k1_scan_extra.log`
- `research/experiments/w57-c1-c2-attack-omp-20261206/output/template_check.json`
- `research/experiments/w57-c1-c2-attack-omp-20261206/output/template_proof_audit.json`
- `research/experiments/w57-c1-c2-attack-omp-20261206/run_full_scan.py`
- `research/experiments/w59-c1-template-determinant-omp-20261208/det_explore.py`

### B02（24 files, 0.12 MB）

- `research/experiments/w59-c1-template-determinant-omp-20261208/explore.py`
- `research/experiments/w59-c1-template-determinant-omp-20261209/output/D_table.json`
- `research/experiments/w59-c1-template-determinant-omp-20261209/output/crosscheck.txt`
- `research/experiments/w59-c1-template-determinant-omp-20261209/w59_determinant.py`
- `research/experiments/w62-untested-primes-omp-20261206/forbidden_edges.cpp`
- `research/experiments/w62-untested-primes-omp-20261206/w62_boundary_fresh.py`
- `research/experiments/w62-untested-primes-omp-20261206/w62_boundary_template.py`
- `research/experiments/w62-untested-primes-omp-20261206/w62_c2_final.py`
- `research/experiments/w62-untested-primes-omp-20261206/w62_compact_scan.py`
- `research/experiments/w62-untested-primes-omp-20261206/w62_compare_clauses.py`
- `research/experiments/w62-untested-primes-omp-20261206/w62_confirm_break.py`
- `research/experiments/w62-untested-primes-omp-20261206/w62_fast_scan.py`
- `research/experiments/w62-untested-primes-omp-20261206/w62_final_measure.py`
- `research/experiments/w62-untested-primes-omp-20261206/w62_k1_scan.py`
- `research/experiments/w62-untested-primes-omp-20261206/w62_measure_3001_4001.py`
- `research/experiments/w62-untested-primes-omp-20261206/w62_measure_omp.py`
- `research/experiments/w62-untested-primes-omp-20261206/w62_measure_w57.py`
- `research/experiments/w62-untested-primes-omp-20261206/w62_omp_measure.py`
- `research/experiments/w62-untested-primes-omp-20261206/w62_run.py`
- `research/experiments/w62-untested-primes-omp-20261206/w62_template_scan.py`
- `research/experiments/w62-untested-primes-omp-20261206/w62_validate_break.py`
- `research/experiments/w62-untested-primes-omp-20261206/w62_validate_break_compact.py`
- `research/experiments/w62-untested-primes-omp-20261206/w62_verify_fast_clauses.py`
- `research/experiments/w63-independent-recompute-omp-20261214/full_drat.py`

### B03（24 files, 0.12 MB）

- `research/experiments/w63-independent-recompute-omp-20261214/output/extend.json`
- `research/experiments/w63-independent-recompute-omp-20261214/output/full_drat.json`
- `research/experiments/w63-independent-recompute-omp-20261214/output/recompute.json`
- `research/experiments/w63-independent-recompute-omp-20261214/w63_recompute.py`
- `research/experiments/w64-c4-encoding-independence-omp-20261213/output/w64_c4_summary.json`
- `research/experiments/w64-c4-encoding-independence-omp-20261213/probe_budget.py`
- `research/experiments/w64-c4-encoding-independence-omp-20261213/recheck_w64.py`
- `research/experiments/w64-c4-encoding-independence-omp-20261213/w64_c4_p2207.py`
- `research/experiments/w64-c4-encoding-independence-omp-20261213/w64_summarize.py`
- `research/experiments/w64-c4-encoding-independence-omp-20261213/w65_budget.py`
- `research/experiments/w64-c4-encoding-independence-omp-20261213/w65_budget2.py`
- `research/experiments/w64-c4-encoding-independence-omp-20261213/w65_driver2.sh`
- `research/experiments/w64-c4-encoding-independence-omp-20261213/w65_run_all.sh`
- `research/experiments/w64-c4-encoding-independence-omp-20261213/w65_schedule.py`
- `research/experiments/w64-c4-encoding-independence-omp-20261213/w65_summarize.py`
- `research/experiments/w64-c4-encoding-independence-omp-20261213/w65_summarize2.py`
- `research/experiments/w64-c4-encoding-independence-omp-20261214/w64_c4_sweep.py`
- `research/experiments/w65-c4-unknown-1m-20261214/w65_c4_run.py`
- `research/experiments/w65-c4-unknown-1m-20261214/w65_gauss_run.py`
- `research/experiments/w65-c4-unknown-1m-20261214/w65_kissat_run.py`
- `research/experiments/w65-c4-unknown-1m-20261216/run_one.py`
- `research/experiments/w65-c4-unknown-1m-20261216/wait_kissat.sh`
- `research/experiments/w65-c4-unknown-1m-20261216/wait_launch.sh`
- `research/experiments/w65-c4-unknown-1m-complete-20261215/lane1.sh`

### B04（24 files, 0.10 MB）

- `research/experiments/w65-c4-unknown-1m-complete-20261215/lane2.sh`
- `research/experiments/w65-c4-unknown-1m-complete-20261215/laneA.sh`
- `research/experiments/w65-c4-unknown-1m-complete-20261215/laneB.sh`
- `research/experiments/w65-c4-unknown-1m-complete-20261215/laneC.sh`
- `research/experiments/w65-c4-unknown-1m-complete-20261215/probe.py`
- `research/experiments/w65-c4-unknown-1m-complete-20261215/run_k.py`
- `research/experiments/w65-c4-unknown-1m-complete-20261215/summarize.py`
- `research/experiments/w65-c4-unknown-1m-complete-20261215/verify_witness_4x4.cpp`
- `research/experiments/w65-c4-unknown-1m-complete-20261215/verify_witness_det.cpp`
- `research/experiments/w65-c4-unknown-1m-confirm-20261214/gen.py`
- `research/experiments/w65-c4-unknown-1m-final-omp-20261214/w65_final.py`
- `research/experiments/w65-c4-unknown-1m-final-omp-20261214/w65_pysat.py`
- `research/experiments/w65-c4-unknown-1m-final2-20261215/run_k.py`
- `research/experiments/w65-c4-unknown-1m-final2-20261215/verify_sat_witness.py`
- `research/experiments/w65-c4-unknown-1m-omp-20261214/w65_aggregate.py`
- `research/experiments/w65-c4-unknown-1m-omp-20261214/w65_c4_retry.py`
- `research/experiments/w65-c4-unknown-1m-omp-20261214/w65_check_witness.py`
- `research/experiments/w65-c4-unknown-1m-omp-20261214/w65_kissat.py`
- `research/experiments/w65-c4-unknown-1m-omp-20261214/w65_kissat_lane.py`
- `research/experiments/w65-c4-unknown-1m-omp-20261214/w65_robust.py`
- `research/experiments/w65-c4-unknown-1m-omp-20261214/w65_run1m.py`
- `research/experiments/w65-c4-unknown-1m-omp-20261214/w65_run_final.py`
- `research/experiments/w65-c4-unknown-1m-omp-20261214/w65_summarize.py`
- `research/experiments/w65-c4-unknown-1m-omp-20261214/w65_verify_sat.py`

### B05（24 files, 0.10 MB）

- `research/experiments/w65-c4-unknown-1m-omp-20261214/w65_verify_witness.py`
- `research/experiments/w65-c4-unknown-1m-repro-omp-20261214/run_one.py`
- `research/experiments/w65-c4-unknown-1m-repro-omp-20261214/w65_glucose.py`
- `research/experiments/w65-c4-unknown-1m-solver-dependent-20261215/run_all.sh`
- `research/experiments/w65-c4-unknown-1m-solver-dependent-20261215/run_lane.sh`
- `research/experiments/w65-c4-unknown-1m-solver-dependent-20261215/run_one.py`
- `research/experiments/w65-c4-unknown-followup-omp-20261214/w65_probe.py`
- `research/experiments/w65-c4-unknown-followup-omp-20261214/w65_summarize.py`
- `research/experiments/w66-c1-template-k45-48-omp-20261214/output/extend.json`
- `research/experiments/w66-c1-template-k45-48-omp-20261214/w66_extend.py`
- `research/experiments/w67-c1-template-k49-52-omp-20261214/output/extend.json`
- `research/experiments/w67-c1-template-k49-52-omp-20261214/w67_extend.py`
- `research/experiments/w68-c1-template-k53-56-omp-20261214/output/extend.json`
- `research/experiments/w68-c1-template-k53-56-omp-20261214/w68_extend.py`
- `research/experiments/w69-c1-template-k57-60-omp-20261215/output/extend.json`
- `research/experiments/w69-c1-template-k57-60-omp-20261215/w69_extend.py`
- `research/experiments/w70-c1-template-k61-64-omp-20261215/output/extend.json`
- `research/experiments/w70-c1-template-k61-64-omp-20261215/w70_extend.py`
- `research/experiments/w71-c1-template-k65-68-omp-20261215/output/extend.json`
- `research/experiments/w71-c1-template-k65-68-omp-20261215/w71_extend.py`
- `research/experiments/w72-c1-template-k69-72-omp-20261215/w72_extend.py`
- `research/experiments/w72-c1-template-k69-72-omp-20261216/edge_audit.py`
- `research/experiments/w72-c1-template-k69-72-omp-20261216/fast_forbidden_edges.cpp`
- `research/experiments/w72-c1-template-k69-72-omp-20261216/fast_forbidden_edges2.cpp`

### B06（24 files, 0.12 MB）

- `research/experiments/w72-c1-template-k69-72-omp-20261216/fast_forbidden_edges_resume.cpp`
- `research/experiments/w72-c1-template-k69-72-omp-20261216/output/extend.json`
- `research/experiments/w72-c1-template-k69-72-omp-20261216/verify_edges.cpp`
- `research/experiments/w72-c1-template-k69-72-omp-20261216/w72_extend.py`
- `research/experiments/w73-c4-k43-44-recovery-omp-20261216/run_one.py`
- `research/experiments/w74-c4-k44-sat-repro-omp-20261216/evidence-w73/cad.py`
- `research/experiments/w74-c4-k44-sat-repro-omp-20261216/evidence-w73/cad_save.py`
- `research/experiments/w74-c4-k44-sat-repro-omp-20261216/final_run.py`
- `research/experiments/w74-c4-k44-sat-repro-omp-20261216/independent_check.py`
- `research/experiments/w74-c4-k44-sat-repro-omp-20261216/output/final-k7-d1096-cadical195-b1000000/receipt.json`
- `research/experiments/w74-c4-k44-sat-repro-omp-20261216/output/honest-unit-k43-d1060-cadical195-b1000000/receipt.json`
- `research/experiments/w74-c4-k44-sat-repro-omp-20261216/output/honest-unit-k44-d1059-cadical195-b1000000/witness_points.txt`
- `research/experiments/w74-c4-k44-sat-repro-omp-20261216/output/w74-fresh-unit-k41-d1062-cadical195-b2000000/receipt.json`
- `research/experiments/w74-c4-k44-sat-repro-omp-20261216/output/w74-fresh-unit-k44-d1059-cadical195-b1000000/receipt.json`
- `research/experiments/w74-c4-k44-sat-repro-omp-20261216/output/w74-fresh-unit-k8-d1095-cadical195-b2000000/receipt.json`
- `research/experiments/w74-c4-k44-sat-repro-omp-20261216/run_exact.py`
- `research/experiments/w74-c4-k44-sat-repro-omp-20261216/run_kissat.sh`
- `research/experiments/w74-c4-k44-sat-repro-omp-20261216/run_kissat_unit.py`
- `research/experiments/w74-c4-k44-sat-repro-omp-20261216/run_one.py`
- `research/experiments/w74-c4-k44-sat-repro-omp-20261216/run_unit.py`
- `research/experiments/w74-c4-k44-sat-repro-omp-20261216/run_unit_cli.py`
- `research/experiments/w74-c4-k44-sat-repro-omp-20261216/verify_full_cnf.py`
- `research/experiments/w74-c4-k44-sat-repro-omp-20261216/verify_unit_witness.py`
- `research/experiments/w74-c4-k44-sat-repro-omp-20261216/w74_lane.py`

### B07（24 files, 0.19 MB）

- `research/experiments/w75-c1-template-k73-76-omp-20261216/fast_forbidden_edges2.cpp`
- `research/experiments/w75-c1-template-k73-76-omp-20261216/verify_edges.cpp`
- `research/experiments/w75-c1-template-k73-76-omp-20261216/w75_extend.py`
- `research/experiments/w75-c1-template-k73-76-omp-20261217/fast_forbidden_edges2.cpp`
- `research/experiments/w75-c1-template-k73-76-omp-20261217/output/extend.json`
- `research/experiments/w75-c1-template-k73-76-omp-20261217/verify_edges.cpp`
- `research/experiments/w75-c1-template-k73-76-omp-20261217/w75_extend.py`
- `research/experiments/w77-c1-template-k77-80-omp-20261216/fast_forbidden_edges2.cpp`
- `research/experiments/w77-c1-template-k77-80-omp-20261216/output/extend.json`
- `research/experiments/w77-c1-template-k77-80-omp-20261216/output/full_drat.json`
- `research/experiments/w77-c1-template-k77-80-omp-20261216/verify_edges.cpp`
- `research/experiments/w77-c1-template-k77-80-omp-20261216/w77_extend.py`
- `research/knowledge/items/K1730-lemma-s-local-core-width-tau-b.md`
- `research/knowledge/items/K1731-c1-template-determinant-boundary-refuted-restricted.md`
- `research/knowledge/items/K1732-c2-k1-contig-conjecture-refuted-mod4-restricted.md`
- `research/knowledge/items/K1733-c4-candidate-b-2207-status-restricted.md`
- `research/log/2026-12-06-c1-template-determinant-omp.md`
- `research/log/2026-12-06-c2-untested-primes-omp.md`
- `research/log/2026-12-06-lemma-s-c2-knowledge-drafts-omp.md`
- `research/log/2026-12-13-c1-template-k41-44-omp.md`
- `research/log/2026-12-13-c4-encoding-independence-omp.md`
- `research/log/2026-12-14-c1-template-k45-48-omp.md`
- `research/log/2026-12-14-c4-unknown-1m-omp.md`
- `research/log/2026-12-15-c1-template-k49-52-omp.md`

### B08（10 files, 0.14 MB）

- `research/log/2026-12-15-c1-template-k53-56-omp.md`
- `research/log/2026-12-15-c1-template-k57-60-omp.md`
- `research/log/2026-12-15-c1-template-k61-64-omp.md`
- `research/log/2026-12-15-c1-template-k65-68-omp.md`
- `research/log/2026-12-16-c1-template-k69-72-omp.md`
- `research/log/2026-12-16-c4-k43-44-recovery-omp.md`
- `research/log/2026-12-16-c4-k44-sat-repro-omp.md`
- `research/log/2026-12-17-c1-template-k73-76-omp.md`
- `research/log/2026-12-17-c1-template-k77-80-omp.md`
- `research/log/2026-12-17-knowledge-integration-w59-w78-omp.md`

## 付録 A 結論（再掲）

- **新規 K 番号**: K1730〜K1733 の 4 件。
- **check.py**: 715 items / 2389 errors / 0 warnings。新規 4 項目のエラー 0、既存 2389 件は作業前と同一。
- **push バッチ案**: 8 バッチ・178 files・約 1.23 MB(単一ファイル最大 58 KB)。巨大 edge/CNF/DRAT、`__pycache__`、稼働中 W76/W78 は除外。

（完）

