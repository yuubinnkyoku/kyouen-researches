# n=67 方向窓閉包 groundwork（長期レーン 0045z・2026-12-17）

status: **進捗push（グラインド継続中・閉包未完）**。11×11 空盤の勝敗は **UNKNOWN** のまま。

K2545（n=68 方向窓閉包・2300z xcheck 済み）を n=67 へ一般化する計算の groundwork。
K2545 の m=68 列挙は再利用せず、m=67 を新規に列挙する正準計算。

## 新事実（n=67・全導出PASS・EXPECT67 として engine に埋込済み）

- **m=68 は予算だけでは排除できない**: P(68)=261,870,156,704,656 ≤ BUD_2(67)=262,828,431,372,549。
  → **K2545 の部分盤論法（67盤⊂68盤）が証明chainに初めて必要**（n=68 では予算で済んだ）。
- m≥69 は予算排除（マージン 4,872,677,226,952）。
- 窓幅: k4=5,617,657,935,287 / k3=6,203,442,249,012 / k2=6,789,226,562,738、Lmax=12,620,178,457,583。
- ドメイン: len²≤157 の 304 要素、csize=237、TOT=2,536,104,900,126,924。
- サブケース（vacuous 処理込み）: k4/k3/k2 = 77/117/169（有効割当 1948/3643/6979）。
  n=67 の窓拡大で vacuous（割当不能・0/0/0 記録）サブケースが初出。

## whale（k2 t1）の comb 構造

depth-d prefix はちょうど d+1 個（上位 d+1 要素のうちちょうど1個を欠く C(d+1,d)）。
depth 100 まで comb 維持、150 で 404 個（comb 破綻）、200 で 15,909 個。
→ depth-150 で 404 セグメントに分割してグラインド（spine=seg 0 が質量を担う）。

## SEG 機構（first-element/depth-d prefix 分割・並列用）と検証

- N69 k2 t1 depth-2 和 = 130,842,848/159,424/0（3セグメント完全一致・CKPT resume 経由）。
- N68 k4 t1 depth-3 = 926,267,228/1,041,328/0（完全一致・resume 経由）。
- orphan-ckpt resume（kill 耐性）実装済み。
- 回帰: N70 15/15、N69 34/34、N68REG k4 30/30・k3 44/44・k2 55/55、CONTROL 2/2、LIST 8 PASS/0 FAIL。

## 現在進行中

- k4 t1: 12,932,673,029/13,165,873/0（TO・ckpt 生存）
- k4 d2: 1,529,881,880/6,605,173/0（TO・ckpt 生存）
- whale spine (depth-150 seg 0): 11,085,676,711/12,875,811/0（TO・ckpt 生存・約10.4M/s）

完了後 AGGREGATE（--depths 1,2,3,150）→ 全サブカバー+cyclic 0 で K2550 item 化予定。

## ファイル

- `scripts/n67_closure.js`: 正準 engine（LIST/N70/N69/N68REG/CONTROL/RUNALL/SEG/AGGREGATE・EXPECT67 埋込済み）
- `output/results-n67.jsonl`: RUNALL 記録（append・ckpt resume 対応）
- `output/whale-d150-s0.jsonl`: spine 記録
- `output/whale-d150-segs.json`: depth-150 セグメントリスト（404個・決定論的）
- `output/ckpt/`: resume 用 ckpt（生存）
- `output/valquick/`, `output/n68val/`: SEG アンカー検証記録（N68 whale depth-2 は部分進捗）
- `output/archive-d*.jsonl`: 放棄した depth-1/depth-8 方式の測定値（保管）
- `output/list-derive.log`: LIST 導出ログ（決定論的）

検証は blob hash 一致 + 参照値一致で行う。verdicts は不消費。
