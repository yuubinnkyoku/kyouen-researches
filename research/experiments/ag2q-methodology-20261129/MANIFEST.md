# MANIFEST — ag2q-methodology-20261129

AG(2,q) 系 Grundy 分解手法の解読と AG(2,8) 展開の実現可能性評価。

- 実験日: 2026-11-29
- 作業環境: Windows (Git Bash / MSYS2 gcc 15.2.0, Python 3.11.9)、単一プロセス実行
  （重い計算の 4 スレッド上限内。すべての実行はシングルスレッド）
- 正本参照: 並行ハーネス作業中のため、参照データはすべて `git show origin/main:`
  で取得（commit 99c6a8b09 時点）。`output/reference/` に取得物を保存し provenance を
  本ファイルに記録する。
- 本実験で **git の commit / push / add / restore / checkout は一切行っていない**。
- 変更ファイルは本実験 dir と `research/log/2026-11-29-ag2q-methodology.md` のみ。

## 目的（ミッション対応）

1. AG(2,7) s=2 の Grundy 分解（K1335/K1338）の手法完全解読
2. AG(2,8)（64 点）で同じ層構造研究を行う場合の設計案 (a)-(d) の計算量見積もり
   （小規模試算で確度を上げる）
3. AG(2,8) board の生成と census（AG(2,7) 既存盤との比較）
4. 推奨案の確定

## 主要な発見（詳細は log を参照）

- **AG(2,q) board の curves はアフィン直線**（楕円曲線的な円ではない）。
  AG(2,7): 49 点・56 曲線（各 7 点）、AG(2,8): 64 点・72 曲線（各 8 点）。
  いずれも 2-(q², q, 1) Steiner 系（λ=1、点次数 q+1、平行類 q+1 個）。
- **AG(2,7) の手法は 2^49 全走査ではなく「安全集合の DFS 列挙＋サイズ降順バケット DP」**。
  状態数 = 安全集合数（AG(2,7) 1,108,724 / AG(2,8) 9,136,801）。
- **AG(2,8) s=2 は K1300 xi として既に完全解決済み**（census＋K1298 パリティ定理）。
  本実験で (i) 独立アフィン構成の board が既存盤と曲線集合完全一致、
  (ii) 独立 census 実装が SIZE/極大数を完全再現（3.7 秒）、
  (iii) AG(2,7) のエンジン grundy_s.c をそのまま n=64 で適用した完全 Grundy DP が
  K1300 の公表値と全数一致（19.5 秒、約 350MB）— K1338 と同水準の直接計算に昇格。
- **K1338 型層構造の AG(2,8) 版（新規）**: 拡大署名 E(S)（極大拡大サイズの集合）で
  全 9,136,801 局面を分類。層 0-4 は {6,8,10}、層 5 は {6,8,10} 1,128,960 と
  {6,10} 1,016,064、層 6 以上は単一極大拡大のみ（混在拡大なし）。
  各クラス数は極大 m-cap の部分集合数の組合せ論的値と完全一致
  （例: 層 6 の {8} = 20,160·C(8,6) = 564,480）。
- **AG(2,8) s=3（次の開いた層構造対象）**: 層別 exact count を L(9)=10,428,893,440 まで
  直接列挙し、恒等式 EDGES(k) = (k+1)·L(k+1) を実証して **L(10) = 28,599,993,856 まで exact**。
  層 9 までの列挙は 41.6 分で現実的だが、Grundy DP は
  メモリ（層ごとの状態数 × ~30B。層 8 で ~78GB）が壁で全局面の完全解は非現実的
  （総局面数 ~1.5×10^11 の外挿、軌道代表 DP が唯一の完全解経路）。

## ファイル

### scripts/（本実験で新規作成したコード）

| ファイル | 役割 |
|---|---|
| `build_ag2q8_board.py` | AG(2,8) board の独立構築（直接アフィン構成、GF(8)=GF(2)[x]/(x³+x+1)、index=8x+y）。公理全数検査（λ=1・次数 9・平行類 9）＋既存盤との曲線集合照合＋AG(2,7) 盤との census 比較 |
| `census_s.c` | 独立 s-パラメータ census（DFS＋増分ブロッキング、mask 不使用、free_cnt O(1)）。s・maxsize を引数に取り、SIZE/MAXIMAL/EDGES を出す。grundy_s.c とは別系統の実装 |
| `extsig.c` | K1338 型拡大署名 E(S) 分析（全安全集合の mask 保存 → 極大集合の全部分集合へ sig を OR → (k, E) 集計） |
| `check_results.py` | 全照合の自動実行（origin/main 参照値・K1300 公表値・組合せ論的閉形式・恒等式との突合）。`output/checks_summary.json` を出す |

### vendor/

| ファイル | 役割 |
|---|---|
| `grundy_s.c` | AG(2,7) 実験（pg2q7-cap-game-20261125）のエンジンを origin/main から無改変コピー。Phase 1 = 安全集合の DFS 列挙（canonical 増加順、増分ブロッキング、サイズ別 bucket）、Phase 2 = サイズ降順で子の Grundy を open-addressing hash から lookup して mex（2 bucket のみ生存、n≤64） |

### output/

