# circle-square-width xcheck（1720z・2026-12-16）— K2538 第三者検証: XCHECK1720Z_OK（erratum 1 件・下游影響なし・全数値主張は再現・外部変異 4/4 kill）

- 対象: `research/experiments/circle-square-width-1745z-20261216/`（出版 commit 805b3761・2026-12-16 18:07:46Z・高速レーン）
- 検証者: 長期レーン 1720z セッション（GitHub API 経由・repo checkout なし）
- 結論: **XCHECK1720Z_OK**。X0/X1/X2/XR/MUT すべて実施。erratum 1 件（CHK-CONSTS の π 下界定数・
  表記上の問題で K2538 の定理・系・表の数値はすべて再現・確定）。11×11 空盤は UNKNOWN（不変）。

## X0（取得完全性）

- 4/4 git blob SHA 一致（ローカル sha1("blob <len>\0"+bytes) vs 出版 tree）:
  README.md `e3c3ae19`・output/log.json `ef36691e`・scripts/circle_square_width_cap.js `308f4c05`・
  MANIFEST-sha256 `6fc2a661`。末尾 LF 喪失なし。
- MANIFEST sha256 再 hash 3/3 一致（25c0f6b4…・ca29ecdd…・37e3de83…）。
- 出版時点で第三者検証なし（本 kit が最初の独立検証）。

## X1（再実行・開示事項なし）

- Node v22.23.5（upgrade 済み sandbox・出版と同一コード・shim なし・環境適応なし）。
- 3 回実行: すべて rc=0・`allPass=true`・checks=11（3181/3280/3343 ms・出版 totalMs=3066 と整合）。
- 出力 JSON は出版 log.json と content-identical（差分は `meta.generated`・`meta.totalMs`・
  各 check の `ms` のみ）。11 check: CHK-CONSTS / CHK-PRIM-ENUM / CHK-P-CROSS-K2534 /
  CHK-THRESH-SQ / CHK-RANGE-SQ / CHK-KP4-TABLE / CHK-S-SQ / CHK-LEMMA-SQUARE-GEO /
  CHK-CENSUS-SMALL / CHK-LB3-UPSET / CHK-MUT、すべて pass=true。

## X2（README 全数値主張 vs log.json 機械照合）— 75 PASS / 0 FAIL

- 決定行の算術（K2535 erratum と同型の箇所を重点検算）:
  18·130+147·104 = 2340+15288 = **17628** < 17678 = 133²−11（size-11 排除）✓
  22·130+198·104 = 2860+20592 = **23452** ≥ 17677 = 133²−12（size-12 は排除されず）✓
  18·129+147·104 = 2322+15288 = **17610** ≥ 17413 = 132²−11（132 では 11 は排除されず）✓
  ⌊11·10/6⌋=18・C(11,3)−18=147・⌊12·11/6⌋=22・C(12,3)−22=198・K_P^{(4)}(133)−3=104 すべて ✓
- 恒等式: 8119² = 2·5741²−1・204835 = 355·577・46104 = 113·408・4 < 204835/46104・
  π_lo·8119/5741 > 4（出版定数による）・577² = 2·408²+1 ✓
- 閾値: n₀=72（マージン 1.193964284036・二精度）・最小性 P_hi(71) = 279.363012389262 ≤ 280
  （ホネスティ 0.636987610738）・n₁=74（1.359489344632・最小性 0.723273185593）・
  遷移表 66..78 の P_lo 文字列 13 点・budget = 4(n−1)・pass フラグ ✓
- 系: K_P^{(4)} spot 15 点・K_P^{(4)}(68)=69>68・chain 域 [69,5000]・KP4 ≤ KPB [17,10000]・
  S×SQUARE 109（マージン 1.882740169456・ホネスティ 0.117259830436）・S×Barbier 135・
  S_lo(182) 窓 [930.509060233190, 930.509060233372] が公刊 930.5090602332745 を内包・
  K(664)=433・K(4913)=1648・up-set 新表 37 行・改善 37 行・漸近 1.2068/1.1350/1.1343・
  (6/4.096)^{1/3} ≈ 1.1356 ✓
- census: per-n 34/223/997/3402/9141/21665/46390/90874/167539/293443・maxM 表・total 633708・
  tightEq 790・prefixEq 9298・budgetTight 10・confirmedPM 624410（= total − prefixEq）✓
