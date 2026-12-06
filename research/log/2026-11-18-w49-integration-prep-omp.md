# 2026-11-18 W49: 統合準備バッチ — K0870 限界最終文面・W32 SHA 修正案・d1258/1266/820 init.json 最終確認 (omp)

- 作業dir: `~/workspace/kyouen-omp/full`。本log以外のファイルは編集していない。
- 数値・SHA はすべて実測（sha256sum / stat / ls / git 実行）。推測には [INFERENCE] を付す。

## 1. K0870 限界の最終文面（旧文面 → 新文面）
### 1.0. 実物確認と本差分案の前提

- full クローンの `research/knowledge/items/K0870-p2647-113-budget-ladder-3m-20m.md`
  （HEAD 3b959959、commit "knowledge: mirror K0869/K0870 integration from kb clone (local
  mirror of 0361ee0e)"）を実読した。**現在の full の実物は W34 案の「置換前」文面のまま**:
  限界冒頭 78–81 行目に「8 件の SOLVER_UNSAT はソルバの主張のみで、単体の DRAT 証明は
  保存されていない」、末尾 89–94 行目に「追記（2026-11-16、統合時）: … 8 件中 5 件 …
  残り d=1258, 1266, 820 は未監査のままである」がある。
- W42 §3 は「kb クローン側では K0870 は既に更新済み（26 行目に W34 log、37-42 行目に
  d820 native artifact 3 件、evidence 行に 8/8 VERIFIED 追記）」とする。
  origin/main との比較は `git fetch` が 60 秒タイムアウトで完了せず、本 W49 では
  検証できなかった。**統合時は K0870 が origin/main で更新済みかどうかを必ず確認して
  から下記を適用すること。** 以下は full 実物に対する正確な差分案である（統合担当は
  W42 §3 の kb 版が main に来ている場合、本文の追記は既に適用済みのはずで、残るのは
  W49 修正点のみを精査すればよい）。
- W34 案（`research/log/2026-11-17-w34-knowledge-update-draft-omp.md` §3）の文面を、
  full 実物と照合し、下記の 2 点を W49 として修正した:
  1. §3a 置換後文面は「追記（2026-11-17）へ委譲する形」で正しいが、artifact 追加
     （§3c）で W34 が挙げた `ladder-drat-native-d820-budget20000000/audit-drat-trim.json`
     が artifact 化されている場合、文面は後述 §1.3 のとおり native 正本を正として
     記述する（d=820 の領収書は native 版が正本 = W42 §2(5) 判定・W49 §3 実測と整合）。
  2. W34 §3b の検証秒 0.24 / 144.59 / … は `audit-drat-trim.json` の `seconds` と
     突合済み（W34 §1 の表）なのでそのまま利用する。

### 1.1. 差分案 (a): 限界冒頭の第 1 箇条（現行 78–81 行目）

置換前（full 実物 78–81 行目、実文字）:

```markdown
- **8 件の SOLVER_UNSAT はソルバの主張のみで、単体の DRAT 証明は保存されていない。**
  出力ディレクトリに proof は無く、`scope` も unaudited と明記する。
  領収書付きの UNSAT ではない（K0737 の問いと同種の未監査）。監査には該当 d を
  DRAT 付きで再実行する必要がある。
```

置換後（W34 §3a 案をそのまま採用。full 実物の文面とbatim一致を確認済み）:

```markdown
- **本ラダー自体の出力には proof が無い**（`ladder-d<D>-target1322-budget<B>/` は
  `init.json` / `input.cnf.gz` / `result.json` のみで、`scope` も unaudited と明記する）。
  ただし決着 8 件の SOLVER_UNSAT はすべて、同一入力・同一予算の再実行と drat-trim による
  独立検証で領収書化済みである（下記「追記（2026-11-17）」）。ラダーの生出力と領収書は
  別ディレクトリであり、前者は今も未監査のまま保持する。
```

### 1.2. 差分案 (b): 末尾の追記ブロック（現行 89–94 行目）を丸ごと差し替え

置換前（full 実物 89–94 行目）:

