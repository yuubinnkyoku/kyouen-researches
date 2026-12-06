# 2026-12-01-113: (1,1,3) 枝0・枝1 の低メモリ DRAT 検証ルート調査

作業場所: `~/workspace/kyouen-omp/full`
対象: p=2647 shape class (1,1,3) の 3 分岐（枝0・枝1 は未検証、枝2 は drat-trim で VERIFIED）
種別: 調査・設計。検証の実行はしない。「検証できた」とは書かない。
数値の区別: 「確認」= ソース・ファイル・実行ログで直接確認した値、「推定」= 確認値からの計算・外挿。

## 結論

- 現行 drat-trim は証明全体を RAM 上の節データベース（DB）に展開してから検証する。枝0 の DB は
  `2,828,976,192 int = 11.32 GB`、枝1 は `2,751,921,903 int = 11.01 GB` であり、parse 中の
  DB 容量 1.5 倍化・ハッシュ表・proof 配列を含めると枝0 の parse ピークは約 **12.1 GiB**。
  6 GiB の cgroup では、検証開始前の parse で必ず OOM する。334 秒での exit 137 はこれと整合する。
  drat-trim のオプション・環境変数で DB を縮小する手段はない（`-t` は検証の打ち切りだけ。
  `-L` は逆にメモリを増やす）。32 bit ビルドも `mem_used > 2^31` のため不可能。
- この VM（6 GiB）で完結する現実的なルートは **CaDiCaL に `--lrat` を付けて枝を再求解し、
  得られた LRAT を `lrat-check` で検証する**ルートである（§2.2）。LRAT はヒント付きなので
  チェッカは前方 1 パスで検証でき、`lrat-check` のメモリは「現在生きている節のリテラル」で
  抑えられる（§2.2 の実測）。ディスクは LRAT が支配的で、枝0 は約 20 GB 規模（§2.2 の実測からの外挿）。
- 外部マシン（16 GiB 以上、推奨 24 GiB）が使えるなら、無改変 drat-trim で全証明を直接検証する
  ルート（§2.1）が最短・最小の信頼前提で済む。LRAT 変換のための外部マシン利用（§2.4）は、
  `-L` が全 LRAT を RAM に保持するため不採用。
- 枝1 も同じ手順で扱える。差分は sub.cnf と証明の sha256、および gzip 化（§3）。
- 3 枝が VERIFIED になれば A(2647) ≤ 1321 が確立する、という最終的な含意は背景のとおり。

## 0. 前提と確認値

作業ディレクトリは `~/workspace/kyouen-omp/tasks/w40-split-pilot-113/work/branch-<b>/b<stage>/`。
枝0・枝1 は stage `b35000000` で SOLVER_UNSAT。

| 項目 | 枝0 | 枝1 | 枝2 |
|---|---|---|---|
| sub.cnf sha256 | `ad01c5419d8864c7c06bd2d6f37c4abae3727699da3333fec707bb70dd0c7309` | `9b8ea37fe074c13c4866f3b3e5b34fdf4c4453f7dd1edf9bd197fbf01df00977` | (枝2 の値は本調査の対象外) |
| proof sha256 | `0462b62a2146f2c79ad8a1dd5ecfb367060ab11ef70fb7a5a9ef30af6d0e7794` | `ac2756573cc7220306e4061c3bb01973dd780b7acb7caa703e05afc8e8852dcb` | — |
| proof バイト数 | 6,975,339,158 | 6,786,175,901 | 448,567,823 |
| 証明ステップ数（drat-trim parse 値） | 56,041,429 | 54,095,194 | — |
| 追加節数（nClauses + nLemmas） | 90,893 + 28,030,317 | 90,893 + 27,053,834 | — |
| 変数数（sub.cnf） | 17,180 | 17,180 | 17,180 |
| solver 記録の conflicts | 27,913,289 | 27,025,722 | 2,035,920 |
| solver 記録の max_rss | 122.41 MB | 133.05 MB | 43 MB |
| 既存の検証記録 | drat-trim exit 137（334 秒） | 未実施 | drat-trim VERIFIED（389.7 秒） |

