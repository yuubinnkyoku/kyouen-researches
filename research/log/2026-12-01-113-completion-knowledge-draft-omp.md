# W55: (1,1,3) 検証完了時の知識化ドラフト（条件付き文案）

作業場所: `~/workspace/kyouen-omp/full`
日付: 2026-12-01
目的: p=2647 shape class (1,1,3) の3枝検証が完了した場合に、そのまま使える知識化文案（新規K項目 / K0706更新差分 / K0869追記）を用意する。検証失敗時の文案も用意する。

対象クラス CNF（基底）: 17,180 変数 / 90,891 節 / kept_edges 53,886、SHA-256 `eb5ff4d01f5792cad1f638edd83be0faecab2349050ed14c27dab4aa012d8361`（W23。`research/log/2026-11-18-split113-partition-proof-omp.md` 経由）。
3枝分割 {t0,t1,t2}（候補B: 単位節追記による静的 cube-and-conquer）が割当空間の完全分割であること、全枝 UNSAT なら F UNSAT であることは W50 で**数学的に証明済み**（同 log、定理2・定理3）。

数値の区別:
- **実測** = 領収書ファイル（solve.log / check.log / verify-*.log / progress.log）で直接読んだ値。
- **記入待ち** = 本ドラフト作成時点（2026-12-01 04:00Z 頃）に領収書が無く、検証完了時に記入する値。捏造しない。
- **推定** = 実測からの計算・外挿。

---

## 結論欄（要約）

**現時点（2026-12-01 04:00Z）: 検証は未完のため、以下の草案はすべて条件付きである。**

| 項目 | 状態 |
|---|---|
| 3枝の UNSAT 判定 | 完了（枝0 `27,913,289` conflicts / 枝1 `27,025,722` / 枝2 `2,035,920`、いずれも Solver exit 20）|
| 枝2 の DRAT 検証 | **VERIFIED**（drat-trim exit 0、389.703 秒）— 実測 |
| 枝2 の LRAT 検証 | **VERIFIED**（lrat-check `c VERIFIED`、100.75 秒）— 実測 |
| 枝0 の DRAT 検証 | **REJECTED（exit 137 = OOM、334.118 秒で途中終了）** — 実測。検証失敗ではなく checker のメモリ不足 |
| 枝1 の検証 | **未実施** — 実測（`b1.*` が存在しない）|
| 枝0 の LRAT 再求解（ルートB） | **実行中**（2026-12-01 03:30 開始。`b0.solve.log` に未だ `s` 行なし、`b0.lrat` 成長中）— 実測 |
| 枝1 の LRAT 再求解 | 未着手 — 実測 |
| A(2647) の上界 | **1322 のまま**（(1,1,3) が未確定）|

- **条件成立時（枝0・枝1 が LRAT で VERIFIED、枝2 は既 VERIFIED、W50 の分割完全性を使用）**:
  **A(2647) ≤ 1321** が確立する。上界が 1322 → 1321 へ 1 下がる。
- **条件失敗時（枝0 または枝1 の LRAT 検証が VERIFIED しない）**:
  A(2647) ≤ 1321 を主張しない。(1,1,3) は未解決のままで、DRAT 監査済み上界は 1322（3クラス）に留まる。

（本欄の最終記入は §5 の実測値一覧を埋めた後に行う。）

---

## 0. 検証領収書の現状スナップショット（実測）

領収書の一次置き場は repo 外の `~/workspace/kyouen-omp/tasks/w40-split-pilot-113/`（`full` clone の外。AGENTS.md の artifact 規約により repo 内には manifest と hash のみ置く）。

### 0.1 3枝の求解（`work/progress.log`・各 `run.log` 実測）

| 枝 | stage | 判定 | exit | conflicts | wall (s) | solver maxrss | sub.cnf sha256 |
|---|---|---|---|---|---|---|---|
| 枝0 | b35000000 | SOLVER_UNSAT | 20 | 27,913,289 | 9,548.088 | 122.41 MB | `ad01c5419d8864c7c06bd2d6f37c4abae3727699da3333fec707bb70dd0c7309` |
| 枝1 | b35000000 | SOLVER_UNSAT | 20 | 27,025,722 | 8,507.873 | 133.05 MB | `9b8ea37fe074c13c4866f3b3e5b34fdf4c4453f7dd1edf9bd197fbf01df00977` |
| 枝2 | b5000000 | SOLVER_UNSAT | 20 | 2,035,920 | 458.627 | 42.89 MB | `a260d381e6d2743e82ba99e187e0430111fa8038bea292d54685b16cfb71a05c` |

