# W(3,5) 最小 blocking set 完全分類 (K1498)

2026-12-01、高速レーン。**W(3,5) の最小 blocking set はすべて pencil 族
（K1490 の族、50,700 集合・各点を含むものは 9,425 個）に属する**ことを
有限完全計算（EXHAUSTIVE）として確定した。K1489 の未完だった K=29 国勢調査を
9 軌道代表ブランチに分解して完了させたもの。

## 結論

- **定理（有限完全計算）**: W(3,5) の minimum blocking set（τ=29、K1489）は
  すべて pencil 族の要素である。非 pencil 型の最小 blocking set は存在しない。
- 帰結: 0 を含む最小 blocking set はちょうど 9,425 個で、すべて族内
  （族側の個数と完全一致）。計数恒等式 X·C(28,2) = Σ|O_i|·n_i の
  国勢調査側も自動的に成立（census = family なので）。
- 副産物: {0,1,6}・{0,1,31} を含む blocking set はサイズ 29 でも存在しない
  （K1489 は K≤28 で示していた。K=29 でも 0 であることを EXHAUSTED で確定）。

## 証明の構造

1. **τ = 29**（K1489: 点推移性 → WLOG 0∈B、9 軌道代表ペア強制で K≤28 全滅、
   witness で τ≤29）。
2. **軌道被覆**: B を任意の最小 blocking set とする。点推移性より WLOG 0∈B。
   B\{0} の点対 {a,b} は Stab(0) の 9 つのペア軌道のいずれかに属し、
   G0（transvection u⊥0 の BFS 閉包、15,000 元）の元 g で代表ペアに移る。
   よって g(B) は 9 つの代表三重組 {0,a_i,b_i} のいずれかを含む最小 blocking set。
3. **ブランチ国勢調査**: 各代表三重組に対し、censusE.js（下記）で
   「三重組を含むサイズ ≤29 の blocking set」を完全列挙。すべてのブランチで
   **STATUS EXHAUSTED**（予算打ち切りなし）。
4. **族一致**: 各ブランチの解数は 165, 0, 0, 150, 615, 615, 150, 454, 454 と
   族側の三重組含有数と完全一致し、解はすべて族内（非 pencil 解 0 個）。
   9 ブランチの合併 1,701 集合は「代表三重組を含む族集合」全体と集合として一致。
5. **族の G0 不変性**: group_verify.js が 31 個の生成元（u⊥0 の transvection）
   すべてについて族（0 含有 9,425）の像が族に戻ることを検査（→ G0 全体で不変）。
   よって g(B) ∈ 族なら B = g⁻¹(g(B)) ∈ 族。∎

## censusE.js（主実装）

censusS.js（K1489 出版コード）の枝刈り数学（P1 nUnc>SPL·r / P2 greedy packing /
P3 Lagrangian 双対 bound, SCALE=1/20 整数算術 / P4 利用可能点 0 の未カバー直線）を
そのまま継承し、**除外分割分岐**を追加した: 分岐直線の利用可能候補
c_0 < c_1 < … に対し、枝 i は c_i を選択しつつ c_0..c_{i-1} をその部分木で
禁止する。これは「現在の部分割当を含む blocking superset」の完全分割であり、
**各解をちょうど 1 回だけ生成する**（censusS では同一集合への平均 ~2,477 回
到達があった; censusE はこれを排除）。禁止点は P1-P4 で利用可能点と同様に
扱われ、min の候補が減る方向にのみ作用するため健全性は保守側。

### 検証

- **W(3,3) カナリア**: K=11 forced{0} → ちょうど 99 個（重複なし・EXHAUSTED・
  族と双方向一致、K1465/K1489 の 99 と一致）。outputs/census_q3_canary.txt。
- **K28 整合**: forced{0,1,2} K≤28 → 0 解・EXHAUSTED（60,486 nodes。
  censusS が 281,353 nodes 必要だった同一の主張を ~4.6 分の 1 のノードで再現）。
