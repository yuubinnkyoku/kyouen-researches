---
id: K3510
title: "一般マルチセットmerge定理: z>=sum(X)+1 で H(R;X;z)=v(sum,z,R) (MERGE-GENERAL・|X|>=3混合族を含む・全称proved)・PM-EXACT-IF-1・far-2二分法・pre-merge行制約への全称還元 (残る予想はPM-EXACT-IF-1・far-2位置個数)"
kind: proposition
status: proved
topics: [grundy, residual-games]
aliases:
  - "MERGE-GENERAL (universal conjecture; proved in scope): for EVERY multiset X of tokens >=1 with |X|>=2, s=sum(X), every z >= s+1 and every R >= 0, H(R;X;z) = v(s,z,R) — the fiber collapses to a single token of height s (sum-invariance: the value depends only on (s,z,R), not on the decomposition of X). Instances: |X|=1 trivial (K0832), |X|=2 is the published two-token merge rule x<=z-y-1 -> single_token(x+y) (K3502/K3504, proved), all-ones (1^k) is the merge threshold z>=k+1 (K3509, proved); this item covers all |X|>=3 mixed multisets. Sharpness: the row z=s diverges from v(s,s,.) for every tested X except (1,1) (1577/1578 multisets s<=18), so the threshold is exactly s+1. PROVED IN SCOPE (Scope Theorem, machine + hand): MERGE-GENERAL holds for ALL multisets with sum <= 18, plus (1^a,x) a<=14 x<=12 (s<=26), (2^n) n<=12 (s<=24), and all two-token families with s<=24, for all z>=s+1 and all R — via complete per-X verification of rows z=s+1..s+3 (finite through the K1312 T-CSUM tail) + hand Lemma T (row z-1 => row z for z>=s+2, R-induction) + hand Theorem A (explicit weak constraints on the pre-merge row => row z=s+1) + strong induction on s with the K0832 base. UNIVERSAL REDUCTION (proved, hand): if the pre-merge row h(t):=H(t;X;s) satisfies the explicit constraints — s even: h=0 on even t in [0,s-2] and h != 1 for ALL t; s odd: h=0 on even t in [0,s-1], h != 1 on odd t in [1,s-2], h != 0 on odd t >= s and even t >= s+1 (ranges finite via T-CSUM) — then merge holds for that X (Theorem A gives row s+1, Lemma T chains upward, smaller-sum merge by induction). PM-EXACT-IF-1 (conjecture; complete per X in scope): if 1 in X then h = PM exactly, PM(s,R) = 2 if R odd <= M, 0 if R even <= M, s mod 2 beyond, M=q(s+1). FAR-2 DICHOTOMY (conjecture; complete per X in scope): if 1 not in X then h = PM plus extra 2s at R = M+2k (k>=1) replacing the tail value s mod 2, and NO other deviations (verified for all 367 1-free multisets s<=18; 231 have >=1 far-2, up to 4 for (9,8),(9,9); far-2 count rule OPEN). Consequence: PM-EXACT-IF-1 + FAR-2 form universally => the constraints hold universally => MERGE-GENERAL universally; the remaining gap to a universal proof is exactly the pre-merge row structure. Machine: 719,545 pts bad 0 (D0 engine cross vs v/CF/Hraw, D1/D1b merge rows complete per X, D2 PM-EXACT complete per X, D3 far-2 form complete per X + census, D4 sharpness, D5 constraints, D6 extra families, D7 direct child-value enumeration of the hand-proof premises), tamper battery 4/4 detected, deterministic byte-identical audit || PROMOTED conjectured->proved (2026-12-27 0645z): MERGE-GENERAL is now PROVED UNIVERSALLY by K3519 (UNIVERSAL ROWS Theorem U + Lemma AB closes the L1 descent; assembly via this item's Theorem A/Lemma T + K3511 Theorems R/F/N/G + K0832 base, strong induction on s). PM-EXACT-IF-1 and the far-2 dichotomy positions/count remain CONJECTURES within this item (the near part PM-NEAR is proved; the two-token far-2 count is proved in K3512)" || PM-EXACT-IF-1 COMPLETED (2026-12-27 0745z, K3521): PROVED for ALL has-1 X (|X|>=2) - odd sums by K3520 Theorem OE, even sums by K3521 Theorem PX (B-child mirror argument; the last open class s-even/ones=1/|X|>=3 is closed), two-token subsumed. The far-2 dichotomy min=1 side (K=0, no far-2s) is proved universally. The min>=2 far-2 count rule and PM-COLLAPSE remain conjectures