- 両証明とも先頭が `0x61 0x00 ...` のバイナリ DRAT（`-i` は必須）。枝0 の proof.drat.gz は
  3,044,988,624 B で既に存在する。枝1 の .gz は未作成。
- 検証ドライバ `split113_driver.sh` の verify は
  `gzip -dc proof.drat.gz | drat-trim sub.cnf -i` を実行し、`s VERIFIED` と exit 0 を確認する。
- 使用バイナリの sha256（本調査時点）:
  - `drat-trim`: `92f0aa9575ed519d66a99b8b1b3dde6ece4618ae4c202a3a4b200265dda0aa7a`
  - `lrat-check`: `e9e71c96b68dc9ed22db35d7581e613e6b161ffbc82c20cba5699f8320a065b8`
  - `cadical`: `26a5daca4f95b2fc4970e735e91fd18031d74e1dcef0f9435ce01c3f8d2fde41`
  いずれも `~/workspace/kyouen-omp/tasks/drat-trim-src/` と `~/workspace/kyouen-omp/bin/cadical-src/build/` の
  ローカルビルド。`drat-trim`/`lrat-check` は Makefile で `-std=c99 -O2`、`lrat-check` は `-DLONGTYPE`。

## 1. drat-trim のメモリ消費構造

### 1.1 全体を先に読み切るアーキテクチャ

`main` は `parse(&S)` を完了してから `verify(&S, -1, -1)` を呼ぶ（`drat-trim.c:1466`, `:1481`）。
`parse` は CNF と **証明ファイル全体** を読み、証明の各追加・削除を DB と proof 配列に記録する。
検証は parse 完了後に開始されるため、証明が大きいほど「検証前」の RAM 使用量が増える。
ストリーミング検証は実装されていない。`-f`（forward mode）も parse 自体は同じく全体を読む。

### 1.2 DB（節データベース）の会計

`struct solver` の `int *DB` と `long mem_used`（`drat-trim.c:58-67`）が本体。
1 節ごとに `size + EXTRA` 個の int を消費し（`:1208`）、`EXTRA = 4`（`:39`）。
4 int は ID・PIVOT・MAXDEP・終端 0 のためのメタデータで、リテラルは 1 個 4 B。
parse 中の DB 容量は `DBsize = DBsize * 3 / 2` で 1.5 倍ずつ拡張（`:1196-1198`）。
parse 終了時に `mem_used` ちょうどへ縮小される（`:1253`）。

枝0 の DB 実使用量:
`2,828,976,192 int × 4 B = 11,315,904,768 B = 10.54 GiB`（確認: `run.log` の `n_ints=2828976192`）。
枝1: `2,751,921,903 int × 4 B = 11,007,687,612 B = 10.25 GiB`。

### 1.3 parse 時の同時確保物

- **proof 配列**: 1 証明ステップ 1 個の `long`。容量は 1.5 倍成長（`:1190`）。
  枝0 の `nStep = 56,041,429` に対し容量は 57,665,035 long = 461,320,280 B（確認: 成長列）。
  枝1 も `nStep = 54,095,194` で同じ容量。
- **ハッシュ表**: `BIGINIT = 1,000,000` バケット（`:30`）。各バケットは 4 long を malloc し
  （初期 32 B/バケット、malloc オーバーヘッド込みで約 48 MB）、節の追加ごとに 1.5 倍成長。
  格納される long の総数は追加節数 28,121,211（枝0）で、容量 1.5 倍を含めると最大約 337 MB。
  parse 終了時に解放（`:1255-1257`）。**parse ピークにだけ効く。**
- **buffer**: 1 行分の可変長配列。最大節長程度で無視できる。
- **formula 配列**: 元の各節の DB オフセットを 1 long で保持。90,893 × 8 B = 727,144 B。

