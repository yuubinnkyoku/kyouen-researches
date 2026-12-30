---
id: K8131
title: 容量付き資源木の境界履歴と残余負荷による混合rank厳密SG DP
kind: proposition
status: proved
topics: [residual-games, grundy, search-methods, verification]
aliases: []
relations:
- type: related
  target: K8120
  note: 容量制約に基づく終局parityではなく各手のSGを計算する。
- type: related
  target: K8107
  note: 資源木上の境界で分解し、選択済みfootprintによる負荷を保持する。
- type: related
  target: K8082
  note: 全体の安全比較半順序が存在しない連結混合rank例を含む。
artifacts:
- path: research/experiments/capacity-tree-boundary-load-20261230/README.md
  role: proof
  note: 木の境界履歴上界、再帰、混合rank族、適用範囲と比較。
- path: research/experiments/capacity-tree-boundary-load-20261230/verify.py
  role: verifier
  note: 原始禁止辺mex、証明書再展開、独立長さ漸化式。
- path: research/experiments/capacity-tree-boundary-load-20261230/audit.json
  role: data
  note: 実盤と小clutterおよびランダム資源木の有限監査。
- path: research/experiments/capacity-tree-boundary-load-20261230/strict_witness.py
  role: verifier
  note: 連結混合rankで全体の比較可能性がない例の全検証。
- path: research/experiments/capacity-tree-boundary-load-20261230/strict-witness.txt
  role: data
  note: 51合法状態と720順序の照合結果。
- path: research/experiments/capacity-tree-boundary-load-20261230/ADDENDUM.md
  role: proof
  note: 同一負荷ベクトルを持つ履歴の統合。
- path: research/experiments/capacity-tree-boundary-load-20261230/load_profile.py
  role: verifier
  note: 負荷のみのDPと独立長さ漸化式、raw SG比較。
- path: research/experiments/capacity-tree-boundary-load-20261230/load-profile.txt
  role: data
  note: Y族と認識済み実盤根のキー数。
- path: research/experiments/capacity-tree-boundary-load-20261230/integration.txt
  role: data
  note: 親の独立再実行と証明監査。
- path: research/experiments/capacity-tree-boundary-load-20261230/MANIFEST.sha256
  role: manifest
  note: 成果物のSHA-256。
scope: 通常プレイ禁止clutterが正容量の木サイト上の連結footprint単位消費で表現され、各footprintは初期容量1サイトを含む場合。表現が与えられた時の固定葉数L・最大容量cのXP。表現認識時間、格子実現、一般FPT、既存探索より高速、11×11全盤勝敗は主張しない。
evidence: 境界飽和点と木の葉数による全称証明、負荷のみの厳密漸化式。7020小clutter候補中1479根認識、23305合法状態を独立照合。実27+36盤の全12802状態に十分条件を検査し確定出力一致。300ランダム木2923状態、別の混合rank150木45512状態、連結混合rank51状態。Y族t20のSGは独立長さDPと一致し、全合法集合数は別の計数漸化式による。
---

Mサイトの資源木に容量を与え、n着手は連結footprintの各サイトを1消費する。各着手が必ず初期容量1サイトを含むという条件により、既に選んだ着手は再び候補にならない。飽和サイトを切ると未飽和領域Rは独立和。Rで必要な履歴Zは選択済みかつRと交わる着手のみ。どのZのfootprintもR外の飽和unitまで連結しているから境界飽和サイトを経由する。境界の外側成分はそれぞれ元の木の異なる葉を含み、境界個数≤L、各境界負荷≤cゆえ|Z|≤Lc。R自体は高々L個の端点で一意。従ってキー数上界は (Σ_{i=1}^{min(L,M)} binom(M,i))·(Σ_{j=0}^{min(Lc,n)} binom(n,j))。新着手で少なくとも1サイトが飽和し、領域サイズが厳密に減少。子成分SGをxorしmexを取る。

履歴集合Zをその誘導するR内の非零負荷ベクトルで置換しても同じ着手集合、同じ子残余負荷を持つため厳密SGが保存される。Rのみのキーでは反例がある。連結8着手の混合rank例は安全pairの誘導netにより根全体の推移的向き付けが存在しないが本DPでSG=2。

抽象Y族（L=3,c=2）t20、177着手・8000最小三項禁止辺、合法集合数約2.66×10^23に対し履歴36351キー、負荷11152キー、SG=1。合法集合数は独立計数であり全列挙比較はt≤3のみ、SGはt20まで独立長さ漸化式で照合。実標本の十分条件は根4/63のみ認識、live≥6も265/1119と193/1030。認識根のprimal成分memoは2対3、25対46で本方式の方が多く、小Yでも同様。指数的な合法集合数に対する多項式上界は証明したが既存ソルバーより高速とは言えない。

[証明・再現](../../experiments/capacity-tree-boundary-load-20261230/README.md)・[負荷統合](../../experiments/capacity-tree-boundary-load-20261230/ADDENDUM.md)
