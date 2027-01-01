# Direct-sum re-review follow-up (2027-01-01)

## Scope

`research/experiments/misere-exception-direct-sums-20270101` の検証強度だけを更新した。
計算対象・seed・census・根の `h`・状態数・K8447の有限計算範囲は変わらない。K8448のstatusは
この記録では変更しない。独立した商帰納法の証明実験は別commitで扱う。

## Review Findings And Fixes

最初のre-reviewで指摘されたF1–F5を修正した。

- F1: 非零合成対照を `mixed_triples.cpp` 自身にも適用する80個の `(a,b,a)` を追加。
- F2: `differential.py verify` が保存されたproduction結果を信用せず、`compute.py` と
  新たなbrute forceを再計算するように変更。
- F3: `independent_pairs` 等の誤解を招くfieldを、`pair_reverse_regression_cases`・
  `python_recomputed_cpp_cases`・32 distinct gameへ整理。
- F4: rawとCRLF→LF canonicalのSHA-256を分離し、旧commit messageのhost依存な
  「16 outputs byte-identical」をaddendumで訂正。
- F5: 両方のpair DPで訪問状態を実測し、全14,365件をsafe-countの積と照合。

続くre-reviewでN1（保存C++出力だけを読み、現行engineの破壊を見逃し得ることを確認）を指摘された。
`verify` は現在の両C++ engineをtemporary directoryでcompile・実行し、freshな結果を検査に使い、
保存出力との一致を必須にする方式へ変更した。

Focused re-reviewの残余指摘も反映した。

- manifest `check` は外部 `--output-dir` を必須とし、`self_check` を記録する。自分自身との
  比較は内容が一致しても `all_pass=false`。
- `verify` 開始時に旧 `differential.json` を削除し、異常終了時に古いpassing reportを残さない。
  compile・実行errorにはstderrを含める。
- `sum_dp.cpp` をK=4/5を含む全33 `cpp_cases.txt` でも再実行し、保存出力との一致を検査する。
- reproductionのC++ compileに `-Werror` を追加。
- `differential_cases.txt` と `mixed_differential_cases.txt` の双方を全文検査する。

## Verification Evidence

- 元の `verify.py --slow`: **30,251 checks**、不一致0、skip 0。pair訪問総数は
  **11,469,267** のまま。
- 二型混合 `mixed_triples.py verify`: **58,079 checks**、全28,392件・
  **654,452,408 states**、不一致0。
- `differential.py verify`: **1,616 checks**、不一致0。内訳はdifferential 160件・
  mixed 80件・battery 33件で、非零はpair 51・triple 47・mixed C++ 47。
- pair rootを0へ強制するmutationでは51件のproduction不一致を検出。
- mixed engineのrootを0へ強制し古い保存出力を残すmutationではexit 1・50 mismatchesを検出。
- compile errorを注入したmutationではexit 1、旧report不存在、compiler stderr表示を確認。
- manifestの引数省略はexit 2、明示的なself-comparisonは `self_check=true`・
  `canonical_all_pass=true`・`all_pass=false` を確認。
- 同じdepthの一時copyによる全18出力の再生成はexit 0。`output_manifest_check.json` は
  **18/18 canonical_all_pass=true・raw_all_pass=true・self_check=false**。
  一時directoryは削除済み。

これらはsession内のmutation checkを含み、数学的結果の変更を意味しない。

## Knowledge Validation

- Targeted load/validate: **3,090 items**、load errors 895、validation errors 11,374、
  warnings 174。K8447・K8448・当該experimentの新規diagnosticとID重複はなし。
- Isolated regression: **27 tests OK**。
- Full check/buildは既存baselineのまま: check exit 1（**3,090 items・13,620 errors・
  174 warnings**）、build exit 1、generated diff 0。新規pathのdiagnosticはなし。
  Full suiteがpassしたとは主張しない。

## Trust Boundaries

実装の独立性はゲームモデルの独立性を意味しない。raw hashの一致は現行hostのbyte evidenceで、
移植可能な比較はLF canonical hashである。manifestは外部の再生成directoryとの比較を必須とし、
self-checkを証拠として受理しない。未追跡の一時copyは明示pathだけをstageし、他laneのファイルや
19個の既存dirty CSV・`w37-idx3-fixed-mm-drat-round53-20261227/` はstageしない。
