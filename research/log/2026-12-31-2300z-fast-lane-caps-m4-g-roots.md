# 2026-12-31 2300z fast lane — caps m4 g-roots (provisional K8364)

## SCOPE CLAIM (pre-publication)

- 対象: g = NumL_a(t,v)/t^{(M+1)} の構造 (K8363 ROW0-NEWTON の次の一手 2)。
- 主張 (予定):
  1. [厳密・有限列挙] t^{(M+1)} | Num の独立再導出 (495 案例・商再評価込み)。
  2. [厳密・有限列挙] 行 0 変化数 var in {0,1} かつ var = 1 <=> A_a(v) < 0 (全 M・K8359 G5 の M<=3 角拡張)。
  3. [厳密・有限列挙] g 整数符号: 先頭 + (BFP-ALL)・変化 <= 1・+->-。
  4. [観測・mpmath 50 桁] g の実根性は (16,2) から失敗 (全根実 24/80)。実根性経由の C2-ii 証明路は閉鎖。
  5. [観測] 複素対の核生成鎖 ((16,2) t~2.07 |im|=0.117 -> a=30 で 0.50・第 2 対 (29,2))・実根の 81.6% が有理骨格 j/(v+1) u i/v の 0.05 以内・出口根の線形成長 (v=2 傾き ~2.46・v=3 ~6.66)。
- 検証: verify_row0_structure.py 4 ゲート 5,446 チェック ALL PASS (12.5s・stdlib only・Fraction 厳密・fail-closed)。観測は analyze_roots.py (mpmath dps=50・80 案例 48.9s)。
- 方法論警告: numpy.roots は悪条件で garbage ((45,2) で 22 複素根を偽造・虚構の重根を生成)。mpmath 必須。
- 11x11 UNKNOWN・verdicts 不消費。check.py/build.py 未実行 (PC 到達不可)。
- 進行中: kit -> K item -> log full でこの claim を置き換える。