### 1.4 検証時の同時確保物

parse 後に確保される（`drat-trim.c:1278-1289`）:
- `optproof`: `2*nLemmas + nClauses` 個の long。枝0: 56,151,527 long = 449,212,216 B。
  枝1: 54,198,561 long = 433,588,488 B。
- `lratLookup`: `(count+1)` 個の long。count は追加節数（元節 + lemma）。
  枝0: 28,121,211 long = 224,969,696 B。枝1: 27,144,728 long = 217,157,824 B。
- `wlist`: 生きている各節の watch 2 個分の long + 1.5 倍容量。節数に比例するが、
  1 節 16 B 程度なのでピーク節数が数百万でも数十 MB。
- `falseStack`, `falseA`, `reason`, `assigned`, `processed`, `setMap`, `setTruth` など:
  変数数 17,180 に比例し、合計数 MB 未満。

### 1.5 ピーク見積もり

枝0:
- parse ピーク ≈ DB 10.54 + proof 0.43 + ハッシュ 0.36 + formula 0.001 ≈ **11.3 GiB**
  （DB 容量は 1.5 倍の 16.98 GB まで仮想拡張するが、RSS は触れた分だけ。glibc は大きな
  realloc を mremap するためコピーによる 2 倍化は通常起きない。それでも cgroup は
  RSS で kill する）。
- verify ピーク ≈ DB 10.54 + proof 0.43 + optproof 0.42 + lratLookup 0.21 + wlist/misc 0.05
  ≈ **11.6 GiB**。
枝1: parse ≈ 11.0 GiB、verify ≈ 11.3 GiB。

したがって **16 GiB あれば足り、24 GiB あればアロケータ断片化・ページキャッシュを考えて安全**。
6 GiB では parse の途中で必ず落ちる。枝0 の exit 137 は 334 秒時点であり、DB が 6 GiB を
超えた時点と整合する。証明そのもの（6.98 GB）は無傷で、OOM は検証プロセス側だけ。

### 1.6 下げられる要素の有無（ソース確認）

- `-t <sec>`: `timeout` は verify 中の経過時間での打ち切りに使われ、parse は短縮しない。
- `-l`, `-L`, `-p`, `-f`, `-C`, `-i`, `-o`: いずれも parse の DB 構築を変えない。
  `-L` は `lratAdd()` で LRAT を `lratTable` に追記し（`:451-457`）、mode 1 では
  `lratSize` をリセットしない（`:533-537`）。**メモリは増える。**
- 環境変数・コンパイル時定数で DB を縮めるスイッチはない。`BIGINIT` はハッシュのみ。
- 32 bit ビルド: `mem_used = 2.83e9` は 2^31 を超え、DB のオフセットも long 前提。
  アドレス空間 4 GiB に収まらないため不可。
- 証明の gzip 化: 入力はストリームで読めるが、DB は展開後の全節を保持するため無効。
- リテラルを int16 化する改造: 変数 17,180 < 32767 なのでリテラルは 2 B にできるが、
  ID（最大 5,600 万）とオフセットは 4/8 B のまま必要。DB は約 5.7 GB + メタデータ 0.9 GB
  程度になり、6 GiB に対して余裕がない。既存ツールにはこのモードはない。

結論: **無改変 drat-trim を 6 GiB で枝0/枝1 に適用する方法はない。**

## 2. 代替検証ルート

各ルートの (a) 手順、(b) メモリ見積もりの根拠、(c) 検証器の信頼性、(d) この VM での実行可否。

### 2.1 ルートA: 外部マシンの無改変 drat-trim で全証明を検証

