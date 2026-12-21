# epplus-band — ep+ band の全称負号 (BAND-NEG)・系 E+ 全称化・j=0 flicker クローズ

Session: 2350z 2026-12-20 (fast lane s11). K2748/K2749/K2750 規約を完全に
踏襲: F_j = { +g_{2r} + f_{2k-4-2j} }, r = 1..k-1, 2r != fi;
g(x) = cos x + sin x, f(x) = sin x - cos x (f' = g, g' = -f);
fi = 2k-4-2j; member = g(2r*th) + f(fi*th); ep+ window
th in (pi/(4k-4), pi/(4k-5)), box = f(2k*th) + g(2k*th); h^+ = member - box;
"conditional" iff h^+ has a root inside the OPEN window; c = k - r。

K2750 の OPEN 項目「ep+ band の条件付き不在の全称化」と K2749/K2750 の
OPEN 項目「j=0 flicker パターンの特徴化」をクローズした。

## Results

### (A) 補題 DECOMP [PROVED・全称・機械 1.11e-15]

ep+ 窓で x' = 2k*th - pi/2 とおくと全 member で

    h^+_c(th) = 2 [ sin(c*th)*g(x' - c*th) - sin((j+2)*th)*g((j+2)*th - x') ]

（3 つの原子変換: g(2r*th) = g(2c*th - x')・f(fi*th) = g(x' - 2(j+2)*th)・
box = 2*cos(x')、積和公式 2 sin A g(B) = f(A+B) + g(A-B)）。
注意: g は偶関数でないため「T2 = T1(j+2)（除外メンバーで h ≡ 0）」は
誤り（本セッションで訂正・除外メンバーは 2 sin(fi th) - 2 sin(2k th) に
退化するだけで恒等的に 0 ではない）。

### (B) 定理 BAND-NEG [PROVED・全称]

全 j >= 0, k >= j+3, 1 <= c <= j+1（band）で h^+_c < 0 が ep+ 開窓内で
成立（⟹ band member は決して条件付きにならない）。例外は (j,k,c) =
(0,3,1) のみ条件付き（h_lo = 1 - sqrt(2) < 0・h_hi ∈ (0.0429, 0.0431) > 0・
いずれも有理数認証・IVT）。場合分け: gamma = x' - c*th, beta = (j+2)*th - x'
に対し c >= 3 は g(gamma) < 1 < g(beta)・sin(c th) < sin((j+2) th)、
c = 2 と c = 1 (j >= 2) は gamma < beta ∈ (0, pi/4) で g 増加・sin 増加、
c = 1, j = 1 は sin(3th) = sin(th)(3 - 4 sin^2 th) > sin(th)*sqrt(2)
（th < pi/11 < 2/7・3 - 16/49 = 131/49 > sqrt(2)）、c = 1, j = 0 は
h < 0 ⟺ tan(delta) < R(th) := (cos th - sin th)/(3 cos th - sin th) で
R' = -2/(3cos th - sin th)^2 < 0・tan(delta) < tan(pi/22) < 14/97 < 1/4 <
R(th)（pi < 22/7・有理数認証）。

### (C) 系 E+ [PROVED・全称]

有効メンバーは caseA (c >= j+3) ∪ band (1 <= c <= j+1) で被覆
（c = j+2 は除外・caseB は被覆に不要）⟹ **edge-sign 判定
（内部根 ⟺ h_lo < 0 < h_hi）が ep+ 側も全メンバーで全称成立**
（caseA は K2750 補題 M+ 単調性・band は BAND-NEG）。K2749 追補⑦の
70716/70716 観測は両窓とも全称定理に昇格（ep− は K2750 系 E-）。
census: j=0..6, k <= 120, 全 r, 200 点 root-scan（端点符号変化込み）で
48974+48974 member・不一致 0・端点マージン >= 5.46e-6。
**K2750 の OPEN 項目（ep+ band）クローズ。**

### (D) 系 FLICKER-CLOSE [PROVED・全称]

(j,r) = (0,1)（s=1 member）は両窓で決して条件付きにならない
（k=3 は 2r = fi で除外・k >= 4 で: ep− 側は h_lo < 0 かつ h_hi ≡ 0
（共有境界恒等式）+ M- 単調性 ⟹ 開窓内 h < 0・ep+ 側は h_lo ≡ 0
（member = 2cos w = box・閉形式照合）+ caseA M+ 単調性 ⟹ 開窓内
h > 0）。共有境界値 2cos((j+r)w) - 2cos w = 0 ⟺ (j,r) = (0,1)
（退化の一意性）。**j=0 flicker の完全パターン =「どの k でも条件付きに
ならない」**。散発ヒットは両側とも境界接触アーティファクト確定。
K2749/K2750 の j=0 flicker OPEN 項目クローズ。

## Files

- `bandneg.js` — 検証スクリプト（mode 0-6・`node bandneg.js write` で
  outputs/ に結果を書く・2 回実行で byte 一致・決定的）。
- `PROOF.md` — DECOMP/BAND-NEG/E+/FLICKER の手証明（初等不等式のみ）。
- `outputs/bandneg-results.txt` — 最終実行出力（20 OK・違反 0）。

## エピステミック状態

- DECOMP・BAND-NEG・E+・FLICKER-CLOSE は全称 PROVED（証明の本体は
  PROOF.md の手証明・機械検証・補助確認）。
- 例外 (0,3,1) の端点は BigInt 有理数認証。census・large-k spot check
  (k <= 10^6) は有限計算 [COMPUTED]。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。
