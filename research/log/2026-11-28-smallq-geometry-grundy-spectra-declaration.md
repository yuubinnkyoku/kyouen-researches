# 2026-11-28 小q幾何盤の完全Grundyスペクトラム 6盤 (publish-then-execute 宣言)

## HEAD pin

本宣言出版時点の main HEAD: `84006a12956419def1306743c650addfd5bc5beb`
(kit: n11 twenty-third remainder re-escalation COMPLETE)。出版後に取得確認する。

## 目的

幾何盤Grundyシリーズ (K1300/K1335/K1338/K1354/K1359/K1361/K1368) に
小q側の未計算6盤を埋める。いずれも n≤25 点なので 2^n 全部分集合 DP で
有限完全 (全称主張なし・全安全局面の完全列挙)。

対象盤と s (安全 = 各直線 ≤ s 点・通常プレイ・mex):

1. **PG(2,3) s=2** (13点・13直線)
2. **AG(2,3) s=2** (9点・12直線)
3. **AG(2,4) s=2** (16点・20直線)
4. **PG(2,4) s=2** (21点・21直線・キャップ/超楕円ゲーム)
5. **PG(2,4) s=3** (21点・21直線)
6. **AG(2,5) s=2** (25点・30直線)

K1383 レジューム (a) 次候補 ⑤「PG(2,4) Grundy」を含む。
repo内の既存Grundy系K項目 (K1300..K1368) にこれらの盤の完全スペクトラムは
存在しないことを items 検索で確認済み (AG(2,5) s=2 は K1336 が G=2 の
機構 (4-キャップ) を既知とするが完全表なし・本測定はその上位互換)。

## 方法 (決定的フル仕様)

- 盤構築 (ラベル付け決定的): AG(2,q) は点 (x,y) を index = x·q+y、
  直線 y=ax+b (a,b∈GF(q)) と x=c。PG(2,q) は1次元部分空間の正準代表
  (1,a,b) [index a·q+b]・(0,1,a) [index q²+a]・(0,0,1) [index q²+q]。
  GF(4) = GF(2)[t]/(t²+t+1) (要素 0,1,2=t,3=t+1)。
  design 検査 (全直線サイズ q+1 (PG) / q (AG)・全点対がちょうど1直線上・
  直線重複なし) は fail-closed。
- Grundy DP: 2^n 全局面。safe(m) は最下位ビット増分判定
  (safe(m∖{p}) ∧ p を通る全直線で |m∩L| ≤ s)。g は降順 (子は数値大の
  superset のみ) に mex。terminal = safe かつ合法子なし (= 極大 safe)。
- 3独立実装: (1) **grundy.js** (Node・全盤フルDP)、(2) **grundy.c**
  (zig cc 0.13.0・pin `d45312e6`・全盤フルDP・盤は JS 出力の盤file読み込み
  + design 再検査)、(3) **grundy.py** (Python独立実装・盤を独立構築して
  JS盤fileと byte 一致比較・n≤21 はフルDP、AG(2,5) は別アルゴリズム
  (安全集合DFS列挙→popcount降順 mex))。
- cross_check.py: 3実装の全盤・全セル一致・較正アンカー・K1298予測を検査。

## 事前登録値 (宣言前 scratch・開示)

scratch 実行 (grundy.js + grundy.py + grundy.c 全通過・cross_check ALL PASS)
で得た値をそのまま事前登録する。fresh 実行はこれと完全一致を要求する。

| 盤 | s | totalSafe | g(∅) | maxG | Gヒストグラム | terminals |
|---|---|---|---|---|---|---|
| PG(2,3) | 2 | 560 | 0 | 1 | G0:313, G1:247 | {4:234} |
| AG(2,3) | 2 | 172 | 0 | 1 | G0:91, G1:81 | {4:54} |
| AG(2,4) | 2 | 1,793 | 0 | 1 | G0:1009, G1:784 | {4:120, 6:48} |
| PG(2,4) | 2 | 5,048 | 0 | 1 | G0:2899, G1:2149 | {6:168} |
| PG(2,4) | 3 | 180,058 | **1** | 1 | G0:89799, G1:90259 | {7:360, 9:11480} |
| AG(2,5) | 2 | 16,426 | 0 | **2** | G0:5401, G1:8025, **G2:3000** | {5:600, 6:1000} |

