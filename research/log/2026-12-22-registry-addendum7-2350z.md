# Log: 2350z session, 2026-12-22/23 — n11 registry addendum-7 (long-term lane)

## Scope

- 前段成果（同一session）: 29004 battery closure の cross-host xcheck
  を出版（62/62 PASS 0 FAIL、terminal 140131 の fresh-cold 再現、
  kit n11-29004-closure-xcheck-2350z-20261222、commit 910b8581/1cd89c51、
  log 2026-12-22-29004-closure-xcheck-2350z.md）。
- 本項目: addendum-6 (2020z, post-state 2,113) 以降の registry 差分を
  正準 addendum-7 として出版する。並走 battery lane の kit には
  手を触れない（29004 1750z-b/2130z、32892 1830z/2200z、34138
  1915z/2130z、34337 2020z、4508 2115z 管理）。

## Baseline reconstruction (before building the delta)

- 公刊 9 input（0900z baseline 1,927 + addendum-1450z 66 + addendum2
  57 + addendum3-1650z 8 + addendum3-1720z 2 + addendum4-1750z-b 10
  （=addendum3 両fileの再出版、新規pair 0）+ addendum5 18 +
  addendum6 31 + 16246 costchild 4）の union を機械計算し、
  2,113 pair-unique / 2,063 unique kids / 98 WIN / 105 kit names を
  再現（addendum-6 post-state と一致、chain内重複10件は全て
  verdict 一致、conflict 0）。
- 全chain file・closure CSV・raws 150 file を GitHub API 経由で取得し
  git blob SHA を照合（150/150 + 11/11 byte-exact。CSVは行末端混在
  （CRLF/LF）をpublished通りに保持、b1-b4 bundle分割方式で取得）。

## Delta build (stage 1, self-contained)

- delta 69 rows = 3984 closure 1（WIN 145989）+ 17180 closure 5
  （WIN 494939 dual-service 16635+17180、LOSS 562780/563582/564289/
  564991）+ 29004 closure 13 new of 38（WIN 140131 + 12 LOSS、既取り
  込み25行はverdict cross-check 25/25 一致・WIN/LOSS conflict 0）
  + in-flight raws 50（34138 3 + 4508 8 + 34337 16 + 32892 23、
  すべて LOSS(2) two-impl。660015 は res15=0 INDET @15M を開示し
  30M battery block（b1-b4 4/4 node-exact 15645494）を verdict
  source とする 2200z ck2 precedent 適用）。
- 1450z raws-read convention を50 key全てに hard-gate（gate pp1-pp4
  uniform 4/4 node-exact、third A/B pair-identical、third==gate、
  legal-<kid>.txt cross-check、key lo/hi gate vs third）。
- input CSV 5 file に sha256 hard gate を追加（addendum-6 からの
  強化）。2-run byte-exact determinism 確認済み。

## Stage 2 (in-repo full chain)

- scripts/stage2_verify_addendum7.py を kit に同梱して出版（本
  addendum族では初の stage-2 script 同梱。独立検証可能性の強化）。
  repo 相対 path で9 chain file + 自kit delta を読み、baseline
  2,113/2,063/98/105・chain dup 10 conflict 0・delta 69/0/0・new
  kids 69・dual-service 0・post 2,182/2,132/101/110 を hard-gate。
- in-session は byte-exact local copy の mirror に対して実行し
  PASS。in-repo でもそのまま再実行可能。

## In-flight sweep (00:2xZ snapshot)

- 14 legacy kit は addendum-6 sweep から不変（stop marker 0）。
  16831 4 / 17180 5 (closed) / 23763 9 (closed) / 28750 5 (closed) /
  29828 3 (closed) / 29004 38 (closed) / 3984 1 (closed) /
  32892 23 (2200z が 806155 測定中) / 34138 10 (2130z resume 続行) /
  34337 16 / 4508 8。
- 32892/34138/34337/4508 の done marker 増加は次回 addendum-8 以降
  で取り込む（本addendumは 00:2xZ snapshot で固定）。

## Publication

- ck1: kit 162 files（input 155 + scripts 2 + output 3 + README +
  MANIFEST）。ck2: 本log + claim
  (2026-12-22-2350z-registry-addendum7-claim.md)。
- push 前に最新 main を再取得（丸レーンの頻繁な merge commit と
  2200z/2130z の resume commit を確認、競合なし）。

## Epistemic state (unchanged)

- 11x11 空盤は UNKNOWN。verdicts 不消費。全 2,182 rows（WIN 101
  含む）は adoption-pending scratch、adjudication は chain owner のみ。
