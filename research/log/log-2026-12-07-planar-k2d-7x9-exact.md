# 2026-12-07 平面 K_2D(7,9) = 16 確定（K1806）

## セッション

高速レーン（dimcirc7 系）。K1805 出版（a=7 列ギャップ m=7,8 の下界 14）の
直後に、同 probe キャンペーン（a7gap_probe.sh・top-down SA）が (7,9) k=16
で witness に到達した。単調性上界 K_2D(7,9) ≤ K_2D(7,10) = 16（K1803）と
一致し、確定値として昇格した。

## 成果

1. **K_2D(7,9) = 16**（K1806 として出版）。
   - witness: SA（hunt20_sa.js・seed 1・521,081 moves・179.9s・best_score 0）
     `[1,3,6,11,13,14,15,22,40,47,48,49,51,56,59,61]`。
   - 検証: verify_witness.py（Fraction・catalog-free）で C(16,4)=1820 組
     0違反・safe true。
   - 上界: 埋め込み補題（K_2D は m について非減少）と K_2D(7,10)=16。
2. **成長則 m+a−1 の2例目の奇数 a 例外**（予測 15 に対し 16）。
   K1805 の (7,7) に続き、a=7 では m=7,9 の両方で予測を上回る。
   一方 (7,3)=9・(7,5)=11 は予測と一致（観測のみ・一般則は主張しない）。
3. **a=7 列の未確定は (7,7)・(7,8) のみ**（ともに [14,16]・完全 B&B
   planar_capacity_ckpt.js 実行中・checkpoint 付き）。
   (7,8) の上界は K_2D(7,8) ≤ K_2D(7,9) = 16 と書き直される。
4. 16 の plateau が m=9,10 に連続（K1798 の (7,10) k=16 witness と
   本項目の (7,9) k=16 witness）。線形域 K=m+6 の m=10..14（K1803）の
   直前で値が 1 つ先行する形。

## 手順

- a7gap_probe.sh が (7,9) k=16 seed 1 で found（12:57:56Z）。
  wrapper wit_7x9_k16_s1.json を作り verify_witness.py で独立検査
  （1820 組 0違反）。seed 2 は best_score 1 で陰性（非証明・記録として出版）。
- probe の残り構成のうち (7,9) k=15（値 16 確定で下位は無価値）と
  (7,8) k=17（単調性で不可能）は SKIP ガードファイルで省略し、CPU を
  (7,8) k=16/15/14 の SA と (7,7)/(7,8) B&B・k22/t816k23 決定レーンに回した。
- 実験フォルダ planar-k2d-a7-gap-20261207 に (7,9) witness・検査・SA 生ログ
  2件を追加し、README（主張に (7,9)=16 を追加）と MANIFEST（25エントリ）を更新。
  K1805 item に K1806 への related relation を追加。

## 継続（次回以降）

- (7,7)・(7,8) の完全 B&B 完了で確定値（[14,16] の絞り込み）。
  ckpt ファイル ck_pc_7x7.json・ck_pc_7x8.json から resume 可能。
- (7,8) k=16 SA probe が witness を見つければ K_2D(7,8)=16 が単調性上界と
  一致して確定（probe 実行中）。
- t816k23（(8,16) k=23）・k22（(8,14) k=22）は並走継続中（本項目と無関係）。

## エピステミック状態

標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・全 closure class
は全時点 UNKNOWN・verdict 不消費・check.py/build.py 未実行（sandbox に repo 全体
なし・慣例開示）。パソコン到達不可（scheduled task 実行のため）。