サイズ別 G 分布 (sizeGTable) の全セルは kit の out/ に含まれ、
scratch と fresh の byte 一致を accept 条件に含める。

## 較正アンカー (本キットのコードに独立な出版値)

- PG(2,3) s=2 極大 safe 4:234 (K1300/K1370/K1371)
- AG(2,3) s=2 極大 safe 4:54 (K1370)
- AG(2,4) s=2 極大 safe 4:120, 6:48 (K1370)
- PG(2,4) s=3 極大 safe 7:360, 9:11480 (K1372)
- PG(2,4) s=2 極大キャップ = 超楕円 6:168 (PG(2,4) の古典的 hyperoval 計数)

## K1298 予測 (宣言時点の予測として登録)

- 極大サイズのパリティ一様盤 (PG(2,3)/AG(2,3)/AG(2,4)/PG(2,4) s=2・s=3) は
  全 Grundy 値 ∈ {0,1}。
- AG(2,5) s=2 (極大 5,6 混在) は maxG ≥ 2 (K1336 の 4-キャップ G=2 と整合)。

## 主な系列的観察 (fresh一致後に記録)

- **PG(2,q) s=3 の空盤 g(∅)=1 (第一プレイヤー勝利) が q=4 でも成立**
  (q=5: K1361 root G=1・q=7: K1368 g(∅)=1 と系列 q=4,5,7 で一貫)。
- **AG(2,q) s=2 の空盤 g(∅)=0 が q=3,4,5 で成立** (q=7: K1338 k=0 行 G0、
  q=9: K1354 k=0 行 G0 と合わせ系列 q=3,4,5,7,9 すべてで第二プレイヤー勝利)。
- AG(2,q) s=2 の最大 Grundy: q=3,4 で 1・q=5 で 2 (K1336整合)・q=7 で 2・
  q=9 で 3 (K1354)。
- PG(2,4) s=3 の G 分布はサイズごとに純粋交互 (0↔1)・g(∅)=1。

## 受理条件 (accept conditions)

1. 宣言出版後の fresh 再実行 (JS/C/Python 全部・同一コマンド列) の全出力が
   事前登録値と完全一致 (js_results.json / py_results.json / c_*.json・
   sizeGTable 全セル含む)。
2. cross_check.py が ALL PASS (exit 0): 3実装全盤全セル一致・較正アンカー
   5件完全一致・K1298予測成立・design 検査 fail-closed。
3. 盤file (JS⇄Python 独立構築) byte 一致 6/6。
4. MANIFEST-sha256 fetch-back byte 一致。
5. いずれかが崩れた場合は昇格せず差異を記録する (K1382 前例の
   anchored 転記ミス手順に準拠: 差異が恒等式・アンカーで説明できない限り
   昇格しない)。

## 番号・構成

- 仮番号 **K1386** (main 上 K1385 まで確認・K1387 は REMO レーン宣言済みの
  ため使用回避)。統合時の再採番規約に従う。
- 実験dir: `research/experiments/smallq-geometry-grundy-spectra-20261128/`
  (scripts/ = grundy.js, grundy.c, grundy.py, cross_check.py・
  boards/ = board_*.txt 5盤 (pg24 は s=2/3 共用)・out/ = fresh 出力一式)。
- 完了log: `research/log/2026-11-28-smallq-geometry-grundy-spectra.md`。

## 制約・非主張

- 有限完全計算のみ。一般 q への外挿はしない (系列観察は観察として記録)。
- 11×11 標準空盤・19 central-reply roots・二石root {60,27}・第三手
  {100,108}・S2・全closure class は全時点 UNKNOWN・verdict 不消費
  (本測定は bookkeeping のみ)。
- repo標準の uv run check.py / build.py は未実施 (K 項目は schema 形式を
  手保守・generated は直接編集しない)。
- zig toolchain pin: `d45312e61ebcc48032b77bc4cf7fd6915c11fa16e4aad116b66c9468211230ea`
  (zig-linux-x86_64-0.13.0.tar.xz・scratch で sha 一致確認済み)。
