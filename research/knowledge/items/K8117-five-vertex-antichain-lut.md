---
id: K8117
title: 五頂点以下の全ラベル付き反鎖SG表と残余正規化gateの有限比較
kind: computation
status: computed
topics: [residual-games, grundy, search-methods, verification, statistics]
aliases: []
relations:
- type: verifies
  target: K0227
  note: 残余同型の有限gate一致を全eligible状態で確認。
- type: related
  target: K8045
  note: 凍結同一入力で強配列探索とpackedとの比較。
artifacts:
- path: research/experiments/five-active-core-calibration-20261230/README.md
  role: proof
  note: 活性支持圧縮、孤立偶奇、順序保存と同型化比較。
- path: research/experiments/five-active-core-calibration-20261230/verify.py
  role: verifier
  note: Python反復比較・全gate同型監査。
- path: research/experiments/five-active-core-calibration-20261230/lut/README.md
  role: proof
  note: 全反鎖の列挙と事前計算lookup。
- path: research/experiments/five-active-core-calibration-20261230/lut/bench.cpp
  role: verifier
  note: 全7021表値を独立mex照合、実盤C++強配列との比較。
- path: research/experiments/five-active-core-calibration-20261230/lut/result.txt
  role: data
  note: O2とUBSan有限監査と計時。
- path: research/experiments/five-active-core-calibration-20261230/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ。
scope: 凍結late11実終盤27盤、活性支持または合法候補数≤5で使用する小表。単点禁手除去済み最小禁止集合。
evidence: 反鎖列挙の完全性、SGの残余再ラベル不変性。全7021表値、全6367局面、各5297/5248gate値、根と全子一致。C++速度は有限観測。
---

元の残余禁手を単点死点除去・包含最小化し、活性支持を順序保存圧縮、孤立合法点の偶奇をxorする。27盤でPython raw 6367展開、順序保存core共有1432展開344キー、全置換同型1146展開68キー（全5297 eligible状態一致）。完全同型化は順序保存より遅く、展開削減と時間改善を区別する。

5点以下の禁止辺mask eを32bitキーのbit eで表し、rank≥2の全反鎖を列挙する。n=0..5の個数1,1,2,9,114,6894、全7021値を事前計算したSG表で置換や小ゲーム再帰なしにlookup可能。全表値を独立incident mex照合。C++では全6367合法状態・活性支持gate5297・合法候補gate5248を確認。大suite根のcall数1743→844/858、全子2960→1590/1622。ただし正規化費用込みでは全6セルで両LUTが強配列探索より遅い（O2最大suite根: 強配列116µs、候補gate135µs、packed761µs。表生成約2.18ms別）。全盤高速化未実証、採用なし。増分正規化済み残余との結合は未検証。

[証明・有限再現・C++実測](../../experiments/five-active-core-calibration-20261230/README.md)