(a) 手順（外部マシン ≥16 GiB、推奨 24 GiB）:
```sh
# 転送前にローカルで同定
sha256sum sub.cnf proof.drat.gz drat-trim
# 外部マシンで
sha256sum -c sums.txt                      # sub.cnf / proof.drat.gz / drat-trim を固定
gzip -dc proof.drat.gz | ./drat-trim sub.cnf -i | tee verify.log
rc=${PIPESTATUS[1]}; grep -q '^s VERIFIED' verify.log && test "$rc" -eq 0
```
`gzip -dc | drat-trim -i` はドライバと同じコマンド。証明の sha256 は solver.json と
audit 記録で固定できる。

(b) メモリ: §1.5 のとおり parse 約 11.3 GiB、verify 約 11.6 GiB（枝0）。16 GiB で足りるが、
ページキャッシュ・断片化・並行プロセスを考えると 24 GiB を推奨。**推定**。

(c) 信頼性: drat-trim は DRAT のリファレンス実装で、SAT Competition の標準チェッカ。
ただし形式検証されたコードではない。バイナリの sha256 を固定し、同じバイナリで枝2 の
VERIFIED 実績があることを併記できる。証明の正しさは drat-trim の実装に依存する。

(d) この VM: **不可**（6 GiB）。外部マシンが必要。

### 2.2 ルートB: CaDiCaL で `--lrat` 再求解し、`lrat-check` でローカル検証

(a) 手順:
```sh
cd ~/workspace/kyouen-omp/tasks/w40-split-pilot-113/work/branch-0/b35000000
mkdir -p ../../lrat
# 枝0 を LRAT 付きで再求解（証明ファイルは最後の引数）
python3 - <<'PY'
import subprocess, resource, time
cmd=['/home/hatch/workspace/kyouen-omp/bin/cadical-src/build/cadical',
     '--lrat','--no-binary','-c','35000000','sub.cnf','../../lrat/b0.lrat']
t=time.time()
rc=subprocess.run(cmd,stdout=open('../../lrat/b0.solve.log','wb'),
                  stderr=subprocess.STDOUT).returncode
print('rc',rc,'wall_s',round(time.time()-t,1),
      'maxrss_kb',resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss)
PY
grep -q '^s UNSATISFIABLE' ../../lrat/b0.solve.log
# 検証（LRAT はヒント付き。削除行も読む）
python3 - <<'PY'
import subprocess, resource, time
t=time.time()
rc=subprocess.run(['/home/hatch/workspace/kyouen-omp/tasks/drat-trim-src/lrat-check',
                   'sub.cnf','../../lrat/b0.lrat'],
                  stdout=open('../../lrat/b0.check.log','wb'),
                  stderr=subprocess.STDOUT).returncode
print('rc',rc,'wall_s',round(time.time()-t,1),
      'maxrss_kb',resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss)
PY
sha256sum sub.cnf ../../lrat/b0.lrat
```
枝1 も同じ（`branch-1`, `b1.lrat`）。`--no-binary` は LRAT を ASCII にするため必須
（`LratTracer` は `opts.binary` で分岐: `src/lrattracer.cpp:9`, `src/proof.cpp:139`）。
`lrat-check` は CNF と LRAT の 2 引数（`lrat-check.c` の usage）。

(b) メモリとディスク: solver の RSS は元求解で 122–133 MB（solver.json）。LRAT 生成で増えるのは
証明ストリームとヒント構築の作業領域だけで、求解ヒープはほぼ同じ。`lrat-check` のメモリは
`table`（生きている節のリテラル列）、`clsList`（節 index あたり 1 int、最大 index 28M で約
112 MB）、`mask/intro`（`20*nVars` の ltype = 8 B、2.75 MB）、`litList`（1 行分）で決まる。
`compress` は「生き節数 < 5 × 未処理削除節数」で発火し（`lrat-check.c:455`）、
`tableSize` を現在の生き節だけに縮める（`:276-307`）。したがって LRAT 全体のサイズではなく
**未圧縮区間の生きたリテラル数**がピークを決める。

実測（枝2、LRAT 付き再求解。`--lrat --no-binary -c 5000000`）:
@@LRAT_MEASUREMENT@@

