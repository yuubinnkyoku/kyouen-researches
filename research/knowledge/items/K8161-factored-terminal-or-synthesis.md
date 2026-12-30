---
id: K8161
title: 選択積の終端分解木から最大ORピボットを合成する三パス法
kind: proposition
status: proved
topics: [residual-games, grundy, search-methods, strategy-length, verification]
aliases: []
relations:
- type: depends_on
  target: K8160
  note: OR偶奇標的の最大候補とP/N判定。全終端列挙を分解木評価へ置換。
- type: related
  target: K8158
  note: 別形式の証明認識。非クリーク標的を含む。
artifacts:
- path: research/experiments/terminal-parity-or-factored-20261230/README.md
  role: proof
  note: inside/outside偶奇伝播、回避判定、先行研究と限界。
- path: research/experiments/terminal-parity-or-factored-20261230/cotree.py
  role: verifier
  note: 供給済み分解木、上限付きprime葉の認識。
- path: research/experiments/terminal-parity-or-factored-20261230/verify.py
  role: verifier
  note: 全小グラフ、混合小clutter、実凍結局面。
- path: research/experiments/terminal-parity-or-factored-20261230/audit.json
  role: data
  note: 最大候補マスクまで独立列挙照合。
- path: research/experiments/terminal-parity-or-factored-20261230/supplement.json
  role: data
  note: 単なる全盤葉列挙を除くカットオフ感度。
- path: research/experiments/terminal-parity-or-factored-20261230/separation.md
  role: proof
  note: C5完全join C7の全clique標的との差。
- path: research/experiments/terminal-parity-or-factored-20261230/separation.json
  role: data
  note: 各bの全4096候補を監査、clique0。
- path: research/experiments/terminal-parity-or-factored-20261230/MANIFEST.sha256
  role: manifest
  note: 入出力ハッシュ。
scope: 選択（和）／互いに素なラベル上の積による終端族の供給済み木、葉は明示終端族。分解構築の費用とprime葉列挙は別。カットオフ超過UNKNOWN。一般SG高速化、一般clutterの完全多項式認識、11×11実盤勝敗はなし。
evidence: 三パス証明・全1100単純グラフn≤5・1000混合・凍結実1255局面、分離族と親の独立C5/C7全終端検査、byte一致再現。
---

全終端族Fを互いに素なラベルの積および選択で表す木が与えられたとする。全ノードの到達終端偶奇集合Pを二値の和又はXOR畳込みで上昇計算。根に必要偶奇bを配り、各ノードでPと共通部分し、選択は両子へ同じ要求、積は相手の到達偶奇PとのXOR畳込みを子へ伝える。葉の許容終端に現れる頂点を全てmarkすると、根の偶奇b終端に出る全頂点の和集合を得る。従って未mark点Z*が最大候補。次に葉でZ*を避ける終端のみを許した二値上昇計算をし、根で逆偶奇1−bが不可能なら成功。この操作は削除後の新しい極大集合を再計算しない。両bについて木・葉の入出力長（頂点incidence込み）に線形。分解木構築費やprime葉の指数列挙を含まない。

禁止辺の共起グラフが非連結なら積、禁止pairの補グラフが非連結なら選択。既知cographのcotree・通常のmodular decompositionは先行研究であり新規性は主張しない。独立した二部分が共に終端偶奇混在なら、それぞれの頂点は他部分の偶奇を変えることで任意偶奇の終端に含められるのでOR標的は不可能。片側だけ混在なら固定側の偶奇でbを反転した同じ問題。独立和のSGには既知XORも使えることに注意。

完全join C5∨C7では終端がそれぞれ一方の周期の極大独立集合、サイズ2または3。b=0の最大Z*はC7、b=1はC5。各周期の任意の辺を避ける極大独立集合があるので、両bで全clique支持は不可能（どのサイズでも）。抽象12点の分離証人、全4096候補ずつの監査で有効71/11、clique0/0。4群の完全joinに101個の独立K2を足す族では208点・2^103終端に対し供給済み木411ノード、葉206終端・208incidence、両方向の計算で高々2055ノード訪問。既知SG分解より高速という意味ではない。

凍結実99根＋1156子でprime葉cap4は陽性7/370、うちn>4で分解が必要だった陽性6/86、cap8では30/717のうちn>8は0/8。cap10の34/795はn>10が0/2にすぎない。全終端oracle36/827。既存局面の広い認識は主に小葉列挙で、実盤速度改善なし。

[再現実験](../../experiments/terminal-parity-or-factored-20261230/README.md)
