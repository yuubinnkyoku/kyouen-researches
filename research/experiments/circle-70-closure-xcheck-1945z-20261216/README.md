# K2541 kit 第三者検証（長期レーン・1945z xcheck）— XCHECK1945Z_K2541_OK

kit: `circle-70-closure-xcheck-1945z-20261216`（長期レーン・scheduled task・PC到達不可）
対象: `research/experiments/circle-70-direction-window-closure-1905z-20261216/`
（K2541: maxCircle(70) < 70・方向窓閉包・commit 08d63486）+ self-check kit
`circle-70-closure-selfcheck-1910z-20261216`（commit 0ec293be）

## 結論

**XCHECK1945Z_K2541_OK** — 全層 PASS・erratum 0件・補遺1件（論証の暗黙ステップ・真）・
ロバスト性観察1件（kitのassertがpinしない計数がある・出版値は正しい）。
K2541 の kill ステップ（m=70 の方向集合は実現不可能）は第三者として独立確認された。
**11×11 空盤は UNKNOWN（不変）**・verdicts 不消費。

vantage重複の開示: 対象kitは (1) 出版検証器（接尾辞最小和 DFS + 整数 det4）と
(2) 同一セッション self-check kit（combinations・swap空間DFS・Fraction外接円）の
2実装で確認済み。本xcheckは第三者としての独立実装であり、重複層（定数・窓幅・
列挙計数・閉計数・円循環0）はすべて一致。非重複層は後述の XR2（互補側列挙）・
XR4（実円7,966個の構造補題全数検証）・XR4a（K2533センサス交叉）・X2（外部変異7種）。

## X0 — 正本取得とhash照合

GitHub から11ファイル取得し、**git blob SHA 11/11 一致**（kit 6ファイル +
self-check 5ファイル）。MANIFEST-sha256 再計算 **9/9 一致**（kit 5 +
selfcheck 4）。記録: `evidence/x0-blob-shas.md`。

## X1 — 出版検証器の再実行

`python3 scripts/circle70_closure.py output/log.json` を3回実行:
rc=0 ×3・**stdout 3回とも出版 stdout.txt と byte-identical**・
log.json は出版 log.json と **meta.generated を除き内容一致**（出版も同様に
generated のみ差分）・stderr 0B ×3。記録: `evidence/x1-rerun.md`。

## X2 — 外部変異（スクラッチコピー・7種）

| 変異 | 内容 | 結果 |
|---|---|---|
| MUT-A | P(70) pin 273532060494346 → ...345 | **KILL**（CHK-CONSTS FAIL） |
| MUT-B | k=4 予算分子 27913 → 27914（pin保持） | **KILL**（CHK-CONSTS FAIL） |
| MUT-C | det4 → 常に 0 | **KILL**（CHK-ENUM70 k=4 cyclic 4候補 + CHK-CONTROL-NEG） |
| MUT-D | 閉条件フィルタを常に True | **KILL**（2 FAIL） |
| MUT-E | 列挙域 ≤ 34（√34クラスの24要素を削る手前） | non-kill（構造的: 長い24要素は列挙に現れない・selfcheckの pool=72 と整合） |
| MUT-E2 | 列挙域 ≤ 29（√34クラス削除） | **KILL**（CHK-K4-STRUCTURE enumerated 0） |
| MUT-F | t2 units に (1,1) 追加 / 閉条件の符号反転 | non-kill（t2閉集合に質量なし・開示） |
| MUT-G | bound2 = bound − 10¹² の −10¹² を削除 | check-level は通るが **データレベルで検出**（t2 enumerated 476→122288・closed 0→920） |

詳細: `evidence/mutations.md`。non-kill 2件は感度帯の構造的限界として開示
（kitの健全性に影響しない）。

## XR — 独立実装による再導入（scripts/xr70_xcheck.py・13チェック・3回 byte-identical）

- **XR1 CONSTS-2PREC**: 原始ベクトル表を独立構築。**長さ² ∈ {51,52} に原始ベクトル
  なし**（51 = 3·17 は二乗和を持たない・52 = 2²·13 の表現 (±4,±6) は偶偶で非原始）
  → 対象kitの「√53 強制 ⟹ 長さ² ≤ 50」の暗黙ステップを補完（**補遺1件・真**）。
  P(70) を 1e12 と 1e18 の二精度で独立計算（273532060494346 /
  273532060494381044852・差 ≤ 70·10⁶ で整合）・予算を Fraction で厳密
  （56065/204・37297/136・27913/102）・m≥71 排除と √53 強制も二精度で成立。
