---
id: K8157
title: 局所射影の極大性制約とaffine hullによる終局偶奇証明・安全DFS枝刈り
kind: proposition
status: proved
topics: [residual-games, search-methods, strategy-length, verification]
aliases: []
relations:
- type: related
  target: K8040
  note: 終端の線形等式証明を局所射影から生成。
- type: depends_on
  target: K8152
  note: 全1または一点pivotのGF2標的から勝敗を決める。
artifacts:
- path: research/experiments/terminal-parity-local-affine-components-20261230/README.md
  role: proof
  note: 局所射影が必要条件となる証明と安全DFS。
- path: research/experiments/terminal-parity-local-affine-components-20261230/verify.py
  role: verifier
  note: 全部分集合と安全DFSの独立mex・終端照合。
- path: research/experiments/terminal-parity-local-affine-components-20261230/audit.json
  role: data
  note: 99根と1156初手の証明認識・費用監査。
- path: research/experiments/terminal-parity-local-affine-components-20261230/independent.py
  role: verifier
  note: 親の局所affine行空間一致と終端妥当性検査。
- path: research/experiments/terminal-parity-local-affine-components-20261230/independent-audit.json
  role: data
  note: 600混合clutter、3705 patch、23064等式終端照合。
- path: research/experiments/terminal-parity-local-affine-components-20261230/timing.json
  role: data
  note: 5反復の全gate＋raw fallback測定。
- path: research/experiments/terminal-parity-local-affine-components-20261230/parent-timing.json
  role: data
  note: 親による同条件再測定。
- path: research/experiments/terminal-parity-local-affine-components-20261230/MANIFEST.sha256
  role: manifest
  note: 全入力・成果物ハッシュ。
scope: 通常プレイ有限残余禁止clutter、個別合法live点。星・交差星対のpatchサイズ上限k、固定kの局所認識は2^kと入力多項式の積。証明不能はUNKNOWN。全終端の列挙は監査のみ、C++や11×11全盤の高速化は未実証。
evidence: 局所射影・行空間の全称証明、親独立600模型の二方式行空間一致。固定27+36+36根および全初手のraw 68730状態に対し正しい証明、同条件の再測定はいずれも原始探索より遅い。
---

各頂点vの閉近傍N[v]をv及び全接続禁止辺の和集合とする。patch Uに含まれる禁止辺を避け、N[v]⊆Uである内部点vごとにv自体またはそのblocking禁止辺の残りが選択されることを要求する。任意の全極大安全集合TのUへの射影はこの局所条件を満たす（逆は不要）。局所可行t0を一つ選び、t xor t0のGF2spanの直交補空間を取ると全終端に通用するa·x=a·t0を零拡張できる。全1又は全1 xor unit_zの標的がこれらと既存等式のspanに含まれればK8152で勝敗確定。

patch内の合法集合のみを昇順DFSで列挙し、既に除外された内部点の各blockerが選択済み＋残候補の和集合に含まれないなら剪定。可行集合へ拡張不能なので同じaffine hullを得る。full dimensionに達したpatchは追加等式を与えない。上限kの星と交差星対は高々O(n²)個、認識は2^k poly(input)以下。

凍結99根・1156初手後では既存gate0・254に対しk≤9で20・620、局所安全DFSは同じ結果で183897安全node訪問、原方式1962780割当て検査。親再測定6グループ5回中央値合計：raw0.112s、全submask1.897s、剪定DFS0.890s。単位費用も異なり、既存C++より速いとは言えない。小終盤全件への既定gateは非推奨、検証済み証明再利用を想定。

[実験・証明](../../experiments/terminal-parity-local-affine-components-20261230/README.md)
