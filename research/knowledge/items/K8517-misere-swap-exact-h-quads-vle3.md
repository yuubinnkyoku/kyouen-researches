---
id: K8517
title: v<=3の全root-legal hereditary familyの安全局面四つ組における正確なmisère直和値h=Fの有限検査
kind: computation
status: computed
topics: [variants, residual-games, grundy, verification]
aliases: []
relations:
- type: related
  target: K0319
  note: 既存定理のP/N予測を別集計しつつ、より強い補助値hそのものをv<=3の全四つ組で検査する有限計算である。
- type: related
  target: K0309
  note: swap則が保証される小頂点域と6頂点での境界を定める先行censusとの対応を明示する。
- type: related
  target: K8479
  note: 同じFを使うが、固定169例外型の証明とは成分domainが異なり、この有限計算はその証明や一般化を置き換えない。
- type: related
  target: K8504
  note: v<=4の全安全局面における2成分の有限結果であり、成分数もdomainも異なるため相互に外挿しない。
- type: related
  target: K8509
  note: 全く同じ61成分について3成分から4成分へ進めた有限計算であり、どちらの結果も他方や5成分以上へ外挿しない。
artifacts:
- path: research/experiments/misere-swap-exact-h-quads-20270102/README.md
  role: source
  note: 計算前のpreregistration、定義、硬い上限、判定規則、結果、再現、fail-closed controlsと主張の限界。
- path: research/experiments/misere-swap-exact-h-quads-20270102/scripts/quads_exact.cpp
  role: solver
  note: 全labeled family・全安全局面・全順序なし四つ組を固定順に列挙し、直接DPで正確なhを計算する主実装。
- path: research/experiments/misere-swap-exact-h-quads-20270102/scripts/verify_quads.py
  role: verifier
  note: antichainから安全族を再構成する独立経路、全record・F・P/N・分布の検査、全635,376組の別DP再計算と無条件zero-mismatch gate。
- path: research/experiments/misere-swap-exact-h-quads-20270102/output/components.bin
  role: data
  note: K8509と同一の61成分のv・safe family・state・g・hを固定順に記録したbinary。
- path: research/experiments/misere-swap-exact-h-quads-20270102/output/quad_values.bin
  role: data
  note: 635,376四つ組の4 index・正確なh・Fを記録した10 bytes/recordのbinary。
- path: research/experiments/misere-swap-exact-h-quads-20270102/output/summary.json
  role: data
  note: 完了flag、状態数、期待状態数、不一致数、上限とwitnessを記録したdeterministic summary。
- path: research/experiments/misere-swap-exact-h-quads-20270102/output/verification.json
  role: certificate
  note: 2,541,533 checks、全635,376組のDP recomputations、hash・histogram・branch countsと不一致0の検査報告。
- path: research/experiments/misere-swap-exact-h-quads-20270102/output/run_metadata.json
  role: data
  note: 実行時間だけを分離したrun-specific metadata。deterministic certificateの入力ではない。
scope: "v=1,2,3の全root-legal・下方閉hereditary placement family（labeled familyを区別し族数は1/2/9）の全安全局面61個を成分とする順序なし4成分直和635,376組だけ。5成分以上、v>=4、任意のgame、およびこのdomainで0件だったhasA branchは含まない。"
evidence: "commit 0e38ca8d83562db290a9211024924181cb0413d7 で計算前にprotocolを固定し、登録した上限内で全四つ組を完了した。主C++とcommitted Python verifierで正確な値の不一致0、P/N不一致0、2,541,533 checks、全635,376組の独立DP再計算、primary/verifierの状態総数23,080,481の一致。主agentの2回のfresh reproductionはdeterministicな4artifactをbyte-identicalに再現した。最終reviewのfrom-scratch direct downward-closure・bottom-up product-state実装は全635,376 recordをbyte-matchし、別のmemo-free Python game treeは60 sampled quadsで一致した。これはreview側の計算でありrepo reportとは区別する。実装の独立性はゲームモデルの独立性を意味しない。"
---

