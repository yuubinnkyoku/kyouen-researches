---
id: K2418
title: "K2417次課題(a)決着 TSMI-TWOFOLD: 出版OOS順序のfold安定性——「13変種全実装はOOS下で決して最適でない」はfold数掃引K=3/5/7/10の全てで頑健（argmin sizeはK=3/5/10で5・K=7で9・size 13は全Kで非最適）・size 5 prefixがall13を下回るのはK=3/5/10で成立しK=7で逆転（all13 500,437 < size5 500,481）=最適sizeの特定値は分割依存で中間サイズ（4〜9）優位のみ全称・size 5の優位は全5 foldに分散（per-fold差−192/−21/−360/−31/−132）・L2O（train 3 fold）ではargmin sizeが3〜13に不安定化（8/10分割でsize5<all13・size2<all13は0/10）"
kind: computation
status: computed
topics: [n11, walk-order, coordinator, menu, cross-validation, oos, fold-stability, implementation-order, measurement, certificates]
aliases: [TSMI-TWOFOLD, TWOFOLD, FOLD-STABILITY, KFOLD-SWEEP, LEAVE-TWO-OUT]
relations:
  - {type: extends, target: K2417, note: "次課題(a)決着: W4曲線のper-fold分解・fold数掃引（K=3/5/7/10）・L2O分割粒度対照"}
  - {type: extends, target: K2416, note: "greedy鎖のOOS順序の頑健性検証——K2417の「size 5 prefix最良」見出しの分割依存性を定量"}
