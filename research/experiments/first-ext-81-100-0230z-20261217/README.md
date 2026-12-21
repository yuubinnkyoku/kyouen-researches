# first-ext-81-100 — first(q0) 完全表の q0=81..100 拡張と 11×11 盤分母集合の全称認証（高速レーン 0230z・2026-12-17）

## 概要

K2554（同一性定理・構成列挙・q0=1..80 完全表）の次課題1（q0=81.. の拡張）と
次課題3（growth フィット）を実行し、その過程で 2 つの副産物を得た:

1. **first(q0) 完全表の q0=81..100 拡張（20 本すべて両側全称確定）**。
   すべて 0130z kit の検証器（config_enum_big.js・blob SHA 一致確認済み）による
   1回確定補題適用で、M 上界なしの全称確定。**first(99)=305 は q0≤100 での
   新全局最大**（従来は first(75)=226）。
2. **11×11 盤の分母集合 = {1,2,4,6} の全称認証**（config_enum_all.js s=10
   完全列挙 + 3点組直接センサスの独立一致）。11×11 長期レーンへの直接の
   構造入力（勝利円の中心分母が 4 通りしかない）。K2554 の s=40 一括結果から
   導かれていた事実の、独立した直接認証・定理化・盤上円数の初取得。
3. **倍加二分法（50/50）**: q0 が奇数なら first(2q0) < first(q0)、
   偶数なら first(2q0) > first(q0) が q0≤50 の全 50 ペアで成立
   （奇数側の平均比 0.723 ≈ 1/√2）。minq の REDUCE 補題の first 版は
   **反例付きで否定**（3|6 なのに first(3)=12 > first(6)=9 ほか 24 组）。

## 主結果

### 1. first(q0) 表 q0=81..100（すべて universal・witness M つき）

| q0 | first | witness M | 認証 | q0 | first | witness M | 認証 |
|----|-------|-----------|------|----|-------|-----------|------|
| 81 | 204 | 102253385 | hunt | 91 | 192 | 86567605 | hunt |
| 82 | 66 | 8238050 | one-run | 92 | 110 | 25456925 | one-run |
| 83 | 166 | 62538325 | hunt | 93 | 230 | 124532525 | hunt |
| 84 | 169 | 58003465 | hunt | 94 | 64 | 11568050 | one-run |
| 85 | 171 | 65269129 | hunt | 95 | 191 | 99624529 | hunt |
| 86 | 62 | 8192210 | one-run | 96 | 161 | 78043205 | hunt |
| 87 | 212 | 86452805 | hunt | 97 | 162 | 77068225 | hunt |
| 88 | 127 | 32846125 | one-run | 98 | 61 | 12510002 | one-run |
| 89 | 172 | 65605465 | hunt | 99 | **305** | 245074505 | hunt |
| 90 | 122 | 31195034 | one-run | 100 | 169 | 84184477 | hunt |

- 認証はすべて 1回確定補題（CONFIG_FOUND なら first = minSpan5OverCircles+1
  が単一実行で両側確定）。hunt = プローブ NO_CONFIG（下界 s+2）を経由。
- **first(99)=305**: s=150/200/250/300 と 4 段階エスカレーション
  （s=250 で上界 314、s=300 で上界 305 に圧縮）後、s=304 閉鎖実行で確定。
  witness: 中心 g=(−3563, 15244)/99・M=245,074,505・5 点
  (0,0),(−89,5),(115,107),(−186,204),(14,304)。
- 奇数 q0（81..99 の 10 本）はすべて first ≥ 162。v₂=1 の偶数
  （82,86,94,98）は 61..66 の最小クラス（90 だけ 122）。

### 2. 11×11 盤の分母集合（全称）

> **定理**: 任意の 11×11 整数盤上で ≥5 格子点を含む円の中心の簡約分母は
> {1, 2, 4, 6} のいずれかである。4 つすべてが実現する。

