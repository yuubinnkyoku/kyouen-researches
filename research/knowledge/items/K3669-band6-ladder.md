---
id: K3669
title: "定理 B6 — 域内バンド z = R−6 の R 普遍閉形式 (TL ラダーの第 6 段) + 補題 PROF (prof6 プロファイル決定性)"
kind: theorem
status: proved
topics: [grundy, residual-games]
aliases: [Theorem B6, band-6 law, in-domain band 6, H(R,X,R-6), prof6, type conditions c0/c1/c2, SIG c2 cap 4 refinement, B5/B4 child-class law]
relations:
- type: builds-on
  target: K3663
  note: 外部入力は B5 (K3663) と B4 (K3662) のみ。band-6 の A 子 = band 5 (B5)、B 子 = band 4 (B4)、C 子 = band 6 @ R−1 (単一 R 帰納)
- type: builds-on
  target: K3662
  note: B4 クラス (W1/E/その他) と SIG 補題 (k=6 インスタンス sig_6)。B6 の prof6 は sig_6 の c2 を cap 4 に精密化
- type: extends
  target: K3660
  note: TL ラダー (band 1 → 2/3/4 → 5 → 6) の第 6 段。K3660 NEXT「z ≤ R−2 の帯」プログラムの継続
- type: related
  target: K3668
  note: 用語の区別: 本項目の「バンド k」(z = R−k, 域内 1 ≤ R ≤ s) は K3668 (旧 K3662-bound4-diagonal) の δ = d−z 対角線「bound−4」(域外) とは別物。交点は s=6, d=0, z=0 のみで双方の主張範囲外
artifacts:
- path: research/experiments/band6-ladder-1645z-20261228/PROOF-B6.md
  role: proof
  note: 手証明のみで完結 (有限列挙に依存しない)。§2 補題 PROF (cap の根拠) + §3 縁 R ≤ 5 + §4.1 排他性・網羅性 (構造事実 F1–F5 と r1 × bW1 の場合分けで全 X にちょうど 1 つのタイプ) + §4.2 mex 解析 (基底 R=6 + 段 R ≥ 7 両パリティ)
- path: research/experiments/band6-ladder-1645z-20261228/law_b6.py
  role: code
  note: 定理の実装 (b5class/b4class/achildren/b6type/law_b6/census)。タイプ条件 c0/c1/c2 の順序付き実装
- path: research/experiments/band6-ladder-1645z-20261228/verify_b6.py
  role: verifier
  note: fail-closed。V1 census s ≤ 16 (12,185 セル bad=0・フォールスルー 0) + V2 縁 R ≤ 5 明示 (4,549 セル + X 非依存行) + V3a 全組成 s ≤ 20 でタイプ条件のちょうど 1 つ成立 (2,713 組成、独立転写との不一致 0) + V3b 360 prof6 プロファイル完全列挙 (343 実現 rep・3,625 engine セル・cap-stretch 0 不一致) + TAMPER 11/11 検出
- path: research/experiments/band6-ladder-1645z-20261228/engine.py
  role: code
  note: pin 952fcdae (band234-ladder / band5-ladder キットと同一 blob)
- path: research/experiments/band6-ladder-1645z-20261228/xcheck_b6.py
  role: verifier
  note: 独立実装 (dict メモ・昇順生成器・PROOF からの独立法則転写・降順正規化込み): s ≤ 20 で 46,014 セル bad=0
- path: research/experiments/band6-ladder-1645z-20261228/xcheck_b6.js
  role: verifier
  note: js エンジン (865b2f71 系 empty-fiber) + 独立法則ポート: s ≤ 20 で 46,014 セル bad=0
- path: research/experiments/band6-ladder-1645z-20261228/output/verify_b6.txt
  role: output
  note: ALL PASS の実行記録
- path: research/experiments/band6-ladder-1645z-20261228/MANIFEST-sha256
  role: manifest
  note: 9 エントリ
date: 2026-12-28
---

## 定理 B6 (域内バンド 6, z = R−6 の R 普遍閉形式)

すべての空でない組成 X、1 ≤ R ≤ s(X) に対し:

- **R = 1, 2, 3, 4 → 1, 0, 1, 0** (X 非依存)
- **R = 5**: H = mex(A ∪ B)、A = {1 if A 子 all-ones else 0}、
  B = {1 if b4class(X∖1) ∈ W1 else 0} (r1 ≥ 1 のとき)。値 ∈ {0,1,2}
- **R ≥ 6**: 値 = T(X) ∈ {0, 1, 2(R mod 2)}。T は B5/B4 子クラスの
  陽な 3 条件 (A 子 = x ≥ 2 のデクリメント → band 5、B 子 = 1 除去 →
  band 4):
  - **T=0** ⟺ [全 A 子 ∈ V1] ∧ [r1 = 0 ∨ B ∈ W1]
  - **T=1** ⟺ [ある A 子 ∉ V1] ∧ [r1 = 0 ∨ B ∉ W1] ∧
    [ある A 子 ∈ V0 ∨ (r1 ≥ 1 ∧ B ∈ E)]
  - **T=2p** ⟺ [ある A 子 ∉ V1 ∨ (r1 ≥ 1 ∧ B ∉ W1)] ∧
    [全 A 子 ∉ V0] ∧ [r1 = 0 ∨ B ∉ E]
  (V1/V0 = B5 の値 1 / 値 0 クラス、W1/E = B4 の値 1 / 値 0 クラス。
  ちょうど 1 つが成立 — 手証明あり)