relations:
- type: depends_on
  target: K0832
  note: 単一トークン閉形式v(x,z,R) (proved)。merge値の正体であり帰納の基底 (|X|=1)
- type: depends_on
  target: K1312
  note: T-CSUM tail定理 (proved)。R >= s+z+n-1 で H = s mod 2 により全per-X検証が有限で完結し、制約範囲も有限化される。Scope Theoremの証明の一部
- type: extends
  target: K3502
  note: 2トークンmerge規則 (x<=z-y-1 -> single_token(x+y)・proved) の|X|>=3一般化。s=x+y と書けば閾値 z>=s+1 は同一
- type: extends
  target: K3509
  note: 全1族merge閾値 z>=k+1 (proved) の一般マルチセット拡張。全1族は s=k なので z>=s+1 は同一
- type: related
  target: K3504
  note: 2トークン族0ボディ橋。merge行の単一トークン帰着の2トークン版前例
- type: related
  target: K1311
  note: T-DB境界行 (k=z+n-2・E=2·max(X)-s)。pre-merge行 z=s のR=2s+n-2点と交差する。接続は未調査
- type: related
  target: K3521
  note: 内部予想PM-EXACT-IF-1が全称で完結 (s奇=K3520 OE・s偶=K3521 PX・2トークン包含)。far-2二分法のmin=1側 (far-2なし) も全称proved
artifacts:
- path: research/experiments/vertical-fiber-general-merge-20261227/verify.js
  role: verifier
  note: 主検証器 (D0-D7・TAMPER・fail-closed・決定的)。719,545点 bad 0・改ざん4種全検知
- path: research/experiments/vertical-fiber-general-merge-20261227/report.md
  role: proof
  note: 正本記録 (命題・Theorem A/Lemma T手証明・制約の明示・電池・観測)
- path: research/experiments/vertical-fiber-general-merge-20261227/output/audit.json
  role: data
  note: 実測値正本 (ALL-PASS・far-2 census 231族収録・2回実行byte-identical)
- path: research/experiments/vertical-fiber-general-merge-20261227/engine.js
  role: verifier
  note: 生残余エンジン (全1族キットとbyte一致・git blob 563e361f...)
- path: research/experiments/vertical-fiber-general-merge-20261227/vtoken.js
  role: verifier
  note: K0832単一トークン閉形式vの転写 (全1族キットとbyte一致)
- path: research/experiments/vertical-fiber-general-merge-20261227/cf.js
  role: verifier
  note: K3509全1族閉形式CF (D0交差検査用・git blob 1e15a6bd...とbyte一致)
- path: research/experiments/vertical-fiber-general-merge-20261227/MANIFEST-sha256
  role: data
  note: kit全ファイルのsha256正本 (bridge検証用)
- path: research/log/2026-12-27-general-multiset-merge.md
  role: log
  note: 実行記録 (選定・経過・教訓)
scope: >-
  κ=1残余ゲームH(R;X;z)の任意マルチセットX (|X|>=2)のmerge領域 z>=sum(X)+1 について
  H(R;X;z)=v(sum(X),z,R) という定理 (universal・proved・2026-12-27 K3519により全称証明)。値が(s,z,R)のみで決まる
  sum不変性を含む。|X|=1 (K0832)・|X|=2 (K3502)・全1族 (K3509) は既provedの特殊例。
  有限範囲 (s<=18の全マルチセット + (1^a,x) a<=14 x<=12 + (2^n) n<=12 + 2トークン s<=24)
  は機械完全検証+手証明 (Theorem A・Lemma T・s帰納) でproved。全称はpre-merge行 z=s の
  明示的制約 (E1/E2/O1-O4) に還元済み (手証明)。PM-EXACT-IF-1 (1を含むXのpre-merge行=PM)
  とfar-2二分法 (1-free Xの逸脱は遠方の2のみ) は有限範囲完全検証済みの構造予想。
  標準11×11の空盤・二石rootは範囲外かつUNKNOWNのまま。