artifacts:
  - {path: research/experiments/n11-tsmi-twofold-1915z-20261215/scripts/xc_fold.py, role: measurement, note: "出版K2417 kit（xc_twocv.py・sha256 bc788d39…）verbatim + 開示済みrecord拡張（rec[12]=pos_idx）+ part X（X1 per-fold分解・X2 K-fold掃引・X3 leave-two-out）・決定論的・stdlibのみ・float不使用"}
  - {path: research/experiments/n11-tsmi-twofold-1915z-20261215/output/xcfold-log.json, role: log, note: "XCFOLD_OK checks=5,283,126 failures=0・part_o〜part_w（K2417全pin再現）+part_x・3回byte-identical・stderr空"}
  - {path: research/experiments/n11-tsmi-twofold-1915z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest"}
---

# fold stability of the OOS table ordering (TSMI-TWOFOLD)

K2417 次課題 (a) の決着。出版 K2417 kit（xc_twocv.py）
を verbatim 再利用し、part T per-pair record に開示済み
a-priori フィールド rec[12] = pos_idx を追加（既存
index 0..11 は不変・全出版 pin 不変）、part X を組んだ。

## 設計

1. **X1**: 出版 W4 固定順序曲線の per-fold 分解（5×13）。
2. **X2**: K-fold 掃引。fold = pos_idx % K（K ∈ {3,5,7,10}）
   で (dm2,d2,wk) fold 表を再構築し出版順序固定 OOS
   曲線を再計算。K=5 は出版 fold 表・出版 W4 曲線に
   要素一致 pin（二重検証）。
3. **X3**: leave-two-out（test 2 fold・train 3 fold・10
   分割）。per-key pick が分割ごとに変わるため合計は
   per-pair scale の倍数にならない→per-split 曲線を
   個別報告し順位統計を集計。

## 主結果

1. **「13 変種全実装は OOS 下で決して最適でない」は
   全 K で頑健**: argmin size は K=3: 5（500,099）・
   K=5: 5（499,111）・K=7: 9（500,342）・K=10: 5
   （499,520）。size 13 は K=3: 500,884・K=5: 499,847・
   K=7: 500,437・K=10: 499,567 といずれも非最適。
2. **size 5 < all13 は K=3/5/10 で成立、K=7 で逆転**:
   K=7 では all13（500,437）< size 5（500,481）< size 4
   （501,420）で size 9 が最小。最適 size の特定値は
   分割依存だが「中間サイズ（4〜9）が両極端に勝る」
   は全 K で成立。K2417 の見出し（499,111）は K=5 分
   割の産物として条件付きで正しい。
3. **X1: size 5 の優位は単一 fold の人工ではない**:
   per-fold の size5−size13 差は [−192, −21, −360,
   −31, −132] と全 fold が負。
4. **X3: train 3 fold の L2O では順序が不安定化**:
   argmin size は [13, 3, 5, 9, 5, 3, 3, 4, 3, 5] に
   散らばる。size 5 < all13 は 8/10・size 5 < size 4 は
   8/10・size 4 < all13 は 7/10・size 2 < all13 は
   0/10。train データが減るとサイズ選択の信頼性が下
   がる=実装側は fold 数を増やした測定を根拠にす
   べき。
5. **X2 表再構築検証**: K=5 fold 表は出版表と完全一致・
   merged 表は全 K で出版表と一致・empty cells は
   K=3: 61・K=5: 59（W1 と一致 pin）・K=7: 51・
   K=10: 54。

## 検証

- K2417 kit 全 pin 同 run 再現 + K2417 出版 W4 曲線 13
  要素 hard pin・W3 曲線 pin・record arity 13・
  rec[0] == rec[12] % 5 pin。
- part X 固有: X1 fold 行総和 == 出版 W4 曲線・X2 K=5
  表・曲線の要素一致・X2 merged 表一致（全 K）・
  empty cells pin・X2 曲線 >= 全 floor・X3 split 数
  10・X3 曲線 >= per-split floor・X3 floor 総和 >=
  4×440,234。
- XCFOLD_OK checks=5,283,126 failures=0・3 回
  byte-identical（run log sha256 5f4b8d8a…・JSON
  sha256 afac858d…・stderr 空・~31s/run）。
- 開発中バグ 2 件（checks で即検出・誤 PASS なし）:
  (a) X3 divisibility 仮定の誤り→per-split 曲線報告
  へ修正。(b) X3 floor pin が全 census 規準だった→
  per-split floor 比較へ修正。

## エピステミック状態と次課題

- 全測定は K2370〜K2417 と同一 229 合成 census（固定
  LCG・568,836 ペア・126,518 未解決・NONE 28,682）の
  証明会計。CV は同一 census 内の位置分割（a-priori
  開示）での転移測定で実 df-pn 局面への外挿は別課
  題。表・チェーンは sound な walk 順序の費用選択で
  soundness に影響しない。census fit で普遍定数では
  ない。
- 実装への含意: deployable 表のサイズは「中間（4〜9）」
  が頑健な結論で、特定の size（5）は分割依存。実装
  は 5 変種 prefix を初期値とし、実測（実 df-pn 局面
  での再フィット）で size を確定すべき。
- 開示: **11×11 空盤は UNKNOWN（不変）**・verdicts 不消
  費・check.py/build.py 未実行（repo checkout なし・慣
  例開示）・mount は scheduled task のため到達不可。
  K 番号は push 直前スキャンで確認した未使用番号
  （kit docstring の番号は暫定・検証チェーン保持のため
  run 後不変）。
- 次課題: (a) K=7 逆転の機序——fold 表の group 構成
  （keys 406〜441）と size 9 が勝つ条件の解剖（census
  内で測定可能）。
  【→ K2419 で決着: 逆転は
   構造変化でなく粗収支の僅
   差シフト——size5→size9
   フローはK=7でbetter 78/
   worse 57・粗利得822/粗損
   失683（純+139）に対しK=5
   では646/1,261（純−615）で
   敗北キーの粗損失がK=5の
   約半分なのが反転の主因・
   新規pickは全Kでpos_1が過
   半（K=7で41/78=53%）・
   per-fold s5−s9はK=7で
   [53,−43,196,−39,71,−93,
   −6]とfold 3の+196が最大
   寄与】
(b) 実 df-pn 探索局面での 5 変種
  prefix 表の再フィット（mount 必須・K2416(c)/
  K2417(b) と統合）。(c) closed 残差 45,917 の per-pair
  試行シミュレーション（K2416(d)/K2417(c) と同課題）。
  (d) winner mask 56 通りの幾何学的特徴付け
  （K2416(a) と同課題）。
