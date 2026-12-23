# base-change 相関の gcd-divisor 分類 (新ゴール round 10 / 丸 336–338, 2026-12-24)

round 10 は、K3073/K3074 の base-change 相関が **d の gcd(d,360)=g (360 の 24 分割)**
のみに依存することを確認し、24 divisors の符号表を作った (K3076)。
K3007 の gcd-type class-map monoid (`map_d∘map_e=map_gcd(de,360)`) と整合。

## K3076: GCD-divisor classification (gcd_divisor_base_change.py)

- W(E6) は rational classes, exponent 360 ⇒ C^d=C^{gcd(d,360)}。
  全 d=1..360 で classpow(C,d)=classpow(C,gcd(d,360)) を確認。
- 24 divisors g について same-scheme 10 対・cross-scheme 100 対の Haar 相関の符号・
  min を計算。
- **負の same-scheme**: g ∈ {5,9,10,15,18,45,90} のみ。
- **負の cross-scheme**: g ∈ {5,9,10,15,18,20,40,45,90} のみ。
  - **新発見**: g=20, 40 は cross-scheme のみ負 (各 6 cells; min −0.0142, −0.0135;
    same-scheme negatives 0)。d=2..12 の範囲外だったが gcd 分類で捕捉。
- **g=45 が最負**: same min −0.2500 (tri45), cross min **−0.2949**
  (tri45→sixerline432/dsline432; 訂正: 当初 tri45→sixers72 と誤記 → 修正。
  g=5 の cross min が tri45→sixers72 −0.2869)。
- g=360: C^360=1 ⇒ π_S=const; cross cov 0 が 100 cells。
  g=72,180 も zero を含む (crossZero 60,40); g=36 は zero 10。
- **全 100 cross 相関が正**: g=1,2,3,4,6,8,12,24,30,60,120。
- 負/zero 数 (sameNeg, crossNeg, crossZero):
  5:(4,38,1), 9:(4,45,13), 10:(1,10,0), 15:(3,30,0), 18:(1,10,0),
  20:(0,6,4), 40:(0,6,4), 45:(4,48,11), 90:(3,30,10), 36:(0,0,10),
  72:(0,0,60), 180:(0,0,40), 360:(0,0,100); 他は (0,0,0)。
- **K3073/K3074 との整合**: d=2..12 の neg set が g=gcd(d,360) の表と完全一致。
- 検証: classpow gcd 依存性, 24 divisors, neg g sets, g45 min, g360 zero,
  g20/40 cross-only, K3073/K3074 consistency — all checks True。

## 検証・数値

- **838 ゲート 0 失敗** (前回 835 + GCDBC 3)、**515 テスト OK** (前回 512 + 3)。
  (最初の test 実行で ArtifactTests 1 失敗 → model 更新後 OK; g45 cross min の
  期待値を tri45→sixerline432 に修正済み。)
- K3076 knowledge validation エラー 0; K3075 に K3007 relation 追記。
- 新規 K: **K3076**。
- 新規 script: `gcd_divisor_base_change.py`;
  出力: `output/gcd_divisor_base_change.{json,log}`, `output/run_round10_checks.log`。
- opencode deepseek/muse は free usage limit 継続; 今回の独立検証は未依頼
  (lead 計算; K3073/K3074 の既存 subagent 検証と整合)。

## 残る問い・次の方向

1. **g ごとの full correlation matrix** (今回は cross_neg list と min のみ保存);
   g=45 が最負になる理由・Adams 像 (K3075) での担い手。
2. **g=20,40 の cross-only negatives** の解釈 (same-scheme は正)。
3. 有限 q の符号; 他 18 F3 クラス・45 接平面/72 sixers の直接カウント (K3072 拡張)。
4. E7/E8 signed rootct, Gassmann/分離能, zeta pullback。
5. twist/H¹, 他 35 クラス Aut, bounds 改善。

## ファイル

- `gcd_divisor_base_change.py`
- `output/gcd_divisor_base_change.{json,log}`, `output/run_round10_checks.log`
- K: `research/knowledge/items/K3076-gcd-divisor-base-change-classification.md`
