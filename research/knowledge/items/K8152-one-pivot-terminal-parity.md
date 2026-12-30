---
id: K8152
title: 終局偶奇の一点pivotが存在するときの非探索勝敗判定とGF2局所証明
kind: proposition
status: proved
topics: [residual-games, grundy, search-methods, strategy-length, verification]
aliases: []
relations:
- type: related
  target: K8040
  note: 全1の終端偶奇証明から全1 xor 一点単位ベクトルへ拡張する。既知の局所上下界を再利用。
artifacts:
- path: research/experiments/one-pivot-terminal-parity-20261230/README.md
  role: proof
  note: 一点依存偶奇判定とGF2証明の全称証明。
- path: research/experiments/one-pivot-terminal-parity-20261230/gate.js
  role: verifier
  note: 供給済み残余clutterで証明生成・検査する多項式の非探索gate。
- path: research/experiments/one-pivot-terminal-parity-20261230/verify.js
  role: verifier
  note: raw mexと全終端参照、証明と勝ち手の独立照合。
- path: research/experiments/one-pivot-terminal-parity-20261230/fixed27.txt
  role: data
  note: 既存凍結27残余の可搬同一入力。
- path: research/experiments/one-pivot-terminal-parity-20261230/holdout36.txt
  role: data
  note: 既存凍結7×7標本36残余の可搬同一入力。
- path: research/experiments/one-pivot-terminal-parity-20261230/audit.json
  role: data
  note: 小clutter・凍結実盤・幾何例監査。
- path: research/experiments/one-pivot-terminal-parity-20261230/independent.py
  role: verifier
  note: 親の独立Python全合法集合・mex監査。
- path: research/experiments/one-pivot-terminal-parity-20261230/independent-audit.json
  role: data
  note: 1599抽象モデルと二接carrierの監査結果。
- path: research/experiments/one-pivot-terminal-parity-20261230/integration.txt
  role: data
  note: 独立再現、証明審査。
- path: research/experiments/one-pivot-terminal-parity-20261230/MANIFEST.sha256
  role: manifest
  note: 入力および成果物のSHA-256。
scope: 通常プレイ有限下方閉集合ゲーム。全到達極大終端の偶奇がb xor一点zの所属指示に等しい証明済み局面。zがliveならP/Nのみ、選択済み又は死点なら厳密SG。局所認識は十分条件であり一般完全性・計算時間の改善・11×11全盤勝敗を主張しない。
evidence: 全称証明、114小clutter・600乱数clutterの独立mex、凍結27+36根および全初手後、親の別実装1599例64263状態・49026局面pivot照合、byte同一再実行。
---

全到達極大終端Tが |T| mod 2 = b xor [z∈T] を満たすとする。合法Sにおいてp=b xor (|S| mod 2)。zがすでに選択済み又は不可逆に非合法なら残りの長さ偶奇は固定され、後退帰納法によりSG=p xor [z∈S]。zがliveならp=0のときzを選択すれば後手番の残り偶奇は0なのでN。p=1のときz選択は敗着、他点選択でzがliveなら相手のp=0でN、zを非合法にする選択なら残り偶奇0でP。従ってp=1ではzを直ちに殺す合法手が存在することとNが同値。供給済み個別合法残余ではzの禁止pair隣接点を探すだけでよい。幾何で合法手一覧が既知ならzと候補点及び既置二点の行列式をO(N|S|²)回検査する。認識費用は別。

全極大終端で孤立点は必須、uを含む全禁止辺がvも含むときu,v同時不選択は不可能。禁止辺eの任意pairにどちらかの向きでこの性質があるなら終端でちょうど|e|−1個選択される。行のGF2線形結合により全1又は全1 xor unit_zを得れば定数bとともに証明。制約を再検査して証明のxorと勝ち手を確定する。認識不能ならUNKNOWN。

凍結実残余63根では新規判定0。初手後固定27の323件では定数32件に加え一点依存28件、holdout36の426件では定数75件に加え16件。追加44件はいずれも終局偶奇が実際に混在。完全終端列挙を使うoracleでのみ固定根1定数+2一点、holdout根3定数+7一点を認識。oracleは効率的認識器ではない。

[証明・再現実験](../../experiments/one-pivot-terminal-parity-20261230/README.md)