- 幾何: 4 隅円 198 個（n=3..200）・三角形 6768・最大 perim 17.071067811865 ≤ 20・
  Barbier 窓 0・長方形 2(w+h) ≤ 36 ✓
- K2534 交叉: P_lo(89)/P_hi(88) 文字列・閾値 89/91・マージン 1.1778073066734/1.4503705173385 ✓
- 歩みの記述: 閾値 4913→182→116→89→72・S×b 182→109（73 改善）・行転送必要域 72 個→55 個 ✓

## XR（独立実装・出版 JS とコード共有なし）— 97 PASS / 1 FAIL（FAIL = erratum 1）

`scripts/xr_k2538.py`（Python 3.12・fractions.Fraction + math.isqrt・依存なし）。
README の定義のみから再実装。出版 JS との差異（すべて開示済み・結果不変）:

- π は Machin 級数の厳密 Fraction 交互級数（項の床取りなし・区間幅 < 1e-30）。
  出版 JS は項を整数除算で床取り（→ erratum 1 の原因）。
- 原始ベクトル列挙は box（|a|,|b| ≤ 40）ではなく disk（norm ≤ 40）。接頭和は
  m ≤ 2000 で同一（norm ≤ 40 の全ベクトルが両方に含まれ昇順接頭で先頭に来る。
  disk 計数 ≥ 2001 を機械確認）。S 列も同様（disk norm ≤ 30・計数 ≥ 1649）。
- census の prefixEq/tightEq 分類は出版の float 近似（|pf−sumWFlt| < 1e-9）に対し
  正確なマルチセット比較（w の norm² の昇順列が原始接頭の norm² 列と一致 ⟺ 値等号）。
  結果: 区間窓ケース 0・計数完全一致（prefixEq 9298・tightEq 790・confirmedPM 624410）。
  出版の float 分類と正確分類が完全に一致し、census 内に平方因子の偶然一致ケースは存在しない。

