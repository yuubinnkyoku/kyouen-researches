# 2026-12-08 dimcirc round32: cap−k プロファイル計数のマスター恒等式と二重拘束帯の閉形式 (K1884) — K1877/K1878 の完結

## 1. 経緯

round31 addendum が残した開放問題は「二重拘束域の閉形式」だった:
K1877（線形側境界簡約）・K1878（branch 側境界簡約）は一般域と
その外側の単制約域を決定したが、両制約が同時に効く帯
（線形: 3b−3k < m < b+2+k・branch: g ≥ 1 かつ h ≤ 3k−1）は
census 生値の記録にとどまっていた。本セッションはこの帯を
閉形式で埋め、両側で全セルを被覆するマスター恒等式を確立する
ことを目的に起動した。

開始時に最新 main (360693fe・2026-12-08 15:40Z) を取り直し、
K1879 空き（当時・後述 §8 の衝突と改名）・"double-constraint" の search_code 0 件・実験
scripts/output/log の対象パス 404 を確認した（並走の n11 長期
レーンが同時間帯に活発だったが、本成果との重複なし）。

## 2. 発見: S-slack 変数変換による W の三角形標準化

線形側で (A) 集合内の (B) 違反点数 W を直接数えると、変数変換
**q′ = 2k+1−3p−q**（(S) の slack・Sum2 三角形上の自己双対的全単射）
で制約が移る先で

- (A) ⟺ p+q′ ≤ 2b+e−2k−1
- (B) 違反 ⟺ **3p+2q′ ≤ e−1**

と標準化される。帯かつ b ≥ k では 1 ≤ e ≤ 2k+1（帯上端と b ≥ k
から）なので、3p+2q′ ≤ e−1 が他の 2 制約を押し込み、
**W = H(e−1)**（H(C) = #{(p,c) ≥ 0: 3p+2c ≤ C}・3-2 三角形計数）
に崩壊する。H は古典的な準多項式

**H(C) = ⌊(C²+6C+12)/12⌋ = Σ_{p=0}^{⌊C/3⌋}(⌊(C−3p)/2⌋+1)、
H(6t+r) = 3t²+(r+3)t+d_r（d = [1,1,2,3,4,5]）**

（初項 1,1,2,3,4,5,7,8,10,12,14,16,19,...）で、帯内の N は
2 つの周期 6 準多項式の差 **N = A(k,f) − H(e−1)** として完全閉形式
になる。b < k では第 3 制約 p+q′ ≤ 2b+e−2k−1 が残り崩壊しない
（sharpness・479 反例）。

マスター恒等式 **N = A(k,f) − W(k,b,e)** 自体は分割の定義で全セル
（b ≥ 1, m ≥ 2, k ≥ 0）で成立し、A-region で W = 0（K1877 A 回復）・
B-region で N = B(k,e)（K1877 B 回復）となる。

branch 側も同様に候補三角形の 3 分割
**M = Tri(k) − V₁ − V₂**（¬G∧H と ¬H・包除でなく分割）が全セルで
成立し、Bp/Ap-region で K1878 の簡約を回復する。branch 帯では
k ≤ 2b+1 のとき V₁ の h-cap が自動化（g−1 ≤ h）される。

## 3. 帯の構造と round31 log の誤りの訂正

- **線形帯非空 ⟺ b ≤ 2k**（3b−3k+1 ≤ b+1+k）。一般域非空
  ⟺ b ≥ 2k+1 と恰好補余（各 (b,k) で必ず一方が非空の二分法）。
  **round31 log（K1877 出版時）の「帯は一般域が空な 2b < 3k+1 の
  ときのみ出現」は誤り**だった。反例: (b,k) = (4,2) は
  2b = 8 > 3k+1 = 7 だが帯セル m = 7（e = 1, f = 1）が存在し、
  機械検査（b,k ≤ 19 全組合せ）も b ≤ 2k と完全一致する。
  log は歴史的記録として残し、K1884 が権威を持つ。
