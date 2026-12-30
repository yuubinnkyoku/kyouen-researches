---
id: K8127
title: 円弧交差禁止ゲームの共有円周gap DPによるO(n³)厳密SG
kind: proposition
status: proved
topics: [residual-games, grundy, search-methods, verification]
aliases: []
relations:
- type: related
  target: K8064
  note: 円弧を選択した後の補空間は線形区間の比較半順序を持つ。
- type: related
  target: K8126
  note: 全初手で局所比較可能性が成立する抽象族の共有DP。
- type: related
  target: K8124
  note: 奇閉路族では危険度鎖幅nだが円周gap DPは多項式。
artifacts:
- path: research/experiments/local-comparability-circular-gap-20261230/README.md
  role: proof
  note: 円周gapの厳密分割、計算量、奇閉路の反例族。
- path: research/experiments/local-comparability-circular-gap-20261230/verify.py
  role: verifier
  note: 独立交差判定と原始mex、円周gap監査。
- path: research/experiments/local-comparability-circular-gap-20261230/audit.json
  role: data
  note: 円弧400例と奇閉路族の有限検証。
- path: research/experiments/local-comparability-circular-gap-20261230/integration.txt
  role: data
  note: 親の証明監査・再実行。
- path: research/experiments/local-comparability-circular-gap-20261230/MANIFEST.sha256
  role: manifest
  note: 成果物の内容ハッシュ。
scope: 検証済み円弧表現のある抽象pair-only通常プレイ禁止グラフ。接点も禁止、点円弧を許し全円弧は別処理。円弧表現探索、格子実現、実盤適用率・11×11全盤勝敗は未証明。
evidence: 円周gapの長さ帰納と独立和、奇閉路の比較可能性不能の全称証明。400ランダムproper円弧例4137合法状態5644遷移のraw SG監査、n≤17奇閉路全合法状態監査、n61は独立計数と漸化式の照合。親再実行JSON byte一致。
---

既知のNode Kaylesの円弧グラフO(n³)解法（Bodlaender・Kratsch, [Kayles and Nimbers](https://www.sciencedirect.com/science/article/pii/S0196677402912150), J. Algorithms 43, 2002, 106–119）を本repoの残余ゲームに対応させた独立再現であり、一般グラフの新規計算量定理ではない。

閉円弧の交差を禁止pairとする。端点a,bの間の開いた有向円周gapに厳密に含まれる円弧ゲームのG(a,b)を保持する（a=bはその点を除く一周）。選択円弧[l,r]の後はG(a,l)とG(r,b)の独立和。両gapは厳密に短いので mex(G(a,l) xor G(r,b)) を長さ昇順に評価する。全根子はG(r,l)、全円弧がある場合その子は0。端点O(n)につき表O(n²)、各セルO(n)時間、根と全初手をO(n³)時間/O(n²)空間で計算できる。既選択円弧間のgapのxorも同様。

奇数n≥5の禁止閉路は根に安全比較半順序を持たない（最大鎖floor(n/2)、反鎖最大2、鎖長rankによる分割でn点を覆えない）。にもかかわらず円弧表現を持ち局所区間DPで解ける。n61では合法集合5,600,748,293,801対gap表14,884セル、SG=1。これは抽象族の状態数対表サイズであって、一般のアルゴリズムに対する下界でも格子実現でもない。

[証明・再現](../../experiments/local-comparability-circular-gap-20261230/README.md)
