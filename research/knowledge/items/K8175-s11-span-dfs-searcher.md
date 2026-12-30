---
id: K8175
title: "s_11 8/9石決定に使えるD4-span簡約と較正済み全探索器（k < s_{n-1}に対するspan modeの完全性・較正ラダー・11x11 k=8の実測）"
kind: method
status: computed
topics: [maximal-safe, search-methods, geometry]
aliases: []
relations:
- type: depends_on
  target: K0312
  note: "8<=s_11<=10 の現行値（6/7石全域排除）と本課題の前提"
- type: depends_on
  target: K0320
  note: "10石極大 witness（陽性対照として独立検証器で再検証 PASS）"
- type: depends_on
  target: K0034
  note: "s_10=10 が span mode の妥当性条件 k < s_{n-1} の前提（11x11 k=8/9 は両方満たす）"
- type: depends_on
  target: K0057
  note: "禁止四点組 census F_8..F_11（曲線テーブルの検証ゲートとして全一致）"
artifacts:
- path: research/experiments/saturation-s11-dfs-20261229/README.md
  role: source
  note: "D4-span簡約の完全性証明・探索器の意味論（cnt=石数-1・coverCnt=O(1)安全判定・doomed2）・較正結果・11x11実測と誠実な未決着status"
- path: research/experiments/saturation-s11-dfs-20261229/scripts/search.js
  role: solver
  note: "全探索器（span/rep 両mode・f==1 doomed2枝刈り・f==2 doomed-anchor制限・証人発見時の独立全再検査・レベル統計）"
- path: research/experiments/saturation-s11-dfs-20261229/scripts/build_curves.py
  role: source
  note: "円/直線曲線テーブル生成（整数正規形キー・F_nゲート）"
- path: research/experiments/saturation-s11-dfs-20261229/output/calibration.txt
  role: data
  note: "較正ラダー（rep: 5x5 k4 UNSAT/k5 SAT・6x6 k5 UNSAT/k6 SAT・7x7 k6 UNSAT/k7 SAT・span: (5,3)(6,4)(7,5)(8,6) UNSAT）と census ゲート"
- path: research/experiments/saturation-s11-dfs-20261229/output/probe-11-8-span.txt
  role: data
  note: "11x11 k=8 span 実測（~2.4-3.9k nodes/s・第2石=1部分木のみで100秒超・f2Restrict=0）"
- path: research/experiments/saturation-s11-dfs-20261229/scripts/run_chunks.js
  role: solver
  note: "適応的チャンクgrindランナー（v2 search.js と組み合わせる。タイムアウト時にプレフィックスを1石ずつ深めて分割、最深チャンクはTLE倍増再試行、進捗JSONLが唯一のセッション間状態）。カバレージ判定: DONE自身 or DONE祖先 or (TIMEOUTかつ全子チャンク完了)。8x6 spanでend-to-end検証済み"
---


> **改番記録 (2026-12-30, 1514z long-term lane)**: 本項目は 2026-12-29T20:41:07Z (commit e386514a) に
> K8071 として出版されたが、K8071-caps-w4-b22window（先出版 2026-12-29T20:37:30Z, commit ec60c429）との
> ID 重複が 2026-12-30 の items ID 監査（K8000-K8169 全番号 code-search sweep）で発見されたため、
> repo 規約（後出版の再採番）により K8071 -> K8166 に改番した。数学的・技術的内容は無変更。
> 今後 K8071 は caps-w4-b22window を指す。実験キット内スナップショット
> research/experiments/saturation-s11-dfs-20261229/K8071.md と当時のログ
> （同 log.md・2026-12-29-s11-dfs-searcher-takeover-stake.md）は出版時の一次資料として不改変。

> **改番記録 (2026-12-30, 1640z fast lane, 第2回)**: 上記 K8071 -> K8166 改番 (2026-12-30T15:53:55Z, commit 91f9998e) の時点で
> K8166-caps-bt4-closedforms（先出版 2026-12-30T15:30:54Z, commit 3a7b1321）が既に存在しており ID 重複が残っていたことが
> 2026-12-30 の ID 監査で確認されたため、repo 規約（後出版の再採番）により K8166 -> K8173 に改番した。
> 数学的・技術的内容は無変更。今後 K8166 は caps-bt4-closedforms を指す。

