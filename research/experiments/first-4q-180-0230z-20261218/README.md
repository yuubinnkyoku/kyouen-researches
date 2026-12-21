# first-4q-180-0230z-20261218 — first(180) 両側全称確定キャンペーン（長期レーン 0230z）

長期レーン 0230z セッション。**状態: 進行中（クレーム+キット part1 → チャンクgrindを
複数セッションで継続 → 完了時に part2 全成果出版）**。

## クレーム

- **first(180) の確定に着手**（4|Q 帯オープン残り {180,188,192,196,200} のうち最小）。
  11×11 空盤は UNKNOWN 不変・verdicts 不消費・PC 到達不可（scheduled task）。

## 手法（K2604/K2605/K2607 と同一・1回確定補題）

K2603（2355z 平方M類センサス）の認証済み witness に 1回確定補題（K2554・D4 対称化）
を直接適用する。witness span s での構成列挙 1 回は span ≤ s の全 config
（M 上界なし・半径上界 M ≤ q0²s²/2 = 1.0629e13 で有限）を網羅し、
minSpan5 が全域最小として得られる。first = minSpan5 + 1。

## witness（K2603 census・q0=180）

- m=87061・**M=7,579,617,721=87061²・m=13·37·181（すべて 1 mod 4）**・
  sqMin=811・**span 810**・winner 4 類（w0=(59,0)/(0,59)/(121,0)/(0,121)・軸 c/d・同一 D4 軌道）
- census 点列（w0=(59,0) 類）: [[-326,-357],[394,281],[484,0],[394,-281],[-326,357]]
- 原点形 g=(-87061,0)（census anchor (484,0) で平行移動）:
  点列 [[-810,-357],[-810,357],[-90,-281],[-90,281],[0,0]]・span 810

**独立機械検証**（`scripts/verify_witness_180.js`・`outputs/witness-verify.txt`）:
4 類すべて 8 チェック × 4 = **32/32 PASS**（M=m²・denomExact・全平面ボックス走査
R=900 で nPoints=5・原点在円・span=810・sqMin-1=span・点列==census 平行移動類・
m 素因数すべて 1 mod 4）。168/176 kit の verify_witness_168_176.js を踏襲
（ボックス半径は witness extent |x|=810 > 400 のため R=900 に拡大）。

## sizing（実測）

| 量 | 値 |
|---|---|
| 主列挙 span s | 810（K2603 witness・30 分割幅 27・810=30×27 の厳密タイリング） |
| 総 pairs 見積 | ≈ 8.65e11（Σ(ux+1)·nv・nv=(2·810+1)²−1=2,627,640） |
| 実測レート | 低 ux プローブ 3.62e7 pairs/s（ux[1,30]: 1.30e9 pairs/35.9s）・高 ux プローブ 6.70e7 pairs/s（ux[810,810]: 2.13e9 pairs/31.8s） |
| 完走見積 | 約 3.6〜6.6 時間/1 プロセス（cgroup CPU 1.0 コア・単一 worker） |
| ブロック設計 | **blocks=27（1 ux 行/内部ブロック）+ --max-old-space-size=700** |

**メモリの実験的事実（重要）**: blocks=6（4.5 行/ブロック）で chunk r29
（ux[784,810]）が **V8 デフォルトヒープ（~512MB）で OOM**（gList が
1ブロックあたり ~17M unique g に肥大・`MapGrow` で FATAL。RSS 502MB 到達で死亡。
raw log は再起動で上書きされたため `outputs/probe-report.md` に要旨を再構成記録）。
1 行/ブロックなら ux=810 でも unique g は **3.76M/行**（survivors 5.82M/行・
`outputs/probe-row810.json`）で RSS ~300MB 級に収まる。s=810 級の列挙は
**blocks=行数（1行/ブロック）が必須**。1845z「s≥225 は 4 分割」lesson の
s=810 版。

## チャンク設計と resume 規約

- チャンク i（i=0..29）: ux [27i+1, 27(i+1)]・`--blocks 27`・出力 `chunks/q180m-r{i}.json`
- ドライバ `scripts/driver_q180.sh` は降順（r29→r0・ヘビー順）で既存 JSON を SKIP
  して再開（セッション横断 resume）。進捗は完成チャンクを inc push で逐次出版。