### 0.2 DRAT 検証（`verify-branch0.log` / `verify-branch2.log` 実測）

- チェッカ: drat-trim、binary sha256 `92f0aa9575ed519d66a99b8b1b3dde6ece4618ae4c202a3a4b200265dda0aa7a`、`binary_proof: true`。
- 枝2: `verdict: VERIFIED`, `exit_code: 0`, `verification_seconds: 389.703`。
  入力 `a260d381…`、proof `adc5c60f472b14af1397f4c6507974f58d9837c049fa3bc0ab8a6d583c09ac3ed`、proof.gz `7b363714…`。
  drat-trim.log: `s VERIFIED`、`985705 of 2136310 lemmas in core`、`0 RAT lemmas in core`、`verification time: 389.637 seconds`。
- 枝0: `verdict: REJECTED`, `exit_code: 137`, `verification_seconds: 334.118`。
  入力 `ad01c541…`、proof `0462b62a2146f2c79ad8a1dd5ecfb367060ab11ef70fb7a5a9ef30af6d0e7794`、proof.gz `f9eca5d5…`。
  **exit 137 は OOM kill**（`17839 Killed | setsid --wait drat-trim ...`）。証明本体は無傷で、drat-trim の parse が 6 GiB cgroup で落ちた。
  補足（推定根拠）: drat-trim は parse 時に証明全体の節 DB を RAM 展開する。枝0 の DB は約 10.54 GiB、parse ピーク約 11.3 GiB（`research/log/2026-12-01-113-lowmem-verify-design-omp.md` §1.5）。
- 枝1: DRAT 検証の領収書は存在しない（未実施）。

### 0.3 LRAT 検証（領収書実測）

領収書ディレクトリ: `~/workspace/kyouen-omp/tasks/w40-split-pilot-113/work/lrat/`

| ファイル | 内容 | 実測値 |
|---|---|---|
| `b2.solve.log` | 枝2 の LRAT 再求解 | `s UNSATISFIABLE`(行979)、conflicts 2,035,920、exit 20、process 543.58 s / real 556.17 s、maxrss 44.35 MB |
| `b2.lrat` | 枝2 の LRAT | 6,906,901,756 B、sha256 `b732e5afb968a07909e91c26da4b693f7569f530c5026b6cc2afd54003fa887a` |
| `b2.check.log` | `lrat-check sub.cnf b2.lrat` | `c VERIFIED`、`Added clauses = 2227202. Deleted clauses = 2171847. Max live clauses = 134388`、`verification time = 100.75 secs`、maxrss 45,108 KB |
| `b2.sha256` | 入力・LRAT の hash 固定 | sub.cnf `a260d381…`、b2.lrat `b732e5af…` |
| `b0.solve.log` | 枝0 の LRAT 再求解 | **実行中**（`s` 行なし）|
| `b0.lrat` | 枝0 の LRAT | **生成中**（2026-12-01 03:57 時点で 15,470,350,336 B、成長中）|
| `b0.check.log` / `b1.*` | 枝0 check / 枝1 一式 | **存在しない（未完了）**|

- チェッカ: `lrat-check`、binary sha256 `e9e71c96b68dc9ed22db35d7581e613e6b161ffbc82c20cba5699f8320a065b8`。
- 再求解ソルバ: `cadical` `--lrat --no-binary -c 35000000`、binary sha256 `26a5daca4f95b2fc4970e735e91fd18031d74e1dcef0f9435ce01c3f8d2fde41`（Version 3.0.1 `c6073042…`）。
- **枝2 の LRAT（`b2.*`）は本ルートB で既に完走している**（solve + check）。枝0/枝1 の LRAT は別途生成中/未着手。

### 0.4 各枝は独立の領収書が必要（compose 不可）

