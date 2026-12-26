---
id: K3486
title: 2トークン残余ゲーム z=13・y=3境界切片の全Grundy分類
kind: proposition
status: superseded
topics: [grundy, residual-games]
aliases: [two-token z13 y3 boundary slice]
relations:
- type: depends_on
  target: K0832
  note: 単一トークン全z閉形式、一般tail、高さのみ縮約、Theorem Tを使用する
- type: depends_on
  target: K3485
  note: B子の評価にz=13,y=2境界切片を使用する。z=13,y=2の正本はK1025 (K3485はその重複)
- type: depends_on
  target: K1021
  note: C子の評価にz=12,y=3境界切片を使用する
- type: related
  target: K1026
  note: 同一命題の先行公開 (2026-11-19)。本項は先行成果の確認漏れによる重複再発見であり、正本はK1026 (さらにK1104 y=3全z全称表の特殊例)。是正記録は research/log/2026-12-26-fastlane-duplicate-k3485-k3486-remediation.md
artifacts:
- path: research/experiments/vertical-fiber-two-token-z13-y3-boundary-20261226/report.md
  role: proof
  note: x外帰納と全R署名帯表による全称証明
- path: research/experiments/vertical-fiber-two-token-z13-y3-boundary-20261226/verify_z13_y3.js
  role: verifier
  note: 正準化・順序保持の二直接再帰、子アンカー、署名帯・mex・tail・高さのみ縮約の独立監査
- path: research/experiments/vertical-fiber-two-token-z13-y3-boundary-20261226/output/audit.json
  role: data
  note: 4,429,657照合・不一致0
- path: research/log/2026-12-26-vertical-fiber-two-token-z13-y3-boundary.md
  role: log
  note: z=13,y=3切片の導出・証明・監査・次スライス接続
scope: >-
  κ=1残余ゲームH(R;(x,y);z)の2トークン族における固定高さz=13、y=3、
  全x>=3・全R>=0。Grundy値0/1/2を完全分類する。
evidence: >-
  xに関する外帰納。A子は同じz=13,y=3のx-1行、B子はK3485のz=13,y=2全称公式、
  C子は1 xor K1021のz=12,y=3全称公式で評価する。x=3では2つのトークン減少手が
  同じ(3,2);13子に合流する。x=3..18の個別署名帯とx>=19奇/x>=20偶の定常署名帯が
  全R>=1を被覆し、各帯のmexが本文のT/P閉形式を与える。定常値2位置は
  ラダーO[1,13]とpin=19=2y+z+[z偶]、掃引行はx=17=z+y+1で掃引帯O[19,33]。
  値1の基底点は{14,16,18}={z+1,z+3,z+5}、帯開始は21=z+2y+2、tailはR>=x+17で
  H=(x+3) mod 2、R<=14は高さのみ縮約v_single(x+3,13,R)。独立監査は4,429,657照合・
  不一致0。全称性の根拠は外帰納と全R署名帯表であり、有限監査自体ではない。
---
