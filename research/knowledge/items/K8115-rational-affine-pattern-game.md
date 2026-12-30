---
id: K8115
title: 共円係数判別式からの整数アフィン実現と4×4勝敗分類
kind: proposition
status: proved
topics: [geometry, variants, grundy, verification]
aliases: []
relations:
- type: extends
  target: K8109
  note: 階数1の判別式による直接実現と4×4・5×5完全分類、4×4のゲーム結果。
- type: related
  target: K3682
  note: Gaussian normの条件を係数判別式で表現。
artifacts:
- path: research/experiments/rational-affine-pattern-game-20261230/README.md
  role: proof
  note: 完全平方の判別式条件、有理回転による余分な共円の回避。
- path: research/experiments/rational-affine-pattern-game-20261230/audit.cpp
  role: verifier
  note: 独立係数列挙、4×4の全状態二方式SG照合。
- path: research/experiments/rational-affine-pattern-game-20261230/witness/verify.py
  role: verifier
  note: 全パターンの整数変換行列構成。
- path: research/experiments/rational-affine-pattern-game-20261230/check_witness.py
  role: verifier
  note: 変換後座標で全四点組行列式を独立照合。
- path: research/experiments/rational-affine-pattern-game-20261230/audit.txt
  role: data
  note: ラベル付き分類数、4×4のSG分布とD4商。
- path: research/experiments/rational-affine-pattern-game-20261230/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ。
scope: 有限有理点盤の可逆有理アフィン変換、共線・共円四点を禁止。分類計算は2〜5正方格子、SGは4×4のみ。
evidence: 階数1判別式平方完成・有理回転による有限例外排除。独立全列挙、846整数行列の8368422四点照合、4×4全5571735合法状態でSG二方式一致。
---

非零係数(a,b,c)に対してGramのG22=1と規格化し、G11=x,G12=yとすれば ax+by+c=0 から (2ay+b)^2+4a^2 detG=b^2−4ac=D。a≠0の場合、正定値かつ有理平方行列式の存在はD>0の二平方和条件と同値。有理回転で有限個の余分な係数零点を避け、指定した射影係数類のみを共円化できる。a=0では軸交換または対角平方比を選ぶ。階数2はK8109の一意射影直交解。整数正定値Gramの行列式平方根dに対しA=[[x,y],[0,d]]でxGを実現する。

2〜5正方格子の正確なラベル付きパターンは2,20,190,634。全846件を整数行列（得られた最大絶対成分1,18,169,605）で実現、変換後座標で全8368422四点組を直接照合。最小座標高さは主張しない。

4×4の190パターンでSG 0〜5の分布は68,62,14,34,4,8。原盤と一般位置パターンはいずれもP、一方行列の行が(-1,-1),(-1,0)の整数可逆変換ではSG1。D4による56軌道の分布は20,19,4,10,1,2（任意ゲーム同型の商ではない）。有理アフィン変換で勝敗が変わる明示例である。5×5勝敗・11×11解・速度改善なし。

[証明・実現行列・独立監査](../../experiments/rational-affine-pattern-game-20261230/README.md)
