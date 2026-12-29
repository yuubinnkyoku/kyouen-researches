---
id: K3743
title: 非等方共円禁止超グラフの複素実現と無限素体実現の同値・有理実現の有限例外則
kind: proposition
status: proved
topics: [geometry, variants, formalization, verification]
aliases: []
relations:
- type: extends
  target: K1058
  note: "固定整数盤の行列式還元から、禁止超グラフの存在論的な標数移送へ拡張する。"
- type: related
  target: K3709
  note: "標数に依存する幾何実現障害を、一般の多項式系における有限例外素数として扱う。"
artifacts:
- path: research/experiments/characteristic-transfer-circle-hypergraphs-20261229/README.md
  role: proof
  note: "多項式符号化、Nullstellensatz整数証明書、原始元とSchur補題による全称証明。"
- path: research/experiments/characteristic-transfer-circle-hypergraphs-20261229/scripts/verify.py
  role: verifier
  note: "整数・二次代数体の正確な行列式と素体還元を独立照合。"
- path: research/experiments/characteristic-transfer-circle-hypergraphs-20261229/output/audit.json
  role: data
  note: "固定3盤および257以下の全素数での有限監査。"
scope: "任意有限4一様超グラフ、標数0または奇標数体、全点対の二乗距離が非零の代数的共円・共線禁止族。"
evidence: "弱Nullstellensatz・原始元定理・Schur素因数補題に基づく厳密な全称証明と有限整数・代数体還元監査。"
---

# 共円禁止族の標数移送

全点対の二乗距離が非零であることを課した四点行列式禁止族の実現を非等方実現と呼ぶ。任意有限4一様超グラフについて、次は同値。

1. 複素数体上で非等方実現できる。
2. 無限個の異なる奇素数 $p$ の素体 $\mathbb F_p$ 上で非等方実現できる。

有理数（従って整数拡大）実現が存在するなら、有限個の素数を除く全ての奇素体で実現できる。
複素実現不能なら、整数Nullstellensatz証明書の非零整数 $N$ を割る素数以外の標数では代数閉包上も不能。
この標数移送は一般化円の禁止超グラフおよびゲーム遷移・Grundy値を保存するが、無限素体実現から実数または有理数実現を導くものではない。

[証明・監査](../../experiments/characteristic-transfer-circle-hypergraphs-20261229/README.md)