`rat_check.log`（実測）: 枝の締め節 `C = (-v_a)` は `-v_a` について RAT ではなく RUP でもない
（`non-RUP resolvents: 2`, `VERDICT: NOT RAT -> receipts must stay per-branch`）。
したがって **1枝の検証から他枝へ合成・流用できない**。3枝それぞれに独立の領収書（solve.log + check.log + sha256）が要る。これは §1 の K 項目が「3枝別々の領収書」を artifact にする理由。

---

## 1. 新規知識項目ドラフト（検証完了時に使用）

ファイル名案: `research/knowledge/items/K<仮番号>-p2647-113-lrat-verified-A-1321.md`
（`K<仮番号>` は作業中の仮番号。統合時に main の最新 K 番号へ再採番する。frontmatter の `id` と一致させる。）

```markdown
---
id: K<仮番号>
title: p=2647 サイズ1322 形状クラス(1,1,3) の3枝 UNSAT を LRAT 再求解+独立チェックで検証し A(2647) ≤ 1321 を確立
kind: verification
status: verified
topics: [maximum-safe, geometry, verification, certificates]
aliases: []
relations:
- type: verifies
  target: K0711
  note: 上界 A(2647) <= 1322 を最後の未解決クラス (1,1,3) まで閉じ、1321 へ 1 下げる
- type: verifies
  target: K0870
  note: (1,1,3) 層別ラダーで決着した d に依存せず、クラス全体の3枝 UNSAT を検査した
- type: depends_on
  target: K0869
  note: 同クラスの他3形状クラス DRAT 監査と同じ「クラス CNF 単位の独立監査」の流儀
- type: depends_on
  target: K0706
  note: 同素数・同対象の等号不達成 (A < 1325) の上界を 1321 まで締める
- type: depends_on
  target: K0712
  note: 固定原点・一完全対の三値還元に基づくクラス CNF (基底 SHA eb5ff4d0…) の使用
- type: supports
  target: K0706
  note: A(2647) <= 1321 は K0706 の「等号不達成」上界の強化
artifacts:
- path: research/experiments/parabola-ternary-selection-20261109/output/w55-lrat-113/b0/audit.json
  role: data
  note: 枝0 LRAT 領収書。solve.log/check.log の判定と秒数、sub.cnf と LRAT の sha256、checker/solver バイナリ sha256、checker exit 0 と `c VERIFIED`。（検証完了時に配置・確定）
- path: research/experiments/parabola-ternary-selection-20261109/output/w55-lrat-113/b1/audit.json
  role: data
  note: 枝1 LRAT 領収書（同上）。（検証完了時に配置・確定）
- path: research/experiments/parabola-ternary-selection-20261109/output/w55-lrat-113/b2/audit.json
  role: data
  note: 枝2 LRAT 領収書。実測済み（b2.check.log: exit 0, VERIFIED, 100.75 s、b2.sha256）。検証完了時に配置
- path: research/experiments/parabola-p2207-no-equality-witness-20261107/w20_drat_1322.py
  role: solver
  note: クラス CNF と sub CNF の生成ドライバ（3枝分割の単位節は split_113.py 系）
- path: research/log/2026-11-18-split113-partition-proof-omp.md
  role: proof
  note: 3枝分割が割当空間の完全分割であること・全枝 UNSAT => F UNSAT の数学的証明（W50）
scope: p=2647、size=1322、形状クラス (x,c,e)=(1,1,3) の3つの sub CNF（枝0/枝1/枝2）。各 sub CNF の UNSAT 判定と LRAT 証明の独立チェックに限る。A(2647) の値そのものの計算は含まない（上界 1321 のみ）。
evidence: 3枝とも Solver exit 20（SOLVER_UNSAT、conflicts 枝0 27,913,289 / 枝1 27,025,722 / 枝2 2,035,920）。枝0/枝1 は CaDiCaL 3.0.1 `--lrat --no-binary` 再求解で LRAT を生成し `lrat-check` で VERIFIED（枝2 は既に完走、b2.check.log）。sub.cnf と LRAT の sha256 を各 audit.json に固定。W50 の分割完全性証明と合わせ A(2647) ≤ 1321。
---

## 命題・範囲

p=2647、size=1322、形状クラス `(x,c,e)=(1,1,3)` の UNSAT クラス CNF を、割当空間を
完全被覆する3枝（候補B、W50 で完全分割性を証明）へ分割した各 `sub_k` について、
UNSAT を LRAT 証明付きで独立チェックした。

この3枝がすべて UNSAT かつ検証済みであることから、W50 定理3（全枝 UNSAT ⇒ 基底 F UNSAT）と
合わせて **形状クラス (1,1,3) は UNSAT**、したがって
[K0711](K0711-p2647-safe-lower-bound-1292.md)・[K0869](K0869-p2647-size1322-three-class-drat-audit.md)
の上界 **A(2647) ≤ 1322** からさらに **A(2647) ≤ 1321** が従う。
[K0706](K0706-p2647-no-parabola-equality-witness.md) の等号不達成上界も 1325 から 1321 へ強まる。
A(2647) の正確な値（1321 か、それ未満か）は確定しない。

## 検証方式（DRAT 検証との違い）

- 枝2 は従来どおり drat-trim（DRAT、binary proof）で検証済み（exit 0, 389.7 秒）。
- 枝0・枝1 は証明が巨大（DRAT 6.98 GB / 6.79 GB）で、6 GiB 環境の drat-trim が parse 時に
  OOM（枝0 は exit 137）になるため、**DRAT を直接検証せず**、
  ルートB = **CaDiCaL に `--lrat --no-binary` を付けて各枝を再求解し、得た LRAT を
  `lrat-check` で検証**した（`research/log/2026-12-01-113-lowmem-verify-design-omp.md` §2.2・§4）。
- 手順（各枝）: `cadical --lrat --no-binary -c 35000000 sub.cnf b<k>.lrat` →
  `lrat-check sub.cnf b<k>.lrat`。`lrat-check` が `c VERIFIED` と exit 0 を返すことを要求。

## 根拠

1. 3枝 UNSAT（Solver exit 20）。枝0/枝1 の conflict は 27.9M / 27.0M、枝2 は 2.0M。
2. 枝0/枝1 の LRAT 再求解が `s UNSATISFIABLE` を出し、`lrat-check` が各枝を VERIFIED（記入待ち）。
   枝2 は LRAT でも VERIFIED（実測 b2.check.log: `c VERIFIED`, 100.75 秒）。
3. 各 `sub_k` は W50 §1 の 3枝分割（t0=`15847`、t1=`-15847 15868`、t2=`-15847 -15868`）で、
   全割当をちょうど1枝が被覆する（W50 定理2）。全枝 UNSAT なら基底 F UNSAT（定理3）。
4. 各枝の領収書は `rat_check.log`（NOT RAT）の理由により独立で、合成していない。

## 限界

- **LRAT 検証は DRAT 検証とは独立な経路であり、同一性がない**（重要）。
  - ルートB は各枝を再求解して**別の証明**（LRAT）を生成する。元の DRAT 証明とは
    トレースが異なりうる（枝2 の実測例: 元求解 458.6 s / LRAT 再求解 real 556.2 s で、
    証明形式も ASCII DRAT → LRAT に変わる）。したがって「元の DRAT 証明そのものが正しい」
    ことの検証ではない。「**その sub CNF が UNSAT である**」ことの、DRAT とは別の
    独立な証明・別チェッカによる検証である。
  - 枝0/枝1 は drat-trim での直接検証に成功していない（枝0 は OOM、枝1 は未実施）。
    16 GiB 以上の外部マシンが使えるなら、無改変 drat-trim で元 DRAT を直接検証する
    ルートA（reference checker、より小さい信頼前提）が望ましい
    （`research/log/2026-12-01-113-lowmem-verify-design-omp.md` §2.1・§4）。
- チェッカの信頼前提: **`lrat-check` も `drat-trim` も形式検証されたコードではない**
  （`lrat-check` は `-std=c99 -O2 -DLONGTYPE` のローカルビルド。バイナリ sha256 で固定）。
  チェッカ実装のバグで不正証明を通すリスクは drat-trim と同種。機械検証されたチェッカが
  必要なら `cake_lpr`（CakeML、SAT Competition チェッカ）だが、枝0 の LRAT 規模では
  6 GiB では非現実的で外部メモリが要る。
- **LRAT 生成側（CaDiCaL）への依存が残る**。CaDiCaL がヒントを欠落・誤りにすると
  `lrat-check` は失敗する（偽陽性は起きにくいが、偽陰性はありうる）。LRAT 生成と
  チェックは独立実装（前者 Biere 系、後者 Heule）だが、両者とも形式検証されていない。
- **LRAT と DRAT の表現力は等価**（どちらも RUP/RAT を証明できる）だが、
  LRAT はヒント付きなのでチェッカは前方 1 パスで検証する。`lrat-check` のメモリは
  「現在生きている節のリテラル」で抑えられる（枝2 実測 maxrss 45 MB）。
  ただし `lrat-check` も WARNING（`hint already satisfied in lemma with index …`）を出すように、
  ヒント列の検査は drat-trim の backward checking とは実装が異なる。
- **W50 の分割完全性証明（数学）と本検証（有限計算の監査）は別種**。本項目は後者であり、
  前者の証明を置き換えない（W50 §1 の実装一致は W40 で機械確認済み）。
- 証明バイナリ（`b<k>.lrat`、`b<k>.drat`）は push 対象外。repo 内には audit.json の
  sha256 のみ置き、バイト列は hash から再生成する（K0869 / K0870 と同じ扱い）。
- A(2647) の正確な値は未確定（1296 ≤ A ≤ 1321 以降も下界は動かない）。
```

