# PROOF.md — restladder4-1710z-20261221（K2796）

## 1. 経路構造（K2791 ラダー定理の継承・新規導出なし）

ラダー定理（K2791・PROVED級）: rung_R(rest_n) =
Σ_{s=1}^{R+1} Λ_s·e_{n+R+1−s}（R ≤ n−3）。e_w をトップ項として
抽出するには n+R = w とおく:

  e31: (n, R) = (17, 14) または (18, 13)。

k = R+1 param の exact solve（スケールド Vandermonde）で
トップインデックス idx = R の 2-step 厳密補正（K2792 の
w^(r) 機構）を適用し、既知項（H′e₃₀ + Λ₃e₂₉ + …）を差し引く。

## 2. なぜ K2794 計画の Q₁₆ は死んだか

n=16 では e31 トップに R=15 → k=16 が必要。k=16 の n=16
フィットは 3 サブセット 141% 分散で条件数限界（n=20 の
k=12 限界と同型）。**固定 n で param を深める方向は k=15
（n=16）/k=12（n=20）で尽きている**。代わりに n を上げると
必要 k が下がり（n=17 → k=15、n=18 → k=14）、条件数は
有効域内に戻る。ノイズ窓 j* = (|rung|/7.2e-127)^{1/(n+R)} は
(n+R) = 31 で n によらず ~2.1e4 なので、グリッドを窓内に
収めればよい。

## 3. 観測の整理（すべて COMPUTED・s = 有限計算）

- 較正: e30 は n=17..20 の窓内 k=13..11 で 9.6e-4 の一定
  オフセットで再現（採用値との差は e30 route I 自身の不確かさ
  のスケール）。e29 は 1.3e-4 で再現。
- 収束: route I は jmax ≤ 16000 で 2e-5 分散に収束。
  jmax=20000（窓縁・S/N ~ 6）では 7.9% 分散 — K2791 の
  「相対誤差 ≈ 0.1/S/N(j_max)」則の再確認。
- 交叉: route I 中央値 −261973175.57 vs route II
  −261982589.63、rel 3.6e-5。
- drift step: +0.0010（単調減少の破綴）。e30 コントロール
  （n=17/n=18 両方 −0.096%）と合わせると、採用 e30 の
  ~0.1-0.3% 高バイアスが最も単純な説明。どちらかの決定は
  e32 反転または e30 の第 3 独立経路待ち [OPEN]。

## 4. 格付け

- e31 = −261977882.602451950 は COMPUTED（2 経路・収束・
  較定つき）。誤差バー: 内部分散 ≤ 1.1e-4、e30 依存 0.21 ×
  e30 の不確かさ（~0.3% → ~6e-4）、較正オフセットのスケール
  ~1e-3 を併記。
- 本キットに新規 PROVED 級導出なし。ラダー定理・Λ 機械・
  w^(k)_{k−1} 恒等式・2-step 補正は K2791/K2792 の PROVED 級
  導出を継承。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費。

## 5. 再現

  python3 verify_restladder4.py > outputs/out-restladder4-run1.txt
  python3 verify_restladder4.py > outputs/out-restladder4-run2.txt
  cmp outputs/out-restladder4-run1.txt outputs/out-restladder4-run2.txt

依存: verify_restladder3.py（../restladder3-1710z-20261221/）・
e19nineteenth.py。prec130・純 Decimal・決定性。実行 ~40 秒
（K2794 全検証の再実行を含む）。
