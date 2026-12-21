# winner-parity 達成者パターンの [1,4e8] 拡張（0420z part4）

## 目的

0250z 出版（`research/experiments/winner-parity-0250z-20261218/`、M ≤ 1e6 センサス）が
残した 2つの問いを M 範囲 400 倍（[1, 4×10⁸]）で切分ける:

1. **q0=30 の v₂=1 類不在（M ≤ 1e6）は偶然か構造か**（0250z: 「v₂族全体が不在」）。
2. **達成者パターン**「4|q0 → 奇数 M 側のみが first を達成 / q0 ≡ 2 (mod 4) →
   v₂=1 側のみが達成（q0=30 は例外で奇数側）」が 400 倍範囲で維持されるか。

## 手法

- `scripts/scan4q_parity.js`: scan4q.js（88a2d108）のパリティ分割版。
  F = {2^s·m : s ∈ {0,1}, m の奇素因数はすべて 1 mod 4} を [1,4e8] で完全走査し、
  各ターゲット q0（偶数 4..64 の 31 本）について v0（奇数 M）と v1（v₂(M)=1）の
  2 セクター別に minM（類を1つでも持つ最小 M）・best ncut5（セクター最小値）・
  bestM・nPrimGe5（原始 ≥5 点類数）・achieves（ncut5 = first(q0) を達成する類数）を集計。
- corn キャッシュ `corn-4e8.bin`（10,667,607 素数・corn_build_seg.js で再構築・
  part2 奇数帯走査と同一フォーマット）。
- 2 プロセス（2 mod 4 側 15 ターゲット / 4|q0 側 16 ターゲット・1 CPU cgroup
  のため順次実行）。
- first(q0) 既知値は 0250z first-table から抽出した `data-firsts-even4-64.json`。

## キャリブレーション（--b 1e6・出版センサスとの照合）

- `outputs/parity-1e6.json` vs 出版 `winner-parity-0250z` perQ:
  31 分母の bestNcut5・nPrimGe5・achieves が全一致。
- セマンティクス差（定義の差・バグではない）:
  出版 oddMinM/v2MinM = セクター best 類の M（昇順最小）。
  本走査の minM = 「原始 ≥5 類を1つでも持つ最小 M」（bestM は別フィールド）。
  例: q0=46 v1 出版 791,282（best 類の M）vs 本走査 minM=772,850。
  bestM（DFS 順最初）と出版 M（昇順最小）は同着 n のとき代表が異なる
  （q0=18/22: 64,090 vs 55,250・n と achieves は一致）。

## 結果

### (a) q0=30 の v₂=1 類不在 — 「偶然」（範囲アーティファクト）と解決

0250z Theorem H（halving fiber・手証明済み）の直接の帰結として、
v1 セクターの不在は **1e6 という走査上限のアーティファクト**:

