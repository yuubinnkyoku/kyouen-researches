# caps-uac-independent-20261230 — K8145 UAC・閾値行の独立検証キット (fast lane)

**位置づけ。** 本キットは K8145 (caps-qstar-row17-20・2026-12-30 1100z
セッション) の主結果群を**別証明レーンで独立検証**する:

1. **全 jk 恒等式定理 (K8145 G1b)**: num_{jk}(t) = A·P/Q − (jk+3)・
   Δ_{jk}(t) = A·P/Q − (jk−3) (全 jk ≥ 2・t ≥ jk)。
   出版レーンはシンボリック (t, jk) gamma 代数。本レーンは
   (i) per-jk end-to-end シンボリック恒等 (階乗比形式・jk=2..40・78 本・
   各 jk で全 t)、(ii) engine 锚止めの大幅拡張
   (jk=2..60 × t=jk..jk+50・6,018 点・Fraction 厳密。
   **jk=23..60 は engine 恒等式として初めて錨止め** — 出版キットの
   engine 標本は jk=19..22 の 160 点)、(iii) 線形帳簿分解
   (補題BK: A を持たない項の和が (t, jk) 多項式として恒等的に
   −(jk+3)/−(jk−3)。加法定数が ±jk 一次になる構造的理由の明示)。
2. **閾値 j=17..20・cross(19..22) の独立再証明**: Sturm 単一根隔離
   ([jk, ∞) でちょうど 1 実根・宣言単位区間内)・exact 符号 (P(jk) < 0・
   P(t*) > 0)・N 単調性 ([t*, ∞) 根なし正 → A/Q 増加)・**初等的
   magnitude 段** (A ≥ 4^{t−1}/(3t) — 行最大値 bound
   C(2m,m) ≥ 4^m/(2m+1) から導出、4^{t−1} ≥ 3t(jk+5)Q(t) の
   exact bigint 比較)。出版キットの区間 log2 算術とも engine bigint
   とも独立の第三の方法で二分法 (dichotomy) の全段を再構成。
   j=13..16・jk=17,18 は回帰として同梱。
3. **出版表回帰** (K8088/K8142/K8144) とオフセット行
   cross(jk) = q*_{jk−2} − 2^{jk−1} (jk=5..22)・閾値行 j=1..20 の
   整数整合。

## 独立検証の構成 (V1-V8・fail-closed・ALL GATES PASS・~77秒)

- **V1**: per-jk end-to-end シンボリック恒等 78 本 (jk=2..40・両族)。
  二項係数・FF を階乗比で書いた engine 表現と A·R − (jk±3) の差が
  simplify で厳密 0 — 各 jk について全 t で恒等。
  実装上の知見: sympy の cancel は binomial(2t−jk, t) を FF 比に対して
  正規化しない (階乗比明示展開が必要)。
- **V2**: 数値 engine 恒等 6,018 点 (jk=2..60 × t=jk..jk+50・両族)。
  math.comb 生 engine と Fraction 厳密比較。sympy 非依存の独立レーン。
- **V3**: 出版表回帰: NUM_P_14/CROSS_P_16 (K8088)・NUM_P_15/CROSS_P_17
  (K8142)・NUM_P_16/CROSS_P_18・Q_18 (K8144)。定数 −19/−13・−20/−14・
  −21/−15 は −(jk±3) の jk=16..18 インスタンス。
- **V4**: 帳簿恒等式 (t, jk 全記号): A を持たない項の和が恒等的に
  −(jk+3)/−(jk−3)。h 補正 (−2×2) + 行和付加 (t−jk)+(t−1) +
  Φ(3)/(2,2) 線形部分の和。
- **V5**: 補題BR (出版レーンの L1-L6 と同一 6 事実): (1)-(4) を t に
  ついてシンボリック、(5)(6) を jk=2..40 の各 jk でシンボリック
  (階乗比恒等)、6 事実を jk=2..60 × t=jk..jk+30 の 10,974 点で
  math.comb と厳密一致 (総 11,056 チェック)。
- **V6**: Q_{jk} = K8076 閉形式が両族で jk=2..60 に一致
  (LC = 2^(⌈n/2⌉+⌊n/2⌋))。
- **V7**: jk=19..22 の導出表 (定数 −22/−16..−25/−19) を engine と
  grid 照合 (408 点)。
- **V8**: 閾値独立再検証 16 チェック: j=13..20 (num)・jk=17..22
  (cross) の Sturm 隔離 + exact 符号 + N 根なし正 + 初等 magnitude
  (max-of-row bound・exact bigint) + オフセット行 jk=5..22 + 閾値行
  j=1..20 (単調・増加倍率 > 2)。

## magnitude 段の初等証明 (本キットの方法)

A = C(2t−2, t−2) = C(2t−2, t−1)·(t−1)/t (補題BR (2) の変形)。
行最大値 bound: Σ_k C(2m,k) = 4^m かつ C(2m,m) が行最大なので
C(2m,m) ≥ 4^m/(2m+1)。m = t−1 と (t−1)/(2t−1) ≥ 1/3 (t ≥ 2) から

```
A ≥ 4^{t−1}/(3t)
```

よって A(t*)/Q(t*) ≥ jk+5 は 4^{t−1} ≥ 3t(jk+5)Q(t*) の exact bigint
比較で十分 (t* = 45088862 でも左辺は 2^{9.0e7} で余裕 ~9e7 bit)。
N 単調性 (A(t+1)/A(t) = 2t(2t−1)/((t−1)(t+1))・N = 2t(2t−1)Q −
(t−1)(t+1)Q(t+1) の [t*, ∞) 根なし正) と合わせ、
t ≥ t* で num ≥ A/Q − (jk+3) ≥ 2、t ∈ [jk, t*) で
num ≤ −A/Q − (jk+3) ≤ −1 が閉じる (cross は ≥ 2 / ≤ −2・
magnitude 目標 jk−1)。Q > 0 on [jk, ∞) は K8076 閉形式から構造的。

## スコープ / 主張しないこと

- 主張 (検証として): K8145 G1b 恒等式の独立確認 (別レーン)・
  jk=23..60 の engine 錨止め・閾値 j=17..20・cross(19..22) 二分法の
  独立再構成・出版表・行整合の回帰。
- **主張しない**: 新規閾値 (q*_21 以降)・cross(jk) オフセットの全 jk
  証明 (未証明帯 23..60)・ε_jk (出版キットの 2^−30 帯検証は本キット
  では再実行しない — オフセット行の整数整合のみ)・勝者マップ block
  17..20 の組立 (K8069 組立は K8145 のまま)・w ≥ 4・d=1/d=0・
  11×11 (verdicts 不消費)・ゲーム勝敗・CAPS verdict。
- 本キットは K8145 の**検証**であり、K8145 の新規主張を変更しない。
- check.py / build.py は今回の実行環境から PC に到達できなかったため
  未実行 (標準開示)。

## ファイル

- `scripts/verify_uac_independent.py` — 検証器 (全ゲート、JSON 書き出し)
- `output/uac_independent_verification.json` — ゲート報告 (all_pass: true・
  jk=19..22 導出表を含む)
- `MANIFEST.sha256` — チェックサム

## 再現

```sh
python scripts/verify_uac_independent.py   # sympy 必要、~77秒、ALL GATES PASS
```

キット: `caps-uac-independent-20261230` (fast lane)。engine 規約は
他 caps キットと同一 (raw_S / B / Φ)。
