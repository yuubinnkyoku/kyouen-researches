---
id: K3438
title: "R2-PRIM（全称: Case-A 原始解は root-2 積分になり得ない・原始性 gcd(kx,2h)=1 は gcd(tb,h)=1 を含意し root-2 積分は h|σ ⟹ m=h² ⟹ tb=h(t+b) ⟹ gcd(tb,h)≥h>1 で矛盾）+ R2-GCD（全称: Case-A root-2 積分解はすべて gcd(tb,h)≥2）+ M-H2-FAM（m=h² 型 root-2 積分解は (t−h)(b−h)=h²・tb=h(t+b) の族・77 実例 h=2..50）+ ROOT2-EXCLUSION の第三独立ルート（積分性段階の排除・witness 条件・A 値順序・CASEB-EMPTY すべて不要）"
kind: theorem
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- gcd
- parity
- search-procedure
aliases:
- R2-PRIM (proved, universal): h >= 2, Case A (m < 2h^2), b > t > h, t = b (mod 2) の (m,n) 系 m+n=(t+h)(b+h), mn=2h^2tb の正整数解で原始性 gcd(kx, 2h)=1 (kx=(tb+h^2) mod 2h) を満たすものは root-2 積分性 2h | m−h(t+b) を満たし得ない。証明: kx ≡ A1 = tb+h^2 (mod h) より gcd(kx,h) = gcd(tb,h)、原始性 ⟹ gcd(tb,h)=1。root-2 積分 ⟹ h|m・m=hσ・σn=2h·tb。m+n への代入を σ 倍して mod h で読むと σ·tb ≡ 0 (mod h)、gcd(tb,h)=1 ⟹ h|σ ⟹ m=h²s、Case A ⟹ s=1 ⟹ m=h² ⟹ n=2tb ⟹ tb=h(t+b) ⟹ gcd(tb,h) = h·gcd(t+b,h) ≥ h ≥ 2 > 1 で矛盾。
- R2-GCD (proved, universal): Case-A root-2 積分解はすべて gcd(tb, h) >= 2（R2-PRIM の補題 A を原始性なしで適用: gcd(tb,h)=1 と仮定すると同じ鎖で矛盾）。
- M-H2-FAM (proved, universal + 77 witnessed instances): 補題 A の証明は「root-2 積分 + gcd(tb,h)=1」が m=h² に帰着することを示す。m=h² の root-2 積分解は (t−h)(b−h)=h²・tb=h(t+b) を満たし gcd(tb,h) ≥ h で非原始。root-1 も積分（2h | tb+h²−m = tb = h(t+b)、t ≡ b (mod 2) より 2 | t+b）。m=h² 型は h 偶のみに存在（h 奇では σ=m/h=h が奇で t ≡ b (mod 2) ⟹ t+b 偶 ⟹ root-2 積分条件 σ ≡ t+b (mod 2) 不成立）。h 偶の実例は t,b も偶で kx = h·((t+b+h) mod 2) = 0 ちょうど（自明に非原始）。h=2..50 で 77 実例（すべて h 偶・root-1 積分・kx=0・族方程式を満たす・r2prim-2-50.json mIsH2FamOk=77=mIsH2 + 追加検証）。
- ROOT2-EXCLUSION-3RD (proved, universal): Case-A witness（原始）の root-2 受理排除の第三の独立ルート。(a) K3434 ROOT2-EXCLUSION-A（A 値順序・m>2h²）、(b) K3433 K-DIV の y3−<0（CASEB-EMPTY 経由）に対し、(c) R2-PRIM は root-2 積分性自体が原始性と両立しないことを示す。witness 受理条件・A 値順序・CASEB-EMPTY のいずれも不要で、積分性の段階での排除として最も強い。K3434 R2ONLY-STRUCTURE の有限観測（root-2-only 618 件 h=2..50 すべて非原始）の全称説明。
relations:
- type: extends
  target: K3434
  note: R2ONLY-STRUCTURE（root-2 積分 ⟺ h|m・σ=m/h 偶数）の有限観測「root-2-only 618 件すべて非原始」を全称定理化。ROOT2-EXCLUSION-A に第三の独立ルートを追加。本項目の kit は K3434 kit（kparam-thm-1050z-20261226）への追加分（scripts/r2prim-check.js・outputs/r2prim-2-50.json・README セクション）
- type: related
  target: K3433
  note: K-DIV の y3−<0（CASEB-EMPTY 経由の root-2 排除）に対する別形式（積分性段階・CASEB-EMPTY 非依存）。K-DIV と R2-PRIM で Case-A 原始 witness の root-1 受理が二重に全称保証される
