---
id: K3487
title: 2トークン残余ゲームのtail則はK0832レジーム補題の系（R>=x+y+z+1でH=(x+y) mod 2）
kind: proposition
status: proved
topics: [grundy, residual-games]
aliases: [two-token tail regime corollary]
relations:
- type: depends_on
  target: K0832
  note: 全t定理レジーム補題（構成要素5）と補題P（プレイ長 L=ΣX+|X|+z）が本項の全称性の根拠
- type: related
  target: K1025
  note: 正典項目。同項のtail部（R>=x+16でH=(x+2) mod 2）の普遍的根拠を与える。重複記録K3485（superseded、正典は本項目）の報告はtail一般証明を未解決と記録していたが本項が訂正する
- type: related
  target: K1026
  note: 正典項目。同項のtail部（R>=x+17でH=(x+3) mod 2）の普遍的根拠を与える。重複記録K3486（superseded）のreport「限界」・log「次の課題」の「tail 2則は一般証明未解決」記述は誤りであったことの記録
artifacts:
- path: research/experiments/vertical-fiber-two-token-tail-regime-corollary-20261226/report.md
  role: proof
  note: レジーム補題の|X|=2特化の導出・自己完結な再導出スケッチ・記録訂正・独立監査
- path: research/experiments/vertical-fiber-two-token-tail-regime-corollary-20261226/verify_tail_corollary.js
  role: verifier
  note: 正準化・順序保持・単一トークン・全1坍縮の4エンジンと出版閉形式tail錨の単一ファイル検証器
- path: research/experiments/vertical-fiber-two-token-tail-regime-corollary-20261226/output/audit.json
  role: data
  note: 定理照合55,848点・不一致0、pre-tail鋭さセンサス4,368点
- path: research/log/2026-12-26-two-token-tail-regime-corollary.md
  role: log
  note: 発見（未解決記述とK0832既証明の不一致）・導出・監査・出版の記録
scope: >-
  κ=1残余ゲームH(R;(x,y);z)の2トークン族。全x>=y>=1・全z>=0・全R>=x+y+z+1。
  Hの値が(x+y) mod 2に等しいこと。
evidence: >-
  K0832全t定理のレジーム補題（R>=L-1でH=(L-n) mod 2、n=|X|+z）と補題P
  （L=ΣX+|X|+zは任意の合法手でちょうど1減る）の|X|=2特化。L-1=x+y+z+1、
  L-n=x+y。子3種（A/Bは和を1減らし、Cは1⊕で偶奇を反転）がすべて
  (x+y+1) mod 2に等しい単一値集合になることからのmex計算としても再導出できる。
  単一トークン（|X|=1、R>=x+zでv=x mod 2）・全1族（R>=2k+z-1でh=k mod 2）・
  空状態（恒等的に0）は同じレジーム補題の別特化で整合する。
  独立監査は正準化・順序保持（+入れ替え開始）の二直接再帰、出版閉形式
  （K3485・K1021・K3486。K3485/K3486は正典K1025/K1026と同一命題の
  superseded重複記録だが、転写元のJS閉形式は同一命題の実装である）の
  tail領域錨、単一トークン・全1エンジンで
  定理照合55,848点・不一致0。pre-tail線R=x+y+zの鋭さセンサス（4,368点中
  58%がparityから逸脱、168点が値2）は閾値が実質的であることを示すデータ。
  有限監査は転写・実装照合であり、全称性の根拠はK0832の証明済みレジーム補題である。
  本項は2026-12-26のfastlaneスライス報告（K3485/K3486、正典K1025/K1026の
  superseded重複）が「tail 2則の一般証明は未解決」と記録した点を訂正する。
  正典K1025/K1026のevidenceは既に「K0832から一般tailも従う」と述べており、
  本項はその暗黙の依存を|X|=2特化として明示し独立検証可能な形に切り出す。今後の境界スライス証明はtail部を本項
  （経由でK0832）に引用でき、per-slice tail監査は任意の確認に格下げされる。
---
