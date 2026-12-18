# 2026-12-18 n11 19root frontier ifadopted refresh 1230z (long-lane)

## Epistemic state

11x11 空盤は **UNKNOWN**。本セッションは新測定ゼロ（graph再構築+
join+projectionのみ）。verdicts は不消費、1015z台帳行は条件付き
（ifadopted）source としてのみ使用、WIN/LOSS adjudication は
chain-owner のみ。check.py / build.py 未実施（graphは公開build script
から再構築・慣例開示）。PC 到達不可（scheduled task）。

## セッション概要

- 引き継ぎ: 19root中央応答フロンティア（19未解決初手×60中央応手の
  二石root、各119 third、選択肢=S4 class）の再計算は 2026-11-22
  refresh kit が最後で、12月の台帳refresh（~2,000行追加・INDET 0）が
  すべて未反映だった。台帳側の新規results-gate CSVなし（70 hit不変）を
  確認し、**ifadopted frontier refresh** を最価値作業として選定。
- 入力: 10入力をGitHub APIで取得しsha pin検証（merged cache
  `4fee9d5e` / 台帳 `47ae3ad9` / class-health `b006b196` /
  graph `ceffec65` = 11-22 refresh pinと同一・公開graphは不変）。
- graph再構築: 公開 `build_dependency_graph.py` + Board
  `independent.py`（`954d3a10`）から再構築。無キャップのBoard
  lru_cacheは1GB cgroupでOOM SIGKILL 137を2回再現したため、
  `run_build_capped.py` でキャップ（canonical/legal/completion 10万・
  children 4千・すべて純関数で結果不変）。再構築 dependency-summary
  は公開版とbyte-identical（.gzはzlib差3byte・下流全消費field一致）。
- スクリプト: `ifadopted_frontier_refresh.py`（全入力pin assert・
  3変種・13監査）。X1: 11-22 refresh-summary（free 32/excluded_now
  23/unknown 34,504/greedy 34,603/worklist 65,290）を正確に再現。
  X2: 公開closure mask 813行と0不一致。

## 主結果（projection・確定ではない）

- **A5**: 台帳3,015 decisive keyが全てgraph universe内で、
  merged cache + update8 receipts との **WIN/LOSS conflict 0**
  （cross-era無矛盾の独立検証）。X5: 台帳3,224行すべてが
  canonical S5 keyかつserving classのBoard再生成child（幾何帰属
  3,224/3,224）。
- **ifadopted**（3,015 key採用仮定）: free_now 32→**35**（新規free
  1016/10237/10968・Board検証35/35・1016はtwo_impl外行依存で
  ifadopted2では非free）、excluded_now 23→1,403（+1,380）、
  unknown 34,504→33,121。joint greedy 34,603→**32,733**、
  worklist 65,290→60,134、凍結update8要求 31,859→**30,422**
  （resolved 857・win_hit groups 99）。
- **root別free増**: root13 6→8・root14 6→8・root15 5→6・
  **root16 10→14**（他不変）。
- **残り1-2測定の候補4 class（coordinator直接入力・status unknown）**:
  **11779 (root16): 60→1、19299 (root37): 59→1、20417 (root37):
  59→1、23482 (root26): 55→2**。次点候補は48 unknownで崖がある。
  4 classともclass-healthではall_loss_full（worklist全行LOSS）だが
  graph上1-2 unknown子が残る。X4で説明確定: **conflictではなく
  coverage gap**。worklist構築時のcache源が20261121 merged cacheより
  新しく、「既知」扱いでworklistから除外された子が公開fail-closed
  源に存在しない。子数も幾何的に整合（11779: graph 60子 vs
  worklist 59行、23482: 55 vs 53）。free確定には該当子の再測定か
  欠落源からの回収が必要。X4: 785/789一致・4不一致行は
  `ledger-class-xcheck.csv` で開示。
- **公開algorithmの性質の開示**: ranked closure table
  （closure-classes-ifadopted.csv・769行）はstatus無filterのため
  **131行がexcluded_now**（WIN子確定・LOSS証明書に不使用）。
  baselineから同様（23行）。coordinator用にviable（status unknown）
  限定638行のランキングCSV `closure-candidates-viable-ifadopted.csv`
  を新規追加（head=上記4 class）。
- 1200z plan-align kit（b03d38ad・同日並走）は凍結計画側の測定で
  本kitと補完関係（同kit §4のall_loss_full 7 classのうち3 classが
  本kitでfree_now確定相当・残り4 classの正体を本kitが特定）。
  ただし同kitはgraph `54f9c364` をstaging利用しており、公開blob
  `ceffec65` とshaが異なる（論理一致は未検証・READMEに開示）。

## Coordinator reading（測定であって判定ではない）

- ifadopted採用時に最安の前進は上記4 class（計5子の測定で4 class
  free候補）。ただし5子は公開fail-closed源に存在しないworklist由来
  なので、census laneの現行worklistからは到達不可の可能性が高い
  （子のkeyを特定して直接測定するか、欠落cache源の公開が必要）。
- 次回候補: (1) 4 classの残り子keyを特定して測定可能性を判定、
  (2) viable ranking上位（48 unknown帯）の測定、
  (3) 1200z kitのcensus-closable 40 classとの交差で
  「測定可能かつfreeに近い」候補の絞り込み。

## Addendum（同セッション・出版後追記コミット）

- **残り5子のkey特定完了**: `scripts/extract_residual_children.py`
  （同一pin・同一fail-closed論理）で候補4classの残り子を全特定し
  `output/residual-children-nearfree.csv` として出版。5子とも
  merged cache・update8 receipts・台帳decisiveの全不在を機械確認
  （coverage gap説をkey単位で確定）:
  - 11779 (root16/third69): s5_index **93823** =
    `1297036830121656320:131073`
  - 19299 (root37/third30): **645317** = `1153062242096250880:67633152`
  - 20417 (root37/third80): **671129** = `1155173373140013056:131072`
  - 23482 (root26/third40): **550446** = `1153203048571469824:16` と
    **744767** = `1152921573611536384:16`
- 各子は単一S5局面。ifadopted投影の下、**5回の直接df-pn測定**
  （または欠落cache源からの回収）で4classすべてがfree候補になる。
  次回セッションはこの5keyの測定可能性判定（現行census worklist
  到達性・mount側probe-worklist 202992f5での所在）から。

## Addendum-2（同セッション・追記コミット2）

- **残り5子は完了済みレーン行に不在を機械確認**: 公開mainの各class
  完了レーン成果物（11779/19299/20417のresults-gate CSV・23482は
  probe-worklist抽出csv-23482.txt）を取得し、5keyの不在と
  「レーン行数==class-health rows_total（59/58/58/53）」を
  `check_residual_against_lanes.py`で検証（全PASS・
  `output/residual-children-lane-check.csv`）。
  **census laneの再実行では4classは閉じない**。閉じるには出版済み
  5keyの直接測定か、worklist構築時に5子を除外したcache源の回収が
  必要。

11x11 空盤は UNKNOWN のまま。全19二石rootも UNKNOWN。