- type: depends_on
  target: K3432
  note: MN-REDUCE（(m,n) 系・root-2 根公式 2h | m−h(t+b)）と CASEA-WINDOW（Case A の定義 m < 2h²）が前提
artifacts:
- path: research/experiments/kparam-thm-1050z-20261226/README.md
  role: experiment-report
  note: R2-PRIM / R2-GCD / 補題 A / M-H2-FAM の証明全文・ROOT2-EXCLUSION 第三ルートの位置づけ・機械検証（K3434 セクションに追記）
- path: research/experiments/kparam-thm-1050z-20261226/scripts/r2prim-check.js
  role: verification
  note: σ-走査による root-2 積分解全列挙と原始性・gcd(tb,h)・m=h² 族構造の検証器（決定的）
- path: research/experiments/kparam-thm-1050z-20261226/outputs/r2prim-2-50.json
  role: data
  note: h=2..50 の検証結果（nSol=3,266・primR2=0・gcd1=0・mIsH2=77・mIsH2FamOk=77）
- path: research/experiments/kparam-thm-1050z-20261226/MANIFEST-sha256
  role: manifest
  note: キット全ファイルの sha256（K3438 追加分を含む更新版）
scope: 補題 A・R2-GCD・R2-PRIM・M-H2-FAM は手証明（全称・初等・gcd と合同のみ・CASEB-EMPTY と witness 受理条件に非依存）。適用範囲は Case A (m < 2h²) の (m,n) 系正整数解。機械検証（r2prim-check h=2..50・root-2 積分解 3,266 件全列挙）は独立確認であって証明の必要条件ではない。m=h² 型 77 件は族方程式の有限実例確認。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py は repo checkout なしのため未実施
evidence: 手証明（補題 A・R2-GCD・R2-PRIM・M-H2-FAM・ROOT2-EXCLUSION-3RD）+ 機械検証（σ-走査 h=2..50: root-2 積分解 3,266 件全列挙・原始 0 件・gcd(tb,h)=1 の解 0 件・m=h² 型 77 件すべて (t−h)(b−h)=h² かつ tb=h(t+b) を満たす・scan3 の nSol=3,266 と独立実装で一致）+ K3434 R2ONLY-STRUCTURE の root-2-only 618 件非原始の有限観測との整合
---

# K3438: root-2 積分解の非原始性（R2-PRIM）と ROOT2-EXCLUSION の第三ルート

## 概要

K3434 の R2ONLY-STRUCTURE で有限観測した「root-2-only 618 件
（h=2..50）すべて非原始」を全称定理化した。

- **補題 A**: Case-A root-2 積分解で gcd(tb, h) = 1 のものは存在しない
  （root-2 積分 ⟹ h|m・σ·tb ≡ 0 (mod h) ⟹ gcd(tb,h)=1 なら h|σ ⟹
  m=h² ⟹ tb=h(t+b) ⟹ gcd(tb,h) ≥ h > 1 で矛盾）。
- **R2-GCD**: Case-A root-2 積分解はすべて gcd(tb, h) ≥ 2。
- **R2-PRIM**: 原始性は gcd(tb, h) = 1 を含意する
  （kx ≡ A1 ≡ tb+h² (mod h)）ので、Case-A 原始解は root-2 積分に
  なり得ない。
- **M-H2-FAM**: 補題 A の中間構造 m = h² 型は
  (t−h)(b−h) = h²・tb = h(t+b) の族。77 実例（h=2..50）すべて族方程式
  を満たす。
- **ROOT2-EXCLUSION-3RD**: Case-A witness の root-2 受理排除の
  第三の独立ルート。(a) K3434 の A 値順序、(b) K3433 の y3− < 0 に対し、
  (c) R2-PRIM は witness 条件・A 値順序・CASEB-EMPTY すべて不要の
  積分性段階の排除で最も強い。

## 意義

- K3434 の σ-走査の有限観測（618 件非原始）が構造的必然であることが
  確定した。
- Case-A 原始 witness の root-1 受理が K3433 (K-DIV) と本項目で
  二重に全称保証された（K3434 の A 値ルートと合わせ三重）。
- 証明は gcd と合同のみで、CASEB-EMPTY に依存しない自足の議論。

## 未解決（次課題）

1. k の構造特徴付け（K3433/K3434 と共有）。
2. 非原始 witness のスケーリング構造（R2-GCD の gcd(tb,h) ≥ 2 の
   スケーリングでの挙動との関係）。
3. m = h² 型 77 実例の h の特徴付け（(t−h)(b−h) = h² の約数対の
   数え上げ・h ごとの個数公式）。