```markdown
- 追記（2026-11-16、統合時）: 上記の「DRAT 証明は保存されていない」は本ラダー自体の
  出力についての記述であり、その後の再実行（W28）で 8 件中 5 件
  （d=1292, 977, 1040, 914, 622）は DRAT 証明付きで再解され、drat-trim で
  VERIFIED となった（領収書は `output/ladder-drat-d<D>-budget<B>/`、
  記録は `research/log/2026-11-16-a2647-ladder-drat-receipts-omp.md`）。
  残り d=1258, 1266, 820 は未監査のままである。
```

置換後（W34 §3b 案を採用。数値は W34 §1 の `audit-drat-trim.json` 実読表と一致）:

```markdown
- 追記（2026-11-17、W34 統合）: 決着 **8 件すべて**が DRAT 証明付きで再解され、
  drat-trim で **VERIFIED（8/8）**となった。領収書は
  `output/ladder-drat-d<D>-budget<B>/` の `solver.json` / `audit-drat-trim.json` /
  `drat-trim.log`（証明本体はバイナリのため未追跡）。d ごとの drat-trim 秒数:

  | d | 段 | 検証秒 | 証明形式 |
  |---|---|---|---|
  | 1292 | 3M | 0.24 | ASCII |
  | 977 | 3M | 144.59 | ASCII |
  | 1040 | 3M | 223.53 | ASCII |
  | 914 | 3M | 212.29 | ASCII |
  | 622 | 3M | 576.33 | ASCII |
  | 1258 | 10M | 1,564.20 | ASCII |
  | 1266 | 10M | 1,501.09 | ASCII |
  | 820 | 20M | 8,204.67 | binary（ネイティブ） |

  各再実行の `input.cnf.gz` はラダーの `init.json` の `encoded_cnf_sha256` と一致する
  （8/8 で実測照合）。したがって本ラダーの 8 件の SOLVER_UNSAT は、記録済みの
  入力同一性のもとで独立監査済みである。記録: W28
  `research/log/2026-11-16-a2647-ladder-drat-receipts-omp.md`（最初の 4 件と d=622）,
  W33 `research/log/2026-11-16-a2647-ladder-drat-native-omp.md`（ネイティブ経路の設計）,
  W34 `research/log/2026-11-17-w34-knowledge-update-draft-omp.md`（8/8 の集計）。
- 追記（2026-11-17）の限界 — **d=820 だけは pysat 方式ではない**。ネイティブ CaDiCaL 3.0.1
  （libcadical `c6073042`、証明をディスクへストリーム）で解き、binary DRAT
  （2,367,583,553 B、`proof_sha256` `0e92b79f…34d30`、added 19,610,968 / deleted 19,564,515）を
  drat-trim の binary モードで検証した。ASCII 版 7 件とは証明形式が異なり、conflicts も
  ラダー側の 13,294,778 ではなく 19,442,067（solve 4,820.64 秒）である。両者が共有するのは
  入力 CNF のバイト同一性と UNSAT 判定だけであり、conflicts の一致を領収書の根拠にしない。
  **領収書の正本は `output/ladder-drat-native-d820-budget20000000/` 側である**
  （非圧縮 binary proof も保持）。
  なお統合先 `output/ladder-drat-d820-budget20000000/` の `init.json` は pysat ドライバが
  後から書いたもので `solver: Cadical195` と表示するが、同居する `solver.json` /
  `audit-drat-trim.json` はネイティブ由来（binary-drat）である。このディレクトリを
  pysat 方式の領収書として引用しない。
- 追記（2026-11-17）で**動かないもの**: UNKNOWN 37 件は依然 UNSAT でも SAT でもなく、
  クラス (1,1,3) の判定は未了、A(2647) の範囲 1296 ≤ A ≤ 1322 は不変である。
  8 件の領収書は「決着した d の UNSAT が入力同一性つきで監査された」ことだけを意味し、
  非標本 14 d や 20M 超の予算への外挿を含意しない。
```

