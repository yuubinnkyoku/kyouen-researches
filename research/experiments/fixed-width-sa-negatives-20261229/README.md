# 固定幅 witness の SA 探索 — (6,23,7)・(4,24,5) honest negatives と壁の較正 (2026-12-29 高速レーン)

乱数初期化シミュレーテッドアニーリング (SA) による行欠損極大安全配置
(witness) 探索エンジンと、2つの前線 (6×23 q=7・4×24 q=5) での
honest negatives・較正・構造観察のキット。
**本キットはいかなる不在主張もしない** (SA は有限ヒューリスティック)。

## 位置づけ

- **(6,7) 前線 6×23**: M_{6,7} ∈ [23, 259] (K0806 下界/K3252 上界)。
  6×22 witness (K0810, 35石 rows [6,6,5,6,6,6]) の右シフト移植は
  E=1 (未遮断セル (0,2) ちょうど1点)。
- **(4,5) 前線 4×24**: witness 帯 m=5..20 (K0833)・witness-free {21,22,23}
  (K0857/K1197/K2528)・よって M_{4,5} = 21 または ≥ 25。
  4×24 class-split 掃引は
  [2026-11-27 単一オーナー宣言](../../log/2026-11-27-four-row-q5-m24-frontier-single-owner-note.md)
  済み (59 records・2026-11-27 以降 stall・c0k3p0/c0k3p1 INDET)。
  **本キットは同掃引と異なる手法 (SA) であり、掃引キットのファイルには
  一切触れていない。**

## 器材 (scripts/)

- `engine.js`: 整数円 (A,B,C,D)・直線 (a,b,c) 正規化キーによる w×m 盤の
  ≥q 点曲線 census。全算術厳密 (2^53 未満)。
- `sa.js`: 増分カウンタ SA。Metropolis + 標的修復 (未遮断セルを通る
  q−2 石曲線への石移動) + cross-row moves。エネルギー
  E = 1000×violUnits + unblockedCells、witness ⟺ E=0。
- `verify.py`: **独立検証器** (2系統検証の第2系統)。engine.js と異なる
  代数経路 (外心・半径² の有理数キー (a,b,c,n)・整数 membership テスト・
  方向簡約直線キー)。safety・maximality・行分布・未遮断セルを再計算。
- `surgery.js`: r手編集 (r石除去+r石追加・石数保存) の完全列挙。
  bitset eval。
- `stretch.js`: witness の列順序保存単射 C(m,m0) 全列挙 (任意の
  ブロック分割・ギャップを含む)。
- `ctrl67.js` / `repro.js` / `repro67.js`: 陽性対照と決定論的再現。

## 較正 (すべて本キットの script で再実行・output/ に記録)

1. **census アンカー**: (6,22,7)=322・(6,23,7)=346・(4,20,5)=491・
   (4,21,5)=542・(4,24,5)=725 曲線 — 出版値と一致
   (K0833 の sat2.js (4,21,5)=542・(4,20,5)=491 を含む)。
2. **Python 独立検証**: 出版 6×22 witness PASS (E=0)・出版 4×20 witness
   PASS・6×23 右シフト移植 E=1 未遮断 [(0,2)]・4×21 両埋め込み E=1
   [(20,0)]/[(0,0)] (出版の「1セルのみ未遮断」と一致)。
3. **SA 陽性対照** (witness が存在する幅での再発見):
   6×22 q=7 を乱数から 30.8s/30M step で再発見 (2系統検証 PASS)。
   4×20 q=5 を 12.7s で再発見。4×19/18/17/16 も再発見・2系統検証 PASS
   (出版 witness 帯 m=5..20 の独立再現)。
4. **決定論的再現** (環境リセット前後): 4×24 r0 seed=70001 chain が
   bestE=2・lastBest=13,168,961 で bit-exact 再現・同一 config A に収束。
   stretch ヒストグラムも bit-exact。6×23 r2 seed=30001 chain も再現
   (repro67.log)。
5. **stretch 陰性較正**: 証明済み witness-free 幅への stretch
   (4×20→21/22/23) は minE=1/2/3 ≥ 1 で整合 (E=0 が出れば出版反例)。

## 結果 (honest negatives — 不在主張ではない)

1. **(6,23,7) SA**: モード循環 (欠損行 r2/r0/r1・移植 tp/tp0・2欠損 dd・
   各 150M step) で完了 4 chain + 途中終了 2 chain・**すべて bestE=1**。
   within-row のみの旧 2 chain も bestE=1。E=1 壁は 5×23 q=6
   (5.6億 step・K0852 周辺) と同型。
2. **(6,23,7) surgery**: 右シフト移植 (E=1) からの r=1/r=2 完全列挙
   3,605 + 3,125,535 = 3,129,140 編集・0 witness (bestE 1/2)。
   6×22 出版 witness (E=0) への同一操作は bestE=1 で健全性確認。
3. **(6,23,7) stretch**: 6×22 出版 witness からの列順序保存単射 23 map
   全列挙・minE=1・0 witness (extend6b 掃引と整合)。
4. **(4,24,5) SA**: 8 chain × 50M step (欠損行 r0..r3・移植 tp0..tp3・
   2欠損 dd)・**すべて bestE=2**。移植単体は E=4。
5. **(4,24,5) アトラクター構造**: 全 chain が未遮断セル
   {(1,def),(19,def)} (欠損行の列1・19) に収束。5 distinct config
   (主アトラクター config A・その V 像・1石差変種 2つ)。
   config A: rows [4,4,4,3]・欠損行石 {0,8,18}。
6. **(4,24,5) surgery**: config A からの r=1/2/3 完全列挙
   1,215 + 340,200 + 38,820,600 = 39,161,015 編集・0 witness
   (bestE 2/3/3)。
7. **(4,24,5) stretch**: 出版 4×20 witness + SA 再発見 4×19/18/17/16
   witness からの C(24,m0) 全単射 10,626+42,504+134,596+346,104+735,471
   = 1,269,301 map・minE=4・0 witness。
8. **SA 壁の較正 (方法論的)**: 証明済み witness-free 幅の壁は
   4×21: E=1・4×22: E=1・4×23: E=2 (各 4 chain × 20M step)。
   **4×24 の壁 E=2 は証明済み witness-free の 4×23 と区別できない** —
   SA 壁の高さは witness-free の証明にも witness 存在の証拠にもならない。
9. **交叉シグナル**: config A の V 像は class {0}・k=3・minpos=0
   (バケット c0k3p0) に属する — m24 class-split 掃引の INDET 抵抗
   バケット c0k3p0/c0k3p1 と同じ欠損クラス。SA の到達圏と kissat の
   抵抗バケットが同一クラスに集中している (観察・帰結ではない)。

## Not claimed

- 4×24・6×23 の witness 不在は主張しない。
- 11×11・verdict は全時点 UNKNOWN・不消費。
- m24 class-split 掃引 (単一オーナー) への干渉なし。
- pre-reset に較正済みだった CAPS 計数クラス除外表
  (較正 8/8・(6,7)@23 43/923 死滅など) はスクリプト消失のため
  本キットには含めない (セッションログ参照・未出版)。

## 次課題

- 6×23: E=1 壁の未遮断セル位置の分布分析・pruned r=3 surgery。
- 4×24: m24 掃引レーンの x2 分割決着後の突き合わせ
  (SA E=2 圧が c0k3p0/p1 に集中する観察の一般化)。
- SA 壁較正の拡張: (5,5) 5×28 (前線) vs 証明済み幅での壁プロファイル。

