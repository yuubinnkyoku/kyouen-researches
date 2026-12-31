---
id: K8359
title: "CAPS クロス除数問題 m=4 行: t 線三位一体 (ゼロ集合 = [0,M]・正値窓 [M+1, e(a,v)]・A_a(v) < 0 ⟺ 出口あり) と beyond 領域 (t+k ≥ M+2) の行単一交叉・非消滅・尾部符号 = sign(A_a(v)) の有限センサス (825 t 線対 + 253 差分表対・120,753 チェック ALL PASS) + m 列プログラム (K8352..K8356) の t=4 行反転点への統一読み・出版 e 値 73 点完全レトロディクション + 予想 C1/C2/C3"
kind: computation
status: verified
topics: [caps-counting-class-theory, cross-divisor-problem, m4-row, below-tier, finite-computation, t-line-trichotomy, single-crossing, beyond-staircase-region, top-coefficient-sign-connection, m-column-unification, e-value-retrodiction, conjecture-c1-c2-c3, exit-column, never-exit]
relations:
  - extends K8358
  - related K8310
  - related K8325
  - related K8327
  - related K8338
  - related K8351
  - related K8352
  - related K8356
artifacts:
  - research/experiments/caps-m4row-beyond-staircase-20261231/README.md
  - research/experiments/caps-m4row-beyond-staircase-20261231/scripts/verify_beyond_staircase.py
  - research/experiments/caps-m4row-beyond-staircase-20261231/output/beyond_verification.json
  - research/experiments/caps-m4row-beyond-staircase-20261231/output/beyond_census.json
  - research/experiments/caps-m4row-beyond-staircase-20261231/MANIFEST.sha256
scope: |
  有限計算 (grade: established finite range + conjecture・厳密整数・決定論的)。
  K8358 (EXT-ZROW・STAIRCASE-EXT・全称証明済み) の先にある 3 つの有限センサス
  と、そこから抽出した全称予想 C1/C2/C3。**本項の全主張は有限範囲で確定した
  ものであり、C1/C2/C3 は未証明の予想である** (grade を混同しない)。

  (1) t 線三位一体 (G4: 2,850 チェック・825 (a,v) 対・v=2,3 は a=6..60
  cap=8a+100・v=4..16 は a=6..60 cap=3a+60):
  (i) NumL_a(t,v) の整数 t ∈ [0, cap] におけるゼロ集合は [0, M] のみ
  (K8358 EXT-ZROW と一致・過不足なし・t = −1, −2 は 560 対すべて非ゼロ)。
  (ii) Num > 0 が [M+1, e(a,v)] で成立 (e = 出口 = 最終正点)。
  (iii) **A_a(v) < 0 (K8310 閉形式 A = 2v³(v+1)^(a−4)−(v+1)^(a−1)−v^(a−1))
  ⟺ 出口あり**: e+1 以降 cap まで負 (単一交叉・回復なし)。A_a(v) > 0 ⟺
  cap まで正 (永不退出)。667 never-exit 対はすべて A > 0・exited 対はすべて
  A < 0 で不一致 0。v=2,3 は a=6..60 全年で出口あり (max e(2)=142・e(3)=375)。
  v*(a) = v_A(a) を確認 (a=8..20: 12,8,6,6,5×6,4・a=6,7 は全 v で A < 0)。
  **予想 C1 (全称)**: ゼロ集合 = [0,M]・正値窓 [M+1, e]・A < 0 → e 有限で
  以後負・A > 0 → 永不退出。K8305/K8307 の「v ≥ v*(a) で永不退出」は
  sign(A) による同一境界 (v* = v_A)。

  (2) beyond 領域の行単一交叉 (G5: 91,289 チェック・253 (a,v) 対・a=6..55 ×
  v=2..16, M ≥ 4・行 t₀ ∈ [0, M+1]・k ≤ a+1):
  (i) **非消滅**: t+k ≥ M+2 の 91,289 点すべて d_k ≠ 0 (ゼロ 0 件)。
  (ii) **行単一交叉**: 各行の符号列 (k = max(0, M+2−t₀) .. a+1) は
  +…+−…− (高々1回の符号変化) または全 +。
  (iii) **尾部符号 = sign(A_a(v))**・恒等式 d_{a+1}(t,v) = (a+1)!·A_a(v) が
  全行で厳密成立 (K8310 への別経路対照)。
  (iv) **反転点 k*(t₀) (A < 0 のときの最初の負レベル) は t について単調
  非増加** (253 対すべて無違反)・s* = t₀+k* は単調非減少で各値は高々2行が
  共有。
  **予想 C2 (全称)**: (i)–(iii) が全 a, v で成立。**系 (予想 C3)**: 各行の
  ゼロ前面は丁度 {0..M−t₀} (K8358 STAIRCASE-EXT の ⊇ と C2 の非消滅で =)。

  (3) m 列プログラムの統一読み (G6: 51 チェック): m(v)(a) = max{k :
  d_k(4,v) > 0} が K8325 m(2) (a=22..30・停滞 30 を含む)・K8338 m(2)(85)=72・
  m(2)(60)=51・K8352 m(3)(29)=27・K8351 m(3)(38)=35・m(3)(40)=37・K8356
  m(4)=a 則 (a=11..17)・m(4)(18)=19 (+2 死亡)・m(5) (a=9..11 → 13)・
  m(6)=m(7)=m(8) 過渡一致 (a=6,7 で 4,6)・各死亡年をすべて再現。
  **K8352..K8356 の m 列は t=4 行の反転点構造 k*(4)−1 (A<0) / a+1 (A>0) の
  読みに他ならないことが独立構成子による全再現で確定** (m 列の停滞性・
  飽和・+2 死亡は C2 の t=4 行インスタンス)。

  (4) 出版 e 値の完全レトロディクション (G7: 73 チェック): t 線読み
  (e = 最終正点) が独立に 73 点の出版値を全再現: K8303 L(8) v=2..11
  (12,20,32,51,79,123,198,336,659,2109)・K8305..K8314 の e(2)/e(3)/e(4)
  (深部 e(4)(17)=3980 まで)・K8325 a=24..27・K8327 e(2)(29)=66・e(3)(29)=176・
  exitL38/39/40 e(2)=88/90/93・e(3)(40)=247。**新規観測値**: e(2)(6)=6・
  e(2)(7)=9・e(3)(6)=8・e(3)(7)=13 (a=6,7 は A<0 全 v・出口常在)。

  スコープ外: C1/C2/C3 の全称証明 (次標的・C2 は FRONT 則の完全化)、
  k*(t₀) の閉形式、t ≤ −1 の符号構造・実根の配置、11×11 判定 (11×11 空盤は
  UNKNOWN のまま・verdicts 不消費・全行 adoption-pending scratch)。