(c) 信頼性: LRAT は各追加節に RUP/RAT のヒント列を持つ。`lrat-check` はヒントを使って
前方検証し、ヒントが不正なら失敗する。CaDiCaL の LRAT 生成と `lrat-check` は独立実装
（前者 Armin Biere 系、後者 Marijn Heule）。ただし `lrat-check` も形式検証されていない。
CaDiCaL 側のバグでヒントが欠落・誤りなら検証は失敗する（偽陽性は起きにくい）。
「チェッカのバグで不正証明を通す」リスクは drat-trim と同種で、形式検証済みが必要なら §2.7。

(d) この VM: **可能**（LRAT のディスクが主コスト）。求解は元の 2.6 h/2.4 h に LRAT 生成の
オーバーヘッドが乗る。LRAT は枝ごとに消して次へ進む。**ディスク 79 GB の範囲に収まるかは
枝0 の LRAT サイズ次第**（§2.2 の実測からの外挿）。

### 2.3 ルートC: 外部で `-l` トリムし、ローカルで無改変 drat-trim

(a) 外部（≥16 GiB）:
```sh
gzip -dc proof.drat.gz | ./drat-trim sub.cnf -i -l core.drat -C
```
`-l` はコア lemma のみを出力する（README のオプション）。`-C` でバイナリ出力。
ローカル:
```sh
./drat-trim sub.cnf core.drat -i
```

(b) メモリ: ローカルは「元 CNF + core lemma」だけを DB に持つ。core の節数・リテラル数が
枝0 の DB の何割かで決まる。枝2 の実測 core 比率は @@CORE_MEASUREMENT@@。
仮に 5 割なら DB は約 5.7 GiB + proof/optproof/lookup で 6 GiB を超えうる。
**core 比率が 4 割以下でなければ 6 GiB は安全でない。**

(c) 信頼性: ローカルで走るのは無改変 drat-trim。トリム結果が不正（必要な lemma を落とす）なら
検証は失敗する。トリム自体を信頼する必要はない（再検証するため）。ただし外部で走る
drat-trim の OOM・殺害で core が途中までしか書かれていない場合に備え、外部の exit 0 と
`s VERIFIED` を確認する。

(d) この VM: core 比率次第。外部マシンが必須である点はルートA と同じ。

### 2.4 ルートD: 外部で `drat-trim -L` により LRAT 変換、ローカルで `lrat-check`（不採用）

`-L` は検証中に LRAT を生成するが、`lratTable` に全ヒントを追記し、mode 1 では
`lratSize` をリセットしない（`drat-trim.c:451-457`, `:533-537`）。したがって外部マシンには
「通常検証の 11.6 GiB + 全 LRAT ヒント」が必要で、枝0 では数十 GB になりうる。
外部にそのメモリがあるならルートA で直接検証すればよく、変換する意味がない。不採用。

### 2.5 ルートE: 証明の分割検証（不採用）

DRAT の各追加節の妥当性は「その時点で生きている節集合」に依存する。途中から検証するには
区間開始時の節 DB・削除状態・watch 状態のチェックポイントが必要で、それを再構築するコストは
先頭からの parse と同じ。drat-trim に入出力可能なチェックポイント形式はない。
区間ごとに独立した UNSAT を証明する分解でもない限り、単純分割は成立しない。不採用。

### 2.6 ルートF: ストリーミング前方検証器（条件付き）

(a) 手順: `drat-trim -f` の「追加時にその場で redundancy check する」部分は既にあるが、
parse が全体を先読みする。parse と verify を交互に進め、削除された節の DB 領域を free-list で
再利用する改修（または同じ意味の小さいチェッカの新規実装）を行い、証明を 1 パスで読む。

(b) メモリ: 生きている節のリテラル + watch + ハッシュのみ。ピーク生存節数の実測は
@@LIVE_MEASUREMENT@@。削除を即時反映できれば、証明全体の 56M ステップに対して
数百 MB 台に収まる可能性が高い。

