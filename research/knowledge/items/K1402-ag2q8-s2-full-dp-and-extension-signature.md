---
id: K1402
title: "AG(2,8) s=2 の全数 Grundy DP 検証と拡大署名層構造 — 混在拡大は層 5 まで、Grundy は E(S) に依らず |S| mod 2"
kind: computation
status: computed
topics: [grundy, geometry]
aliases:
- AG(2,8) cap game full Grundy DP verification
- extension-signature layer structure of AG(2,8) s=2
relations:
- type: verifies
  target: K1300
  note: AG(2,8) s=2 行（census＋K1298 定理による解 G(S)=|S| mod 2、分布 0:5,162,081 / 1:3,974,720）を AG(2,7) と同じエンジン系統の全数 DP で直接再計算し全行一致
- type: related
  target: K1298
  note: SIZE 行の G=0 列が偶数層で層全数・奇数層で 0（全 11 層）— G=(p−|S|) mod 2（p=0）の全数確認
- type: related
  target: K1338
  note: 同じ分解方法論（極大拡大による層構造分類）の AG(2,8) 版。拡大署名 E(S) 表の 16 クラスが極大 m-cap 部分集合数の組合せ論的値と完全一致
- type: related
  target: K1324
  note: 極大 cap の構成要素（極大 6/8/10-cap の個数）は pg2q8-cap-game-20261125 の軌道研究と整合
artifacts:
- path: research/experiments/ag2q-methodology-20261129/output/grundy_ag2q8_s2.txt
  role: data
  note: AG(2,8) s=2 の完全 Grundy DP 出力（SAFE 9,136,801、19.5 秒）
- path: research/experiments/ag2q-methodology-20261129/output/extsig_ag2q8_s2.txt
  role: data
  note: 拡大署名 E(S) による (k, E) 分類表（16 クラス）
- path: research/experiments/ag2q-methodology-20261129/output/extsig_ag2q7_s2.txt
  role: certificate
  note: 同ツールを AG(2,7) s=2 に適用した妥当性検証 — K1338 の手動分類（271,656 / 16,464 / 172,872 / 混在 0、G=2 = {6,7} の 49,392）を正確に再現
- path: research/experiments/ag2q-methodology-20261129/output/board_ag2q8_independent.txt
  role: data
  note: 直接アフィン構成による AG(2,8) board（既存盤と曲線集合完全一致）
- path: research/experiments/ag2q-methodology-20261129/output/checks_summary.json
  role: certificate
  note: 15 検査の自動照合（all_pass=true）
scope: AG(2,8)（64 点・72 直線、各 8 点。curves はアフィン直線）の s=2 キャップ・ゲームの全 9,136,801 局面。
evidence: "vendor エンジン（pg2q7-cap-game-20261125/scripts/grundy_s.c を無改変コピー、n≤64・s 可変）を独立構成 board に適用し完全 Grundy DP を実行（19.5 秒、単一スレッド、ピーク約 350MB）。GRUNDY {0:5,162,081, 1:3,974,720} は K1300 xi の公表値と完全一致、ROOT 0（misère 先手勝ち）、極大 6:959,616 / 8:20,160 / 10:12,544。SIZE k 行の G=0 数は偶数層で層全数・奇数層で 0 — G(S)=|S| mod 2 が全 11 層で全数確認された。独立検査は 4 系統：(i) 直接アフィン構成（GF(8)=GF(2)[x]/(x³+x+1)、index=8x+y）の board が origin/main 既存盤と曲線集合完全一致（公理全数検査 λ=1・次数 9・平行類 9 を含む）、(ii) 別系統実装 census_s.c（mask 不使用）の SIZE 0..10 が既存 census と完全一致（3.7 秒）、(iii) vendor エンジンの AG(2,7) 再現が origin/main 出力と全行一致、(iv) 拡大署名分析のクラス数が組合せ論的閉形式と全一致、(v) 同ツールを AG(2,7) に適用すると K1338 の手動分類（極大 271,656 / only7 16,464 / only8 172,872 / 混在 0、G=2 = {6,7} 署名 49,392）を正確に再現。"
---

# AG(2,8) s=2 の全数 Grundy DP と拡大署名層構造

## サイズ別・拡大署名（E(S)）分解

E(S) = { m : S を含む極大 cap のサイズが m }（K1338 の「極大拡大パリティ分類」の AG(2,8) 版）。

| k | 局面数 | E={6,8,10} | E={6,10} | E={6}（極大） | E={8} | E={10} | Grundy |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | | | | | 0 |
| 1 | 64 | 64 | | | | | 1 |
| 2 | 2,016 | 2,016 | | | | | 0 |
| 3 | 37,632 | 37,632 | | | | | 1 |
| 4 | 404,544 | 404,544 | | | | | 0 |
| 5 | 2,145,024 | 1,128,960 | 1,016,064 | | | | 1 |
| 6 | 4,158,336 | | | 959,616 | 564,480 | 2,634,240 | 0 |
| 7 | 1,666,560 | | | 161,280 | | 1,505,280 | 1 |
| 8 | 584,640 | | | | 20,160（極大） | 564,480 | 0 |
| 9 | 125,440 | | | | | 125,440 | 1 |
| 10 | 12,544 | | | | | 12,544（極大） | 0 |

- 合計 9,136,801。GRUNDY {0: 5,162,081, 1: 3,974,720}（K1300 xi と全数一致）。
- **混在拡大は層 5 まで**。層 6 以上の cap は極大拡大サイズが単一
  （AG(2,7) の「6-cap は 7/8 混在拡大なし」（K1338）と同型の現象）。
- 各クラス数は極大 m-cap の部分集合数の組合せ論的値と完全一致:
  層 6 の {8} = 20,160·C(8,6) = 564,480、{10} = 12,544·C(10,6) = 2,634,240、
  層 7 の {6} = 20,160·C(8,7) = 161,280、{10} = 12,544·C(10,7) = 1,505,280、
  層 8 の {10} = 12,544·C(10,8) = 564,480、層 9 の {10} = 125,440。
  層 5 の {6,8,10} = 20,160·C(8,5) = 1,128,960（極大 8-cap の 5-部分集合、重複なし）。
- **Grundy は E(S) に依らない**: 極大がすべて偶数サイズ（6/8/10）なので
  K1298 により G(S)=|S| mod 2。全数 DP がこれを直接確認した。
  AG(2,7) は極大 7-cap（奇数）のパリティ混在で G=2 を生んだが、
  AG(2,8) s=2 の層構造はこれより単純（G∈{0,1}）。

## 限界

- 極大 cap の AΓL(2,8)（AGL(2,8) 225,792 × 場の自己同型 3）軌道分類は未実施
  （PG(2,8) 側の PGL(3,8) 軌道分類は pg2q8-cap-game-20261125 §3.6-3.8 に既存）。
- misère 値は vendor エンジンの同時計算（ROOT 0 1 = misère 先手勝ち）による。
