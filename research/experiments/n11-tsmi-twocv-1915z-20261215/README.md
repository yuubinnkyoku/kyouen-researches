# N11 TSMI-TWOCV kit (K2417, long lane 1915z, 2026-12-15)

K2416 次課題 (b) の決着キット（2 変種表 {tsmxm,
tsmixc_pos_2} の CV 測定・OOS 下での変種追加の過適合
測定・実装順序の fold 安定性）。出版 K2416 kit
（xc_ktie.py・sha256 7d7407c7…）を verbatim 再利用し、
part W のみを追加する（part O〜V は全 pin を同 run で
再現）。

## 設計（part W・TWOCV）

K2414 U1 枠組み（fold = position_index % 5・5 fold・
train 4 fold で表を fit し残り 1 fold で評価）を
(dm2,d2,wk) メニュー表に適用する:

- **W1**: 8 個の部分表（1/2/3/4/13 変種・floor 鎖由来
  の pos_16 系統を含む）の in-sample メニューと
  CV メニューの対。empty_train_groups 59 は全表共通
  （train fold に該当 group が無い——メニュー値は
  tsmxm 単一に fallback）。
- **W2**: 同じ部分表の per-pair floor（hindsight 最小
  費用）と headroom 回収率（全 13 変種 floor 440,234
  との差 83,228 を分母に）。
- **W3**: per-fold train-greedy 順序で 1 変種ずつ追加
  する OOS 曲線（fold 毎に順序を再 fit）。
- **W4**: 出版 in-sample greedy 順序（V3 メニュー鎖）
  を事前固定し per-group 表のみ fold fit する OOS
  曲線。単調性は検証しない（OOS 曲線は非単調になり
  うる——結果: 実際に非単調）。

## 主結果

1. **2 変種表 {tsmxm, tsmixc_pos_2} は OOS でも
   deployable——OOS 利得の 89.0% を回収
   （K2416(b) 決着）**: CV メニュー 502,455（in-sample
   493,333・inflation 9,122）。単一 tsmxm の CV
   523,462 に対する OOS 利得は 21,007 で、13 変種表
   の OOS 利得 23,615 の 89.0%（in-sample 90.5% と
   ほぼ同等）。pos_2 が第 2 変種として正しいことは
   OOS でも維持（pos_16 は CV 511,191 と 8,736 劣
   る）。
2. **OOS 下では変種追加は過適合——4 変種表 CV 499,734
   は 13 変種表 CV 499,847 を 113 上回る**: in-sample
   では 13 変種が最良（490,182 < 491,279）だが CV で
   は順序が逆転する。3 変種 {tsmxm,pos_2,pos_4} は
   CV 500,520。つまり census 内の in-sample 最良表
   は 13 変種だが、deployable な表はそれより小さい。
3. **出版順序 5 変種 prefix {tsmxm, pos_2, pos_4,
   neg_1, neg_16} が OOS 最良 CV 499,111——13 変種
   表を 736 上回る**: W4 固定順序曲線は size 5 で
   最小 499,111 を取り、その後上昇して 499,847 に戻
   る（非単調・size 6 以降の追加は全て悪化）。W4 の
   size 4 値 499,734 は W1 の 4 変種表 CV と一致
   （同一部分表・同一手続きの交差検証）。
4. **実装順序は全 census から事前固定が正しい——
   per-fold 再 fit の greedy は fold 4 で neg_32 を
   誤選択して劣化**: W3（per-fold train-greedy）は
   size 4 で 500,096・size 6 で最小 499,623 に留ま
   り、W4（出版順序固定）の 499,734 / 499,111 に
   いずれも劣る。fold 4 の train-greedy は 4 番目
   に neg_1 でなく neg_32 を選び、その fold の OOS
   を悪化させる。順序の事前固定 + 表のみの fit が
   OOS で最も安定する。
5. **W2 floor 系統の対照**: 2 変種 {tsmxm,pos_2}
   floor 469,776（headroom 回収 64.5%）・3 変種
   {tsmxm,pos_2,pos_4} 465,605（69.5%）・
   {tsmxm,pos_2,pos_16} 458,268（78.3%）・4 変種
   {tsmxm,pos_2,pos_4,neg_1} 463,197（72.4%）・
   floor 鎖系統 {tsmxm,pos_16} 464,068（71.4%）・
   {tsmxm,pos_16,neg_32} 449,854（88.4%）。表価値
   （メニュー）と per-pair 価値（floor）の系統差は
   CV 下でも保存される。

## 検証層

- K2416 kit の全 pin を同 run で再現（part O〜V・
  XCKTIE_OK 相当の全 check）+ 出版値 hard pin:
  (dm2,d2,wk) メニュー 490,182・floor 440,234・
  tsmxm 単一 523,462・2 変種メニュー 493,333・
  greedy 鎖の初期順序（pos_2 → pos_4 → neg_1）。
- part W 固有: W1 の 8 表 in-sample 値は V3 出版値
  と一致 pin・CV 計算の fold 総数・empty_train_
  groups 59 全表共通 pin・W2 floor は部分表内
  per-pair 最小の再計算 pin・W3/W4 の size 1 値
  == 523,462・size 13 値 == all13 CV 499,847・
  W4 order == V3 出版順序 pin・W3 と W4 の size 2/3
  一致（初期 3 変種は全 fold 同一順序）。
- XCTWOCV_OK checks=5,282,918 failures=0・3 回
  byte-identical（run log sha256 25059b89…・JSON
  sha256 8f8ec7d8…・stderr 空・~35s/run・stdlib のみ・
  float 不使用・決定論的 LCG）。

## エピステミック状態

全測定は K2370〜K2416 と同一 229 合成 census（固定
LCG・568,836 ペア・126,518 未解決・NONE 28,682）の
証明会計。CV は同一 census 内の位置分割（fold =
position_index % 5・a-priori 開示）での転移測定で
あり、実 df-pn 局面への外挿は別課題（K2416(c) と
統合・mount 必須）。表・チェーンは sound な walk
順序の費用選択で soundness に影響しない。census fit
で普遍定数ではない。**11×11 空盤は UNKNOWN（不
変）**・verdicts 不消費・check.py/build.py 未実行
（repo checkout なし・慣例開示）・mount 不可
（scheduled task 実行）。
