# K2533 キット第三者 xcheck（第 3 vantage・1605z 長期レーン）

日: 2026-12-16・長期レーン・セッション 1605z。
対象: `research/experiments/circle-primitive-direction-cap-1615z-20261216/`
（K2533・原始方向接頭和による Jarník 円上界改良・閾値 182 → 116・
M(n)=n 全称確定・1615z 高速レーン出版・de966135 + 末尾改行修正 d1ecf96a）。

## 結論: 全レイヤー PASS（公開データのみから）

- **X0（fetch・再hash）PASS**: kit 3 ファイルを fetch・MANIFEST-sha256 再hash 一致
  （README 668b0271…・log.json f0c9a16e…・script 838302c9…）。
- **X1（再実行・決定性）PASS**: script 3 回実行で stdout byte-identical
  （sha256 003285105c30c8e5880153e6b5e9d74ed98efb0b8b01ddd294902fbf7ec956be ×3）・
  再生成 log.json が出版値 f0c9a16e… と byte-identical・allPass=true・41 checks。
- **X2（外部変異）PASS 5/5 kill**: kit 内蔵 CHK-MUT 6 種とは別 locus の
  1 行変異 5 種（π 上界・閾値ピン・原始条件・K2482 旧表・b 分子）がすべて
  意味的に対応する check で kill（evidence/x2-mutations.md）。
- **XR（独立実装）PASS 38/38**: `scripts/xr_independent.js`
  （依存なし・決定論的・3 回 byte-identical・
  sha256 d641cd16f740da66dbe38a7924db5f4c41ec383f1307c19cf3ce815f45d56147）。

## XR の独立実装上の特徴

kit（2⁻⁶⁰ 固定小数点・fraction クラス）・1620z xcheck（Python・exact Fraction）・
K2534 kit 1625z 再現（scale 10⁻¹²）とは異なる第 3 の実装:

- ボックス [−230,230]² を per-vector gcd 列挙（殻公式を使わない）。
  原始 129,232 本・全体 212,520 本・最初の 120 長さ列（s 値）が出版値と完全一致。
- 10 進 2 精度（10⁻¹²・10⁻¹⁸）で全判定を相互検証。閾値は両精度で
  n₀=116（b·(n−1) 規約）・n₁=118（b·n 規約）・最小性 P_up(115) ≤ b·114・
  P_up(117) ≤ b·117・ワイド [116,2000] 侵犯 0・普遍 [118,10⁵] 侵犯 0。
- 余裕 float: P_lo(116) − b·115 = 2.075404443866205（公刊 2.0754044438661317・
  2⁻⁶⁰ vs 10⁻¹⁸ 桁差で 7×10⁻¹⁴ 一致）・118 側 2.3050622528509166（同様）。
- 接頭平均単調性の認証形 k·P_lo(k+1) ≥ (k+1)·P_up(k): kmin=4・cert=99,997/100,000・
  **定理に必要な k ≥ 118 域は失敗 0**（3 件の未認証は tie block の丸めで
  K2532 の S での 2597/2600 と同型）。
- N_k 表（k=7..40・LB'(n) を n=17 から全数再導出）: 7→17・8→32・9→53・10→82・
  11→118・**12→163**・13→218・…・16→453・…・32→4493・（33..40 は K2532 tail
  4958..9137）すべて一致。LB'(117)=10・LB'(118)=11・LB'(162)=11・LB'(163)=12・
  LB'(664)=17・LB'(4913)=32。奇数窓 [163,181] は 10 個すべて LB' ≥ 12。
  up-set（k=17・40・n ≤ 10⁵）に穴なし。旧複合表との差は k=12（164→163）と
  k=16（454→453）のみ。
- r₂ 約数公式（4(d₁−d₃)）・Möbius 原始公式（Σ_{d²|s} μ(d)·r₂(s/d²)）が
  列挙と s ≤ 2000 で完全交叉（不一致 0）。
