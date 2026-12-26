---
id: K3412
title: "DZ-SPLIT + D-SCALING + INERT-LOW + CRED-ALLSPLIT（全称・初等証明）+ ENDPOINT-LOW（有限計算）: D = Dx'+Dy'・z = Dy'−Dx'（Dx' = max(X,T)−(x_p−x_q) ≥ 0）で D ≡ z (mod 2) が常に成立・pi ≠ qi（端点側 Dx≤0 では強制）なら |z| ≤ D・pi = qi なら z = −2y_p（機械: 476,368 クラスで parity 0 違反・|z|>D ⟺ pi=qi が 16,908 = 16,908 完全一致・端点側 0 違反）。M = c²M′（c 奇数・不活性平方部分）なら q0=4 クラスは k 保存全単射 (x,y) = (c·x′+δ, c·y′)・δ = (w0x−c·w0x′)/4 ∈ ℤ で対応し **D = c·D′・Dx = c·Dx′**（機械: 144 チェック ALL PASS・M=9·425=3825 で D=12=3·4・M=9·6929=62361 で D=33=3·11）。系 **INERT-LOW**: D ≤ 11 ⟹ c = 1（c ≥ 3 ⟹ D = cD′ ≥ 12 by EQ-LOW K3395）⟹ all-split スキャン（K3411）の D ≤ 11 スペクトラムが全体スペクトラム。系 **CRED-ALLSPLIT**: 予想 KERNEL-Q4-D11・DX-4MOD8 は all-split に帰着（4c⁻¹ ≡ 4 mod 8）。ENDPOINT-LOW: 端点側 D ≤ 12 は全類 q=5（M = 25p・p ∈ {17,41,73,97,257,401}・D ∈ {4,7,10,11,12} に 1,536 類・**D ∈ {5,6,8,9} は端点側 0 件**・D=4 は M=425 の B2 形 (2,0,3) のみ）"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- sum-of-two-squares
- parity
- scaling
aliases:
- DZ-SPLIT (proved, universal, elementary): with p = argmax bb (bb = x+y), q = argmin aa (aa = x-y), define Dx' = max(X,T) - (x_p - x_q) >= 0 and Dy' = max(X,T) - (y_p + y_q). Algebraic identities: D = Dx' + Dy' and z = Dy' - Dx'. Consequences: (1) D = z (mod 2) ALWAYS (even when p = q); (2) if pi != qi then y_p + y_q <= T so Dy' >= 0, giving |z| <= D, Dx' = (D-z)/2, Dy' = (D+z)/2; (3) if pi = qi then z = -2y_p, D = 2(max(X,T) - y_p), Dx = X (kernel side); (4) K3320's D = -z is the Dy' = 0 case; (5) endpoint side (Dx <= 0) forces x_p - x_q = X > 0 hence pi != qi, so |z| <= D and the endpoint identity D = Dy + |X - T| holds. Machine over 476,368 k=3 classes (K3411 scan range): parity violations 0; |z| > D occurs EXACTLY when pi = qi (16,908 = 16,908, XOR mismatch 0); endpoint side (253,564 classes) violations 0.
- D-SCALING (proved, universal): let M = c^2*M' with c the odd inert square part of M (all reps of M are c times reps of M', standard sum-of-two-squares theory; M' split). At q0 = 4 (indeed any q0 coprime to c): the class correspondence kx' = c^{-1}*kx (mod 4) is a k-preserving bijection between M-classes at w0x and M'-classes at w0x' = (4 - kx') mod 4, with points mapping as (x, y) = (c*x' + delta, c*y'), delta = (w0x - c*w0x')/4 integer (w0x = c*w0x' mod 4 follows from kx' = c^{-1}kx). Hence X, T, Dx, Dy all scale by c: D = c*D', Dx = c*Dx'. Machine: 144 class-pair checks over c in {3,5,7,9,11,13,15,21,25} x 8 M' types x both w0x ALL PASS (126 k=3 D-scaling checks; norm, point-map, k-preservation, X/T-scaling all 0 fails). Examples: M' = 425 (D'=4) -> M = 9*425 = 3825 with D = 12 = 3*4 (pts (-14,6),(4,15),(10,12)); M' = 6929 (D'=11) -> M = 62361, D = 33 = 3*11; M' = 15625 (p^6, D'=26) -> M = 140625, D = 78; k=0 edge (M' = 3125) k-preserved.
- INERT-LOW (proved corollary): every q0 = 4 k = 3 class with D <= 11 is all-split (c = 1). Proof: c >= 3 gives D = c*D' >= 3*4 = 12 by EQ-LOW (K3395 synthesis: even-q0 band k = 3 classes have D >= 4). Hence the all-split scan of K3411 (476,368 classes) has the COMPLETE q0 = 4 D <= 11 spectrum: the c > 1 gap is closed.
- CRED-ALLSPLIT (proved reduction): the conjectures KERNEL-Q4-D11 (K3411: kernel side D >= 11) and DX-4MOD8 (K3411: Dx not = 4 mod 8) reduce to the all-split case: KERNEL-Q4-D11 by INERT-LOW (D <= 11 forces c = 1); DX-4MOD8 because Dx = c*Dx' with c odd and 4*c^{-1} = 4 (mod 8), so Dx = 4 (mod 8) iff Dx' = 4 (mod 8).
- ENDPOINT-LOW (finite computation, q0 = 4, k = 3, all-split, endpoint side Dx <= 0): over 253,564 endpoint classes: the endpoint D-spectrum starts {4, 7, 10, 11, 12, 13, ...}; D in {5, 6, 8, 9} NEVER occurs endpoint-side (0 classes); ALL 1,536 classes with D <= 12 have q = 5 (M = 25p, p = 17, 41, 73, 97, 257, 401 all 1 mod 8; pq^2 and p^2*q structures 128 each): D=4: 256 classes form (2,0,3) at M=425 only (the K3326 census B2 violator, witness pts (-3,4),(-1,5),(5,2), each pt (4x-1)^2+(4y)^2 = 425); D=7: 256, form (7,0,6) at M=1025=41*5^2; D=10: 512, forms (4,0,7)/(8,0,9) at M=1825=73*5^2 and 6425=257*5^2; D=11: 256, form (11,0,7) at M=2425=97*5^2; D=12: 256, form (10,0,11) at M=10025=401*5^2 (D=12 also realized at c=3: M=9*425=3825, D=12=3*4, consistent with D-SCALING).
- ENDPOINT-UNIQUE-D4 (conjecture, OPEN): at q0 = 4, D = 4 iff M = 425 B2 endpoint classes (kernel D=4 proved impossible by K3405; c>1 excluded by INERT-LOW; remaining: all-split global uniqueness beyond scan range).
- ENDPOINT-GAP-589 (conjecture, OPEN): endpoint-side D in {5, 6, 8, 9} never occurs at q0 = 4.
- ENDPOINT-LOW-Q5 (conjecture, OPEN): endpoint-side D <= 12 forces q = 5 (M = 25p, p = 1 mod 8).
relations:
- type: depends_on
  target: K3411
  note: KERNEL-D11-SCAN（all-split 476,368 クラスのスキャン）が本項目の母体。KERNEL-Q4-D11・DX-4MOD8 予想の all-split 帰着（CRED-ALLSPLIT）と INERT-LOW でスキャンの隙間（c>1）を閉じた
- type: depends_on
  target: K3395
  note: EQ-LOW（偶 q0 帯 k=3 で D ≥ 4 の合成定理）が INERT-LOW の下界。FAM-KILL-D11 の D=−z は DZ-SPLIT の Dy'=0 ケース（K3320 系の一般化）
- type: depends_on
  target: K3405
  note: KERNEL-Q4-D6・DX4-IMPOSSIBLE。kernel 側 D=4 不可能が ENDPOINT-UNIQUE-D4 の kernel 側
- type: related
  target: K3326
  note: EQ-4（q0=4 で k=3 ⟺ 非軸ペア 3 つ・M ≡ 1 mod 8）と M=425 census violator の原典。ENDPOINT-LOW はその q0=4 violator が（all-split 全域では）D=4 の実現全体であることを確認
- type: related
  target: K3325
  note: ENDPT（奇数帯の D_x=0 bad config 排除）と対照的な偶数帯 q0=4 の端点構造。XGAP（奇 q0 で q0|g）は q0=4 では適用外（EQ-GAP2 の x-gap 偶数が対応物）
artifacts:
- path: research/experiments/k3dscale-0835z-20261226/README.md
  role: experiment-report
  note: DZ-SPLIT + D-SCALING + INERT-LOW + CRED-ALLSPLIT + ENDPOINT-LOW の全文書（証明・機械検証体制・予想のエピステミック区分）
- path: research/experiments/k3dscale-0835z-20261226/scripts/dscale.js
  role: verification
  note: D-SCALING 検証器（c ∈ {3,5,7,9,11,13,15,21,25} × 8 M′ 型 × 両 w0x = 144 チェック・norm・点対応・k 保存・D = c·D′・決定的）
- path: research/experiments/k3dscale-0835z-20261226/scripts/endplow.js
  role: verification
  note: 端点低 D スキャナ（D ≤ 12 全記録・lowByD/lowByPQ/lowByForm 完全集計・witness 格納・決定的）
- path: research/experiments/k3dscale-0835z-20261226/outputs/dscale-checks.json
  role: data
  note: D-SCALING 検証結果（ALL PASS・126 k=3 D-scaling・例示付き）
- path: research/experiments/k3dscale-0835z-20261226/outputs/endplow-400-24.json
  role: data
  note: 端点低 D スキャン結果（253,564 端点クラス・D ≤ 12 は 1,536 類・D ∈ {5,6,8,9} は 0）
- path: research/experiments/k3dscale-0835z-20261226/MANIFEST-sha256
  role: manifest
  note: 上記ファイルの sha256
scope: DZ-SPLIT・D-SCALING・INERT-LOW・CRED-ALLSPLIT は手証明（初等・全称）+ 決定的機械検証。ENDPOINT-LOW は有限計算（p ≤ 400・B = 24・all-split の範囲内・D-SCALING により D ≤ 11 は c>1 も含む全体と一致）。3 予想（ENDPOINT-UNIQUE-D4・ENDPOINT-GAP-589・ENDPOINT-LOW-Q5）は全称主張しない。formReps/classPointsFromReps/analyze は K3395 キット k3gap8.js と同一ロジック。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）
evidence: 手証明（DZ-SPLIT の代数恒等式と場合分け・D-SCALING の rep スケーリングと剰余全単射・INERT-LOW の EQ-LOW 合成・CRED-ALLSPLIT の 4c⁻¹ ≡ 4 mod 8）+ 決定的機械検証（dscale 144 ALL PASS・endplow 253,564 クラス・DZ-SPLIT 476,368 クラス parity 0 違反・|z|>D ⟺ pi=qi 完全一致・決定性: 別 cwd 再実行 byte-identical）
---

# K3412: D/z 分解と不活性スケーリング、端点低 D の完全掃き出し

> 採番注記: 本項目は K3408 として起草したが、K3408/K3409 が w37 round11
> （b1bdfefe 08:27:43Z）に・K3410 が 0645z（0371083b 08:33:13Z）に使用された
> ため K3412 として出版した（母体の all-split スキャンは K3411・旧 K3407）。

## 動機

K3411 の all-split スキャンには 2 つの隙間があった: (1) c > 1（不活性
平方部分を持つ M）のクラスが走査外・(2) 端点側の D スペクトラム未
集計。本項目は両方を閉じ、D/z の構造恒等式を確立する。

## DZ-SPLIT〔全称・初等〕

D = Dx' + Dy'・z = Dy' − Dx'（代数恒等式）。D ≡ z (mod 2) は常に
成立。pi ≠ qi なら |z| ≤ D（端点側では強制）。pi = qi なら
z = −2y_p。K3320 の D = −z は Dy' = 0 ケース。端点恒等式
D = Dy + |X − T|。

## D-SCALING〔全称〕

M = c²M′ ⟹ rep は c 倍 ⟹ クラスは剰余全単射で k 保存対応し、点は
(x,y) = (cx′+δ, cy′)。ゆえに D = c·D′・Dx = c·Dx′。

## INERT-LOW・CRED-ALLSPLIT〔系〕

D ≤ 11 ⟹ c = 1（EQ-LOW との合成）。KERNEL-Q4-D11・DX-4MOD8 は
all-split に帰着。

## ENDPOINT-LOW〔有限計算〕

端点側 D ≤ 12 は 1,536 類すべて q = 5・D ∈ {5,6,8,9} は 0 件。
D=4 は M=425 の B2 形のみ。

## エピステミック状態

4 定理（DZ-SPLIT・D-SCALING・INERT-LOW・CRED-ALLSPLIT）は手証明 +
機械検証済み。ENDPOINT-LOW は有限計算。3 予想は OPEN。機械検証は
決定的（別 cwd 再実行 byte-identical・stdlib のみ）。11×11 空盤は
UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施（repo
checkout なし・慣例開示）。
