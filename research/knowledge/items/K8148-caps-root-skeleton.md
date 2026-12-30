---
id: K8148
title: P の実根骨格 — 半整数符号定理 (Lemma S: sign P(k+1/2) = (−1)^fl·sign(k²+2k−2n−5/4), K8146 積形式から全称証明) + 内部区間偶奇骨格系 (唯一の奇数区間 I_⌊√(2n+9/4)−1⌋) + 最終区間偶奇の mod 4 法則 + Sturm 完全センサス jk=2..40 両族 (全根数 {0,1,2}・above_jk = 1・twos 窓法則) + side rule・衝突必要条件の2予想
kind: proposition
status: verified
topics: [fixed-width, caps-counting, root-structure]
aliases: [root-skeleton, half-integer-sign-theorem]
relations:
- type: builds-on
  target: K8146
  note: Lemma S は積形式 P = 2^half·B·O_n + FF(t−half−1, fl)·(t²+t−2n−2) の直接帰結 (O_n(k+1/2) = 0 で第1項が消え、骨格点上の P の値が第2項のみで陽に決まる)。恒等式は jk=2..60 両族で機械確認
- type: related
  target: K8145
  note: K8145 が明示的に主張外とした「Sturm 根構造の全 jk 定理」の入口。閾値根の一意性 (above_jk = 1, jk ≥ 3 両族) が全実根センサスの一部として構造的に確認された
- type: related
  target: K8144
  note: P(jk) < 0 (系2の前提) は閾値キットの既知事実であり、本センサスで jk=2..40 両族を再確認
artifacts:
- path: research/experiments/caps-root-skeleton-20261230/README.md
  role: proof
  note: Lemma S・系1・系2 の証明とセンサス・予想 C1/C2 の構成・twos 窓法則
- path: research/experiments/caps-root-skeleton-20261230/scripts/root_skeleton.py
  role: verifier
  note: census (Sturm 厳密根数 + Lemma S 恒等式 jk=2..60) / laws (偶奇・反転位置・最終区間 mod 4・side rule・衝突条件) の2段
- path: research/experiments/caps-root-skeleton-20261230/output/root_skeleton_census.json
  role: evidence
  note: 78 行センサス (骨格符号・区間別根数・below/above・sign_at_jk・恒等式確認)
- path: research/experiments/caps-root-skeleton-20261230/output/root_skeleton_identity_ext.json
  role: evidence
  note: Lemma S 恒等式 jk=41..60 両族 (拡張帯)
- path: research/experiments/caps-root-skeleton-20261230/output/root_skeleton_laws.json
  role: evidence
  note: 法則検証統計 (parity 0 違反・side 378/380・衝突偽陰性 0) + twos 窓
- path: research/experiments/caps-root-skeleton-20261230/MANIFEST.sha256
  role: manifest
scope: "w=3。定理として主張: Lemma S (sign P(k+1/2)、k=1..fl、全 jk)、系1 (内部区間の偶奇骨格と唯一反転位置 ⌊√(2n+9/4)−1⌋、全 jk)、系2 (最終区間 (fl+1/2, jk) の偶奇、全 jk)。有限完全列挙として主張: jk=2..40 両族の Sturm センサス (区間根数 {0,1,2}・根数1区間=反転区間・above_jk=1・below)。予想として主張 (主張過大禁止): side rule C1 (378/380)・衝突必要条件 C2 (偽陰性 0・偽陽性 14)・twos 窓法則。主張しないこと: 区間根数上界 2 の全称証明・侵食時刻の閉形式・side rule の厳密化・新規閾値・cross(jk) オフセット帯 23..60・w ≥ 4・d=1/d=0・11×11・ゲーム勝敗。"
evidence: "census+laws 2段 fail-closed (~250秒): Lemma S 恒等式 156 例 (jk=2..60 両族) 全 PASS・偶奇骨格 78 行 0 違反・反転位置 ⌊k*⌋ 一致 (k=0 点は Lemma S 対象外・cross jk=8,10 の I_0 追加反転は例外と明記)・最終区間 mod 4 法則 (偶 jk≥8: jk≡2 (mod 4)、奇 jk≥11: jk≡3 (mod 4)、n≤7 は一般式)・根数 {0,1,2}・above_jk=1 (jk≥3 全て)・P(jk)<0 78/78・side rule 378/380・衝突条件 偽陰性 0。検証器: caps-root-skeleton-20261230"
---

