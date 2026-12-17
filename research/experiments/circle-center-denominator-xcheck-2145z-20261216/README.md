# circle-center-denominator-xcheck-2145z-20261216

2035z 出版 kit `circle-center-denominator-2035z-20261216`（K2543:
定理 RC・OB'・EX・センサス n=3..19・minq q0=1..64・probe n=19..22）
に対する**第三者 xcheck**。X0（完全性）・X1（再現性 3 回 byte-identical）・
X2（変異テスト 6/6 検出）・XR（独立実装 6 種）すべて PASS。
あわせて K2543 の minq 大域最小性に関する**過小主張（erratum）**を
確定し、拡張成果は姉妹 kit
`minq-structure-extension-2145z-20261216` として出版した。

## X0 — 出版物の取得・完全性（PASS）

kit 全 23 ファイルを GitHub から取得し、MANIFEST-sha256 と
sha256 23/23 一致・git blob SHA 23/23 一致を確認
（probe-run2 の「不一致」は検証側 dict 内のタイポで実害なし。
get_file_contents の本文は content[1].resource.text・blob SHA は
content[0].text の "SHA: <40hex>"）。

## X1 — 再現性（PASS・3 回 byte-identical）

5 スクリプト（census_denom n=3..19・minq_search・rc_theory・
probe_nonhalf_ext n=19..22・census_summary）を 3 回再実行し、
全 stdout・全 JSON 出版値が byte-identical（probe stdout は出版版が
probe loop + summary 行の連結という規約違いのみ・614B で確認）。
REGENERABLE-sha256 21/21 一致。evidence/census-stdout*.txt・
minq-stdout*.txt・probe-stdout*.txt・rc-stdout*.txt・
summary-stdout*.txt（p2/p3 は pass 2/3）。

## X2 — 変異テスト（6/6 検出）

スクラッチコピーに 6 種の変異を注入し、すべて検出された
（evidence/x2-summary.json・各 .log）:

| 変異 | 対象 | 内容 | 検出 |
|---|---|---|---|
| X2-A | minq_search | 探索ループの原始性条件を削除 | MIN-3 denom FAIL + 出力差異 |
| X2-B | minq_search | 閾値 c≥5 → c≥4 | MIN-3 AssertionError + 出力差異 |
| X2-C | census_denom | PUB_UNIQUE[13] +1 | CHK-PERN-13 FAIL |
| X2-D | rc_theory | 合同式 %cd!=0 → !=1 | CONGRUENCE-CENSUS FAIL (136,707) |
| X2-E | probe | cd≤2 → cd≤3 除去 | **出力差異のみ**（9476 vs 10596） |
| X2-F | minq_search | orbit D4 → C4（回転のみ） | **出力差異のみ**（orbit 値） |

X2-E・X2-F は内部チェックをすべて素通りし、**X1 のバイト単位比較で
のみ検出**される。バイト同一性 xcheck の必要性を実証する価値ある
結果（変異後も allPass=True・exit 0）。

## XR — 独立実装（すべて PASS）

**XR-1（minq 表 64/64・scripts/xr_minq_indep.py）**: kit と別手法
（約数公式による候補生成 + ガウス整数分解による表現生成・制約付き
候補 43,538 vs 出版無制限 64,043）で出版 minq 表 64 エントリすべての
minM・m・R2・orbit・n_full・classes・points が完全一致。
evidence/xr-minq-indep.json。

**XR-2（大域最小 34/34）**: 各出版値 V 未満の全候補を再走査し
ヒットなし（FIRSTHIT 論法の独立確認）→ 出版 34 値はすべて大域最小。
**これにより K2543 README「q0≥5 は大域最小性を主張しない」は
過小主張（erratum）と確定**（kit 自身の OB' + r₂≥20 完全候補列挙 +
昇順 first-hit でもともと大域最小だった）。

**XR-3（REDUCE）**: q0'|q0 ⟹ minq'≤minq を出版表で検証 PASS。

**XR-4（LIFT 則）**: minq(2m)=2·minq(m)（m 奇数）は出版表の 12 対中
11 成立。**反例 m=15**: minq(30)=811801 < 2·571909。等号則の全称予想を
否定（拡張表では 16 対中 15・姉妹 kit 参照）。

