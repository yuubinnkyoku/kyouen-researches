# 2027-01-02 misère swap exact-h quad censusの公開

## Preregistrationとdesign review

`research/experiments/misere-swap-exact-h-quads-20270102/` で、K8509の3成分検査から成分数を4へ進めた。対象は同じ `v<=3` の全root-legal・下方閉hereditary placement familyの全安全局面61個を成分とする順序なし四つ組だけである。

README、主C++、独立Python verifierをcommit `0e38ca8d83562db290a9211024924181cb0413d7` で計算前にpushした。族数、成分・四つ組数、binary形式、硬い上限、終了code、反例/P-N不一致/上限到達の判定規則を凍結した。最終reviewはreflogのpush時刻 `2027-01-02 16:55:09 +0900` とoutput mtime `16:55:29`／`16:57:20` からも、pushが最初の計算より先であることを確認した。

Scout: [Next finite boundary scout](t3-thread://v2/6499a871-e2f1-4089-9ec3-aedb823c7445/thread:delegated-task:command%3Amcp%3A1fe24492-5a2c-461f-8c78-3089548877aa%3Adelegate-task%3A9ef9e40f-3fae-4b45-952e-728c90227b58)

Design review 1: [Exact-h quads prereg design review](t3-thread://v2/6499a871-e2f1-4089-9ec3-aedb823c7445/thread:delegated-task:command%3Amcp%3A1fe24492-5a2c-461f-8c78-3089548877aa%3Adelegate-task%3Ad6521cff-7d36-45e3-9f77-7cacb387a55f)

Design review 2: [Exact-h quads verdict fix delta review](t3-thread://v2/6499a871-e2f1-4089-9ec3-aedb823c7445/thread:delegated-task:command%3Amcp%3A29c05b42-d2a6-46ac-b26c-7c03432a7d58%3Adelegate-task%3Afc2fd3c6-eef6-42c1-ab2e-f1711285f6af)

第一reviewは、`h!=F` がhistogramを変えない場合にverifierがpassし得るfail-open cornerを指摘してBLOCKだった。`verify_quads.py` の無条件gate `require(value_mismatches == 0 and pn_mismatches == 0, "nonzero mismatch counts")` を追加し、delta reviewはREADY-TO-PREREGISTERだった。現在の両scriptはpreregistration commitとbyte-identicalで、READMEの差分は結果節の追記だけである。

## 状態calibrationと候補の選択

各成分 `c` について、開始state以上の安全な上位stateの個数を `r_c` とする。下方閉性により、DPはこれらのupper setの直積だけを訪問する。公開成分からの事前calibrationは `r` 分布 `{1:23, 2:18, 3:7, 4:5, 5:3, 6:3, 7:1, 8:1}`、`S1=148`、`S2=534`、`S3=2554`、`S4=14418` である。

```text
(S1^4 + 6*S1^2*S2 + 3*S2^2 + 8*S1*S3 + 6*S4)/24 = 23,080,481
```

同じ計算法は公開pairの6,310,833状態とtripleの580,666状態を事前に再現した。これはconfigごとの新規memoによるDP **work** の総和であり、distinct position数ではない。

scoutは、root-only `v<=4` の三つ組が257,315,970状態で250M capを超えること、`v<=3` の5成分が751,372,744状態になることなども計算し、full Python再計算が300秒内に収まる同じ61成分の四つ組を推奨した。これらの却下candidateは新たなgame censusとして実行していない。

## 有限計算の結果

- 族数 `1 / 2 / 9`、成分 **61**、順序なし四つ組 **635,376**。
- 事前登録した上限内で完了し、DP訪問状態は **23,080,481** で `expected_sum_states` と一致した。
- 正確な値の不一致 `h!=F`: **0**。K0319のP/N予測との不一致: **0**。
- `h` と `F` のhistogramはともに `{0:265845, 1:266291, 2:51832, 3:51408}`。実際のP **265,845**、N **369,531**。
- `big or hasA` branch **113,521**、`tau` branch **521,855**、`hasA` **0**。したがって `hasA` clauseはこのdomainでは未試験である。

committed Python verifierは `all_pass=true`、**2,541,533 checks**、**全635,376組** の独立DP再計算で不一致0だった。`dp_states=23080481`、`primary_sum_states=23080481`、`failures=[]`、`dp_mismatch_indices=[]` である。標本だけを再計算したわけではない。

結論は「指定した `v<=3` の全labeled family・全安全局面の順序なし4成分における有限の完全corroboration」だけである。5成分以上、`v>=4`、任意gameへの証明ではない。既存の2×6一石witness `(g,h)=(3,0)` が示す、swap則を満たさない盤まで含めた一般化への反例も上書きしない。

## 最終reviewと証拠の帰属

最終review: [Exact-h quads final census review](t3-thread://v2/6499a871-e2f1-4089-9ec3-aedb823c7445/thread:delegated-task:command%3Amcp%3A07ccc048-9ba8-4c43-9c02-7cb253441a0c%3Adelegate-task%3Acceb1352-7bad-46db-88a2-a0d397e32611)

結果はPUBLISH。review側のfrom-scratch C++実装は、直接的な下方閉性判定とpopcount降順のbottom-up product-state DPという別algorithmで、全635,376 recordの順序・`h`・`F` をbyte-identicalに再生成した。族数・成分・r分布・状態数・histogram・branch countsも独立に再現した。さらに別のmemo-free Python game treeが60 sampled quadsで一致した。これらはrepo artifactではなくreview側の計算である。

review側の2回のfresh buildでも、4つのdeterministic artifactはrepoおよび相互にbyte-identicalだった。主agentの2回のreproductionでも同じ結果だった。`run_metadata.json` の実行時間だけが異なる。READMEに記録した主agent側の個々の再実行時間はreview側からは再導出できないが、metadataだけが異なるという性質は両側で確認された。

## Deterministic artifactとmutation controls

現在のSHA-256は次のとおりである。

- `components.bin`: `de4c8d09beb7987e7d2d14aebda1e28176c990b1b25b22956edcf35e3606927d`
- `quad_values.bin`: `c30123267c5b17984fd7963f90c3d93cda745caa64700440a2deff5768b901f1`
- `summary.json`: `cfe80030bba80eb02c75ef42c423cdb55785084794755c18a7be1871af974593`
- `verification.json`: `be342eded3a19091eae749740a03a8aee4fa2a02f707e376b77f34952007af3b`
- `run_metadata.json`: `b9f733674cbe99678a6dcebbd2e7bb365b8549e7a49fe86782f8531af2ca7670`（run-specific）

JSONはLF bytesを明示して書き、既存の `*.json text eol=lf` と整合する。`.bin` は既存の `*.bin binary` で覆われ、5 artifactすべてで `git hash-object --path` と `--no-filters` が一致した。`.gitattributes` の変更は不要だった。異OSでの再生成byte一致は主張しない。

主agentと最終reviewがtempで確認したcontrols:

- 主計算の状態cap: 終了2、`INCONCLUSIVE`。部分count/witnessを保持し、旧 `verification.json` を削除。partial binaryのrecord数とsummaryの `quad_count` も一致した。
- verifierの状態cap: 終了2の `INCONCLUSIVE`。wall/config/component capも終了2でcalibrationより優先された。
- `EXPECTED_SUM_STATES=1`: 終了3でobserved 23,080,481・expected 1・635,376組をsummaryに記録。
- 主計算のF formula mutation: 全635,376組を数えた後に終了1、`status=value_mismatch`、正の不一致数と20件のwitnessを記録。review側のbig-branch mutationでは113,521件だった。
- 四つ組record 0の `h` byte（offset 8）を反転: verifier終了1、`dp_mismatch_indices=[0]`、無条件の `nonzero mismatch counts` gateも発火。
- 部分artifactをverifierへ渡すcontrol: 終了1で部分列挙をpassさせない。
- 現在のscriptから実際のAST nodeを抽出したgate control: zero caseはpassし、value/P-Nの非zero組み合わせは全てfail。

reviewの非blocking所見として、INCONCLUSIVE summaryの一部field省略時にはverifierがcleanなinconclusiveではなく複数のfailureを返す点がある。これはfail-closedであり、今回の完全な `no_mismatch` artifactには影響しない。

## 対象validation

最新main `84c688f8e753cadf369693b5dfb68bbd269a9b43` へfast-forwardし、K8517へ再採番した後の対象load/validateは **3,121 items**、load errors 909、validation errors 11,551、warnings 174だった。変更pathへのdiagnosticsとK8517の重複ID diagnosticsはどちらも0である。確立済みの **27 isolated tests** も全てpassした。これらはrepo全体の既存failure baselineを解消したという意味ではない。

## Knowledge化と信頼境界

統合時に最新 `origin/main` `84c688f8e753cadf369693b5dfb68bbd269a9b43` へ、incoming/local pathの無 overlap と作業中fileのhash・status保存を確認した `--ff-only` で進めた。K8511–K8516が別研究で使用されていたため、新規項目は **K8517**（`computation / computed`）へ再採番し、K0319・K0309・K8479・K8504・K8509へ `related` で接続した。

C++、committed Python、review側実装は実装経路が異なっても、安全族・合法手・終端1/mex・`h=0` をmisère Pとするゲームモデルは共有する。独立実装を独立modelingとみなさない。19件の既存dirty CSVとuntrackedのw37 round53 directoryはこの作業の対象外であり、commitにも含めない。
