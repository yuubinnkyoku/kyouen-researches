---
id: K3671
title: "定理 B7 — 域内バンド z = R−7 の R 普遍閉形式 (TL ラダーの第 7 段、子の「タイプ」参照の最初のバンド) + 分離補題 S1–S4 (2880 プロファイル完全列挙)"
kind: theorem
status: proved
topics: [grundy, residual-games]
aliases: [Theorem B7, band-7 law, in-domain band 7, H(R,X,R-7), sibling separation S1-S4, B6-type reference, pi-profile cap 5]
relations:
- type: builds-on
  target: K3669
  note: 外部入力は B6 (K3669) と B5 (K3663)。band-7 の A 子 = band 6 (B6 タイプ t6 ∈ {0,1,2})、B 子 = band 5 (B5 クラス)、C 子 = band 7 @ R−1 (単一 R 帰納)。B7 は子の値でなく B6 の「タイプ」(c0/c1/c2) を参照する最初のバンド
- type: builds-on
  target: K3663
  note: B 子 (X∖1) の値は B5 クラス (V1/V0/V2、all-ones C1 を V1 に含む) で決まる
- type: builds-on
  target: K3662
  note: B4/B2/B3 基底 (B6 経由) と SIG 補題。B7 の X プロファイル π = (min(r1,4), min(c2,5), min(c3,3), min(c4,3), min(c5,2), ε6) は SIG の band-7 インスタンスを c2 cap 5・c5 cap 2 に精密化 (プロファイル空間 2880)
- type: extends
  target: K3660
  note: TL ラダー (band 1 → 2/3/4 → 5 → 6 → 7) の第 7 段。K3660 NEXT「z ≤ R−2 の帯」プログラムの継続
artifacts:
- path: research/experiments/band7-ladder-1707z-20261228/PROOF-B7.md
  role: proof
  note: 手 mex 解析・縁・cap 補題は手証明。排他性・網羅性は手場合分け + 分離補題 S1–S4 (cap 補題により商写像が全組成を被覆するため、2880 プロファイル完全列挙 = 完全証明コンポーネント)
- path: research/experiments/band7-ladder-1707z-20261228/law_b7.py
  role: code
  note: 定理の実装 (b5kind/law_b7/census)。law_b6 (pin 00a7a461) を import
- path: research/experiments/band7-ladder-1707z-20261228/verify_b7.py
  role: verifier
  note: fail-closed。V1 census s ≤ 16 (12,185 セル bad=0) + V2 縁 R ≤ 6 (5,445 セル) + V3a 全組成 s ≤ 20 独立転写照合 (2,713 組成、不一致 0・ちょうど 1 条件) + V3b 2880 プロファイル完全列挙 (S1–S4 違反 0 + EX ちょうど 1 + 代表元 engine 照合 22,184 セル) + TAMPER 11/11 検出
- path: research/experiments/band7-ladder-1707z-20261228/check_s1234.py
  role: verifier
  note: S1–S4 + EX の独立スタンドアロン列挙スクリプト (2879 実現プロファイル、違反 0)
- path: research/experiments/band7-ladder-1707z-20261228/engine.py
  role: code
  note: pin 952fcdae (band234/band5/band6 ラダーキットと同一 blob)
