---
id: K8154
title: K8148 実根骨格の独立検証 — 手書き Sturm・CRootOf 隔離の 2 別レーンで 77/78 行完全一致・法則統計完全再現・side rule を jk=14..30 で厳密化 (浮動小数点排除)・積形式多項式恒等式を jk=2..60 で初直接錨止め + コリジェンダム (jk=3 cross 行の端点根二重カウント発見・定理は不影響)
kind: verification
status: verified
topics: [fixed-width, caps-counting, root-structure]
aliases: [root-skeleton-independent, k8148-corrigendum]
relations:
- type: verifies
  target: K8148
  note: Lemma S・系1・系2・センサス・法則統計・side rule・衝突条件を別証明レーン (手書き Sturm・CRootOf 隔離) で独立検証。77/78 行完全一致・法則統計 (flip 2 = cross jk=8,10・最終区間 2 = jk=9 両族・side 378/2・衝突 0/14) 完全再現。jk=3 cross 行に端点根の二重カウントを発見 (コリジェンダム・定理不影響)
- type: related
  target: K8146
  note: V1 レーンで積形式 P = 2^half·B·O_n + FF(t−half−1, fl)·(t²+t−2n−2) と R 商形式の多項式恒等式 (expand 差 = 0) を jk=2..60 両族 118 例で直接確認 (K8148 は半整数点値のみで多項式としては未錨止めだった)
- type: related
  target: K8147
  note: K8145 に対する交叉レーン独立検証と同じパターン (本キットは K8148 が対象)
artifacts:
- path: research/experiments/caps-root-skeleton-independent-20261230/README.md
  role: proof
  note: V0-V6 構成・コリジェンダムの精密な特徴づけ (jk=3 cross: P=(t−3)(t−2)・真値 interval_counts=[1], total_real=2, sign_at_jk=0)・系2 の正しい適用範囲 (jk ≥ 4)
- path: research/experiments/caps-root-skeleton-independent-20261230/scripts/verify_root_skeleton_independent.py
  role: verifier
  note: 手書き Sturm (Poly.div 擬似剰余鎖 + Horner + 独自符号変動カウント・sympy sturm/count_roots 不使用)・CRootOf 隔離・チェックポイント再開機構
- path: research/experiments/caps-root-skeleton-independent-20261230/output/rsi_verification.json
  role: evidence
  note: 全ゲート報告 (all_pass: true・コリジェンダム行修正値を含む)
- path: research/experiments/caps-root-skeleton-independent-20261230/output/rsi_checkpoint.json
  role: evidence
  note: 行ごとの再現データ (78 行手書き Sturm センサス・58 行 CRootOf・side 分類・衝突統計)
- path: research/experiments/caps-root-skeleton-independent-20261230/MANIFEST.sha256
  role: manifest
scope: "K8148 の検証として主張: Lemma S (積形式経由再導出 + 値恒等式再現・jk=2..60 両族 118 例)、積形式と R 商形式の多項式恒等式 (118 例・K8148 未実施の強チェック)、センサス 78 行のうち 77 行の全フィールド完全一致 (手書き Sturm) + 58 行の第 2 アルゴリズム一致 (CRootOf・jk=2..30)、法則統計・windows 78 行完全一致、side rule 378/2・衝突 0/14 の再現 (jk=14..30 は CRootOf 厳密分類で浮動小数点排除・jk=31..40 は nroots 再現)、全行 squarefree 確認。コリジェンダムとして主張: jk=3 cross 行の interval_counts=[2]→[1]・total_real=3→2・sign_at_jk=−1→0 (端点根 t=3 の二重カウント)。主張しないこと: 区間根数上界 2 の全称証明・C1/C2/twos 窓法則の証明 (予想のまま)・jk ≥ 31 の CRootOf 交叉確認・K8148 ファイルの直接修正 (root-skeleton レーンに委ねる)・11×11・ゲーム勝敗。"
evidence: "チェックポイント分割実行 (合計 ~15 分): V0 sha256 3/3・G0 単体テスト 41 ok 2 skip (端点根慣行の明示)・V1 多項式恒等 118/118・V2 Lemma S 経路 118/118・V3 手書き Sturm 77/78 一致 + 1 行コリジェンダム確認 (全行 squarefree)・V4 CRootOf 57/58 一致 + 同 1 行・V5 法則統計・windows 全一致 (k* は isqrt 整数版で全行 float 版と一致)・V6 side 378/2 (bad は jk=40 両族 k=8)・衝突 0/14。ALL GATES PASS。検証器: caps-root-skeleton-independent-20261230"
---

