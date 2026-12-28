---
id: K3675
title: 二担い手共円盤の交点標点を占有した後の混合禁止込み全局面縮約と鋭い閾値9,3,1
kind: proposition
status: proved
topics: [geometry, variants, grundy, verification]
aliases: []
relations:
- type: generalizes
  target: K3652
  note: 幅2の限界9を共有標点がある局面へ拡張し、共有点占有数ごとに閾値を決める
- type: related
  target: K0586
  note: 二容量制約だけの抽象ゲームへ、混合禁止を含む実幾何盤が縮約する幾何条件を示す
artifacts:
- path: research/experiments/two-carrier-shared-point-stabilization-20261229/README.md
  role: proof
  note: 合法追加予算、mex縮約と閾値の鋭さ
- path: research/experiments/two-carrier-shared-point-stabilization-20261229/scripts/verify.py
  role: verifier
  note: 実際の有理点配置の行列式と点別mex全局面比較
- path: research/experiments/two-carrier-shared-point-stabilization-20261229/output/audit.json
  role: data
  note: 5盤81428安全局面と6種の鋭い証人
scope: "相異なる一般化円A,Bに属する有限標点のq=4盤。共有標点数c≤2。初期共有占有数の下限t0について両専用標点数がT(t0)以上。通常プレイ全安全局面、t≥t0。"
evidence: "禁止曲線の交点数による全称証明、交差軸と円反転による具体的鋭い証人。全局面の独立幾何mex有限監査。"
---

# 共有交点を含む二担い手盤の閾値

二一般化円A,Bに標点を置き、共有標点数をc≤2、局面内のA専用石数をa、B専用石数をb、共有石数をt≤cとする。任意の曲線上の禁止四点には、各担い手内の四点だけでなく専用点二点ずつの混合型も含める。

両担い手の専用標点数が T(t0)=3−t0+(2−t0)C(3−t0,2) 以上なら、t≥t0 の全安全局面のGrundy値は (a,b,t,c) のみで決まり、次の有限表で完全解決できる。r=3−t とし、a<r なら a+1、b<r なら b+1、t<c かつ a,b<r なら t+1 の子を取り、その値のmexを計算する。

T(0),T(1),T(2)=9,3,1 は全て鋭い。証明の鍵は不満杯なAにおける既占有点込みの利用不能点数が a+a C(b,2) 以下であること。共有点を含む混合禁止は存在しないので、共有石は各担い手容量を一つ減らすだけ。交差軸の積条件で閾値−1の極大反例を構成し、円反転で真円盤の例にもできる。十分長の空盤値は c mod2、nimberは0..3に限られる。

K0586 の抽象二容量ゲームとは異なり、混合禁止を省いた仮定はない。証明・有限表・幾何独立検査は実験記録を参照。
