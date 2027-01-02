# 2027-01-02 misère swap verifier semanticsの明確化

## 監査と findings

四つ組preregistrationのdelta review [Exact-h quads verdict fix delta review](t3-thread://v2/6499a871-e2f1-4089-9ec3-aedb823c7445/thread:delegated-task:command%3Amcp%3A29c05b42-d2a6-46ac-b26c-7c03432a7d58%3Adelegate-task%3Afc2fd3c6-eef6-42c1-ab2e-f1711285f6af) は、quad verifierのfail-openを指摘し、無条件のzero-mismatch gateを追加した後にREADY-TO-PREREGISTERとした。同じreviewのsecondary auditで、公開済みpair/triple verifierにもverifier-localな意味の差があることを確認した。

現行の `verify_pairs.py` と `verify_triples.py` は、`status=value_mismatch` を許容し、`all_pass=not failures` を計算する一方で、value/P-N不一致数を無条件に0へ要求しない。したがって、仮想的な反例runでartifactとsummaryが内部整合している場合、`all_pass=true`・終了0になり得る。これは「reportの整合性」と「公式 `h=F` の成立」を同じ意味で読んだ場合のfail-openである。

## 公開結果への影響

公開された両runはこの分岐に入っていない。

- Pair: 主計算終了0、`summary.status=no_mismatch`、value/P-N不一致0。全recordの `stored_f==expected_f` を検査し、committed DP再計算は2,091件、独立reviewの第三実装は全657,231件を再計算した。
- Triple: 主計算終了0、`summary.status=no_mismatch`、value/P-N不一致0。全recordの `stored_f==expected_f` と全39,711組の独立DPを検査した。

両方の `verification.json` は `formula_status=no_mismatch`、不一致数0、`dp_mismatch_indices=[]`、`failures=[]` で、READMEのhash pinとも一致する。したがって、公開済みの有限結果やK8504/K8509の結論に誤りはない。反例runでは、主計算の終了1/3と `summary.status` がauthoritative signalである。

## 対応

reviewの推奨どおり、hash-pinned deterministic certificateを再計算して番号を変えるのではなく、両experimentのREADMEへ2027-01-02付のsemantics補足を追加した。仮想的な `value_mismatch` runで `all_pass=true`・終了0になり得ること、公開runが `no_mismatch` で不一致0であること、主計算の終了codeとsummary statusを優先することを明記した。

script、binary、JSON artifact、artifact hash、check数、K項目のstatusや本文は変更していない。四つ組preregistrationには無条件の `require(value_mismatches == 0 and pn_mismatches == 0)` を入れ、今後のverifierでは公式成立のfail-closedを直接検査する。

## 対象validation

変更した3 Markdownのlocal-link inspectionは0 errorsだった。pair/tripleの `verification.json` はそれぞれ `138713ef…` と `3401420e…` のままを確認し、確立済みの27 isolated testsも全てpassした。全repoの既存failure baselineを解消したという意味ではない。

19件の既存dirty CSVとuntrackedのw37 round53 directoryはこのdoc follow-upの対象外であり、commitにも含めない。