- Theorem H（i)–(iv）: v₁=1 類 S(C) at 2M ⟺ 同一 q0 の奇数 M 側ファイバー
  {C, C′=C+(q0/2,q0/2)}（|S(C)| = |C|+|C′|・点集合は (1±i)/2 相似で一致）。
- minM(30) = 811,801 = 901² = 17²·53²（1030z センサスで確定済み・奇数側）。
  その 4 原始5点類（残差 (29,0),(1,0),(0,1),(0,29)・すべて ncut5=61=first(30)
  の達成類）の前像ファイバーから、**2M = 1,623,602 に 4 つの原始5点 v1 類**
  （残差 (29,29),(1,1),(29,1),(1,29)・すべて ncut5=74 > 61・非達成）が存在する。
- 0250z 完全センサス（v2Classes=0 at 1e6）と合わせて
  **v1 minM(30) ∈ (1×10⁶, 1,623,602]**。
  4e8 走査（2 mod 4 側）で精确値を確定（下記 (a′)）。
- 検証: `scripts/doubling_image_q30.js` + `outputs/doubling-image-q30.txt`
  （独立 brute-force・reps(2M)=(1+i)reps(M) 集合一致 36=36・像対応 4/4・
  達成類 ncut5=61 → v1 類 ncut5=74）。本キットの貢献は Theorem H の
  q0=30 への適用の明示化と witness 計算（定理自体は 0250z のもの）。

### (a′) q0=30 v1 セクターの [1,4e8] 定量

**TBD（2 mod 4 走査完了後に記入）**

### (b) 2 mod 4 での奇数側達成（新例外の有無）

**TBD（2 mod 4 走査完了後に記入）**

### (c) 4|q0 での v₂=1 側達成 — 16/16 で不在・パターン維持（400 倍）

4|q0 側 16 分母（4..64）の [1,4e8] 完全走査:

- **奇数側は 16/16 すべてが first を達成**（achieves > 0・best = first）。
- **v1 側は 16/16 すべてで達成ゼロ**（achieves = 0）。
- 1e6 センサスでは v1 セクターが空だった q0=28/32（と 36..64 の全分母）も
  (1e6, 4e8] で v1 類が出揃い（28: 366,844 類・32: 361,944 類など）、
  **v1 セクターが空であることによる自明な不在ではなく、
  類が数十万〜千万規模で存在しても達成しない**という強い有限証拠に更新。
- v1 側 best ncut5 は全分母で first より大（例: q0=4 v1 best=13 vs first=9・
  q0=36 v1 best=114 vs 73・q0=60 v1 best=168 vs 125）。

### (d) 新セクター出現・minM データ（(1e6, 4e8] 帯・4|q0 側）

- **奇数側 minM（36..64 の 8 分母）**: 36:2,111,525・40:3,129,361・
  44:3,360,565・48:4,938,245・52:6,834,085・56:8,117,245・60:13,926,757・
  64:5,499,125。**K2544 完全表（q0=1..64）および 0130z first-table の
  witnessM と 8/8 完全一致**（本走査は独立再構成コードによる交叉検証となる）。
  すべて bestM = minM・best = first ⟹ M\*(q0)=minM(q0)・非 loophole・gap 0
  （loophole-minwitness-0430z・first-ext-xcheck-gap-0315z の結論の独立確認）。
- **v1 側 minM（4|q0・新規データ）**: 4:650・8:8,450・12:143,650・
  16:139,490・20:866,762・24:833,170・**28:1,600,250・32:1,600,250・
  36:4,223,050・40:6,258,722・44:6,721,130・48:9,876,490・52:13,668,170・
  56:16,234,490・60:27,853,514・64:10,998,250**。
  q0=28 の v1 minM = 2·800,125 < 2·(奇数側 minM 801,125) は
  Theorem H のファイバー合体（|C|+|C′| ≥ 5・個々は <5）によるもの
  （q0=34 の M=105,625 と同型・`doubling_image_q30.js` の手法で確認）。
- visitedF = 29,390,799・visitedProc = 6,878,455（part2 奇数帯走査と同一・
  F 族walk の決定性確認）。

## エピステミック状態

- 本走査は F 族内の**有限完全列挙**（[1,4e8]・minprod=5）。
  first witness の F 族制限（K2560）と minM の F 族制限（K2612 奇数 q0 版・
  scan4q.js ヘッダの 4|q0 主張）により、first と minM（およびセクター別
  minM・不在）の問いに対して F 走査は網羅的。
- 達成者パターンの維持（(b)(c)）は**有限観察**（400 倍範囲）であり
  全称定理ではない。Theorem H は v1 類の存在構造を全称的に決めるが、
  v1 類の ncut5 が first を達成しないことの全称証明は残課題。
- minM(36..64) の値自体は K2544 の既知結果であり、本キットの新規性は
  独立コードによる 4e8 での再現・交叉検証と、セクター分割データ
  （v1 側 minM・achieves・類数）である。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
 （repo checkout なし・慣例開示）・PC 到達不可（scheduled task）。

## ファイル

- `scripts/scan4q_parity.js` — 走査コード（パリティ分割版）
- `scripts/analyze_parity.js` — 出版センサスとの比較・4問の判定
- `scripts/doubling_image_q30.js` — Theorem H の q0=30 適用の独立検証
- `outputs/parity-4e8-2mod4.json` / `.log` — 2 mod 4 側 15 ターゲット
- `outputs/parity-4e8-4div.json` / `.log` — 4|q0 側 16 ターゲット
- `outputs/parity-1e6.json` — キャリブレーション走査
- `outputs/analysis-4div.json` — 4|q0 側の分析出力
- `outputs/doubling-image-q30.txt` — (a) の検証出力
- `data-firsts-even4-64.json` — first(q0) 既知値（0250z first-table から抽出）
- `xcheck/winner-parity-0250z.json` — 出版 1e6 センサス perQ（参照用保存）

## 経緯メモ

- 05:19Z にサンドボックスリセットで旧作業ディレクトリ・走査プロセスを喪失。
  GitHub 出版済みの scan4q.js/corn_build_seg.js から復元・再検証（1e6
  キャリブレーション完全一致）の上、走査を再実行した。
- 中間出版（06765593）では Theorem H と同一の補題を「新規」として提示して
  いた。0250z README の精査で重複と判明し、本版で帰属を訂正した
  （定理は 0250z Theorem H・minM 表は K2544・loophole 判定は 0430z/0315z）。
