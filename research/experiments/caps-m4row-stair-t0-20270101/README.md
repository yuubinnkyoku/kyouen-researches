# caps-m4row-stair-t0-20270101 — Theorem STAIR-T0: t=0 帯の階段構造の per-j 全称理論化 (K8401, fast lane)

## 概要

K8400 (LEAD-T0) で t=0 列の負の帯の上端 k_hi = a+1 と首項係数 c_a(v) を全称確定し、
postscript (T0-KLO) で v=2 の下端 k_lo の階段遷移を有限 pin (a=19,27,35,43,50,58)
として残した。本 kit はこの階段を**閉形式による per-j 全称定理**として理論化する:
各 j に対し d_{a+1−j}(0) の符号は a の単一の閾値 A_j で完全決定され、
その閾値は指数多項式の係数の Taylor 基底証明書と有限窓の完全列挙で証明される。
v=2 は j ≤ 26 (A_26 = 197)、v=3 は j ≤ 9 (A_9 = 155) まで pin し、
engine 全数扫描 (v=2: a ≤ 200, v=3: a ≤ 160) で帯の形 [a+1−j*(a), a+1] を完全確認した。

## 成果

### Lemma EXP-POLY (全称・hand proof)

固定 v ≥ 2, j ≥ 0 に対し

```
d_{a+1−j}(0)|(a,v) = (a+1−j)! · [ (v+1)^a · φ_j(a) + v^a · γ_j(a) ]
```

と書け、φ_j, γ_j ∈ Q(v)[a] は a について次数 ≤ 2j。