---

## 2. K0706 の更新差分案

対象: `research/knowledge/items/K0706-p2647-no-parabola-equality-witness.md`

### 2.1 frontmatter relations（追記）

`relations:` に以下を追加（骨子）:

```yaml
- type: verifies
  target: K<仮番号>
  note: 上界 A(2647) <= 1322 から 1321 への強化を、形状クラス (1,1,3) の LRAT 監査で受け取る
```

（`<仮番号>` は §1 の新規 K 項目。方向は `verifies` を「独立検査・形式検証 → 検査する知識」とする SCHEMA に従う。）

### 2.2 本文「限界」節の段落 — before / after

**before**（現行）:

> - `A(2647)` の正確な値は未確定。
>   [K0711](K0711-p2647-safe-lower-bound-1292.md) の独立検査済み1296点証人と合わせ、現在の最良の範囲は **1296 ≤ A(2647) ≤ 1322**。**DRAT 監査済みの上界は 1322**（サイズ1322 の形状クラス (0,0,1),(1,0,2),(0,1,2) は W20 で DRAT 監査済み、[K0869](K0869-p2647-size1322-three-class-drat-audit.md)）。ただし **クラス (1,1,3) は未解決**（UNSAT なら A ≤ 1321、SAT なら A = 1322）であり、上界 1322 のうち (1,1,3) を除く全クラスが監査済みである。全1323 d の receipts（1323/1323 VERIFIED）による上界 1324 も引き続き独立監査済みである。

