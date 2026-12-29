---
id: K8019
title: 二点接合木上の任意共円盤の極大安全母関数を境界三状態とOR畳み込みで厳密計数
kind: proposition
status: proved
topics: [geometry, maximal-safe, statistics, variants, verification]
aliases: []
relations:
- type: depends_on
  target: K8007
  note: 任意有理盤の二点以下自由接合により抽象木DPを整数部分盤へ移す。
- type: related
  target: K0623
  note: 特定グラフ型禁制の木幅計数とは別に任意局所禁止超辺の接合木に適用。
artifacts:
- path: research/experiments/adhesion-terminal-polynomial-20261229/README.md
  role: proof
  note: 境界状態DP、OR畳み込み、共通錨点の積公式と円群特殊閉式。
- path: research/experiments/adhesion-terminal-polynomial-20261229/scripts/verify.py
  role: verifier
  note: 独立全局面列挙と共通錨点閉式による照合。
- path: research/experiments/adhesion-terminal-polynomial-20261229/output/audit.json
  role: data
  note: 96接合木、54共通錨点例の監査結果。
scope: "有限禁止超グラフと袋木、running intersection、全禁止辺を袋へ割当。隣接袋共有≤2で局所有理共円盤なら整数幾何実現あり。"
evidence: "局所安全・内部極大・境界阻止情報の必要十分性、木帰納、生成関数畳み込み、独立有限計算。"
---

任意の局所禁止集合族を持つ接合木で、極大安全構成の石数母関数を境界頂点の選択・未選択阻止済・未阻止の三状態から厳密に求められる。各子部分木の阻止情報は論理和、選択状態は一致条件で接合する。共有高々2なら袋サイズbに対し3^bを主要指数因子とする計数法で、全盤の点数を指数化しない。

任意局所有理共円盤をrunning intersection条件付きで二点以下接合した整数部分盤はK8007により実現できる。共通錨点の場合には包除積公式、各袋が円容量を持つ場合にさらに閉形式が得られる。通常Grundy値は極大母関数だけから一般に求まらない。

[証明・再現監査](../../experiments/adhesion-terminal-polynomial-20261229/README.md)
