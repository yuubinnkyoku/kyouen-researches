# 2026-12-07 高速レーン: K_2D(8,14) ≥ 21 witness・k=22 列挙開始・(6,13) K1784 再現

## セッション概要

06:10Z セッション（compaction 後の再開）。主題: a=8 列 (8,14) の決定と
(8,17) k=24 witness hunt の継続。並走セッション（K1791-K1793 出版）と
driver_note で協調。

## 実施内容と結果

### 1. ツール復旧（compaction 被害の回復）

前セッションの環境リセットで失われた pack_enum4.js・verify_witness.py を
repo の experiment scripts/ から get_file_contents で再取得し、git blob SHA
で byte-exact 検証（pack_enum4.js = 82c7eb2a…・12,942 bytes 一致）。
pack_enum5.js（K1793 セッションが 06:41Z に出版した k=3a−3 3P/PS/E 列挙器）
も取得・検証（blob ab31b8f8…・15,776 bytes 一致）。base64 中継は廃止
（compaction で失われるため。GitHub 直接取得が正道と確定）。

### 2. (8,14) k=21 witness 発見と検証 → K_2D(8,14) ≥ 21

- catalog 生成: quads_8x14.json（gen_catalog --verify PASS・70,518 quads・
  sha256 614905cd…）。
- SA（hunt20_sa.js・240s/seed）: seed 1 = best 2、seed 2 = best 2、
  seed 3 = best 1（すべて found:false）、**seed 4 = found:true**
  （141.1s・905,774 moves・best_score 0）。
- witness `[5,7,8,10,20,21,24,31,34,36,44,62,67,73,83,85,89,102,104,105,107]`
  （box [8,14,1]）。verify_witness.py（Fraction・外心明示）で
  C(21,4)=5985 組 0違反。
- 列構造: 3P 型（x2,x6,x7 が2点・他6列3点・不足和3の分割 {1,1,1}）。
  行 y6 は空行。→ **K_2D(8,14) ∈ [21,24]**（旧下界 20 から更新）。
  **K1794 として出版**。

### 3. 構成的延長探索（すべて陰性・意味のある否定）

出版済み小 witness を 8×14 に埋め込み不足列/行に点を追加する構成:
- (7,14) k20 + 1点（xoff 0/1 × プール 26 cells）
- (7,13) k19 + 2点（xoff 0/1 × yoff 0/1 × C(pool,2)）
- (6,13) k17 ×3 + 4点、(6,12) k17 + 4点（xoff 0..2 × yoff 0..2 × C(pool,4)）
すべて陰性。k=21 witness は既知構造の延長ではない（K1794 主張4）。
同様の (8,15) k=22 構成（(8,14) k21 witness+1点・(7,14) k20+2点・
全配置）も陰性。

### 4. k=22 (=3a−2) 2P/S 完全列挙の開始（進行中・未完）

- 構成: 2P 16ラン（PAIRS c1<c2, c1+c2≤7）+ S 4ラン（SINGLEC 0..3）。
  各ラン budget 900s・ckpt 15s・resume loop・per-config cap 4h。
- 進捗（環境リセット1回を挟んで resume）: S0 = 5.24B nodes（level 0 の
  2番目の単独点まで・推定全完了 ~30B nodes）、2P:1,2 = 2.75B nodes
  （level 0 ペア2番目まで）。2P 系は S 系より大幅に重いと見込まれ、
  完走は複数セッションにまたぐ見込み。全ラン found:false なら
  K_2D(8,14) ≤ 21 → =21。
- 較正: S0 プローブで 7.7M nodes/s・(7,13) P モードとの整合は
  pack_enum4 の (4,7) 交叉検証（K1791）に依拠。

### 5. (6,13) の独立再現（K1784 との一致・新結果ではない）

