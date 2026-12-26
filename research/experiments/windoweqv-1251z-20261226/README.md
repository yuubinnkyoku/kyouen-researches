# windoweqv: WINDOW-EQV + CLASS-SIGN-SQ — window=order（全j双方向）とクラスの2-ray符号特徴付け

- 日時: 2026-12-26 1251Z（fastlane セッション・K3467）
- 前段: K3461（J-FAM-AUTO-MN）・K3463（PRIM-CHAR）・K3464（PRIM-CHAR-2）・
  K3466（LADDER-CLASS・h ≤ 9999 全数検証）
- 入力: 出版済み kfam-1113z-20261226/scripts/ksmall-lib.js
  （git blob sha1 90e389a734ad839d645ec625cd094308e8674cae と byte 照合・無変更）。
  候補生成・whyTB・repRoster・goodPairsFromRoster は出版版そのまま。

## 主結果（証明は K3467 本文）

族 j の記号: k = jh+1, R = 2k²−2k+1, N = kR, F·G = N,
F ≡ G ≡ k (mod j), t = (F−k)/j ≥ 1, b = (G−k)/j ≥ 1, F ≤ G。

1. **WINDOW-EQV（全称・証明済み・k ≥ 5）**:
   **F ≥ 2k ⟺ b < kh ⟺ t+b < kh**。
   R は奇数なので F = 2k は N を割れず、また F = 2k−1 も
   R ≡ 1−k (mod 2k−1) から不成立。b < kh ⟺ G < k²・
   t+b < kh ⟺ F+G < k²+k（jkh = k²−k）。
   K3466 ORDER-AUTO（j=1・片方向）の全 j 双方向化。
   pipeline の window フィルタは order 条件そのもので、情報を失わない。
2. **Y3-CLOSED-ALLJ（全称・証明済み・全 j・window 外も含む）**:
   parity 解（t ≡ b mod 2）すべてで
   - k | tb は自動（KDIV-AUTO-J: FG ≡ 0 mod k と gcd(j,k) = 1）、
   - MN 恒等式 m+n = U は族 j の基本関係から自動（MN-AUTO-J）、
   - disc = (n−m)² は自動平方、
   - y3 = kh − y2 = (jh+1)h − (t+b)/2 が積分枝と厳密一致（自動積分）、
   - 他枝は A3/(2h) = (A1−2kh²)/(2h) で、積分 ⟺ 2h | A1 ⟺ kx = 0
     （primitivity で不可能）。
3. **CLASS-SIGN-SQ（全称・証明済み・Family A・j=1 帯）**:
   good pair はすべて o² ≡ A1² (mod 4h²)（ノルムから自明）。
   primitivity により各奇素数 p^a ∥ h の符号 ε_p（o ≡ ε_p A1 mod p^{2a}）
   が well-defined になり、
   **inClass ⟺ ε_p が全素数で一致 ⟺ o ≡ ±A1 (mod h²)**。
   クラスは 2 つの ray {o ≡ +A1 mod h²} ∪ {o ≡ −A1 mod h²} に分解。
   - Z1, Z2 は +ray、Z3 = (|A3|, y3) は −ray
     （A3 < 0 は j=1 の全除数分割で証明済み: tb ≤ (√N−A)² と
     8h⁵+16h⁴+12h³+3h² > 0）。
   - 系: h 素数 ⟹ クラス = good pair 全体（nGP = inClass）。
     ngp ≠ inClass は混合符号 pair であり、h ≤ 999 の 85 例はすべて合成数 h。
   - K3466 の残課題（クラス過剰の除数論的特徴付け）は
     「ray 過剰」の問題に尖鋭化。

## 機械検証

- **windoweqv-12-400.json**: j ≤ 12, 1 ≤ h ≤ 400 の族 j 全解 9748
  （parity 4832）。k ≥ 5 の 9745 解すべて（parity フィルタなし・
  window 内外両方）で双条件が完全一致（violB = violTB = 0）。
  k < 5 の 3 解は定理の境界どおり（(j,h) = (1,3), (3,1) は
  window 内だが t+b ≥ kh）。