W34 §3b 原案からの W49 修正点（1 箇所のみ）: 「両者が共有するのは…」の段落で
領収書の所在をさらに 1 文「**領収書の正本は `ladder-drat-native-d820-budget20000000/`
側である**」と明示した。これは W42 §2(5) の「push 対象は native 側のみ」判定および
W49 §3 の cmp 実測（pysat 宛先 audit/solver/log は native 側とバイト一致の複製）と
整合させるためである。

### 1.3. 差分案 (c): artifacts 追加（W34 §3c、現行 34–37 行目の直後に挿入）

W34 §3c の 3 件をそのまま採用する。W34 案の note には d=820 は「8/8 完了を閉じた」audit
（native 版パス）と init.json の来歴が書かれており、「native 版が正本」を反映するのに
十分である。追加修正は不要。

```markdown
- path: research/experiments/parabola-ternary-selection-20261109/output/ladder-drat-d820-budget20000000/audit-drat-trim.json
  role: data
  note: 8/8 完了を閉じた d=820 の drat-trim VERIFIED（8,204.7 秒、binary-drat 2,367,583,553 B）
- path: research/experiments/parabola-ternary-selection-20261109/output/ladder-drat-native-d820-budget20000000/init.json
  role: data
  note: d=820 のネイティブ領収書の来歴（CNF 一致判定と参照 pysat 領収書、solver 同定）
- path: research/log/2026-11-17-w34-knowledge-update-draft-omp.md
  role: log
  note: 8 件の監査表・W28 との照合・限界の整理
```

注意: 1 件目の artifact パスは（native 側ではなく）**統合先
`ladder-drat-d820-budget20000000/` 側**を指す。W34 のこの選択は「K0870 が従から
d<D> パターンで参照している receipts の到着地点」を info とする整合性確保であり、
W49 §3 の実測で両ディレクトリの byte が一致しているため文面の正確性に問題はない。
ただし「track するファイルは 1 件目パス側は経由しない」（push は init.json のみ、
W49 §3.5）なので、**統合時、ファイルが実際に git で届くのは native 版のみ**である点は
merged log で見えて Barrage されないように note の付け方には注意してもよい
（W49 としては note 追記不要と判断。W42 §3 で K0870 に「複製3件は追跡も引用もしない」旨の
注記が既に反映されている前提）。

### 1.4. その他（W34 §3c 通り）

- 3 件目 artifact（既存の `ladder-drat-d622-…/audit-drat-trim.json` の note）は変更不要。
- `evidence:` 行（38 行目）は W34 §3c の「任意だが可」案（末尾に「加えて決着 8 件は DRAT
  領収書 8/8 VERIFIED（W34 ログ）」を追記）を採用。W42 は kb クローン側で既にこれを
  commit したとしている（local mirror 3b959959 はそれを含まないため、統合時に適用する）。
- title / kind / status（computed）/ scope は変更しない。

## 2. W32 ログ walksat.cpp SHA 修正案

### 2.1. 実測（sha256sum, 2026-11-18）

対象: `research/experiments/parabola-ternary-selection-20261109/walksat.cpp`
（full クローン）。

- SHA-256 実測値:
  `52eacd159bb172dfa263bbd3618ffb7559b7e2040c9d879106f1c4a4e03a058e`
  （サイズ 11,825 B、mtime 2026-11-17 15:23:03 UTC）
- W32 ログ 38 行目の記載:
  `1a3036f0389b22103d22df15847e6968f1e444770a6a70c235eb075ae993e315` — **実測と不一致**。
- W42 の「52eacd159bb1… に更新すべき」: **実測値 `52eacd159bb1…e03a058e` と一致**。
  前提条件どおり。walksat_pilot.py の実測値も
  `fb584eec83623eabf52ad8342104989598d2acd939eea4a39bba49fcd13ccc25`（24,380 B、
  W42 実測と同一）で、W32 ログ 40 行目の
  `31209695ae18d6b83e37a2601cee5bf1f0e204aa4ae970c22f1de51741775190` が不一致。

W42 §2(6)のとおり、旧バイト（1a30… / 3120…）の版は git 履歴に存在せず再取得不能
（full 環境で walksat.cpp は未追跡、2026-11-17 に上書き）。実測値を正とする。

