---
id: K3647
title: "下帯第3行の三トークン z=0 全Grundy分類と座標崩壊の無限反例"
kind: proposition
status: proved
topics: [grundy, residual-games]
aliases: []
relations:
- type: depends_on
  target: K0832
  note: "2トークン族 z=1 全称公式から B 子を評価する。"
- type: extends
  target: K1314
  note: "次課題 O-BBL3 の n=3,z=0 切片を解決する。第2行の定理自体を変更しない。"
- type: related
  target: K1315
  note: "第3行の有限観測に対し、n=3,z=0 で全称証明を与える。既知の有限の非崩壊観測と区別する。"
artifacts:
- path: research/experiments/residual-thirdrow-n3-z0-20261228/report.md
  role: proof
  note: "強帰納による閉形式の証明、型付き子の全場合表、二つの無限反例族。"
- path: research/experiments/residual-thirdrow-n3-z0-20261228/scripts/verify_thirdrow_n3_z0.py
  role: verifier
  note: "候補式のmex検査と、正準multiset・ラベル付きtupleの二つの厳密再帰。"
- path: research/experiments/residual-thirdrow-n3-z0-20261228/output/audit.txt
  role: data
  note: "有限照合の実行結果、2走byte-identical。"
scope: "X=(a,b,c), a≥b≥c≥1, n=3,z=0,k=z+n−5=−2,R=ΣX−2。"
evidence: "K0832の既証明二トークン公式からB子を評価し、S強帰納で全称証明。"
---

## 命題

三トークン残余ゲーム X=(a,b,c), a≥b≥c≥1 において S=a+b+c,
d=a−b, E=d−c, p(j)=j mod 2 とする。下帯第3行の z=0 切片、
R=S−2 の全Grundy値は以下で決定される。

- c≥2: E≤−2 なら 1−p(E)、E=−1 なら2、E≥0 なら p(E)。
  唯一例外は (2,2,2) で値0。
- c=1: d=0 では b=1 のとき1、b=2 のとき2、b≥3 のとき0。
  d=1 では b=1 のとき0、それ以外1。
  d=2 では2、d≥3 では p(d−1)。

証明は [全場合表と強帰納](../../experiments/residual-thirdrow-n3-z0-20261228/report.md)。

## 系: 座標崩壊の失敗

任意 a≥3 について X=(a,a,1), Y=(a,a−1,2) は同一 n,S,max,z,R,E
を持ちながら H(X)=0,H(Y)=2。さらに任意 a≥4 について
X=(a,a−1,1),Y=(a,a−2,2) は同一の座標に加え最大の一意性を共有する
が H(X)=1,H(Y)=0。

従って K1314 第2行と同じ (E,z) または (E,w) 型の縮約は第三行全体には
拡張できず、最大の一意性を追加しても不十分。第三行の構造依存性を確定した。
K1314 の第2行命題の反証ではない。

## 確認と限界

候補式mex 37,820点、canonical exact 88,560点、labeled ordered exact
13,824点、K0832 B子公式3,240点、無限族155パラメータを照合し不一致0。
同じスクリプトを2走し出力一致。有限検査は強帰納の代替ではない。

n=3,z≥1、n≥4、およびより深い下帯は未解決。
K0832統一予想U全体と標準11×11の勝敗には主張なし。