- 最終 merge: `node scripts/merge_chunks.js --q0 180 --s 810 --json outputs/merged-q180-s810.json chunks/q180m-r0.json .. r29.json`
  （coverageOK=true が 30 チャンクの厳密タイリングで出るまで verdict 不可。
  minSpan5 → first(180)=minSpan5+1・括弧 s=minSpan5−1 で NO_CONFIG を確認後に確定）。
- probe 2 本（probe-lo/probe-row810）は sizing 証拠であり merge set には含めない
  （タイリング外の ux 範囲）。

## 検証計画（part2 时点・K2604/K2605/K2607 電池に準拠）

1. アンカー: 出版済みチャンク（例: q172-s218 4 分割）の再実行 sha256 一致
2. 独立 Python 検証（verify_configs.py 流・全 config 再構成）
3. 決定性（チャンク再実行 byte-identical）
4. 変異電池 m2（span off-by-one）・m3（denomExact 緩和）
5. 括弧（minSpan5−1 で NO_CONFIG・境界 sharp）
6. witness 検証（part1 出版済み・32/32 PASS）

## ファイル

- `scripts/`: config_enum_chunk.js・merge_chunks.js（0015z kit 出版 MANIFEST と
  sha256 完全一致: f230c4a9…/8ec56628…・再取得検証済み）・verify_witness_180.js・
  driver_q180.sh
- `outputs/`: witness-verify.txt・probe-lo.json・probe-row810.json・probe-report.md
  （`MANIFEST-sha256.txt` 参照）

## エピステミック状態

first(180) は **open（未確定）**。現時点の保証は K2603 認証上界 first(180) ≤ 811
（平方M witness・本キットで独立検証済み）のみ。主列挙の部分完了チャンクは
上界改良手段ではない（全域最小は merge 完了後にのみ確定）。途中の minSpan5
観測から first を断定しない。11×11 空盤 UNKNOWN 不変・verdicts 不消費・
check.py/build.py 未実施（repo checkout なし・慣例開示）・PC 到達不可。

## 0230z ピボット（02:42Z・s=810 グラインド停止 → s=539 決定ラン）

**認証上界の大幅改良: first(180) ≤ 541（非平方M witness・独立機械検証済み）**

sizing probe（probe-lo.json・ux[1,30]）の circles から minSpan5=540 の円を発見し、
第三者ロジック（verify_circle_preview.js・円方程式全ボックス走査+C(n,5) 総当たり・
列挙コード非共有）で独立検証した:

- g=(1530, −53839)・M=2,900,978,821（**非平方**）・denomExact ✓・箱内 6 点
- minSpan5=540・subset [[−266,−180],[−169,−540],[0,0],[17,0],[186,−540]]
  （bounding box 452×540・span=540）

よって **first(180) ≤ 541** が認証された（K2603 平方M上界 811 から 270 以上の
改良・4|Q 帯で観測最大級の gap・非平方M が勝つ）。

**キャンペーン再構成**: witness が 540 である以上、s=810 主列挙（完走見積
8〜12 時間）は first(180) 決定に不要と判断し、02:42Z にグラインドを停止
（chunk 29 は未完・バンク済みチャンクなし・損失は chunk 29 の部分計算のみ）。
1回確定補題（K2554）により **s=539 の列挙 1 回で span ≤ 539 の全 config が
網羅**されるため:

- s=539 で **NO_CONFIG** → 全域 minSpan5 = 540（witness 達成側+下側とも
  確定）→ **first(180) = 541**（境界 sharp・これが本命）
- s=539 で **CONFIG_FOUND（min=m < 539）** → m が真の全域最小（1回確定補題で
  span ≤ 539 全網羅）→ witness を m に差し替え・次ランク s=m−1 はさらに
  安価（コストはおおよそ s⁴ でスケール）

s=539 ランの規模: nv=1,164,240・総 pairs ≈ 1.70e11（s=810 の約 20%）・
20 チャンク（r0..r18 が 27 行ずつ・r19 が 514..539 の 26 行）・
blocks=27（1 行/内部ブロック・OOM lesson 踏襲）・実行中（driver_q180b539.sh）。

**エピステミック状態の更新**: first(180) は open のまま。保証は
first(180) ≤ 541（非平方M witness・独立検証済み）。s=539 ランの結果が出るまで
first の値を断定しない。11×11 空盤 UNKNOWN 不変。