### 2.2. W32 ログの置換案（旧行 → 新行）

対象: `research/log/2026-11-16-a2647-sat-side-pilot-omp.md` 37–40 行目。
実験ログは当時の一次資料であるため、**原文を書き換えず「訂正」の形で履歴が追える**
書き方を取る。

置換前（W32 ログ 37–40 行目、実文字):

```markdown
- `research/experiments/parabola-ternary-selection-20261109/walksat.cpp`
  SHA-256 `1a3036f0389b22103d22df15847e6968f1e444770a6a70c235eb075ae993e315`
- `research/experiments/parabola-ternary-selection-20261109/walksat_pilot.py`
  SHA-256 `31209695ae18d6b83e37a2601cee5bf1f0e204aa4ae970c22f1de51741775190`
```

置換後（訂正注記つき。**SHA 行は打ち消し線 (~~) で残し、現行値を追記する**）:

```markdown
- `research/experiments/parabola-ternary-selection-20261109/walksat.cpp`
  SHA-256 `1a3036f0389b22103d22df15847e6968f1e444770a6a70c235eb075ae993e315`
  → **訂正（2026-11-18）**: 上記は pilot 実行時点の SHA だが、その後の 2026-11-17 の
  編集で現行ファイルの SHA は
  `52eacd159bb172dfa263bbd3618ffb7559b7e2040c9d879106f1c4a4e03a058e`
  （11,825 B）となっている（W42 実測・W49 再実測）。旧版のバイトは未追跡のため
  再取得不能。Pilot 実行・`eval-check.json` / `pilot-results.json` の内容は旧版による
  ものである点は変わらない。
- `research/experiments/parabola-ternary-selection-20261109/walksat_pilot.py`
  SHA-256 `31209695ae18d6b83e37a2601cee5bf1f0e204aa4ae970c22f1de51741775190`
  → **訂正（2026-11-18）**: 同様に現行 SHA は
  `fb584eec83623eabf52ad8342104989598d2acd939eea4a39bba49fcd13ccc25`
  （24,380 B、2026-11-17 15:44 UTC）。
```

備考: 一度 push された後でなければ打ち消し線維持と新しい値併記の意味は薄いが、
W32 ログが一度も push されていなければ統合時点で単純に新しい SHA に差し替える方が
素直である。W42 §2(6) は「W32 log の SHA 行（および W37 §1.4）を現行値に更新するまで
walksat 2 件は push しない」としており、W32 ログを push 前に修正する場合は
「SHA-256 `52eacd…`（2026-11-18 時点の実測。pilot 実行時は旧 SHA `1a3036f0…`）」の
ようにも書ける。push の順序は統合担当の判断に委ねる。W49 としては上記の
訂正注記併記案を推奨する（pilot 結果が旧版由来であることを失わせないため）。

### 2.3. この修正が push 判定に与える影響

- W42 の保留条件「W32 log の SHA を現行値に更新してからでないと walksat 2 件を
  push しない」は、§2.2 の修正案の適用で解消する。適用後、バッチ 2 に
  `walksat.cpp`（52eacd15…）と `walksat_pilot.py`（fb584eec…）を加えてよい。
- `pilot-results.json` / `eval-check.json`（バッチ 4）は SHA 不整合の影響を受けない
  （W42 §2(6)）のでそのまま。
  ただし、JSON 自体が旧版 walksat.cpp の実行結果であることに変わりはないため、
  曖昧さ回避として pilot-results.json 側には手を付けない（一次資料）。

## 3. d1258 / d1266 / d820 init.json の最終確認と push 済み事実

### 3.1. 前提の訂正（W49 §1.0 の未検証点を解消）

W49 §1.0 は「origin/main との比較は `git fetch` が 60 秒タイムアウトで完了せず、本 W49 では
検証できなかった」としていた。本節で **GitHub REST API 経由で検証を完了した**（`git fetch` は
本環境で 120 秒タイムアウト、HTTP 経由のみ到達可能）。

実測結果:

