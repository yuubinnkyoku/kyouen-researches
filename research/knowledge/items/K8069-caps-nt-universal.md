---
id: K8069
title: 定理NT (全称タイなし) の校正 — 帰納ステップに論理的ギャップ (D(a) ≥ 18 ⟹ D(a+1) ≤ −5 は D(a) ≤ 18 を必要とし、D(a) > 18 は主要事例)。主張は conjectured に降格 (広域有限再検証で支持、反証なし)。帰結1-4は w≥4 で NT 不要のサルベージアセンブリにより全称復元、w=3 は rung j ≤ 12 まで
kind: theorem
status: conjectured
topics: [fixed-width, caps-counting, verification]
aliases: []
relations:
- type: extends
  target: K8067
  note: 補題NT (有限検証grade・q≤80×w≤60) の全称定理昇格を主張したが帰納にギャップ (下記訂正)。K8067定理BTは元々「NT条件下」と正しく記述されており無傷。条件は w≥4 では監査キット §3 のサルベージで供給された
- type: extends
  target: K8061
  note: 予想C「Φ(3)直下ティア = M」: w≥4 ではサルベージ経由で無条件成立。w=3 は rung j≥13 のタイ有無に条件付き
- type: extends
  target: K8053
  note: ラダー厳密単調性の本スコープでの直接再証明 (ΔS ≥ 23 ≥ 1)。補題Aはギャップの影響を受けない独立な全称命題 (監査キット A3回帰)
- type: strengthens
  target: K8062
  note: w=3閾値q*_jのiff文から境界タイの場合を除去 — この主張は rung j ≤ 12 (K8062/K8073/K8074/K8075) では彼ら自身の二分法で成立、j ≥ 13 は未解決
- type: connects
  target: K8066
  note: w≥4サルベージの部品 (a ≤ q−5 の侵入者なし・num ≤ −8)。注: 初版は「w≥4では全rungがΦ(3)未満 → L = B(q−3,q−2)」と誤記、同日訂正済み
- type: connects
  target: K8068
  note: サルベージの部品 (rung (3,1)閾値 T1(w)、証明は変数分離型H₁解析でNT不使用)
- type: connects
  target: K8070
  note: サルベージの部品 (X ∉ {0,1}・num₁ ∉ [−6,1]・rung (3,1)タイなし)。K8070自体はK8068ジャンプ構造のアセンブリでNT非依存、無傷
- type: related
  target: K8072
  note: 下流: 組立step1が「K8069定理BT無条件」を引用。w≥4ではサルベージが同役割を果たすため結論は実質無傷、引用の再錨定めが必要 (監査キット §5)
- type: related
  target: K8073
  note: 下流: w=3 cross(j) 二分法 (j=5..12) は独自Sturm解析でNT非依存、無傷
- type: related
  target: K8074
  note: 下流: q*_11 決定は独自二分法に基づき無傷。「w=3ラダー全体タイなし」を引用していれば j ≥ 13 条件付きに修正要
- type: related
  target: K8075
  note: 下流: q*_12 決定は独自二分法に基づき無傷。同上の条件付き修正要
artifacts:
- path: research/experiments/caps-nt-universal-20261229/README.md
  role: proof
  note: 手証明 (補題A・補題B・帰納) + 系R21 + a_minケースマップ + 初版w≥4 remarksの同日訂正ブロック + スコープ明記。帰納段に論理的ギャップあり (監査キットで指摘、下記訂正)
- path: research/experiments/caps-nt-universal-20261229/scripts/verify_nt_universal.py
  role: verifier
  note: N1-N10 fail-closed 機械検証。N6 (結論回帰 178,640点・窓内0) は主張の有限回帰検査であり、ギャップのある帰納の代替証拠にはならない点に注意
- path: research/experiments/caps-nt-universal-20261229/output/nt_universal_verification.json
  role: data
  note: 全ゲート詳細
- path: research/experiments/caps-nt-universal-20261229/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ
- path: research/experiments/caps-nt-induction-audit-20261229/README.md
  role: proof
  note: 校正キット: ギャップの精密記述 + (5,3,0)反例 + D>18センサス (16,091/17,020点) + 広域再検証 (171,114点・窓内0・交差4,332件すべて着地≤−5) + w≥4サルベージアセンブリ (K8066+K8070+K8068+R21+補題B) + w=3現状 (j≤12全称、j≥13未解決) + 下流影響リスト
- path: research/experiments/caps-nt-induction-audit-20261229/scripts/verify_nt_induction_audit.py
  role: verifier
  note: A1-A4 fail-closed 9ゲート ALL PASS (反例engine直確認・閉形式錨・広域スキャン・サルベージ部品回帰・w≥4タイなし29,070rung・ケースマップ324レース・w=3スキャン44,550rung)