**XR-5（INERT/TWO 実証）**: 出版 witness はすべて 3mod4 素因数なし・
v₂≤1・奇数 q0 は奇数 M。

**XR-6（OB' 軌道）**: q0=3..64 の全原始類の D₄ 軌道最小値 = 4。

**XR-C（独立センサス n=3..19・scripts/xr_census_indep.py）**: 第三の
方法（m 復元を訪問数 C(m,3) 逆写像でなく**盤メンバーシップ直接
スキャン**・キーも異なるパック幅・unique は sort+ランレングス）で
n=3..19 を完全再列挙。unique・m5・nonhalf・denom_hist・corner_hist・
m5_by_m すべて出版値と一致、**m≥5 円リスト 136,707 個が要素単位で
完全一致**（C(m,3) 逆写像自体も全円で交叉検証）。所要 ~55 秒。
evidence/xr-census-indep-n3-12.json・xr-census-indep-n13-19.json。

**XR-W（witness 円 235 個・scripts/xr_witness.py）**: 出版
witness-circles.json の全 235 行（初出 11・n9 非半整数 36 全部・
n13 分母14 全 4・n22 分母5 全 52・分母22 全 124・RC-SCAN 除外 8）を
独立検証: gcd(cu,cv,cd)=1・M=cd·base+cu²+cv²・盤方程式直接計数=m・
隅数=nc・非半整数性・R²>144・セクションサイズ。全 PASS。

**XR-FA（初出交叉）**: 初出 11 行の M が出版 minq と一致し、
出版 per-n 分母ヒストグラム（census n≤19・probe n≤22）に
より小さい盤での出現がないことを確認。全 PASS。

**XR-EX / XR-EX'（構成の機械検証）**: 出版 EX（g=(1+q0)+q0i・
M=(2q0²+2q0+1)⁴）を q0=1..64 で再検証。さらに**改良構成 EX'**
（g=1+q0i・M=(1+q0²)⁴・q0≥2）を提案・検証: 5 点の相異なり・
≡(1,0) (mod q0)・原始類・中心既約・格子点・類内計数 ≥5 すべて PASS。
q0=1 では ρ=g/ḡ が位数 4（ρ=i）で z_0=z_4 が衝突し 5 点にならない
こと（EX' の q0≥2 制限の正当性）も確認。
evidence/xr-witness.json。

## 2010z kit erratum in-place 修正の確認

`circle-70-closure-xcheck-2010z-20261216/evidence/census-nonhalf-notes.md`
28 行目は **{4: 16, 6: 20}** に修正済み（K2543 erratum 開示どおり）。
同ファイルの sha256 = f9b80fddf0272fbfbf7f7a5be24e77b8d36ec75fbce7b
5396ae5921482e1585e が同 kit MANIFEST-sha256 の記載と一致することを
確認（取得内容の sha256 再計算一致）。

## エピステミック状態

- 本 kit の XR 系はすべて**第三者独立実装**による検証（出版 kit と
  共有するのは標準的円方程式パラメトリーのみ）。
- XR-4 の LIFT 反例は全称予想の否定（観察の訂正）。erratum 2 件
  （K2543 過小主張・LIFT 等号則）を確定したが、出版**計数・表値に
  誤りは 1 件もなかった**。
- 決定性: XR-C 2 回（n=3..12・13..19 それぞれ 1 回 + 内部整合）・
  xr_witness 1 回（純関数）・XR-1..6 1 回（決定的・純関数）。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費。

## 再現

```
python3 scripts/xr_minq_indep.py <published-minq-table.json> out.json
python3 scripts/xr_census_indep.py 3 12 out1.json && python3 scripts/xr_census_indep.py 13 19 out2.json
python3 scripts/xr_witness.py <witness-circles.json> <minq-table.json> <xr-minq-ext-1e8.json> out.json
```

xr_witness.py は引数で witness 表・出版 minq 表・拡張表（姉妹 kit
`minq-structure-extension-2145z-20261216/output/xr-minq-ext-1e8.json`）
を指定する。census 交叉には出版 kit の output/census-n*.json・
probe-n*.json が相対パスで必要。

いずれも std ライブラリのみ・決定的。所要: xr_minq_indep ~20 秒・
xr_census_indep n=3..19 ~55 秒・xr_witness < 1 秒。