- **交叉検証**: {0,1,2} ブランチの 165 解は K1489 の部分国勢調査
  （106 unique witness、k29_partial_unique_0-1-2.txt）の上位集合に相当
  （両者とも族内・三重組含有で、本 census は族側 165 と集合一致）。
- **独立検証**（verify_summary.json）: 全解の blocking 性・サイズ 29・三重組
  含有・族所属・非重複・計数一致を Python で再検査。board.txt は出版盤と
  byte 一致（sha256 5f07cceccb92…）。

## 再現（Node のみ、依存なし）

```sh
# board は build_board.py 5 の出版出力（sha256 5f07cceccb92…）を board.txt として置く
node censusE.js board.txt 0        60 11 > census_q3_canary.txt   # W(3,3) 99 個
node censusE.js board.txt 0,1,2   200 29 > branch_0-1-2_K29.txt   # 165 個
node censusE.js board.txt 0,1,6   200 29 > branch_0-1-6_K29.txt   # 0 個
node censusE.js board.txt 0,1,31  200 29 > branch_0-1-31_K29.txt  # 0 個
node censusE.js board.txt 0,1,56  200 29 > branch_0-1-56_K29.txt  # 150 個
node censusE.js board.txt 0,6,7   200 29 > branch_0-6-7_K29.txt   # 615 個
node censusE.js board.txt 0,6,8   200 29 > branch_0-6-8_K29.txt   # 615 個
node censusE.js board.txt 0,6,11  200 29 > branch_0-6-11_K29.txt  # 150 個
node censusE.js board.txt 0,6,12  200 29 > branch_0-6-12_K29.txt  # 454 個
node censusE.js board.txt 0,6,13  200 29 > branch_0-6-13_K29.txt  # 454 個
node censusE.js board.txt 0,1,2   200 28 > branch_0-1-2_K28.txt   # 0 個（τ整合）
node group_verify.js 5 family_q5.json > group_verify_q5.txt        # 群検証
```

各ブランチ 28〜90 秒（Node 22、単一プロセス）。censusE は決定的で、
再生成は byte 一致する（verify_summary.json に各出力の sha256 を記録）。

## outputs

- census_q3_canary.txt — W(3,3) K=11 完全国勢調査（99 解・EXHAUSTED）
- branch_0-1-2_K29.txt — 165 解フルリスト（K1489 部分結果 106 の拡張）
- branch_0-1-6_K29.txt, branch_0-1-31_K29.txt — 0 解・EXHAUSTED
  （三重組含有 blocking set の非存在、K=29 を含む確定）
- branch_0-1-2_K28.txt — K≤28 の 0 解・EXHAUSTED（τ≥29 整合確認）
- group_verify_q5.txt — G0=15,000、9 ペア軌道、代表被覆、族不変性、推移性
- verify_summary.json — 全ブランチの計数・検査・sha256・meta の機械可読サマリ
  （615/454 解のブランチのフルリストはサイズ節約のため本 kit には同梱せず、
  sha256 と再現コマンドで照合する）
- （参考値・同梱せず）forced{0} 単体の K=29 国勢調査は 260 秒で未完
  （798 解・12,083,200 nodes・STATUS BUDGET）。9 ブランチ分解で完結するため
  診断値としてのみ記録（verify_summary.json 参照）。

## 制限・区分

- 本項は有限完全計算（computed）であり、W(3,q) 一般 q への全称主張ではない。
  q=3,5 の2点で「最小 blocking set = pencil 族」が確定した形。
  q=7（55 点）は未挑戦（K1492 は SA/LNS ヒューリスティック検査のみ）。
- censusE の健全性は censusS（K1489 PROOF.md の枝刈り健全性契約）の数学を
  継承し、追加した除外分割は純粋な分割原理に基づく。カナリア・K28 整合・
  計数一致が経験的な裏付けとなる。
- 11×11 標準盤・19 roots・二石 root {60,27}・第三手 {100,108}・全 closure class は
  引き続き全時点 UNKNOWN・verdict 不消費（本項は W(3,q) 幾何レーンの成果）。
