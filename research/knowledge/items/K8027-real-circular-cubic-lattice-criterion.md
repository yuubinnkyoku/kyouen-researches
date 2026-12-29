---
id: K8027
title: 実円形三次曲線群和盤の完全実現判定と2捩れ個数による表現力限界
kind: proposition
status: proved
topics: [geometry, variants, formalization, verification]
aliases: []
relations:
- type: extends
  target: K8015
  note: 特定の基本2群から実楕円曲線群の全torsion商に対する有限合同判定へ拡張
- type: extends
  target: K8018
  note: 二次項付き円形三次の群和辞書から有限実現可能性の必要十分条件を導く
- type: related
  target: K8024
  note: 個別捩れ強制を一般の格子飽和条件と比較する
artifacts:
- path: research/experiments/real-circular-cubic-lattice-criterion-20261229/README.md
  role: proof
  note: 有理行空間と整数辺格子、実楕円曲線群、合同判定の全称証明
- path: research/experiments/real-circular-cubic-lattice-criterion-20261229/scripts/verify.py
  role: verifier
  note: 独立整数ラベル列挙と有理ランク・有限合同判定の照合
- path: research/experiments/real-circular-cubic-lattice-criterion-20261229/output/audit.json
  role: data
  note: 有限監査結果
- path: research/experiments/real-circular-cubic-lattice-criterion-20261229/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ
scope: "K8018型の実非特異円形三次曲線像上の相異なる有限非零群ラベル盤。任意4一様超グラフ。整数座標は要求しない。"
evidence: "整数格子商の有限指数、実楕円曲線のLie群構造、有限合同判定と自由成分回避の全称証明。有限計算を補助。"
---

任意4一様超グラフの辺incidence行列Aについて、W=row_Q(A)、Dを任意の非零最大階数小行列式の絶対値（階数0なら1）とする。非辺行・頂点差・単頂点行のうちWに属する行を強制行と呼ぶ。この超グラフがK8018型実円形三次曲線上で正確な共円盤に実現できる条件は、Au=0 mod D と Av=0 mod2 を満たすu,vで全強制行fについて(fu mod D,fv mod2)≠(0,0)となること。この必要十分条件は一つの固定二成分実楕円曲線だけで達成できる。

任意アーベル群の零和実現可能性は整数辺行格子に回避行が含まれないことと同値。だが実楕円曲線群の位数2以下の元は高々4個なので、30点の具体的抽象Z×F2³零和盤は実円形三次群和モデルでは実現不能。一般平面共円実現の不可能性は主張しない。

[証明と監査](../../experiments/real-circular-cubic-lattice-criterion-20261229/README.md)
