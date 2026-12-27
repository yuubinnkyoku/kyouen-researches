---
claim_id: claim-2026-12-26-2145z-two-token-tail-regime-corollary
session: 2026-12-26 2145Z long-lane
status: CLOSED
created: 2026-12-26
items: [K3487]
---

# claim: 2トークンtail則のK0832レジーム補題からの系とスライス報告の訂正

## 目標

2026-12-26 fastlaneセッション（K3485/K3486）が残課題として記録した
「tail 2則（開始 R>=x+z+y+1・値 (x+y) mod 2）の一般証明」を、既存定理との
接続・独立監査・記録訂正によって閉じる。

## 主張（全称。既証明定理の系）

1. 全 x>=y>=1・全 z>=0・全 R>=x+y+z+1 で H(R;(x,y);z) = (x+y) mod 2。
   これはK0832全t定理レジーム補題（R>=L-1 で H=(L-n) mod 2、L=ΣX+|X|+z、
   n=|X|+z）の |X|=2 特化である（L-1=x+y+z+1、L-n=x+y）。
2. K3486 report「限界」・log「次の課題」の「tail 2則は一般証明未解決」記述は
   誤りであり、証明は2026-11-16のK0832に既に存在していた。
   （反映直前にfastlaneレーンがK3485/K3486を正典K1025/K1026のsuperseded
   重複として是正したため、本項のrelationsは正典K1025/K1026を参照する。
   正典evidenceは既に「K0832から一般tailも従う」と述べており、本項はそれを
   |X|=2特化として明示・独立検証可能に切り出す。）
3. 今後の境界スライス証明はtail部をK3487（経由でK0832）に引用でき、
   per-slice tail監査は任意の転写確認に格下げされる。

## 独立性・健全性の根拠

- 全称性はK0832の証明済みレジーム補題による。本項の追加価値は特化の明示と
  記録訂正であり、有限監査は転写・実装照合である。
- 正準化・順序保持（+入れ替え開始）の二直接再帰、出版閉形式
  （K3485 f132・K1021 f123・K3486 cand3 の逐語転写）のtail領域錨、
  単一トークン・全1坍縮エンジンで定理照合55,848点・不一致0。
- pre-tail線 R=x+y+z の鋭さセンサス（4,368点・58%逸脱・値2が168点）で
  閾値 L-1 が実質的であることを確認。
- 決定性二重実行で同一結果。監査側インシデント（makeSingleパターンのv=0
  偽不一致223件）は原因特定・修正済みでaudit.jsonのnotesに記録。
  出版済みverify_z13_y3.jsへの影響なし（v>=2のみ照会）。

## エビデンス

- research/experiments/vertical-fiber-two-token-tail-regime-corollary-20261226/
  （report.md・verify_tail_corollary.js・output/audit.json）
- research/knowledge/items/K3487-two-token-tail-regime-corollary.md
- research/log/2026-12-26-two-token-tail-regime-corollary.md

## 残課題（次回以降）

- z=14,y=2（B=K1018・C=1⊕K1025）と z=12,y=4（B=K1021・C=1⊕K1015）が
  両子証明済みで着手可能。tail部は本項を引用する軽量形式で証明できる。
- ネイティブnodeによる verify_tail_corollary.js 一括再実行（統合レーン）。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費・adoption-pending。
