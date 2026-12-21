# 2026-12-21 epminus-confine 0100z (fast lane s11)

## 前半: 2350z セッションの push 修復と完了

1. **push 2（K2752）の成否確認**: list_commits で K2752 へのコミットは無く
   （前回の run_typescript は MemoryLimitError で未実行だった）、リモートは
   無傷と確認。file_system.read_file 経由でローカルファイルを sandbox 内から
   直接読んで push する方式に切り替え（base64 手写しゼロ）・fetch-back 完全一致。
2. **push 1 の破損発見**: FNV-64 hash 比較で実験キット 4 ファイル全てが
   破損・旧版だった（PROOF.md は末尾がゴミ・bandneg.js は旧版 627 文字差・
   README は1文字化（は→・）・results は数字1つ欠落）。ローカルの bandneg.js を
   再実行して出力 byte 一致を確認した上で全ファイル再 push・fetch-back 完全一致。
   **教訓の確定: 長い base64 の手写しは不可。push 後の fetch-back hash 比較は必須。**
3. claim（2350z）を CLOSED・結果セクション追記（DECOMP 訂正・PIVOT 撤回を明記）。
   K2750 に追補（band OPEN クローズ・flicker クローズ・artifact 追記）・
   K2749 に追補⑩（flicker 完全特徴化・両窓全称昇格）・K2750 の残り [OPEN] マーカー修正。

## 後半: epminus-confine（K2749 未解決 (b) への新しい角度・K2753）

K2749 追補⑤の積形式を積和公式で変形すると両窓端が単一余弦に落ちることを発見:

- (A) h_lo/√2 = cos(2ru−π/4) − cos(2u−π/4) − 2sin((j+2)u+π/4)sin((2j+1)u/2)
- (B) h_hi/√2 = cos(rw−π/4) − cos(w−π/4) − 2sin((j+2)w/2+π/4)sin(jw/2)

（最初 (A) の √2 係数を落とすミス→直接導出で修正・機械 1.11e-15。）

**PHASE-EXACT**: 条件付き ⟺ cos(2ru−π/4) < T_lo ∧ cos(rw−π/4) > T_hi
（T_lo, T_hi は r 非依存・census 489544 eval 不一致 0）。F_j の ep− 条件付きの
全体が2つの閾値（√2/2+O(j/k)・T_lo > T_hi ~ √2π/(8k)）で決まる。
sliver 幅はメンバー単位 → 1/2（各遷移線に高々1本）で「右腕は c=j+3 ちょうど」
（K2749 追補⑧）の機構が第一原理から導けた。

**LEFT-GATE**（1行全称証明）: T_hi − cos((j+1)w−π/4) = 2√2sin(jw/2)sin((j+2)w/2)
> 0 (j ≥ 1) ⟹ r ≤ j+1 全メンバーで h_hi < 0。s ≤ 1 の ep− 非条件のクリーン
レンジなし再導出。j=0 は右辺 ≡ 0 で退化 flicker h_hi(1) ≡ 0 がちょうど再現。

**大 k 符号構造法則** [COMPUTED]: h_lo<0 ⟺ r ≤ j+1 ∨ c ≤ j+1・
h_hi>0 ⟺ r ≥ j+2 ∧ c ≥ j+3 が k ∈ (k_death(j), 1000]・j=0..12 の全 k と
k ∈ {10⁴..10⁶}・j=0..6 で完全成立 ⟹ 死後条件付きゼロ。**(b) の有限検証を
j=3,5・k≤300 から j=0..12・k≤1000 に拡張**（構造的原因つき）。

**閉じ込め census**（j=0..30・k≤600）: 左 s ≤ 2j+5（s_max = j+3+round(j/5) が
一致）・右 c ≤ 3j+5（c_max = 2j+3+⌊(j−1)/5⌋ が j=1..30 で正確一致）。
非コアの最後は s=3 の死（k_death(j,3) 漸近 ±1.5・j=2..21）。j=26..28 では
s=3 の ep− interval 開始が > 600 に遅い（k_off(j,3) 増大の初観測）・範囲内
最後は s=4。家族の最後は常に linger。

デバッグ記録: (j,r)=(0,1) の退化（h_hi ≡ 0 の float ノイズ）を census から除外。
初期の法則案（s ≤ j+5・c = j+3 のみ・K2 ≤ 2j+10）は左右混同・j 拡張で破綻し、
実測曲線ベースの誠実な記述に置換。mode[2b] で s=3 anomaly を kd3 漸近の追加
検証に転換。

## 成果

- K2753（PHASE-EXACT・LEFT-GATE・(A)/(B)・status: proved）。
- experiment kit: research/experiments/epminus-confine-0100z-20261221/
  （confine.js・PROOF.md・README.md・outputs・16 OK・違反 0・2 回実行 byte 一致）。
- K2749 に追補⑪（PHASE-EXACT・LEFT-GATE・(b) 拡張・閉じ込め）。
- 2350z の全残作業（K2752・session log・claim/K2750/K2749 反映・fetch-back 検証）完了。

## エピステミック状態

- (A)/(B)・PHASE-EXACT・LEFT-GATE は全称 PROVED（初等変形のみ）。
- 符号構造法則・閉じ込め曲線・K2 一致は有限計算 [COMPUTED]。
- k_death(j,s) 漸近式は K2749 の [ASYMPTOTIC]（本セッションは有限確認の拡張）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。

## 次課題

1. T_lo > T_hi の全称証明（有理数評価・BAND-NEG 流）。
2. 符号構造法則の k ≥ K(j) 全称証明（LEFT-GATE で左端 h_hi 側は全称カバー済み）。
   linger 死・腕死の順序（K2751）と揃えば (b) 全称クローズ。
3. k_off(j,s) の増大の定式化（K2748 k_last 接続）。
4. c_max(j) = 2j+3+⌊(j−1)/5⌋ の導出。
