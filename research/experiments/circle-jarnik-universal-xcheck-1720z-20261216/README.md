# circle-jarnik-universal xcheck（1720z・2026-12-16）— K2486 kit 第三者検証: XCHECK1720Z_OK（erratum 1 件・全数値主張は再現・外部変異 4/4 kill）

- 対象: `research/experiments/circle-jarnik-universal-0245z-20261216/`（K2486・2026-12-16 02:45Z 出版・高速レーン）
- 検証者: 長期レーン 1720z セッション（GitHub API 経由・repo checkout なし）
- 結論: **XCHECK1720Z_OK**。X0/X1/X2/XR/MUT すべて実施。erratum 1 件（README の
  表範囲表記・数値自体はすべて正しい）。K2486 kit の最初の第三者検証。
  11×11 空盤は UNKNOWN（不変）。
- セッション中に sandbox リセットが一度発生したため、対象ファイルの再取得と
  X1/MUT/XR/X2 の全測定をリセット後にやり直した（本 README の数値はすべて
  リセット後の実測）。取得した script・README は blob SHA 一致で転写検証済み。

## X0（取得完全性）

- 5/5 git blob SHA 一致: README.md `e78034cd`・MANIFEST-sha256 `d7f347f9`・
  output/log.json `56214fc5`・scripts/circle_jarnik_universal.js `62b24db4`・
  output/run1.log `e2ef0a7b`（run2/3.log も同一 blob・run*.err は空 blob `e69de29b`）。
- MANIFEST sha256 再 hash 4/4 一致（README 97450216…・log.json 6c6fe99e…・
  run*.log ffec77b6…・script cc3b78c0…）。
- 末尾 LF 喪失なし。詳細は `evidence/fetch-hashes.md`。

## X1（再実行・開示 2 件）

- Node v22.23.5・3 回実行。**stdout は出版 run1.log と byte-identical**
  （md5 4c07fdb604239d039679f1ba8a199361）・**log.json も出版と byte-identical**
  （md5 9765e58f6d347ad6e48bc72829f2af8e）。11 check すべて PASS
  （`CIRCLE-JARNIK-UNIVERSAL OK checks=11 bad=0`）。決定論的（Date・乱数なし）を確認。
- 開示 1: 当 sandbox の stderr は 176B（Node の UNDICI-EHPA 実験的警告・環境由来）。
  出版 run*.err（0B）と内容が異なるが、スクリプト由来の出力ではない。
- 開示 2（再現性注記）: スクリプトは出力を `__dirname + '/../output/log.json` の
  固定相対パスに書く。`output/` ディレクトリが無いと全 11 check PASS の**後**に
  writeFileSync が ENOENT で失敗し rc=1 になる（実測）。チェック結果には影響しないが、
  再現時は kit のディレクトリ構成（scripts の隣に output/）が必要。

## X2（README 全数値主張 vs log.json 機械照合）— 46 PASS / 0 FAIL

`scripts/x2_k2486.py`（対象 README と log.json の byte 検証コピーを読む機械照合・
出版 JS とコード共有なし）。erratum 検出は X2-33。

- 係数: A = 25490845979/1543500000（≈ 16.5150）・B = 11781/2000 = 5.8905・
  C = 3179/2016（≈ 1.5769）・導出 A = (22/7)d² + (102/7)/d・
  B = 2(22/7)d(17/24)・C = (22/7)(17/24)²（d = 1323/1000）すべて厳密一致。
- 多項式: P(17) = 14840828861/385875000 > 0・P'(17) = 115608437491/385875000 > 0・
  3·17 − A = 53227654021/1543500000 > 0（log detail 文字列と厳密一致）。
- 定数チェーン: (11/7)(17/12) = 187/84・4·187/84 = 187/21・ケースA (22/7)(17/12) =
  187/42 ≤ 187/21・4·17/12 = 17/3・187/21 + 17/3 = 102/7 ✓。
- s_n 表: universal k=8..73（66 行）・exact 33→4958・40→9137・50→18422・60→32507・
  73→59638・safe odd 11→133・12→165・32→4495・open set 2390 個・
  LB'(4913)=32・LB''(133)=11・LB''(4911)=LB'(4913)=32・漸近 4 点 ✓。
- K2482 交叉: k=7..14 → 17/32/53/82/118/164/218/284 ✓。
- 17³ = 4913・(5100−4913+1)+7 = 195 ✓。

## XR（独立実装・出版 JS とコード共有なし）— 41 PASS / 0 FAIL

`scripts/xr_k2486.py`（Python 3.12・fractions.Fraction・出版 JS とコード共有なし）。
README/スクリプトヘッダの定義のみから再実装。log.json（kit 内 byte 検証コピー）は
表の照合のためだけに読む。主な差異（開示・結果不変）:
π ≤ 22/7 は自前の厳密 Machin 級数（Fraction・交互級数の偶数項部分和を上界・
奇数項部分和を下界とする保証つき区間）で機械証明（出版は古典として引用）・
整数立方根は二分法で独立実装・up-set 閾値は「最後の未達成 n を探す」方式で
独立実装。実行時間約 3.2 秒。

