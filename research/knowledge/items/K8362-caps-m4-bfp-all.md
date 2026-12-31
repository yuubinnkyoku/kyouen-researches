---
id: K8362
title: "CAPS クロス除数問題 m=4 行: 定理BFP-ALL (予想C4確定) — NumL_a(M+1, v) > 0 の全 M ≥ 0 全称証明 (M ≥ 4 は K8331・M = 3 は SEED-T・M = 2 は τ=3 オフセット優越の整列リスト証明・M = 1 は閉形式二次不等式 (2v−2)² > v+1 と 2(2v−2)² > c²+(2v+1)c・M = 0 は閉形式 3(v−3)!v(v−1)(v−2)(v−4) と 3·(v!/(v−r−1)!)·(r−4)/(v−r)) — 反対角線 t+k = M+1 の定数正値が全 M ≥ 0 で確定し K8358 STAIRCASE-EXT の正値部が完成、FRONT 側の残る開放問題は C2 と C3 のみ"
kind: proposition
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, m4-row, below-tier, universal-theorem, bfp-all-m-range, conjecture-c4-closed, boundary-positivity, five-term-identity, offset-domination, closed-form-inequality, quadratic-certificate, factorial-closed-form, antidiagonal-constant-positive, staircase-ext-completion, front-rule-status]
relations:
  - extends K8331
  - extends K8361
  - related K8358
  - related K8359
  - related K8360
artifacts:
  - research/experiments/caps-m4row-bfp-all-20261231/README.md
  - research/experiments/caps-m4row-bfp-all-20261231/scripts/verify_bfp_all.py
  - research/experiments/caps-m4row-bfp-all-20261231/output/bfp_all_verification.json
  - research/experiments/caps-m4row-bfp-all-20261231/MANIFEST.sha256
