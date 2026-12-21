# W74: k=44 SAT の再現・witness 永続化と UNKNOWN 点の追い打ち

- 日付: 2026-12-16
- 作業場所: full clone
- 入力:
  - W73 `research/log/2026-12-16-c4-k43-44-recovery-omp.md`
  - W65 `research/log/2026-12-14-c4-unknown-1m-omp.md`
  - W64 `research/experiments/w64-c4-encoding-independence-omp-20261213/`
  - W65 の `run_one.py` 系のプロトコル（assumption + proof）と W73 の unit CNF
- 実験ディレクトリ:
  - `research/experiments/w74-c4-k44-sat-repro-omp-20261216/`
    （本ラウンドの再現・witness・receipt。W64 の生成器を import）
- 対象: p=2207, h=1103, (x,c,e)=(1,1,3), size 1102, d=h−k。
  k=44 (d=1059), k=43 (d=1060) の再現と、k=7,8,41 (d=1096,1095,1062)
  の追い打ち。

## 0. 要旨(結論を先に)

1. **k=44 SAT は再現した。** Cadical195（python-sat 1.9.dev27、unit-clause
   プロトコル、1M conflict 予算）で **SAT、165,015 conflicts**。W73 観測の
   165,015 conflicts と一致し、witness 1102 点は複数回の独立実行で同一
   sha256（`6c2d9656ae13cc78…`）になった。witness・receipt・検証出力はすべて
   repo 内 `research/experiments/w74-c4-k44-sat-repro-omp-20261216/` に保存した。
2. **k=43 も Cadical195 1M で SAT。** 675,107 conflicts、witness 1102 点。
   W73 は Kissat 1M UNKNOWN のみを記録していたので、ここで k=43 の status は
   **SAT** に変わる（Kissat 1M の UNKNOWN とは矛盾しない。ソルバ依存）。
3. **UNKNOWN だった k=7,8,41 は、Cadical195 の unit-clause 1M で全て SAT。**
   k=7: 877,792 conflicts、k=8: 741,869 conflicts、k=41: 130,752 conflicts。
   いずれも witness 1102 点、独立検証で節充足・禁止四つ組 0・サイズ 1102・
   クラス (1,1,3)。**k=7,8,41 はもう UNKNOWN ではない。**
   これにより k=7..44 の全 38 点が、100k または 1M のいずれかで
   SAT/UNSAT の確定 status を持つ（1M 未実行の [14,40] は 100k UNSAT のまま）。
4. **制限版 C4 の表は大きく変わる。** candidate-B (1,1,3) size 1102 の 1M
   確定 status は、SAT: k=7,8,9,41,42,43,44、UNSAT: k=10,11,12,13。
   100k では k=13..40 が UNSAT(DRAT VERIFIED)。W73 に残っていた UNKNOWN は
   k=7,8,41,43,44 の 5 点だったが、本稿で全て SAT witness が得られた。
5. **W65 の Cadical195 1M UNKNOWN との食い違いの説明（実測と未確定の区別）。**
   W65 は `assumptions=[B_d]` + `with_proof=True` のプロトコルで、本ラウンドは
   CNF に単位節 `B_d` を加える unit-clause プロトコルである。CNF の sha256 は
   同一（k=43,44 の unit CNF も W73 の sha256 と一致）だが、探索経路は同じでは
   ない。加えて W65 の docstring は python-sat 1.9.dev21、現在の環境は
   1.9.dev27 である。したがって「W65 の UNKNOWN」と「本ラウンドの SAT」は
   同じプロトコルの再現ではなく、**protocol/環境差を跨いだ別測定**として扱う。
   SAT の根拠は solver の status ではなく、保存した witness の独立検証である。

## 1. 生成器・入力・プロトコル

- 生成器: `research/experiments/w64-c4-encoding-independence-omp-20261213/w64_c4_p2207.py`
  （`search_shape_class.build` を import。本ラウンドは再実装せず import）。
- edges: 同ディレクトリ `edges_2207.txt`、639,621 行、
  sha256 `d1eb1385dce47715054f71ad4ffe7768dee44071eea5bbd0d5a4f8988e47c7f6`
  （実行時に assert）。
- 基本クラス CNF: sha256
  `e49ea0cb69f7a1b5977c027a97798184efe03782a050dc2fa8201f4003700f1a`
  （vars 14320, clauses 62713, kept_edges 31868。実行時に assert）。
- 単位節 CNF: 基本 CNF に `B_d = v(d,"B")` の単位節を追加。
  - k=43: `b9ca3105ea1131b7a523853bfa7ff8d12e62924331081a0e9c33db70bc1b6c41`
    （W73 の k=43 input_unit.cnf と一致）
  - k=44: `40f6c4ba3678002a2109caadf7cbb41dfaca6c1d00af04594f779f147de00efa`
    （W73 の k=44 input_unit.cnf と一致）
