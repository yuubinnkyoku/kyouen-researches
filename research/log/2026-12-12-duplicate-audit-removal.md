# 2026-12-12 — tracked 重複ファイル監査の決着（安全な1件のみ削除）

容量監査で見つかった >1MB の byte-identical な tracked 重複
（63グループ・理論上219MB）を再ハッシュで再現し、削除可否を
MANIFEST/ピン番号・スクリプト参照・知識項目参照の3層で分類した。

## 分類結果

- **厳密ピン（MANIFEST・知識項目・input/ バイトコピー）**：大半のグループが該当。
  n11 系キットは自己完結のために相手の raw を `input/` へ byte-copy して
  MANIFEST で固定しており、これらは意図的なピンであるため削除対象外。
- **スクリプト必須入力**：厳密ピンでないコピーの多くは、再検証スクリプトが
  その正確なパス（または f-string 構築パス `bit{bit}.lf.cert` 等）を
  必須入力として参照していた（例：`reverify_singlefile_bands_*`,
  `recompute_frontier_cost70e_receipts_*`, `build_cost78a_certificate_manifest_*`）。
  削除すると過去実験の再検証が壊れるため対象外とした。
- **win7 JSON ピン**：`class*-win7-certificates*.json` がファイル名で証明書を
  ピンしているもの（cost74b/cost75/cost71b の n11_s7_*.cert 群）は対象外。
- **artifact-manifest ピン**：proof-bundle.csv.gz の2コピー（20.4MB）は
  各ディレクトリの `artifact-manifest.json` / `trace-archive-manifest.json` が
  ピンしており対象外。

## 削除した1件

`n11-s2-5960-ms5-s7-reuse-20261113/output/class2-lane-cost76c-certificates/bit61-root-0000000001000080b002000001000000.cert`（1,083,833 bytes）

- 同内容の `n11_s7_0000000001000080b002000001000000.cert` が同居し
  SHA-256 (`91c69354…`) が完全一致する。
- win7 JSON がピンするのは n11_s7_ のほうであり、fold スクリプトも n11_s7_ を読む。
- bit61-root- 版への参照は repo 内にゼロ（rg で確認）。

## 残る219MB近い重複について

理論上の219MBのうち、参照を壊さずに消せるのは上記1件のみだった。
残りはすべて「重複」ではなく「ピンされた複写」（キットの自己完結性・
証明書のピンの一部）である。回収するには、ピン側の記録（MANIFEST/JSON）を
書き換えるか、キットの自己完結性を放棄する設計判断が必要であり、
履歴の書き換え（`git filter-repo` 等）は並行レーンと競合するため行わなかった。

なお `git rm` は作業ツリーと HEAD の内容を減らすが、`.git` パックは
履歴書き換えなしには小さくならない（本件は HEAD 内容で約1.0MBの削減）。

## 追補: pin-preserving consolidation（cost72b-certs 19ファイル）

スクリプトが直接パスで読むコピーについて、参照先を正本へ付け替えてから
重複を消す統合を実施した。

- 対象: `n11-s2-5960-ms5-s7-reuse-20261113/output/cost72b-certs/` の19ファイル
  （全て `class2-lane-cost72b-certificates/` に同一ベース名・同一バイトの正本が存在）。
- 参照は2ファイルのみだった: パイプライン生産スクリプト
  （`cost72b_cert_pipeline_20261115.sh`、historical な生成器であり再実行時に
  当該ディレクトリを再作成するため不変）と、receipts 再計算スクリプト
  （`recompute_frontier_cost72b_receipts_20261115.py` の `CERTS` 定数）。
- `CERTS` を正本ディレクトリへ付け替え（コメント付き1行変更）、
  スクリプトのステップ6（13証明書の md5/sha256/git-blob/行数照合）を
  正本に対して切り出して実行し、全照合が通過することを確認した
  （合計 636,225 rows 等の manifest 合計も一致）。
  なおスクリプト全体は上流チェーンのWindows改行問題で本変更箇所に
  到達せず失敗するが、これは変更前から存在する環境依存の失敗であり、
  本変更によるものではない（出力 JSON は復元済みで差分なし）。
- 削減: 19ファイル・約21.2MB（HEAD 内容ベース）。

残りのグループは引き続きピン/必須入力のままである（win7 JSON ピン、
MANIFEST 固定の input/ コピー、25回の同一実行記録、artifact-manifest 固定）。
これらを消すには歴史記録そのものの書き換えが必要であり、本方針では対象外とした。
