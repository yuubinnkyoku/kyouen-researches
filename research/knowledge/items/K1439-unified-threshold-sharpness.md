---
id: K1439
title: "hyperoval 切断の統一閾値: u(S)=|H∩ℓ∞| は t ≥ (q+2−hinf)/2+1 [PROVEN T6]・閾値は改善不能 [PROVEN-constructive T7]・8 パート完全列挙 1,312,234 subset [EXHAUSTIVE]"
kind: proposition
status: proved
topics: [geometry]
aliases:
- "[PROVEN・全称 T6] PG(2,q), q 偶数、hyperoval H、チャート ℓ∞、hinf=|H∩ℓ∞|∈{0,2}、S ⊆ H∖ℓ∞, |S|=t に対し、t ≥ (q+2−hinf)/2 + 1 なら u(S)=hinf。特に hinf=2 では t ≥ q/2+1 で十分 (K1437 T2 の仮定 t ≥ q/2+2 を hinf=2 で 1 改善)、hinf=0 では t ≥ q/2+2 (T2 を回収)。"
- "[PROVEN-constructive・全称 T7] t₀=(q+2−hinf)/2, d*∈ℓ∞∖H。d* 方向の (q+2−hinf)/2 本のアフィン secant の各々から 1 点ずつ選ぶ S は cap で |S|=t₀ かつ u(S) ≥ hinf+1。ゆえに T6 の閾値は改善不能。K1438 T5 は T7 の hinf=0 側。"
- "[EXHAUSTIVE] q=8 regular / q=16 regular・monomial σ=8・Lunelli-Sce × secant(hinf=2)/external(hinf=0) の 8 パートで H∖ℓ∞ の全部分集合 (計 1,312,234) を完全列挙。T6 違反 0。t=t₀ 違反数 70/198/2790/8432/2790/8432/3462/8264。LS は非正則 (円錐最大交点 8<17・機械証明) で統計も regular と異なる独立確認。"
relations:
- type: extends
  target: K1437
  note: T2 (u=|H∩ℓ∞| 補題) を hinf 別に精密化。T2 は T6 の hinf=0 側の系。hinf=2 では仮定を 1 改善。
- type: extends
  target: K1438
  note: T5 は T7 の hinf=0 側の再現。K1438 残務 2 (hinf=2 側の最適性) を T6+T7 で閉鎖。
- type: extends
  target: K1435
  note: q=8 観測「t ≥ 6 で u=|H∩ℓ∞|」は hinf=2 では t ≥ 5、hinf=0 では t ≥ 6 に精密化。q=8 secant chart の全 t=5 部分 (56 subset) が u=2 を確認済み。
artifacts:
- path: research/experiments/ag2q-hinf-unified-threshold-sharpness-20261129/PROOF.md
  role: proof
  note: T6/T7 証明・帰結・限界・開発バグ開示
- path: research/experiments/ag2q-hinf-unified-threshold-sharpness-20261129/probe_k1439.js
  role: probe
  note: 決定的・乱数不使用。8 パート全部分集合列挙・T6/T7 検査・円錐非正則性機械証明
- path: research/experiments/ag2q-hinf-unified-threshold-sharpness-20261129/verify_k1439.py
  role: verifier
  note: 独立アルゴリズム (方向別 secant バケット二重点検査)・別 GF 実装・89/89 ALL_OK
- path: research/experiments/ag2q-hinf-unified-threshold-sharpness-20261129/out/probe_k1439.json
  role: data
  note: 公式出力・3 走 byte 一致 (sha256 1a644a7d…)
- path: research/experiments/ag2q-hinf-unified-threshold-sharpness-20261129/MANIFEST.md
  role: manifest
  note: 全 8 ファイルの sha256 表
- path: research/experiments/ag2q-hinf-unified-threshold-sharpness-20261129/fresh_run.sh
  role: reproduce
  note: 約 55 秒で probe+verifier+決定性双対を全再現
scope: 'T6/T7 は全称 [PROVEN]。t ≤ t₀ での u の最大値の一般式: regular hyperoval × secant chart (hinf=2) は K1440 C1 で閉形式 max_u(t)=q+2−2^⌈log₂ t⌉ に閉鎖済み。external chart (hinf=0)・非正則 hyperoval は未解決 (q=16 hinf=0 で max_u=min(q+1,2(t₀+1−t)) が t≥3 で観測されるが q=8 t=4 で反例気味のずれ、未主張)。q ≥ 32 の非正則 hyperoval (Subiaco/Adelaide 等) の witness 数値検証は未実施 (全称証明には不要)。標準 11×11 空盤・19 roots・二石root・第三手・S2・全 closure class は全時点 UNKNOWN・verdict 不消費。'
evidence: 宣言 fe3d932a (HEAD pin 9d7b9b1a・事前登録表・実行順序開示) → kit 098ef653 (probe) + 84df915e (残り 8 ファイル) → fetch-back 9/9 byte-exact (MANIFEST sha 照合) → 完了log。probe 3 走 byte-identical・SEED=73003 は規約継続の名目のみ (乱数不使用)。独立 verifier 89/89 ALL_OK・2 走 byte 一致。宣言の事前登録表と実測の偏差ゼロ。
---

# K1439: 統一閾値とシャープネス

## 主張

1. **T6 [PROVEN・全称]**: u(S)=hinf は t ≥ (q+2−hinf)/2 + 1 で十分。
   hinf=2 では t ≥ q/2+1 (T2 を 1 改善)、hinf=0 では t ≥ q/2+2 (T2 を回収)。
   証明: d∉H 方向のアフィン secant は H∖ℓ∞ の (q+2−hinf) 点を 2 点ずつ
   丁度分割 ((q+2−hinf)/2 本)。d 未決定 ⟹ 各 secant の S 点 ≤ 1 ⟹
   t ≤ (q+2−hinf)/2。対偶で T6。
2. **T7 [PROVEN-constructive・全称]**: t₀=(q+2−hinf)/2 で u(S) ≥ hinf+1 の
   cap が常に構成できる (d* 方向の各 secant から 1 点ずつ)。閾値は改善不能。
   hinf=2 では t₀=q/2 で u ≥ 3。
3. 有限検証 [EXHAUSTIVE]: 8 パート完全列挙で T6 違反 0・T7 witness 全成立。
   Lunelli-Sce (非正則) でも成立し、統計は regular と異なる独立確認
   (secant: 3462 vs 2790、external: 8264 vs 8432)。

## 残務

- t ≤ t₀ での max_u(t) の一般式 (K1438 残務 1 を継承)。regular × secant chart は K1440 で閉鎖 (max_u = q+2−2^⌈log₂ t⌉・u(S)=q+2−|T+T| 還元・F₂^h 最小 sumset)。external chart・非正則 hyperoval (Lunelli-Sce secant は t=7,8 で 6 < 10) は未解決。
- q ≥ 32 の非正則 hyperoval に対する witness 数値検証。
- q=16 monomial 候補 24 個すべて円錐テスト regular という観察の一般 q 版
  (Glynn の monomial hyperoval 分類との関係)。