# K8148: P の実根骨格 — 半整数符号定理と完全センサス

## 定理部分 (全称・証明つき)

**Lemma S (半整数符号定理)。** n = jk−2, fl = ⌊n/2⌋ とおく。K8146 積形式
P = 2^half·B·O_n + FF(t−half−1, fl)·(t²+t−2n−2) で O_n(k+1/2) = 0
(k = 1..fl) なので

  P(k+1/2) = FF(k−half−1/2, fl)·(k²+2k−2n−5/4)

k ≤ fl ≤ half により FF の全因子が負なので
sign P(k+1/2) = (−1)^fl·sign(k²+2k−2n−5/4)。機械確認 jk=2..60 両族。

**系1 (内部区間偶奇骨格)。** quad_k = k²+2k−2n−5/4 は k ≥ 0 で狭義
単調増加なので、骨格点間の sign P の反転は k = ⌊k*⌋ (k* = √(2n+9/4)−1)
でちょうど1回。よって内部区間 I_j = (j+1/2, j+3/2) のうち I_{⌊k*⌋}
のみが奇数個の実根を持ち、他はすべて偶数個。

**系2 (最終区間の偶奇)。** Lemma S で sign P(fl+1/2) が明示的、
P(jk) < 0 (閾値キット既知・本センサスで 78/78 再確認) より
(fl+1/2, jk) の根数の偶奇が決まる。偶 jk ≥ 8 では quad_fl = (n−5)(n+1)/4
より奇数個 ⟺ jk ≡ 2 (mod 4)、奇 jk ≥ 11 では quad_fl = (n²−6n−8)/4
より奇数個 ⟺ jk ≡ 3 (mod 4)。n ≤ 7 は一般式で処理。

## センサス (Sturm 厳密・jk=2..40 両族)

- 全内部区間の根数は {0, 1, 2} のみ。根数 1 の区間は反転区間
  I_{⌊k*⌋} ちょうど1つ。
- **above_jk = 1**: jk ≥ 3 両族すべてで (jk, ∞) の根は閾値根ちょうど
  1個。閾値根の一意性が全実根配置の中で構造的に確認された。
- (−∞, 1/2): num 族 jk ≥ 6 で 1 根 (t ≈ 0.45)、cross 族 jk ≥ 11 で
  1 根 (t ≈ 0.47)、cross 族 jk=6..10 は I_0 に 1 根。
- **twos 窓法則 (経験則)**: 2根区間は反転位置より上の偶数 j
  (内部区間登場時 jk = 2j+4 に誕生、jk 増大で下から侵食消滅:
  j=6 → jk=26 以降, j=8 → jk=35, j=10 → jk=40) ∪ 直下の奇数
  j = k*−1 の jk 窓 (j=1: jk=6..12, j=3: jk=14..19, j=5: jk=26..27)。

## 予想 (機構つき・未証明と明示的に区別)

- **C1 (side rule)**: 極 k+1/2 の近傍根は (−1)^k·quad_k > 0 で右側。
  導出: δ_k = −P(t0)/P'(t0) の1次線形化と B(k+1/2) = k+2.5−2jk·k < 0。
  378/380 一致 (不一致は侵食直後の |δ| 大の極)。
- **C2 (衝突必要条件)**: I_j が 2 根なら δ_j > 0 > δ_{j+1} かつ
  δ_j − δ_{j+1} < 1。偽陰性 0。偽陽性 14 は境界帯
  δ_j − δ_{j+1} ∈ (0.55, 0.97) の線形化誤差。

## 残る未解決

区間根数の上界 2 の全称証明・侵食時刻の閉形式・C1 の厳密化
(G' 補正項の制御)。

[キット](../../experiments/caps-root-skeleton-20261230/README.md)