**after**（検証完了時）:

> - `A(2647)` の正確な値は未確定。
>   [K0711](K0711-p2647-safe-lower-bound-1292.md) の独立検査済み1296点証人と合わせ、現在の最良の範囲は **1296 ≤ A(2647) ≤ 1321**。**上界 1321 は全4形状クラスの監査済み**（サイズ1322 の (0,0,1),(1,0,2),(0,1,2) は W20 で DRAT 監査済み [K0869](K0869-p2647-size1322-three-class-drat-audit.md)、最後の (1,1,3) は3枝の LRAT 再求解+`lrat-check` で VERIFIED [K<仮番号>]）。**(1,1,3) は UNSAT と確定し、SAT 分岐（A = 1322）は排除された**。全1323 d の receipts（1323/1323 VERIFIED）による上界 1324 も引き続き独立監査済みである。

修正点: `1322` → `1321`（1 箇所）、「ただし (1,1,3) は未解決…」の文を全4クラス監査済みの文へ置換。

### 2.3 title / status

- `title`（「p=2647では剰余放物線の等号A(p)=(p+3)/2を達成できない（全d監査済み）」）は**変更不要**（引き続き真）。
- `status: computed` は変更不要。
- 「命題・範囲」節の `A(2647) < 1325（すなわち A(2647) <= 1324）` は**変更不要**（これは全 d 監査による上界 1324 の主張であり、1321 とは別）。

---

## 3. K0869 への追記案

対象: `research/knowledge/items/K0869-p2647-size1322-three-class-drat-audit.md`
（現状 scope は「クラス (0,0,1),(1,0,2),(0,1,2)。クラス (1,1,3) と A(2647) の正確値を含まない」）

