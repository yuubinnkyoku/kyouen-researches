# K2534 キット第三者 xcheck（circle-barbier-pcap・1620z長期レーン）

日: 2026-12-16・長期レーン（1620z セッション・継続）。
対象: `research/experiments/circle-barbier-pcap-1625z-20261216/`
（K2534・Barbier/Cauchy 周長・直径予算・出版 16:29:46Z・commit a5e53184）。
**結論: XCHECK1620Z_K2534_OK（X1/X2/XR/MUT 全層 PASS・X0 は erratum 1件を検出・記録・修正済み）**。

出版済みデータのみで実施（repo checkout なし・mount 不使用・PC 到達不可）。
独立実装は README/K2534 項目の数学的記述のみから構築（出版 JS とコード共有なし）。

## X0: fetch 正本再hash（erratum 検出→復元→MANIFEST 3/3 一致）

GitHub API fetch → git blob SHA 照合の結果、**対象キットの 4 ファイル**
（script・log・README・MANIFEST）すべてで**末尾改行 1 バイトが欠落**していることを検出
（repo 側 blob SHA: script `6f29956d`・log `447a93ee`・README `dd24932b`・
MANIFEST `6e28a7a4`）。これは 1615z push について出版者が d1ecf96a で修正したのと
**同一障害**（push 経路の末尾 LF 喪失）で、K2534 分は本 xcheck 時点で未修正だった。

意図正本（LF 復元）の sha256 は MANIFEST 3 エントリと完全一致
（script `e279598c…`・log `0ed51cf5…`・README `896b3914…`）。
すなわち MANIFEST は正しく・repo 実ファイルのみが 1 バイトずつ短い。
本セッションは d1ecf96a・b621e9fd の前例に従い、LF 復元の fix commit を main に
反映した（下記「erratum 修正」）。詳細は `evidence/fetch-hashes.txt`。

## X1: 出版 verifier 3 回再実行（content-identical PASS）

Node v22.23.5 で 3 回実行（rc=0×3・allPass=true×3・29 チェック）。
生成 log は出版 log と**内容一致**（差分は `meta.generated` と各チェックの `ms` のみ・
キット自身の再現仕様どおり）。内部変異 MUT-1..7 も各再実行で PASS。
`evidence/x1-rerun.md` 参照。

## X2: 主張と log の照合（全 PASS・29 チェック）

閾値 89（b·(n−1) 規約）・91（b·n 規約）・マージン 1.177807306・
honesty P_hi(88) < B·87（マージン 1.450370517）・遷移表 85..93・
K_P 表（90→89・100→95・116→105・136→116・181→141・664→335）・
旧予算比較（P 369・S 433・K(4913)=1648）・S×Barbier 135/137・
census 633,708・tightEq 790・三角形 6768・K0784 witness 24点・
x²+y²=25/1105/5525/2210（12/32/48/32点）・N_k 表 12→163..40→9137・
K表新13点（136→135..664→393）すべて README/log 記載と一致。

## XR: 独立再実装（README 数学記述のみから・Python/Fraction・全 PASS）

`scripts/xr_barbier.py`（閾値・表・全称）・`scripts/xr_barbier_exh.py`（小盤全列挙）・
`scripts/xr_barbier_poly.py`（Barbier 補題の円・三角形対照）・`scripts/xr_barbier2.py`
（補助値）。出版 JS とコード共有なし。数値判断はすべて厳密:
有理数は Fraction・平方根和は整数スケール区間
（prefix P[k] = Σ isqrt(m≪128) = Σ floor(√m·2⁶⁴) により
P[k]/2⁶⁴ ≤ Σ√m < (P[k]+k)/2⁶⁴ の区間幅 k·2⁻⁶⁴ でマージン ~1 に対し厳密）。

- **定数**: B = (355/113)·(577/408) = 204835/46104（厳密・Fraction）。
  B < b_old = 122901/23956（比率 ≈ √3/2）。
- **閾値（厳密）**: n₀ = 89（P(89) > B·88・P(88) ≤ B・87）・n₁ = 91（b·n 規約）。
  マージン float 1.177807306673401・honesty 1.4503705173385129（出版値
  1.177807306/1.450370517 に一致）。遷移表 85..93 は P_lo・B(n−1)・pass の
  全 27 項目が文字列レベルで完全一致（B 側は Fraction から 1e-9 床取りで再現）。
- **全称**: [89,2000] 全数・さらに [89,10⁵] まで拡張して 0 侵犯（厳密比較・
  原始ベクトル box 235 は m ≤ 55225 を完全被覆し prim 134,992 本 ≥ 10⁵ で
  P(k) の完全域）。尾部 P(2000)/2000 = 21.552372418 > B > 4.4429。
