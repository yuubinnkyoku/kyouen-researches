---
id: K2553
title: "XCOUNT ピン除去バグの発見・修正と m=67 ワークロードセンサスの 361/361 構造和解 — E 側サフィックス表クラスカウンタの修正済み総計 3,213,690,216,312 が XR2 センサス（K2551）と完全一致"
kind: verification
status: verified
topics:
- curve-size-census
- counting-bound
- verification
- circle-lattice-points
aliases:
- pin-aware E-side suffix-table class counter
- census-to-structure aggregation with canonical t-structure labels
- crosscheck of the K2551 workload67 census at structure granularity
relations:
- type: verifies
  target: K2551
  note: 0145z レーンの XCOUNT（E 側サフィックス表クラスカウンタ）を修正し、K2551 workload67 センサス（12,570 割当・361 t-structure）と構造粒度で交叉検証した。361/361 構造で nAssigns・ enumerated×nAssigns が完全一致、総計 3,213,690,216,312・byK（k4 144,055,602,960 / k3 614,963,937,824 / k2 2,454,670,675,528）も一致。センサス側の構造内一様性（per-assignment 値は構造ごとに 1 種）も 361/361 で確認し、16 ゼロ割当（k3 L37x2 idx 5311–5318・k2 L41x2 idx 10102–10109）・all-t=1 アンカー（94,010,103,392 / 375,137,385,304 / 1,375,345,077,648）を検証
- type: related
  target: K2552
  note: K2552 は第 4 実装（クラス状態プロファイル計数）による検証。本項は第 5 の vantage として E 側全定義域計数（XCOUNT）をセンサスと構造粒度で和解させ、K2551 検査の vantage を 5 に拡大
- type: related
  target: K2550
  note: 0045z が commit 64250259 で出版した n=67..62 方向窓定数テーブル（n≤65 ドメイン不完全性の拡張表修正版）を、本エンジンの PRIM2（rmax=26・len²≤676 完全）から定数のみ再導出して 115/115 項目一致（NP 416/504/592/680/800・cutoff 205/265/305/362/410・全定数・N66 サブケース 279/394/569）。N65 サブケース数 865/1205/1721（nAssigns 96,554/172,775/295,949）・N64 全 k 2514/3507/4856（nAssigns 563,491/965,836/1,638,559）・N63 k4 5526（nAssigns 2,029,683）は本項の新規導出値（scripts/subcase_counts.js・output/subcase-counts.json）。N63 k3/k2 と N62 は導出環境のメモリ上限超過で未導出。依存チェーン 67→66→{65,64}→{63,62} の定数基盤の独立交叉検証
artifacts:
- path: research/experiments/circle-67-xcount-0145z-20261217/scripts/n67_precompute.js
  role: verifier
  note: XCOUNT エンジン本体（ピン除去修正済み・56.6KB）。XCHECK68/XCHECK69/RUNX68 回帰バッテリーと PROJ67 モードを含み、output/proj67.json を決定的に再生成する
- path: research/experiments/circle-67-xcount-0145z-20261217/output/proj67.json
  role: data
  note: 修正済み XCOUNT per-structure 表（361 サブケース・加重総計 3,213,690,216,312）
- path: research/experiments/circle-67-xcount-0145z-20261217/scripts/cross67.js
  role: verifier
  note: 依存なし集計・検証スクリプト。K2551 workload67.jsonl（JSON 配列 pretty / JSONL 両対応）を 361 t-structure に集計し正規ラベル（u/d/q は接尾辞直結、L{N} は L{N}x 形式、suffix=c+1）を導出、16 項目を検証して structure-table.json を出力。--proj67 で XCOUNT 表との 361 構造交叉検証（census-crosscheck.json）
- path: research/experiments/circle-67-xcount-0145z-20261217/output/structure-table.json
  role: data
  note: 361 構造表（k・label・nAssigns・perAssign・sum）。センサスから独立に再生成可能
- path: research/experiments/circle-67-xcount-0145z-20261217/output/census-crosscheck.json
  role: data
  note: 361/361 交叉検証サマリ（mismatch 0・両総計一致）
---

0145z レーンの XCOUNT（E 側サフィックス表クラスカウンタ、|E|=237 全定義域計数）に「t-structure のピン（固定方向）を列挙ドメインから除去しない」バグがあり、m=67 ワークロードの per-structure 表が K2551 センサスと総計で 1,608,880 だけ超過していた（旧 3,213,691,825,192 vs センサス 3,213,690,216,312）。

**機序**: ピンが F 側集合の要素として再利用される構成を数えていた。超過項は割当あたり T(l²) = #{F ⊆ dom\{v} : |F|=67, Σflo(F) ≤ BUD_k(67) − flo12(l²)} で、小さい l² では m=68-on-67 列挙数（k2 23,142 / k3 518 / k4 0）に等しい。n ≥ 68 では超過項 = m=n+1 列挙が予算補題 P で 0 になるため不可視だった。n=67 は m=n+1 が初めて予算排除されない盤面。多ピン（c ≥ 2）構造は追加項 0（数値検証済み）。影響は単一ピン c=1 構造 23 個（k2 12・k3 11）。

**修正**: xcount のクラスマップ構築後にピンクラスの mult を減算。csize・req は不変（threshold = TOT − B + Σflo(c²l²) で flo(l²) が打消し、|E|=237 も不変、代数確認済み）。

**検証**: 修正後 XCOUNT は XCHECK68 94/94・XCHECK69 26/26（出版値完全再現）・RUNX68 9/9 を維持（ピン除去は n ≤ 68 では値を変えない）。修正表 vs センサス集計で 361/361 完全一致・総計一致・決定的（タイムスタンプ除き 3 回 byte-identical）。前回のグラインド 15/15 交叉検証は有効だが完了 13 サブケースが k4/多ピン領域で弁別力がなかった。

11×11 空盤の勝敗は UNKNOWN のまま（本項は計数整合性のみ、verdicts 不消費）。XCOUNT エンジン本体は `scripts/n67_precompute.js` として本 kit に含む（`output/proj67.json` がその成果物）。
