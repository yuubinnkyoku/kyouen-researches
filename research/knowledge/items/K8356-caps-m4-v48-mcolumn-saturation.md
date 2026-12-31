---
id: K8356
title: "CAPS クロス除数問題 m=4 行: v=4..8 の m(v) 列は過渡尾部 → m(v)=a 則 → +2 ジャンプ死亡 (死亡年 18, 12, 10, 10, 9 が K8310 VSTAR-A の transverse 閾値と厳密一致) → 以後飽和 m(v)(a) = a+1 — a=6..130 全 625 列で三位相・前面公式 (K8331) と 0 不一致、m(5)..m(8) 列は新規データ、m(4)=a 則は a=11 に延長、v=2..8 の m(v) 列プログラム完成"
kind: computation
status: verified
topics: [caps-counting-class-theory, cross-divisor-problem, m4-row, below-tier, finite-computation, m-column-saturation, phase-death-jump, vstarA-transverse-connection, front-law-instance-crosscheck, m4-mcolumn-program-complete]
relations:
  - extends K8352
  - extends K8353
  - extends K8354
  - related K8310
  - related K8315
  - related K8331
  - related K8349
  - related K8350
artifacts:
  - research/experiments/caps-m4row-v48-saturation-20261231/README.md
  - research/experiments/caps-m4row-v48-saturation-20261231/scripts/sweep_v48_saturation.py
  - research/experiments/caps-m4row-v48-saturation-20261231/scripts/verify_top_coeff.py
  - research/experiments/caps-m4row-v48-saturation-20261231/output/results.json
  - research/experiments/caps-m4row-v48-saturation-20261231/output/thresholds.json
  - research/experiments/caps-m4row-v48-saturation-20261231/output/sweep_log.txt
  - research/experiments/caps-m4row-v48-saturation-20261231/output/verify_log.txt
  - research/experiments/caps-m4row-v48-saturation-20261231/MANIFEST.sha256
scope: |
  有限計算 (grade: finite computation, a=6..130 × v=4..8 の全 625 列・完全掃引):
  (1) 三位相 properness 625/625 (ゼロ前面・正帯域・負尾部・内部ゼロなし)。
  前面 z_v(a) = max(−1, ⌊(a−1)/(v+1)⌋−4) が K8331 (定理FRONT-DEPTH・全称
  証明済み) と 625/625 で厳密一致 (独立インスタンス対照・新規の全称主張なし)。
  (2) 飽和死亡年 a*(v) = 18, 12, 10, 10, 9 (v=4..8): a < a* で負尾部幅 > 0、
  a ≥ a* で m(v)(a) = DEG = a+1 (飽和) が a=130 まで継続 (sat_persist)。
  死亡は常に +2 ジャンプ: m(4)(17)=17→m(4)(18)=19・m(5)(11)=11→13・
  m(6)(9)=m(7)(9)=9→11・m(8)(8)=8→10。死亡直前の尾部幅は常に 1
  (grade: observation)。
  (3) m(v)=a 則の成立区間 (grade: observation・新規データ): v=4: a=11..17
  (K8315 の L(12)..L(17) 6点を a=11 に延長)・v=5: a=9..11・v=6,7: a=8..9・
  v=8: a=8。過渡部の列一致: m(4)=m(5) (a=6..8 で 3,5,7)・m(6)=m(7)=m(8)
  (a=6,7 で 4,6)・m(6)=m(7) (a=8,9 で 8,9)。
  (4) 死亡年と K8310 定理VSTAR-A の接続 (grade: connection・再主張なし):
  トップ係数 A_a(v) = 2v³(v+1)^(a−4)−(v+1)^(a−1)−v^(a−1) の符号閾値の
  transverse 表 a*(v) = min{a ≥ 6: v^(a−1) < D(v)(v+1)^(a−4)} (D(v) =
  2v³−(v+1)³) と死亡年が厳密一致 (v=4..24 で 18,12,10,10,9,9,9,9,8,...
  ・厳密整数計算)。m(v)(a) = DEG (a ≥ a*) と v=2,3 の永不飽和は K8310 の
  全称帰結 (本項は再主張しない)。構成子の因子構造 (t2, t4, t6 のみが
  x-次数 DEG=a+1・トップ係数 (v+1)^(a−4)v³, (v+1)^(a−1), v^(a−1)・
  係数 2, −1, −1) から A_a(v) を独立再導出し、a=6..130 × v=2..8 の
  875/875 点で構成子と厳密一致・FD 恒等式 dNum(4,v,DEG) = DEG!·A_a(v) を
  875/875 で確認 (K8310 への別経路対照)。
  (5) m=4 行 m(v) 列プログラムの完成 (grade: synthesis): v=2,3 は永続
  フリップ力学 (K8352..K8354・停滞/ジャンプ・オフセット模型)、v ≥ 4 は
  過渡→死亡→飽和 (本項)。追跡範囲 v=2..8 の m(v) 列のふるまいは全部記述済み。
  スコープ外: 11×11 判定、d=1/d ≥ 3 側、e(v) 退出列 (2005z/1915z レーン)、
  a > 130 の m(v) 列の全称構造 (K8310/K8331 以外の部分)、v ≥ 9 の m(v) 列
  (a*(v) ≤ 9 で飽和がさらに早い・未掃引)。