evidence: >-
  機関: 全1族キット出版エンジン (git blob照合byte一致) を任意マルチセットに使用。
  D0: 単一トークン vs v 148,830点・全1族 vs K3509 CF 99,220点・H vs Hraw (空ファイバー
  shortcutなし・混合族) 10,013点、bad 0。D1: merge行 z=s+1..s+3 を s<=18 全分割1578族で
  各X完全検証 (R<=s+z+n-2・tailはK1312 T-CSUM) 177,699点 bad 0。D1b: z=s+4..s+6
  (s<=12) 22,113点 bad 0。D2: PM-EXACT-IF-1 has-1分割1211族各X完全検証 43,933点 bad 0。
  D3: far-2形式 1-free分割367族各X完全検証 12,144点・形式違反0・census 231族をaudit.jsonに
  出版 (最大4 far-2: (9,8),(9,9))。D4: 鋭さ 1577/1578 diverge (例外 (1,1) のみ)。
  D5: 制約 (E1/E2/O1-O4) 全分割1578族 63,095点 bad 0。D6: 追加族 ((1^a,x) a<=14 x<=12・
  (2^n) n<=12・2トークン s<=24) 各X完全検証 42,812点 bad 0。D7: 手証明の前提の子値
  (A子=v(s-1,z,R-1)・B子=v(s-1,z+1,R-1)・C子=1^v(s,z-1,R-1)) を子の直接列挙で
  98,686点検証 bad 0。TAMPER: PM閾値+2 (275違反)・PM tail偶奇反転 (2422)・far-2奇数
  オフセット化 (89)・vのq(s)+2 (730) 全検知・fail-closed。決定性: audit.json 2回実行
  byte-identical。手証明: Theorem A (制約=>merge行 z=s+1・全称・R偶奇×帯域の完全場合分け)、
  Lemma T (merge行 z-1=>z・全称・R帰納)、Scope Theorem組立 (s強帰納)。check.py/build.py
  未実行 (慣例開示)。
---

# 一般マルチセットmerge予想 (K3510)

## 命題 (universal・proved・2026-12-27 K3519により全称証明)

すべてのトークン多重集合 X (|X| = n >= 2)、s = sum(X)、すべての z >= s+1・R >= 0 で

H(R;X;z) = v(s,z,R)。

系: z >= s+1 では値は (s,z,R) のみで決まる (分解非依存・sum不変性)。
ファイバーは高z領域で高さsの単一トークンに崩壊する。

## 既provedの特殊例との関係

- |X|=1: H = v 常に (K0832)。
- |X|=2: x <= z-y-1 → single_token(x+y)、すなわち z >= x+y+1 = s+1 (K3502/K3504)。
- 全1族 (1^k): merge閾値 z >= k+1 = s+1 (K3509)。
- 本項目は |X|>=3 混合族を含む全マルチセットへの一般化。

## 昇格 (2026-12-27 0645z)

**MERGE-GENERAL は全称で proved に昇格** (conjectured → proved)。閉じたのは
「pre-merge 行制約 (E1/E2・O1-O4) の全称成立」: K3519 の UNIVERSAL ROWS 定理U
(補題AB: A/B子の普遍値 2(u mod 2) により各 mex が2値に崩壊・行 z は行 z-1 のみから
普遍パターン (0,2,0,2,...,1) を再生・下底 z=0 は自動) が L1(s) を全称で与え、
本項目の Theorem A/Lemma T と K3511 の定理R/F/N/G (+ K0832 基底・s強帰納) で組み立てる。
PM-EXACT-IF-1 と far-2 二分法の位置・個数は本項目内で引き続き予想
(近傍部 PM-NEAR は全称 proved・2トークン個数規則は K3512 で無条件 proved)。
追記 (同日 0645z addendum・K3520): PM-EXACT-IF-1 のうち s 奇 (全称) と
s 偶・1 が 2 個以上 (全称) が K3520 (ODD-EXACT/EVEN-EXACT) で proved に。
残る予想は s 偶・1 ちょうど 1 個・|X|>=3 の 1 クラス (sigma 回避条件に帰着済み) と
1-free 族の far-2 二分法。
追記 (同日 0745z・K3521): **PM-EXACT-IF-1 が全称で完結** (s 奇: K3520 OE・
s 偶: K3521 定理PX・2トークン: K3512 は包含)。far-2 二分法の min=1 側 (far-2 なし・
K=0) も全称 proved。残る予想は 1-free 族の far-2 二分法の位置・個数
(min>=2 の個数規則 K=floor((min+s%2-1)/2) は予想のまま)。