# K8154: K8148 実根骨格の独立検証と jk=3 cross コリジェンダム

## 検証構成 (ALL GATES PASS)

K8147 (K8145 への交叉レーン検証) と同じパターンで、K8148 の主結果を
別証明レーンで再構成した:

1. **V1 (強化)**: 積形式と R 商形式の P の多項式恒等式
   expand(derive_P − product_form) = 0 を jk=2..60 両族 118 例で確認。
   K8148 の Lemma S 検証は半整数点上の値の一致 (fl 点 < deg) のみで、
   多項式としての恒等性は本キットが初めて直接錨止めした。
2. **V2**: Lemma S を積形式経由で再導出 (O_n(k+1/2)=0・FF 全因子負・
   quad_k ≠ 0・符号公式) + K8148 の値恒等式も再現、118 例。
3. **V3**: 手書き Sturm (鎖構成・Horner 評価・符号変動カウントすべて
   独自実装、sympy sturm/count_roots 不使用) で 78 行センサスを再構成、
   **77 行が 9 フィールド完全一致**。全行 squarefree を新規確認。
4. **V4**: CRootOf 実根隔離 (第 2 アルゴリズム) で jk=2..30 両族 58 行、
   **57 行完全一致** (V3 とも全行一致)。
5. **V5**: 法則統計 (偶奇 0 違反・flip_mismatch 2・最終区間 2・
   count_gt2 0・above_jk_not1 []・windows 78 行) が出版と完全一致。
   flip 2 例 = cross jk=8,10 の I_0 追加反転、最終区間 2 例 = jk=9 両族
   (n ≤ 7 境界) で、K8148 README の例外記載と同一。
   反転位置 k* = ⌊√(2n+9/4)−1⌋ は isqrt 整数演算で再計算し全行一致。
6. **V6**: side rule を jk=14..30 は **CRootOf 厳密分類** (窓
   (pole−2/5, pole+2/5) を有理数比較で判定、nroots 排除) で、jk=31..40
   は出版と同一の nroots 法 (再現) で再計算: **side_ok 378 / side_bad 2
   (jk=40 両族・極 k=8 の侵食直後例)・衝突 偽陰性 0 / 偽陽性 14** が
   出版統計と完全一致。

## コリジェンダム: jk=3 cross 行 (定理は不影響)

P^Δ_3(t) = (t−3)(t−2) であり根 t=3 が区間端点 (= jk)。sympy
count_roots の閉区間慣行により出版 census は t=3 を最終区間 [1/2, 3]
と above [3, ∞) の両方で数え、**total_real=3 は真値 2 の二重カウント**。
sign_at_jk=−1 は P(3)=0 が else 節で −1 に写された誤記録。
修正値 ([jk, ∞) 閉の慣行を維持): interval_counts=[1]・above_jk=1・
total_real=2・sign_at_jk=0。全 78 行で端点根はこの 1 行のみ。

- **系2 の適用範囲**: 証明が P(jk) < 0 を前提とするため jk=3 cross
  (P(jk)=0) は適用外。正しくは **jk ≥ 4 両族** (jk=3 num は P(3)<0 で
  成立、jk=2 は P(2)>0 で別符号論法)。
- 散文的影響: K8148 の「P(jk) < 0 (jk=2..40)」は正しくは jk ≥ 4、
  「above_jk = 1 (jk ≥ 3)」は閉区間慣行 + 修正 interval_counts の
  前提で維持可能、「恒等式 156 例」は 118 例の誤記。
- 法則統計・windows・side・衝突は jk=3 cross が fl=0 で適用範囲外
  (V5 で出版と完全一致のため不影響)。

K8148 の定理 (Lemma S・系1・系2) 自体は本検証で強く支持された
(別レーン 2 本 + 値恒等式再現 + 多項式恒等式の直接錨止め)。

[キット](../../experiments/caps-root-skeleton-independent-20261230/README.md)