evidence: |
  掃引 sweep_v48_saturation.py (標準ライブラリのみ・決定論的・39.8秒):
  625 列 (a=6..130 × v=4..8) で三位相 properness・z 公式一致・m・尾部幅を記録
  (output/results.json・625 エントリ)。三位相 625/625・z 一致 625/625・
  飽和継続 (a* ≤ a ≤ 130 で tail_w=0) は v=4..8 の全 5 本で達成。
  対照 verify_top_coeff.py (39.3秒・ALL CHECKS PASS): V1 閉形式 A_a(v) 構成子
  一致 875/875・V2 FD 恒等式 875/875 (厳密整数)・V3 v=2,3 トップ係数負性
  175/175・V4 閾値表 (v=4..24・厳密整数比較)。掃引 (列符号経路) と対照
  (トップ係数経路) は独立のコード経路で同じ構成子 build_NumL_a (K8303 G6 系・
  K8353/K8354 キットと同一) を確認。決定論性: 再実行で timing 以外完全一致。
  check.py / build.py は未実行 (PC 到達不可・repo tooling への network なし)。
---

# K8356: m=4 行 v=4..8 m(v) 列の飽和構造 — 過渡尾部・m(v)=a 則・+2 死亡ジャンプ (K8310 transverse 閾値と厳密一致)・以後飽和

K8353/K8354 (v=2,3 のフリップ構造) の続編として、残りの追跡列 v=4..8 の m(v) 列を a=6..130 で完全掃引した。v ≥ 4 の列は v=2,3 と対照的な「過渡→死亡→飽和」レジームで、死亡年が K8310 定理VSTAR-A のトップ係数符号閾値の transverse 表と厳密一致する。

**構造 (各 v ≥ 4)**: (i) 過渡部 (a=6..8 前後): 負尾部幅 4,3,2 程度から始まり、m(v)(a) = a−3, a−2, a−1 と追い上げ (m(4)=m(5) は a=6..8 で 3,5,7・m(6)=m(7)=m(8) は a=6,7 で 4,6 の列一致)。 (ii) m(v)=a 則: v=4 は a=11..17 (K8315 の6点を a=11 に延長)・v=5 は a=9..11・v=6,7 は a=8..9・v=8 は a=8 で m(v)(a) = a (尾部幅 1)。 (iii) 死亡: a = a*(v) = 18, 12, 10, 10, 9 で尾部が消滅し m は +2 ジャンプ (m(4)(17)=17→m(4)(18)=19 等)。 (iv) 飽和: 以後 m(v)(a) = DEG = a+1 が a=130 まで継続 (三位相は「ゼロ前面 + 全正」に退化)。

**K8310 との接続**: 構成子の因子構造から、NumL_a の t-多項式のトップ係数は A_a(v) = 2v³(v+1)^(a−4)−(v+1)^(a−1)−v^(a−1) と閉形式で出る (t2, t4, t6 のみが x-次数 DEG=a+1 を持つため・875/875 点で構成子と厳密一致)。dNum(4,v,DEG) = DEG!·A_a(v) なので m(v)(a) = DEG ⟺ A_a(v) > 0 であり、死亡年は K8310 の v_A(a) 表の transverse 閾値 a*(v) = min{a: v^(a−1) < D(v)(v+1)^(a−4)} (D = 2v³−(v+1)³) と厳密一致する (v=4..24 で 18,12,10,10,9,9,9,9,8,...)。+2 死亡ジャンプの機構: 死亡直前は尾部幅 1 (m = a)・死亡年は m = a+1 なので Δm = +2 (K8353/K8354 のダブルフリップと同型のイベント)。v=2,3 は A_a(v) < 0 が全 a で成立 (K8310 全称・窓内 175/175 確認) するため永不飽和で、フリップ力学が永続する。m=4 行 m(v) 列プログラムは v=2..8 で完成: v=2,3 永続フリップ (K8352..K8354)・v ≥ 4 過渡→死亡→飽和 (本項)。

**K8331 との対照**: 前面 z_v(a) = max(−1, ⌊(a−1)/(v+1)⌋−4) が 625/625 で一致 (K8331 は全称証明済みのため独立インスタンス対照)。v=4..8 の死亡はすべて z = −1 (前面発生前) に完了する (v=4 の前面は a=21 発生・死亡は a=18)。

次標的: (1) v=2,3 側の反転年関数の増分 2 の間隔構造 (m(2) 側 7/8 混在・m(3) 側 17/18 交互) の力学説明、(2) オフセット定数の遷移年 (m(2) は 4→5・1755z 出版データとの接続)、(3) v ≥ 9 の m(v) 列 (a*(v) ≤ 9 でさらに早い飽和・過渡部の列一致の一般則)。