再現した主張（すべて一致）: P_lo(89)/P_hi(88) 文字列一致・Barbier 閾値 89/91・
マージン 1.1778073066734/1.4503705173385・n₀=72（1e-12/1e-18 二精度）・最小性・n₁=74・
[72,2000] 全数・尾部比 21.552372418・K_P^{(4)} spot 15 点・K_P^{(Barbier)} spot 10 点
（README 括弧内: 17→29・90→89・100→95・116→105・136→116・140→119・181→141・664→335・
1000→441・10000→2040）・KP4 ≤ KPB [17,10000]・KP4(n) ≤ n [69,5000]・KP4(68)=69・
KP4(133)=KP4(132)=107・S×SQUARE 109・S×Barbier 135・S_lo(182) 窓文字列一致・
K(664)=433・K(4913)=1648・up-set 旧表（K2535 Barbier 側）37 行・新表 37 行・全行改善・
LB''' ≥ LB'' [69,10000]・pre-domain [17,68] 未到達・決定行 3 本・漸近実測 3 点・
理論定数 (6/4.096)^{1/3} ≈ 1.1356・KP4(10000)/10000^{2/3} ≈ 4.096（6/π^{1/3} と整合）・
census n=3..12 全数値（633,708 円・maxM 表・侵犯 0・budgetTight 10・tightEq 790・
prefixEq 9298・confirmedPM 624410）・4 隅円 198 個（各 n ちょうど 4 点 = 4 隅・
perim = 4(n−1) ちょうど）・三角形 6,768 個（perim の下界と上界の両側から ≤ 20・
最大 17.071067811865・Barbier 窓 0・厳密侵犯 0）・長方形。

**XR 強化（補題A の全称化）**: 補題A（P(k)/k 広義単調）は全 k で証明できる。
P(k)/k は原始ベクトル長の昇順接頭 k 個の平均であり、(k+1) 番目の要素
x_{k+1} ≥ 既存の最大値 ≥ その平均 なので平均は広義非減少。これにより出版の尾部論証
（n > 2000 で P(n)/n ≥ P_lo(2000)/2000 = 21.552 > 4）の機械検証域上限 k ≤ 3000 を
超える範囲（n > 3000）が厳密に閉じる。数値の変更なし（出版の機械検証とも 1e-18
下界の整数比較で一致）。

## MUT（外部変異・スクラッチコピー）— 4/4 kill

| 変異 | 内容 | 期待される検出 | 実測 |
|---|---|---|---|
| MUT-A | 予算 4→6（README「予算 +2 で n₀ 反転」） | CHK-THRESH-SQ FAIL | **kill**: n₀ got 158 expected 72 |
| MUT-B | K_P 予算 4→4.1（README「K_P 予算 4.1 でピン破壊」） | CHK-KP4-TABLE FAIL | **kill**: KP4(140) got 113 expected 111（CHK-LB3-UPSET も連鎖 FAIL） |
| MUT-C（XR 独自） | sqrtLo24 off-by-one（sqrt 下界を +1） | CHK-P-CROSS-K2534 FAIL | **kill**: P_lo(89) got 392.152126237830（CHK-S-SQ・CHK-LEMMA-SQUARE-GEO も連鎖 FAIL） |
| MUT-D（XR 独自） | Lmax 分母 6→7（⌊k(k−1)/6⌋ → /7） | CHK-LB3-UPSET FAIL | **kill**: 旧 up-set k=12 got 139 expected 140 |

内部 CHK-MUT 3 種（予算 4→9/2 で閾値 91 へ移動・軸ベクトル欠落で P_lo(89) 変化・
K_P^{(4)}(133)+5 で決定行反転）は出版スクリプト自身が実行時に検証済み（X1 で再確認）。

## Erratum 1（CHK-CONSTS・π 下界定数・下游影響なし）

- 主張: README・log.json の「3.141592653589793240 ≤ π ≤ 3.141592653589793300」のうち
  **下界は誤り**。真の π = 3.14159265358979323846264338… < 3.141592653589793240
  （違反約 1.54e-18）。上界 3.141592653589793300 は正当。
- 根拠: 出版 JS の `atanBounds` は級数項を `10n**18n / …` の整数除算で床取りし、
  交互級数の "lo" 部分和をそのまま下界として出力する。床取りバイアスの向きにより
  "lo" は保証下界ではなく、本件では真値を 1.54e-18 上回った。コードコメント
  （"terms are floored; error < K units, absorbed by wide margins"）は支配チェックの
  マージン（≈ 0.44）については正しいが、定数を「≤ π」と述べることはできない。
- 影響: **なし**。定理本体は π なし（純有理数）。Barbier 予算は正当な上界のみ使用
  （355/113 ≥ π・577/408 ≥ √2）。支配 4 < π√2 は正当な下界で成立
  （例: π ≥ 3.14159265 → π·8119/5741 ≥ 4.4428 > 4・マージン ≈ 0.44）。census の
  Barbier 判定も正当上界 204835/46104 のみ使用。CHK-CONSTS の pass 自体は
  「355/113 が上界である」ことと「4 < π√2」の検査としては有効。
- 修正案: 下界を正当な値（例: 3.141592653589793238・18 桁床）に置換。
  XR 厳密 Fraction Machin（区間幅 < 1e-30）による検証値:
  3.14159265358979323846264338327950288… ≤ π ≤ …50289（真値の 1e-30 隣近傍）。

## エピステミック状態

- 11×11 空盤は UNKNOWN（不変）・verdicts 不消費。
- K2538 は s_n 下界・円キャップの全称改良で 11×11 勝敗とは独立。
- check.py / build.py 未実施（repo checkout なし・慣例開示）。
- erratum 1 件は π 下界の定数表記のみ。K2538 の定理・系・K_P^{(4)} 表・up-set 表・
  決定行・census の全数値は X1/X2/XR で再現済み（第三者検証として確定）。

## 再現

```
# X1（出版 kit を取得後）
node scripts/circle_square_width_cap.js out.json   # ×3・allPass=true checks=11

# XR（本 kit）
python3 scripts/xr_k2538.py fast     # 約 3 秒（列挙・閾値・表・up-set・決定行・漸近）
python3 scripts/xr_k2538.py geo      # 約 2 秒（4 隅円・三角形・長方形）
python3 scripts/xr_k2538.py census   # 約 5 秒（n=3..12 全列挙 633,708 円）
```

- 実行ログ: `output/xr-log.txt`（fast 71 PASS + 1 FAIL〔= erratum 1〕・geo 8 PASS・
  census 18 PASS）。
- X0 記録: `evidence/fetch-hashes.md`・変異記録: `evidence/mutations.md`。