- **y3closed-12-400.json**: j ≤ 12, 4 ≤ h ≤ 400 の parity 解 4828
  （window 内 4089・外 739）で core 違反 0
  （kdiv・MN・disc-square・y3 閉形式・他枝 = A3/2h）・
  window 内 order 違反 0（b ≥ kh も t+b ≥ kh も 0 例）。
  window 外 739 解は全例 b ≥ kh（WINDOW-EQV (i) の裏面）。
- **classsign-999.json**: h ≡ 3 mod 4, h ≤ 999 の pre-ladder 候補 992・
  good pair 3133（クラス要素 3029・クラス外 104）。
  good-pair 合同違反 0・符号未定義 0・
  **inClass ⟺ 定数符号の不一致 0（3133/3133）**・
  クラス外 104 pair は全て混合符号。
  セクター: Z1: 992, Z2: 992, Z3: 992（A3 < 0 全例）, Z4+: 24, Z4−: 29、
  p^{2a} レベル混合のクラス要素 0。
- **survey999.json**: ladder-reduce-survey（K3466 ladder-census の
  h ≤ 999 での独立実装による再現）。992 候補・witness 942・
  失敗 50（全て classSize: inClass 4:48, 5:1 (h=543, t=1042, b=202096),
  6:1 (h=127, t=1824, b=2004)）・wit⟺inClass=3 不一致 0・
  y3/order/A3/disc 違反 0。ngp ≠ inClass 85 例（witness 80・fail 5）・
  ngp 分布 3:862, 4:110, 5:13, 6:7。

## Z4 プロファイル（否定結果・有限観察）

50 失敗のクラス過剰要素 53 個のガウス素因数プロファイル a(Z4) について、
a4 = a1+a3−a2 / a2+a3−a1 / a1+a2−a3 / a3+a4 ≡ a1 (mod 2) /
a3+a4 ≡ a2 (mod 2) の全仮説が 53 個中 51 個で不成立。
前セッションに観測した h=223, t=3546 での XOR 一致は偶然。
Z4 は全て定数符号（+ray 24・−ray 29）で、符号ベクトルでは
Z1/Z2/Z3/Z4 を区別できない。ray 過剰の発生条件は未解決（次課題）。

## 再現手順

```sh
node scripts/window-eqv-verify.js 12 400 > outputs/windoweqv-12-400.json
node scripts/y3closed-window-check.js 12 400 > outputs/y3closed-12-400.json
node scripts/class-sign-verify.js 999 outputs/classsign-999.json
node scripts/ladder-reduce-survey.js 999 outputs/survey999.json
```

## ファイル

- `scripts/window-eqv-verify.js` — WINDOW-EQV 双条件の全解検証
- `scripts/y3closed-window-check.js` — Y3-CLOSED-ALLJ core 検証（window 内外の分離付き）
- `scripts/class-sign-verify.js` — CLASS-SIGN-SQ の全候補・全 good pair 検証
- `scripts/ladder-reduce-survey.js` — ラダー失敗全レコードサーベイ
- `scripts/ksmall-lib.js` — 出版版そのまま（blob sha1 90e389a7…）
- `scripts/lib-extra.js` — factorBig ほか（出版 lib に無い抽出）
- `outputs/windoweqv-12-400.json` / `outputs/y3closed-12-400.json` /
  `outputs/classsign-999.json` / `outputs/survey999.json` — 上記 4 実行の出力
- `MANIFEST-sha256` — 全ファイルの sha256（MANIFEST 自身を除く）

## スコープと注意

- WINDOW-EQV / Y3-CLOSED-ALLJ / CLASS-SIGN-SQ / A3-NEG は
  **全称・初等証明付き**（K3467 本文）。機械検証は証明の転写ミスに
  対する独立検証であり、有限計算を全称の根拠にはしていない。
- Z4 プロファイル仮説の不成立は h ≤ 999 の有限観察。
- ray 過剰の特徴付けは未解決（次課題）。多重度の非有界性
  （K3452 未解決 2）への鍵として期待。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費。check.py/build.py は
  repo checkout なしのため未実施（慣例開示）。