- path: research/experiments/caps-nt-induction-audit-20261229/output/nt_induction_audit_verification.json
  role: data
  note: 全ゲート詳細
- path: research/experiments/caps-nt-induction-audit-20261229/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ
scope: "行プロファイル軸。定理NTはconjecturedに降格 (全 q≥4・w≥3・0≤a≤q−3 で D(a) ∉ [−4,17] という主張は未証明、q≤79×w≤59で有限支持)。帰結1-4は w≥4 ではサルベージにより全称定理として成立、w=3 では rung j≤12 (q ≤ q*_13 周辺) で成立・j≥13 は未解決。d=1・d=0、w=2、q≤3、a_minの閉形式値、11×11、ゲーム勝敗には主張しない。CAPS verdict は消費しない。"
evidence: "監査キット機械検証 A1-A4 ALL PASS: A1 反例 (5,3,0) D(0)=103/D(1)=41 engine直確認・D>18センサス 16,091/17,020点 (q≤40,w≤25)、A2 広域再検証 171,114点 (q=4..79×w=3..59) 窓内違反0・交差4,332件 max着地−5・min正D=18・max負D=−5、A3i K8066回帰 3,159点 (num≤−8)、A3ii K8070回帰 468点 (num₁∉[−6,1])、A3iii R21回帰 481点 (D(q−3)≤−5)、A3iv 補題B回帰 481点 (D(0)≥18・閉形式一致)、A3v w≥4タイなし 29,070rung (q=4..60×w=4..20) 0タイ、A3vi a_minケースマップ 324レース、A4 w=3タイなし 44,550rung (q=4..300) 0タイ。旧キットN1-N10も参照 (ただしN6は有限回帰検査であり証明根拠ではない)。"
---

**訂正 (2026-12-29 同日第2回、監査キット caps-nt-induction-audit-20261229
にて発見・検証)**: 本項目の帰納証明に論理的ギャップがある。**status:
proved → conjectured**。

帰納段「D(a) ≥ 18 ⟹ D(a+1) = D(a) − ΔS(a) ≤ 18 − 23 = −5」は誤り:
D(a) ≥ 18 と ΔS(a) ≥ 23 から従うのは D(a+1) ≤ D(a) − 23 であり、
≤ −5 を得るには D(a) ≤ 18 が必要。D(a) > 18 では D(a+1) ≤ 18 しか
得られず禁止窓 [−4,17] を含む。反例 (q,w,a) = (5,3,0): D(0) = 103 ≥ 18
なのに D(1) = 41 > −5 (含意が偽)。D(a) > 18 は q≤40×w≤25 で
16,091/17,020 点 (94.5%) を占める主要事例。補題A・補題B・系R21 は独立な
全称命題として無傷。技術レッスン「窓スキップはステップ幅帰納で全称化可能」
も撤回。

**主張 D(a) ∉ [−4,17] 自体は反証されていない**: q=4..79 × w=3..59
(171,114点) で窓内 0、交差 4,332 件すべて着地 ≤ −5、min 正 D = 18、
max 負 D = −5 (有限・ラベル付き)。conjectured として継続追跡する。

**帰結の復元 (w ≥ 4、全称、NT不要)**: タイなし・a_min ≥ 1・L = B(a_min−1)・
BT = M は、K8066 (rungs a ≤ q−5: num ≤ −8) + K8070 (rung (3,1):
num₁ ∉ [−6,1]) + K8068 (閾値 T1(w)) + 系R21 (rung (2,1) 常に超過) +
補題B (D(0) ≥ 18、q=4 の rung (3,1)=rung 0 を含む) のアセンブリで
w ≥ 4 において無条件に成立 (監査キット §3、engine回帰付き)。
w = 3 は rung j ≤ 12 まで per-rung 二分法 (K8062/K8073/K8074/K8075) で
タイなし、j ≥ 13 は未解決 (NT がカバーするはずだった領域)。

---

以下は初版本文 (帰納段のギャップ以外は有効。補題A・補題B・系R21・
ケースマップの記述は監査キットで回帰検証済み)。

q ≥ 4 (t = q−1)、w ≥ 3、N = t(w−1)。K8067 が有限検証gradeで残した
補題NT (タイなし・ギャップ) を全称定理に昇格し、K8061 予想C の最後の
キャベートを消す (K8067 の続き) — と主張したが、帰納にギャップ
(上記訂正)。

**定理NT (conjectured、旧: proved)**: D(a) := 2Φ(3) − S(a,1)
(S(a,1) = ラダーrung (a, q−2, (q−1)^{w−2}) の raw_S) はすべての
0 ≤ a ≤ q−3 で

  D(a) ∉ [−4, 17]   (正なら ≥ 18、負なら ≤ −5)