- **XR2 COMPLEMENT-ENUM（本xcheckの主独立層）**: 96要素域の**互補側**（除外26要素・
  降順・接尾辞**最大**和枝刈り）で全列挙。bijective恒等式
  Σflo(W) ≤ bound ⟺ Σflo(E) ≥ TOT − bound（TOT = 441649600920796）。
  **k=4: 28/4/0・k=3: 4740/28/0・k=2: 122288/184/0・t2: 476/0/0 全一致**。
  さらに閉集合を**集合レベルで**出版 forward DFS の閉集合と比較 → **全kで一致**
  （個別のWの同一性まで確認・計数一致より強い）。出版kitとは探索方向も
  枝刈りも全く異なる実装（1910z selfcheck の swap空間DFS とも異なる）。
- **XR3（XR2内蔵）円循環の独立検査**: det4 も Fraction も使わない整数の
  外接円交叉乗算検査（|P|²·det + Dn·Px + En·Py = 0）で全閉集合 4+28+184 個が
  非円循環 → **cyclic 候補 0 を第三実装で確認**。
- **XR4a CENSUS-COUNT**: n=3..12 の盤上の格子点を通る全円（≥3点・重複除去）を
  独立全列挙し per-n 計数が **K2533 XR センサスと完全一致**
  （34/223/997/3402/9141/21665/46390/90874/167539/293443・計 633,708）。
- **XR4b CENSUS-STRUCT（本xcheckの主実証層）**: **m ≥ 5 の実円 7,966 個**
  （n=4..12）すべてについて、K2541 が列挙フィルタとして使う必要条件の
  **全数検証**: (i) 弦方向の相異（補題V）・(ii) 閉・(iii) chop 予算
  perim ≤ 4s − k(2−√2)（等号許容・**各盤ちょうど1円が等号達成**＝8点円と整合）・
  (iv) 床和の列挙許容性 P_lo(m) ≤ Σflo12(W) ≤ bound_k（両側・厳密整数）・
  (v) t-構造窓 Σ(t−1)|w| ≤ BUD_k − P(m)・(vi) 角ソート累積多角形が自前の整数
  外接円検査で円循環 **かつ** 実円の頂点と平行移動で一致。
  **反例 0・偽陽性フィルタ 0** — 列挙域は実現可能な方向集合を落とさない
  （completeness の実証）とともに、円循環検査が実円を偽陰性に落とさない
  （n=70 での全滅が構造的なもの）ことを7,966例で確認。
- **XR5 CONTROL-INDEP**: (n=4, m=8, k=4) 陽性対照を最安16要素の combinations +
  自前の整数外接円で独立再導入（窓幅 8.495606e-06・ちょうど1集合・閉・円循環・
  頂点 = s=3 切り取り正方形）。陰性対照: 8点円から1点を円外の点に置換 → 拒否。

## 補遺・観察（erratum なし）

1. **補遺（論証の暗黙ステップ・真）**: 対象kit README の列挙完全性 (a)
   「長さ² ≥ 53 の要素は予算侵犯で強制除外 → 列挙域は長さ² ≤ 50」には
   「**長さ² ∈ {51, 52} に原始ベクトルが存在しない**」という無検証の暗黙ステップが
   含まれる（kit 検証器は CHK-CONSTS で P_lo(69)+flo12(53) > BUD_2 は検査するが
   この gap は検査しない。gap に原始ベクトルがあれば列挙域は不完全になり
   証明が崩れる負担ステップ）。第三者検証で真と確認（XR1）。修正判断は
   chain-owner（README の完全性節に1行加えるのが最小修正）。
2. **ロバスト性観察**: CHK-ENUM70 は cyclic==0 のみを assert し、
   enumerated/closed/t2 の計数（28/4・4740/28・122288/184・476/0）を
   assert しない（MUT-G は check-level を素通りしデータ比較でのみ検出）。
   出版データ自体は正しく（XR2 で全計数を独立pin）、kit の allPass 判定は
   妥当。将来の再実装時には計数 pin を推奨、という記録。

## 再現

```
python3 scripts/xr70_xcheck.py XR1-CONSTS-2PREC
python3 scripts/xr70_xcheck.py XR2-COMPLEMENT-ENUM     # 約 2.2 秒
python3 scripts/xr70_xcheck.py XR4a-CENSUS-COUNT         # 約 7.5 秒
python3 scripts/xr70_xcheck.py XR4b:12                  # n=4..12 各数秒
python3 scripts/xr70_xcheck.py XR5-CONTROL-INDEP
```

各チェックは `xr-<name>.json` に結果を書く（タイムスタンプなし・決定論的・
3回実行で13ファイル全体が byte-identical・sha256 9d2d12af…）。
`output/xr-log.json` は13チェックの統合（meta.generated のみ時刻差）。

## エピステミック状態

K2541（maxCircle(70) < 70）の機械検証は本xcheckで**3実装系**
（出版kit・1910z selfcheck・本xcheck）に達し、計数・閉集合・円循環0が
すべて一致。**11×11 空盤は UNKNOWN（不変）**・verdicts 不消費・
result=1/2 とは無関係（本kitは円計数の全称命題で盤面勝敗ではない）・
check.py/build.py 未実施（repo checkout なし・慣例開示）・
PC 到達不可（scheduled task）・mount なし。
