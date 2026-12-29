---
id: K8059
title: d≥2 内 d3champ 順位公式 rank = q − a* と侵入者閾値列 (w=3: 10/28/73/179/421)
kind: proposition
status: proved
topics: [fixed-width, caps-counting, verification]
aliases: []
relations:
- type: extends
  target: K8053
  note: 全クラススコープの merge theorem に対し d≥2 制限スコープの順位公式を与える。crit2 の a 単調性 (命題・傾き恒等式) と定理T (X wedge) を利用
- type: extends
  target: K8058
  note: 補題DOM (Φ全d厳密減少・非ラダークラス支配) と CF1 (B(2,2)天井) を系R の証明の部品として利用。本項目の M1/M2 はこれらの独立回帰検証であり新規主張ではない
- type: extends
  target: K8052
  note: 定理C/E を用いた順位公式の全称証明 (d≥2 スコープ)
- type: cross-check
  target: K8060
  note: 同時出版の並走項目 (36秒差・K番号衝突後彼らがK8060に再採番)。同一順位公式 (彼らの rank = 2+m ≡ 本項目の rank = q−a*、a* = a_min)。**訂正: 本項目のアセンブリ証明の非ラダー経路 (K8058-u4 DOM の天井 max{B(2,2),B(4,1)}) はケース3 (w=3, q≥28, B(4,1)>Φ(3)) で不十分だった — K8060 のラダー専有補題 (S(4,2) 自明負恒等式+アンカー優占) がこの gap を閉じ、rank 公式は全ケースで確定。本項目の 42レース (q=4..10) はケース3 を含まず、K8060 の 85レースがケース3 を含めて公式を列挙検証**
- type: related
  target: K8051
  note: crit のフラクタル再帰 crit2 の順位構造 (1830z ノートの有限検証を機械検証)
artifacts:
- path: research/experiments/caps-crit2-ranks-20261229/README.md
  role: proof
  note: 系R のアセンブリ証明 (4場合分け、各部品を K8052/K8053-u3/K8058-u4 にクレジット) + 閾値列の計算
- path: research/experiments/caps-crit2-ranks-20261229/scripts/verify_crit2_ranks.py
  role: verifier
  note: M1-M7 fail-closed 機械検証 (42レース全列挙・広グリッド q=4..12,w=3..40)
- path: research/experiments/caps-crit2-ranks-20261229/output/crit2_ranks_verification.json
  role: data
  note: 全ゲート詳細・42レース順位分布
- path: research/experiments/caps-crit2-ranks-20261229/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ
- path: research/log/2026-12-29-1830z-fast-lane-caps-crit2.md
  role: data
  note: crit2 閉形式の最初の定式化と有限検証
scope: "行プロファイル軸 (行内位置不使用)。全q≥4・w≥3の全称定理 (系R)。j≥3閾値は正確な有限計算であり全称証明ではない。一般d≥3ラダー単調性・a*漸近公式・U4/U5全クラススコープ順位・q≤3・w=2 は主張しない。"
evidence: "アセンブリ証明 (README完全記述、K8052定理C/E + K8053-u3補題D/命題/定理T + K8058-u4補題DOM/CF1 に各部品をクレジット) + 機械検証: M4 42レース全列挙で rank==q−a* (分布{3:41,4:1})、M6 a*閾値境界 (w=3: 10/28/73/179/421、w=4/5/6: 18/31/47)、M3 crit2閉形式+a単調性、M1/M2 は K8058-u4 DOM/CF1 の独立回帰、M5 は K8053-u3定理T の独立回帰、M7 crit2タイなし。"
---

q ≥ 4 (t = q−1)、w ≥ 3 に対する新規結果:

**系R (d≥2 内 d3champ 順位公式・全称)**: 欠損 ≥2 全プロファイル中の d=3 チャンピオンの
順位は rank = q − a*、a* = min{a∈[0,q−3] : crit2(a) > 0}、crit2(a) = B(a,q−2,(q−1)^{w−2}) − Φ(3)。
証明は出版済み結果のアセンブリ: 欠損≥4 は定理C (K8052) + Φ単調減少 (K8058-u4 DOM)、
欠損3 非チャンピオンは定理C、欠損2 非ラダーは K8058-u4 DOM (B < max{B(2,2),B(4,1)}) +
CF1 (B(2,2) < Φ(3))、欠損2 ラダーは crit2 の a 厳密単調性 (K8053-u3 命題) で尾集合化。
Φ(3) を上回る d≥2 プロファイルは {d2champ, A} ∪ {(a,q−2) : a ≥ a*} に限り rank = q − a*。
K8053-u3/K8058-u4 の順位公式 (全クラススコープ・d=1 ラダーで数える・rung (4,1) まで) と
補完的な d≥2 スコープ版で、**全ランク j を一括扱う** (K8058-u4 が次課題とする W5 wedge
= rung (5,1) 以降も決定)。

**侵入者閾値列**: m(w,q) = #{a : crit2(a)>0} は w=3 で q = 10, 28, 73, 179, 421 と段階増加
(rank = 3+j、**d3champ の d≥2 内順位は q で非有界**、q=500 で rank 8)。
j=1 は K8053-u3 定理T、j=2 は K8058-u4 が3次式符号交代で証明済み。
**j=3..5 (q = 73, 179, 421) は新規データ** (crit2 閉形式による正確な計算、全称証明ではなく
有限計算と明示) で、K8058-u4 の次課題 W5 wedge (B(5,1) vs Φ(3)) の直接入力:
w=3 で B(5,1) > Φ(3) の初出は q = 73。w=4/5/6 は a*=q−4 の初出 q=18/31/47 (K8053-u3 と一致)。

主張しないこと: j≥3 閾値の全称証明、一般 d≥3 ラダーの座標単調性、a* 漸近公式、
U4/U5 の全クラススコープ順位 (K8058-u4 のスコープ)、q ≤ 3、w = 2。

[証明・検証](../../experiments/caps-crit2-ranks-20261229/README.md)
