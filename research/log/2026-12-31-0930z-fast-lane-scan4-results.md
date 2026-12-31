# 2026-12-31 0930z fast lane: scan_4@1e10 結果

宣言 (abc4c0cb, `research/log/2026-12-31-0930z-fast-lane-scan4-nonforced-declaration.md`)
どおりのスコープで実行し、完了した。engine は ladder_scan.js 不改変。

## 実行記録

- selftest PASS (search11 dump 205 行: 104 span + 101 reject, 0 mismatch)。
- cands 4 10000000000: pbound=100000 (=TRIAL_BOUND, 被覆完全)、2384 split primes、
  248,015 候補 (0.2s)。
- run: 15.2s で DONE、0 unresolved。counts {span:28592, rejV2:62003,
  rejInert:157420, rejD:0}。
- finish: engine ゲート ALL PASS (G1 need=0, G2 vacuous, G3 PASS, G4 need=0:
  Pell k<=12 は全て maxf=2)。
- pell60 再生成: 246.5s、出版表と MATCH-60/60 (field-identical)。
  備考: 最初のバックグラウンド実行は環境リセットで kill された
  (出力なし)。フォアグラウンド再実行が記録対象。
- 外部ゲート (gates_4.js) ALL PASS: census 交叉 29/29、K_min=4 census mult
  の計数完全一致 {5:1410, 7:3, 10:1177, 15:8, 20:331, 30:2}、
  hits maxf <= 7、Pell k<=12 と s=1 不出現、sorted。
- 再現性: 新規ディレクトリ再実行で cands/hits byte-identical。
- mult=80 初出 1217826685 の combo_verify PASS (combos=160, hits=80,
  selfConj=0)。

## 結果 (詳細は kit と K8284/K8285)

1. **K_min 閉形式 (K8284, proposition/proved)**:
   K_min(m) = min(maxprime(2m), maxprime(2m+1)) − 1。
   patternsOf と m<=1000 で 0 mismatch、K8270 の forced K 値 60/60 一致、
   isAchievableF5 ⟺ K_min<=4 も 0 mismatch。K_min は 3/5 を取らない。
2. **mult=80 初出 1,217,826,685 (K8285)**: 新 mult class。census 1e9 の
   直上 (maxMult=128 の census に 80 は不在)。パターン {4,1,1,1,1,1}
   (D=160, S=0)、1e10 以下に 15 span、全て 17^4 leg。maxf=4 なので
   maxf>=6/10 の既存走査では原理的に発見不能。
3. **19 mult の不在境界 1e9→1e10 (K8285)**:
   {25,37,45,50,60,62,67,75,90,100,112,120,125,135,150,160,180,187,200}。
   mult=112 は FO ∈ (1e10, 1e13] に確定 (search6@1e13 と併用)。
   20 ターゲットは pell60 mult 集合に含まれず、S=1 実現は 1.21e46 以下に
   存在しない (初出は必ず S=0 側)。
4. **maxf>=4 span の完全ヒストグラム (1e10)**: 28,592 行を出版
   (hits_4_10000000000.txt)。maxf 分布 4:26910, 5:1580, 6:96, 7:6。
   系: 1e10 以下の全 span の split 指数最大値はちょうど 7
   (maxf>=10 は scan_10@1e17 の s<=1e10 行 0 行で不在、firsthand 再確認)。
   hits は全行 S=0。

## 執筆時のエピステミック状態 (慣例開示)

- 11x11 空盤 UNKNOWN、verdicts 不消費、WIN/LOSS 判定は chain-owner 専権。
- check.py / build.py は sandbox に repo tooling がないため未実行
  (frontmatter は SCHEMA.md と K8283 テンプレートに厳密に合わせた)。
- 生成領域 (research/knowledge/generated/, root README.md) は不編集。
- K8284/K8285 は仮番号 (AGENTS.md 慣行: 統合時に衝突すれば再採番)。

## 次回候補 (情報価値順)

1. scan_4@1e11: engine 改変 (TRIAL_BOUND 1e5 → 316,228+, SPLIT_SMALL 拡張、
   selftest + 全ゲート再検証、1e10 hits ⊆ 1e11 hits で検証)。19 mult の
   不在境界をさらに 10 倍。候補数 ~2.6M、実時間は要見積り。
2. FO(112) の確定: (1e10, 1e13] の mult=112 に限った maxf>=6 走査
   (search6 の 175 span から最小を抽出する再実行、または 112 の
   K^S0 パターン {3,10}/{1,1,10} に限った Hensel 走査)。
3. mult=80 の 15 span の密度/構造解析 (K8283 の mult=126 heuristic と
   同様の growth curve、1e10 で 15 → 1e11 でどうなるか)。
