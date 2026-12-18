# winner-parity 達成者パターンの [1,4e8] 拡張（0420z part4）

## 目的

0250z 出版（`research/experiments/winner-parity-0250z-20261218/`、M ≤ 1e6 センサス）の
2つの open question を M 範囲 400 倍（[1, 4×10⁸]）で切分ける:

1. **q0=30 の v₂=1 類不在は偶然か構造か**（1e6 では v2Classes=0）。
2. **達成者パターン**「4|q0 → 奇数 M 側のみが first を達成 / q0 ≡ 2 (mod 4) →
   v₂=1 側のみが達成（q0=30 は例外で奇数側）」が 400 倍範囲で維持されるか。

## 手法

- `scripts/scan4q_parity.js`: scan4q.js（88a2d108）のパリティ分割版。
  F = {2^s·m : s ∈ {0,1}, m の奇素因数はすべて 1 mod 4} を [1,4e8] で完全走査し、
  各ターゲット q0（偶数 4..64 の 31 本）について v0（奇数 M）と v1（v₂(M)=1）の
  2 セクター別に minM（類を1つでも持つ最小 M）・best ncut5（セクター最小値）・
  nPrimGe5（原始 ≥5 点類数）・achieves（ncut5 = first(q0) を達成する類数）を集計。
- corn キャッシュ `corn-4e8.bin`（10,667,607 素数・0420z part2 の奇数帯走査と
  同一フォーマット・corn_build_seg.js で再構築）を使用。
- 2 プロセス並列（2 mod 4 側 15 ターゲット / 4|q0 側 16 ターゲット）。
- first(q0) の既知値は 0250z first-table から抽出した `data-firsts-even4-64.json`。

## キャリブレーション（--b 1e6、出版センサスとの照合）

- `outputs/parity-1e6.json` vs 出版 `winner-parity-0250z` perQ:
  31 分母の bestNcut5・nPrimGe5・achieves が全一致（minM は意味論差あり、下記）。
- セマンティクス差（バグではなく定義の差）:
  - 出版 oddMinM/v2MinM = セクター best 類の M（昇順最小）。
    本走査の minM = 「原始 ≥5 類を1つでも持つ最小 M」（bestM は別フィールド）。
    例: q0=46 v1 出版 791,282（best 類の M）vs 本走査 minM=772,850（最小類持ち M）。
  - bestM（DFS 順最初）と出版 M（昇順最小）は同着 n のとき代表選びが異なる
    （q0=18/22: 64,090 vs 55,250、n と achieves は一致）。

## 結果

**TBD: 走査完了後に記入**

### (a) q0=30 の v₂=1 類

**TBD**

### (b) 2 mod 4 での奇数側達成（新例外の有無）

**TBD**

### (c) 4|q0 での v₂=1 側達成（新例外の有無）

**TBD**

### (d) 新セクター出現・セクター best 改善（(1e6, 4e8] 帯）

**TBD**

## エピステミック状態

- 本走査は F 族内の**有限完全列挙**（[1,4e8]・minprod=5）。
  first witness の F 族制限（K2560）と minM の F 族制限（K2612 奇数 q0 版・
  4|q0 は scan4q.js ヘッダ主張）により、first と minM の問いに対して F 走査は
  網羅的。セクター別の「類の不在」主張も F 内では完全。
- 結果の多くは**有限観察**（400 倍範囲でのパターン維持・不在）であり、
  全称定理ではない。全称化には別途証明が必要。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
 （repo checkout なし・慣例開示）。

## ファイル

- `scripts/scan4q_parity.js` — 走査コード（パリティ分割版）
- `scripts/analyze_parity.js` — 出版センサスとの比較・4問の判定
- `outputs/parity-4e8-2mod4.json` / `.log` — 2 mod 4 側 15 ターゲット
- `outputs/parity-4e8-4div.json` / `.log` — 4|q0 側 16 ターゲット
- `outputs/parity-1e6.json` — キャリブレーション走査
- `data-firsts-even4-64.json` — first(q0) 既知値（0250z first-table から抽出）
- `xcheck/winner-parity-0250z.json` — 出版 1e6 センサス perQ（参照用保存）