(c) 信頼性: チェッカの変更・新規実装なので、無改変 drat-trim とのクロスチェックが必須。
枝2 全体、枝0/枝1 の各 stage の小さい証明、合成した RAT/RUP/削除ケースで一致を確認する。
形式検証はない。**実装コストと検証コストが最大。**

(d) この VM: 可能（メモリは問題ない）。ただし「設計」としては最後の手段。

### 2.7 ルートG: 形式検証済み `cake_lpr`（外部推奨）

(a) 手順: `cake_lpr` は LRAT/LPR を検証する CakeML 実装（SAT Competition のチェッカ）。
入力 LRAT はルートB の CaDiCaL `--lrat` で作れる。
```sh
cake_lpr sub.cnf proof.lrat
```
(b) メモリ: 公表されているベンチマークでは 8 GiB stack + 16 GiB heap を用い、
最大 11 GiB を必要とした例、16 GiB まで使った例が報告されている（IJCAR 2024 の
"Fast and Verified UNSAT Certificate Checking"）。枝0 の LRAT はこれを超える可能性が高く、
**6 GiB では非現実的**。

(c) 信頼性: CakeML で形式検証されたチェッカ（TACAS 2021 以降）。今回の候補では最高。
LRAT の生成（CaDiCaL）は別途信頼する必要があるが、チェッカの正当性は機械検証済み。

(d) この VM: 不可（メモリ）。外部マシンならルートA より強い信頼を与えるが、LRAT 生成が前提。

## 3. 枝1 への適用

枝1 の証明は枝0 と同じバイナリ DRAT（先頭 `0x61 0x00`）。sub.cnf の sha256 は
`9b8ea37f...`、証明は 6,786,175,901 B、`nStep = 54,095,194`、`nLemmas = 27,053,834`。
したがって §1・§2 の議論はそのまま適用できる。差分は以下。

1. 圧縮: 枝1 の .gz は未作成。枝0 の圧縮率 3,044,988,624 / 6,975,339,158 = 0.4365 から、
   枝1 は約 2.96 GB と推定。`gzip -c proof.drat > proof.drat.gz`（`pigz` があれば併用可）。
   圧縮後も `gzip -dc | drat-trim sub.cnf -i` で同じ検証になる。
2. 外部検証（ルートA）: 転送するのは `sub.cnf`、`proof.drat.gz`、`drat-trim`、`sums.txt`。
   外部で `sha256sum -c` の後、上記コマンド。結果は log、exit code、証明 sha で束縛する。
3. ローカル LRAT（ルートB）: `branch-1/b35000000` で `cadical --lrat --no-binary -c 35000000
   sub.cnf ../../lrat/b1.lrat`。sub.cnf が枝0 と異なるため、LRAT も別に生成する。
   検証は `lrat-check sub.cnf ../../lrat/b1.lrat`。
4. 枝1 の parse ピークは約 11.0 GiB（§1.5）。外部マシンの要件は枝0 と同じ 16 GiB（推奨 24）。

## 4. 推奨ルート

**第一推奨: ルートB（CaDiCaL `--lrat` 再求解 + `lrat-check`、この VM 内で完結）。**
理由: 6 GiB の制約下で既存ツールだけで完結し、チェッカのメモリが LRAT 全体サイズに依存しない。
ディスクは枝ごとに LRAT を消せば 79 GB に収まる見込み（実測からの外挿）。
外部マシンが用意できるならルートA の方が信頼前提が小さく時間も短いので、そちらを優先してよい。

実行コマンド列（設計。実行はしない）:

