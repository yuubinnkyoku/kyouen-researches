# 偶数帯軽量7本と奇数源 65..83 の minM 機械確定・loophole は倍加で消える（1130z・高速レーン s11）

## 概要

K2577 からの続き。偶数帯 Q=102..198 のうち出版 winM ≤ 1.05e8 の残り7本
{130, 138, 142, 146, 154, 158, 166} と、その奇数源 {65, 69, 71, 73, 77, 79, 83}
（出版 minq 表 K2561 系の域外・q0 ≤ 64 を超える初の奇数源）を同一走査で
minM 機械確定した。主結果:

1. **minM(71) = 26884225・minM(83) = 52145545 は q0 > 64 の奇数では初の
   loophole**（ncut5min 147 > first 143・167 > first 166）。
2. **minM(130) = 77102386 は帯域5番目の loophole**（ncut5min 131 > first 124）。
   勝者 winM 87991402 = 2·43995701 は源 65 の**非最適 M**（ncut5min 196 > 160）
   の倍加像で、53→106・63→126 と同じ「非最適源の像が勝つ」型。
3. **loophole は倍加で消えることがある**: 71→142 と 83→166 は
   源が loophole でも 2L が非 loophole の初ケース（41→82 は 2L 側も
   loophole だった）。83→166 では argmin 類の像は敗北（110 > 106）し
   **第3類（ncut5 173）の像が first 106 を達成**する。
4. 倍加最小性 minM(2k) = 2·minM(k) は 7/7 成立（支持 32/33 → **39/40**・
   例外 q0=30 のみ）。
5. 帯域 Q=102..198 の loophole 判定は 8/25 → **15/25**
   （loophole {102, 106, 122, 126, 130}・非 loophole 10 本）。
6. loophole 全体既知集合（更新）:
   {9, 21, 25, 41, 46, 47, 53, 63, 71, 78, 82, 83, 102, 106, 122, 126, 130}。
7. walkedM の真値 19,226,085 をシーブで確定（旧台帳 19,444,516 は誤り・
   own-bug 1 参照）。

## 定義（出版枠組み・K2554/K2561/K2576/K2577 と同一）

- admissible(M, q0): M の rep の剰余類 ρ mod q0 でサイズ ≥5 かつ
  gcd(ρx, ρy, q0) == 1 のものが存在
- minM(q0): 最小の admissible M
- witness M*(q0): first(q0) を達成する最小 M
- loophole: minM(q0) < M*(q0)（minM の類が first 不達成）
- 倍加最小性: minM(2k) == 2·minM(k)
- 倍加写像: rep (a,b) → (a−b, a+b)（√2 倍の 45° 回転・2M の rep に写る。
  類サイズと共円性は保存するが、ncut5 の軸平行 span 計量は回転で
  保存されない点に注意・下記「相似非不変性」）

## 主結果

### 奇数源（出版 minq 表 q0 ≤ 64 の域外・新規確定）

| q0 | minM | ncut5min | first | 判定 | admissible 類数 |
|---|---|---|---|---|---|
| 65 | 38551193 | 160 | 160 | 非 loophole | 4 |
| 69 | 30363125 | 156 | 156 | 非 loophole | 8 |
| 71 | 26884225 | 147 | 143 | **loophole** | 4 |
| 73 | 29995225 | 147 | 147 | 非 loophole | 4 |
| 77 | 51323185 | 155 | 155 | 非 loophole | 4 |
| 79 | 28496845 | 126 | 126 | 非 loophole | 8 |
| 83 | 52145545 | 167 | 166 | **loophole** | 12 |

witness 達成の直接検証: ncut5min(28404025, 71) = 143 = first(71)・
ncut5min(62538325, 83) = 166 = first(83)（検証電池 V2）。

### 偶数帯（winM ≤ 1.05e8 の残り7本）

| Q | minM | = 2·minM(k)? | ncut5min | first | winM | 判定 | 勝者類型 |
|---|---|---|---|---|---|---|---|
| 130 | 77102386 | ✓ (2·38551193) | 131 | 124 | 87991402 | **loophole** | 源 65 非最適 M 43995701（ncut5min 196 > 160）の像が 124 達成 |
| 138 | 60726250 | ✓ (2·30363125) | 113 | 113 | = minM | 非 | minM 像（argmin） |
| 142 | 53768450 | ✓ (2·26884225) | 85 | 85 | = minM | 非 | minM 像（argmin・**loophole 源 71 の像が勝つ**） |
| 146 | 59990450 | ✓ (2·29995225) | 88 | 88 | = minM | 非 | minM 像（argmin） |
| 154 | 102646370 | ✓ (2·51323185) | 130 | 130 | = minM | 非 | minM 像（argmin） |
| 158 | 56993690 | ✓ (2·28496845) | 91 | 91 | = minM | 非 | minM 像（argmin） |
| 166 | 104291090 | ✓ (2·52145545) | 106 | 106 | = minM | 非 | **第3類像**（argmin 像は 110 > 106・源 83 の ncut5=173 類の像が 106 達成・8/12 類） |

