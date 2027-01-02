# 2027-01-02 misère swap exact-h triple censusの公開

## Preregistrationとdesign review

`research/experiments/misere-swap-exact-h-triples-20270102/` で、K8504の2成分検査から成分数を3へ進めた。計算量を有限に保つため、対象は `v<=3` の全root-legal・下方閉hereditary placement familyの全安全局面を成分とする順序なし三つ組だけである。

README、主C++、独立Python verifierをcommit `440cc9b559b7cd24eb3dcf3797f7eae9549c3c69` で計算前にpushした。族数、成分・三つ組数、binary形式、硬い上限、終了code、反例/P-N不一致/上限到達の判定規則を凍結した。最終reviewはreflogとoutput mtimeからも、pushが最初の計算より先であることを確認した。

Design review 1: [Exact-h triples prereg design review](t3-thread://v2/6499a871-e2f1-4089-9ec3-aedb823c7445/thread:delegated-task:command%3Amcp%3A92a48c54-e791-4843-bd62-73067cc6d37c%3Adelegate-task%3A8f2545d3-245a-4ca5-895b-3a3b9c248443)

Design review 2: [Exact-h triples prereg delta review](t3-thread://v2/6499a871-e2f1-4089-9ec3-aedb823c7445/thread:delegated-task:command%3Amcp%3A19c7cca5-531e-4dd9-9c28-e3dbc5d12c5d%3Adelegate-task%3A5f9bdf5d-0ec7-4eba-91de-ff7e9974041c)

どちらも読み取り専用でREADY-TO-PREREGISTERだった。cap時の部分witness保存、wall capの一致、Pythonの明示的なmodel error、起動引数、終了3の意味をpush前に改良した。現在のscriptはpreregistration commitとbyte-identicalで、READMEの差分は結果節の追記だけである。

## 状態calibrationと草案の棄却

各成分 `c` について、開始state以上の安全な上位stateの個数を `r_c` とする。下方閉性により、DPはこれらのupper setの直積だけを訪問する。公開済みK8504の `components.bin` を `v<=3` へfilterした事前calibrationでは、`r_c` の分布は `{1:23, 2:18, 3:7, 4:5, 5:3, 6:3, 7:1, 8:1}`、`S1=148`、`S2=534`、`S3=2554` である。

```text
(S1^3 + 3*S1*S2 + 2*S3)/6 = 580,666
```

同じ計算法をK8504の全2成分へ適用すると `(3550^2+19166)/2=6,310,833` で公開済み実測値と一致した。これにより、三つ組を実行する前に計算法自体を確認した。

草案段階では全boxの `2^v` を使った15,767,280状態も計算したが、成分が任意の安全局面から始まるためfull boxを訪問するという前提が誤りだった。この値はpreregistrationへ入れる前に棄却し、upper setの580,666へ修正した。最終reviewも両方の数値を再計算し、後者が正しいことを確認した。

## 有限計算の結果

- 族数 `1 / 2 / 9`、成分 **61**、順序なし三つ組 **39,711**。
- 事前登録した上限内で完了し、DP訪問状態は **580,666** で `expected_sum_states` と一致した。
- 正確な値の不一致 `h!=F`: **0**。K0319のP/N予測との不一致: **0**。
- `h` と `F` のhistogramはともに `{0:17232, 1:17336, 2:2632, 3:2511}`。実際のP **17,232**、N **22,479**。
- `big or hasA` branch **5,491**、`tau` branch **34,220**、`hasA` **0**。したがって `hasA` clauseはこのdomainでは未試験である。

committed Python verifierは `all_pass=true`、**158,868 checks**、**全39,711組** の独立DP再計算で不一致0だった。`dp_states=580666`、`primary_sum_states=580666` である。標本だけを再計算したわけではない。

結論は「指定した `v<=3` の全labeled family・全安全局面の順序なし3成分における有限の完全corroboration」だけである。4成分以上、`v>=4`、任意gameへの証明ではない。既存の2×6一石witness `(g,h)=(3,0)` が示す、swap則を満たさない盤まで含めた一般化への反例も上書きしない。

## 最終reviewと証拠の帰属

最終review: [Exact-h triples final census review](t3-thread://v2/6499a871-e2f1-4089-9ec3-aedb823c7445/thread:delegated-task:command%3Amcp%3A9f49fd10-e08c-4556-b53f-37f3e7590e73%3Adelegate-task%3A956d10e4-392b-4b87-b71f-441995a32f0e)

結果はPUBLISH。review側のfrom-scratch実装は、直接mask列挙とproduct upper set上のbottom-up DPという別algorithmで、全39,711 recordの `(i,j,k,h,F)` をbyte-matchした。族数・成分・r分布・状態数・histogram・branch countsも独立に再現した。これはrepo artifactではなくreview側の計算である。

review側の2回のfresh buildでも、4つのdeterministic artifactはrepoおよび相互にbyte-identicalだった。主agentの2回のreproductionでも同じ結果だった。`run_metadata.json` の実行時間だけが異なる。

## Deterministic artifactとmutation controls

現在のSHA-256は次のとおりである。

- `components.bin`: `de4c8d09beb7987e7d2d14aebda1e28176c990b1b25b22956edcf35e3606927d`
- `triple_values.bin`: `968e7ccb2bf7cf462208f92cfaa6391b963100889fbde6a29c167595da2c3c41`
- `summary.json`: `bff79374b7bda0c56c8e53819f87638676aa11899a4f0902b13272f2d19e2f3d`
- `verification.json`: `3401420eb43fb8294c8f68594182168ff54b8e148c979801bf940a7b5cbfa293`

JSONはLF bytesを明示して書き、既存の `*.json text eol=lf` と整合する。`.gitattributes` の変更は不要だった。異OSでの再現は未試験である。

主agentと最終reviewがtempで確認したcontrols:

- triple record 0の `h` byte（offset 6）を反転: verifier終了1、`dp_mismatch_indices` に0を記録。
- 主計算の `MAX_SUM_STATES=1`: 終了2、部分count/witnessを保持し、旧 `verification.json` を削除。partial binaryのrecord数とsummaryの `triple_count` も一致した。
- verifierの状態cap: 終了2の `INCONCLUSIVE`。
- `EXPECTED_SUM_STATES=1`: 終了3でobserved 580,666・expected 1・39,711組をsummaryに記録。
- review側がF formulaを破壊したcontrol: 全39,711組を数えた後に終了1、`status=value_mismatch`、34,220件の不一致とwitnessを記録し、exit-1 pathも覆った。

## 対象validation

最新main `d4416ab4284b107e63132175f1da65c8722b19d8` へfast-forwardした後の対象load/validateは **3,113 items**、load errors 909、validation errors 11,504、warnings 174だった。変更pathへのdiagnosticsとK8509の重複ID diagnosticsはどちらも0である。確立済みの **27 isolated tests** も全てpassした。これらはrepo全体の既存failure baselineを解消したという意味ではない。

## Knowledge化と信頼境界

新規項目はK8509（`computation / computed`）とし、K0319・K0309・K8479・K8504へ `related` で接続した。K8504とは成分数と `v` rangeの両方が異なる別の有限計算であり、相互に外挿しない。

C++、committed Python、review側実装は実装経路が異なっても、安全族・合法手・終端1/mex・`h=0` をmisère Pとするゲームモデルは共有する。独立実装を独立modelingとみなさない。19件の既存dirty CSVとuntrackedのw37 round53 directoryはこの作業の対象外であり、commitにも含めない。
