# 2026-12-15 long-lane: TSMI-TWOFOLD (1915z)

## 経緯

同セッション前半で K2417（TSMI-TWOCV）を出版・
fetch-back 検証まで完了。本セッション後半は K2417 item
の次課題 (a)（W4 曲線の fold 安定性）を決着するため
K2418（xc_fold.py）を構築・実行・出版した。出版
K2417 kit（xc_twocv.py・sha256 bc788d39…）を verbatim
再利用し、開示済み record 拡張（rec[12] = pos_idx）と
part X（X1〜X3）を追加。

## 本回の成果（K2418）

1. **「13 変種全実装は OOS 下で決して最適でない」は
   fold 数に頑健（K2417(a) の決着）**: K-fold 掃引
   （K ∈ {3,5,7,10}）の全てで OOS 曲線の最小は
   size 13 に来ない。argmin size は K=3: 5
   （500,099）・K=5: 5（499,111）・K=7: 9（500,342）・
   K=10: 5（499,520）。
2. **size 5 < all13 は K=3/5/10 で成立、K=7 で逆転**:
   K=7 では all13（500,437）< size 5（500,481）。最適
   size の特定値は分割依存だが「中間サイズ（4〜9）
   が両極端に勝る」は全 K で成立。K2417 の見出しは
   K=5 分割の産物として条件付きで正しい。
3. **size 5 の優位は全 5 fold に分散**: per-fold の
   size5−size13 差は [−192, −21, −360, −31, −132]。
4. **L2O（train 3 fold）では argmin size が 3〜13 に
   不安定化**: [13, 3, 5, 9, 5, 3, 3, 4, 3, 5]。size 5
   < all13 は 8/10 分割・size 2 < all13 は 0/10。
   train データが減るとサイズ選択の信頼性が下がる。
5. **表再構築の二重検証**: K=5 fold 表は出版
   u_fold_tabs["wk"] と完全一致・K=5 曲線は出版 W4
   曲線に要素一致・empty cells 59 は W1 と一致。

## 検証

- XCFOLD_OK checks=5,283,126 failures=0・3 回
  byte-identical（run log sha256 5f4b8d8a…・JSON
  sha256 afac858d…・stderr 空・~31s/run）。
- K2417 kit 全 pin 同 run 再現 + W4 曲線 13 要素
  hard pin・record arity 13 pin・X2 K=5 表・曲線要素
  一致 pin・X3 floor 総合 >= 4×440,234 pin。
- 開発中バグ 2 件（checks で即検出・誤 PASS なし）:
  X3 divisibility 仮定の誤り→per-split 曲線報告へ修
  正・X3 floor pin の規準誤り→per-split floor 比較
  へ修正。

## 開示

全測定は K2370〜K2417 と同一 229 合成 census の証明会
計。CV は同一 census 内の位置分割（fold =
pos_idx % K・a-priori 開示）での転移測定で実 df-pn
局面への外挿は別課題。census fit で普遍定数ではない。
表・チェーンは sound な walk 順序の費用選択で
soundness に影響しない。**11×11 空盤は UNKNOWN（不
変）**・verdicts 不消費・check.py/build.py 未実行（repo
checkout なし・慣例開示）・mount 不可（scheduled task
実行）。K 番号は push 直前スキャンで確認（kit
docstring の暫定番号は検証チェーン保持のため run 後
不変）。