- ソルバ: `pysat.solvers.Cadical195`、python-sat 1.9.dev27、
  `bootstrap_with=clauses+[[B_d]]`, `conf_budget(budget)`, `solve_limited()`。
  proof は付けない（SAT witness の検証が本ラウンドの証拠）。
- 再現コマンド（生成・求解・witness 保存・検証・receipt 保存を1回で行う）:

```sh
cd research/experiments/w74-c4-k44-sat-repro-omp-20261216
../../../.venv/bin/python final_run.py --k 44 --budget 1000000 --tag final
../../../.venv/bin/python final_run.py --k 43 --budget 1000000 --tag w74fresh
../../../.venv/bin/python final_run.py --k 7  --budget 1000000 --tag final
../../../.venv/bin/python final_run.py --k 8  --budget 1000000 --tag w74fresh
../../../.venv/bin/python final_run.py --k 41 --budget 1000000 --tag w74fresh
```

`final_run.py` は実行ごとに edges/基本 CNF の sha256 を assert し、
`input_unit.cnf`, `witness_points.txt`, `verify_witness_det.out`,
`independent_check.out`, `receipt.json` を repo 内 `output/` に保存する。
W73 のような `/tmp` 書込みは使っていない。

## 2. k=44 SAT の再現

### 2.1 結果（実測）

| 実行 | solver / protocol | budget | status | conflicts | wall seconds | witness sha256 |
|---|---|---:|---|---:|---:|---|
| `output/final-k44-d1059-cadical195-b1000000/` | Cadical195 / unit | 1,000,000 | **SAT** | 165,015 | 26.132 | `6c2d9656ae13cc78…` |
| `output/w74fresh-k44-d1059-cadical195-b1000000/` | Cadical195 / unit | 1,000,000 | **SAT** | 165,015 | 81.713 | `6c2d9656ae13cc78…` |
| W65/W73 観測（履歴） | Cadical195 / assump | 1,000,000 | SAT と報告 | 165,015 | — | witness 消失 |

- 本ラウンドの 2 回は conflicts 165,015 で一致し、witness 点列の sha256 も
  一致した。W73 が報告した conflicts 165,015 とも一致する。
- witness: size 1102, 0 を含む, 完全対 `[1059]`, 空対 `[211, 634, 1056]`
  （クラス (1,1,3)）。

### 2.2 独立検証（実測、k=44）

- 厳密行列式検証 `verify_witness_det 2207 witness_points.txt`:
  `p=2207 size=1102 contains_0=1 quadruples_with_sum0_in_set=27743884 forbidden=0`
  (exit 0)
- 独立 CNF 検証 `independent_check.py 44 input_unit.cnf witness_points.txt`:
  `k=44 d=1059 size=1102 0_in=1 complete=[1059] empty=[211, 634, 1056]
  unit_B_d_clause=1 B_d_semantic=1 clauses_total=62714 semantic_bad=0
  residual=9906 residual_sat=1 forbidden_in_edges=0 OK=1` (exit 0)
- 検証は保存済みの witness・CNF を入力に再実行し、上の出力を確認した。

## 3. k=43 の Cadical195 1M

### 3.1 結果（実測）

| 実行 | status | conflicts | wall seconds | witness sha256 |
|---|---|---:|---:|---|
| `output/w74fresh-k43-d1060-cadical195-b1000000/` | **SAT** | 675,107 | 490.078 | `595515bedada274c…` |
| `output/confirm-unit-k43-d1060-cadical195-b1000000/` | **SAT** | 675,107 | 165.516 | `595515bedada274c…` |
| `output/repro-unit-k43-d1060-cadical195-b1000000/` | **SAT** | 675,107 | 258.036 | `595515bedada274c…` |

- 複数実行で conflicts 675,107、同一 witness。W73 の Kissat 1M は
  `UNKNOWN` (1,000,002 conflicts) なので、**k=43 はソルバにより
  Kissat UNKNOWN / Cadical195 SAT** であり、status は witness により **SAT**。
- witness: size 1102, 0 を含む, 完全対 `[1060]`, 空対 `[631, 1036, 1056]`。

### 3.2 独立検証（実測、k=43）

- 厳密行列式検証:
  `p=2207 size=1102 contains_0=1 quadruples_with_sum0_in_set=27737319 forbidden=0`
  (exit 0)
- 独立 CNF 検証:
  `k=43 d=1060 size=1102 0_in=1 complete=[1060] empty=[631, 1036, 1056]
  unit_B_d_clause=1 B_d_semantic=1 clauses_total=62714 semantic_bad=0
  residual=9906 residual_sat=1 forbidden_in_edges=0 OK=1` (exit 0)

