---
id: K3500
title: 2トークン z=12・y=4境界切片（K1024）の独立再導出・再検証
kind: verification
status: verified
topics: [grundy, residual-games, verification]
aliases: [two-token z12 y4 independent reverification]
relations:
- type: verifies
  target: K1024
  note: z=12・y=4切片の全Grundy分類を独立実装・独立導出で再検証する。閉形式・署名帯表・mex表がK1024と完全一致し、監査4,431,402照合・不一致0。
- type: depends_on
  target: K1021
  note: B子アンカー照合に出版閉形式を使用する
- type: depends_on
  target: K1015
  note: C子アンカー照合に出版閉形式を使用する
artifacts:
- path: research/experiments/vertical-fiber-two-token-z12-y4-reverification-20261226/report.md
  role: source
  note: 独立再導出の経緯・K1024との照合結果・監査表
- path: research/experiments/vertical-fiber-two-token-z12-y4-reverification-20261226/verify_z12_y4_reverif.js
  role: verifier
  note: 単一ファイル検証器（二重エンジン・入れ替え開始対称性・子アンカー・署名帯・TheoremT・縮約・tail・散点）
- path: research/experiments/vertical-fiber-two-token-z12-y4-reverification-20261226/output/audit.json
  role: data
  note: 4,431,402照合・不一致0・チャンク実行の集計
- path: research/log/2026-12-26-fastlane-z12y4-duplicate-check-and-frontier-map.md
  role: log
  note: 重複発見の経緯・stale task list修正・2トークン縦繊維族フロンティア地図
scope: >-
  K1024の全称定理（H(R;(x,4);12)の全Grundy分類、全x>=4・全R>=0）に対する
  独立再検証。本項は新しい数学的主張をしない。
evidence: >-
  K1024を参照しないで閉形式・署名帯表を二重エンジン（正準化+順序保持）で
  独立導出した後、出版表と照合して完全一致を確認した。独立監査は二直接再帰、
  開始(x,4)/(4,x)対称性、K1021・K1015子アンカー、署名帯の被覆・実値・mex・
  Theorem T（x<=1500）、高さのみ縮約（x<=1000）、一般tail（x<=10000）、
  Theorem Tグリッド（x<=2500）、固定seed散点25kを含む4,431,402照合で不一致0。
  実行はlightweight環境のサンドボックスTSランタイムでのチャンク実行で、
  検証器は単一ファイルJSに再構成。K1024元監査（2,317,475照合・Python）に対し
  別言語・別実装・別監査構成。
---

## 命題・範囲

K1024（z=12・y=4境界切片の全Grundy分類）を独立に再導出・再検証した。本項はverificationであり、K1024の数学的内容・statusを変更しない。

## 結果

- 再導出したT(x)/P(x)閉形式はK1024の全行と集合として一致（I帯の吸収による表記差のみ）。
- 再導出したA/B/C署名帯表（x=4..18過渡、x>=19奇数/x>=20偶数定常）はK1024の帯表と一致。
- mex表・構造定数（pin=21=2y+z+[z偶]、掃引行x=17=z+y+1、掃引帯O[21,33]、値1基底点{13,15,17,19}、中間帯開始22=z+2y+2、tail R>=x+17で(x+4) mod 2、高さのみ縮約R<=13）も一致。
- 独立監査4,431,402照合・不一致0（K1024元監査2,317,475照合に対し別言語・別実装・別監査構成）。

## 限界

再検証は転写・実装誤りへの防御を上げるが、全称性の根拠はK1024のx外帰納と全R署名帯表にある。経緯（stale task listからの出発と重複発見）と2トークン縦繊維族のフロンティア地図はlog参照。11×11空盤はUNKNOWN不変・verdicts不消費。