- 証明: config_enum_all.js の s=10 完全列挙（スパン ≤ 10 の全 5 点共円
  構成・分母は列挙自身から排出・上界仮定なし）で denomSet={1,2,4,6}。
  構成が span ≤ 10 ⟺ 11×11 盤に載る、による。有限完全列挙による全称証明。
- **独立検証**: 3点組直接センサス（board11_census.py・C(121,3)=287,980 組の
  外心を Fraction で厳密計算・C(m,3) からの m 復元）が標準盤 {0..10}² で
  m≥5 円 2,074 個・分母集合 {1,2,4,6} を再現。出版センサス
  （2010z kit census-log.json）の n=11 値（総円 167,539・m≥5 2,074・
  非半整数 240）とも完全一致。
- **分母別円数（標準 11×11 盤・初取得）**: q0=1: 514（m 5..12）・
  q0=2: 1,320（m 5..12）・q0=4: 108（m 5..6）・q0=6: 132（m 5..6）。
  m 分布: 5:612, 6:916, 7:76, 8:413, 9:4, 10:28, 11:4, 12:21。
  全 2,074 円の中心座標リストを outputs/board11-m5-circles.json に同梱
  （11×11 長期レーンの勝利円宇宙として直接使える）。
- 位置づけ: この事実は K2554 の s=40 一括（n≤41 の分母集合 24 値が完全・
  うち minSpan5 ≤ 10 が 1,2,4,6 のみ）から導けるが、11×11 レーンへの
  入力として明示的に定理化されたのは本 kit が初めて。s=10 直接実行は
  独立の第二認証になる。n≤12 は {1,2,3,4,6}、n≤13 は +{14}、
  n≤15 は +{10} も同時に確定（denom-set-s11..14.json）。

### 3. 構造観察（認証済み有限事実 + 予想）

- **倍加二分法（50/50・有限事実）**: q0≤50 の全 50 ペアで、q0 奇数なら
  first(2q0) < first(q0)（25/25）、q0 偶数なら first(2q0) > first(q0)
  （25/25）。奇数側の比 first(2q0)/first(q0) は平均 0.723
  （0.592..0.826、1/√2=0.707 に近い）。**倍加チェーンの最小値は常に
  v₂=1 に位置**（odd m 25 本すべて）。一般則は予想（証明なし）。
- **first 版 REDUCE は偽（反例付き全称否定）**: minq の REDUCE 補題
  （q0'|q0 ⟹ minq(q0')≤minq(q0)）と違い、first では
  q0'|q0 かつ first(q0') > first(q0) が 24 组存在（3|6: 12>9、5|10: 22>15、
  21|42: 82>63、41|82: 86>66 ほか）。first=ncut*（K2554）なので
  ncut* にも REDUCE 型単調性がないことを意味する。
- **growth フィット（heuristic）**: log first ≈ 1.373 + 0.795·log q0
  （q0=3..100、R²=0.687）。倍加二分法がデータを 2 レジームに分けるため
  単一べき則への当てはまりは緩い。定理ではない。

## 検証

1. **スクリプト同一性**: config_enum.js・config_enum_big.js・
   config_enum_all.js・class_check.py は 0130z kit 出版 blob と
   git blob SHA 一致（b2b151ba・39d76cf6・bf8790e6・d624541d）。
   変異電池 6/6 KILL（0130z）はそのまま継承。
2. **交叉（原版 vs big 版）**: q0=97 s=161（決定実 run）で
   pairs/survivors/denomExact/circles5/configs/minSpan5/verdict 完全一致。
   q0=15 s=87 でも一致（xcheck-q15-s87-big.json）。
3. **独立類解析 20/20**: class_check.py（表現→剰余類→ncut5・幾何と
   独立のアルゴリズム）が全 witness M から各 first を再現
   （class-check-witnesses-81-100.txt・TOTAL MATCH 20/20）。
4. **独立幾何検証 20/20**: witness_verify.py（純 Python・円の格子点を
   外接方形から直接全列挙・minSpan5 を C(n,5) 全列挙で再計算）が
   全 witness で minSpan5 = first−1 を確認。M=|g|²・分母正好・
   witness M はすべて 3mod4 素因数を含まないことも確認。
