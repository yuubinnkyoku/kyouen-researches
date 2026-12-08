# 2026-12-08 dimcirc worklist round17 追記: b=6 列 m=10..16 スイープ・下界更新 (K1846)

round17 の b=5 tail 決定 (K1845) に続く同セッションの第 2 成果 (07:20-07:50Z)。

## 成果

1. **b=6 列 m=10..16 の下界更新 (K1846・proved witness)**:
   K(2,6,11) ≥ 26 (greedy・restart 66826)・K(2,6,12) ≥ 27 (greedy・
   新 z=11 層 addable で restart 1 で +1)・K(2,6,13) ≥ 28 (チェーン・
   addable 146)・K(2,6,14) ≥ 29 (チェーン・addable 164)・
   K(2,6,15) ≥ 29 (埋め込み)・K(2,6,16) ≥ 30 (greedy・restart 5038)。
   全 5 witness は witness_check.py (catalog-free Fraction) で検証済み
   (wcheck_2_6_11_16_witnesses.json)。
2. **(2,6,10) T=26 greedy 陰性**: warm=(2,6,9)=25 witness・180k
   restarts・best=25。round15 の埋め込み実験 (25点 witness は B(2,6,10)
   で極大) と合わせ K_circ(2,6,10)=25 の傍証 (非証明・{25,26} 不変)。
3. **予算−1帯の観測**: b=6 は予算等号 m=9 (=b+3) の直後から m=10..16
   まで予算−1 (25,26,27,28,29,29,30)。b=5 (等号 m=8..12 の後 m=13..17
   が予算−1) と相同的。修正予想「m≥b+3 等号」の等号帯の長さは b 依存
   の可能性 (b=5 は5連続・b=6 は1点のみ)。成長は +1点/1-2層。
4. チェーンの構造: (2,6,9)=25 witness は B(2,6,10) で極大 (round15
   の通り) だが、greedy が B(2,6,11) で 26 を発見後はチェーンが復活
   (26→27 は新 z 層 addable・27→28→29 はチェーン)。29 (m=14) は
   B(2,6,15)/B(2,6,16) で極大で、B(2,6,16) では greedy が 30 を発見。

## 経過

- 07:24Z: greedy B(2,6,10) T=26 (warm 25・180k restarts) best=25。
- 07:26Z: cat_2_6_11/12.json 生成 (n=132/144・quads 45,335/57,400)。
- 07:27Z: greedy B(2,6,11) T=27: 26 at restart 66826 (140k で 26 止まり)。
- 07:30Z: greedy B(2,6,12) T=28 (warm 26): 27 at restart 1。
- 07:33Z: cat_2_6_13.json 生成 (n=156・quads 71,375)。27点 witness が
  B(2,6,13) で addable 146 → 28点 (witness_check.py 20,475 組 0 違反)。
- 07:36Z: cat_2_6_14.json 生成。チェーン 28→29 (addable 164)。
  cat_2_6_15/16.json 生成。29点は m=15/16 で極大 (チェーン停止)。
- 07:39Z: greedy B(2,6,15) T=30 (warm 29・60k restarts) best=29。
- 07:43Z: greedy B(2,6,16) T=31 (warm 29): 30 at restart 5038。
- 5 witness を canonical 化し wcheck_2_6_11_16_witnesses.json で検証。

## エピステミック状態

- 下界はすべて witness (完全4組検査) による厳密主張。
- greedy 陰性 (m=10・m=15) は非証明。予算−1帯の観測は有限実験。
- 標準 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費・
  check.py/build.py 未実行 (repo checkout なし・慣例開示)・
  パソコン到達不可 (scheduled task 実行)。
