# 2026-12-18 n11 public verdict ledger 5th refresh (1015z long-lane)

## Epistemic state

11x11 空盤は **UNKNOWN**。本セッションは新測定ゼロ（joinsのみ）。
verdicts は不消費、全行 adoption-pending scratch、WIN/LOSS
adjudication は chain-owner のみ。check.py / build.py 未実施
（repo checkout なし・慣例開示）。PC 到達不可（scheduled task）。

## セッション概要

- 引き継ぎ: 0935z セッションが INDET-26 決着組立
  （`n11-indef26-assembly-0935z-20261218`）を出版し、
  `output/results-gate-indef26.csv`（sha256 `6be5f37e...`）を
  69 番目のソースとして次回 refresh が消費するのを待っている
  状態だった（projection は参考投影・authoritative は 1300z 台帳）。
- **入力取得**: GitHub contents API で 132 ファイル
  （69 CSV + 61 MANIFEST-sha256 + 160th baseline 2）を全取得。
  0 失敗。旧 68 CSV は 1300z kit の x0 pin と 68/68 事前一致、
  indef26 CSV は kit MANIFEST pin と一致。leading "\n" wrapper
  は剥離（0520z lesson）。open_url は不使用（0935z lesson:
  行折り返し破損）。
- **スクリプト**: 1300z 版 `public_ledger_refresh.py` から
  docstring・coverage-summary の kit/snapshot 計 4 箇所のみ差し替え
  （ロジック変更 0 行）。差分は下記開示。

```
-(1300z long-lane session, 2026-12-18; 1200z edition with the staging
-path and the two coverage-summary metadata lines updated for this kit).
+(1015z long-lane session, 2026-12-18; 1300z edition with the docstring and
+the two coverage-summary metadata lines updated for this kit; consumes the
+0935z indef26 closure CSV as the 69th source).
-    "kit": "n11-public-verdict-ledger-refresh-1300z-20261218",
+    "kit": "n11-public-verdict-ledger-refresh-1015z-20261218",
-    "snapshot_utc": "2026-12-18T09:1xZ (fetch time)",
+    "snapshot_utc": "2026-12-18T10:2xZ (fetch time)",
```

- **再現チェック（出版前）**: indef26 CSV を除外した 68 ソースで
  実行し、1300z 出版物を 5 出力とも byte-identical に再現
  （ledger `d763020d...` / class-health `8f0d57d6...` /
  per-root `3293c539...` / dup-key `0bc8b654...` /
  delta `a1e45600...`）。staging の byte 正確性とスクリプト適合を
  出版前に機械確認。
- **本番（69 ソース）**: rows 3,224 不変・keys 3,015・
  **WIN 685→698 / LOSS 2,513→2,526 / INDET 26→0**・
  **two_impl 2,415→2,447**・dup groups 203 全 decisive 一致・
  **conflicts 全種別 0・X0 69/69 MATCH・x0_bad=0**。
  3 回連続実行 byte-identical（diff -r）。
- **完全性監査**: GitHub code search（`results-gate in:path
  extension:csv`・100/page・incomplete=false）で 70 hit =
  消費 69 + 185th midflight-audit2 dryrun 1（1200z/1300z 監査と
  同じ除外）。0935z 以降の新規 results-gate CSV なし。
  出版直前の HEAD 再確認で並走セッションの新規出版なし。

## 投影との差分（開示）

本キットの ledger sha256 は `47ae3ad9...`（546,982 B）で、
0935z 投影 pin `57cdace9...`（546,918 B）と一致しない。
機械検証による原因: 0935z 投影は組立時の作業キット名
`n11-indef26-assembly-kit-20261218` で staging していたため
32 変化行の sources タグが `indef26-assembly-kit-20261218:...`
になっている。本 refresh は出版パス
`n11-indef26-assembly-0935z-20261218` の CSV を消費するため
タグは `indef26-assembly-0935z-20261218:...`（2 バイト長い）。
32 行 × 2 B = 64 B がサイズ差と厳密に一致。32 行 × 16 列の
全フィールド比較で差異は sources 列のこの 1 置換のみ
（verdict・cap・nodes・third 列・two_impl・measured_classes
はすべて同一）。`class-health-refresh.csv` は投影 pin
`b006b196...` と byte-identical。authoritative 台帳には
出版キット名のタグが正しい。

## 結果詳細

- 1300z 台帳との差分は 0935z 投影どおりちょうど 32 行
  （INDET 26 決着 + ボーナス third 6 行）:
  r735 r750 r818 r847 r985 r1009 r1019 r1079 r1112 r1119 r1254
  r1572 r1690 r1764 r1816 r2023 r2280 r2281 r2288 r2289 r2292
  r2301 r2302 r2319 r2321 r2324 r2325 r2331 r3294 r3310 r3326 r3333