- `origin/main` = `851dc491151c440b1b3c0add6c911aa0e9bcd13b`（2026-11-18T15:22:18Z,
  "research: pin reproducible z6 y36 audit output"）。
- `origin/main` の `research/knowledge/items/K0870-...md` を取得して full の HEAD 版と diff →
  **完全一致（差分なし）**。すなわち **origin/main の K0870 は依然として「置換前」文面**であり、
  W42 §3 が言う「kb クローン側で更新済み」の内容は **push されていない**。
  (kb ローカル `11d40b7c` のみが 8/8 版を持つ。)

### 3.2. W42 paths 最終一覧との照合（バッチ 8 = 7 ファイル）

`research/log/w42-push-paths-final.txt` のバッチ 8 は次 7 件。ローカル blob（`git hash-object`）と
remote `main` の blob SHA（Contents API）を全件突合した:

| # | パス（`output/` 以下） | ローカル blob | remote blob | 一致 |
|---|---|---|---|---|
| 1 | `ladder-drat-d1258-budget10000000/audit-drat-trim.json` | `185a0c8b4955…` | `185a0c8b4955…` | ✓ |
| 2 | `ladder-drat-d1258-budget10000000/solver.json` | `980bdf70c2a0…` | `980bdf70c2a0…` | ✓ |
| 3 | `ladder-drat-d1258-budget10000000/init.json` | `10ed2b58cb09…` | `10ed2b58cb09…` | ✓ |
| 4 | `ladder-drat-d1266-budget10000000/audit-drat-trim.json` | `c69c28e09cee…` | `c69c28e09cee…` | ✓ |
| 5 | `ladder-drat-d1266-budget10000000/solver.json` | `576eb4dbaa08…` | `576eb4dbaa08…` | ✓ |
| 6 | `ladder-drat-d1266-budget10000000/init.json` | `77b1b4ce0857…` | `77b1b4ce0857…` | ✓ |
| 7 | `ladder-drat-d820-budget20000000/init.json` | `17a05a475785…` | `17a05a475785…` | ✓ |

**7/7 が remote main に存在し、バイト同一。** 追加・欠落はない（W42 の方針どおり、
native 側 `init.json` はバッチ 7、pysat 宛先側は `init.json` 1 件のみが追跡対象）。

### 3.3. init.json の内容最終確認（実測）

| パス | サイズ | SHA-256 | `solver` | `conflict_budget` | `encoded_cnf_sha256` |
|---|---|---|---|---|---|
| `ladder-drat-d1258-budget10000000/init.json` | 750 B | `cabcc4e47fe906bd…4025a940` | `Cadical195` | 10,000,000 | `c51d5cfbc7b0…2802c3` |
| `ladder-drat-d1266-budget10000000/init.json` | 750 B | `13b895014ed6a280…a3c3fc` | `Cadical195` | 10,000,000 | `68ff0344de6c…cae97a` |
| `ladder-drat-d820-budget20000000/init.json` | 749 B | `2f15553fb5a0c102…695af1a` | `Cadical195` | 20,000,000 | `1c2dece33115…7c990e7` |

入力同一性の三段照合（いずれも真）:

1. 各領収書 `init.json` の `encoded_cnf_sha256` は、対応するラダー側
   `ladder-d<D>-target1322-budget<B>/init.json` の同フィールドと一致（3/3）。
2. 各 `audit-drat-trim.json` の `input_sha256` は上記と一致（d1258 / d1266 で確認）。
3. `input.cnf.gz` を実際に展開した SHA-256 が一致（d1258 `c51d5cfbc7b0…`、
   d1266 `68ff0344de6c…`、d820 両ディレクトリとも `1c2dece33115…`）。

d=820 の 3 点目が特に重要: **pysat 宛先 `ladder-drat-d820-budget20000000/input.cnf.gz` と
native 側の同名ファイルは展開後 SHA が一致**する。したがって pysat 宛先 `init.json`
（749 B、`solver: Cadical195`、mtime 2026-11-17 13:07:37 UTC）は「pysat ドライバが
同じ CNF で後から書いた来歴ファイル」であり、領収書本体ではない。W49 §1.2 の断定
（このディレクトリを pysat 方式の領収書として引用しない）は実測で裏づけられた。