再現した主張（すべて一致）:
- 定数・係数導出（A・B・C の厳密分数）・C8 恒等式
  (22/7)(dt+17/24)² + (102/7)t²/d = At² + Bt + C（t = 17,18,20,25,40 で厳密一致）。
- P(17)・P'(17)・3·17−A の厳密値（出版 detail 文字列と完全一致）・
  P(t) > 0 を整数 t ∈ [17,500) で直接検証（解析論証 P'' > 0・P' 増加・P(17) > 0
  と整合）。
- スポット検証 195 点（[4913,5100] 全数 + 7 標本）: 独立の整数 D（二分法立方根）で
  (22/7)(D+17/24)² + (102/7)n/D < n が全点で成立・最も厳しいのは n = 4913
  （slack ≈ 33.9・出版値と一致）。
- s_n 機構の完全再現: universal 表 66 行・exact 表 44 行・safe odd 表 23 行が
  **全行厳密一致**（up-set 性は k ∈ {10,20,32,50,70} で直接検証）・K2482 交叉 8 点・
  LB'(n) の [4913,60000] 広義単調・lbExact = lbUniv（n ∈ [4913,6000] で恒等性確認）・
  LB'(4913)=32・LB''(133)=11・レジーム境界連続・open set 2390 個・
  漸近 4 点（1.02 < v < 1.1 で README の ≈ 1.03〜1.05 と整合）。
- mcap レジーム（n ≤ 132 | 偶数 | n ≥ 4913 → n・奇数 133..4911 → n+1）の整合。

XR の信任範囲（開示）: C1（弦ベクトルの相異）・C3（flip 計数 ≤ 8 → 成分 ≤ 4）・
C4/C5（成分長・ラン統合の幾何）・Jordan 不等式は証明レベルの主張であり
本 XR はその幾何的内容を再検証しない（出版と同一の信任水準）。機械検証可能な
算術 chain（定数・係数・多項式・表・レジーム）はすべて独立再現した。

## MUT（外部変異・スクラッチコピー）— 4/4 kill

| 変異 | 内容 | 実測 |
|---|---|---|
| MUT-A | d = 1323/1000 → 2/1（D スケーリング破壊） | **kill**: CHK-MAIN-POLY FAIL（P(17) = −1973003/2016 < 0） |
| MUT-B | √2 上界 17/12 → 17/11（定数チェーン破壊） | **kill**: CHK-SELFTEST-CONST + CHK-LAMBDA FAIL |
| MUT-C | comb3 分母 6 → 7（計数定数破壊） | **kill**: CHK-SN-K2482 FAIL（k=8..14 の 7 行すべて差異: 27/45/70/100/140/186/244）+ CHK-SN-EXACT-LARGE FAIL |
| MUT-D | λ = 102/7 → 104/7（弦予算破壊） | **kill**: CHK-LAMBDA + CHK-MAIN-POLY FAIL（P(17) = −27727513417/1157625000 < 0）。さらに [4913,5100] の全 n が変異後 bound を満たさず CHK-MAIN-SPOT が TypeError でクラッシュ（FAIL 2 行は出力済み） |

## Erratum 1（README・s_n 表の範囲表記・数値影響なし）

- README「k=32..73 は log.json の sn_exact_thresholds_nge_k_nge4913」に対し、
  実際の表は **k=30..73 の 44 行**（k=30, 31, 32 はすべて閾値 4913）。
  README が表の範囲を 2 行分過小に記述している（log detail の "thresholds k=30..73"
  が正しい）。表の値自体は XR が全 44 行を独立再現しすべて正しい。
- 影響: なし（表は log.json が正であり、README の引用スポット値
  33→4958 等も正しい）。修正案: README の「k=32..73」→「k=30..73」。

## エピステミック状態

- 11×11 空盤は UNKNOWN（不変）・verdicts 不消費。
- K2486 の閾値 4913 は K2529（664）→ K2532（182）→ K2533（116）→ K2534（89）→
  K2538（72）へと改良済みだが、本 kit の出版時点の主張はすべてそのまま有効
  （初等証明による奇数 open 有限化の最初の到達点）。
- check.py / build.py 未実施（repo checkout なし・慣例開示）。
- erratum 1 件は README の表範囲表記のみ。定理・系・表の全数値は X1/X2/XR で再現
  （第三者検証として確定）。

## 再現（kit 単独で完結・GitHub 取得不要）

```
# X2（README 全数値主張 vs log.json・46 PASS）
python3 scripts/x2_k2486.py        # evidence/target-README.md + output/log.json を読む

# XR（独立再実装・41 PASS・約 3.2 秒）
python3 scripts/xr_k2486.py        # output/log.json を読む

# X1（対象 kit の JS・scripts の隣に output/ が必要）
node scripts/circle_jarnik_universal.js    # ×3・stdout/log.json byte-identical
```

- X2 実行ログ: `evidence/x2-log.txt`（46 PASS・erratum 検出 X2-33 を含む）。
- XR 実行ログ: `output/xr-log.txt`（41 PASS）。
- X0 記録: `evidence/fetch-hashes.md`・変異記録: `evidence/mutations.md`。
- `evidence/target-README.md` と `output/log.json` は対象 kit の byte-identical
  コピー（blob SHA は fetch-hashes.md）。
