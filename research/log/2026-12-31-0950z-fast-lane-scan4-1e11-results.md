# 2026-12-31 0950z fast lane: scan_4@1e11 結果

宣言 (095f2920, `research/log/2026-12-31-0950z-fast-lane-scan4-1e11-declaration.md`)
どおりのスコープで実行し、完了した。engine は ladder_scan.js の
TRIAL_BOUND 1 行改変版 (ladder_scan_1e11.js、kit として出版)。

## 実行記録

- selftest PASS (search11 dump 205 行、不改変 engine と同一)。
- pell60 再生成: 改変 engine で出版表と byte-identical (MATCH-60/60)。
- **1e10 等価性**: 改変 engine で scan_4@1e10 を再実行し、出版済み
  hits・cands (kit three-row-q4-scan4-1e10-20261231, commit 925dea50) と
  byte-identical。TRIAL_BOUND 拡張が挙動を変えないことを全数で確認。
- cands 4 1e11: pbound=316227 (< TRIAL_BOUND=316300、被覆完全)、
  6781 split primes、2,480,107 候補 (2.9s)。
- run: ~285s で DONE、0 unresolved。counts {span:267719, rejV2:620025,
  rejInert:1592363, rejD:0}。
- finish: engine ゲート G1–G4 ALL PASS。
- 外部ゲート (gates_11.js) ALL PASS: census 交叉 29/29、K_min=4 census mult
  計数完全一致 {5:1410, 7:3, 10:1177, 15:8, 20:331, 30:2}、
  max maxf=8、Pell k<=14 と s=1 不出現、**G7: 出版済み 1e10 hits
  28,592 行が row-for-row で包含 (miss=0)**、G8: 12 個の既知 FO が
  min-hit と完全一致、sorted。
- hits_10@1e17 の s <= 1e11 firsthand 再フィルタ: 0 行
  (最小行 2,176,072,747,695 = 2.2e12、blob c0155a1d...、
  `output/hits10_filter_1e11.txt`)。
- 新 3 class 初出の combo_verify PASS ×3 (120/60/0, 240/120/0, 320/160/0)。
- full hits は 13,280,969 bytes (267,719 行) のため未 push。
  sha256 24adf242... と再生成レシピを MANIFEST に記載。
- 再現性 (follow-up): 新規ディレクトリ再実行で cands/hits とも
  byte-identical (単一チャンク 274.4s、`output/repro_check.txt`)。
- 備考: 最初の analysis/targets 生成コマンドは tool summary 外に
  結果が保持されず成否未確認だったため、本セッションで再生成・確認した
  (内容は同一ロジック)。gates 出力も再実行で再生成した。

## 結果 (詳細は kit と K8286)

1. **新 mult class 3 個 (K8286)**:
   - **FO(60) = 10,105,964,463** (D=120, S=0)。1e11 以下に 70 span。
   - **FO(120) = 29,951,832,888** (D=240, S=0)。1e11 以下に 5 span。
   - **FO(160) = 18,638,622,897** (D=320, S=0)。1e11 以下に 15 span。
   いずれも K_min=4 なので両側完全。maxf=4 のため maxf>=6/10 の
   既存走査では原理的に発見不能。
2. **16 mult の不在境界 1e10→1e11 (K8286)**:
   {25,37,45,50,62,67,75,90,100,112,125,135,150,180,187,200}。
   **FO(112) ∈ (1e11, 1e13]** に更新 (K8285 の (1e10, 1e13] から)。
3. **全域系: 1e11 以下の全 span の split 指数最大値はちょうど 8**
   (1e10 での 7 から更新。maxf=8 は 17^8 leg の 4 span、
   mult 9 が 3 個・mult 18 が 1 個)。
4. **maxf>=4 span の完全ヒストグラム (1e11)**: 267,719 行
   (digest 出版)。maxf 分布 4:251707, 5:15037, 6:913, 7:58, 8:4。
   mult 別: 5:102105, 10:105740, 20:37092, 40:5561, 6:6359, 12:6339,
   24:1994, 15:411, 7:419, 14:368, 30:336, 80:372, 60:70, 28:108,
   48:289, 160:15, 56:15, 8:26, 16:26, 36:22, 18:22, 96:9, 32:6,
   120:5, 72:4, 9:3, 21:2, 84:1。

## 次の候補 (未着手)

- FO(112) の確定: (1e11, 1e13] の mult=112 に限った maxf>=6 Hensel 走査
  (search6 の 112 特化、K8283 の F=6 手法の再利用)。
- mult=60/120/160 の密度・パターン解析 (70/5/15 span の構造)。
- scan_4@1e12 (TRIAL_BOUND ~1e6、候補 ~2.5e7、概算 ~50 分)。

## 他レーンとの排他性

- 1000z fast lane (e68e5917): frontier mult pattern hunts + scan_16/18
  ladder extension 宣言。F=16/18 系。disjoint。
- 0915z long-term lane: n11-12243 battery。disjoint。