# v<=3安全局面四つ組の正確な `h=F` の有限計算

安全族は空集合を含み下方閉で、根では全singletonが安全なhereditary placement familyとする。合法手は安全な頂点を1個追加することである。成分の通常Grundy値を `g`、終端1・非終端は子のmexとするmisère補助値を `h` とする。

4成分について `X=g1 xor g2 xor g3 xor g4`、`big` を `g>=2` の成分の有無、`hasA` を `(g,h)=(0,0)` の成分の有無とし、

```text
F = X       (big または hasA)
F = tau(X)  (それ以外)
tau(0)=1, tau(1)=0, tau(t)=t (t>=2)
```

を検査した。`h=0` がmisère Pである。K0319のP/N予測とは別に、補助値そのものの等式 `h=F` を判定した。

## 完全に計算した範囲と結果

- `v=1,2,3` の族数は **1 / 2 / 9**、全安全局面は成分 **61個**。`components.bin` はK8509とbyte-identicalである。
- `i<=j<=k<=l` の順序なし四つ組 **635,376組** を全て完了した。DP訪問状態は **23,080,481**。
- 正確な値の不一致 `h!=F` は **0**、K0319のP/N予測との不一致も **0**。
- `h` と `F` のhistogramはともに `{0:265845, 1:266291, 2:51832, 3:51408}`。実際のPは **265,845**、Nは **369,531**。
- `big or hasA` branchは **113,521**、`tau` branchは **521,855**、`hasA` は **0件**。したがってこの計算は `hasA` clauseを試験していない。

committed Python verifierは **2,541,533 checks** で `all_pass=true` だった。標本ではなく **全635,376組** を別DPで再計算し、`dp_states=23080481`、`primary_sum_states=23080481`、不一致0である。verifierの終了0は、無条件のzero-mismatch gateを含む空の `failures` を意味する。

## 状態calibrationと独立review

各成分 `c` の開始state以上の安全な上位stateの個数を `r_c` とすると、下方閉性によりDPはupper setの直積を訪問する。`v<=3` では `S1=148`、`S2=534`、`S3=2554`、`S4=14418` で、

```text
(S1^4 + 6*S1^2*S2 + 3*S2^2 + 8*S1*S3 + 6*S4)/24 = 23,080,481
```

となる。同じ計算法は公開pairの6,310,833状態とtripleの580,666状態も事前に再現した。これはconfigごとの新規memoによるDP workの総和であり、distinct position数ではない。

preregistrationはcommit `0e38ca8d83562db290a9211024924181cb0413d7` でpush済みであり、最終reviewはreflogとoutput mtimeからpushが計算より先であることも確認した。主agentの2回のfresh reproductionでは4つのdeterministic artifactがrepoおよび相互にbyte-identicalだった。

最終review側のfrom-scratch実装は、bitset filterやantichain再構成とは異なる直接的な下方閉性判定と、recursive memoizationではなくpopcount降順のbottom-up product-state DPを使い、全635,376 recordの順序・`h`・`F` をbyte-identicalに再生成した。族数・成分・r分布・状態数・histogram・branch countsも独立に再現した。さらに別のmemo-free Python game treeが60 sampled quadsで一致した。これらはreview側の計算であり、committed reportの全件再計算とは区別して記録する。`run_metadata.json` の実行時間だけはrun-specificである。

## 限界

これは事前登録どおり、**指定した `v<=3` の全labeled family・全安全局面の順序なし4成分における有限の完全corroboration** である。5成分以上、`v>=4`、任意のhereditary placement gameへの一般定理ではない。`hasA` branchはこのdomainでは空である。

swap則を満たさない盤まで含めた無条件の一般化には、既存の2×6一石witness `(g,h)=(3,0)` という反例がある。本項目はK8479の固定169例外型に対する証明を拡張・置換するものではなく、K0319のP/N定理を正確な `h` の全称定理へ昇格するものでもない。全ての実装は安全族・合法手・終端/mexというゲームモデルを共有する。