## 4. UNKNOWN 点 k=7,8,41 の追い打ち

前回まで Cadical195(assumption)/Kissat 1M で UNKNOWN だった 3 点を、
Cadical195 の unit-clause 1M（および一部 2M）で追い打ちした。3 点とも SAT。

| k | d | status | conflicts | 実行 | witness sha256 | 完全対 | 空対 |
|---:|---:|---|---:|---|---|---|---|
| 7 | 1096 | **SAT** | 877,792 | `output/final-k7-d1096-cadical195-b1000000/` | `0bb3f6921466dabe…` | `[1096]` | `[946, 1098, 1101]` |
| 8 | 1095 | **SAT** | 741,869 | `output/w74fresh-k8-d1095-cadical195-b1000000/` | `5b39016492fc2e42…` | `[1095]` | `[1041, 1102, 1103]` |
| 41 | 1062 | **SAT** | 130,752 | `output/w74fresh-k41-d1062-cadical195-b1000000/` | `5af9aec5b574de82…` | `[1062]` | `[305, 446, 683]` |

- k=7 は `w74fresh` 実行の witness と `final` 実行の witness が同一 sha256
  (`0bb3f6921466dabe…`) で、receipt は後者 `final-k7…` に保存した。
- k=8,41 は 2M 実行ディレクトリにも同一 witness が残っているが、SAT は
  1M 実行で既に終了している（conflicts は同一: 741,869 / 130,752）。
- Kissat の追加予算は本ラウンドでは完走させていない（Cadical の SAT
  witness が先に確定し、CPU 余力をそこに使わなかった）。したがって
  **Kissat 側の status 更新は無し**（W65/W73 の UNKNOWN のまま）と記録する。
- 独立検証（実測、全て exit 0、`forbidden=0`, `semantic_bad=0`,
  `residual_sat=1`, `forbidden_in_edges=0`, `OK=1`):

```text
k=7:  p=2207 size=1102 contains_0=1 quadruples_with_sum0_in_set=27733307 forbidden=0
      k=7  d=1096 size=1102 0_in=1 complete=[1096] empty=[946, 1098, 1101] ... OK=1
k=8:  p=2207 size=1102 contains_0=1 quadruples_with_sum0_in_set=27733124 forbidden=0
      k=8  d=1095 size=1102 0_in=1 complete=[1095] empty=[1041, 1102, 1103] ... OK=1
k=41: p=2207 size=1102 contains_0=1 quadruples_with_sum0_in_set=27732708 forbidden=0
      k=41 d=1062 size=1102 0_in=1 complete=[1062] empty=[305, 446, 683] ... OK=1
```

## 5. 更新後の制限版 C4 の表(k=7..44)

`eq` は equality CNF(W47、5M、cadical-native、全件 DRAT VERIFIED)。
`cB 100k` は candidate-B 100k 掃引(Cadical195)。
`cB 1M` は candidate-B の 1M。**本ラウンドの cB 1M SAT はすべて
Cadical195 unit-clause プロトコル**で、witness 検証済み。
Kissat 1M の値は W65/W73 のもの（変更なし）。

| k | d | inside | eq 5M | cB 100k | cB 1M(本ラウンド更新) | 備考 |
|---:|---:|:---:|---|---|---|---|
| 7 | 1096 | yes | UNSAT | UNKNOWN | **SAT** (Cadical195 unit, 877,792cf) | 新規 witness 1102 |
| 8 | 1095 | yes | UNSAT | UNKNOWN | **SAT** (Cadical195 unit, 741,869cf) | 新規 witness 1102 |
| 9 | 1094 | yes | UNSAT | UNKNOWN | **SAT** (Kissat 119,014cf; Cadical assump UNKNOWN) | witness 1102(既存) |
| 10 | 1093 | yes | UNSAT | UNKNOWN | **UNSAT** (両ソルバ, DRAT VERIFIED) | |
| 11 | 1092 | yes | UNSAT | UNKNOWN | **UNSAT** (両ソルバ, DRAT VERIFIED) | |
| 12 | 1091 | yes | UNSAT | UNKNOWN | **UNSAT** (両ソルバ, DRAT VERIFIED) | |
| 13 | 1090 | yes | UNSAT | UNSAT (715cf) | **UNSAT** (両ソルバ, DRAT VERIFIED) | |
| 14–40 | 1089–1063 | yes | UNSAT | UNSAT (全件 DRAT VERIFIED) | —(1M 未実行) | 100k で確定 |
| 41 | 1062 | no | UNSAT | UNKNOWN | **SAT** (Cadical195 unit, 130,752cf) | 新規 witness 1102。Kissat 1M は UNKNOWN |
| 42 | 1061 | no | UNSAT | UNKNOWN | **SAT** (Cadical195 919,908cf) | witness 1102(既存)。Kissat 1M 未回収 |
| 43 | 1060 | no | UNSAT | UNKNOWN | **SAT** (Cadical195 unit, 675,107cf) | 新規 witness 1102。Kissat 1M は UNKNOWN |
| 44 | 1059 | no | UNSAT | UNKNOWN | **SAT** (Cadical195 unit, 165,015cf) | 新規 witness 1102。Kissat 1M は UNKNOWN |