- class-health: win_hit 71 / all_loss_full 7 / all_loss_partial 54 /
  unmeasured 657（件数不変）。4137（56/56 決着・19W/37L）・
  5535・5690・6040・11641・12857・14102・15453・16901・22637・
  25835・31600 の 12 class が indef=0 に到達し、
  **台帳全体から INDET 行が消滅**。
- per-root・dup-key・delta-vs-160th は 1300z 出版物と不変。

## 第 2 弾: 1015z 台帳の独立実装クロス検証（16/16 PASS）

- 1300z 第 2 弾出版の独立検証器
  （`n11-ledger-1300z-independent-xcheck-20261218`・
  `public_ledger_refresh.py` とコード非共有・csv.DictReader・
  線形 range contain・明示的 per-field fold）を 1015z ターゲットに
  適用。**ロジック変更 0 行**・ターゲット定数差し替えのみ
  （docstring セッション・出力パス 3・pin 3・coverage-summary
  path・ソース/MANIFEST 数記載）。
- **16/16 PASS・0 FAIL**: X0 pin 3/3（ledger `47ae3ad9...` /
  class-health `b006b196...` / per-root `3293c539...`）・
  X1 69 ソース sha256 vs kit MANIFEST bad=[] ・
  X2 行集合一致 3,224 ・ X3 15 フィールド × 3,224 行 0 ミスマッチ
  （indef26 決着 32 行の sources タグ含む）・
  X4a WIN698/LOSS2526/INDET0・X4b 3,015・X4c 203・X4d 203・
  X4e 0・X4f two_impl 2,447・X4g hi0 650・X4h INDET 行 0・
  X5 class-health 789 クラス × 10 フィールド 0 ミスマッチ・
  X6 per-root 19 根 × 8 フィールド 0 ミスマッチ。
  3 回実行 byte-identical。
- **own-bug 1 件（開示済み・出版前修正）**: 検証器適応時に
  PINS 辞書の class-health pin（`8f0d57d6...`）の差し替えを
  漏らし、初回実行が X0 FAIL を正しく報告（got `b006b196...`
  = 1015z の真値）。pin 差し替え後に再実行し 15/16 → 16/16。
  失敗した初回実行は実験事実として記録。
- kit `research/experiments/n11-ledger-1015z-independent-xcheck-20261218/`。

## 第 3 弾: r2280/r2281 第三者 xcheck（8/8 PASS）

- 0935z キット開示の「r2280/r2281 は第三者 xcheck transcript なし」
  の隙間を埋める。INDET-26 組立 32 行のうち残る 2 行を別セッション
  （本セッション）から独立再検証。
- 証拠rawを公開mainから新規取得し、2証拠キット
  （`n11-4137-r2280-winform-60m-third-battery-0840z-20261213`・
  `n11-4137-r2281-winform-60m-escalation-0900z-20261213`）自体の
  MANIFEST で sha256 検証（12 raws・bad=0）。
  新規実装の検証器（`audit_indef26.py` と非共有）で再導出。
- **8/8 PASS・0 FAIL・3 回実行 byte-identical**:
  P1 r2280 third A/B pair-identical WIN@60M nodes 30,786,090・
  P2 r2280 台帳行（gate join 30M WIN 25,791,918 + third + two_impl=1）・
  P3 r2281 gate 4-pass node-exact WIN@60M nodes 30,929,258・
  P4 r2281 third pair-identical WIN@60M nodes 36,424,190・
  P5 esc.done 照合・P6 esc.log 4 pass 照合・
  P7 r2281 台帳行 == raw 再導出値。
- これにより **INDET-26 決着 32 行すべてに第三者 transcript が揃った**
  （30 行は既存 SHV/reparse/xcheck、2 行は本キット）。
- kit `research/experiments/n11-r2280-r2281-thirdparty-xcheck-1040z-20261218/`。

## 次回に回す事項

- 台帳上の INDET 行は 0 になった。残る未計測 657 class の
  行は mount 側 probe-worklist（sha `202992f5...`）の key のみ
  で、rows-facts 出版待ち。次の台帳進展は mount 復帰時の
  key付き公開証拠か新規 lane 測定待ち。
- 1015z 台帳は独立実装クロス検証済みの統合 baseline
  （次回 refresh は 1015z 以降に出版された results-gate CSV
  のみ追加でよい）。
- coordinator 入力は class-health 不変（win_hit 71 /
  all_loss_full 7 / all_loss_partial 54 / unmeasured 657）。
