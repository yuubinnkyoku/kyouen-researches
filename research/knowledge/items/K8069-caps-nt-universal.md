---
id: K8069
title: 定理NT (全称タイなし) — ラダーはΦ(3)と決してタイにならない (D(a) = 2Φ(3)−S(a,1) ∉ [−4,17])、K8067補題NTの全称定理昇格によりK8061予想Cのキャベート完全消去、below-Φ(3)ティア = max{B(a_min−1,q−2), B(2,2)} の無条件確定
kind: theorem
status: proved
topics: [fixed-width, caps-counting, verification]
aliases: []
relations:
- type: extends
  target: K8067
  note: 補題NT (有限検証grade・q≤80×w≤60) を全称定理に昇格。K8067定理BTからタイのキャベートが消え、BT = M (K8061予想C) が無条件で成立
- type: extends
  target: K8061
  note: 予想C「Φ(3)直下ティア = M」が有限検証条件なしの完全な定理として決着 (K8067でNT条件下、本項目で無条件化)
- type: extends
  target: K8053
  note: ラダー厳密単調性の本スコープでの直接再証明 (ΔS ≥ 23 ≥ 1)。L = B(a_min−1) の組立に使用
- type: strengthens
  target: K8062
  note: w=3閾値q*_jのiff文から境界タイの場合を除去 (B = Φ(3)が起こらないので q ≥ q*_j は曖昧さのない厳密越え)
- type: connects
  target: K8066
  note: w≥4ケースマップの部品 (a ≤ q−5 の侵入者なし)。注: 初版は「w≥4では全rungがΦ(3)未満 → L = B(q−3,q−2)」と誤記、同日訂正済み (rung (3,1)はt ≥ T1(w)で超え、rung (2,1)は常に超える)。正しいマップは系R21とケースマップ参照
- type: connects
  target: K8068
  note: 並走x1-wedgeキット (rung (3,1)閾値 T1(w): T1(3)=9, T1(4)=17, T1(w)=2w²−6w+10)。a_minケースマップのw≥4側の部品、engineで独立再現 (N10)
- type: related
  target: K8070
  note: 並走xedgeキット (X ∉ {0,1}・rung (3,1)タイなし・U4ケースマップ完全閉包)。本項目のpush (19:39:37Z) の31秒後に彼らが同番号でpushしてK8070へ再採番。彼らの主定理 (rung (3,1)のタイなし) は本項目定理NT帰結1のj=1特例として含まれ、NTのギャップ (num ∉ [−17,4]、num = S−2Φ(3)) は彼らの値域隙間 num₁ ∉ [−6,1] より両側で厳密に強い。証明は独立 (彼らはK8068ジャンプ構造のアセンブリ、本項目はラダーステップ帰納) ・U4閉包という互補の主張は本項目が含まない。交叉確認として記録
artifacts:
- path: research/experiments/caps-nt-universal-20261229/README.md
  role: proof
  note: 手証明 (補題A・補題B・帰納) + 系R21 + a_minケースマップ + 初版w≥4 remarksの同日訂正ブロック + スコープ明記
- path: research/experiments/caps-nt-universal-20261229/scripts/verify_nt_universal.py
  role: verifier
  note: N1-N10 fail-closed 機械検証 (ΔS恒等式 vs engine・項別下界・D(0)閉形式・w≥4 Pascal境界・w=3厳密ステップ恒等式・結論回帰・BT=M全列挙・R21・ケースマップ)
- path: research/experiments/caps-nt-universal-20261229/output/nt_universal_verification.json
  role: data
  note: 全ゲート詳細
- path: research/experiments/caps-nt-universal-20261229/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ
scope: "行プロファイル軸。定理NT・補題A・補題B・帰結1-4は全 q≥4・w≥3・0≤a≤q−3 の全称定理 (手証明 + 全リンクのengine対照)。有限スキャン (N2, N6) は証明済み主張の回帰検査であって証明の根拠ではない。d=1・d=0、w=2、q≤3、a_minの閉形式値 (K8059/K8062領域)、11×11、ゲーム勝敗には主張しない。CAPS verdict は消費しない。"
evidence: "手証明 (README完全記述) + 機械検証: N1 ΔS恒等式 vs engine 4914点・ΔS≥23等号は(4,3,0)のみ、N2 項別下界 178,640点、N3 D(0)閉形式 vs engine 2072点、N4 w≥4 Pascal境界 D(0)≥36 (最小境界値36)、N5 w=3 f恒等式197点・f(3)=18・厳密有理ステップ恒等式 t=3..300・ステップ≥22t+1 (観測最小85)、N6 結論回帰 178,640点ギャップ違反0・engineタイ0 (q=4..40×w=3..20)・min正D=18・max負D=−5・min D(0)=18、N7 無条件BT=M全列挙92レース、N8 L=B(a_min−1) 92レース・a_min=0事例0、N9 系R21 D(q−3)閉形式 vs engine 2072点・≤−5・engine B(q−3,q−2)≥Φ(3)+2 (max D(q−3)=−5)、N10 ケースマップ w≥4 938点 (w=4..12, t≤T1(w)+3)・w=3 296点。"
---

q ≥ 4 (t = q−1)、w ≥ 3、N = t(w−1)。K8067 が有限検証gradeで残した
補題NT (タイなし・ギャップ) を全称定理に昇格し、K8061 予想C の最後の
キャベートを消す (K8067 の続き)。

**定理NT (全称)**: D(a) := 2Φ(3) − S(a,1) (S(a,1) = ラダーrung
(a, q−2, (q−1)^{w−2}) の raw_S) はすべての 0 ≤ a ≤ q−3 で

  D(a) ∉ [−4, 17]   (正なら ≥ 18、負なら ≤ −5)