### 遺承則の精緻化（有限観察の更新）

K2577 の有限観察「2L が loophole ⟺ minM(L) の倍加像が first(2L) 不達成」は
「argmin 類の像」の意味で読むと 83→166 で修正を要する。精緻版:

> **2L が非 loophole ⟺ minM(L) の admissible 類のいずれかの倍加像
> （2·minM(L) における完全類）が first(2L) を達成する。**

- 達成類は argmin 類とは限らない: 71→142・69→138・73→146・77→154・79→158
  は argmin 類の像、**83→166 は第3類（ncut5 173 > argmin 167）の像**。
- 2L が loophole のケース（53→106・63→126・65→130・41→82）では
  minM(L) の全類の像が不達成で、勝者は非最適源 M
  （11476105・57101725・43995701・M*(41)=4119025）の像。
- 観察ケースは非 loophole 10（9→18, 21→42, 25→50, 47→94, 69→138,
  71→142, 73→146, 77→154, 79→158, 83→166）+ loophole 4
  （41→82, 53→106, 63→126, 65→130）の 14 ケース。全称主張ではない。

### ncut5 の相似非不変性（観察）

倍加写像 (a,b)→(a−b,a+b) は √2 倍 45° 回転で、共円性・類サイズは保存
するが軸平行 span 計量は保存しない。本キットの全構成で像類の ncut5 は
源類より小さかった: 147→85・167→110・173→106・160→131・156→113・
147→88・155→130・126→91・196→124・143→94・166→134。
普遍則としては主張しない（観察として記録）。

## 手法

窓分割昇順 minM 走査（K2577 キットと同一手法・窓幅 400000・
M = a²+b² を列挙し各 M の全剰余類を検査）。走査は厳密: 各 target の
出版 witness/winM（K2575・K2561 系）は admissible なので
firstAdmissible ≤ cap が保証され、cap までの走査で minM が確定する。
MAXCAP = 104291090（= winM(166)・最大の cap）。

実行は3レンジ分割（3000万・3300万・4130万ずつ・各コマンド 300 秒制限内）。
`--from/--to` と状態ファイル out-scan3.json による再開機能・窓ごとの
incremental save（out-scan3.json.progress）つき。

Node.js 独立第2実装（xcheck3_node.js）は b 外ループ列挙・独自 isqrt/gcd・
オンザフライ rep 生成で Python 版と独立に書かれている。3パート実行
（4000万・4000万・2430万）で 14/14 の firstAdmissible が完全一致。

walkedM（[1, 104291090] の二平方和 M の個数）はシーブ
（sieve_count.js・Uint8Array 直接マーク）で真値 19,226,085 を独立確定し、
Python 3 レンジ（5,744,784 + 6,045,037 + 7,436,264）・
Node 3 パート（7,590,802 + 7,273,401 + 4,361,882）と一致
（レンジ2・3の Python 値はリセット前実行の記録とも一致）。

## 検証電池（outputs/out-verify3.json・allPass: true）

- **V0 walkedM 交叉検証**: xcheck walkedM == シーブ総数 19,226,085。
  旧台帳 19,444,516 は誤り（own-bug 1）。
- **V1 brute-force span**: 14 target の minM の全 admissible 類
  （88 類・サイズ ≤6）で C(m,5) 総当たり min span と窓版
  _min_span5_exact が不一致 0。
- **V2 倍加像の明示構成**: 各 (k, 2k) で minM(k) の全 admissible 類の
  (a,b)→(a−b,a+b) 像が 2M の rep であること・mod 2k で原始類をなす
  こと（K2557 分裂補題）・完全類（像 + 追加 rep）の ncut5 の
  min-over-classes が記録値（85・106・113・88・130・91・131）と一致。
  witness 達成（143・166）・130 勝者源（43995701 で ncut5min 196・
  像 124・ncut5min(87991402, 130) = 124）も直接検証。