| ファイル | 内容 |
|---|---|
| `board_ag2q8_independent.txt` | 独立構築した AG(2,8) board（64 点・72 曲線、design-kyouen-witt 系形式）。既存盤と曲線集合一致（ファイル順は異なる: 本盤は [垂直直線 → 傾き m・切片 b] の生成順、既存盤は最小点順） |
| `board_census_ag2q8.json` | census（曲線数・サイズヒストグラム・次数ヒストグラム・平行類・公理検査・既存盤照合・AG(2,7) との比較表） |
| `census_s2_ag2q8_reproduced.txt` | 独立 census の s=2 全列挙（SIZE 0..10 = origin/main census と全一致、3.7 秒、総辺数 55,007,744） |
| `grundy_ag2q8_s2.txt` | **AG(2,8) s=2 の完全 Grundy DP**（vendor エンジン、19.5 秒）。GRUNDY {0:5,162,081, 1:3,974,720} = K1300 xi と全数一致、SIZE 行の G=0 列が偶奇則 G(S)=\|S\| mod 2 を全数確認 |
| `grundy_ag2q7_s2_reproduced.txt` | vendor エンジンの AG(2,7) 再現（origin/main 出力と改行コード差を除きバイト一致） |
| `extsig_ag2q8_s2.txt` | AG(2,8) s=2 の拡大署名表（16 クラス、自己検査 MAXIMAL_SIG_SELF_BAD=0、合計 9,136,801） |
| `extsig_ag2q7_s2.txt` | 同ツールの AG(2,7) 適用（K1338 の手動分類を 0.8 秒で正確再現 — extsig の独立妥当性検証） |
| `census_s3_ag2q8_k6.txt` | s=3 部分列挙 maxsize=6（7.1 秒、L(6)=66,984,960） |
| `census_s3_ag2q8_k7.txt` | s=3 部分列挙 maxsize=7（68.0 秒、L(7)=478,007,040、EDGES(7)=20,864,954,880） |
| `census_s3_ag2q8_k8.txt` | s=3 部分列挙 maxsize=8（500.9 秒。L(8)=2,608,119,360 を直接確認） |
| `census_s3_ag2q8_k9.txt` | s=3 部分列挙 maxsize=9（2,496.7 秒。L(9)=10,428,893,440 を直接列挙で確定（EDGES(8)/9 恒等式とも一致）、EDGES(9) から L(10)=28,599,993,856 を exact 確定） |
| `checks_summary.json` | 全自動照合の結果（18 検査、all_pass=true） |

### output/reference/（origin/main からの取得物・無改変）

| ファイル | 出所（origin/main, 99c6a8b09） |
|---|---|
| `board_ag2q7_main.txt` | research/experiments/s-parameter-kyouen-20261125/output/board_ag2q7.txt |
| `board_ag2q8_main.txt` | research/experiments/pg2q8-cap-game-20261125/output/board_ag2q8.txt |
| `census_ag2q8_main.txt` | research/experiments/pg2q8-cap-game-20261125/output/census_ag2q8.txt |
| `grundy_ag2q7_s2_main.txt` | research/experiments/pg2q7-cap-game-20261125/output/grundy_ag2q7_s2.txt |

## 再現手順

```sh
cd research/experiments/ag2q-methodology-20261129
# 参照データの取得（origin/main の SHA は MANIFEST-sha256.txt と log に記録）
git show origin/main:research/experiments/s-parameter-kyouen-20261125/output/board_ag2q7.txt > output/reference/board_ag2q7_main.txt
git show origin/main:research/experiments/pg2q8-cap-game-20261125/output/board_ag2q8.txt > output/reference/board_ag2q8_main.txt
git show origin/main:research/experiments/pg2q8-cap-game-20261125/output/census_ag2q8.txt > output/reference/census_ag2q8_main.txt
git show origin/main:research/experiments/pg2q7-cap-game-20261125/output/grundy_ag2q7_s2.txt > output/reference/grundy_ag2q7_s2_main.txt
git show origin/main:research/experiments/pg2q7-cap-game-20261125/scripts/grundy_s.c > vendor/grundy_s.c

python -I scripts/build_ag2q8_board.py            # board 生成 + 照合（数秒）
gcc -O2 -o census_s scripts/census_s.c
gcc -O2 -o grundy_s  vendor/grundy_s.c
gcc -O2 -o extsig    scripts/extsig.c
./census_s output/board_ag2q8_independent.txt 2    # ~4 秒
./grundy_s output/board_ag2q8_independent.txt 2    # ~20 秒・ピークメモリ約 350MB
./extsig  output/board_ag2q8_independent.txt 2     # ~7 秒・ピークメモリ約 550MB
./census_s output/board_ag2q8_independent.txt 3 6  # ~7 秒
./census_s output/board_ag2q8_independent.txt 3 7  # ~68 秒
./census_s output/board_ag2q8_independent.txt 3 8  # ~7 分
./census_s output/board_ag2q8_independent.txt 3 9  # ~30 分
python -I scripts/check_results.py                 # 全照合（ALL_PASS を確認）
```

## 限界

- `census_s.exe` / `grundy_s.exe` / `extsig.exe` はビルド生成物
  （MANIFEST-sha256.txt には含めない。再現手順の gcc コマンドで再ビルドできる）。
- AG(2,8) s=3 の Grundy DP は層 7-8 までがメモリの壁（層 8 の 2.61G 状態 × ~30B ≈ 78GB）。
  層 10 以降を含む完全解は、状態数の外挿（ピーク層 ~4-5×10^10、総局面 ~1.5×10^11）から
  非現実的。軌道代表 DP が唯一の完全解経路（log §5-§6）。
- s=3 の層 11 以降の exact count は本実験では未実施
  （恒等式により cutoff 1 層で 2 層伸びる。log の推奨案を参照）。
- 軌道縮約（AGL(2,8)/AΓL(2,8)）の実装は本実験では行っていない（log に見積もりのみ）。