### 3.1 追記（本文末尾に追加する節）

> ## 追記（検証完了時）: (1,1,3) の別ルート検証により4形状クラス全監査が閉じた
>
> 本体が対象外としたクラス (1,1,3) は、**別ルート**で検証された。DRAT 証明が巨大で 6 GiB の
> drat-trim が parse 時に OOM するため（枝0 exit 137）、CaDiCaL 3.0.1 `--lrat --no-binary`
> で3枝を再求解し、`lrat-check` で各枝を VERIFIED とした（[K<仮番号>]）。
> これによりサイズ1322 の4形状クラス (0,0,1),(1,0,2),(0,1,2),(1,1,3) がすべて監査済みとなり、
> **A(2647) ≤ 1321** が確立した。ただし本追記の検証方式（LRAT + `lrat-check`）は本体の
> DRAT + drat-trim とは異なるチェッカ・証明形式であり、両者を混同しない。
> 各枝は `rat_check.log`（NOT RAT）のため独立領収書であり、合成していない。
>
> - 本体の status `verified` は (0,0,1),(1,0,2),(0,1,2) の範囲に対し不変。
> - (1,1,3) の領収書は [K<仮番号>] を正本とする（本項目の artifact に重複記載しない）。

### 3.2 frontmatter relations（追記）

```yaml
- type: verifies
  target: K<仮番号>
  note: 本体が対象外とした (1,1,3) は別ルート (LRAT) で監査され、4クラス全監査が閉じた
```

- `title`・`scope`・`status: verified` は本体範囲について不変（追記は範囲外クラスの言及に留める）。
- `evidence` に「(1,1,3) は [K<仮番号>] を参照」の一文を足す程度に留める。

---

## 4. 検証失敗時の文案（条件失敗時に使用）

前提: 枝0 または枝1 の LRAT 検証が `c VERIFIED` を返さない（check 失敗・タイムアウト・再求解が UNSAT に届かない等）。このとき **A(2647) ≤ 1321 を主張しない**。

### 4.1 新規 K 項目（失敗版）

ファイル名案: `research/knowledge/items/K<仮番号>-p2647-113-lrat-verification-incomplete.md`

```markdown
---
id: K<仮番号>
title: p=2647 形状クラス(1,1,3) の枝0/枝1 は LRAT 再求解検証が完了せず、A(2647) ≤ 1321 は未確立
kind: verification
status: needs-review
topics: [maximum-safe, geometry, verification, certificates]
aliases: []
relations:
- type: depends_on
  target: K0869
  note: クラス CNF 単位の独立監査の流儀（ただし本項は未完）
- type: depends_on
  target: K0706
  note: 上界は 1322 のまま（(1,1,3) 未確定）
artifacts:
- path: research/experiments/parabola-ternary-selection-20261109/output/w55-lrat-113/b0/audit.json
  role: data
  note: 枝0 の再求解/チェック結果（VERIFIED に達しなかった事実と出力）。（失敗確定時に配置）
- path: research/experiments/parabola-ternary-selection-20261109/output/w55-lrat-113/b1/audit.json
  role: data
  note: 枝1 の再求解/チェック結果。（同上）
scope: p=2647、size=1322、形状クラス (1,1,3) の枝0/枝1 の UNSAT 判定を LRAT 経路で検証しようとした試行。完了していない。
evidence: 枝0/枝1 は Solver exit 20（SOLVER_UNSAT）だが、LRAT 検証が VERIFIED に達しなかった。枝2 は DRAT/LRAT とも VERIFIED。
---

## 内容

枝0・枝1 の UNSAT 判定（Solver exit 20、conflicts 27.9M / 27.0M）は得られているが、
6 GiB 環境で drat-trim が OOM し、代替の LRAT 経路も検証を閉じられなかった。
`lrat-check` が `c VERIFIED` を返さなかった（あるいは再求解が `s UNSATISFIABLE` に
届かなかった）ため、クラス (1,1,3) は**未解決**のままである。

## 限界

- **A(2647) ≤ 1321 は主張しない**。DRAT 監査済み上界は 1322（(0,0,1),(1,0,2),(0,1,2)）のまま。
- ソルバが UNSAT を出したことと独立検証済みであることは別。本研究の規律では後者を要求する。
- 未完の理由（メモリ・時間・バグ）を audit.json に記録し、外部マシンの無改変 drat-trim（ルートA）か
  形式検証チェッカ（cake_lpr）での再試行を引継ぎとする。
```

