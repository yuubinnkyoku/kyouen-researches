# 2026-12-07 円窓種類数 Layer 3 有界母集団測定（K1828）

## 経緯

- 前回セッション（19:15-19:17Z、K1825 出版直後）が Layer 3 の最初の有界母集団仕様
  （Python 主系 kinds_population_stats.py・Q=8・R2=100・m∈{4,6}・n=2..6）を
  work/k0232/pub/ にステージしたが、driver note 未記録のままセッション途切れ。
- 本セッション（19:48Z開始）が現物を引き取り、検証・拡張・出版した。
  並行して a=8 列挙レーン t815k22（S0）・t813k21（3P_0_1_4）を ckpt から再始動
  （環境リセットで2度死亡・再launch。本作業はすべて nice でレーン優先）。

## 本セッションの作業

1. **決定性検証**: 主系 Python 再実行 → 出力3ファイル（JSON・TSV×2）とも byte-identical。
2. **バグ発見・修正（正直開示）**: ステージ済み版の round4 交差検査は中心・r² を
   文字列キーで照合しており（"5" vs "5/1"）、出版13円中1円しか検査していなかった。
   Fraction 正規化キーに修正 → 母集団内6円（m∈{4,6}）の 26 (円,窓) 対を全件検査、
   0 不一致。修正が影響したのは cross_check_round4 節のみ（旧版との diff で確認）。
3. **独立実装（JS）**: 数学的仕様のみから再実装。集計71項目一致に加え
   per-circle 全数比較（TSV 2167円×5窓=10,835値）を追加し、計 10,906 比較 0 不一致。
   JS も再実行 byte-identical。
4. **拡張（本セッションの新規測定）**:
   - 窓範囲 n=2..6 → **n=2..32**。逆転率軌跡の全体像（ピーク→単調減衰→消滅）を取得。
   - m ∈ {2, 8} を追加（両クラス非空の残り2つ）。
   - 組ごとの逆転 onset 分布・per-lo-circle 内訳・M_n 分解・lo 穴ヒストグラム。
   - **K0299 機械検証**（hi 17,248円×31窓=534,688対、違反0）。
   - 最大スパン測定（hi 全 m で 20）→ 消滅 n≥20 が K0299 の系であることを確認。
5. **主結果**: 逆転は多数派（m=8 で 84.8% の組がどこかで逆転）だが n ≤ 19 に局限され、
   n ≥ 20 で全滅・持続。m=4 はクラス平均でも n=2..4 は lo > hi。
   詳細は K1828 と実験 README 参照。

## 出版

- 実験 `research/experiments/circle-window-kinds-population-20261207/`
  （README・scripts 2・output 4・MANIFEST-sha256）
- K1828 item（kind: computation, status: computed）
- K0232 への Layer 3 セクション追記（status は scope-unclear 維持）
- K番号: K1827 は push 直前の再確認で並走セッション（W(3,q) census、20:10Z）に
  取得済みだったため K1828 を使用（search_code で空番確認済み・push時再確認）。

## 教訓

- 交差検査のキー照合は表現に依存しない正規化（Fraction 等）で行う。
  文字列一致は「検査したつもりが大部分を黙ってスキップ」する。
  （fail-closed でも、検査対象の選択が壊れていれば意味がない。）
- mount 上での find・広域 grep はレーン稼働中に実行しない（本セッションでも
  1回 timeout→環境リセット→ランナー死亡を起こした。再launchで復旧）。

## エピステミック状態

標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・全 closure class は
全時点 UNKNOWN・verdict 不消費。K1828 は宣言有限母集団の全数計算で全称定理ではない。
check.py/build.py 未実行（repo全体未取得・慣例開示）。パソコン到達不可（scheduled task 実行）。
作業dir `/home/user/knowledge/kyouen-research/_dimcirc7-mstab7/work/k0232/`（pub/ が出版原型）。
