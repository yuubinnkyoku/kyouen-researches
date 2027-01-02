---
id: K8504
title: v<=4の全root-legal hereditary familyの安全局面ペアにおける正確なmisère直和値h=Fの有限検査
kind: computation
status: computed
topics: [variants, residual-games, grundy, verification]
aliases: []
relations:
- type: related
  target: K0319
  note: 既存定理のP/N予測を別集計しつつ、より強い補助値hそのものをv<=4の全ペアで検査する有限計算である。
- type: related
  target: K0309
  note: swap則が保証される小頂点域と6頂点での境界を定める先行censusとの対応を明示する。
- type: related
  target: K8479
  note: 同じFを使うが、固定169例外型の証明とは成分domainが異なり、この有限計算はその証明や一般化を置き換えない。
artifacts:
- path: research/experiments/misere-swap-exact-h-pairs-20270102/README.md
  role: source
  note: 計算前のpreregistration、定義、硬い上限、判定規則、結果、再現手順と主張の限界。
- path: research/experiments/misere-swap-exact-h-pairs-20270102/scripts/pairs_exact.cpp
  role: solver
  note: 全labeled family・全安全局面・全順序なしペアを固定順に列挙し、直接DPで正確なhを計算する主実装。
- path: research/experiments/misere-swap-exact-h-pairs-20270102/scripts/verify_pairs.py
  role: verifier
  note: antichainから安全族を再構成する独立経路、全record・F・P/N・分布の検査と2,091件の別DP再計算。
- path: research/experiments/misere-swap-exact-h-pairs-20270102/output/components.bin
  role: data
  note: 1,146成分のv・safe family・state・g・hを固定順に記録したbinary。
- path: research/experiments/misere-swap-exact-h-pairs-20270102/output/pair_values.bin
  role: data
  note: 657,231ペアのindex・正確なh・Fを記録したbinary。
- path: research/experiments/misere-swap-exact-h-pairs-20270102/output/summary.json
  role: data
  note: 完了flag、状態数、不一致数、上限とwitnessを記録したdeterministic summary。
- path: research/experiments/misere-swap-exact-h-pairs-20270102/output/verification.json
  role: certificate
  note: 1,973,802 checks、2,091 DP recomputations、hash・histogram・branch countsと不一致0の検査報告。
- path: research/experiments/misere-swap-exact-h-pairs-20270102/output/run_metadata.json
  role: data
  note: 実行時間だけを分離したrun-specific metadata。deterministic certificateの入力ではない。
- path: .gitattributes
  role: source
  note: このexperimentのoutputだけを `-text` とし、公開blobとpinしたraw SHA-256を一致させるbyte-preserve規則。
scope: "v=1,2,3,4の全root-legal・下方閉hereditary placement family（labeled familyを区別し族数は1/2/9/114）の全安全局面1,146個を成分とする順序なし2成分直和657,231組だけ。3成分以上、v>=5、任意のgame、およびこのdomainで0件だったhasA branchは含まない。"
evidence: "commit f81ea3ccb8fa9f1c7113ce2de4dddfaa923fc594 で計算前にprotocolを固定し、登録した上限内で全ペアを完了した。主C++とcommitted Python verifierで正確な値の不一致0、P/N不一致0、1,973,802 checks、2,091件の独立DP再計算。2回の独立reviewではreview側の実装による全657,231ペアのh再計算もそれぞれ不一致0と報告されたが、これはrepo reportの2,091件とは別のreview evidenceである。deterministicな4artifactは複数のtemp再現でbyte-identicalだった。実装の独立性はゲームモデルの独立性を意味しない。"
---

# v<=4安全局面ペアの正確な `h=F` の有限計算

安全族は空集合を含み下方閉で、根では全singletonが安全なhereditary placement familyとする。合法手は安全な頂点を1個追加することである。成分の通常Grundy値を `g`、終端1・非終端は子のmexとするmisère補助値を `h` とする。

2成分について `X=g1 xor g2`、`big` を `g>=2` の成分の有無、`hasA` を `(g,h)=(0,0)` の成分の有無とし、

```text
F = X       (big または hasA)
F = tau(X)  (それ以外)
tau(0)=1, tau(1)=0, tau(t)=t (t>=2)
```

を検査した。`h=0` がmisère Pである。K0319のP/N予測とは別に、補助値そのものの等式 `h=F` を判定した。

## 完全に計算した範囲と結果

- `v=1,2,3,4` の族数は **1 / 2 / 9 / 114**、全安全局面は成分 **1,146個**。
- `i<=j` の順序なしペア **657,231組** を全て完了した。直和DPの新規計算状態は **6,310,833**。
- 正確な値の不一致 `h!=F` は **0**、K0319のP/N予測との不一致も **0**。
- `h` と `F` のhistogramはともに `{0:272245, 1:271953, 2:57950, 3:55083}`。実際のPは **272,245**、Nは **384,986**。
- `big or hasA` branchは **119,028**、`tau` branchは **538,203**、`hasA` は **0件**。したがってこの計算は `hasA` clauseを試験していない。

committed Python verifierは **1,973,802 checks** で `all_pass=true` だった。`v<=3` の全ペアと固定seed `20270102` の `v=4` を含む200ペアを合わせた **2,091件** を別DPで再計算し、不一致は0である。

## 独立reviewとdeterministic artifact

計算前のpreregistrationはcommit `f81ea3ccb8fa9f1c7113ce2de4dddfaa923fc594` でpush済みである。第一reviewとdeterministic fixの再reviewはいずれもPUBLISHだった。各reviewがreview側の実装で全657,231ペアの `h` を再計算し、不一致0を報告した。これはcommitted reportの2,091件とは別の外部review evidenceであり、repo artifactへ混同して記録していない。

実行時間を `run_metadata.json` へ分離した後、`components.bin`、`pair_values.bin`、`summary.json`、`verification.json` は複数の独立したtemp再現でbyte-identicalだった。pair recordの1 byte改変はverifierを失敗させ、状態上限を1へ下げたcontrolは終了2・`INCONCLUSIVE`・metadata作成を確認した。`.gitattributes` でこのoutputをbyte-preserveとし、stageしたblobを `checkout-index` でexportしたtempでもverifierが `all_pass=true` とpin hash一致を再現した。異OSでの再生成byte一致までは主張しない。

## 限界

これは事前登録どおり、**指定した `v<=4` の全labeled family・全安全局面の順序なし2成分ペアにおける有限の完全corroboration** である。3成分以上、`v>=5`、任意のhereditary placement gameへの一般定理ではない。`hasA` branchはこのdomainでは空である。

swap則を満たさない盤まで含めた無条件の一般化には、既存の2×6一石witness `(g,h)=(3,0)` という反例がある。本項目はK8479の固定169例外型に対する証明を拡張・置換するものではなく、K0319のP/N定理を正確な `h` の全称定理へ昇格するものでもない。全ての実装は安全族・合法手・終端/mexというゲームモデルを共有する。
