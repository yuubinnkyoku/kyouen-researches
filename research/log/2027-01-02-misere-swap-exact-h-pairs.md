# 2027-01-02 misère swap exact-h pair censusの公開

## Preregistrationと問い

`research/experiments/misere-swap-exact-h-pairs-20270102/` で、K0319のP/N則とは別に、より強いmisère補助値の等式 `h=F` を検査した。対象は `v=1..4` の全root-legal・下方閉hereditary placement familyの全安全局面を成分とする順序なし2成分直和だけである。

README、主C++、独立Python verifierをcommit `f81ea3ccb8fa9f1c7113ce2de4dddfaa923fc594` で計算前にpushした。族数、成分・ペア数、binary形式、硬い上限、終了code、反例/P-N不一致/上限到達の判定規則はこのpreregistrationで固定した。ゼロ不一致を一般定理としないことも事前に固定した。

## 有限計算の結果

- 族数 `1 / 2 / 9 / 114`、成分 **1,146**、順序なしペア **657,231**。
- 事前登録した上限内で完了し、直和DPの新規状態は **6,310,833**。
- 正確な値の不一致 `h!=F`: **0**。K0319のP/N予測との不一致: **0**。
- `h` と `F` のhistogramはともに `{0:272245, 1:271953, 2:57950, 3:55083}`。実際のP **272,245**、N **384,986**。
- `big or hasA` branch **119,028**、`tau` branch **538,203**、`hasA` **0**。したがって `hasA` clauseはこのdomainでは未試験である。

committed Python verifierは `all_pass=true`、**1,973,802 checks**、**2,091件** の独立DP再計算で不一致0だった。内訳は `v<=3` の全1,891ペアと、seed `20270102` で選んだ `v=4` を含む200ペアである。

結論は「指定した `v<=4` の全labeled family・全安全局面の順序なし2成分ペアにおける有限の完全corroboration」だけである。3成分以上、`v>=5`、任意gameへの証明ではない。既存の2×6一石witness `(g,h)=(3,0)` が示す、swap則を満たさない盤まで含めた一般化への反例も上書きしない。

## 独立reviewと証拠の帰属

