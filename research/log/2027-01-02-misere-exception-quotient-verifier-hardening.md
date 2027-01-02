# 2027-01-02 quotient verifierのLOW findings対応

## 目的と変更範囲

`research/experiments/misere-exception-signature-quotient-20270101/` の最終reviewに残っていた3件のLOWを閉じた。命題、証明、量化範囲、K8448/K8479の `proved` statusは変えない。変更した実装は次の4ファイルだけである。

- `scripts/verify_quotient.py`
- `scripts/verify_abstract_dp.py`
- `README.md`
- `research/knowledge/items/K8479-misere-exception-signature-sum-formula.md`（artifact注記とevidenceだけ）

## 実装

1. `verify_quotient.py` は審査済みtableのraw/LF SHA-256を `all_pass` にpinする。不一致時には `check=table_hash_pin` とactual/expectedのraw・LF hashを `quotient_failures` へ明示する。有効なinputではfailureを追加しない。
2. `verify_abstract_dp.py` は未知の出力行を `unrecognized_lines` として拒否する。LF canonical SHA-256を必須とし、raw SHA-256は審査済みのCRLF/LFのいずれかにpinする。hash不一致も `failures` へ明示する。
3. READMEのreproductionは、`cygpath` があるGit Bash/MSYS2でg++のinclude/output引数にWindowsパスを使う。生成binaryの起動とredirectionはGit BashのPOSIXパスを使う。`cygpath` がない環境では従来のPOSIXパスへfallbackすることを明記した。
4. K8479には `verify_abstract_dp.py` をverifier artifactとして追加し、hash pinと未知行拒否をevidenceに記録した。本文と `scope` は変更していない。

## 有効な出力の不変性

全pipelineを再実行し、次の4artifactが変更前後でbyte-identicalであることを確認した。

- `output/behavior_table.json`: `94f265932b2966bec98aa1d7c5b7103b41e634dd559b270267074a693e5ef8ba`
- `output/quotient_verification.json`: `0f51d3d265dbcff3acf099787a0fb9fba049a5a3c2bf9fd9814b56f229e8cbc2`
- `output/abstract_dp.txt` raw: `96ab0ac0af3d185dfbb904cd31062ba070b4105060fe4bd32b79e1306030afc7`
- `output/abstract_dp.txt` LF canonical: `387952dd3c31b6c3e9281f4768e8375a590be33c823acea7d845347b7cb491e2`
- `output/abstract_verification.json`: `b2a99471299c271671c097cafeaaf1dd29bd6a485674872471c12179b2cb61a7`

## Mutation controls

- behavior 12/13のchildrenを入替えたtable: 終了1、`all_pass=false`、`quotient_failures` は `table_hash_pin` の1件だけ。132,840 contextと両witness suiteの数学的検査は全てpassし、hash pinだけが改変を検出する。
- 最終re-reviewが別に行ったbehavior 1の子ID順序だけを変えたtableでも、同様に `table_hash_pin` の1件だけを確認した。
- `mismatches=0` をparser等価の `mismatches=00` へ変更: 終了1、failuresは `raw_sha256` と `lf_canonical_sha256` だけ。
- `UNRECOGNIZED` を追記: 終了1、`unrecognized_lines` と両hash failureを検出。
- LF-onlyの審査済み抽象出力: 終了0、rawとLF canonicalのhashがともに `387952dd...` でpass。
- 第一re-reviewの追加probeでは、mixed line endings・BOM・stray CRもfail-closedだった。
- 内容が同一でもtableをCRLFへ変換した場合はraw pinで失敗する。これは意図的な厳格さである。`build_behavior_table.py` はLFバイト列を明示して書き、READMEもその仕様を述べている。抽象出力だけがホスト改行差を許す非対称性を、最終reviewのobservationとして記録する。

## 独立review

第一re-review: [Quotient verifier hardening review](t3-thread://v2/6499a871-e2f1-4089-9ec3-aedb823c7445/thread:delegated-task:command%3Amcp%3Ac2dc91d0-1c27-40bf-8a56-bc6f807f949a%3Adelegate-task%3A82b4f7dc-56ae-4ce0-b821-3e672a66b783)

結果はPUBLISH。repo外のtemporary mirrorで全pipelineをbyte-identicalに再現し、MSYS2 ucrt64 g++ 15.2をGit Bashからnative Windows compilerとして使う経路も実際に試験した。CRLF/LFの受け入れ集合とmutation controlsも独立に確認した。

最終re-check: [Quotient hardening final re-check](t3-thread://v2/6499a871-e2f1-4089-9ec3-aedb823c7445/thread:delegated-task:command%3Amcp%3Add50099c-9f76-42bc-8815-ca323c4a681a%3Adelegate-task%3Ad007dc88-74a8-4f24-bcf7-8e3f8eadf8da)

結果はPUBLISH、blocking findingsなし。有効な両reportのbyte-identical、`table_hash_pin` がhash不一致だけで発火すること、未知行拒否とLF-onlyのpassを独立に再現した。数学的scopeの変更がないことも確認した。

## 対象validation

K8479更新後、対象のload/validateは3,098 items、load errors 909、validation errors 11,416、warnings 174で、変更pathへのdiagnosticsと重複ID diagnosticsはどちらも0だった。確立済みの27 isolated testsは全てpassした。これらはrepo全体の既存failure baselineを解消したという意味ではない。

## 信頼境界

証明本体と数学的scopeは2027-01-01の公開から変わらない。今回の変更は証拠の改ざん検出とreproductionの堅牢化だけである。native Windows g++の確認はreview者が使用したMSYS2 ucrt64 under Git Bashの環境であり、全てのWindows環境を網羅した主張ではない。19件の既存dirty CSVとuntrackedのw37 round53 directoryはこのfollow-upの対象外であり、commitにも含めない。