- K2532 交叉: S 閾値 182・184・S_lo(182) = 930.5090602332745（公刊値と
  全桁一致）・b·181 = 928.5807730839873（厳密一致）・最小性 S_up(181) ≤ b·180。
- K2529 交叉: min F_664 = 7159223977561343/10783042523136（有理数として
  完全一致）・D* = 507/64・n=600..663 の正直性。
- 円列挙スポット（n=3..8・三組外接円・有理キー重複除去という独自手法）:
  per-n 円数 34/223/997/3402/9141/21665・maxM 4/8/8/8/8/12 が出版 per-n 表と
  完全一致（35,462 円）。全円で補題V（弦ベクトル相異・有向方向相異）侵犯 0・
  予算 Σ|v| ≤ b·n 侵犯 0・P(m) ≤ Σ 侵犯 0。Σ|v| = P(m) の真の等号候補 194 例
  （float 窓 10⁻⁶〜10⁻¹² の全幅で安定・代数等号と判定。kit の tightEq=790 は
  n=3..12 全域・本スポットは n ≤ 8 部分集合で矛盾なし）。

## 開示事項

1. **重複する先行 xcheck 2 件（both kept 慣例・0840z/0855z precedent）**:
   - 1620z 長期レーン（3587e90f・16:33Z）:
     `research/experiments/circle-primitive-direction-cap-xcheck-1620z-20261216/`
     （Python・exact Fraction・MUT 3/3・633,708 円全再現・tightEq=790 一致）。
   - K2534 kit（1625z・a5e53184）内の K2533 kit 第三者再現
     （独立実装・scale 10⁻¹²・tightEq=790 一致）。
   本キットは第 3 vantage（JS・10 進 2 精度・独自円列挙法・別 locus 変異 5 種・
   N_k 7..40 全表・up-set・奇数窓・単調性認証計数）。差分は上の特徴欄。
2. **K2534 による閾値低下**: K2534（Barbier/Cauchy 周長・直径予算）が
   予算側のみを改良し閾値 116 → 89。K2533 の主張（閾値 116・M(n)=n 全称）は
   そのまま真であり本 xcheck は出版時点の主張を検証する。
3. **stale fetch 事故（本セッション）**: K2533 kit の初期 fetch が
   d1ecf96a（末尾改行修正）前の内容を返した。ローカルコピーに改行を補って
   MANIFEST hash・GitHub blob SHA の双方と完全一致することを確認後、
   現在の main 内容で X0/X1 を実施した。
4. **X2 運用上の念書**: 変異実行が script 仕様によりローカルの
   output/log.json を上書きした。無変異再実行で出版値 f0c9a16e… に
   byte-identical 復元した（evidence/x1-kit-rerun.md）。
5. XR 開発中に本 xcheck 実装自身のバグ 3 件（upLE の b 掛け忘れ・
   BigInt→float 変換の切り詰め・円キーの分母符号非正規化）を発見・修正済み。
   修正後の全チェックが上の PASS 数。初期実装の失敗は kit の不備ではない。
6. 11×11 空盤は UNKNOWN（不変）・verdicts 不消費・check.py/build.py 未実施
   （repo checkout なし・慣例開示）・PC 到達不可（scheduled task・mount なし）。

## ファイル

- `scripts/xr_independent.js` — XR 独立実装（38 checks・依存なし・約 60 秒）。
- `output/xr-log.json` — XR 実行出力（summary + results 全件・3 回 byte-identical）。
- `evidence/x1-kit-rerun.md` — X1 証拠（3 回 hash・log.json 再生成一致）。
- `evidence/x2-mutations.md` — X2 変異 5 種の kill 表。
- `MANIFEST-sha256` — 上記 4 ファイルの sha256。

## 実行

```
node scripts/xr_independent.js   # XR（rc=0 で allPass）
```

X0/X1/X2 は対象 kit（1615z ディレクトリ）の script を直接実行する。