- **K_P 表**: 6 点すべて一致（89/95/105/116/141/335）。旧予算 P 369・S 433・
  K(4913) = 1648 も一致。S×Barbier は 135（S(135) > B·134・S(134) ≤ B·133）・
  n₁ = 137・S_lo(135) = 595.9631526366095・B·134 = 595.3472583723754・
  マージン 0.6158942642340/1.3443399853453（出版値に一致）。K表新13点も全一致。
- **交叉**: K2533（b_old×P）: 116/118・マージン 2.075404443866205/0.6045647177643332。
  K2532（b_old×S）: 182/184・S(182) = 930.5090602332745（自前厳密値・公刊下界
  930.50906023319 を上回り公刊窓 [930.50906023319, 930.509060233372] に内包）。
- **殻・原始表**: |v| ≤ 30 で 2820 vector/299 shell・|v| ≤ 40 原始 3064 本
  （K2532/K2533/K2534 meta と一致）。
- **小盤全列挙（census・最重要）**: n = 3..12 の全円を独立列挙
  （三重ループ整数外接円キー）。**per-n 円数 34/223/997/3402/9141/21665/46390/
  90874/167539/293443・計 633,708・maxM 4/8/8/8/8/12/12/12/12/16 がすべて出版値と
  完全一致**。各円で弦ベクトル相異（侵犯 0）・有向方向相異（侵犯 0）・
  **新予算 Σ|v| ≤ B·(n−1)（侵犯 0・厳密）**・**Barbier 補題の幾何本体
  perim ≤ (355/113)·diam（113·perim ≤ 355·√D_max の厳密区間比較・侵犯 0）**・
  tightEq = 790（出版値と完全一致・float 1e-9 規約）。
- **Barbier 補題対照（poly）**: K0784 witness (2x−25)²+(2y−25)²=650 の 24 点・
  x²+y²=25/1105/5525/2210（12/32/48/32 点）の弦多角形で perim ≤ π·diam が
  厳密成立（弦和上界は出版 chord_sum_hi に 1e-6 未満で一致）。
  5×5 箱（36 格子点）の非退化三角形 **6,768 個**が出版値と完全一致し、
  すべて perim ≤ π·diam（厳密）。

## MUT: 外部変異 3/3 検出（出版キット無接触・scratch copy）

- eMUT-1: π 上界 355/113 → 355/112 → CHK-CONSTS・CHK-K2532-CROSS・CHK-K2533-CROSS が kill。
- eMUT-2: 原始列挙から (+1,0)/(−1,0) を欠落 → CHK-PRIM-ENUM（Möbius 交叉）・CHK-K2533-CROSS が kill。
- eMUT-3: census 同心円キーから K を欠落 → CHK-CENSUS-SMALL が kill。

観察として、CHK-THRESH-P-BARBIER は n₀=89 を pin しておらず自己整合的であるため
（eMUT-1 で PASS のまま）、定数層・交叉層が composite theorem の閾値を固定する
構造になっていることを確認（欠陥ではなく設計の開示記録）。

## erratum 修正（本セッションで実施・前例 d1ecf96a に準拠）

対象キットの 4 ファイル（scripts/circle_barbier_cap.js・output/log.json・README.md・
MANIFEST-sha256）に末尾 LF を復元する fix commit を main に反映
（修正後に MANIFEST sha256 3/3 が repo 実ファイルに対して成立）。
X0 の検出記録（復元前 blob SHA・復元後 sha256）は `evidence/fetch-hashes.txt`。

## エピステミック状態（慣例開示）

- **11×11 空盤は UNKNOWN（不変）**・verdicts 不消費。本結果は円の点数上限
  （maxCircle(n) < n・n ≥ 89）のみを扱い、勝敗とは独立。
- 定理は全称命題で、有限実験（census・poly 対照・[89,10⁵] 拡張）は corroboration。
  証明チェーン（補題V・P・BARBIER・A）のうち計数側（P・A・閾値・census）を本 xcheck が
  独立実装で確認。補題BARBIER の解析証明（Cauchy 射影公式・2単調チェーン論法）自体は
  数学的レビュー対象であり、本 xcheck はその数値帰結（全円・全三角形・5円対照）で確認。
- check.py / build.py 未実施（repo checkout なし・慣例開示）。
- 並走活発（1605z セッションが K2533 第三vantage キットを出版済み・本キットは
  K2534 の第二vantage として独立）。push 直前 HEAD 再取得・fetch-back git blob SHA 照合実施。

## ファイル

- `scripts/xr_barbier.py`・`scripts/xr_barbier_exh.py`・`scripts/xr_barbier_poly.py`・
  `scripts/xr_barbier2.py`: 独立実装（閾値/表/全称・census・poly 対照・補助値）
- `output/xcheck-results.json`: 全層の結果統合
- `evidence/fetch-hashes.txt`: X0 の hash・blob SHA・erratum 記録
- `evidence/x1-rerun.md`: X1 の 3 回実行記録
- `evidence/mutations.md`: 外部 MUT 3 種の詳細