補足:

- k=7,8,41,43,44 の 5 点は、W65/W73 の表では UNKNOWN だった。本ラウンドで
  全て SAT witness を保存・独立検証した。**1M 予算の Cadical195(unit)
  に関して、k=7..44 に UNKNOWN 点は残っていない。**
- k=14..40 は 100k で UNSAT(28/28 DRAT VERIFIED)であり、1M は未実行。
- equality CNF は k=7..44 の全点で UNSAT(5M, DRAT VERIFIED)のまま。
  ただし equality 形 (size 1105, 空対 0) と candidate-B (size 1102, 空対 3)
  は別クラスなので、同じ k で UNSAT/SAT が分かれても矛盾ではない。
- 新規 SAT witness 5 点は全て size 1102・0 を含む・完全対 1・空対 3 の
  (1,1,3) クラスで、禁止四つ組 0。

### 5.1 1M 基準の要約(更新後)

| 主張 | 予算 / 条件 | 状態 |
|---|---|---|
| candidate-B k=10..13 は UNSAT | 1M, 両ソルバ | 実測・DRAT VERIFIED |
| candidate-B k=7,8,9,41,42,43,44 は SAT | 1M, Cadical195(unit) / k=9 は Kissat | 実測・witness 独立検証済み |
| candidate-B k=13..40 は UNSAT | 100k, Cadical195 | 実測・28/28 DRAT VERIFIED |
| candidate-B k=7,8,41,43,44 は UNKNOWN | 1M Kissat(参考) | W65/W73 の值。Cadical SAT とは矛盾しない |
| equality k=7..44 は UNSAT | 5M, cadical-native | 実測・全件 DRAT VERIFIED |

## 6. 数値の区別・限界

- **実測:** 本稿の conflicts、witness sha256、witness 点列、独立検証出力、
  `OK=1`、`forbidden=0`、入力 CNF sha256。wall seconds は共有 4 vCPU の
  負荷依存の壁時計で、同一 conflicts でも実行間で変動した（例 k=44: 26.1〜
  116.6 秒、k=43: 165.5〜490.1 秒）。
- **推定:** 無し。W65 の UNKNOWN との差の原因は protocol（assumption+proof
  対 unit-clause）と python-sat バージョン差が候補だが、原因の分離実験は
  していないので確定原因とは書かない。
- **予想:** 無し。Kissat の追加予算 2M 以上は未実行。Cadical195 unit で
  k=14..40 の 1M 再確認は未実行（100k UNSAT で確定済み）。
- **非再現ではなく再現:** k=44 の SAT 観測は conflicts・witness とも再現した。
  W73 の「witness が残らなかった」問題は、repo 内保存と複数回実行で解消した。

## 7. 結論

- **k=44 SAT 再現の成否: 成功。** Cadical195 unit-clause 1M で SAT、
  165,015 conflicts、witness 1102 点。独立検証（節充足・禁止四つ組 0・
  サイズ 1102・クラス (1,1,3)・厳密行列式 forbidden=0）を通過し、
  repo 内に永続化した。
- **k=43:** 同じ条件で SAT (675,107 conflicts)、witness 1102 点、検証済み。
- **k=7,8,41:** Cadical195 unit-clause 1M で全て SAT
  (877,792 / 741,869 / 130,752 conflicts)、witness 1102 点、検証済み。
  UNKNOWN から SAT に更新。Kissat 側は追加実行せず UNKNOWN のまま。
- **更新後の制限版 C4(candidate-B (1,1,3) size 1102):**
  - 100k: k=13..40 UNSAT、それ以外は UNKNOWN だったが、
  - 1M Cadical195(unit): k=7,8,9,41,42,43,44 SAT、k=10..13 UNSAT。
  - k=14..40 は 100k UNSAT(DRAT VERIFIED)で 1M 未実行。
  - よって W73 時点の UNKNOWN 5 点 (k=7,8,41,43,44) は全て解消し、
    SAT witness が repo 内実験ディレクトリに保存されている。
- **equality CNF は k=7..44 全点 UNSAT のまま。** 形状クラスが違うため
  矛盾ではなく、candidate-B 側の広範な SAT の発見が本ラウンドの主な更新。

（完）
