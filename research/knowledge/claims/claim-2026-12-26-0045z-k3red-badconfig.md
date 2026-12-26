# claim 2026-12-26 0045z: k3red-badconfig

- **status: CLOSED**
- session: 2026-12-26 0045z fastlane
- lane: 円整数論（K3318 残課題「K3-RED 不等式の全称証明」）

## claim

K3-RED 不等式（k=3 type d: D := 2·max(X, Y₁+Y₂) − U_full ≥ 6・type c は
座標swapで帰着）の全称証明に向けた構造還元と整数論的強制:

1. **RED-BAD**: D < 6 ⟺ bad config B1–B4（z, D_x, D_y の有限 4 形）の
   いずれかであることの全称証明（恒等式・L-PAR・L-Z0・L-CONC・L-AUTO
   による還元）。
2. **Q3-C**: 同円上の整数 2 点の x 距離 g が c の既約分母に q0 | 2g を
   強制すること、特に g = 3 ⟹ c = 1/3 または 2/3（q0 = 3）であることの
   全称証明（弦方程式・分母解析）。B3/B4 の (3,0) 形は q0 = 3 強制。
3. **AO**: M 奇・3∤M・M ≡ 1 (mod 3)・二平方和のとき、q0 = 3 の
   両クラスのサイズが表現ペア数 P(M) と厳密に一致すること
   （各ペアが各クラスにちょうど 1 点寄与）の全称証明。
   系: k=3 ⟺ P(M) = 3 ⟺ M = p²q / p⁵ 型。
4. **TRIPLE-NEG（発見）**: k=3 条件を外すと不等式は偽: 残差適合
   トリプルに D = 4 < 6 がちょうど 14 件（M ≤ 1e7・q0 ≤ 149・奇数帯のみ）、
   すべて (z, D_x, D_y) = (−2 or −4, 3, 0)・q0 = 3・P(M) ∈ {4, 6, 8}。
   「ちょうど 3」条件が本質であることの明示的反例。
5. **FACT**: M = p²q 型で R-gap 9（x-gap 3）は混合 mod-3 型限定で
   (α±β)·|a(α±β) ± b(α∓β)| = ±9 に因数分解され、|α±β| ∈ {1,3,9} が
   強制されることの導出と全 gap-9 クラスでの機機確認（0 例外）。

並走注意: 反映前に最新 main を取り直す。K番号は仮に K3320
（push 直前に再確認）。kit は新規 research/experiments/k3red-badconfig-0045z-20261226/
（scripts/k3d_analysis.js・k3q3_verify.js・outputs・README・MANIFEST）。

## 結果（CLOSE 時に追記）

## 結果（CLOSE 時点）

- 1–3・5（RED-BAD・Q3-C・AO・FACT）はすべて全称・初等証明で確立
  （K3320 に証明本文）。4（TRIPLE-NEG）は有限列挙による明示的反例
  14 件（奇数帯のみ・M ≤ 1e7・q0 ≤ 149・すべて (−2 or −4, 3, 0)・
  q0 = 3・P(M) ∈ {4, 6, 8}）で「ちょうど 3」条件が本質と確定。
- 機械確認（k3d_analysis.js census 逐語移植 + k3q3_verify.js 独立実装）:
  恒等式は k=3 類 142,258（奇 70,954 + 偶 71,304）・compatible
  トリプル 4,591,100（2,630,388 + 1,960,712）件で idfail 0。
  D ≥ 6 は k=3 類で違反 0（minD 6 奇 / 10 偶）。E-AO 89,772 個
  0 失敗・E-FACT 104 クラス 0 例外・E-KER (3,0) サブセットは
  z ≤ −50 で脱出。
- 残る未完（次課題）: B1–B4 の全称排除。優先順位は
  (a) (3,0) カーネルの FACT 族 grind（|α±β| ∈ {1,3,9} ×
  S 差 ≥ 12 × argmax/argmin × z ∈ {−2,−4} の線形方程式系）、
  (b) B1 非対称枝の Diophantine 系 v(W−v) = e(2m+e)、
  (c) B2 の (z=2, D_x=1) 未観測予想。
- K 番号は K3320 を使用（push 直前に items/ の最新コミットで
  K3319 まで使用済み・K3320 の空きを再確認済み）。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。