### 4.2 K0706 の更新（失敗版）

本文「限界」節は**現行のまま**（上界 1322、(1,1,3) 未解決）を維持する。変更しない。
代わりに日付付きの一文だけ追記する:

> - 追記（検証完了時点）: 形状クラス (1,1,3) の枝0/枝1 の LRAT 経路検証は完了せず
>   （[K<仮番号>]）、上界は **1322 のまま**である。SAT 分岐（A = 1322）と UNSAT 分岐
>   （A ≤ 1321）のいずれも未確定。

### 4.3 K0869 の更新（失敗版）

**変更しない**。scope どおり3クラス監査済みのままで、追記も不要（(1,1,3) は依然対象外）。

---

## 5. 実測値一覧（検証完了時に記入）

§1 の K 項目 `artifacts`・`evidence`・本文の数値欄は以下を埋めてから確定する。**現時点で確定している値は実測として記入済み。空欄は「（検証完了時に記入）」で、捏造しない。**

| 欄 | 枝0 | 枝1 | 枝2 |
|---|---|---|---|
| sub.cnf sha256 | `ad01c5419d8864c7c06bd2d6f37c4abae3727699da3333fec707bb70dd0c7309` | `9b8ea37fe074c13c4866f3b3e5b34fdf4c4453f7dd1edf9bd197fbf01df00977` | `a260d381e6d2743e82ba99e187e0430111fa8038bea292d54685b16cfb71a05c` |
| solve 判定 | UNSAT (exit 20) | UNSAT (exit 20) | UNSAT (exit 20) |
| solve conflicts | 27,913,289 | 27,025,722 | 2,035,920 |
| solve wall (s) | 9,548.088 | 8,507.873 | 458.627 |
| LRAT 再求解 wall (s) | （検証完了時に記入） | （検証完了時に記入） | 556.17（実測, `b2.solve.log`）|
| LRAT 再求解 conflicts | （検証完了時に記入） | （検証完了時に記入） | 2,035,920（実測）|
| LRAT 再求解 maxrss | （検証完了時に記入） | （検証完了時に記入） | 44.35 MB（実測）|
| b<k>.lrat sha256 | （検証完了時に記入） | （検証完了時に記入） | `b732e5afb968a07909e91c26da4b693f7569f530c5026b6cc2afd54003fa887a` |
| b<k>.lrat バイト数 | 生成中（03:57 で 15,470,350,336 B）| （検証完了時に記入） | 6,906,901,756 |
| lrat-check verdict | （検証完了時に記入） | （検証完了時に記入） | VERIFIED |
| lrat-check exit | （検証完了時に記入） | （検証完了時に記入） | 0 |
| lrat-check wall (s) | （検証完了時に記入） | （検証完了時に記入） | 100.75（実測）|
| lrat-check maxrss | （検証完了時に記入） | （検証完了時に記入） | 45,108 KB（実測）|
| DRAT 直接検証 | REJECTED (exit 137, OOM, 334.118s) | 未実施 | VERIFIED (exit 0, 389.703s) |

バイナリ sha256（実測、`full` clone 内 `~/workspace/kyouen-omp/`）:
- cadical `26a5daca4f95b2fc4970e735e91fd18031d74e1dcef0f9435ce01c3f8d2fde41`
- lrat-check `e9e71c96b68dc9ed22db35d7581e613e6b161ffbc82c20cba5699f8320a065b8`
- drat-trim `92f0aa9575ed519d66a99b8b1b3dde6ece4618ae4c202a3a4b200265dda0aa7a`

確定手順: 各枝の `b<k>.solve.log`（`s UNSATISFIABLE`）と `b<k>.check.log`（`c VERIFIED`）と
`b<k>.sha256` を読み、本表と §1 の K 項目本文を埋める。3枝中の枝0・枝1・枝2 が
すべて `c VERIFIED` かつ exit 0 のときのみ「条件成立」。1つでも欠ければ §4 を使う。

（完。統合時: 仮番号の再採番、`uv run --locked python tools/knowledge/build.py`、生成物 diff 0 を確認。）