> **改番記録 (2026-12-30, 1650z fast lane, 第3回)**: 上記 K8166 -> K8173 改番 (2026-12-30T16:43:30Z, commit 2a6094f2) の時点で
> K8173-one-point-polynomial-deformation（先出版 2026-12-30T16:31:59Z, commit 5b26df7e）が既に存在しており ID 重複が残っていたことが
> 確認されたため、repo 規約（後出版の再採番）により K8173 -> K8175 に改番した。数学的・技術的内容は無変更。
> 今後 K8173 は one-point-polynomial-deformation を指す。


## 主張（method, computed）

1. **D4-span簡約（span mode）の完全性**: n×n盤・q=4標準共円で k < s_{n-1} を満たす k に対し、
   「row-major最小添字の石が row 0 の x <= floor((n-1)/2)・他の石は添字が根より大・row n-1 に石が存在」
   という形への列挙は「k石極大安全配置は存在するか」をD4対称性を除いて完全に被覆する。
   証明は実験README（両方向span <= n-2なら(n-1)×(n-1)窓に収まり s_{n-1} > k と矛盾 → ある方向のspanが
   n-1 → 回転で縦方向 → 左右反転で根のx <= floor((n-1)/2)）。11x11では k=8, k=9 とも s_10=10 > k で有効。
2. **較正済み全探索器**: 上の簡約と rep mode（D4代表点を根とする完全列挙）を実装した探索器が、
   既刊の精確値 s_5=5, s_6=6, s_7=7 を両側（k=s_n-1 で UNSAT・k=s_n で SAT・証人は独立再検査で確認）で
   再現し、span mode は妥当な対 (5,3),(6,4),(7,5),(8,6) で全て UNSAT を再現、
   11x11 10石 witness (K0320) を陽性対照として再検証した。census ゲート F_8=14,564 / F_9=29,152 /
   F_10=54,441 / F_11=95,670 全一致。
3. **11x11 k=8 の実測（bounded observation・未決着）**: スループット ~2.4k-3.9k dfs nodes/s、
   (root=0, 第2石=1) の単一部分木が100秒超、レベル別分岐 L4→L5 ~81 / L5→L6 ~52 / L6→L7 ~30、
   f==2 doomed-anchor 制限は11x11では一度も発火しない（6石時点で全未被覆点が既に2石曲線を持つ）。
   外挿: 6根完全走査は O(10^9..10^10) nodes ≈ 10-40 core-hours。単一セッションでは決着せず、
   chunk=(root, 第2石) 単位の進捗永続化による複数セッション分割実行が現実的。
4. **(2026-12-29 第2ワークブロック) チャンクgrind基盤の実装と検証**: search.js を
   makeSearcher/runChunk（プレフィックスフィルタ s1..s5）にリファクタし、適応的
   チャンクランナー run_chunks.js を実装した。較正ラダー（rep 5x5 k4/k5・6x6 k5/k6・
   7x7 k6、span (5,3)(6,4)(7,5)(8,6)）は v2 でも node 数完全一致。
   5x5 k5 rep の全144 (root,s1) チャンクの witness 合計が非制約実行と一致（プレフィックス
   完全性）。8x6 span（既知 UNSAT 2101710 nodes）をチャンクgrindで完走（単発・
   予算切れ再開・ルート分割の全経路で ALL-ROOTS-DONE・witness 0・進捗JSONLから被覆判定）。
   11x11 k=8 grind を roots 0-2 / 3-5 の2プロセスで起動し、進捗JSONLを repo に
   commit してセッションをまたいで継続する。s_11 の値の主張は全根カバーまで行わない。

## エピステミックstatus

- s_11 の値は本項では一切主張しない（8<=s_11<=10 のまま）。
- PARTIAL-TIMEOUT 付きの実行は不完成を意味し、不在・非存在の主張に使わない（READMEのverdict行規約）。
- 開発中に発見・修正した4件のバグ（pair-scan cnt の1ずれ・inS設定前のイベントループ・unsafe巻き戻しの
  副作用漏れ・rep modeの根の再配置）はREADMEに記録済み。最終版は全状態不変量検査（毎配置後に
  cnt/coverCnt/cnt2count/unc/nDoomed2 をゼロから再計算）を 5x5 k=5 rep 完走で通過。
- env-reset により作業ツリーを一度喪失したが、再構築版は較正3件のノード数を完全再現
  （calibration.txt の post-reset rebuild check 参照）。
