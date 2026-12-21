# 2D locus kill engine (K2199) — 第三者検証 xcheck (1430z, 2026-12-12)

`research/experiments/2d-locus-kill-1250z-20261212`（commit 0222a3dd・2026-12-12T13:30:07Z・
K2199: cap(7,10) ≤ 18・cap(7,11) ≤ 19・cap(8,9) ≤ 19・cap(9,9) ≤ 20・cap(9,10) ≤ 21・
(7,12)@21 real=0 で K2166 再現）の完全第三者検証キット。
検証者: 長期レーン 1430z セッション（scheduled task・repo checkout なし・パソコン到達不可）。

## 検証結果サマリ: XCHECK1430Z OK=32 BAD=0（詳細は output/compare_summary.txt）

| 軸 | 内容 | 判定 |
|---|---|---|
| X1 | 輸送: 出版キット29ファイル fetch → sha256 を出版 MANIFEST と照合 | **29/29 一致** |
| X2 | 再実行: count バッテリ4面 + verdict バッテリ15面 + 本番 noflip 5面 + 決定性2面 | **全て出版と field-identical（ms除外）** |
| X3 | 独立実装エンジン（indep_kill_check.js）: 本番 noflip 5面 | **5面とも verdict・nodes・quads 総数が出版値と完全一致** |
| X4 | 独立 Python 検査（indep_locus_check.py）: L1-L5 | **全 PASS** |
| X5 | (9,10)@22 sym 再実行 + (9,10)@22 noflip 全木の独立実行 | 下記「追加軸」 |

## X1 輸送（output/x1_transport.txt）

出版キット全29ファイル（README・MANIFEST・scripts 2・output 25）を GitHub から fetch し、
sha256 を出版 MANIFEST-sha256 と照合: **29/29 OK・0 BAD**。

## X2 再実行（output/count_rerun_*・verdict_rerun_*・prod_rerun_*）

- **count バッテリ 4面**: (3,3)@6 real=6・(3,4)@7 real=24・(3,5)@8 real=24・(3,6)@9 real=0 —
  出版 JSON と全フィールド一致（ms除外）。realizations は K2188/K2194 出版分割計数
  6/24/24/0 と一致（1350z xcheck の独立再計算とも一致）。
- **verdict バッテリ 15面**: SAT 制御 4面（(2,2)@3・(3,2)@4・(4,2)@5・(5,2)@6・witness は
  出版エンジン内部 verify3d + 当方 L4 独立行列式で OK）+ UNSAT 制御 11面 —
  全15面で出版と field-identical。
- **本番 noflip 5面**: (9,8)@20 235,349n・(7,12)@21 964,973n・(7,10)@19 1,708,142n・
  (7,11)@20 2,072,751n・(9,9)@21 1,742,041n — 全て UNSAT・real=0・出版と field-identical。
- **決定性（当方ホストで2回実行）**: (9,8)@20 と (7,12)@21 の run1 vs run2 が
  ms 以外の全フィールドで byte-identical。

## X3 独立実装エンジン（scripts/indep_kill_check.js・output/indep_engine_*）

kill_forced.js と**コード共有ゼロ**の独立エンジン。独立性の内訳:

- **禁止4点組の生成**: kill_forced は ablib.js（Ptolemy・有理外心）+ genQuads2d。
  当方は自作の**整数 Bareiss 4×4 行列式** det[[x²+y²,x,y,1]]（0 ⟺ 共円 or 共線）で
  C(ab,4) 全組を直接判定。ablib/twod_capacity3 は不使用。
- **locus・プロファイル導出**: kill_forced は閉形式。当方は k_i∈{0..3} の DP ブルートフォース
  （minΣC と最小達成プロファイルを列挙から導出）。
- **トリガー機構**: kill_forced は複語ビットマスクの trig[x][p] テーブル。
  当方は「最終追加点（列優先インデックス順の最大）」ごとの quad 一覧を
  maxOtherCol について累積バケット化し、placed フラグ配列で3点判定。
- **探索順**: 3列候補→2列候補→1列候補の順は出版と同一（nodes の直接比較を可能にするため
  意図的に合わせた。このため nodes 一致は再現性の信号であり、構造的独立性は上記3点が担う）。

結果: **本番 noflip 5面すべてで verdict（UNSAT・real=0）・nodes・禁止4点組総数
（quadsOwn vs quadsTotal）が出版値と完全一致**:

| face | 判定 | nodes（独立=出版） | quads（独立=出版） |
|---|---|---|---|
| (9,8)@20 | UNSAT | 235,349 = 235,349 | 20,512 = 20,512 |
| (7,12)@21 | UNSAT（real=0） | 964,973 = 964,973 | 30,153 = 30,153 |
| (7,10)@19 | UNSAT | 1,708,142 = 1,708,142 | 18,121 = 18,121 |
| (7,11)@20 | UNSAT | 2,072,751 = 2,072,751 | 23,659 = 23,659 |
| (9,9)@21 | UNSAT | 1,742,041 = 1,742,041 | 29,152 = 29,152 |

quads 総数の一致は、ablib 系（Ptolemy/外心）と当方の純行列式という**異なる幾何判定実装が
盤面全体の禁止4点組センサスを独立に同一視している**ことを意味する。
また独立エンジンは SAT 制御 4面で witness を自力発見（自作行列式で自家検証 OK）、
UNSAT 制御 11面も全て再現（count 4面の nodes 10/55/131/85 も出版と一致）。

