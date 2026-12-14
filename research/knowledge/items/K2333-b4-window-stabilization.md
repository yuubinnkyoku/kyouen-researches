id: K2333
title: "命題（4ブロックleftoverの窓外延長[111,130]・per-m安定化onset m=100・107/m会計整合）: K2331（steps 1+2・1145zキット）と独立の実装系（3つ目のコードベース）による4ブロックcensus leftoverの再検証（C1-C6全会計MATCH・226+3+26分解・DZ q=0可視2・死亡法則146/146・傾き二分法まで全一致）の上で、1145zキットの窓[111,115]を[111,130]（20値）へ延長: E1新文法0・E2 80 clean immortal rayの1,600/1,600窓内メンバーが[1,110]フィットのアフィンスchemaと厳密一致（3 quasi rayは文法存在とper-m会計で検証・点毎schema検査はprefix異常のため対象外）・E2b schema退化0・E3 per-m 83×20。新事実: (1) per-m leftoverはm∈[100,130]の31連続値で厳密に83（m=95-99は84・最後のmortal死亡はm=99の後・max died_after=99）で、4ブロック側の安定化onsetはm=100（K2330の>=5側onset m=111より早い）;(2) 窓内dump 107/m＝83 leftover＋24六族（X_1,X_2,A_0-4,B_0-5,C_0-2,D_1-8,E_2・C_0=X_1重複除去）でK2330の107 4-block stable census schemaと完全整合;(3) immortal 83 rayは全て4-piece アフィンスchema・帰属80 new+3 k2313_only・傾き全偶数{8:1,10:4,12:5,14:12,16:15,18:22,20:24}で、うち24本が傾き20・真のat-cap ray（inc=20m厳密）はcanon [(0,0),(0,1),(1,2),(1,3)]・n=106の1本のみ;(4) 最大rayはcanon [(0,1),(1,2)]・inc=16m・108メンバーでk2313_only（全メンバーがK2313 4ブロックラダー点）。229 rayの傾きは全て偶数[8,34]で、146 mortalは全て>22..34（22:30・24:26・26:28・28:28・30:19・32:12・34:3）・観測最終生存m＝floor(-b/(a-20))が146/146厳密一致（K2331 step 2 D2/K2330 R5の第三独立実装による確認）。"
kind: proposition
status: computed
date: 2026-12-14
topics: [s0-parabola-moment-curve, residual-census, affine-m-rays, b4-leftover, census-stabilization, window-extension, independent-verification, at-cap-frontier]
aliases: [b4-window-130, b4-stabilization-onset-100, b4-107-reconciliation, b4-residual-1200z, immortal-rays-83]
relations:
  - type: extends
    target: K2331
    note: "同一標的（4ブロックleftover）の独立実装系（3つ目のコードベース）による再検証: census 26,954・dump 12,978・6族2,559・K2313 1,500・union 3,095（K2314 T6の3,097との2点差は両値記録）・leftover 10,419/255・DZ q=0可視2・226+3+26分解・死亡法則146/146・二分法が全一致。本項はK2331のC8窓[111,115]を[111,130]へ延長し、per-m安定化onset m=100・107/m会計・immortal census詳細を追加。"
  - type: extends
    target: K2330
    note: ">=5ブロック側の安定化（onset m=111）の4ブロック対応物: per-m leftoverはm∈[100,130]で厳密83（onset m=100・31連続値）。窓内dump 107/m＝83+24六族がK2330の107 4-block stable census schemaと完全整合（安定census＝83 immortal ray＋24証明済み六族状態）。"
  - type: related
    target: K2332
    note: "83 immortal rayはpush-chain文法を持ち、K2332のpush-chain族の全称証明はimmortality conjecture（傾き≤20=>全m生存）へのL3族化ルートの最初の1本。本項の窓延長はm=130までの観測であり全称主張ではない。"
  - type: related
    target: K2313
    note: "最大ray（canon [(0,1),(1,2)]・inc=16m・108メンバー）はk2313_only: 全メンバーがK2313 4ブロックラダー点。immortal 83中3本がk2313_only。"
  - type: related
    target: K2314
    note: "leftover 10,419/255の定義・6族被覆2,559を独立再現（C4/C6 MATCH）。"
  - type: related
    target: K2328
    note: "DZ q=0可視2メンバーの4ブロックleftover内位置（K2331が初確定）を独立実装で再確認。"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-b4-residual-1200z-20261214/scripts/b4_build.py
    role: verifier
    note: "census/dump/被覆のスクラッチ再構築+C1-C6検査（全MATCH・2回実行byte-identical・約2秒）。依存はpin済みpublished blob（0930z q20_extract/family_visibility・相対path import・anchor_ladders関数はverbatimコピー）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-b4-residual-1200z-20261214/scripts/b4_rays.py
    role: verifier
    note: "255グループのアフィンm-ray フィット・帰属・quasi/singleton分離（226+3+26・K2331 step 1と完全一致）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-b4-residual-1200z-20261214/scripts/b4_extend.py
    role: verifier
    note: "窓[111,130]検証E1-E4b・死亡146件のリストとcap予言照合（146/146厳密一致・K2331 step 2 D2の独立確認）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-b4-residual-1200z-20261214/README.md
    role: document
    note: "主張・エピステミック状態（全COMPUTED・全称主張なし・immortality conjectureは未証明ターゲット・11x11 UNKNOWN・verdicts不消費）・依存pin・再生手順。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-b4-residual-1200z-20261214/output/b4-digest.json
    role: output
    note: "会計digest（C1-C6・m別ヒストグラム・グループサイズ分布）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-b4-residual-1200z-20261214/output/b4-rays.json
    role: output
    note: "229 ray全件（canon・schema・inc・at_cap・holes・帰属）+29 sporadic。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-b4-residual-1200z-20261214/output/b4-extend.json
    role: output
    note: "窓[111,130]のE1-E4b結果・死亡146件（canon・inc・died_after・cap_death_m）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-b4-residual-1200z-20261214/output/b4-build-log.json
    role: output
    note: "b4_build.py実行ログ（C1-C6照合行）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-b4-residual-1200z-20261214/MANIFEST-sha256
    role: manifest
    note: "キット8ファイルのsha256と依存pin（0930z q20_extract de8329e2・family_visibility 7dd6ffac・anchor_ladders 1ade95ab）。b4-leftover.json（960KB）は再生可能のため非出版。"