### 3.4. push 済み事実の記録

- これらの領収書は **2026-11-18 夜に push 済み**。到達点は次の 3 commit（いずれも
  `origin/main` の祖先）:
  - `91a6f2f0`（14:25:29Z）: d1292 native 領収書 7 件（バッチ 6）
  - `656dff2f`（14:25:40Z）: d820 native 領収書 7 件＝正本側（バッチ 7）
  - `162b812a`（14:27:20Z）: d1258/d1266 の 6 件 + d820 pysat 宛先 `init.json` 1 件
    （本節 3.2 のバッチ 8）
- `162b812a` の親は `656dff2f`。`162b812a` は **その後 11 commit（z6 y36 系）進んだ
  `851dc491` の祖先**であり、`compare/162b812a...851dc491` は `ahead_by: 11, behind_by: 0`。
- したがって「remote main 162b812a」という表現は **当時の到達点**としては正しいが、
  現在の `origin/main` 先端ではない。統合記録では
  「領収書は `162b812a`（および親 `656dff2f` / `91a6f2f0`）で main に入り、
  現在の先端は `851dc491`」と書くのが正確である。
- ローカル full クローンの HEAD は依然 `3b959959` で、これらの領収書 7 件は
  **未追跡（`git ls-files` に現れない）**。ローカル作業コピーと remote は内容一致だが
  ローカル git 履歴には未反映。

## 4. まとめと残作業

### 4.1. 3 項目の完了状況

**(1) K0870 限界の最終置換テキスト — 文面は確定、push のみ未了。**

- 最終文面の正本は **kb クローン `11d40b7c` の K0870**（`~/workspace/kyouen-omp/kb/`）。
  実読して確認した内容:
  - 限界冒頭が「**本ラダー自体の出力には proof が無い**（… `scope` も unaudited）」＋
    「ただし決着 8 件の SOLVER_UNSAT はすべて…領収書化済みである（下記「追記（2026-11-17）」）」
    に置換済み（§1.1 案どおり）。
  - 末尾に「追記（2026-11-17、W34 統合）: 決着 **8 件すべて** … **VERIFIED（8/8）**」＋
    8 行の drat-trim 秒数表（§1.2 案の数値と一致。実測 `seconds` は 0.242352 / 144.588479 /
    223.534723 / 212.290142 / 576.327351 / 1564.196035 / 1501.090970 / 8204.671140）。
  - **d=820 の native 領収書が正本であることを明記済み**:
    「正本はネイティブ実行の `output/ladder-drat-native-d820-budget20000000/` 側にあり、
    pysat 宛先ディレクトリの複製 3 件（md5 一致）と `proof.drat.gz` は追跡も引用もしない」。
    → 本項の要求（8/8 版・native 正本の明記）は**文面上充足**。
  - artifacts は 3 件追加済みで、1 件目は **native 側**
    `ladder-drat-native-d820-budget20000000/audit-drat-trim.json` を指す。
    → **W49 §1.3 の注意書き（W34 §3c は pysat 宛先パスを指す）は kb 版で解消済み**。
    §1.3 の文面より kb 版を優先する（native 正本の方針と一致するため）。
  - `evidence:` 行に「加えて決着 8 件は DRAT 領収書 8/8 VERIFIED（W34 ログ）」を追記済み。
- **残作業**: kb の `11d40b7c` を push する（バッチ 10）。`origin/main` の K0870 は
  本節 3.1 の実測どおり**依然 old 文面**なので、この push は必須。
  push 後、full 側 `3b959959` の K0870 も同一内容へ更新する必要がある
  （現状 full と origin/main は一致、kb だけが先行）。

**(2) W32 log 38 行目の walksat.cpp SHA 修正 — 実測完了、修正は未適用。**

