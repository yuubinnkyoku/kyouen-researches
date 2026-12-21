# sn-curvecap-split-xcheck — K2535 キット第三者 xcheck（1720z 長期レーン・公開データのみ）

- 対象: `research/experiments/sn-curvecap-split-1650z-20261216/`（K2535・16:57:09Z 出版・
  commit 9d78a52c の一部。曲線タイプ別分割計数必要条件: 直線 ≤ n・円 ≤ K_P(n) 別キャップ・
  s_n ≥ LB''(n) ~ 1.109·n^{4/9}・up-set 表全 29 行改善・k=48 拡張）
- 実施: 2026-12-16 17:23Z 開始セッション（1720z）。PC 到達不可・mount なし（scheduled task）・
  全入力は GitHub API fetch の公開データのみ。独立実装（Python 3.12.14・Fraction・整数演算・
  出版 JS とコード共有なし）。
- 結論: **XCHECK1720Z_OK — 全層 PASS・外部変異 3/3 kill・erratum 2 件（いずれも prose・
  up-set 表への実質的影響ゼロ）**。

## X0 — fetch 正本性（4/4 git blob SHA・3/3 MANIFEST 再hash）

対象キット 4 ファイルを fetch し、ローカル再計算の git blob SHA
（sha1("blob <len>") + 本文）と API 値を照合: script ef5e001f・log.json 8f03be48・
README 134ddf39・MANIFEST ea5e1bbd — **4/4 完全一致**。
MANIFEST 記載 sha256 再計算: script 0f7db2eb…・log.json 396656f2…・README ae8bfebe… —
**3/3 一致**。末尾 LF 喪失なし（d1ecf96a/162692e8 事故の再発なし）。
K2535 項目ファイルも blob SHA 12e13604 で正本確認。

## X1 — 出版 script 3 回再実行（3/3 content-identical）

`node scripts/sn_curvecap_split.js`（Node v22.23.5）を 3 回実行: rc=0×3・
allPass=true checks=11 ×3。meta.generated と per-check ms 以外は出版 log.json と
完全一致（JSON 正規化比較で 3/3 True）。

## X2 — README・K 項目の全数値主張 vs log（12 チェック・10 PASS・2 FAIL=erratum）

up-set 表 29 行（旧/新）・k=41..48 拡張 8 値・漸近 prose（1.1136/1.1166・比 1.19/1.25/1.38/1.48/1.63）・
B=4.442889987853・原始ベクトル 2344・K_P(90)=89/K_P(664)=335/K_P(2000)=698・
順序同期 prose・K2478 交叉 26 行・allPass/11 checks — すべて出版 log と一致。
**FAIL 2 件はいずれも決定行の算術 erratum（下記）で、数表・定理の実質は無傷**。

## XR — 独立実装による再導出（全層 PASS・出版 JS とコード共有なし）

- **XR-CONST**: π ≤ 355/113（Machin 型・Fraction・K=40・下界 3.1415926535 も確認）・
  B = 204835/46104 = (355/113)(577/408) 厳密一致・577² = 2·408²+1・B > π√2。
- **XR-PRIM**: 原始ベクトル両向き |v| ≤ 35 で 2344 本・Möbius 交叉一致。
- **XR-KP（精度ロバスト性・新規層）**: 出版の P_hi は 1 項あたり 10⁻¹² の上界
  （累積 slack ≈ 2344·10⁻¹² ≈ 2.34·10⁻⁹）。scale 10⁻²⁴（必要時 10⁻³⁶ へエスカレーション）の
  区間演算で真値 K_P^true を全 n ∈ [17,10000] で再導出し、script 再現値 K_P^script と比較:
  **不一致 0 件**。境界比較の最小マージンは **1.96·10⁻³**（n=299, k=198）で、
  slack の約 6 桁上 — K_P 表は精度ロバスト。スポット値 K_P(90)=89・K_P(140)=119・
  K_P(664)=335・K_P(2000)=698 一致。K_P(n) ≤ n−1 を [89,10000] で全数
  （出版キットは [89,5000] — 上側 5000 件拡張）。
- **XR-PP**: up-set 表 k=12..48 全 37 行を独立導出で完全一致・capC=n 帰着の恒等式
  R''(n,k,n) = C(k,3)(n−3)・K2533 公刊 26 行交叉完全一致・順序同期
  （LB'' ≥ LB' は [89,10000] 全数に拡張・LB'' ≤ LB' は [17,88]）。
- **XR-EX（決定行・erratum 確定）**: K_P(140) = 119（log MUT-1 一致）。
  **R''(140,11) = 18·137 + 147·116 = 19518**（README 表記の合計 19077 は誤り）。
  19518 < 19589 = 140²−11 で size-11 排除は不変。**R''(140,12) = 22·137 + 198·116 = 25982**
  （README 表記 25718 は誤り）。25982 ≥ 19588 で size-12 非排除も不変。
  LB''(140) = 12・LB'(140) = 11・max(LB'(139), LB''(139)) = 11 — **N_12 = 140 の決定は不変**。
- **XR-ASYMP**: 5 行（n=500/1000/2000/5000/10000）LB''/LB' 比と LB''/n^{4/9} が
  出版 log と 4 桁一致。