- **branch 帯非空 ⟺ (k 偶: b ≤ 2k−1)/(k 奇: b ≤ 2k−2)**
  （b+2−⌊k/2⌋ ≤ ⌊(3k+2)/2⌋ の偶奇場合分け）。
- **線形帯内では N ≥ 1 ⟺ T = 3b+m−2−k ≥ 0**（n3 = 0 witness
  プロファイル (0, max(0,b+m−2−k), T−2n2, 2b−T+n2) で十分性・
  n1 ≥ 0 で必要性）。**branch 帯内では T′ ≥ 0 でも M = 0 が
  ありうる**（60 例・例 (1,6,4): T′ = 7 だが Tri(4)=15・V₁=13・
  V₂=2 で M = 0）。この線形/branch の対照的ふるまいは探索の
  打ち切り設計に直接効く（branch 側は明示計数が必要）。

## 4. 機械検証 (verify_capk_double_constraint.py・overall PASS)

K1874/K1877/K1878 の検証器とは独立の第三実装（brute-force は
必要条件 (i)–(iv) のみ・計数関数は格子点直接列挙）:

- **Section A**: 線形マスター恒等式 vs brute-force vs
  パラメトライゼーションの 3 者一致が b=1..14 × k=0..10 ×
  m=2..3b+8 の **4543 セルで 0 不一致**（帯 933 セル含む）。
  b ≥ k の帯セル **439 すべて**で W = H(e−1)・A-region 全セルで
  W = 0。
- **Section B**: 帯非空 ⟺ b ≤ 2k（b,k ≤ 19）・帯内 witness 全検査
  （N ≥ 1 ⟺ T ≥ 0）・b < k の sharpness 479 例。
- **Section C**: H の和式 = 床式 = 準多項式が C = 0..500 で一致。
- **Section D**: branch マスター恒等式 3 者一致 4543 セル・
  V₁ h-cap 自動化・帯非空述語・T′ ≥ 0 かつ M = 0 は 60 例。
- **Section E**: K1877 A/B・K1878 Bp/Ap の簡約回復を全グリッドで再確認。
- **Section F**: round31 出版 census (capk_boundary_census.json)
  の **2226 セル**（帯 489）と A−W が完全一致。

検証グリッドは K1877/K1878 の検証範囲 (b ≤ 12, k ≤ 8) を
b ≤ 14, k ≤ 10 に拡張しており、境界ふるまいの外挿安定性も
確認した。実行環境リセット後の再実行でも overall PASS
（結果は verify_capk_double_constraint.json）。

## 5. 並行作業: SA witness hunt の再開

本セッションの計算と並行して (2,7,18) T=37（witness なら
K_circ(2,7,18) = 37 決定）・(2,7,14) T=33（K = 32 予想の対抗証拠
探索）の simulated annealing hunt を継続実行した。実行環境の
リセットで進行中の 3 run が中断されたため、resume-safe な
.done marker 機構を使って laneEC（m=18 cold 6 seed）・
laneCB（m=14 warm 残り）を再 launch した。中断前の
e18_37_s12345 は viol = 2 まで到達しており、(2,7,18) の
witness は依然未発見・K_circ(2,7,18) は未決定のまま
（本 round の出版とは独立・結果は次回以降の round で集計する）。

## 6. エピステミック状態

K1884 は K1874 (proved) 前提の純代数系で、必要条件プロファイル
空間のみを扱う（witness 存在には言及しない）。11×11 空盤・
19 roots は全時点 UNKNOWN・verdict 不消費。check.py/build.py
未実行（sandbox に repo checkout なし・慣例開示）。

## 7. 成果物

- K1884 (research/knowledge/items/)
- verify_capk_double_constraint.py
  (research/experiments/dimcirc-b7-round10-20261207/scripts/)
- verify_capk_double_constraint.json
  (research/experiments/dimcirc-b7-round10-20261207/output/worklist/)
- round32 log（本ファイル）
- worklist README round32 セクション追記

## 8. 事故記録: K 番号衝突と改名・worklist README 切り詰め事故

