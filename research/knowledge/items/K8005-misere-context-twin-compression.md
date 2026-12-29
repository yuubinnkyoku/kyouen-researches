---
id: K8005
title: 共円残余の独立双子点の正偶奇圧縮は任意misère直和文脈の補助mexまで保存する
kind: proposition
status: proved
topics: [variants, residual-games, grundy, verification]
aliases: []
relations:
- type: extends
  target: K0336
  note: "通常Grundy値の双子圧縮を、任意misère直和の終局1補助mexへ拡張する。"
- type: depends_on
  target: K0704
  note: "自由一回手の終局1補助mexに対するxor1則を利用する。"
- type: related
  target: K0601
  note: "整数星型円構成による真の残余双子点クラスの幾何実現。"
artifacts:
- path: research/experiments/misere-context-twin-compression-20261229/README.md
  role: proof
  note: "自由手補題と外部手・文脈による帰納、整数部分盤への適用。"
- path: research/experiments/misere-context-twin-compression-20261229/scripts/verify.py
  role: verifier
  note: "小外部禁止族と任意ゲーム形式の厳密補助mex、整数幾何監査。"
- path: research/experiments/misere-context-twin-compression-20261229/output/audit.json
  role: data
  note: "有限検証結果。"
scope: "有限下方閉安全集合の一点追加ゲームと任意有限非巡回不偏ゲームの直和、独立同一linkクラスの正の同偶奇度への圧縮。"
evidence: "終局1補助mex自由手恒等式と二重帰納による全称証明、独立集合DPと整数行列式監査。"
---

# 文脈を問わないmisère双子圧縮

残余禁止超グラフの独立双子クラスX（全link同一、どの極小禁止辺もXの二点を含まない）を大きさk>0から正の同偶奇k'へ変更する。
元ゲームをG、変更後をG'とすると、任意有限非巡回不偏ゲームHに対して
$$h(G+H)=h(G'+H),$$
ここでhは終局1、非終局で子hのmexである。特にmisèreのP/Nを任意直和文脈で保存する。
通常Grundy値のK0336とは異なる強いmisère結論であり、任意h同士のxor加法性を仮定しない。
幾何的には残余禁止族に対する圧縮であり、標準全格子盤の点削除が常に双子条件を満たすとは言わない。

[証明・監査](../../experiments/misere-context-twin-compression-20261229/README.md)
