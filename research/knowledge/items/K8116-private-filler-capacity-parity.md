---
id: K8116
title: 私有補充点付き容量分割の多項式認識による通常プレイSG確定
kind: proposition
status: proved
topics: [residual-games, grundy, search-methods, strategy-length, verification]
aliases: []
relations:
- type: related
  target: K8035
  note: 終端偶奇証明を極大集合列挙なしの十分な局所構造で与える。
- type: related
  target: K8028
  note: マトロイドに限らず複数ブロック横断禁手を許す。
artifacts:
- path: research/experiments/private-filler-capacity-20261230/README.md
  role: proof
  note: 私有補充点・容量分割の必要十分認識とSG帰納。
- path: research/experiments/private-filler-capacity-20261230/verify.py
  role: verifier
  note: 容量1認識の監査。
- path: research/experiments/private-filler-capacity-20261230/verify-cap.py
  role: verifier
  note: 任意容量認識と独立raw SG。
- path: research/experiments/private-filler-capacity-20261230/output-cap.txt
  role: data
  note: 27実終盤全6367局面。
- path: research/experiments/private-filler-capacity-20261230/synthetic-cap.txt
  role: data
  note: 抽象容量1,2,3の3374安全状態全認証。
- path: research/experiments/private-filler-capacity-20261230/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ。
scope: 有限単点追加通常プレイ、明示的な最小禁止集合族。私有補充点のある容量ブロックへの分割。十分条件であり全終端等長族の完全分類ではない。
evidence: 容量上界と未充足ブロックの私有合法補充、認識完全性の証明。全6367実盤・3374抽象安全局面に対し独立raw mex照合。
---

残余禁止集合を単点除去・包含最小化した後、各ブロックBの容量rに対し全(r+1)部分集合が禁止辺で、B内の同rank禁止辺のみに接する私有点を少なくともr個含むとする。ブロックをまたぐ非私有点同士の禁止辺は任意。未充足Bには未選択の私有点が必ず残り合法なので、どの終端も各Bを丁度r点満たす。従って任意合法SのSGは(sum r−|S|) mod2。全着手が勝敗上同等となる。

各頂点の単一rank接続辺の合併から候補Bを得、内部辺数がC(|B|,r+1)か検査し、同一Bの私有点数≥rと互いに素な全域被覆を検査する。明示禁止辺サイズの多項式。既にこの構造を持つ場合は内部全辺から全候補が見つかり、外点を含む偽候補は私有点の接続制約に反する。孤立点は容量1。失敗時は未知。

実終盤27盤6367局面で容量1のみ4176→一般容量4216認証、うち250は横断禁手あり、残余候補6点以上45（横断あり43）、根は1/27。小局面が大半で実速度改善未実証。抽象kブロック容量r、各r私有点と1非私有点・非私有点間横断禁手の族は少なくとも2^(rk)安全集合を多項式証明で分類できる。r=1,2,3の3ブロック全3374安全状態独立照合。実平面への一般実現・本番採用なし。

[証明・監査](../../experiments/private-filler-capacity-20261230/README.md)