第一review: [Exact-h pair census review](t3-thread://v2/6499a871-e2f1-4089-9ec3-aedb823c7445/thread:delegated-task:command%3Amcp%3Aab2e5328-8926-4959-81dd-c2a165c353ac%3Adelegate-task%3A50a402c6-64d7-4833-abe4-8cf3dc8d4775)

結果はPUBLISH。review側の第三実装が全657,231ペアをbottom-up box DPで再計算し、`h`・`F`・P/Nの不一致0を確認した。この全ペアDPは外部review evidenceであり、committed `verification.json` の2,091件ではない。

Deterministic fixの再review: [Exact-h pairs deterministic fix re-review](t3-thread://v2/6499a871-e2f1-4089-9ec3-aedb823c7445/thread:delegated-task:command%3Amcp%3Ad26ef779-0610-4b90-a7b1-4ca2de15e155%3Adelegate-task%3Aa1d944c0-5083-43e8-9793-99c2a89e8d6c)

結果はPUBLISH。再review側も独自実装で全1,146成分の `(g,h)` と全657,231ペアの順序・`F`・`h` を再計算し、不一致0を確認した。これもrepo artifactではなくreview側の計算である。Preregistrationの判定規則と数学的scopeが変わっていないことも確認した。

Packaging review: [Exact-h pairs packaging review](t3-thread://v2/6499a871-e2f1-4089-9ec3-aedb823c7445/thread:delegated-task:command%3Amcp%3Ae09353cc-1d5a-4546-8563-908af47c067b%3Adelegate-task%3Aed9501cd-94ea-476d-bf94-169e0e0598e8)

結果はPUBLISH。attributeの適用範囲、index・working tree・pin hashの一致、`checkout-index` export、throwaway repoへのcommitとfresh clone後のverifier passを独立に再現した。審査後の非阻害hygiene所見として、`.gitattributes` をLFへ正規化してdiffを意図した1行だけにし、READMEにも公開blobの検証とhost依存の再生成を分ける注意書きを追加した。

## Deterministic outputへの分離

第一reviewの非阻害所見として、旧 `summary.json` の `elapsed_seconds` がhashを実行依存にし、`verification.json` の `summary_sha256` も連動して変わる点があった。公開前に次を分離した。

- `summary.json` から実行時間を除き、run-specificな `run_metadata.json` へ移した。
- Python verifierへ `h`/`F` histogram、実際のP/N数、branch countsを追加した。
- READMEに `hasA=0` の限界と、committed 2,091件と外部reviewの全ペアDPを区別する帰属を明記した。

現在のdeterministic artifactのSHA-256は次のとおりである。

- `components.bin`: `a0391b5f44fb99645368354af65d4e1c4da5416b7da0a6084ac3280272f9c3f5`
- `pair_values.bin`: `a31344e570c1643d00ba6b473b0f5be65294f908fb39de73f94573564daca8cd`
- `summary.json`: `6b05af211bb1a4130cca2cacfb9fb958c952c35d0502d3d7a1db78acd4751109`
- `verification.json`: `138713efafd4d44b3edd4049df8bc4c5a88bd4935e0c3e0935922aef6a39cb03`

主agentの2回のtemp再現と再reviewの2回のfresh buildで、これら4ファイルはbyte-identicalだった。`run_metadata.json` の実行時間だけが異なる。再現は同一ホスト上の確認であり、全platformでのbyte一致を主張しない。

## Mutation controlsと残余事項

- pair record 0の `h` byte（offset 4）を反転: verifierは終了1。主agentと再reviewが独立にfail-closedを確認した。
- `run_metadata.json` を削除: verifierは終了0でbyte-identicalなreportを作り、metadataを再作成しない。deterministic inputではないことを確認した。
- `MAX_SUM_STATES=1` へpatch: 終了2、`status=inconclusive`、`reason=sum_states`、新規metadata作成を確認した。
- 再reviewはmodel-error pathの終了3とmetadata作成も確認した。

再reviewの非阻害所見のうち、`filesystem::remove(run_metadata.json)` はoutput fileのopen後にあるため、open失敗の終了65では旧metadataが残り得る。またlocked fileによる例外は未catchだがfail-closedである。これは残余事項として記録する。

もう1件の改行・hash所見については、公開前のindex監査で実害を確認した。`.gitattributes` の `*.json text eol=lf` が `summary.json` の公開blobをLFへ変え、README/verification内のCRLF raw hash pinと一致しなくなるためである。そこでこのexperimentの `output/**` だけを `-text` とするbyte-preserve規則を `.gitattributes` へ追加した。`--renormalize` 後にindexとworking treeのhashが一致することを確認し、stageしたblobを `checkout-index` でtempへexportしてverifierを実行したところ、`all_pass=true`、1,973,802 checks、summary/verificationのpin hash一致だった。C++のtext modeによる再生成自体はhostの改行に依存するので、異OSでの再生成byte一致は主張しない。公開blobの検証可能性と、計算値・判定規則・有限scopeの不変は別の問題であり、後者を変更していない。

## 対象validation

最新main `2c8b43abdf8296ddb0a4f7d0e464db47859c5fc7` へfast-forwardし、K8504へ再採番した後の対象load/validateは **3,108 items**、load errors 909、validation errors 11,470、warnings 174だった。変更pathへのdiagnostics、K8504の重複ID diagnostics、旧仮pathのdiagnosticsは全て0である。確立済みの **27 isolated tests** も全てpassした。これらはrepo全体の既存failure baselineを解消したという意味ではない。

## Knowledge化と信頼境界

新規項目はK8504（`computation / computed`）とし、K0319・K0309・K8479へ `related` で接続した。仮番号K8500・K8501は統合時に並行laneと衝突したため、既存項目を変更せず最新mainへfast-forwardしてからK8504へ再採番した。

C++、committed Python、review側実装は実装経路が異なっても、安全族・合法手・終端1/mex・`h=0` をmisère Pとするゲームモデルは共有する。独立実装を独立modelingとみなさない。19件の既存dirty CSVとuntrackedのw37 round53 directoryはこの作業の対象外であり、commitにも含めない。
