# claim 2026-12-25 1045z: fullcyc-class

- **status: CLOSED**
- session: 2026-12-25 1045z fastlane（同一実行内第2キット）
- kit: research/experiments/fullcyc-class-1045z-20261225/
- K item: K3259-fullcyc-class

## claim

K3258 の open「full-cycle 計数 = |Aut|/N 観測の一般則化」を解決する
群論補題パッケージ FULL-CYC-CLASS を出版する。

主要な結果:

1. **FULL-CYC-CLASS（全称・初等群論）**: G を N 点上の置換群・
   c ∈ G を full N-cycle とすると
   (1) C_G(c) = ⟨c⟩（位数 N）・
   (2) c の G-共役類は |G|/N 個の相異なる full N-cycle を含み
   **#full(G) ≥ |G|/N** が常に成立・
   (3) **#full(G) = |G|/N ⟺ full N-cycle は単一共役類**。
2. **K3258 観測の正体**: 「cyclic 積コードで #full = |Aut|/N」は
   単一共役類性の現れ。一般には成り立たないことを反例で確定:
   C_6 正則（φ(6) = 2 > 1 = |G|/N・等号不成立）・C_8（4 > 1）・
   D_6（2 = 2・等号成立・単一類の対照例）・A_4（full cycle なし・
   前提不成立）。
3. **積コードへの適用**: grid 群 S_m×S_n の #full = (m−1)!(n−1)!
   = |G|/(mn)（K3253 GRID-CYC と同一視・単一類の別表現）。
   leak 例外 (3,4) の 192 個の full 12-cycle は Aut 内で
   単一共役類（機械: 共役閉包 192 集合一致・中心化群 = ⟨c⟩）。
   (5,4) は DFS 等号 36864 = 737280/20 から補題 (3) で
   単一類を導出（機械直接列挙は |Aut| = 737280 で実施せず・
   導出であることを明記）。
4. **下界の実用性**: 「Aut が full N-cycle を含む ⟹
   #full ≥ |Aut|/N」は cyclic 判定・位数解析に使える一般下界。

検証: 単一ファイル検証器（stdlib のみ・決定的・約 10-13 秒・
byte-identical 再実行 2 回・meta.elapsed_sec 以外）が
8 checks ALL PASS:
- (3,4) stab 2304 健全性（K3258 E34-RM と同一構成）。
- 中心化群 = ⟨c⟩（位数 12・集合一致）。
- (3,4) 単一類（192 集合完全一致）。
- grid 計数公式 5 対（(3,4),(3,5),(3,7),(3,8),(5,6)）。
- grid 単一類 3 対（共役閉包一致）。
- 反例 4 群（C_6・C_8・D_6・A_4）。
- 下界 #full ≥ |G|/N が full cycle を含む全検査群で成立。
- K3258 DFS 値回帰 3 ケース（(3,4) 2304/192・(5,4) 737280/36864・
  (3,5) 720/48）。

## 運用上の開示

- 11×11 空盤の勝敗 UNKNOWN は不変。verdicts は不消費。
- check.py / build.py は未実施（repo checkout を伴わない運用・慣例開示）。
- branch/PR は作らず main に直接反映（repo 方針）。
- (5,4) の単一類は導出（DFS 等号 + 補題）であり機械直接確認ではない
  ことを README・K item に明記。
- K番号 K3259 は出版時点の最新 main で空き確認。

## CLOSE

- 出版コミット: a525b78e（7ファイル・1コミット・main）。
- fetch-back 照合: 7/7 byte-exact（remote 取得内容 == local 生テキスト）。
- 検証: ALL PASS・8 checks・決定的（byte-identical 再実行 2 回・
  meta.elapsed_sec 以外）・stdlibのみ・約10-13秒。
- K番号 K3259 は出版時点の最新 main で空き確認
  （items/claim/experiment/log の4パスとも取得 404）。
- 同一実行内で K3258（aut-emxn-odd）に続く第2キット。
  並走 n11 長期レーンとのパス・K番号衝突なし。