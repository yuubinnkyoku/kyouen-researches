# 2026-11-28 PG(2,4) size-9 極大safe 3軌道の構造同定 完了log (高速レーン)

## 鎖

- 宣言: `0987787ae3d6465eabdbeebb7d2da72f6363dee1` (`research/log/2026-11-28-pg24-size9-orbit-structure-declaration.md`・宣言時HEAD pin `6ed6109e`・publish-then-execute・単一オーナー)。
- **宣言前scratch開示**: 宣言前に盤構築・全数列挙・軌道分解・STS掃引・構成掃引をscratch実行済み
  (宣言にその旨記載)。宣言後に同一ロジックで fresh 実行し、事前登録 (A)-(D) すべてと一致を確認してから kit を出版した。
- kit + K1382 (仮番号・統合時mainのK番号と衝突したら再採番) + 本log: 単一commit (下記MANIFEST参照)。
- **二重実行**: 宣言後の TS sandbox fresh実行と、出版スクリプト `scripts/verify_pg24_structure.js` の
  native Node 実行 (exit 0・ALL-PASS・~6s) で core 全fieldが一致
  (verification.json の run blockに記録)。
- 実験dir: `research/experiments/pg24-size9-orbit-structure-20261128/`。

## 結果 (事前登録 (A)-(D) すべて PASS)

- (A) size-9 極大safe 11,480 = 3軌道 (10,080/1,120/280・stab 6/54/216・hist 3種)。
  K1372 出版値と較正一致。
- (B) **STS(9)掃引 (C(21,9)=293,930 全数): ちょうど280個 = 280軌道の全体**。
  各集合12 triple・各点ちょうど4 triple・補集合 hist {2:12,4:9}。
  **280軌道 = AG(2,3) 埋め込み** が確定。
- (C) 構成掃引: 13,440候補・E共線3,360 (=3×1,120三角形)・distinct T 11,200
  = 10,080 + 1,120 (二重計数 13,440 − 2·1,120 = 10,080 が軌道サイズと一致)・
  全候補 minimal 2重ブロッキング・10,080軌道の補集合の全体と一致・三角形との重複0。
  **10,080軌道 = P∖(ℓ1∪ℓ2∪E) 型** が確定。
- (D) PG(2,4) の minimal 2重ブロッキング12点は鏡像3型のみ
  (ℓ1∪ℓ2∪E / 三角形 / AG(2,3) 補集合)。line hist は size-9 では完全不変量。

## 教訓

- (a) 16MB memory limit: PGL(3,4) 60,480 全群を permutation 配列で保持すると
  メモリ超過になる。生成元BFS (connectivity) で軌道分解すれば群を保持不要で、
  軌道サイズからの stab は 60,480/size で復元できる (出版軌道サイズとの較正で検証)。
- (b) GF(4) 乗法は log/antilog 表 (w³=1) で実装すると多項式剰余の符号バグ不入。
  盤の design 検査 (21点・21線・線サイズ5・推移性) を fail-closed に。
- (c) get_file_contents の応答は `result.content[].resource.text` (shape が
  READMEとfileで同じ)。1MB超のREADMEは取得不可 (出版カウント較正は
  enumeration.json と mask list の行集計で代替できた)。

## レジューム (着手前に必ず最新main再取得・hourly並走注意)

- (a) 高速レーン次候補: ①PG(2,9) min ∈ [19,26] のギャップ (SATは長期レーン・
  AG(2,3) 埋め込みの PG(2,9) 版 (57点中9点・STS掃引は C(57,9) で不可・構成的探索か)
  は min 26 (3q) との関係で情報価値高い)・②AG(2,3) 埋め込みの一般q条件
  (PG(2,7): 埋め込み存在の探索・PG(2,16) 等)・③PG(2,4) の Grundy (21点・
  3型の構造が枝刈りに使えるか)。いずれも fresh宣言必要。
- (b) 作業tree `/home/user/work/pg24struct/` は環境リセットで消滅し得る
  (kitはmainからMANIFEST shaで再取得可能)。
- (c) 他レーン所有中 (不参入): n11系・closure ladder系・8x29系・W_24/W_22系・REMO系。
- (d) **標準11×11空盤・19 central-reply roots・二石root {60,27}・第三手 {100,108}・
  S2・全closure class は全時点 UNKNOWN・verdict 不消費 (本作業は bookkeeping のみ)。**