(6,13) k=18 T モードを pack_enum4 で実行（223,614,881 nodes・51.4s）した
ところ **K1784 の witness と byte-identical の witness** を発見
（[0,2,11,14,18,28,32,40,45,47,51,54,61,63,64,67,73,77]・Fraction 検査
3,060 組 0違反）。K1784（pack_enum2 による (6,13)=18・m_stab(6)=13）の
独立交叉検証として記録するに留め、新結果としては出版しない
（実行前に README 観測節の (6,13)=18 記載と K1784 を確認し重複を回避）。

### 6. (8,17) k=24 witness hunt（主レーン・継続）

p0 (L0 [0,172)) = 16.1B nodes・p172 ([172,344)) = 18.3B nodes まで到達
（atomic ckpt v2.3・15s毎保存）。k22 決定レーンに計算資源を明け渡すため
両ワーカーを一時停止（ckpt 保存済み・resume 可能）。m_stab(8) ≤ 17 の
検証は次回セッションで再開予定。

## 教訓

- 環境リセットは bash の 300s タイムアウト以外にも Koyeb リモートコマンド
  失敗で起こる。background プロセスは全滅するが knowledge mount 側の
  ckpt は無事。15s ckpt の損失は常に ≤15s 分。
- kill のパターンマッチは自コマンドにマッチしないよう PID 直指定が安全。
- 出版前に必ず既存 K 項目を検索（K1784 重複を回避できた）。
- SA 停滞（best 2,2,1）の直後に seed 4 がヒット: 3 事例目。

## 追記 07:35Z: 構成的延長の完全排除・witness maximality・extend_k23.js

- `scripts/extend_k23.js` を新設計（catalog-free・det[[x²+y²,x,y,1]]=0 の
  直接整数検査・DFS + 増分枝刈り）。検証 5 ゲート ALL-PASS
  （`output/extend_k23_validation.txt`）: 組み込み self-test・独立 4×4
  Laplace 行列式との 281,627 quads 0 不一致・**8×14 全 C(112,4) 7,053,052
  subset と出版 catalog 70,518 quads の完全一致（偽陽性・偽陰性とも 0）**・
  witness 1 点復元の end-to-end テスト（Fraction 0違反）・決定性再実行。
- **開発中に実バグを検出**: dwx マイナーの展開誤り（x·x 項）。
  組み込み self-test は通過したが独立行列式との照合で ~0.9% の quad で
  不一致・7 違反の偽 witness を生成。V2 照合が唯一検出した。
  **lesson: 行列式コードの検証は独立実装との全数/大規模照合が必須で、
  組み込み self-test だけでは不十分。**
- (8,16) k=23・(8,15) k=22 の構成的延長を全 17 出版 witness 基底・
  new/all 両モードで完走（68 組合せ・budget 中断ゼロ）: **全陰性**。
  (8,15) k=22 は K1794 の 2 基底から全基底・全配置へ拡張。
  k=22/23 witness は既存 witness の単純延長ではない。
- **k21 witness は 8×14 で inclusion-maximal**（非 witness 91 セルすべてが
  ≥1 禁止四つ組を完成・最小 2）: この witness への 1 点追加は不可能。
  上界とは独立な構造事実（`output/wit8x14_k21_violation_profile.json`）。


## 次回の課題

1. k=22 2P/S 20ランの完走（S 系4ランが近い・2P 系は要複数セッション）。
   全 found:false → K_2D(8,14)=21 を K1795 として出版。
2. (8,17) p0/p172 の resume（ckpt 16.1B/18.3B nodes）。
3. (8,15) k=22 witness 探し（SA・構成は陰性済み）と k=23 P モード。
4. どちらかの k22 ランが found:true になった場合: K_2D(8,14) ≥ 22 に
   更新し k=23 P モードで上界を詰める。

## エピステミック状態

11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・全 closure
class は全時点 UNKNOWN・verdict 不消費。check.py/build.py 未実行
（sandbox に repo 全体なし・慣例開示）。
