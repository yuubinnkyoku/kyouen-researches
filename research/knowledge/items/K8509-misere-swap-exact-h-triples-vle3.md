---
id: K8509
title: v<=3の全root-legal hereditary familyの安全局面三つ組における正確なmisère直和値h=Fの有限検査
kind: computation
status: computed
topics: [variants, residual-games, grundy, verification]
aliases: []
relations:
- type: related
  target: K0319
  note: 既存定理のP/N予測を別集計しつつ、より強い補助値hそのものをv<=3の全三つ組で検査する有限計算である。
- type: related
  target: K0309
  note: swap則が保証される小頂点域と6頂点での境界を定める先行censusとの対応を明示する。
- type: related
  target: K8479
  note: 同じFを使うが、固定169例外型の証明とは成分domainが異なり、この有限計算はその証明や一般化を置き換えない。
- type: related
  target: K8504
  note: 2成分から3成分へ進める一方、v<=4からv<=3へ絞った別の有限計算であり、どちらの結果も他方へ外挿しない。
artifacts:
- path: research/experiments/misere-swap-exact-h-triples-20270102/README.md
  role: source
  note: 計算前のpreregistration、定義、硬い上限、判定規則、結果、再現手順と主張の限界。
- path: research/experiments/misere-swap-exact-h-triples-20270102/scripts/triples_exact.cpp
  role: solver
  note: 全labeled family・全安全局面・全順序なし三つ組を固定順に列挙し、直接DPで正確なhを計算する主実装。
- path: research/experiments/misere-swap-exact-h-triples-20270102/scripts/verify_triples.py
  role: verifier
  note: antichainから安全族を再構成する独立経路、全record・F・P/N・分布の検査と全39,711組の別DP再計算。
- path: research/experiments/misere-swap-exact-h-triples-20270102/output/components.bin
  role: data
  note: 61成分のv・safe family・state・g・hを固定順に記録したbinary。
- path: research/experiments/misere-swap-exact-h-triples-20270102/output/triple_values.bin
  role: data
  note: 39,711三つ組のindex・正確なh・Fを記録したbinary。
- path: research/experiments/misere-swap-exact-h-triples-20270102/output/summary.json
  role: data
  note: 完了flag、状態数、期待状態数、不一致数、上限とwitnessを記録したdeterministic summary。
- path: research/experiments/misere-swap-exact-h-triples-20270102/output/verification.json
  role: certificate
  note: 158,868 checks、全39,711組のDP recomputations、hash・histogram・branch countsと不一致0の検査報告。
- path: research/experiments/misere-swap-exact-h-triples-20270102/output/run_metadata.json
  role: data
  note: 実行時間だけを分離したrun-specific metadata。deterministic certificateの入力ではない。
scope: "v=1,2,3の全root-legal・下方閉hereditary placement family（labeled familyを区別し族数は1/2/9）の全安全局面61個を成分とする順序なし3成分直和39,711組だけ。4成分以上、v>=4、任意のgame、およびこのdomainで0件だったhasA branchは含まない。"
evidence: "commit 440cc9b559b7cd24eb3dcf3797f7eae9549c3c69 で計算前にprotocolを固定し、登録した上限内で全三つ組を完了した。主C++とcommitted Python verifierで正確な値の不一致0、P/N不一致0、158,868 checks、全39,711組の独立DP再計算、primary/verifierの状態総数580,666の一致。最終reviewのfrom-scratch bottom-up実装は全recordをbyte-matchし、2回のfresh reproductionもdeterministicな4artifactをbyte-identicalに再現した。上位安全状態による状態calibrationは公開pairの6,310,833状態も事前に再現した。実装の独立性はゲームモデルの独立性を意味しない。"
---

# v<=3安全局面三つ組の正確な `h=F` の有限計算

安全族は空集合を含み下方閉で、根では全singletonが安全なhereditary placement familyとする。合法手は安全な頂点を1個追加することである。成分の通常Grundy値を `g`、終端1・非終端は子のmexとするmisère補助値を `h` とする。

3成分について `X=g1 xor g2 xor g3`、`big` を `g>=2` の成分の有無、`hasA` を `(g,h)=(0,0)` の成分の有無とし、

```text
F = X       (big または hasA)
F = tau(X)  (それ以外)
tau(0)=1, tau(1)=0, tau(t)=t (t>=2)
```

を検査した。`h=0` がmisère Pである。K0319のP/N予測とは別に、補助値そのものの等式 `h=F` を判定した。

## 完全に計算した範囲と結果

- `v=1,2,3` の族数は **1 / 2 / 9**、全安全局面は成分 **61個**。
- `i<=j<=k` の順序なし三つ組 **39,711組** を全て完了した。DP訪問状態は **580,666**。
- 正確な値の不一致 `h!=F` は **0**、K0319のP/N予測との不一致も **0**。
- `h` と `F` のhistogramはともに `{0:17232, 1:17336, 2:2632, 3:2511}`。実際のPは **17,232**、Nは **22,479**。
- `big or hasA` branchは **5,491**、`tau` branchは **34,220**、`hasA` は **0件**。したがってこの計算は `hasA` clauseを試験していない。

committed Python verifierは **158,868 checks** で `all_pass=true` だった。標本ではなく **全39,711組** を別DPで再計算し、`dp_states=580666`、`primary_sum_states=580666`、不一致0である。

## 状態calibrationと独立review

各成分 `c` の開始state以上の安全な上位stateの個数を `r_c` とすると、下方閉性によりDPはupper setの直積を訪問する。`v<=3` では `S1=148`、`S2=534`、`S3=2554` で、

```text
(S1^3 + 3*S1*S2 + 2*S3)/6 = 580,666
```

となる。同じ計算法を公開済みK8504の全2成分へ適用すると `(3550^2+19166)/2=6,310,833` で実測値と一致した。これは計算前から固定したcalibrationである。

preregistrationはcommit `440cc9b559b7cd24eb3dcf3797f7eae9549c3c69` でpush済みである。最終reviewのfrom-scratch bottom-up実装は、全39,711 recordの `(i,j,k,h,F)` をbyte-matchし、分布・状態数・calibrationも独立に再現した。2回のfresh reproductionでも4つのdeterministic artifactはbyte-identicalだった。これらはreview側の計算であり、committed reportとは区別して記録する。

## 限界

これは事前登録どおり、**指定した `v<=3` の全labeled family・全安全局面の順序なし3成分における有限の完全corroboration** である。4成分以上、`v>=4`、任意のhereditary placement gameへの一般定理ではない。`hasA` branchはこのdomainでは空である。

swap則を満たさない盤まで含めた無条件の一般化には、既存の2×6一石witness `(g,h)=(3,0)` という反例がある。本項目はK8479の固定169例外型に対する証明を拡張・置換するものではなく、K0319のP/N定理を正確な `h` の全称定理へ昇格するものでもない。全ての実装は安全族・合法手・終端/mexというゲームモデルを共有する。