5. **整合性電池 199 チェック allPass**（check_ext.py）:
   (a) 全 CONFIG run で minSpan5+1 = 表の first・(b) 全 NO_CONFIG run で
   s ≤ first−2・(c) minSpan5 ≥ first−1・(d) witness の M=|g|²・分母正好・
   (e) プローブ上界 first ≤ minSpan5+1。uvOnCircleFails は全 run で 0。
6. **変異スポットチェック 3/3 KILL（新入力 q0=98）**:
   可除性フィルタ反転（nx 側/ny 側）→ verdict 反転 + uvFails 588,034 /
   907,210（自己チェックが即捕捉）。denomExact 除去 → s=120 で
   120 秒以内に非完了（資源爆発・baseline は 11 秒）。
7. **決定性**: q0=98 s=150・q0=87 s=211 を 3 回ずつ再実行し
   JSON が byte-identical（determinism-sha256.txt）。
8. **11×11 二重認証**: config_enum_all s=10（全称）と 3点組センサス
   （標準盤）が分母集合で一致、センサス計数が出版値
   （2010z census-log.json）と完全一致。

## エピステミック状態

- q0=81..100 の全 first 値: 有限完全列挙（構成列挙・1回確定補題）による
  両側全称確定。M 上界・ヒューリスティック不使用。
- 11×11 分母集合定理: 有限完全列挙による全称証明（2 独立実装）。
  11×11 空盤の勝敗は UNKNOWN 不変・verdicts 不消費（本 kit は構造入力
  のみを提供）。
- 倍加二分法・チェーン最小値位置: 認証済み値に対する有限事実。
  全称形は予想。growth フィットは heuristic。
- first 版 REDUCE 否定: 反例はすべて全称確定値に基づく厳密な有限反例
  （全称命題の否定として十分）。
- check.py/build.py は未実施（repo checkout なし環境の慣例開示）。

## ファイル

- scripts/: config_enum.js・config_enum_big.js・config_enum_all.js
  （0130z 出版と同一 blob）・class_check.py（同左）・check_ext.py
  （整合性電池）・witness_verify.py（独立幾何検証）・board11_census.py
  （11×11 独立センサス+円リストダンプ）・build_table_ext.py（表ビルド）・
  structure_analysis.py（構造観察）・run_ext.sh（再現ドライバ）
- outputs/: probe-q*-s150.json（20）・probe-q*-s200.json（7）・
  probe-q99-s250/s300.json・closure-q*.json（10）・
  first-table-q0-81-100.json・ext81-100-summary.json・
  class-check-81-100.json・class-check-witnesses-81-100.txt・
  witness-verify-output.txt・check-ext-output.json・
  determinism-sha256.txt・mutA/B・mutC-note.txt・
  xcheck-q15-s87-big.json・xcheck-orig-q97-s161.json・
  xcheck-q98-s120-baseline.json・det-q98/q87-run{1,2,3}.json・
  denom-set-s{10..14}.json・board11-m5-circles.json（2,074 円）・
  structure-observations.json・first-table-q0-1-80.json（K2554 出版の
  q0=1..80 表・blob 382ff4c7 一致・structure_analysis.py の依存）・
  denom-set-s{15..40}.json（アドエンダム・n=16..41 盤別分母集合）・
  denom-sweep-consistency.json（アドエンダム・初出盤=first 整合 20/20）・
  doubling-mechanism-probe.txt（アドエンダム・M→2M 機構プローブ 6/6）

## 再現手順（Node 22+・Python 3.12+）

```bash
bash scripts/run_ext.sh          # 全キャンペーン ~25 分
python3 scripts/check_ext.py    # 199 checks allPass
python3 scripts/class_check.py 245074505 99   # min ncut5=305
```

（MANIFEST-sha256 が原本のハッシュを保証する。）
