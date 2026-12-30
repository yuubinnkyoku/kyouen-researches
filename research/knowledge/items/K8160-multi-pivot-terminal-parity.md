---
id: K8160
title: 終局偶奇の多点ORピボットによる厳密P/N判定とクリーク証明
kind: proposition
status: proved
topics: [residual-games, grundy, search-methods, strategy-length, verification]
aliases: []
relations:
- type: depends_on
  target: K8152
  note: 一点pivotの偶奇判定を複数点のORに一般化。
- type: related
  target: K8158
  note: 共有記号のGF2消去をpair clique上のORへ適用。
artifacts:
- path: research/experiments/multi-pivot-terminal-parity-20261230/README.md
  role: proof
  note: 多点OR判定と最大候補の証明、測定制約。
- path: research/experiments/multi-pivot-terminal-parity-20261230/certifier.py
  role: verifier
  note: 局所恒等式とクリーク又は明示OR標的のchecker。
- path: research/experiments/multi-pivot-terminal-parity-20261230/independent.py
  role: verifier
  note: 全下方閉族と凍結幾何入力の独立後退計算。
- path: research/experiments/multi-pivot-terminal-parity-20261230/independent.json
  role: data
  note: 913065件の状態・標的比較の有限監査。
- path: research/experiments/multi-pivot-terminal-parity-20261230/independent_impl.py
  role: verifier
  note: 子局面を元の合法集合から再構成し比較。
- path: research/experiments/multi-pivot-terminal-parity-20261230/independent-impl.json
  role: data
  note: 同一結果を独立に照合。
- path: research/experiments/multi-pivot-terminal-parity-20261230/replay.json
  role: data
  note: 三つの凍結実残余と証明変異拒否。
- path: research/experiments/multi-pivot-terminal-parity-20261230/timing.json
  role: data
  note: 3回測定、既存rawより遅い。
- path: research/experiments/multi-pivot-terminal-parity-20261230/MANIFEST.sha256
  role: manifest
  note: 再現成果SHA-256。
scope: 通常プレイ有限下方閉族、供給済み全極大終端のOR偶奇関係。active分岐はP/Nのみ、固定分岐はSG。残余checkerは個別合法かつ最小禁止辺に限定。固定サイズのclique探索は十分条件、非認識UNKNOWN。11×11全盤や速度改善は主張しない。
evidence: 全称証明、全7774非空下方閉族（n≤5、死点も含む）の独立SG、凍結99根＋1156子局面の証明照合、別実装比較。
---

極大合法終端Tで常に |T| mod 2 = b xor [T∩Z≠∅] とする。合法Sにおき、p=b xor (|S| mod 2)、Lを未選択・現在合法のZの点とする。選択済みZ点があるかLが空なら、残り手数偶奇は固定でSG=p xor [S∩Z≠∅]（後退帰納法）。そうでなければp=0で任意のL選択が固定偶の子を与えるのでN。p=1ではLの選択は固定奇の子を与え、Lが残る他手も相手p'=0でN。Lの全点を一手で非合法化する他手のみ固定偶の子を与えるため、その存在とNが同値。個々の候補点が合法な圧縮残余では禁止pair近傍の共通部分だけ調べればよい。元盤のpairではなく現在の合法性が必要。

Zが禁止pair cliqueなら各端点指示のXOR=OR。K8158の局所行のGF2消去で係数がV∖Zに等しい証明を得、行ごとの妥当性とクリーク・定数をcheckerで独立検査する。固定kのclique探索は最悪O(n^k)候補、全終端列挙なし。Zがcliqueである必要は定理そのものにはない。全終端oracleでの最大候補は、偶奇bの全終端の和集合の補集合。これが逆偶奇の全終端をhitする iff OR標的が存在。

4群{a},{b},{c,d},{e,f}の完全joinは終端長1,1,2,2、Z={a,b}で二点ORが成立し、定数・一点標的は不可能、根SG=2。よってactiveでSG=1への短絡は誤り。抽象グラフ証人である。

凍結99根＋1156子局面でK8158非展開一点/定数からclique≤4へ、直接判定10→13根、459→512子局面。全終端oracleは36/827、定数一点では不可能な追加16/198。独立全7774下方閉族上の913065件の予測が一致。CPython各3回1255局面の生P/N中央値0.133s、single+fallback0.506s、clique+fallback0.494s（局面生成除外、各証明生成検査込み）。速度改善なし。追加の既存OR記号列標的は4699抽象小例でも新規判定0であり、既定利用しない。

[再現実験](../../experiments/multi-pivot-terminal-parity-20261230/README.md)