- **V3 変異**: MUT-PRIM-71（原始性検査除去 → 25205）・
  MUT-SIZE4-71（≥5→≥4 → 1456985）が minM を変える（2/2 KILL・
  リセット前実行の記録値とも一致）。
- **V4 first 表整合**: 非 loophole 11 本は ncut5min == first ==
  witness 達成、loophole 3 本は ncut5min > first かつ
  firstAdmissible < witness（14/14）。
- **V5 アンカー**: 出版 minM 13 分母 {1, 2, 3, 5, 9, 11, 13, 15, 19,
  21, 25, 46, 62}（1030z kit outA-minM.json）を wv2core.min_m_fast で
  再導出し全一致（13/13）。
- **決定性**: リセット前実行（消失）の記録値 14/14 と再構築実行が
  全値完全一致（環境リセットをまたいだ再現性の交叉検証）。

## own-bug 3 件（開示）

1. **walkedM 旧台帳の誤り**: リセット前セッション記録の walkedM
   19,444,516 は誤り。真値は 19,226,085（シーブ・両実装一致）。
   レンジ2・3の記録（6,045,037・7,436,264）はシーブと完全一致するため、
   誤差 218,431 はリセット前実行のレンジ1台帳（おそらく中断再開時の
   二重カウント）に局在する。機構はリセット後復元不能。数学的内容
   （14 値・loophole 判定）は無影響（全値一致）。
2. **初回実行のタイムアウト**: リセット前の scan3 は 14 target を
   1 コマンド（300 秒制限）で走査してタイムアウトした。レンジ分割と
   incremental save を追加してから完走した（プロセス開示）。
3. **V2 期待値の誤り（再構築時に機械が捕捉）**: 再構築した検証電池は
   当初 83→166 の達成を argmin 類の像（110）と誤期待した。調査の結果、
   勝者は第3類（ncut5 173）の像（106）で、電池を min-over-all-classes
   意味論に修正した。またリセット前記録の「witness71→143 達成・
   witness83→166 達成」は witness M 自身の first 達成（143・166）の
   意味であり、**像**の意味で読むと偽（像類は 94・134 を達成・
   倍加写像は span 計量を保存しない）。意味論を明示して再検証した。

## エピステミック状態

- minM 14 値・loophole 判定・witness 達成・勝者構成: **有限完全列挙**
  （走査上限 = 出版 witness/winM ≤ cap のため取りこぼしなし）。
- 倍加最小性 39/40・遺承則精緻版・相似非不変性の傾向: **有限観察**
  （全称主張ではない）。
- walkedM 19,226,085: [1, 104291090] の二平方和 M の個数の
  **全称カウント**（シーブ・3 実装一致）。
- 残りの偶数帯 10 本（150, 162, 170, 174, 178, 182, 186, 190, 194, 198・
  winM ≥ 1.3e8）は未走査。4|Q 帯（156, 164 など）の first は
  K2575 時点で未確定のまま（78→156・82→164 の遺承判定に必要）。

## ファイル

- scripts/scan3_band7.py: 窓分割 minM 走査（14 target・再開可能）
- scripts/xcheck3_node.js: Node.js 独立第2実装（3 パート・--final で照合）
- scripts/sieve_count.js: walkedM 真値のシーブ（out-sieve.json）
- scripts/verify3_battery.py: 検証電池 V0..V5
- scripts/wv2core.py: 類機械（1030z kit と同一ファイル・SHA 一致）
- outputs/out-scan3.json: 本番走査結果（14 target・doubling・類構造）
- outputs/out-xcheck3-node.json: Node 照合（allMatch: true）
- outputs/out-sieve.json: walkedM 真値
- outputs/out-verify3.json: 検証電池（allPass: true）

## 再生成

```sh
python3 scan3_band7.py --from 1 --to 30000000          # ~265s
python3 scan3_band7.py --from 30000001 --to 63000000   # ~180s
python3 scan3_band7.py --from 63000001 --to 104291090  # ~95s
node xcheck3_node.js --from 1 --to 40000000            # ~176s
node xcheck3_node.js --from 40000001 --to 80000000     # ~85s
node xcheck3_node.js --from 80000001 --to 104291090 --final  # ~27s
node sieve_count.js                                    # ~1s
python3 verify3_battery.py                             # ~26s
```

wv2core.py は research/experiments/witness-v2-doubling-census-1030z-20261217/scripts/wv2core.py
と同一（MANIFEST の SHA-256 で照合可）。scan3_band7.py の sys.path は
実行ディレクトリ指向（要同梄置）。