**系 (補題 PROF)**: 値は prof6(X) = (min(r1,3), min(c2,4), min(c3,2),
min(c4,2), ε5) のみで決まる (プロファイル空間 4×5×3×3×2 = 360、有限)。
SIG 補題 (K3662) の k=6 インスタンス sig_6 から c2 を cap 4 に精密化
(c2 ≥ 4 の詳細は値に非依存)。

### 証明の構造 (PROOF-B6.md・手証明のみで完結)

1. **§2 補題 PROF**: B5/B4 クラスの判定変数の変動幅から cap
   (r1 cap 3 は B 子の M1/M2 区別、c2 cap 4・c3/c4 cap 2 は A 子の
   正確形 (2,1^r)/(3,1^r)/(2,2,1^r)/(2,2,1) の区別、ε5 は ε4(子) の
   評価に必要)。≥4 のパート同士の個数・大小はクラス判定に非依存。
2. **§3 縁 R ≤ 5**: R ≤ 4 は B5/B4 縁 (1,0,1,1... 3→1) からの直接計算、
   R=5 は B5 縁 R'=4 (all-ones→1) と B4 クラス形 R'=4 (W1→1) の mex。
3. **§4.1 排他性・網羅性**: 構造事実 F1 (V0 は r1 ≤ 1 を要求)、
   F2 (B ∈ W1 ⟹ r1 ≥ 2 ⟹ A 子 ∉ V0)、F3 (aV0 ⟹ aNotV1)、
   F4 (B ∈ E ⟹ r1=1 ∧ c2=0)、F5 (aV1 ∧ bE 不可能) のもと、
   r1 = 0 / r1 ≥ 1 ∧ B ∈ W1 / r1 ≥ 1 ∧ B ∉ W1 の場合分けで
   全 X にちょうど 1 つのタイプ条件が成立。
4. **§4.2 mex 解析**: T は X のみで決まるため C 子 (X 保存) は単一 R
   帰納で処理でき、基底 R=6 (C 子なし) + 段 R ≥ 7 (両パリティ) で
   各タイプの値パターン {0, 1, 2p} が再現される。

外部入力は B5 (K3663)・B4 (K3662) とその基底 (OV/TL/B2/B3) のみで、
B6 の証明に有限列挙コンポーネントは不要 (B5 と同じ構成)。

### 構造的な発見

- **r1 ≥ 2 では A 子が V0 に落ちない** (F2): band-6 では T=1 が
  実質 r1 ≤ 1 に限定される。「バンドが深くなると r1 の大きい組成で
  定数 0/1 型が作れなくなる」傾向の実例。一般バンド k での V0 相当
  クラスの r1 閉包は SIG cap との関連で次の課題。
- **順序付き実装での c2 の ¬aV0 節は冗長** (F2/F3 により aV0 なら
  c1 が先に発火): 定理の対称な記述には必要だが、関数としては
  fall-through catch-all になる。TAMPER で no-op であることを確認。
- **C10 ∈ V1 の値への寄与は X=(2,2,1,1) のみ** (そこでは R=6 偶で
  T=0 と T=2p が同値): クラスタンパーとして値検出不能なことを
  機械的に確認 (代わりに C11 除去で 86 セル検出)。

### 検証 (verify_b6.py、ALL PASS)

V1 census s ≤ 16: 12,185 セル bad=0 (フォールスルー 0)。V2 縁:
4,549 セル + X 非依存。V3a: 全組成 2,713 (s ≤ 20) でタイプ条件
ちょうど 1 つ、独立転写 (verify 内 typeconds) と law_b6.b6type の
不一致 0 — この検査が A 子生成の転写バグ (全コピーのデクリメント)
を実際に捕獲した。V3b: 360 プロファイル完全列挙 (343 実現、
s < 6 の 16 プロファイルは vacuous)、3,625 engine セル、
cap-stretch (r1/c2/c3/c4/ε5 の cap 境界 +1) 0 不一致。
TAMPER 11/11 検出 (c0 の aV1/BW1 除去、c1 第 3 条件除去、R5 の
B 値、R4/R3 縁、V0 から C6 除去、W1 から M2 除去、パリティ除去、
V1 から C11 除去、engine C-XOR)。

独立検証: xcheck_b6.py (独立エンジン + 独立法則転写) と
xcheck_b6.js (js エンジン 865b2f71 系) がそれぞれ s ≤ 20 で
46,014 セル bad=0。両エンジン系 (py 952fcdae / js 865b2f71) で
法則が成立。

### 限界・エピステミック状態

- 全称主張の根拠は手証明 (PROOF-B6.md §2–§4)。有限検証 (census・
  プロファイル列挙) は転写エラーの安全網であり、全称の根拠ではない。
- 11×11 には関与しない。verdicts 不消費・全 row adoption-pending
  scratch・WIN/LOSS 判定は chain-owner 専権・check.py/build.py 未実行
  (PC 到達不可・scheduled task)。

### 次の課題

- band-7 (z = R−7) の法則化: 子は band 6 (B6)・band 5 (B5) に。
  クラス数増加のコストと、r1 ≥ 2 での V0 消失 (F2 の一般化:
  band-k で V0 相当 = band-(k−1) の値 0 クラスの r1 閉包) の検証。
- SIG cap の sharpness: ⌊k/2⌋ 最適性の一般 k 証明 (B6 で c2 cap 4 =
  ⌊6/2⌋+1? k=6 での精密化データ点として使用可)。
- 例外族の逆像構造の一般化: band-k の例外族 = band-(k−1)/(k−2)
  例外族の A/B 子逆像 (B6 の c0/c1/c2 がその実例)。