- 実測（`sha256sum`、2026-11-18）:
  - `walksat.cpp` = `52eacd159bb172dfa263bbd3618ffb7559b7e2040c9d879106f1c4a4e03a058e`
    （11,825 B、mtime 2026-11-17 15:23:03 UTC）。W42 の主張 `52eacd159bb1…` と**一致**。
  - `walksat_pilot.py` = `fb584eec83623eabf52ad8342104989598d2acd939eea4a39bba49fcd13ccc25`
    （24,380 B、mtime 2026-11-17 15:44:18 UTC）。W42 実測と一致。
  - W32 log 37–40 行目の記載（`1a3036f0…` / `31209695…`）は**どちらも現行ファイルと不一致**。
- **W32 log は既に push 済み**であることを今回確認した: `origin/main` の
  `research/log/2026-11-16-a2647-sat-side-pilot-omp.md` は blob `ac13ce01c024bf1d…` で
  ローカルと同一、37–40 行目も旧 SHA のまま。
  → したがって §2.2 の「push 前に単純差し替え」という選択肢は**もう取れない**。
  **§2.2 の訂正注記併記案（旧 SHA を残し `→ **訂正（2026-11-18）**` で現行値を追記）を採用する。**
  §2.2 備考の「push の順序は統合担当の判断」は本実測で決着（追記方式で確定）。
- `pilot-results.json` / `eval-check.json` は一次資料として**変更しない**（W49 既存判断を維持、
  remote blob `00eb3b1b…` / `dbf1a40f…` がローカルと一致＝既に push 済み）。
- 追加で見つかった残骸: `research/log/2026-11-17-w37-integration-log-draft-omp.md` 40 行目は
  第三の値 `636bea019906` を「現在のファイル」として挙げており、これも不一致。
  同 log は draft だが、push 済みのため W32 log と同じく訂正注記が必要（§2.2 の対象外だった）。

**(3) d1258 / d1266 / d820 init.json の最終確認 — 完了（§3）。**

- W42 paths バッチ 8 の 7 ファイルは **remote main に 7/7 存在し、ローカルとバイト同一**（§3.2）。
- init.json 3 件のサイズ・SHA-256・`solver`・予算・`encoded_cnf_sha256` を実測記録（§3.3）。
- push 済み事実を記録（§3.4）。到達点は `91a6f2f0` / `656dff2f` / `162b812a`、
  現在の `origin/main` 先端は `851dc491`（162b812a から 11 commit 先行、0 遅れ）。
  「remote main 162b812a」は当時の到達点として正しく、**先端ではない**。

### 4.2. 残作業（優先順）

1. **K0870 の push**（バッチ 10）: kb `11d40b7c` → origin。これが唯一の「知識の未到達」。
   併せて full 側 K0870 を 8/8 版へ更新。
2. **W32 log の訂正注記を commit**（§2.2 の置換後文面をそのまま適用）。
   旧 SHA を残すので pilot が旧版由来である事実は失われない。
3. **W37 log 40 行目の `636bea019906` も同様に訂正**（新規判明分）。
4. **walksat 2 件の push 可否**: 2. の適用で W42 §2(6) の保留条件は解消する。
   `walksat.cpp`（`52eacd15…`）と `walksat_pilot.py`（`fb584eec…`）をバッチ 2 に追加可能。
   なお両者は現時点で remote に存在しない（`walksat.cpp` は Contents API で 404 を実測）。
5. 上記以外（バッチ 1/3/4/5/6/7/9）は remote main に到達済みであることを本 W49 で確認済み。

### 4.3. 本 W49 で確定した判断

- K0870 の最終文面は **kb `11d40b7c` を正本**とし、W34 §3c / W49 §1.3 の
  「pysat 宛先 `audit-drat-trim.json` を artifact にする」案は**採用しない**
  （native 正本・複製は追跡も引用もしない、が実測と整合）。
- d=820 は「native 領収書が正本、pysat 宛先は `init.json` 1 件のみ追跡」で確定。
  入力 CNF の展開後 SHA 一致（`1c2dece33115…`）を根拠に、pysat 宛先 `init.json` を
  「領収書」ではなく「来歴記録」として扱う。
- W32 log は既 push のため、SHA は**上書きせず訂正注記で追記**する。
- `pilot-results.json` は一次資料として不変更を維持。

（完）