- path: research/experiments/band7-ladder-1707z-20261228/xcheck_b7.py
  role: verifier
  note: 独立実装 (dict メモ・昇順生成器・自前 B5/B4 クラス表・自前 t6 (PROOF-B6 §4 転写)・自前 B6@R'=5 mex 式): s ≤ 20 で 46,014 セル bad=0
- path: research/experiments/band7-ladder-1707z-20261228/xcheck_b7.js
  role: verifier
  note: js エンジン (865b2f71 系 empty-fiber) + 独立法則ポート (排他性 n≠1 で fail): s ≤ 20 で 46,014 セル bad=0
- path: research/experiments/band7-ladder-1707z-20261228/output/verify_b7.txt
  role: output
  note: ALL PASS の実行記録 (TAMPER 11/11 含む)
- path: research/experiments/band7-ladder-1707z-20261228/output/census_b7_s24.txt
  role: output
  note: census s ≤ 24: 151,355 セル bad=0・フォールスルー 0
- path: research/experiments/band7-ladder-1707z-20261228/output/xcheck_b7_py.txt
  role: output
- path: research/experiments/band7-ladder-1707z-20261228/output/xcheck_b7_js.txt
  role: output
- path: research/experiments/band7-ladder-1707z-20261228/MANIFEST-sha256
  role: manifest
  note: 12 エントリ
date: 2026-12-28
---

## 定理 B7 (域内バンド 7, z = R−7 の R 普遍閉形式)

すべての空でない組成 X、1 ≤ R ≤ s(X) に対し:

- **R = 1, 2, 3, 4 → 1, 0, 1, 0** (X 非依存)
- **R = 5**: X all-ones のとき 0、それ以外 1
- **R = 6**: H = mex({B6@R'=5 mex式(Y_x)} ∪ {B5@R'=5 クラス値(X∖1)})、
  値 ∈ {0,1,2}
- **R ≥ 7**: 値 = T7(X) ∈ {0, 1, 2(R mod 2)}。T = {t6(Y_x)} (A 子の
  B6 タイプ集合、空也可)、bV1/bV0 = [B5class(X∖1) ∈ V1 (all-ones C1
  含む) / V0] として、ちょうど 1 つが成立:
  - **c0 (→0)** ⟺ [T ⊆ {1}] ∧ [r1 = 0 ∨ bV1]
  - **c1 (→1)** ⟺ [1 ∉ T] ∧ [r1 = 0 ∨ ¬bV1]
  - **c2 (→2(R mod 2))** ⟺ [2 ∈ T] ∧ [0 ∉ T] ∧ [r1 = 0 ∨ ¬bV0] ∧
    [1 ∈ T ∨ (r1 ≥ 1 ∧ bV1)]

**系**: 値は π(X) = (min(r1,4), min(c2,5), min(c3,3), min(c4,3),
min(c5,2), ε6) のみで決まる (プロファイル空間 2880、有限)。
t6 は prof6 で決まり (K3669 補題 PROF)、B5 クラス・A 子存在性も
π で決まる (cap 補題、手証明)。

### 証明の構造 (PROOF-B7.md)

1. **§2 cap 補題 (手)**: π → (各 A 子の prof6、B 子の B5 クラス、
   A 子の値の集合) が well-defined。子の prof6 変動幅解析
   (r1+ [x=2]、c2−[x=2]+[x=3]、…、ε5) と x ≥ 6 の子の同一 prof6。
2. **§3 縁 R ≤ 6 (手)**: R ≤ 4 は B6/B5 縁から直接、R=5 は
   all-ones 分析、R=6 は B6@R'=5 mex 式 ∪ B5@R'=5 クラス形の mex。
3. **§4.1 排他性・網羅性**: 分離補題 S1 (T に 0 と 1 の混在不可)・
   S2 (0 ∈ T ∧ r1 ≥ 1 ⟹ ¬bV1)・S3 (T={1} ∧ r1 ≥ 1 ⟹ bV1)・
   S4 (1,2 ∈ T ⟹ ¬bV0) のもと手場合分け (r1=0 / all-ones /
   T={1} / T={2} / T ∋ 0 / T={1,2}) でちょうど 1 条件。
   **S1–S4 自体は cap 補題により 2880 プロファイル完全列挙で証明**
   (商写像が全組成を被覆するため完全証明; check_s1234.py 2879 実現
   プロファイル違反 0、verify V3b でも再実装)。
4. **§4.2 mex 解析 (手)**: 基底 R=7 (z=0、C 子なし、q=0 で t6=2 の
   子の値が 0 になり mex が {0,1} に閉じる) + 段 R ≥ 8 両パリティで
   各タイプの値 {0, 1, 2p} が再現。単一 R 帰納。

外部入力は B6 (K3669)・B5 (K3663) のみ (その基底 B4/B2/B3・OV・TL
を経由)。B6 と異なり、排他性・網羅性の根拠に有限完全列挙コンポーネント
(S1–S4 の 2880 プロファイル) を含む — 手場合分けの分岐前提が
B6 の構造事実 F1–F5 より複雑なため。

### 構造的な発見

- **band 7 は子の「クラス」でなく「タイプ」で書かれる最初のバンド**:
  band 4/5/6 の法則は子の B5/B4 クラスで書けたが、B7 は A 子の
  B6 タイプ (c0/c1/c2) を参照する。ラダーが深くなると参照する子法則の
  抽象度が上がる (クラス → タイプ)。band 8 は「タイプのタイプ」
  (T7 の 3 条件を feature とする 2 次分類) になる見込み。
- **R = 7 が縁でなく型領域の基底になる理由**: q = (R−1) mod 2 = 0 で
  t6 = 2 の子の値が 0 になり、C 子がなくても mex が {0,1} に閉じる。
  band-k の基底 R = k の構造は k の偶奇で変わる (k=7 奇は B6 と
  同じく R=k が型領域基底)。
- **順序付き実装の崩壊**: S1–S4 のもと c0 → c1 → else 2p の順序付き
  実装では c2 の 4 条件はすべて自動的に成立 (c2 に到達 = c0/c1 が
  ともに不成立のとき、S1–S4 により全条件が従う)。対称な無順序記述が
  定理の主張であり、verify V3a/V3b (ちょうど 1 条件) と xcheck_b7.js
  (排他性 n≠1 で fail) が独立に保証する。TAMPER の no-op 教訓
  (B6 と同様、c2 全条件と c0 の bV1 は順序付きでは検出不能) を
  docstring に記録。
- **S1–S4 の位置づけ**: band 6 の F1–F5 (手証明可能な構造事実) に
  対応する兄弟分離が band 7 では手では閉じきれず、2880 プロファイル
  完全列挙 (cap 補題により全称) で閉じた。band-k の兄弟分離補題の
  「手証明可能性の境界」のデータ点。

### 検証 (verify_b7.py、ALL PASS)

V1 census s ≤ 16: 12,185 セル bad=0 (フォールスルー 0)。V2 縁:
5,445 セル + X 非依存行。V3a: 全組成 2,713 (s ≤ 20) で独立転写との
不一致 0 + ちょうど 1 条件。V3b: 2880 プロファイル完全列挙
(2,879 実現、S1–S4 違反 0、EX ちょうど 1、代表元 engine 照合
22,184 セル)。TAMPER 11/11 検出。追加 census s ≤ 24: 151,355 セル
bad=0。

独立検証: xcheck_b7.py (独立エンジン・独立 B5/B4/t6 転写) と
xcheck_b7.js (js エンジン 865b2f71 系・独立法則ポート) がそれぞれ
s ≤ 20 で 46,014 セル bad=0。両エンジン系 (py 952fcdae /
js 865b2f71) で法則が成立。

### 限界・エピステミック状態

- 全称主張の根拠: §2 cap 補題 (手) + §3 縁 (手) + §4.1 (手場合分け +
  S1–S4 の完全列挙コンポーネント) + §4.2 mex 解析 (手)。census・
  xcheck は転写エラーの安全網であり、S1–S4 以外の全称の根拠ではない。
- 11×11 には関与しない。verdicts 不消費・全 row adoption-pending
  scratch・WIN/LOSS 判定は chain-owner 専権・check.py/build.py 未実行
  (PC 到達不可・scheduled task)。

### 次の課題

- band-8 (z = R−8): A 子 = band 7 (T7 タイプ)・B 子 = band 6 (B6
  タイプ)。「タイプのタイプ」の最初の实例。条件数増加と兄弟分離
  (S1–S4 相当) の一般化が本丸。π の cap 桁上がり (c2 cap 6?) と
  プロファイル空間の膨張 (2880 → 数万) のコスト見積り。
- SIG cap の sharpness (⌊k/2⌋ 一般 k 証明): B6 c2 cap 4 (k=6)・
  B7 c2 cap 5 (k=7) はデータ点。cap の増分が band 毎に +1 かどうか。
- 兄弟分離補題の一般理論: F1–F5 (band 6, 手証明可能) vs S1–S4
  (band 7, 列挙で閉じた) の差はどこから来るか。band-k の分離
  補題が手証明可能になる条件。