## 証明済み成分 (詳細はreport.md)

1. **Theorem A (手・全称)**: pre-merge行 h(t)=H(t;X;s) の明示的制約
   (s偶数: 偶数t∈[0,s-2]でh=0・かつ全tでh≠1。s奇数: (O1) 偶数t∈[0,s-1]でh=0・
   (O2) 奇数t∈[1,s-2]でh≠1・(O3) 奇数t>=sでh≠0・(O4) 偶数t>=s+1でh≠0。
   範囲は有限 (t<=2s+n-2、超過はT-CSUMで自動充足)) + sum s-1 のmerge ⟹ merge行 z=s+1。
2. **Lemma T (手・全称)**: merge行 z0 (全R・z0>=s+1) + sum s-1 のmerge ⟹ merge行 z0+1 (全R)。
3. **Scope Theorem (機械+手・proved)**: s<=18 の全マルチセット + 追加族
   ((1^a,x) a<=14 x<=12・(2^n) n<=12・2トークン s<=24) で全 z>=s+1・全R に成立。
   (行 z=s+1..s+3 の各X完全機械検証 + Theorem A/Lemma T + s強帰納 + K0832基底。
   D7が子値の前提を直接列挙検証。)
4. **全称還元 (手・proved)**: PM-EXACT-IF-1 + far-2形式が全称成立なら制約が成立し
   MERGE-GENERALが全称成立する。残るギャップは正確にpre-merge行 z=s の構造。

## 構造予想 (有限範囲で各X完全検証済み)

- **PM-EXACT-IF-1**: 1∈X ⟹ h = PM(s,·) ちょうど (PM: M=q(s+1)として
  R奇数<=M→2・R偶数<=M→0・他 s mod 2)。has-1分割 s<=18 全族 + 追加族で bad 0。
- **far-2二分法**: 1∉X ⟹ h = PM + 遠方の2 (R=M+2k, k>=1・値2) のみが逸脱。
  1-free分割 s<=18 全367族で形式違反 0 (231族がfar-2保有・最大4個)。
  far-2個数規則は未解決 (2トークン: y=2でx mod 2個・y=3で1個・y=4で1+(x mod 2)個・
  y=5,6で2個・y=7で3個・(9,8),(9,9)で4個。K3502公刊bodyからの抽出が次の一手)。
- pre-merge行の値は全域で2以下 (値3は未観測)。
- 鋭さ: z=s行は (1,1) を除き v(s,s,·) とdiverge (1577/1578)。

## 検証

719,545点 bad 0 (D0/D1/D1b/D2/D3/D4/D5/D6/D7)・改ざん電池4種全検知・
決定性 byte-identical。正本は [実験report](../../experiments/vertical-fiber-general-merge-20261227/report.md)
と audit.json。

## 限界

- 全称MERGE-GENERALはproved (2026-12-27 K3519)。残る予想はPM-EXACT-IF-1・far-2二分法の位置・個数 (普遍窓[0,z+1]の外の構造)。
- 標準11×11の空盤・二石rootの値は本結果からは従わずUNKNOWNのまま。
  verdicts不消費・adoption-pending。
- 行 z<s の族依存構造 ((1^a,x) 混合族閉形式等) は範囲外・次課題。
- generated/とREADME.mdの再生成・check.py/build.pyは未実行 (慣例開示)。
