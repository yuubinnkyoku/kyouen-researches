---
id: K8035
title: 反偶奇終端の下方閉集合と単調UNSAT核による厳密勝敗証明圧縮
kind: proposition
status: proved
topics: [residual-games, grundy, search-methods, strategy-length, verification]
aliases: []
relations:
- type: related
  target: K0291
  note: 終局偶奇一様性が破れる場合にも例外偶奇の終端のみを用いて厳密勝敗を求める
- type: related
  target: K1899
  note: 最大層骨格の位相幾何ではなく反偶奇極大層の下方閉集合による勝敗探索
- type: related
  target: K0632
  note: 終局長分布計数とは異なり個々の反偶奇終端と単調不可能証明で探索を刈る
- type: related
  target: K8032
  note: 全極大面の交叉DPと異なり片偶奇極大面だけを必要とし交叉状態圧縮を仮定しない
artifacts:
- path: research/experiments/terminal-parity-exception-certificates-20261229/README.md
  role: proof
  note: 絶対勝者の定数出口再帰、射影SATと単調UNSAT核、指数分離族
- path: research/experiments/terminal-parity-exception-certificates-20261229/scripts/verify.py
  role: verifier
  note: 直接mex・短絡勝敗・例外終端検出・独立11×11幾何生成と有限照合
- path: research/experiments/terminal-parity-exception-certificates-20261229/output/audit.json
  role: data
  note: 160小盤・12実格子後期残余の状態数と実測
- path: research/experiments/terminal-parity-exception-certificates-20261229/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ
scope: "有限下方閉禁止ゲームの通常プレイ勝敗判定。任意rank。例外偶奇の極大安全集合の完全列挙又は個別UNSAT証明を必要とする。"
evidence: "終端偶奇の絶対勝者再帰、CNF射影の同値、単調核の全称証明。独立有限監査; SATバックエンドの実速度は未測定。"
---

終端偶奇pを背景勝者とし、反偶奇極大安全集合のみの下方閉集合Dを求める。D外の任意安全状態は絶対勝者pが確定し、D内だけの再帰で元ゲームの勝敗を厳密決定できる。例外終端の完全列挙は安全・極大性・偶奇のCNF射影と最終UNSAT証明で行え、局所UNSATの仮定核は全安全上位集合の背景勝者を一括証明する。例外集合が稀なら小核や全ファセット列挙に依存しない指数圧縮が可能。

11×11の全95,670禁止四点を独立生成し、指定6局面から各2個の後期残余（合法候補6〜16点）を抽出した。12例の直接勝敗945状態に対し、良い背景偶奇を事後選択した例外再帰は646状態（定数出口含む）。ただし有限監査の全安全状態による例外検出費用は別で大きく、端から端までの速度改善は未実証。標準空盤は未解決。

[証明・監査](../../experiments/terminal-parity-exception-certificates-20261229/README.md)
