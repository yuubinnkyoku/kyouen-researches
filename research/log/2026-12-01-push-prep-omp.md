# 2026-12-01: push 準備 (W52, omp)

## 結論

- push 対象: 4ログ + (1,1,3)領収書17件 = **21ファイル、合計 ~93.3 KB**
- バッチ分け: **1バッチでOK**（16-30ファイル、~1.5MB以下の制限を大幅に下回る）
- 配置場所: (1,1,3)領収書は `research/experiments/parabola-p2647-113-split-pilot-20261117/output/`
- 知識項目: **更新不要**（K0706/K0869/K0870は現状で十分）

---

## 1. 未pushログ4件

全4件の実在とサイズを確認済み。

| ログ | W番号 | ファイル名 | サイズ | 状態 |
|---|---|---|---|---|
| W46 | W46 | 2026-11-18-candidate-b-soundness-proof-omp.md | 15,954 B | 実在確認 |
| W48 | W48 | 2026-11-18-k-window-mechanism-proof-omp.md | 21,593 B | 実在確認 |
| W49 | W49 | 2026-11-18-w49-integration-prep-omp.md | 25,899 B | 実在確認 |
| W50 | W50 | 2026-11-18-split113-partition-proof-omp.md | 20,473 B | 実在確認 |
| | | **合計** | **83,919 B** | |

---

## 2. (1,1,3)検証領収書類

### 2.1 push 対象ファイル

`~/workspace/kyouen-omp/tasks/w40-split-pilot-113/work/` 配下から以下を選択。

**枝0（REJECTED exit 137）：**
- `branch-0/b1000000/solver.json` (502 B)
- `branch-0/b5000000/solver.json` (504 B)
- `branch-0/b10000000/solver.json` (506 B)
- `branch-0/b20000000/solver.json` (506 B)
- `branch-0/b35000000/solver.json` (514 B)
- `branch-0/b35000000/audit-drat-trim.json` (515 B)
- `branch-0/b35000000/drat-trim.log` (465 B)

**枝1（なし）：**
- `branch-1/b1000000/solver.json` (502 B)
- `branch-1/b5000000/solver.json` (504 B)
- `branch-1/b10000000/solver.json` (508 B)
- `branch-1/b20000000/solver.json` (508 B)
- `branch-1/b35000000/solver.json` (514 B)

**枝2（VERIFIED）：**
- `branch-2/b1000000/solver.json` (502 B)
- `branch-2/b5000000/solver.json` (508 B)
- `branch-2/b5000000/audit-drat-trim.json` (513 B)
- `branch-2/b5000000/drat-trim.log` (465 B)

**全体進捗：**
- `work/progress.log` (1,254 B)

**合計: 17ファイル、~9,334 B**

### 2.2 除外ファイル（理由つき）

| ファイル | 所在 | サイズ | 除外理由 |
|---|---|---|---|
| `proof.drat` | 各枝の各段 | GB単位（最大6.9GB） | 巨大ファイルのため |
| `proof.drat.gz` | 各枝の各段 | GB単位（最大3.1GB） | 圧縮しても巨大 |
| `sub.cnf` | 各枝の各段 | ~2.2MB | CNF本体、巨大 |
| `run.log` | 各枝の各段 | 50-262KB | 実行ログ、巨大 |
| `witness.txt` | 各枝の各段 | 10-16 B | UNKNOWN時の証人なし |

### 2.3 配置場所提案

既存の `parabola-ternary-selection-20261109/output/ladder-drat-d<D>-budget<B>/` パターンに倣い、以下の構造を提案：

```
research/experiments/parabola-p2647-113-split-pilot-20261117/
└── output/
    ├── branch-0/
    │   ├── b1000000/solver.json
    │   ├── b5000000/solver.json
    │   ├── b10000000/solver.json
    │   ├── b20000000/solver.json
    │   └── b35000000/
    │       ├── solver.json
    │       ├── audit-drat-trim.json
    │       └── drat-trim.log
    ├── branch-1/
    │   ├── b1000000/solver.json
    │   ├── b5000000/solver.json
    │   ├── b10000000/solver.json
    │   ├── b20000000/solver.json
    │   └── b35000000/solver.json
    ├── branch-2/
    │   ├── b1000000/solver.json
    │   └── b5000000/
    │       ├── solver.json
    │       ├── audit-drat-trim.json
    │       └── drat-trim.log
    └── progress.log
```

---

## 3. バッチ分け案

### バッチ1: ログ + (1,1,3)領収書

| ファイル | サイズ | 累計 |
|---|---|---|
| 2026-11-18-candidate-b-soundness-proof-omp.md | 15,954 B | 15,954 B |
| 2026-11-18-k-window-mechanism-proof-omp.md | 21,593 B | 37,547 B |
| 2026-11-18-w49-integration-prep-omp.md | 25,899 B | 63,446 B |
| 2026-11-18-split113-partition-proof-omp.md | 20,473 B | 83,919 B |
| solver.json × 12 | ~6,120 B | 90,039 B |
| audit-drat-trim.json × 2 | ~1,030 B | 91,069 B |
| drat-trim.log × 2 | ~930 B | 91,999 B |
| progress.log | 1,254 B | **93,253 B** |

**バッチ1合計: 21ファイル、93,253 B (0.09 MB)**

- 16-30ファイル制限: ✓ (21ファイル)
- ~1.5MB制限: ✓ (0.09MB)

---

## 4. 知識項目への反映

### 4.1 現況確認

| 知識項目 | status | (1,1,3)関連 | 更新必要性 |
|---|---|---|---|
| K0706 | computed | p=2647等号不達成（全d監査済み） | 不要 |
| K0869 | computed | size1322 three-class drat audit | 不要 |
| K0870 | computed | budget ladder 3M-20M | 不要 |

### 4.2 (1,1,3)の現況

- W50 §2-3: **分割の完全性は証明済み**（定理1-3。網羅性・排他性・UNSAT伝播）
- W50 §5: **枝の判定は未了**（枝0: 35M段実行中、枝1・枝2: 1Mパイロットのみ）
- K0869: size1322の4クラスのうち**(1,1,3)を除く全クラスがDRAT監査済み**
- K0706: 全1323 dのDRAT監査済みで**A(2647) ≤ 1324**が確立、現在の最良範囲は**1296 ≤ A(2647) ≤ 1322**（K0706 §限界）

### 4.3 更新案

**不要**。現状の知識項目は(1,1,3)の現況を適切に反映している。
- K0706の限界欄に「クラス (1,1,3) は未解決」と明記済み
- K0869のscope/evidenceに(1,1,3)除外が記載済み
- 今回pushするログ・領収書類は、既存の知識項目を補完する一次資料であり、知識項目自体の更新は不要

（完）
