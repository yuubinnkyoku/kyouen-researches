---
id: K3485
title: 2トークン残余ゲーム z=13・y=2境界切片の全Grundy分類
kind: proposition
status: superseded
topics: [grundy, residual-games]
aliases: [two-token z13 y2 boundary slice]
relations:
- type: depends_on
  target: K0832
  note: 単一トークン全z閉形式、一般tail、高さのみ縮約、Theorem Tを使用する
- type: depends_on
  target: K1017
  note: B子の評価にz=13,y=1境界切片を使用する
- type: depends_on
  target: K1019
  note: C子の評価にz=12,y=2境界切片を使用する
- type: related
  target: K1025
  note: 同一命題の先行公開 (2026-11-19)。本項は先行成果の確認漏れによる重複再発見であり、正本はK1025 (さらにK1099 y=2全z全称表の特殊例)。是正記録は research/log/2026-12-26-fastlane-duplicate-k3485-k3486-remediation.md
artifacts:
- path: research/experiments/vertical-fiber-two-token-z13-y2-boundary-20261226/report.md
  role: proof
  note: x外帰納と全R署名帯表による全称証明
- path: research/experiments/vertical-fiber-two-token-z13-y2-boundary-20261226/verify_z13_y2.js
  role: verifier
  note: 正準化・順序保持の二直接再帰、子アンカー、署名帯・mex・tail・高さのみ縮約の独立監査
- path: research/experiments/vertical-fiber-two-token-z13-y2-boundary-20261226/output/audit.json
  role: data
  note: 4,428,403照合・不一致0
- path: research/log/2026-12-26-vertical-fiber-two-token-z13-y2-boundary.md
  role: log
  note: z=13,y=2切片の導出・証明・監査・次スライス接続
scope: >-
  κ=1残余ゲームH(R;(x,y);z)の2トークン族における固定高さz=13、y=2、
  全x>=2・全R>=0。Grundy値0/1/2を完全分類する。
evidence: >-
  xに関する外帰納。A子は同じz=13,y=2のx-1行、B子はK1017のz=13,y=1全称公式、
  C子は1 xor K1019のz=12,y=2全称公式で評価する。x=2では2つのトークン減少手が
  同じ(2,1);13子に合流する。x=2..18の個別署名帯とx>=19奇/x>=20偶の定常署名帯が
  全R>=1を被覆し、各帯のmexが本文のT/P閉形式を与える。定常値2位置は
  ラダーO[1,13]とpin=17=2y+z+[z偶]、掃引行はx=16=z+y+1で掃引帯O[17,31]。
  値1の基底点は{14,16}={z+1,z+3}、帯開始は19=z+2y+2、tailはR>=x+16でH=(x+2) mod 2、
  R<=14は高さのみ縮約v_single(x+2,13,R)。独立監査は4,428,403照合・不一致0。
  全称性の根拠は外帰納と全R署名帯表であり、有限監査自体ではない。
---
