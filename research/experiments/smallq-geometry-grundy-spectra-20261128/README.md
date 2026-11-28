# 小q幾何盤の完全Grundyスペクトラム 6盤 (2026-11-28)

宣言: `research/log/2026-11-28-smallq-geometry-grundy-spectra-declaration.md`
(commit `b58aaa99`・HEAD pin `84006a12`・publish-then-execute・宣言前scratch開示)。

## 対象

幾何盤Grundyシリーズの小q側の未計算6盤。いずれも有限完全 (2^n 全局面DP)。

| 盤 | s | 点 | 直線 | totalSafe | g(∅) | maxG | terminals |
|---|---|---|---|---|---|---|---|
| PG(2,3) | 2 | 13 | 13 | 560 | 0 | 1 | {4:234} |
| AG(2,3) | 2 | 9 | 12 | 172 | 0 | 1 | {4:54} |
| AG(2,4) | 2 | 16 | 20 | 1,793 | 0 | 1 | {4:120, 6:48} |
| PG(2,4) | 2 | 21 | 21 | 5,048 | 0 | 1 | {6:168} |
| PG(2,4) | 3 | 21 | 21 | 180,058 | **1** | 1 | {7:360, 9:11480} |
| AG(2,5) | 2 | 25 | 30 | 16,426 | 0 | **2** | {5:600, 6:1000} |

サイズ別 G 分布は `out/js_results.json` の `sizeGTable` (C/Python と全セル一致)。

## 主結果

1. **PG(2,4) s=3 の空盤 g(∅)=1 (第一プレイヤー勝利)**。G分布はサイズごとに
   純粋交互 (偶サイズ G=0・奇サイズ G=1・g(∅)=1) で、maxG=1。
   PG(2,q) s=3 系列は q=5 (K1361 root G=1)・q=7 (K1368 g(∅)=1) と合わせ
   **q=4,5,7 すべてで空盤が第一プレイヤー勝利**。
2. **AG(2,q) s=2 の空盤 g(∅)=0 が q=3,4,5 で成立**。K1338 (q=7)・K1354 (q=9)
   の k=0 行 (G=0) と合わせ **q=3,4,5,7,9 すべてで第二プレイヤー勝利**。
3. **AG(2,q) s=2 の最大 Grundy**: q=3,4 で 1・**q=5 で 2** (4-キャップ6500個中
   3000個が G=2・K1336 の機構と整合)・q=7 で 2・q=9 で 3 (K1354)。
4. **PG(2,4) s=2 (キャップゲーム) の terminal は超楕円 168 個のみ**
   (PG(2,4) の古典的 hyperoval 計数と一致)。5-キャップ1008個はすべて G=1
   (奇数サイズ・非極大)。
5. K1298 (パリティ定理) は6盤すべてで成立: 極大サイズ偶一様 (PG(2,3)/AG(2,3)/
   AG(2,4)/PG(2,4) s=2)・奇一様 (PG(2,4) s=3: 7,9) の4盤は G∈{0,1}、
   混在盤 AG(2,5) s=2 (5,6) は maxG=2。
6. 較正アンカー5件 (K1300/K1370: 234・54・120/48、K1372: 360/11480、
   古典 hyperoval 168) 完全一致。

## 再現手順

```sh
# 1. JS 一次実装 (盤構築 + 全盤フルDP + 盤file出力)
node scripts/grundy.js > out/js_results.json
OUTDIR=boards node scripts/grundy.js --emit-boards
# 2. C 独立実装 (zig cc 0.13.0・tarball sha256
#    d45312e61ebcc48032b77bc4cf7fd6915c11fa16e4aad116b66c9468211230ea)
zig cc -O2 -o grundy_c scripts/grundy.c
for spec in "pg23 2" "ag23 2" "ag24 2" "pg24 2" "pg24 3" "ag25 2"; do
  set -- $spec; ./grundy_c boards/board_$1.txt $2 > out/c_$1_s$2.json
done
# 3. Python 独立実装 (盤独立構築 + n<=21 フルDP + AG(2,5) DFS列挙DP)
python3 scripts/grundy.py > out/py_results.json
# 4. 3実装 + アンカー + K1298 の cross-check (exit 0 で ALL PASS)
python3 scripts/cross_check.py
```

fresh 実行 (`out/fresh_run.log`) は宣言の事前登録値と完全一致
(js/py 結果は宣言前 scratch と byte-identical: sha256
`190da877...` / `a3c33391...`)。

## 盤ラベル付け仕様 (決定的)

- AG(2,q): 点 (x,y) の index = x·q+y。直線 y=ax+b と x=c。
- PG(2,q): 正準代表 (1,a,b) [index a·q+b]・(0,1,a) [index q²+a]・(0,0,1)。
  直線は双対の同じ列挙 (u,v,w)・内積 = 0。
- GF(4) = GF(2)[t]/(t²+t+1)。design 検査 (直線サイズ・点対1直線・重複なし)
  は3実装すべてで fail-closed。Python の盤は JS 盤fileと byte 一致 (6/6)。

## 制約・非主張

- 有限完全計算のみ。一般 q への外挿なし (系列観察は観察として記録)。
- 11×11 標準空盤・19 central-reply roots・二石root {60,27}・第三手 {100,108}・
  S2・全closure class は全時点 UNKNOWN・verdict 不消費 (bookkeeping のみ)。
