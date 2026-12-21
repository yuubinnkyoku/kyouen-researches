# parabola-b2ext-1000-2000-0350z-20261213 — b2 sub-boundary 掃引の (1000,2000] 延伸

0350z 長期レーン（2026-12-13）。K2234 §7 追記（b2 (1000,2000] 延伸）の実験キット。
0434z レーンの第三者検証キット（parabola-budget2-xcheck-0434z-20261213）が
k≤1000 の掃引を独立再現済みなのに対し、本キットは新範囲 (1000,2000] の
実行と台帳機械検証を提供する（新規成果）。

## 主張

1. **b2 盤 k=1001..2000（k≡1 mod 4・250盤）の掃引**:
   出版ピン b2scan.py（0410z キット・sha256 46b2f5cd…・byte-exact・
   cong_solver.py 48571f78… も byte-exact）で走査。
   **62 kill（すべて K2234 台帳に対して NEW）・188 survive**。
   kill率 24.8% は k≤1000 の 60/249 = 24.1% と整合。
2. **τ(k) = n₀(k)−[b2killed] は拡張台帳（60+62=122 kill）で
   k=5..2000 全範囲で厳密単調**（b2ext_verify.py・fails=0）。
3. **sub-boundary アンカー行は 60→122 行**（各行 n ≥ n₀(k)−1 ⟹ s ≥ k・
   122行全体で n も s も厳密単調）。例: s ≥ 1006 at n ≥ 84,337,756・
   s ≥ 1998 at n ≥ 662,675,492。

## kill の意味論（誤読防止）

- b2 kill は K2234 の一般 budget-b モーメント補題（紙証明）による
  無条件結果: 飽和 k 点集合が b2 盤（n=n₀(k)−1）に存在すれば
  (S,w) が折り畳み合同式 w²=Ξ(S)+jD (mod 2D) を満たす必要があり、
  どの S も条件を通過しなければ不存在が確定する（背理法）。
- b2 SURVIVE 188盤は「モーメント必要条件通過」のみを意味し存在主張ではない。
  連鎖上は b2 kill のみが sub-boundary アンカー行として効く。
- counting-feasible は存在主張ではない。11×11 空盤の勝敗には影響しない。

## ファイル

- `scripts/b2scan.py` — 主スキャナ（0410z 出版ピン・byte-exact）。
- `scripts/cong_solver.py` — x²≡c (mod m) の厳密ソルバ（0410z 出版ピン・byte-exact）。
- `scripts/b2ext_verify.py` — 延伸の機械検証（FINAL行算術・kill台帳の
  新規性・τ 単調性 k=5..2000・アンカー行122行の厳密単調・制御）。
- `output/b2_1001_2000.log` — 主掃引ログ（SURVIVE 行・progress 行・FINAL 行）。
- `output/b2_1001_1100.log` — 較正窓 (1001,1100]（25盤・6 kill・19 SURVIVE・
  3.3s・スケーリング実測の基礎データ）。
- `output/b2ext_verify.log` — fails=0 ALL PASS の実行ログ。
- `MANIFEST-sha256` — 全ファイルの sha256。

## 他キットとの関係

- 主スキャナ・ソルバは 0410z キット（parabola-budget2-moment-0410z-20261213）
  の byte-exact 再利用。ピン自体の正しさは k≤101 の b2brute.py 交叉
  （25盤完全一致・K2234）で確立済み。本キットは新範囲 (1000,2000] の
  実行と台帳機械検証を提供する。
- b2brute.py による新窓での直接交叉は w 直接列挙のコスト
  （盤あたり ~10⁹ 操作）で実行不能。次回候補: (2000,10⁴] に向けた
  qmin/qmax の O(1) 公式化（per-board コスト ~k³ → ~k²）と
  JS BigInt ミラーによる別系統交叉。
- 11×11 空盤は UNKNOWN。verdicts 不消費。check.py/build.py 未実行
  （repo checkout なし・慣例開示）。パソコン到達不可（scheduled task 実行）。
