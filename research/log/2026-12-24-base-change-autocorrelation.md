# base-change autocorrelation と W(E6) の rational classes (新ゴール round 7 / 丸 330–332, 2026-12-24)

round 7 は、10 自然 W(E6)-集合の配置点数について **base-change autocorrelation**
`E[X_S(C) X_S(C^d)]` と `E[X_S(C^d)]` を d=2..12 で計算した (K3073)。
d=1 は K3070 の 2 次モーメント。負相関・power-map 固定・rational classes など
新しい構造が見つかった。

## K3073: base-change autocorrelation (base_change_correlation.py)

設定: S = K3069 の 10 自然集合; π_S(C)=#S(F_q); π_S(C^d)=Σ_{m|d} m c_m(C)。
P_C(q) は Das 公式 (field_spectrum), W=51840。

- M_d(S;q)=E[π_S(C^d)], A_d(S;q)=E[π_S(C)π_S(C^d)] (u=1/q の 4 次多項式)。
- d=2..12 の 10 集合 × 2 種の係数 (u⁰..u⁴)、Haar 平均・共分散・相関を JSON に保存。

### 構造的事実

- **W(E6) の全 25 類は rational**: character table 全 625 値が整数 (max 90)。
  class orders = {1,2,3,4,5,6,8,9,10,12}, **exponent 360**。
- **power map C→C^d が全 25 類を固定 ⟺ gcd(d,30)=1** (d=2..12):
  fixed counts: d=2:6, 3:12, 4:6, 5:23, 6:2, 7:25, 8:6, 9:12, 10:5, 11:25, 12:2。
  理由: rational classes ⇒ gcd(d,|g|)=1 なら g^d∼g; class order の素因子は 2,3,5。
  よって d=7,11 は全集合で π_S(C^d)=π_S(C) ⇒ A_d=E[X_S²], M_d=M_1, corr=1。
- d=5 の非固定類は **C15 (order5) と C25 (order10)** のみ。
  tri45/int135/flags135 はこの 2 類で π_S=0 ⇒ A_5=E[X_S²] (coeff 一致) だが、
  M_5(S)>M_1(S)=1 のため **Cov=A−M1·M5<0**。

### Haar 相関 (d=2,3,4,5,6,7,9,10,11,12)

| scheme | d2 | d3 | d4 | d5 | d6 | d7 | d9 | d10 | d11 | d12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| lines27 | .649 | .309 | .564 | .248 | .130 | 1 | −.082 | .271 | 1 | .169 |
| ds36 | .680 | .465 | .429 | .128 | .426 | 1 | **0** | .253 | 1 | .304 |
| tri45 | .697 | .413 | .446 | **−.211** | .494 | 1 | **0** | **−.121** | 1 | .467 |
| sixers72 | .500 | .541 | .363 | .180 | .322 | 1 | .084 | .177 | 1 | .241 |
| int135 | .648 | .238 | .495 | **−.102** | .219 | 1 | **−.026** | .028 | 1 | .244 |
| skew216 | .584 | .321 | .347 | .046 | .207 | 1 | .023 | .191 | 1 | .159 |
| pairs351 | .650 | .286 | .439 | **−.032** | .226 | 1 | **−.007** | .120 | 1 | .209 |
| flags135 | .648 | .238 | .495 | **−.102** | .219 | 1 | **−.026** | .028 | 1 | .244 |
| sixerline432 | .346 | .325 | .208 | .086 | .122 | 1 | .067 | .112 | 1 | .095 |
| dsline432 | .346 | .325 | .208 | .086 | .122 | 1 | .067 | .112 | 1 | .095 |

- **符号 census (110 cases)**: 99 positive, **2 zero** (d=9 ds36, d=9 tri45), **9 negative**:
  d=5: tri45 −.2114, int135 −.1017, flags135 −.1017, pairs351 −.0320;
  d=9: lines27 −.0816, int135 −.0259, flags135 −.0259, pairs351 −.0066;
  d=10: tri45 −.1211。
- **q=2 でも負符号**: orbit 重みで d=5 tri45 −.2847, int135 −.1531, pairs351 −.0384;
  d=9 lines27 −.1762; d=10 tri45 −.3059 等 (`q2_negative_cases`)。
- d=2 の M_2 係数例: lines [3,−1,−1,2,−1], sixers [5,−4,−3,4,−1],
  int135 [6,−5,−5,10,−2], tri45 [3,−2,−2,2,−1]。
  A_2 例: lines [7,−5,−2,6,4], sixers [15,−30,1,9,43], int135 [37,−67,18,41,23]。
- 検証: 24 q 直接評価 mismatch 0; q=2 orbit 重み mismatch 0; checks 10 all True。
- **DSH subagent bc-verifier 独立検証**: all_ok True, 47/47 checks, failures [],
  220 coefficient arrays 一致, power-map counts/negative/q=2 一致。
  **訂正**: 非負 101 cases のうち d=9 ds36 と d=9 tri45 は Cov=0 (corr=0) で
  strictly positive ではない → K3073 に 99 pos / 2 zero / 9 neg と明記。

## 検証・数値

- **829 ゲート 0 失敗** (前回 826 + BCORR 3)、**506 テスト OK** (前回 503 + 3)。
- K3073 の knowledge validation エラー 0。
- 新規 K: **K3073**。
- 新規 script: `base_change_correlation.py`, `verify_base_change_correlation.py`;
  出力: `output/base_change_correlation.{json,log}`,
  `output/subagent_bc_verify_details.json`。
- opencode deepseek/muse は round7 も free usage limit (round5 で確認済み; 今回は probe せず)。
  独立検証は DSH subagent bc-verifier が担当。

## 残る問い・次の方向

1. **base-change cross-scheme moments** `E[π_S(C)π_T(C^d)]` (10×10×d); S≠T の符号。
2. **負相関の一般パターン**: d が 3,5 の倍数で負が出る? d=9,10,15,18,25,27 など
   (d=2..30 の Haar スキャンでは d=5,9,10,15,18,25,27 で負)。
3. 有限 q の符号 (24 q) と Haar 負相関の関係; q→∞ の漸近。
4. **E7/E8 signed rootct**, Gassmann/分離能の理論, zeta pullback。
5. 他 18 F3 クラス・45 接平面/72 sixers の直接カウント (K3072 の拡張)。
6. twist/H¹, 他 35 クラス Aut, bounds 改善。

## ファイル

- `base_change_correlation.py`, `verify_base_change_correlation.py`
- `output/base_change_correlation.{json,log}`, `output/subagent_bc_verify_details.json`,
  `output/run_round7_checks.log`
- K: `research/knowledge/items/K3073-base-change-autocorrelation.md`