**帰結 (w ≥ 4 で全称成立、上記サルベージ)**:
1. **タイ全否定**: B(a, q−2) ≠ Φ(3) (B = Φ(3) ⟺ S ∈ {2Φ(3), 2Φ(3)+1}
   ⟺ D ∈ {0,−1}、ギャップが両方を排除)。
2. **a_min ≥ 1** (a_min := min{a : B(a,q−2) > Φ(3)} が存在する限り)。
3. **L = B(a_min−1, q−2)** (Φ(3)未満最大ラダー値は交差直下のrung)。
4. **K8067定理BT = K8061のM**: below-Φ(3)ティア = max{B(a_min−1, q−2), B(2,2)}。

**系R21 (全称、一行、無傷)**: a = q−3 (最上rung (2,1)) で
D(q−3) = 5 − C(N−2,t−1) − (t−2)C(N−2,t−2) ≤ 5 − 6 − 4 = −5、
よって **B(q−3, q−2) ≥ Φ(3)+2 > Φ(3) が常に成立** (q≥4, w≥3)。
ラダーは常に少なくとも1つのrungがΦ(3)超過: **a_min は常に存在し、
L は決して −∞ にならない**。

**a_minケースマップ (K8066 + K8068-x1 + R21の合成、監査キット A3vi で
engine再検証、w≥4ではNT不要)**:
- w=3: a_min = q − 3 − j*(q) (j*(q) = #{j ∈ 1..12 : q ≥ q*_j}、
  K8062/K8074/K8075 閾値。j ≥ 13 の寄与は未解決)。
- w≥4, t < T1(w): 超過はrung (2,1)のみ、a_min = q−3、L = B(q−4, q−2)、
  below-Φ(3)ティア = max{B(q−4,q−2), B(2,2)}。
- w≥4, t ≥ T1(w): rung (2,1)・(3,1)が超過、a ≤ q−5は超過なし
  (K8066)、a_min = q−4、L = B(q−5, q−2)、below-Φ(3)ティア =
  max{B(q−5,q−2), B(2,2)}。T1(3)=9, T1(4)=17, T1(w)=2w²−6w+10 (w≥5)
  (x1-wedge K8068)。

**訂正 (第1回、2026-12-29同日)**: 初版は「w≥4では (K8066) 全rungが
Φ(3)未満なので L = B(q−3, q−2)」と誤記していた。二重に誤り:
K8066はrung (j+2,1) の j≥2 (a ≤ q−5) のみをカバーし、rung (3,1)
(a = q−4) はt ≥ T1(w)で超過 (x1-wedge)、最上rung (2,1) (a = q−3) は
常に超過 (系R21)。

**証明 (2補題 + 帰納) — 帰納段にギャップ、補題は無傷**:

**補題A (ステップ、全称、無傷)**: ΔS(a) = S(a+1,1) − S(a,1) =
C(N−1,t−1) + 2C(N−t+a,t−1) + (t−1)C(N−t+a,t−2) + 1 ≥ 23、
等号は (t,w,a) = (3,3,0) のみ。導出: S(a,1) のa依存は aC(N−1,t−1)+a と
g(m) = 2C(m,t)+(t−1)C(m,t−1) (m = N−t+a) のみで、Pascalより
g(m+1)−g(m) = 2C(m,t−1)+(t−1)C(m,t−2)。下界は項別 (コーナー t=3,w=3,a=0)。

**補題B (基底、全称、無傷)**: D(0) = 2C(N−2,t) + 2(t−2)C(N−2,t−1) −
2C(N−t,t) − (t−1)C(N−t,t−1) + t + 3 ≥ 18、等号は (t,w) = (3,3)。
w≥4: D(0) ≥ 2C(N−3,t−1) + t + 3 ≥ 36。w=3: f(t) = 2C(2t−2,t) +
2(t−2)C(2t−2,t−1) − t² + 2t + 1、f(3) = 18、f は厳密増加。

**帰納 (ギャップあり、上記訂正参照)**: D(0) ≥ 18 (補題B)。
D(a) ≥ 18 ⟹ D(a+1) = D(a) − ΔS(a) ≤ 18 − 23 = −5 (補題A) —
この含意は D(a) ≤ 18 を必要とし、D(a) > 18 (主要事例) で失敗する。
帰納は D(a) ∉ [−4,17] を確立しない。

主張しないこと: 定理NTの全称性 (conjectured)、w=3 の rung j ≥ 13、
a_min の閉形式 (K8059/K8062領域)、d=1・d=0クラス、w=2、q ≤ 3、11×11、
ゲーム勝敗。有限スキャンは回帰検査で証明の根拠ではない。

[監査・検証](../../experiments/caps-nt-induction-audit-20261229/README.md)
[初版証明・検証](../../experiments/caps-nt-universal-20261229/README.md)