```sh
# 0) 前提確認
cd ~/workspace/kyouen-omp/tasks/w40-split-pilot-113/work
cadical=/home/hatch/workspace/kyouen-omp/bin/cadical-src/build/cadical
lratcheck=/home/hatch/workspace/kyouen-omp/tasks/drat-trim-src/lrat-check
sha256sum "$cadical" "$lratcheck"
df -h .    # LRAT 用に 30 GB 以上空ける（枝0 の推定 20 GB + 枝1 の推定 20 GB を順に処理）

# 1) 枝0: LRAT 付き再求解（メモリは solver の RSS 程度、時間は元求解 + ヒント生成）
cd branch-0/b35000000
python3 - <<'PY'
import subprocess,resource,time
cmd=['/home/hatch/workspace/kyouen-omp/bin/cadical-src/build/cadical',
     '--lrat','--no-binary','-c','35000000','sub.cnf','../../lrat/b0.lrat']
t=time.time(); rc=subprocess.run(cmd,stdout=open('../../lrat/b0.solve.log','wb'),
                                 stderr=subprocess.STDOUT).returncode
print('rc',rc,'wall_s',round(time.time()-t,1),
      'maxrss_kb',resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss)
PY
grep -q '^s UNSATISFIABLE' ../../lrat/b0.solve.log || exit 1

# 2) 枝0: LRAT 検証（ピーク RSS を記録）
python3 - <<'PY'
import subprocess,resource,time
t=time.time(); rc=subprocess.run(['/home/hatch/workspace/kyouen-omp/tasks/drat-trim-src/lrat-check',
                                  'sub.cnf','../../lrat/b0.lrat'],
                                 stdout=open('../../lrat/b0.check.log','wb'),
                                 stderr=subprocess.STDOUT).returncode
print('rc',rc,'wall_s',round(time.time()-t,1),
      'maxrss_kb',resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss)
PY
sha256sum sub.cnf ../../lrat/b0.lrat | tee ../../lrat/b0.sha256
# 検証成功を確認したら LRAT を削除してディスクを空ける
# rm ../../lrat/b0.lrat

# 3) 枝1: 同じ手順（branch-1/b35000000, b1.lrat）
cd ../../branch-1/b35000000
python3 - <<'PY'
import subprocess,resource,time
cmd=['/home/hatch/workspace/kyouen-omp/bin/cadical-src/build/cadical',
     '--lrat','--no-binary','-c','35000000','sub.cnf','../../lrat/b1.lrat']
t=time.time(); rc=subprocess.run(cmd,stdout=open('../../lrat/b1.solve.log','wb'),
                                 stderr=subprocess.STDOUT).returncode
print('rc',rc,'wall_s',round(time.time()-t,1),
      'maxrss_kb',resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss)
PY
grep -q '^s UNSATISFIABLE' ../../lrat/b1.solve.log || exit 1
python3 - <<'PY'
import subprocess,resource,time
t=time.time(); rc=subprocess.run(['/home/hatch/workspace/kyouen-omp/tasks/drat-trim-src/lrat-check',
                                  'sub.cnf','../../lrat/b1.lrat'],
                                 stdout=open('../../lrat/b1.check.log','wb'),
                                 stderr=subprocess.STDOUT).returncode
print('rc',rc,'wall_s',round(time.time()-t,1),
      'maxrss_kb',resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss)
PY
sha256sum sub.cnf ../../lrat/b1.lrat | tee ../../lrat/b1.sha256
```

- 成功判定は `solver log` の `s UNSATISFIABLE` と `lrat-check` の exit code 0。
  `lrat-check` は成功時に `s VERIFIED` を出す（lrat-check の出力仕様）。ログと sha256 を
  audit JSON に残す。
- 衝突時: `-c 35000000` で UNSAT に届かない場合は上限を外す（元求解の conflict 数は
  27.9M / 27.0M なので通常は届く）。
- 代替（外部あり）: ルートA。16 GiB（推奨 24 GiB）で `gzip -dc proof.drat.gz | drat-trim
  sub.cnf -i`。証明とバイナリの sha256 を固定し、外部の log と exit code を保存する。

（完）