evidence: |
  scripts/verify_beyond_staircase.py (標準ライブラリのみ・厳密整数・浮動小数点
  なし・fail-closed・@gate 構造・K8331 と同一構成子): G1 構成子健全性 1,918
  (SEED-T 恒等式 2,145/2,145・Z-ROW 2,929/2,929 は G1 内対照) → G4 t 線
  センサス 2,850 → G5 beyond 差分表センサス 91,289 → G6 出版 m 値対照 51 →
  G7 出版 e 値対照 73。**ALL GATES PASS 120,753 チェック** (キット全体・
  K8358 の G2/G3 を含む・output/beyond_verification.json)。センサス表:
  output/beyond_census.json (t 線 825 対の e/never-exit・beyond 253 対の
  k*/s*/m 表)。決定論性: 再実行で timing 以外完全一致。出版値対照は
  ハードコード (PUBLISHED_E・PUBLISHED_E23・PUBLISHED_E4_DEEP) で独立パス。
  check.py / build.py は未実行 (PC 到達不可・repo tooling への network なし)。
---

# K8359: t 線三位一体と beyond 領域単一交叉 — K8358 の全称定理の先の有限センサス + 予想 C1/C2/C3

K8358 で構造ゼロ窓 [0,M] と定数反対角線 t+k = M+1 が全称確定した。本項はその外側、すなわち (1) 各 (a,v) の t 線符号 (三位一体: ゼロ集合・正値窓・出口)、(2) 差分表の beyond 領域 t+k ≥ M+2 (行単一交叉・非消滅・尾部符号)、(3)(4) m 列・e 列プログラムとの接続を有限センサスで確定し、全称予想 C1/C2/C3 を抽出する。

**三位一体 (t 線)**: ゼロは [0,M] のみ (K8358 と一致)、正値窓 [M+1, e]、その後 A_a(v) < 0 なら単一交叉で負・A > 0 なら永不退出。K8310 のトップ係数閉形式 A_a(v) が t 線の運命を完全に決定する (825 対で不一致 0): v*(a) = v_A(a)。「出口あり ⟺ A < 0」は K8305/K8307 の永不退出境界の符号版。

**beyond 単一交叉**: 各行 t₀ ∈ [0, M+1] の符号列は +…+−…− または全 + で、t+k ≥ M+2 にはゼロがない。尾部符号は必ず sign(A_a(v)) (恒等式 d_{a+1} = (a+1)!·A)。反転点 k*(t₀) は t について単調非増加・s* = t₀+k* は各値高々 2 行が共有。C2 が成立すれば各行のゼロ前面は丁度 {0..M−t₀} (C3) となり、FRONT 則の完全化 (K8331 スコープ外リスト最優先項目) が閉じる。

**m/e 列との統一**: m(v)(a) = max{k : d_k(4,v) > 0} が K8352..K8356 の全出版値を再現し、e(a,v) が K8303..K8314・K8325・K8327・exitL38..40 の 73 点の出版値を完全再現する。m 列プログラム (フリップ力学・飽和・+2 死亡) と e 列プログラム (31-cycle・pair law) はどちらも同一構成子の t=4 行・t 線の読みであり、独立構成子による全再現で相互整合が確定した。

次標的: (1) C2 の全称証明 (実根構造・Sturm 列による実根カウントが有望)、(2) k*(t₀) の閉形式 (s* の二重度構造の説明)、(3) C1 の全称証明 (正値窓の長さの評価)。
