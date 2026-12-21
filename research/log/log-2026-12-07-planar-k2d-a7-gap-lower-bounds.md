# 2026-12-07 平面 K_2D a=7 列ギャップ下界（K1805）

## セッション

高速レーン（dimcirc7 系）。(8,14) k=22・(8,16) k=23 の2つの完全列挙ワーカーを
稼働させたままの CPU-light 作業として、a=7 列の未出版ギャップ m=7,8,9 に着手した。
repo 全検索で (7,7)・(7,8)・(7,9) が未出版であることを確認
（m=1..6 は転置で既出版、m=10..16 は K1798/K1796/K1803、m≥16 は K1804）。

## 成果

1. **K_2D(7,7) ≥ 14**・**K_2D(7,8) ≥ 14**（K1805 として出版）。
   - (7,7) witness A: SA（hunt20_sa.js・seed 1・69,064 moves）。
     k=16 2 seeds・k=15 2 seeds が陰性（best_score 7,7,3,3）の後 k=14 で発見。
   - (7,7) witness B: 完全 B&B（planar_capacity_ckpt.js）の in-flight bestSet。
     A と相異なる witness。
   - (7,8) witness: 同 B&B の in-flight bestSet。
   - 3本とも verify_witness.py（Fraction・catalog-free）で C(14,4)=1001 組 0違反。
2. **成長則 m+a−1 の (7,7) での反証**（予測13に対し ≥14）。
   最初の奇数 a 例外。既知の例外 (4,5)=9・(6,7)=13（a 偶数・m=a+1・値 2a+1）
   に対し、(7,7) は a 奇数・m=a・値 ≥2a の別型。
3. **planar_capacity_ckpt.js**: checkpoint 付き完全 B&B の新規実装。
   既出版 planar_capacity.js（pin c9f98b44…）と同じ探索意味論を明示
   スタックで再実装し、8箱（(3,3)=5・(4,4)=7・(5,5)=9・(6,6)=11・(4,5)=9・
   (4,6)=9・(5,6)=10・(6,7)=13）すべて既出版値と一致、うち2箱はノード数
   完全一致。カタログ構築は検証済みカタログ（6364/9564/13410 組）と一致。
   kill+resume 試験済み。環境リセット越しの長時間実行を可能にする。

## 手順

- repo から planar_capacity.js・quad_geometry.js を取得（sha256 を
  MANIFEST-sha256 と照合・ゼロ転写で保存）。較正4箱で既出版値と一致を確認後、
  (7,7) を実行、nice 優先度で CPU を奪われ進まないため checkpoint 版に切替。
- (7,8) の B&B が 8M nodes で best=14 に到達した時点で bestSet を取り出し
  Fraction 検査→下界確定。(7,7) も 6.7M nodes で best=14 に到達、同様に確定。
- 並行して SA probe（a7gap_probe.sh・2 seeds × 300s・top-down）が
  (7,7) k=14 seed 1 で独立に witness を発見（二重確認）。

## 継続（次回以降）

- (7,7)・(7,8) の完全 B&B 完了で確定値（[14,16] の絞り込み）。
  ckpt ファイル ck_pc_7x7.json・ck_pc_7x8.json から resume 可能。
- (7,9): 下界 14（本項目から従来）→ SA probe の k=16/15 ハントと
  B&B で埋め。a=7 列の完結は m=9 のみ残る。
- t816k23（(8,16) k=23）・k22（(8,14) k=22）は並走継続中（本項目と無関係）。

## エピステミック状態

標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・全 closure class
は全時点 UNKNOWN・verdict 不消費・check.py/build.py 未実行（sandbox に repo 全体
なし・慣例開示）。パソコン到達不可（scheduled task 実行のため）。