- **XR-CHAIN（定理の定義域・新規解析）**: 第 2 不等式（キャップ交換）の健全条件を代数恒等式
  R'' − Sum = (Lmax−L)(n−m) + (C−Lmax)(K_P−m)（20,000 ランダム標本で厳密確認）で特定:
  **全許容 (L,m) で Sum ≤ R'' が成り立つのは n ≥ m すなわち n ≥ maxCircle(n) のときのみ**。
  具体的失敗: n=4・k=4・L=0・m=maxCircle(4)=8 で Sum=20 > R''(4,4)=14（K_P(4)=9）。
- **XR-CENSUS（n=3..16 完全センサス・第三 vantage + 新規 13..16）**:
  全盤面 triple → 整数円キー (L,D,E,F)（原始・L>0）→ 多重度 = C(m,3) で m を復元。
  n=3..12 は出版センサスと完全一致（円数 34/223/997/3402/9141/21665/46390/90874/167539/293443・
  maxM 4/8/8/8/8/12/12/12/12/16）— K2533/K2534 系に続く第三独立 vantage。
  **新規 n=13..16: 円数 487,082/781,537/1,209,469/1,816,528・maxM = 16/16/16/16**。
  よって **maxCircle(n) > n は全 n ∈ [3,15] で確定**（13..15 は 16 > n）・
  **maxCircle(16) = 16 = n**（16 点円のキー (1,−11,−11,28)・中心 (5.5,5.5)・r²=32.5）。
- **XR-MUT2-CROSS**: K_P(150) = 124・R''(150,12) = 27192 — 出版 log MUT-2 の R_ok と一致。

## MUT — 外部変異 3/3 kill（scratch copy・出版キット無接触）

- MUT-A（予算分子 204835→204836）: CHK-BUDGET fail（B_eq_product=false・B_decimal 変化）。
- MUT-B（Lmax を +1 水増し）: CHK-LMAX fail（firstBad=4・3L > C(k,2) 検出）。
- MUT-C（K2533 交叉表 12:163→162）: CHK-K2478-CROSS fail（mismatch k=12 got=163 want=162）。
実行後の出版 log.json sha256 は MANIFEST 値 396656f2… のまま（無接触確認）。

## Erratum 2 件（prose・実質的影響ゼロ・chain-owner の修正判断待ち）

1. **決定行の算術（README + K2535 項目の両方）**: "R''(140, 11) = 18·137 + 147·116 = 19077" の
   合計は **19518** が正しい（表示積は K_P(140)=119 と整合しているが、合計 19077 は
   K_P(140)=116 に対応する値で、直前の "K_P(140) = 119" と矛盾）。
   "R''(140, 12) = 22·137 + 198·116 = 25718" の合計は **25982** が正しい。
   いずれも不等号の向き（19518 < 19589・25982 ≥ 19588）と決定 N_12 = 140 は不変。
   log.json・数表・定理本体は無傷（log は最初から正しい値を計算している）。
2. **定理の定義域 "n ≥ 3" は過大主張**: 証明の第 2 不等式は n ≥ maxCircle(n) を要求する
   （上記 XR-CHAIN）。n ∈ [3,15] では maxCircle(n) > n（n ≤ 12 は出版センサス・13..15 は本
   センサス）で chain は一般の不等式として成り立たない（n=4 で具体的反例）。
   n=16 は maxCircle(16) = 16 で本センサスにより有効。n ≥ 17 は K2482（[17,136]）∪
   K2534（[89,∞)）で有効。また「LB'' は M(n)=n を一切使わない」は n ≥ 89 でのみ無条件に真で、
   [17,88] では chain の健全性自体が K2482 の M(n)=n（maxCircle(n) ≤ n）に依存する
   （結論 s_n ≥ LB'' は [17,88] でも LB'' ≤ LB'（キット自身の CHK-LBPP-ORDER）+ K2478 経由で
   導かれるが、その経路は M(n)=n を使う）。**up-set 表（全行 ≥ 140 ≥ 89）への影響はゼロ**。
   正しい定義域の表明: n ≥ 17（出版結果のみによる）または n ≥ 16（本センサスの n=16 を含む）。

## エピステミック状態（慣例開示）

- **11×11 空盤は UNKNOWN（不変）**・verdicts 不消費。K2535 は s_n の下界の全称改良で
  11×11 の勝敗とは独立（s_11 ≥ LB''(11) は [17,88] 域外・n=11 では本定理の適用外）。
- 定理・数表は全称命題。有限センサスは corroboration・domain 証拠。
- check.py / build.py 未実施（repo checkout なし・慣例開示）。
- mount 不使用（scheduled task・PC 到達不可）。
- K2535 項目への追記は push 直前の最新 main 再取得後に純追加で行う。

## 再現

```
python3 scripts/xr_k2535.py output/xr-results.json      # ~1s（XR 本体）
python3 scripts/census_3_16.py output/census-3-16.json  # ~10s（n=3..16 センサス）
python3 scripts/x2_claims.py                             # X2（kit/ を所定位置に置いて）
node <kit>/scripts/sn_curvecap_split.js out.json         # X1（3 回・内容一致）
```
