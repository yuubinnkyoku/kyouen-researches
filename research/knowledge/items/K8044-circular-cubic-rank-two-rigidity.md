---
id: K8044
title: 二自由生成元を持つ有理円形三次共円盤と有限箱の零和ラベル剛性
kind: proposition
status: proved
topics: [geometry, variants, formalization, verification]
aliases: []
relations:
- type: extends
  target: K8015
  note: 二重2捩れを保ちつつ独立な自由生成元を二個持つ有理共円群を明示する
- type: related
  target: K8027
  note: 有限ラベルの自由成分圧縮可能性に対して無限群・有限箱のラベル剛性を区別
- type: related
  target: K3665
  note: 実数零和表現に対する群零和と局所アフィン剛性の比較
artifacts:
- path: research/experiments/circular-cubic-rank-two-rigidity-20261230/README.md
  role: proof
  note: 弦の平方類準同型、独立生成元、無限・有限箱のアフィン剛性
- path: research/experiments/circular-cubic-rank-two-rigidity-20261230/scripts/verify.py
  role: verifier
  note: 平方類・群演算・有理円行列式・有限箱補対と核分解の独立検査
- path: research/experiments/circular-cubic-rank-two-rigidity-20261230/output/audit.json
  role: data
  note: 有限監査
- path: research/experiments/circular-cubic-rank-two-rigidity-20261230/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ
scope: "Z²×(Z2)^2の非零相異ラベルの有理円形三次実現、有限部分の整数化、完全零和ラベル表現の無限・有限箱剛性。"
evidence: "弦群法から平方類準同型を証明し、独立平方類から群注入を証明。補対によるアフィン剛性、整数核分解。独立有限Fraction検証。"
---

E:y²=(x+42)(x+252)(x−294) 上のP=(−147,2205), Q=(−90,1728), T1=(−42,0), T2=(−252,0) はZ²×(Z2)^2を生成する独立な群ラベルである。平方類準同型の四独立性により証明し、写像(1764/x,y/x)で全非零ラベルの有理共円盤を一括実現する。任意有限部分は整数化可能。

無限で2捩れ部分が有限なアーベル群の全非零ラベル上の四項零和を完全に保つ単射固定和ラベル付けはアフィン準同型に限られる。またZ²×(Z2)^2の有限箱B_nについてn≥2m+1,m≥2ならB_mへの制限は局所アフィンとなる。Z×(Z2)^2に写す場合の整数座標幅は少なくとも2m(4m+2)。有限自由成分の一自由生成元への圧縮は可能だが無限群は不可能であり、有限圧縮にも数量的なラベル幅コストがある。

[証明・監査](../../experiments/circular-cubic-rank-two-rigidity-20261230/README.md)
