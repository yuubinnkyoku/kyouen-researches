---
id: K1434
title: "NC_t^hyp の一般t閉形式 (条件つき偶数q・6≤t≤q+1) + [EXHAUSTIVE q=8] t=6..9 全数: 1,919,232 / 1,166,592 / 467,712 / 112,896 (多重度全数1・conic型と非交) + q=4 対照 (t=6 は6×48、t=4,5 は全てconic包含)"
kind: proposition
status: proved
topics: [grundy, geometry]
aliases:
- [CONDITIONAL 一般偶数q・6≤t≤q+1]: NC_t^hyp(q) = q³(q−1)²/2·C(q+1,t−1) + q³(q²−1)/2·C(q−1,t−1)。Bézout (2 conic 交点≤4) で t−1≥5 の nucleus型は conic非包含・包含一意。k=q class (nucleus∈ℓ∞) は全tで寄与0。条件は K1433 §7 と同一・q≥16 には主張しない。
- [EXHAUSTIVE q=8・t=6,7,8,9]: NC_t^hyp(8) = 1,919,232 / 1,166,592 / 467,712 / 112,896。nucleus型 global 多重度1・conic型 (1,279,488 / 499,968 / 116,928 / 12,544) と非交。nucleus 独立再特定 (5点conic適合・候補ちょうど1) は K1433 正則性の再検証を兼ねる。
- [EXHAUSTIVE q=4 対照]: t=6: counted 288 = 6×48・unique 48 = #AG6(4)。t=4,5: nucleus型は全て conic に含まれる (840/288 個・数え上げ多重度 4/5)。NC_t=0 (t≤5) の q=4 での現れ。
- 開示: 宣言の conic型 t=8 予測 483,840 は算術誤り (正しく 116,928・スクリプト期待値は正しく機械一致)。q=4 t=4,5 PASS 基準を修正。lines_of (0,1,0) id バグは fail-close 検出。
relations:
- type: generalizes
  target: K1433
  note: K1433 §3 の t=6 閉形式の 6≤t≤q+1 への一般化。t=6 値 1,919,232 は K1433 出版値と較正済み。条件 (正則性・conic一意・包含一意) は K1433 §7 と同一。
- type: depends_on
  target: K1429
  note: char-free N_i (k=q+1 class: q³(q−1)²/2・k=q−1 class: q³(q²−1)/2) を閉形式の係数に使用。
- type: uses
  target: K1433
  note: 出版census hyperovals.txt (sha 5079a533…) を入力に nucleus 再特定・t-set 全列挙。
artifacts:
- path: research/experiments/ag2q-nc-t-general-t-census-20261129/PROOF.md
  role: proof
  note: 一般t導出・q=8/q=4 全数結果・開示3件
- path: research/experiments/ag2q-nc-t-general-t-census-20261129/out/nc_t_census.json
  role: data
  note: 全計数・多重度・非交検証の構造化データ
scope: q=8 は t=6..9 の全数検査 [EXHAUSTIVE] (入力は出版census)。q=4 は t=4..6 の全数検査。一般偶数q式は K1433 §7 と同一条件つきで q≥16 には主張しない。AG(2,8) の全 t-cap 総数 (t≥7) は未列挙 (hyperoval包含集合のみ)。標準11×11空盤・19 roots・二石root・第三手・S2・全closure class は全時点UNKNOWN・verdict不消費。
evidence: 宣言 39bbd379 (事前登録・publish-then-execute) → kit 0a85ddd3 (8 file)。pure Python・K1433 実装と完全独立 (GF構築から)。2連続実行 byte-identical・fresh_run.sh は出版censusを raw CDN pin から sha 検証取得して全出力 sha 再現。t=6 は K1421/K1429/K1433 出版値と零逸脱。
---

# NC_t^hyp の一般t閉形式と q=8 t=6..9 全数検証

## 主張

1. 条件つき一般偶数q (6≤t≤q+1): NC_t^hyp(q) = q³(q−1)²/2·C(q+1,t−1) + q³(q²−1)/2·C(q−1,t−1)。
2. [EXHAUSTIVE q=8] t=6,7,8,9: 1,919,232 / 1,166,592 / 467,712 / 112,896。多重度1・conic型と非交。
3. [EXHAUSTIVE q=4] t=6: 288 counted = 6×48 unique = #AG6(4)。t=4,5: nucleus型は全て conic 包含。

## 証明概要

nucleus型 S={n}∪S' (|S'|=t−1≥5) が conic C' に含まれるなら |C∩C'|≥5>4 (Bézout) ⟹ C'=C ⟹ n∈C で L1 に矛盾。
k=q class は nucleus∈ℓ∞ でアフィン t-set なし。包含一意性も同様の Bézout 論法。
項の和=集合数はこの一意性 (q=8 で機械全数確認、q=4 では崩壊して 6 倍)。

## 限界

- ~~AG(2,8) の全 t-cap 総数 (t≥7) は未列挙~~ → K1435 で列挙・t=7..10 中間層ゼロ確定 (全 cap hyperoval 包含)。
- 中間層ゼロの一般偶数q化 (q≠8) は未解決のまま (K1435 は q=8 全数のみ)。
- q≥16 への適用は主張しない (不正則 hyperoval 既知存在)。