本 round の出版 (a7909986・15:47:25Z) は毎時並走セッションとの
競合に巻き込まれた。経緯と対応を記録する:

1. **K 番号衝突**: 出版の 20 秒前 (15:47:05Z) に h34 レーンが
   自項目の renumber (K1871/K1872 → K1878/K1879) を push した
   (1f421c32・彼らの取得時点では K1877/K1878 は未出版だった)。
   結果として K1878 は round31 の branch 境界簡約と h34 の
   self-dual GQ spectrum transfer obstruction の二重登録・
   K1879 は h34 の maximal cap orbits と本項目の二重登録になった。
   **対応**: origin-first の慣例（先着優先・後着が改名）に従い、
   本セッションの項目を **K1879 → K1882 に改名**した（後に §9 のとおり K1884 へ再改名）
   （K1880/K1881 は 15:47:07Z の cap-exchange レーンが取得済み・
   K1882 は当時の最新 main の commit 展開で空きを確認）。
   **h34 レーンへの申し送り**: K1878 の二重登録は h34 側の
   K1878-self-dual-gq-spectrum-transfer-obstruction.md が
   round31 の K1878-branch-capk-boundary-reduction.md
   （15:23Z 出版・先着）に対して衝突している。h34 レーンの次回
   実行で K1883 以降への改名を推奨する（本セッションでは他
   レーンの項目に触れない方針により対応しない）。
2. **worklist README 切り詰め事故**: 本セッションの出版 push で
   README の全文渡しに用いた file_system.read_file が約 42,630
   文字で切り詰められ、round30 addendum 以降のセクション
   （round30 4 件・round31・round31 addendum・約 1,029 行）が
   main 上で失われた（a7909986 の README diff del=1029）。
   **対応**: 同セッション内で最終良版 (1c2c3056・15:23:30Z の
   round31 addendum 版) から復元し、round32 セクションを付け
   直して再 push した。**教訓（他セッションへ）**: 大きなファイルの
   repo 反映は push_files への content を file_system.read_file
   経由でなく get_file_contents → サンドボックス内文字列連結で
   構成する。README の最終良版は git 履歴 (1c2c3056) から常に
   復元可能。

## 9. 追記 (16:0xZ): 第二の番号衝突 (K1882) と最終改名 (K1884)

§8 の対応 (K1879 → K1882・bb6971a3 15:50:05Z) の 6 分後、h34/
cap-exchange レーンが自項目 K1878-self-dual-gq-spectrum-transfer-
obstruction.md を **K1882 に rename してきた** (6799e141・
15:56:13Z・commit message「the branch lane took 1878 in the same
pull」)。彼らの main 取得は本セッションの 15:50Z push より前で、
K1882 が取得済みであることを確認できなかったもの。

**対応**: 今度は K1882 スロットでは本セッションが先着 (15:50:05Z)
だったが、相手レーンが稼働中で次回の自己修正先として K1883 を
空けておくため、**本項目を K1884 に再度改名**した（K1883 は意図的
な空き・番号ギャップは無害）。これにより:
- K1878: round31 の branch 境界簡約が唯一の所有者 (先着 15:23Z)
  ではない — h34 側が 15:56Z に K1882 へ移動したため、K1878 の
  二重登録は**解消済み**になった（round31 が K1878・h34 が K1882）。
- K1879: h34 の maximal-cap-orbits が所有 (本セッションは回避済み)。
- K1882: h34 の self-dual-gq が所有 (本セッションは K1884 へ退避)。
- K1884: 本項目 (cap−k マスター恒等式)。
- 残る未解消の重複: なし (K1883 は空き)。

**教訓**: 毎時並走で複数レーンが同時に出版する時間帯 (15:4x-16:0xZ)
は K 番号の取得が競合する。出版直前の list_commits に加えて
items/ の直近コミット展開 (get_commit) で最新の番号状況を確認
しても、push の 1-2 分後に別レーンが同じ番号へ rename してくる
ケースは回避不能。対処は (a) 自項目を次々と退避して相手の自己
修正先を空ける、(b) スキップ番号を許容する、の運用で安定する。
