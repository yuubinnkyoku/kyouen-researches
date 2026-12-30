---
id: K8140
title: 禁止pair部分木のcut証明と跨ぎ高rank禁止辺のready bitによる厳密SG
kind: proposition
status: proved
topics: [residual-games, grundy, search-methods, verification]
aliases: []
relations:
- type: related
  target: K8127
  note: 純pair円弧gapの独立和を別の木構造と高rank節へ広げる。
- type: related
  target: K8131
  note: 容量site表現ではなく外部禁止節を直接表現する別の境界条件。
- type: related
  target: K8133
  note: 負荷と在庫ではなく跨ぎ節のready bitを保持する。一般クラス分離は未証明。
artifacts:
- path: research/experiments/subtree-cut-clause-readiness-20261230/README.md
  role: proof
  note: cut証明、独立和、bit更新、XP上界、反例と構成族。
- path: research/experiments/subtree-cut-clause-readiness-20261230/verify.py
  role: verifier
  note: 原始禁止辺mex、全合法状態と境界条件の照合、独立長さDP。
- path: research/experiments/subtree-cut-clause-readiness-20261230/audit.json
  role: data
  note: 乱数・構成族・凍結実盤の監査結果。
- path: research/experiments/subtree-cut-clause-readiness-20261230/fixed27.txt
  role: data
  note: 既存凍結27残余の可搬な同一入力。
- path: research/experiments/subtree-cut-clause-readiness-20261230/holdout36.txt
  role: data
  note: 既存独立7×7標本36残余の可搬な同一入力。
- path: research/experiments/subtree-cut-clause-readiness-20261230/integration.txt
  role: data
  note: 親による証明監査と再実行。
- path: research/experiments/subtree-cut-clause-readiness-20261230/MANIFEST.sha256
  role: manifest
  note: 入力・成果物のSHA-256。
scope: 通常プレイ有限禁止clutter、禁止pairと連結部分木の交差が完全一致する供給済み木表現、全xと高rank節にcut条件成立。葉数ellと跨ぎ節数b固定で多項式（ellについてXP）。表現探索、一般FPT、格子実現、既存ソルバーより高速、11×11全盤勝敗は未証明。
evidence: cutの一意木経路と厳密bit更新の全称証明、条件の弱化3種の独立raw反例。構成混合96模型22019状態、乱数320候補の認識済み88模型1148状態、実63根と749初手残余の認識済み状態を独立raw mex照合。親byte同一再実行。
---

各着手xを木上の連結部分木F(x)で表現し、禁止pairは交差と一致する。各高rank禁止辺eとxに対し、xがeの別の点とpair禁止なら制約なし、それ以外ではF(x)を取り去った木でe−{x}の全部分木が同一連結成分に属することを要求する。証明書が与えられれば明示入力の多項式時間で検査できる。

合法Sの全Fを除く。未選択点に死んだ点を含むeは永遠に発火せず、含まないeの未選択点同士を結ぶ一意木経路は選択済みFの各々を避けるので同じ残存領域に属する。従って領域の独立和が成立する。領域R候補V(R)と跨ぎ禁止辺eに対して、外部の全点が選択済みかのready bitを持てば足りる。内部辺とready辺の断片のみ有効。着手xで分割した子領域Cのready iff 親断片が有効かつ断片のC外部⊆{x}。未選択の死点と別領域を選択済みと誤認してはならない。SGは子領域xorのmex、領域サイズが厳密に減少する。h site, ell葉数, b最大跨ぎ禁止節数で高々(Σ_{i=1}^{min(h,ell)} binom(h,i))2^bキー。xが辺内／辺外のcutを省略する2例、readyを省く1例はいずれも誤る。

抽象三腕族61着手（ell=3,b≤1）における合法集合5,555,577,996,431（独立計数式、全列挙は小tのみ）に対し9601実訪問キー、SG0を独立腕長DPで照合。別の容量木表現も可能な族であり一般的な分離や速度比較ではない。凍結27+36根の混合53根は0認識、混合初手後399例中4認識、純pair根3/10。4認識混合子内部の138合法状態中23状態では高rank辺を捨てるとSGが変わる。実盤の適用率・実時間優越は依然未確立。

[証明と可搬な検証](../../experiments/subtree-cut-clause-readiness-20261230/README.md)