## X4 独立 Python 検査（scripts/indep_locus_check.py・output/indep_locus_check.json）

verify_kill.py・kill_forced.js とコード共有ゼロの Python 検査5軸:

- **L1 locus 閉形式 vs ブルートフォース**: a,b ∈ [2,12] の全121面で、
  minΣC(T,a,b)=2b−3 となる T の集合を DP 全列挙で計算し、kill_forced の閉形式
  （分岐A a+S・分岐B (3a+S)/2）と照合: **121面 0 bad**。
- **L2 最小プロファイル一意性**: 本番6面+バッテリ15面の計21面で、minΣC(T)=S を
  達成するプロファイル（k_i∈{0..3}）が置換を除き一意であることを全列挙で確認: **21面全て一意**。
  （K2199 の健全性チェーンで「等号強制→プロファイル強制」を使う部分の機械補強。）
- **L3 Lemma S の面内全数検査**: 本番6面の各々で、異なる2列の全ペア選択
  （(9,8): 28,224組・(7,12): 91,476組・(7,10): 42,525組・(7,11): 63,525組・
  (9,9): 46,656組・(9,10): 72,900組・計 345,306組）について
  「ペア和相等 ⟺ det==0（共円）」を自作行列式で検査: **0 bad**。
  （[2,2] トリガー除外と「ペア和の全域単射性」の根拠である Lemma S の、
  当該面における全称機械確認。）
- **L4 出版 witness の独立検証**: SAT 制御 4面の出版 witness を自作整数行列式で検証:
  プロファイル一致・ペア和がちょうど [1,S] の完全分割・全 C(T,4) 組で det≠0: **4/4 OK**。
- **L5 count 計数の独立列挙**: itertools による全タイプ割当×全組合せの独立実装で
  分割実例数を再計算: (3,3)@6=6・(3,4)@7=24・(3,5)@8=24・(3,6)@9=0 — **出版・K2188 と一致**。

## X5 追加軸: (9,10)@22 — sym 再実行と noflip 全木の独立完走

- 出版は (9,10)@22 を noflip 240秒で TIMEOUT（3,735,552n 部分記録）→ sym で完走 UNSAT
  （5,817,446n）。当方は両方向から確認した:
  - **(a) 出版エンジン sym 再実行 2回**: ともに出版と field-identical
    （UNSAT・5,817,446n・symPruned=80）・run1==run2 で決定性も確認
    （output/prod_rerun_kf_9x10_22_sym.json・_r2.json）。
  - **(b) 独立エンジンによる noflip 全木完走**（出版は TIMEOUT で未完だった側）:
    **UNSAT・real=0・nodes=11,011,138・quadsOwn=39,650（出版 quadsTotal と一致）**
    （output/indep_engine_9x10_22_noflip.json・957s・CPU共有込み）。
    sym と noflip の関係 sym=(noflip+Σ_fixed)/2（Σ_fixed=第1列 flip 固定候補の部分木和）と
    整合: Σ_fixed = 2×5,817,446 − 11,011,138 = 624,754 ≥ 0。
    **sym の正準化半減の健全性を noflip 側から独立に補強** —
    noflip 全木 UNSAT は sym の主張（UNSAT）より強い全称そのものであり、
    独立幾何実装で完走した。

## 開示事項（キット欠陥ではなく自己完結性のギャップ）

1. 出版 README は `det/`（決定性再実行ファイル）を言及するが、出版キットに `det/` は
   存在しない（root は MANIFEST・README・output・scripts の4要素のみ・MANIFEST 29行に det/ 由来なし）。
   決定性は当方が X2 で2面独立に再確認したため結果への影響はないが、README↔キットの
   不一致として記録する。
2. 出版キットの scripts は ablib.js・twod_capacity3.js を同梱しない（README の言及は
   colfull6 出版キットからの sha256 検証済みコピー）。当方は colfull6 キット
   （2d-colfull6-engine-1210z-20261212）から取得し sha256 を検証
   （ablib 04d82a10…・twod_capacity3 86fc5e20…・出版 pin と一致）して使用した。

## エピステミック状態

- X2/X3/X4 の全軸が一致しており、**K2199 の結果（cap(7,10) ≤ 18・cap(7,11) ≤ 19・
  cap(8,9) ≤ 19・cap(9,9) ≤ 20・cap(9,10) ≤ 21・(7,12)@21 real=0）は第三者検証済みと確定**。
- cap 上界は面上の全称主張。11×11 空盤は UNKNOWN のまま・verdicts 不消費。
- check.py/build.py 未実行（repo checkout なし・慣例開示）・パソコン到達不可
  （scheduled task 実行）・単一コンテナでの実行（CPU 1コアを (8,14)@24 colfull6 ジョブと分け合い）。

## ファイル

- `scripts/indep_kill_check.js` — 独立エンジン（自作 Bareiss 行列式・DP locus・累積バケットトリガー）。
- `scripts/indep_locus_check.py` — L1-L5 独立 Python 検査。
- `output/x1_transport.txt` — X1 輸送照合トランスクリプト。
- `output/compare_summary.txt` — 全比較（XCHECK1430Z_RERUN OK/BAD 集計）。
- `output/indep_locus_check.json` — L1-L5 結果 JSON。
- `output/indep_engine_*.json` — 独立エンジン結果（本番5面 + (9,10)@22 noflip）。
- `output/count_rerun_*.json`・`output/verdict_rerun_*.json`・`output/prod_rerun_*.json` —
  出版エンジンの再実行（`_r2` は決定性2回目）。
