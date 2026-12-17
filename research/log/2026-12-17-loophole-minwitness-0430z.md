# 2026-12-17 0430z 高速レーン: 最小 witness M* の完全決定と loophole valley

## セッション概要

0315z セッションの未実施次回課題①「loophole 8 分母の最小 witness M* の
決定（族 F 昇順走査で大域最小性つき）」と②「軌道補題の実装・検証」に
着手した。②は調査の結果、K2543 の定理 OB'（r₂ ≥ 4m・q0 ≥ 3）として
すでに出版済みであると判明したため、本セッションは②を「OB'×K2560 の
走査フィルタ系 ∏(e+1) ≥ 5（偶奇 q0 とも）の明示化 + 全走査ドメインでの
機械検証」として決着させ、①を主成果として完走した。

**主結果（K2561）**:
1. **8 loophole 分母すべてで M\* = 出版 witness**（32,045・1,022,125・
   1,769,377・4,119,025・791,282・7,193,425・11,153,545・51,642,565）。
   出版 witness はすべて大域最小だった。大域最小性は
   K2560（witness ∈ F）+ K2544（M < minM は原始 ≥5 類なし）+
   F ∩ [minM, witnessM] の隙間ない昇順全列挙（1,048,205 メンバー・
   prodEE 制限なし）による。
2. **q0=1..64 の完全最小 witness 表**: q0=1: M\*=5・q0=2: M\*=10・
   非 loophole 54 分母: M\* = minM（dichotomy first 側・3 vantage 64/64）・
   loophole 8 分母: 上記。
3. **loophole valley の carrier 希薄性**:各区間で原始 ≥5 類を持つ F
   メンバーは 2〜3 個のみ。中間 carrier 4 件を新規発見
   （1,723,189・3,806,725・6,569,225・10,960,325）。うち 2 件
   （q0=47・53）は **ncut5min > nfull\*** で、ncut5min の M 非単調性の
   新型実例。
4. q0=9 の手計算候補 6 件はすべて first を達成しないと確定。
5. **OB'×K2560 フィルタ系**: ∏(e+1) ≥ 5 が q0 ≥ 3 すべてで必要
   （0315z 計画の偶数 q0 向け ∏ ≥ 3 は不要）。実証: ∏ ∈ {2,3,4} の
   F メンバー 0 件が原始 ≥5 類を保有・遭遇 160 類すべてユニット軌道自由。

## タイムライン

1. 最新 main（bd32bba4）・AGENTS.md・knowledge README・0315z ログで
   レジューム課題を確認。K2560・K2559・loophole-witnesses.json・
   first 表・minq 表を取得。
2. minwitness_scan.js（Node）を実装。q0=9 単体で smoke test 后、
   全 8 分母を走査（各 q0 の [minM, witnessM]・7 秒）。
3. 独立第 2 実装 xcheck_minwitness.py（Python・Tonelli-Shanks・
   combinations 法 ncut5・sieve+DFS 二重 F 列挙）を書いて全走査。
   **fCount 不一致（q0=9: 426 vs 644）で own-bug を即捕捉**
   （初版 Node DFS の訪問下限が global min(minM) で、q0=9 範囲の
   偶数メンバー 218 件を取りこぼし。結果への影響なし・修正後 8/8 一致）。
4. compare_vantages.py で 361 チェック完全一致（landscape は類単位）。
5. 第 3 vantage: 出版 class_check.py（0130z kit・brute-force isqrt
   rep 列挙）で landscape 20/20・q0=9/46 は **F 制限なしの全整数 M
   走査**（K2560 非依存の最小性証明）・102 サンプル違反 0。
6. F 計数の第 3 方法（bad[] sieve・3mod4 素因数マーク）8/8 一致。
7. mincheck: 62 minM + q0=1,2 の ncut5min・nfull\* 再計算
   （dichotomy 64/64・nfull\* は 8 分母とも出版値一致）を Node・
   Python 両方で実行し一致。
8. 決定性 3 回 byte-identical・変異 4/4 KILL
   （A: primitivity 反転→assert crash・B: span+2→Mstar=null 8 分母・
   C: 5→4 部分集合→self-test が即捕捉・D: w0 符号→非整数点 assert）。
9. 出版: kit 35 ファイル + K2561 + K2559/K2560 追記 + 本ログ。

## 主な数値

- 走査 F メンバー: q0=9: 644・21: 11,903・25: 18,391・41: 40,503・
  46: 2,382・47: 170,168・53: 87,844・63: 717,370（計 1,048,205）。
- carrier（原始 ≥5 類保有）: 各 q0 とも 2〜3（minM・witness + 中間 4 件）。
- 中間 carrier: 1,723,189 = 13·41·53·61（q0=25・101 = nfull\*）・
  3,806,725 = 5²·13²·17·53（q0=41・94 = nfull\*）・
  6,569,225 = 5²·13·17·29·41（q0=47・**108 > nfull\* 103**）・
  10,960,325 = 5²·17²·37·41（q0=53・**122 > nfull\* 108**）。
- minwitness-table.json sha256 29f82eaa…（決定性 3x）。

## 技術メモ（次回への教訓）

- **偶数 F メンバーの取りこぼし**: M = 2v が走査範囲に入るとき v は
  minM の半分まで下がりうる。DFS 訪問下限は min(minM)/2 にする
  （Python vantage の fCount 比較が最速の検出器）。
- **minSpan5 の window 法**（x-slab 列挙 + y sliding window）は
  combinations 法と完全一致（200 self-test + 全 landscape 20 件で
  両方実施）で C(m,5) 依存を除去。m が大きい類でも多項式時間。
- **走査コストの実測**: F 全列挙 + 8 分母の類解析は Node 7 秒
  （Cornacchia 537,621 素数キャッシュ）。1e8 超えの minq 拡張も
  同じ枠組で数分以内と見込まれる（次課題2）。
- 出版 class_check.py は main body が CLI 引数を要求するため、
  関数定義部のみ exec で読み込んで再利用した（kit に verbatim 収録）。

## 未解決・次回課題

1. **倍加二分法の厳密化**（K2557 次課題2・K2560 次課題2）が最有力。
   本セッションの副産物として類分裂の parity 補題を確認済み:
   m 奇数・類 ρ = (a,b) primitive mod m の M→2M 像は mod 2m で
   ρ' = (a−b, a+b) と ρ'+(m,m) の 2 類に分裂し、
   **ちょうど 1 つが原始**（gcd(ρ'成分, 2m) | 2・奇素因数は
   primitivity から排除・a,b の偶奇が選択を決定）。
   選択された亜類の点と ((1+i)/2) 相似の関係の厳密化が証明の鍵。
   v₂=1 witness の最小実例は q0=46（791,282）。
2. **valley の理論化**: 中間 carrier の存在条件・ncut5min > nfull\* の
   幾何的条件（K2561 次課題1）。
3. **M\* の q0=65..100 拡張**: minM 決定（FIRSTHIT 1e8 超え）が先決。
4. dichotomy 全称形は予想のまま（64/64・3 vantage で強化のみ）。

## 環境・運用

- repo checkout なし環境（慣例開示）。check.py/build.py 未実施。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費・PC 到達不可（scheduled task）。
- push 前に最新 main を再取得し K2561 の空きを再確認する。
- own-bug 1 件（偶数メンバー取りこぼし・出版前修正・K2561 と README に開示）。
