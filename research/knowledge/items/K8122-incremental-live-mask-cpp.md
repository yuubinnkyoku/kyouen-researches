---
id: K8122
title: 合法候補maskのmemo miss時増分更新によるC++強配列探索の高速化
kind: computation
status: computed
topics: [residual-games, search-methods, verification, statistics]
aliases: []
relations:
- type: extends
  target: K8120
  note: 増分合法候補単独のC++同一探索経路での実時間比較。
- type: related
  target: K8117
  note: 強配列Solve::win(use=0)を固定blobから無変更で使用。
artifacts:
- path: research/experiments/incremental-live-mask-cpp-20261230/README.md
  role: proof
  note: 更新式、memo hit時の遅延、同一条件計時。
- path: research/experiments/incremental-live-mask-cpp-20261230/compare.cpp
  role: verifier
  note: 全合法状態SG、候補、4方式Boolean配列照合と計時。
- path: research/experiments/incremental-live-mask-cpp-20261230/work.py
  role: verifier
  note: 独立全要求順序一致と演算数。
- path: research/experiments/incremental-live-mask-cpp-20261230/verify.sh
  role: verifier
  note: 入力5blobを照合しO2・UBSan再実行。
- path: research/experiments/incremental-live-mask-cpp-20261230/audit.txt
  role: data
  note: 初回有限監査・計時。
- path: research/experiments/incremental-live-mask-cpp-20261230/repeat.txt
  role: data
  note: 別プロセス独立再計時。
- path: research/experiments/incremental-live-mask-cpp-20261230/replay.txt
  role: data
  note: 親による独立統合再実行。
- path: research/experiments/incremental-live-mask-cpp-20261230/work.txt
  role: data
  note: 候補検査・高rank辺走査回数。
- path: research/experiments/incremental-live-mask-cpp-20261230/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ。
scope: 凍結late11実終盤27盤、単一word、通常プレイ昇順Boolean短絡・同一占有配列memo。計時は同一共有cloud上の有限観測。
evidence: 全6367合法局面および20285合法遷移で独立raw mex・live集合一致。4方式の全Boolean memo一致、独立3回O2とUBSan。Python全要求順序・演算数再現。
---

K8120の正確な増分式により、親のlive mask Aから追加b後のlive集合はAの部分集合であり、b・pair[b]・bに接するhigher edgeの単点残余を除くだけで得られる。占有sのみから一意なので、memoの照合を更新より先に置ける。hitなら更新せず返却、missのときだけliveを計算し昇順に列挙。各スタックframeで追加O(1) word、memo key/cacheサイズは変えない。これは展開数を減らす方式でなく、同一合法子列の生成費用を減らす方式。

K8117の元のSolve::win(use=0)、gate分岐除去版、eager増分、lazy増分の4方式を同一凍結入力・新規配列・同一着手順序で比較。全6367合法局面・20285合法遷移のliveとSG、各方式の全Boolean memo配列・勝敗・展開数一致。独立Pythonで全要求順序も一致。最大suite根→全子では展開2969/要求5347のまま、候補ビット走査25327→5198、高rank辺走査28497→13039、eager更新5338→lazy2960。

O2で3 suite×3 queryの全9セル、3回ともlazyが元の強配列より速い。最大suite根→全子paired中央値は2.336/2.292/2.200倍（初回173.160→71.175µs、親再実行159.463→72.582µs）。1観測4batch・全24順序×4・ fresh per-case memo、計時は初期化/破棄込み、ハードウェアcache/温度非制御。UBSanも全監査通過。実機・全盤・大規模多word状態での速度、容量gateとの併用、漸近的探索量改善は未実証。共有ソルバー採用は保留。

[再現比較](../../experiments/incremental-live-mask-cpp-20261230/README.md)
