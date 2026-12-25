# claim 2026-12-25 1825z: botheven-aut

- **status: CLOSED**
- session: 2026-12-25 1825z fastlane（第2課題・aut4n-complete の CLOSE 後に着手）
- lane: emxen Aut（K3258 残 open「両側偶・非正方で m,n ≥ 6 の Aut 完全分類」・K3273 は (4,·) 族のみ閉鎖・1725z 並走は emxen dim25 heavy + A78-LEM で無衝突）

## claim

両側偶・非正方（m,n ≥ 6 偶・m < n）の Aut を完全決定する定理パッケージ BOTHEVEN-AUT を出版する:

1. **THM-BOTH-EVEN（全称・初等証明）**: m,n 偶・6 ≤ m < n なら
   **Aut(E_m×E_n) = S_m×S_n**（grid 群・m!·n!）。
   証明: (i) 最小類 = 重量 2m の列ペア語 C(n,2) 個（一意・
   (|u|,|v|) 重量解析で完全）→ EKR 脊柱で Aut ↠ S_n・核 = 列毎置換。
   (ii) 重量 2n クラスの解析: 解は (|u|,|v|) = (2,0)/(m−2,n)
   （行ペア）と (0,2n/m)（2n/m 偶整数のとき v-t₀ 語・tie）のみで
   |u| ≥ 4 の解は存在しない（代数恒等式 (m−8)(n−2t) < n(m−4)）。
   行ペア語の像は列重量プロファイル（全列重量 2）で v-t₀ 語
   （列重量 0/m）と区別され、像 = 行ペア ⟹ ρ_j の 2-集合作用が
   j 非依存 ⟹ ρ_j = σ（2-集合作用の忠実性・m ≥ 5）⟹ 核 = 対角 S_m。
   (iii) grid S_m×S_n ⊆ Aut と位数一致 ⟹ Aut = S_m×S_n。
   tie ケース（(6,12)・(6,18)・(8,16) 等 2n/m 偶整数）も
   列重量プロファイルで同じく閉じる。
2. **COR-NONSQUARE-CLASS（合成）**: K3258 THM-ODD-CLASS（m 奇）+
   K3273（(4,·) leak 族）+ 本定理で、**非正方 E_m×E_n（m,n ≥ 3・
   m ≠ n）の Aut 分類が完成**: Aut ≠ S_m×S_n ⟺ min(m,n) = 4
   （leak 族 H_n/G_n）。正方は K3255 領域。
3. 新規確定値: |Aut(E_6×E_8)| = 6!·8! = 29,030,400・
   (6,10) = 6!·10!・(8,10) = 8!·10! 等。
4. 検証: 単一ファイル検証器（stdlib のみ・決定的）:
   (6,8),(6,10),(8,10),(8,12),(6,12) のコード完全列挙
   （dim ≤ 17）で最小類 = 列ペア・重量 2n クラス = 行ペア ∪ v-t₀
   の完全確認・(|u|,|v|) 重量解解析の機械確認・EKR 脊柱
   （Bron-Kerbosch で (n−1)-clique = star を完全）・対角 S_m ⊆ Aut
   （全 σ × 基底語）・非対角列毎置換の排除標本・2-集合作用の忠実性・
   (6,18)/(10,14) の算術ヒストグラム・K3258/K3273/K3255 回帰。

並走注意: 反映前に最新 main を取り直す。1725z の emxen-dim25-heavy
claim とは無衝突。11×11 空盤 UNKNOWN 不変・verdicts 不消費・
check.py/build.py は repo checkout なし運用の慣例開示。

## 結果（CLOSE 時点）

- **出版完了（commit 2a47d592・fetch-back照合 9/9 git blob SHA-1 一致）**:
  K3274-botheven-aut（定理パッケージ）+ kit
  `research/experiments/botheven-aut-1825z-20261225/`（README・
  verify_botheven_complete.py・outputs 2・MANIFEST-sha256）+
  K3258（残 open 解決を反映）+ K3273（open_questions の両側偶部分を
  閉鎖）+ log。
- **検証**: 8 checks ALL PASS・約1秒・stdlib のみ・決定的
  （別 cwd 再実行で log byte-identical・JSON は meta.elapsed_sec 以外
  byte-identical）。(6,8),(6,10),(8,10),(8,12),(6,12) のコード完全列挙
  （dim ≤ 17）・Bron-Kerbosch による (n−1)-clique = star の完全列挙
  （n ≤ 12）・忠実性 S_6/S_8 全数・非対角列毎置換 500 標本の完全排除。
- **判定**: K3258 残 open（両側偶・非正方 m,n ≥ 6）解決・
  非正方分類完成（Aut ≠ S_m×S_n ⟺ min(m,n) = 4）。
  新規確定値: |Aut(E_6×E_8)| = 29,030,400・(6,10) = 2,612,736,000・
  (8,10) = 146,313,216,000・(8,12) = 19,402,492,800・
  (6,12) = 2,905,943,040。tie ケースも列重量プロファイルで閉鎖。
- **残 open（K3274 open_questions に記録）**: 正方 m=4
  （Aut(E_4×E_4) の完全決定）・奇 n ≥ 7 の単一類・full-cycle 計数の
  一般則。