**帰結 (いずれも全称)**:
1. **タイ全否定**: B(a, q−2) ≠ Φ(3) (B = Φ(3) ⟺ S ∈ {2Φ(3), 2Φ(3)+1}
   ⟺ D ∈ {0,−1}、ギャップが両方を排除)。
2. **a_min ≥ 1** (a_min := min{a : B(a,q−2) > Φ(3)} が存在する限り)。
3. **L = B(a_min−1, q−2)** (Φ(3)未満最大ラダー値は交差直下のrung)。
4. **K8067定理BT = K8061のMが無条件で成立**:
   below-Φ(3)ティア = max{B(a_min−1, q−2), B(2,2)}。予想C 完全決着。

**系R21 (全称、一行)**: a = q−3 (最上rung (2,1)) で
D(q−3) = 5 − C(N−2,t−1) − (t−2)C(N−2,t−2) ≤ 5 − 6 − 4 = −5、
よって **B(q−3, q−2) ≥ Φ(3)+2 > Φ(3) が常に成立** (q≥4, w≥3)。
ラダーは常に少なくとも1つのrungがΦ(3)超過: **a_min は常に存在し、
L は決して −∞ にならない** (帰結3の「rung超過なし」枝は発生しない)。
(侵入者解析のj=0側。K8059のrank = q − a* の基線+3に暗黙に含まれて
いた内容を一行全称証明で明示化。)

**a_minケースマップ (K8066 + K8068-x1 + R21の合成、各部品をN10で
engine再検証)**:
- w=3: a_min = q − 3 − j*(q) (j*(q) = #{j ∈ 1..10 : q ≥ q*_j}、K8062
  閾値、q=4..299で回帰検証)。
- w≥4, t < T1(w): 超過はrung (2,1)のみ、a_min = q−3、L = B(q−4, q−2)、
  below-Φ(3)ティア = max{B(q−4,q−2), B(2,2)}。
- w≥4, t ≥ T1(w): rung (2,1)・(3,1)が超過、a ≤ q−5は超過なし
  (K8066)、a_min = q−4、L = B(q−5, q−2)、below-Φ(3)ティア =
  max{B(q−5,q−2), B(2,2)}。T1(3)=9, T1(4)=17, T1(w)=2w²−6w+10 (w≥5)
  (x1-wedge K8068、w=4..12でengine独立再現)。

**訂正 (2026-12-29同日、依存利用前に)**: 初版は「w≥4では (K8066)
全rungがΦ(3)未満なので L = B(q−3, q−2)」と誤記していた。二重に誤り:
K8066はrung (j+2,1) の j≥2 (a ≤ q−5) のみをカバーし、rung (3,1)
(a = q−4) はt ≥ T1(w)で超過 (x1-wedge)、最上rung (2,1) (a = q−3) は
常に超過 (系R21)。定理NT・補題A・補題B・帰結1-4は影響なし (誤remark
は未使用)。

**証明 (2補題 + 帰納)**:

**補題A (ステップ、全称)**: ΔS(a) = S(a+1,1) − S(a,1) =
C(N−1,t−1) + 2C(N−t+a,t−1) + (t−1)C(N−t+a,t−2) + 1 ≥ 23、
等号は (t,w,a) = (3,3,0) のみ。導出: S(a,1) のa依存は aC(N−1,t−1)+a と
g(m) = 2C(m,t)+(t−1)C(m,t−1) (m = N−t+a) のみで、Pascalより
g(m+1)−g(m) = 2C(m,t−1)+(t−1)C(m,t−2)。下界は項別 (各項は t, w, a の
各変数について単調非減少、コーナー t=3,w=3,a=0 で最小):
C(N−1,t−1) ≥ C(2t−1,t−1) ≥ 10、2C(N−t+a,t−1) ≥ 2C(t+a,t−1) ≥ 6、
(t−1)C(N−t+a,t−2) ≥ 2C(3,1) = 6、+1。

**補題B (基底、全称)**: D(0) = 2C(N−2,t) + 2(t−2)C(N−2,t−1) −
2C(N−t,t) − (t−1)C(N−t,t−1) + t + 3 ≥ 18、等号は (t,w) = (3,3)。
w≥4: グループ化とPascal (C(N−2,t) = C(N−3,t)+C(N−3,t−1)、N−t ≤ N−3)
で D(0) ≥ 2C(N−3,t−1) + t + 3 ≥ 2·15 + 6 = 36。
w=3: D(0) = f(t) = 2C(2t−2,t) + 2(t−2)C(2t−2,t−1) − t² + 2t + 1、
f(3) = 18。B(t) = C(2t−2,t−1) ≥ 6 と C(2t−2,t) = ((t−1)/t)B(t)、
B(t+1) = ((4t−2)/t)B(t) より
f(t+1)−f(t) = (2B(t)/t)(3t²−t−3+6/(t+1)) − 2t + 1 ≥ (12/t)·2t² − 2t + 1
= 22t + 1 > 0 (t ≥ 3)。f は厳密増加で f(t) ≥ 18。

**帰納**: D(0) ≥ 18 (補題B)。D(a) ≥ 18 ⟹ D(a+1) = D(a) − ΔS(a) ≤
18 − 23 = −5 (補題A)。D(a) ≤ −5 ⟹ D(a+1) < −5。よって全aで
D(a) ∈ (−∞,−5] ∪ [18,∞)。∎

主張しないこと: a_min の閉形式 (K8059/K8062領域)、d=1・d=0クラス、w=2、
q ≤ 3、11×11、ゲーム勝敗。有限スキャンは回帰検査で証明の根拠ではない。

[証明・検証](../../experiments/caps-nt-universal-20261229/README.md)
