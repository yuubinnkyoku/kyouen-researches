---
id: K8470
title: n=10のuniform-2安全20点配置は存在しない（2実装DFSが一致、SATはINDET）
kind: computation
status: computed
topics: [maximum-safe, geometry, verification]
aliases: []
relations:
- type: extends
  target: K8459
  note: n=4..9のuniform-2排除に、独立したn=10の完全DFSを追加する。K8459自体のscopeはn=4..9のまま保持する。
- type: related
  target: K0029
  note: K_10の値を決定または変更するものではなく、各列2点という特定プロファイルだけを排除する。
- type: related
  target: K0143
  note: n=10の有限な列プロファイル結果であり、漸近的な2n−O(1)構成を否定しない。
artifacts:
- path: research/experiments/column-profile-safe-sets-n10-20270102/README.md
  role: source
  note: 事前登録cap・元結果・SAT timeout・独立再走の判定規則と結果。
- path: research/experiments/column-profile-safe-sets-n10-20270102/scripts/column_profile_n10.cpp
  role: solver
  note: 元の3次行列式と再帰DFSによる完全探索。
- path: research/experiments/column-profile-safe-sets-n10-20270102/scripts/independent_dfs_n10.cpp
  role: verifier
  note: 4×4 cofactor det4と明示stackの反復DFSによる独立再走。
- path: research/experiments/column-profile-safe-sets-n10-20270102/scripts/compare.py
  role: verifier
  note: n=4..9の校正とn=10の全比較、SAT timeoutのscope検査。
- path: research/experiments/column-profile-safe-sets-n10-20270102/output/dfs_n10.json
  role: data
  note: 元実装の272,741,220 pair trials、completed=true、safe=0。
- path: research/experiments/column-profile-safe-sets-n10-20270102/output/independent_dfs_n10.json
  role: data
  note: 独立実装も同一node数でcompleted=true、safe=0。
- path: research/experiments/column-profile-safe-sets-n10-20270102/output/verification.json
  role: data
  note: 46 checks、mismatches 0、independent_reproduced=true。
- path: research/experiments/column-profile-safe-sets-n10-20270102/output/sat_run_status.json
  role: data
  note: 両SAT backendのexit 124とCNF hashを保存するINDET記録。SAT verdictではない。
scope: "[0,9]^2で各列ちょうど2点を持ち、共円または共線する4点を含まない配置の有無。3点共線は禁止しない。元実装と独立実装の2つの完全DFSだけを根拠にする。K_10の値、n≥11、他の列プロファイル、SAT側の結論、漸近構成には主張しない。"
evidence: "3次行列式＋再帰DFSと、4×4 cofactor det4＋明示stack反復DFSが、n=4..9の校正全項目とn=10の54,441禁止四点組・340,569 trigger・272,741,220 pair trials・safe=0で一致。compare.pyは46 checks、mismatches 0。CaDiCaL/Glucoseはどちらも180秒でtimeoutし、SATは証拠に含めない。"
---

# n=10のuniform-2排除と独立再現

安全性は共円・共線4点の禁止で、3点共線は許可する。uniform-2は `[0,9]^2` の各列にちょうど2点を持つ配置である。

| 実装 | det4 / DFS | pair trials | safe | 停止 |
|---|---|---:|---:|---|
| 元実装 | 3次行列式 / 再帰DFS | 272,741,220 | 0 | complete（58.922316秒、cap 60秒） |
| 独立実装 | 4×4 cofactor / 明示stack反復DFS | 272,741,220 | 0 | complete（62.603306秒、cap 120秒） |

両実装とも禁止四点組54,441個、trigger 340,569個を生成した。独立実装は採用前にn=4..9で公開済みの禁止四点組数・trigger数・node数・safe数・停止理由を全て再現した。`scripts/compare.py` は **46 checks、mismatches 0、independent_reproduced=true** を記録する。

したがって **n=10にはuniform-2の安全な20点配置が存在しない**。K8459と合わせると、n=4..10でこの特定プロファイルは安全な2n点配置を持たない。これは `K_10` の値の決定でも更新でもなく、混合列プロファイルやn≥11には及ばない。

## SATはINDETのまま

独立SAT符号化は550変数・65,351節のCNFを生成し、2回のencodingでSHA-256 `08f3c32755c78dc4f3e15872d77f53853b297c3910829e990023c633093e1920` が一致した。しかしCaDiCaL 1.9.5とGlucose 4.2は、どちらもCNF作成後のsolveで外部timeout 180秒（exit 124）になった。`sat_run_status.json` はこの事実とlogの所在を保存し、`sat_results.json` のverdictは存在しない。**SATを不存在の追加証拠にも、timeoutを反例にもしていない。** 本項目の結論は上記の2つの完了したDFSだけに依存する。

## 統合メモ

originの別laneは、当方のK8459の公開が先であることを確認し、自身のT18-EXACT項目をK8461へ改番した。したがって既存のuniform-2項目はK8459を維持する。本項だけを暫定K8470とする。K8461〜K8463が長い統合検証中に次々と別laneへ割り当てられたため、衝突再発を避けて番号を空けている。統合時に再度衝突確認する。
