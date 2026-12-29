---
id: K3730
title: "K3719 corrigendum (検証): j_max 公式は t≡1(4) で全滅 — 予測死亡行 27/27 (t=5,9,13, b=1) が予測位置を超えて生存し K3728 の FIT フロアに安定 (行は有限 jm で死なない)。band 外→PURE も (b,m)=(1,1) で偽 (m=1 は A_{t+2} oracle 行、検証器の range(2,..) で一度も未検証)。検証器の 2 穴を特定: (A) m=1 スキップ、(B) 「キャップまで生存ならパス」で t=5,9,13 は replica BAD=0 のまま修正チェックで 4/8/12 行違反。t=11 (≡3(4)) への外挿も b=1 の 6/11 行で失敗 → j_max 公式は実質 t=7 のみで本検証されていた。z0 テント公式 (t=5,9,13 全行一致) と t=7 (K3713 スコープ、b=1..6 帯内 53 行 0 失敗) は無傷"
kind: verification
status: verified
topics: [grundy, residual-games]
aliases: [K3719 corrigendum, j_max failure at t=1 mod 4, cap-skip verifier hole, m=1 unchecked hole, t=11 extrapolation failure, rows never die for t=1 mod 4]
relations:
- type: corrects
  target: K3719
  note: "j_max 公式 (t≡1(4) 全ケース) と band 外→PURE ((1,1) 行) を反証。z0 公式・(1,2) 行 A-oracle 法則・t=7 側は無傷 (再検証済み)"
- type: related
  target: K3728
  note: "t≡1(4) で行が死なない正しい構造は K3728 (W2) FIT フロア窓。corrigendum 後の j_max の正しい一般形は K3728/K3731 の jm/f 公式 (ライン座標は T 座標の j−1)"
- type: related
  target: K3713
  note: "t=7 に限定すれば K3713 の公式は b=1..6 帯内 53 行の再検証で全て一致、無傷"
- type: depends_on
  target: K3717
  note: "(1,1) 行 = A_{t+2} oracle 行 (証明済み)。t≡1(4) では alive 半直線となり band 外→PURE 主張の直接反例"
artifacts:
- path: research/experiments/cm7-k3719corr-0015z-20261229/verify_k3719_corrigendum.py
  role: verifier
  note: K3719 予測式の正確な複製による反証 (C1: 27/27)、穴の実証 (C3/C4)、t=11 外挿失敗 (C5)、t=7 再検証 (C6)、z0 生存確認 (C2)
- path: research/experiments/cm7-k3719corr-0015z-20261229/output/verify_k3719_corrigendum.txt
  role: log
  note: 検証ログ (engine pin 447f639d)
- path: research/experiments/cm7-k3719corr-0015z-20261229/verify_odd_lines_replica.py
  role: verifier
  note: K3719 の verify_odd_lines.py のレプリカ (BAD=0 を再現、穴 B の対照実験に使用)
- path: research/experiments/cm7-k3719corr-0015z-20261229/NOTES.md
  role: notes
  note: §2 corrigendum 詳細 (反例表・2 つの穴・教訓)
date: 2026-12-29
---

# K3719 corrigendum: j_max 公式の t≡1(4) 全滅と検証器の 2 穴

## 反証された主張 (K3719、t=5,9 出版分)

K3719 の予測式 (verify_odd_lines.py から正確に複製) を engine (pin
447f639d) と突き合わせた結果:

- **[C1] j_max 公式は t≡1(4) で全滅**: t=5,9,13 (b=1、帯内 m∈[2,s+1]) の
  予測死亡行 27/27 が、予測インデックス jm_pred+1..+3 の全列で非 PURE
  (生存)。行は有限 jm で死なず、K3728 (W2) の FIT フロア
  (s≡2(4)、f(m)=s/2−2⌊(m+1)/4⌋) に安定する。出版時に正しかったのは
  (b,m)=(1,2) の「t≡1(4) → 永遠に alive」特殊ケースのみ。
- **[C3] band 外 → PURE は (b,m)=(1,1) で偽**: m=1 行は A_{t+2} oracle 行
  (K3717、証明済み) で、t=5,9,13 いずれもライン j=0..5 で alive。
  検証器は m を range(2, ...) で走査しており m=1 は一度も検証されて
  いなかった (穴 A)。
- **[C5] t=11 (≡3(4)) への外挿も失敗**: b=1 の 11 行中 6 行
  (m=7,8,9,10,11,12) で jm_pred ≠ jm_actual (例: m=8 予測 7 vs 実測 9)。
  t=5,9 は [C4] の穴で空振り、t=7 は一致 — つまり j_max 公式は実質
  t=7 の一点でのみ本検証されていた。t≡3(4) 内でも t について一様ではない。

## 検証器の 2 つの穴 (BAD=0 が空振りだった原因)

- **穴 A**: m の走査が range(2, mmax+1)。m=1 (band 外主張の反例行) が
  全く未検証。
- **穴 B**: 違反判定条件が jm_actual < jcap を要求。キャップまで生存する
  行 (jm_actual == jcap) は予測と無関係にパスする。t=5,9,13 のレプリカは
  BAD=0 のまま、修正チェック (jm_pred < jcap かつキャップまで生存 → 違反)
  ではそれぞれ 4, 8, 12 行が違反。
- 教訓: 死亡予測 (jm_pred < jcap) は「キャップ内で死亡が観測されない」
  時点で反証扱いにすべき。BAD=0 は「予測と整合」ではなく
  「予測が検証不能のまま放置された」ことを意味しうる。

## 無傷だった主張

- **[C2] z0 (テント型 + フロア) 公式**: t=5,9,13 の帯内全行で j=0 の頭と
  一致 (BAD 0)。corrigendum 不要。
- **[C6] t=7 (K3713 のスコープ)**: b=1..6、帯内 53 行・帯外含む全走査で
  0 失敗。K3713 および K3719 の t=7 部分はそのまま有効。

## 正しい一般形への接続

t≡1(4) (s≡2(4)) では行は死なず FIT フロアに安定 (K3728 (W2))。
t≡3(4) (s≡0(4)) では行は有限 jm で死亡し、その値は K3728 (偶数行) と
K3731 (奇数行 jm=⌊(s+m)/2⌋−[m≡1(4)]) で与えられる。ライン座標と
T 座標の変換は j_line = j_T − 1。K3719 の j_max 公式を引用する場合は
この corrigendum を付すこと。

## エピステミック定型

[C1][C3][C5] は有限反例による反証 (予測死亡位置を超える生存列の
明示的列挙) であり、この限りで厳密。「行が永遠に alive」は有限窓
(j≤26、z≤70) 内の観測であり全称主張ではない (K3728 が z≤300 まで
拡張検証済み)。pinned engine model 447f639d 内。11×11 空盤への含意は
主張しない。11×11 空盤 UNKNOWN 不変。verdicts 不消費。全行
adoption-pending scratch。WIN/LOSS 判定は chain-owner 専権。
check.py / build.py 未実行 (PC 到達不可、scheduled task)。