証明: NumL_a(t) = Σ_m p_m(a,v) t^m と展開すると、Newton 差分と Stirling 数の
標準恒等式 Σ_i (−1)^{k−i} C(k,i) i^m = k!·S(m,k) より
d_k(0) = Σ_m p_m·k!·S(m,k)。k = a+1−j では S(m,k) = 0 (m < k) なので
m = k+ℓ' (ℓ' = 0..j) の項のみ残る。S(n+ℓ',n) は n の 2ℓ' 次多項式、
各 t_i の積の a+1−ℓ 次係数 p_{a+1−ℓ} は (v+1)^a または v^a と
a の ≤ 2ℓ 次有理関数の積 (等差数列の初等対称関数 e_r(1..n) は n の 2r 次多項式、
積の因子数は a に依存しない有界指数で寄与)。よって各項の次数は
2(j−ℓ') + 2ℓ' = 2j 以下。∎

### Lemma TIE-UNIV (全称・hand proof)

h(a) := b1^a·φ(a) + b2^a·γ(a) (deg φ, deg γ ≤ D, b1 ≠ b2) は特性多項式
(x−b1)^{D+1}(x−b2)^{D+1} の線形漸化式 (階数 2D+2) を満たす。
階数 r の漸化式の解は連続 r 点の値で一意に決まるので、h が連続
2D+2 = 4j+2 点で 0 ならば、それ以降の全整数で 0。
よって EXP-POLY のもと、閉形式と engine の一致が連続 4j+2 点
(本 kit では [max(6,j), 139] ≥ 4j+2 点) で確認できれば、
一致は全 a ≥ max(6,j) で成立する。∎

### Theorem STAIR-T0 (per (v,j)・全称)

v = 2, j ∈ [1,26] / v = 3, j ∈ [1,9] に対し、pin 済みの整数多項式
F_j, G_j ∈ Z[a] (deg = 2j), 分母 K_j が存在して

```
d_{a+1−j}(0)|(a,v) · K_j = (a+1−j)! · ( b1^a · F_j(a) + b2^a · G_j(a) )
(b1,b2) = (3,2) (v=2) / (4,3) (v=3)
```

が全 a ≥ max(6,j) で成立し (EXP-POLY + TIE-UNIV + G2)、かつ

```
d_{a+1−j}(0)|(a,v) < 0  ⟺  a ≥ A_j
```

A_j (v=2, j=1..26):
6, 6, 19, 27, 35, 43, 50, 58, 66, 73, 81, 89, 97, 104, 112, 120, 128,
135, 143, 151, 158, 166, 174, 182, 189, 197

A_j (v=3, j=1..9):
6, 32, 50, 67, 85, 102, 120, 137, 155

証明: (1) 閉形式の全称成立 (上記)。(2) a ≥ A'_j では −F_j, −G_j の
A'_j 基底 Taylor 展開が全係数非負・定数項正 (G3 証明書) なので両項が負 → d < 0。
(3) max(6,j) ≤ a < A'_j は完全整数列挙で符号を直接確認 (G4)。
A'_j = A_j は 33/35 ペア、例外は (v=2, j=2): A'=11 と (v=3, j=1): A'=14。∎

### Corollary BAND-CHARACT

j*(a) := max{ j ≤ jmax : A_j ≤ a } とおく (A_1 = 6 なので a ≥ 6 で存在)。

- **全称 (a ≥ 6)**: c_a(v) < 0 (v=2, v=3, a ≥ 6 は閉形式から明示的) と
  STAIR-T0 より、t=0 負の帯は区間 [a+1−j*(a), a+1] を**含む**。
- **engine 完全確認 (有限)**: v=2: 6 ≤ a ≤ 200, v=3: 6 ≤ a ≤ 160 の各盤面で
  帯は**ちょうど** [a+1−j*(a), a+1] (下端より下は非負、帯内は全て負、連続、
  k_hi = a+1) — G5 が engine 全数で確認。
- 等号が全 a で成立するかは、未 pin の j > jmax が A_j ≤ a を持ち得るかに依存
  (A_j の j 単調性は j ≤ jmax で確認済み、一般 j は未証明)。

### K8400 からの昇格・新規

- T0-KLO の pin (19,27,35,43,50,58) は全称定理に昇格。
- T0-LO-V2 (d_{a−1}(0) < 0 on (a,2), 有限 a ≤ 20) → **全 a ≥ 6** に拡大 (j=2)。
- T0-LO-V3 (新規): d_{a−1}(0) < 0 on (a,3) ⟺ a ≥ 32 (j=2)。
  K8400 センサス「v=3: k_lo = a (a ≤ 30)」の外挿は a=32 で破れる。
- d_a(0) < 0 on (a,2)・(a,3) は全 a ≥ 6 (j=1)。
- 観測 (STAIR-GAPS): v=2 のギャップはほぼ周期 8 で 7 が散発
  (j=7,10,14,17,21,25、初回ギャップ 13 at j=3、j=2 は 0)、
  v=3 は初回 26 のあと 18/17 交互。A_j/j は緩やかに増加
  (v=2: 7.58 at j=26 / v=3: 17.2 at j=9)。

## 検証

kit `research/experiments/caps-m4row-stair-t0-20270101/`
(README.md + scripts/stair_pins.py + scripts/verify_stair_t0.py +
output/stair_t0_verification.json + MANIFEST.sha256):

verifier 6 ゲート 12,345 チェック ALL PASS (~92秒)・決定論的
(byte-identical 再実行確認)・stdlib のみ・完全数・fail-closed
(捏造テスト: A_26 を 197→196 に改変すると G4-DIRECT が即 FAIL・exit 1、
出力 JSON に FAIL ステータス)。

- G1-REG 685: engine 回帰 (LEAD-T0 恒等式 a∈[6,16]×v∈[2,6]、
  c_a(2)/c_a(3) 閉形式 a∈[6,200]、d_k ≡ 0 (k ≥ a+2)、盤面恒等式)
- G2-FORMTIE 5034: 全 35 ペアで恒等式を連続格子 [max(6,j), 139]
  (≥ 4j+2 点・TIE-UNIV の要件) + sparse 点 (a ≤ 200) で完全数一致、
  deg F_j = deg G_j = 2j
- G3-CERT 1759: −F_j, −G_j の A'_j 基底 Taylor 展開 全係数非負・定数項正
- G4-DIRECT 2985: 窓 [max(6,j), A'_j) の完全列挙 (N < 0 ⟺ a ≥ A_j)
- G5-BAND 1849: v=2 a∈[6,200] / v=3 a∈[6,160] で engine の最初の負 = a+1−j*(a)、
  帯頂点負、c_a < 0、a ≤ 60 は帯内全て負 (連続性)
- G6-MONO 33: A_j の j 非減少性

check.py/build.py は PC 到達不可のため未実行。
11×11 は UNKNOWN のまま。verdicts は不消費。全行 adoption-pending scratch。
WIN/LOSS 判定は chain owner 専権。

## 次の課題 (本 kit では未着手)

- v ≥ 4 の単点帯 {(a+1)} の 2 変数定理 (d_a(0) > 0 for v ≥ 4, a ≥ 8):
  j=1 の φ_1(a,v), γ_1(a,v) は v の有理関数で書けるので、(a,v) 2 変数の
  符号証明書が作れる見込み (前調査で (8,4) はマージン ~1.5x とタイト)。
- A_j の j についての一般単調性の証明、A_j ~ c·j 漸近の定数 c の理論値。
- j > 26 (v=2) / j > 9 (v=3) への延長 (fit 機械はそのまま流用可能)。