scope: |
  全称 (grade: universal theorem、手証明 + 機械対照 48,260 チェック)。
  **定理BFP-ALL — 全 v ≥ 2・全 a ≥ 6 で M := ⌊(a−1)/(v+1)⌋ に対し
  NumL_a(M+1, v) > 0**。K8361 予想C4 を確定し、K8331 定理BFP (M ≥ 4) を
  全 M ≥ 0 に拡張する。パラメータ化 a−1 = M(v+1)+r (r ∈ [0, v])・τ = M+1、
  5項恒等式 Num(τ) = P·[4Q3' + 2(τ−1)τ·Q2' + τ·R3'·((M−2)v+r)] − 2·t5 − t6
  (K8331・M 非依存の代数恒等式・a ≥ 5 で成立)を場合分けの共通基盤とする。

  **(M ≥ 4)** K8331 定理BFP (既証)。

  **(M = 3・τ=4・a ∈ [3v+4, 4v+4])** 定理SEED-T: Num(4,v) = 0 ⟺ a ≥ 4v+5
  ゆえ a ≤ 4v+4 で Num(4,v) > 0 (二重カバー・G7 で恒等式ごと機械確認)。

  **(M = 2・τ=3・a ∈ [2v+3, 3v+3])** 成分正値 (P の最小因子 3(v+1)−(a−1) ≥ 1・
  Q3' = 3v(3v−1)(3v−2)(3v−3) > 0 for v ≥ 2・R3' > 0)・消滅分類 (t5 = 0 ⟺
  v ≤ M+r・t6 = 0 ⟺ v ≤ M+r−1) は τ ≥ 2 で同一。第3項 (M−2)v+r = r ≥ 0。
  サブケースA (v ≤ r+1): t5 = t6 = 0・ブラケット全項正 → 即正。
  サブケースB (v = r+2)・C (v ≥ r+3): オフセット優越の整列リスト証明 —
  D_P3 = {3−j : j ∈ [4,a−1]} ∪ {0,−1,−2,−3} の整列リストは
  0, −1, −1, −2, −2, −3, −3, −4, …, −(a−4) (位置 i ≥ 7 で −(i−3)) で
  D_U5[i] = −i を position-wise 支配 (位置 2 で厳密・尾部 −(i−3) ≥ −i は全 i)、
  D_P2 = 0, −1, −1, −2, −2, −3, −4, …, −(a−4) は D_U6[i] = −i を支配。
  τ = 4 も同様 (D_P3 = 0, 0, −1, −1, −2, −2, −3, −3, −4, …)。よって全 a ≥ 6 で
  P·Q3' > U5・P·Q2' > U6' (U 非ゼロ時) → B: 2(τ−1)τPQ2' > 2t6 > t6、
  C: 4PQ3' > 4t5 = 2·(2t5) かつ 2(τ−1)τPQ2' > 2t6 > t6 → Num > 0。

  **(M = 1・τ=2・a = v+r+2・c := v−r)** 階乗閉形式 P = (2v−2)!/c!・
  t5 = (c−1)·U6'・t6 = 2·U6'・U6' = (2v)!/(c−1)! (G1 機械確認)。
  (A: r = v) 第3項 = 0・Num = P·(4Q3' + 4Q2') > 0。
  (B: r = v−1・a = 2v+1・v ≥ 3) 必要不等式は P·(4Q3'+4Q2'−2R3') > 2(2v)! に
  帰着し、差の因数分解 P·bracket − 2(2v)! = (2v−2)!·2v(2v−1)·4(4v²−9v+3)
  (G4 機械確認)により 4v²−9v+3 > 0 (v ≥ 3) に帰着。v=3 で 12・導関数
  8v−9 > 0 (v ≥ 2) の単調性で全 v ≥ 3 で正 (⟺ (2v−2)² > v+1)。
  (C: r ≤ v−2・c ∈ [2, min(v, 2v−4)]: a ≥ 6 ⟺ c ≤ 2v−4) 必要不等式は
  P·(4Q3'+4Q2'−2R3'·c) > 2c·U6' に帰着し、差の因数分解
  LHS−RHS = [2v(2v−1)(2v−2)!/c!]·2·Δ・Δ = 2(2v−2)² − c² − (2v+1)c
  (G5 機械確認)により Δ > 0 に帰着。Δ は c で単調減少 (Δ' = −2c−(2v+1) < 0)。
  v ≥ 4 は worst c = v (c ≤ v・2v−4 ≥ v) で Δ ≥ 2(2v−2)² − v² − (2v+1)v =
  5v²−17v+8 > 0 (v=4 で 20・導関数 10v−17 > 0 for v ≥ 2)。v = 3 は
  c = 2 のみ (c ≤ 2v−4 = 2) で Δ = 14 > 0。v = 2 は定義域空 (c ≤ 0)。

  **(M = 0・τ=1・a = r+1・r ≥ 5)** t2 = t6 = 0 ((t−1) 因子)。
  (B: r = v・a = v+1・v ≥ 5) t5 = 0・Num = P·[4Q3' + R3'·(v−2v)] =
  3(v−3)!·v(v−1)(v−2)(v−4) > 0 (G2 機械確認)。
  (C: r ∈ [5, v−1]・v ≥ 6) Num = 3·(v!/(v−r−1)!)·(r−4)/(v−r) > 0
  (G2 機械確認・厳密除算)。サブケースA (v ≤ r−1) は r ≤ v で不可能。

  **系**: 反対角線 t+k = M+1 の値は全行 t₀ ∈ [0, M+1] で共通 (K8333/K8358
  STAIRCASE-EXT) かつ正 → **定数正反対角線が全 M ≥ 0 で確定**。K8361 の
  513 対観測 (B6) は定理の有限レトロディクションとなった。FRONT 則の
  境界正値の柱は閉じ、残る開放問題は C2 (beyond 非消滅・行単一交叉) と
  C3 (各行ゼロ前面の「丁度」) のみ。

  スコープ外: C2・C3 の全称証明、k*(t₀) 閉形式、e(2) グリッチ鎖、
  t=3・行内位置、11×11 判定 (11×11 空盤は UNKNOWN のまま・verdicts 不消費・
  全行 adoption-pending scratch)。
evidence: |
  検証器 verify_bfp_all.py (標準ライブラリのみ・厳密整数・浮動小数点なし・
  fail-closed・@gate 構成・K8331 と同一構成子・決定論的): 9ゲート
  **48,260 チェック・0 失敗・ALL GATES PASS** (0.8秒・再実行で完全一致)。
  G1 5項恒等式 + 階乗閉形式 (M ∈ [0,3]・a=6..80 × v=2..40) 4,610 / G2 M=0
  閉形式 (B・C の因数分解と正値・end-to-end・v ≤ 60) 4,732 / G3 M=1 サブケースA
  177 / G4 M=1 サブケースB (差因数分解・二次恒等式 4(2v−2)²−2(2v+1)−2 =
  4(4v²−9v+3)・正値グリッド v ≤ 200・単調性証明書・end-to-end v ≤ 120) 911 /
  G5 M=1 サブケースC (差因数分解・Δ 正値全 (v,c)・worst-case 二次
  5v²−17v+8・単調性証明書・end-to-end) 15,705 / G6 M ∈ {2,3} (τ ∈ {3,4} ×
  a=6..400 の整列リスト優越・成分正値・消滅分類・第3項非負・優越積対照・
  end-to-end a ≤ 80 × v ≤ 40) 6,890 / G7 end-to-end 全 M (a=6..120 × v=2..60)
  + M=3 の SEED-T 二重カバー (恒等式込み) 10,561 / G8 反対角線定数性
  (M ∈ [0,3]・a ≤ 50 × v ≤ 25・差分表直接) 3,696 / G9 エンジン回帰
  (K8327 出版値 d_0(4,7)@29・SEED-T 恒等式・K8331 BFP a ≤ 60 × v ≤ 25) 978。
  check.py / build.py は未実行 (PC 到達不可・repo tooling への network なし)。
---

# K8362: 定理BFP-ALL — 予想C4の確定 (BFP の全 M ≥ 0 拡張)

K8361 が予想として立てた C4 (NumL_a(M+1,v) > 0 の全 M ≥ 0 成立) を、M の値ごとの初等的な場合分けで全称証明した。M ≥ 4 は K8331、M = 3 は SEED-T の直接の系で、新しいのは M ∈ {0,1,2} の3層で、いずれも閉じた形式に帰着する:

- **M = 2** は K8331 のオフセット優越論法がそのまま通る。優越の本体は整列リストの陽な形 (τ=3: 0,−1,−1,−2,−2,−3,−3,−4,…  vs  0,−1,−2,…) で、尾部 −(i−k) ≥ −i が全 i で成立するため a に依存しない。
- **M = 1** は2本の二次不等式に帰着する。サブケースB は差が (2v−2)!·2v(2v−1)·4(4v²−9v+3) と因数分解され (2v−2)² > v+1、サブケースC は Δ = 2(2v−2)² − c² − (2v+1)c の c 単調減少と worst-case 5v²−17v+8 > 0 で閉じる。2125z レーンの数値観測 (B の最小マージン比 25 at v=3・C の 2.25 at (a,v,r)=(6,4,0)) はこれらの閉形式の数値インスタンスである。
- **M = 0** は τ=1 で t2・t6 が (t−1) 因子で消え、残るは閉形式 2 本: Num = 3(v−3)!·v(v−1)(v−2)(v−4) (サブケースB) と 3·(v!/(v−r−1)!)·(r−4)/(v−r) (サブケースC)。

**帰結**: 反対角線 t+k = M+1 は全 M ≥ 0 で全行共通かつ正。K8358 STAIRCASE-EXT の正値部が完成し、FRONT 則に関して残るのは C2 (beyond 領域の非消滅・行単一交叉) と C3 (ゼロ前面の「丁度」) だけになった。K8361 の 513 対観測はすべて定理の帰結となる。

次標的: C2-i (beyond 非消滅) の全称証明、C3、k*(t₀) 閉形式 (行 0 の停滞年列の一般則を含む)。
