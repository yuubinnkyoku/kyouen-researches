---
id: K8167
title: 極大安全集合を前線3状態で圧縮するOR偶奇標的の厳密合成
kind: proposition
status: proved
topics: [residual-games, grundy, search-methods, strategy-length, verification]
aliases: []
relations:
- type: depends_on
  target: K8160
  note: 最大OR標的と勝敗証明の必要十分条件。
- type: related
  target: K8161
  note: 選択・積の分解木を要求しない前線幅による別の認識方法。
artifacts:
- path: research/experiments/frontier-maximal-family-or-20261231/README.md
  role: proof
  note: 前線遷移、パリティ到達、streaming法、分離族、先行研究。
- path: research/experiments/frontier-maximal-family-or-20261231/frontier.py
  role: verifier
  note: 禁止辺が完成する層の状態遷移と受理経路のOR合成。
- path: research/experiments/frontier-maximal-family-or-20261231/stream.py
  role: verifier
  note: 層のみ保持する前置部分の偶奇別和集合。
- path: research/experiments/frontier-maximal-family-or-20261231/audit.json
  role: data
  note: 既知凍結実残余と抽象連結族のマスク・終端個数。
- path: research/experiments/frontier-maximal-family-or-20261231/downset-audit.json
  role: data
  note: 全7774下方閉族、490818標的候補の独立完全照合。
- path: research/experiments/frontier-maximal-family-or-20261231/stream-audit.json
  role: data
  note: 前線層のみ版、398点抽象族。
- path: research/experiments/frontier-maximal-family-or-20261231/pn-timing.json
  role: data
  note: 凍結1255局面のsetup込みP/N実測は遅い。
- path: research/experiments/frontier-maximal-family-or-20261231/MANIFEST.sha256
  role: manifest
  note: 証明・再現コード・出力ハッシュ。
scope: 有限禁止辺族の全極大安全集合を暗黙に表現する。順序を供給し前線幅wとする。3^w層状態、固定幅で指数個終端を列挙しない。幅探索、bitset演算、予算超過、一般SG、11×11全盤勝敗は別。
evidence: 前線の全称不変式、DAGまたはstreamingでの偶奇別最大候補、全7774下方閉族の独立照合、99根1156子局面、398抽象点の独立終端個数漸化式。
---

処理済みで未完成禁止辺に接する点を前線とし、採用・不採用で完成辺による阻止済み・不採用未阻止の3値を持つ。新点の採否ごとに、その点が最後の点である禁止辺を全て検査する。欠落0なら違法、欠落1ならその点を阻止済みとする。点の最後の接辺完成後に前線から外し、未阻止不採用なら棄却。未来辺の全ての既処理端点は前線に残るため、各遷移だけで全極大安全集合の経路と1対1になる。幅wの各層3^w状態以下、各点につき2枝。各辺は一つの層でのみ検査、bitset演算と順序構築を除きO(3^w(n+m))検査。予算超過UNKNOWN。

前後偶奇到達をDAGで合成し、各採用枝が乗る偶奇bの終端経路があるかを判定する。そのラベルの和集合の補集合Z_bがK8160の最大候補。Z_b採用枝を禁止したDAGで逆偶奇が到達不能 iff 標的が成立する。全終端列挙不要。streaming版は状態毎に到達可能な偶奇とその各偶奇の前置部分の採用点和集合を保持して合流時にOR。終層で両和集合を得、禁止採用条件で再走する。過去層のDAGを保持しない。各層のレコードO(3^w)、レコード各O(n) bitのmask/count、順序・辺scheduleは別。既知のグラフ最大独立集合ZDD・frontier DPの新規性は主張しない。

200サイトの道に隣接間完全禁止pair、2隣接単点サイトを除く各サイトは独立双子2点。398抽象点、自然順幅3、極大集合2,543,432,067,485,486,280,797,899 に対して合計2,169層状態、streaming最大6レコード・全pass12,925回試行。各極大集合は選択サイト全点を含むため偶奇は二単点のOR。連結かつ誘導P4を含みK8161の単純和/結合木には収まらない例。幾何配置や実盤高速化ではない。

全7774下方閉族n≤5、490818候補、凍結99根+1156子の最大標的マスク一致。実盤由来で陽性36/827（全終端oracleと同じ）。自然順DAGの終端認識中央値約.43sに対し全終端oracle約.50sだが、P/N gate+fallbackは.578s対raw P/N .120sで遅い。標的認識と勝敗判定速度を混同しない。

[再現実験](../../experiments/frontier-maximal-family-or-20261231/README.md)
