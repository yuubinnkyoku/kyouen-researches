# N11 TSMI-TWOFOLD kit (K2418, long lane 1915z, 2026-12-15)

K2417 次課題 (a) の決着キット（出版 OOS 順序の fold 安定
性）。出版 K2417 kit（xc_twocv.py・sha256 bc788d39…）を
verbatim 再利用し、part X（X1〜X3）のみを追加する
（part O〜W は全 pin を同 run で再現）。開示済みの追加
は 2 点: part T per-pair record への a-priori フィール
ド rec[12] = pos_idx（既存 index 0..11 は不変・全出版
pin は不変）と part X 本体。

## 設計（part X・TWOFOLD）

- **X1**: 出版 W4 固定順序曲線の per-fold 分解（5 fold
  × 13 size）。fold 行の総和 == 出版曲線を機械検証。
- **X2**: K-fold 掃引。fold = pos_idx % K（K ∈ {3, 5,
  7, 10}）で (dm2,d2,wk) fold 表を再構築し、出版順序
  固定 OOS 曲線を再計算。K=5 の再構築は出版 fold 表と
  要素一致（全 key・全ベクトル）かつ出版 W4 曲線に
  要素一致（強い二重検証）。empty cells は K=5 で
  59（W1 の empty_train_groups と一致 pin）。
- **X3**: leave-two-out（test = 2 fold・train = 3 fold・
  10 分割）。per-key pick が分割ごとに変わるため合計
  は per-pair scale の倍数にならない（開発中の
  divisibility 仮定は誤りと判明・即修正）ので per-split
  曲線を個別報告し順位統計を集計。per-split floor
  （key-level hindsight）との比較と floor 総和 ≥ 4×
  全 floor を検証。

## 主結果

1. **「13 変種全実装は OOS 下で決して最適でない」は
   fold 数に頑健**: K=3/5/7/10 の全てで OOS 曲線の最小
   は size 13 に来ない。argmin size は K=3: 5
   （500,099）・K=5: 5（499,111）・K=7: 9（500,342）・
   K=10: 5（499,520）。size 13 の値は K=3: 500,884・
   K=5: 499,847・K=7: 500,437・K=10: 499,567。
2. **size 5 prefix が all13 を下回るのは K=3/5/10 で
   成立、K=7 で逆転**（K2417 見出しの分割依存性を
   定量）: K=7 では size 9（500,342）が最小で、all13
   （500,437）< size 5（500,481）< size 4（501,420）。
   最適 size の特定値（5 vs 9）は分割依存だが、
   「中間サイズ（4〜9）が両極端に勝る」は全 K で
   成立。
3. **X1: size 5 の優位は単一 fold の人工ではない**:
   per-fold の size5−size13 差は [−192, −21, −360,
   −31, −132] と全 5 fold が負（fold 3 の −360 が
   最大寄与）。
4. **X3: train 3 fold の L2O では順序が不安定化**:
   argmin size は 10 分割で [13, 3, 5, 9, 5, 3, 3, 4,
   3, 5] と 3〜13 に散らばる。ただし size 5 < all13 は
   8/10 分割・size 5 < size 4 は 8/10・size 2 < all13 は
   0/10（2 変種表は train 3 fold では all13 に劣る）。
   train データが減ると表のサイズ選択の信頼性が
   下がる=実装側は fold 数を増やした測定（K=5〜10）を
   根拠にすべき。
5. **X2 の表再構築検証**: K=5 の fold 表は出版
  u_fold_tabs["wk"] と完全一致（全 key・全 13 vector）・
  merged 表も全 K で出版表と一致・empty cells は
  K=3: 61・K=5: 59（W1 と一致）・K=7: 51・K=10: 54。

## 検証層

- K2417 kit の全 pin を同 run で再現（part O〜W・
  XCTWOCV_OK 相当の全 check）+ K2417 出版値 hard pin:
  W4 曲線 13 要素すべて（[523462, 502455, 500520,
  499734, 499111, 499432, 499866, 499861, 499726,
  499748, 499815, 499862, 499847]）・W3 曲線・
  record arity 13・fold 整合（rec[0] == rec[12] % 5）。
- part X 固有: X1 fold 行総和 == 出版 W4 曲線・X2 K=5
  表再構築 == 出版 fold 表（要素一致）・X2 merged 表 ==
  出版表（全 K）・X2 K=5 曲線 == 出版 W4 曲線・empty
  cells K=5 == 59・X2 曲線 >= 全 floor（全 K・全
  size）・X3 split 数 10・X3 曲線 >= per-split floor・
  X3 floor 総和 >= 4×440,234。
- XCFOLD_OK checks=5,283,126 failures=0・3 回
  byte-identical（run log sha256 5f4b8d8a…・JSON
  sha256 afac858d…・stderr 空・~31s/run・stdlib のみ・
  float 不使用・決定論的 LCG）。
- 開発中バグ 2 件（checks で即検出・誤 PASS なし・
  item に開示）: (a) X3 の divisibility 仮定（per-key
  pick が分割ごとに変わるため合計は 4 の倍数になら
  ない）→ per-split 曲線報告へ修正。(b) X3 の floor
  pin が全 census 規準（per-split 曲線は 2 fold 分の
  ペアのみ被覆）→ per-split floor 比較へ修正。

## エピステミック状態

全測定は K2370〜K2417 と同一 229 合成 census（固定
LCG・568,836 ペア・126,518 未解決・NONE 28,682）の
証明会計。CV は同一 census 内の位置分割（fold =
pos_idx % K・a-priori 開示）での転移測定であり、実
df-pn 局面への外挿は別課題（K2416(c)/K2417(b) と統
合・mount 必須）。表・チェーンは sound な walk 順序の
費用選択で soundness に影響しない。census fit で普遍
定数ではない。**11×11 空盤は UNKNOWN（不変）**・
verdicts 不消費・check.py/build.py 未実行（repo
checkout なし・慣例開示）・mount 不可（scheduled task
実行）。
