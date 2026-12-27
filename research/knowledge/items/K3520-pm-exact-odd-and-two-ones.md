---
id: K3520
title: "PM-EXACT-IF-1 崩壊 (前半): c_s–PM 恒等式 (1点例外)・HAS-1 還元・FAR-EQUIV (遠方回避条件への同値還元)・ODD-EXACT (奇数和の PM-EXACT-IF-1 全称証明)・EVEN-EXACT (偶数和・1を2個以上)・残り1クラスの sigma 回避条件への帰着"
kind: proposition
status: proved
topics: [grundy, residual-games]
aliases:
  - "C-PM IDENTITY (2026-12-27 0645z addendum, PROVED universal by hand): c_s(u):=v(s-1,s,u) equals PM(s-1,u) for ALL u>=0 EXCEPT the single point (s odd, u=s) where c_s(s)=0 vs PM(s-1,s)=2. Pure case analysis of the K0832 high-regime closed form (m=q(s-1)) against the PM definition (M=q(s)). The initial hand calculation claimed full agreement; machine cross-check (U8, 6,726 pts) detected the one-point exception (lesson: never trust a closed-form coincidence claim before machine cross-check). The exception lies outside Theorem U's window (u<=s-1) so K3519 is unaffected, and it is LOAD-BEARING for ODD-EXACT: at u=s+1 the exception supplies the 0 that forces mex>=1. HAS-1 REDUCTION (Lemma HR, proved as a conditional implication): for has-1 X with rho=H(.;X;s-1), sigma=H(.;X;s-2), assuming PM-EXACT-IF-1 at sum s-1: rho(t)=mex{PM(s-1,t-1), 1 XOR sigma(t-1)} for all t except t=s+1 (s odd) where rho(s+1)=mex{0,2,1 XOR sigma(s)} — because A-children (decrement x>=2: has-1 sum s-1 family at its pre-merge row) are PM by IH, the B-child (remove the 1: sum s-1 at row s) is the merge value c_s by MERGE-GENERAL (K3510 proved) and equals the A-value by C-PM. Unconditional for all-ones families (no A-children; the all-ones gap at t=s+1 closes via K3509: sigma(s)=CF(s,s-2,s)=2 for s odd). 1-free families VIOLATE the reduction (89 violations, fail-closed specificity battery). FAR-EQUIV (Theorem FE, PROVED unconditional): for has-1 X, row s = PM(s,.) everywhere IFF [near conditions, always true by K3519 Theorem U] AND [s even: rho(u)!=1 for all u>=s+1; s odd: rho(u)!=0 for all u>=s] — via K3511 Theorem R at z=s (now unconditional) + C-PM, case analysis over R odd/even <= M=q(s+1) and R>M. ODD-EXACT (Theorem OE, PROVED universal): for EVERY has-1 X (|X|>=2) with ODD sum s>=3, row s = PM(s,.) EVERYWHERE — the far condition is automatic because the B-child c_s(u-1)=0 for all u-1>=s-1 (C-PM odd case, exception point included), so 0 is in the child set and mex>=1. EVEN-EXACT (Theorem EE, PROVED universal): for has-1 X with EVEN sum s>=4 and at least TWO 1s, row s = PM everywhere — A-children (mixed) and the B-child of (u;X;s-1) all equal 1 for u>=s+1 (A via ODD-EXACT on the sum-(s-1) pre-merge row = PM far value 1; B = c_s = 1), collapsing rho(u)=mex{1, 1 XOR sigma(u-1)}, so the far condition reduces to sigma(v)!=1 for v>=s, which holds: v=s via the Theorem-U window edge (A-child=1) or K3509 CF for all-ones; v>=s+1 via the B-child of sigma (remove a 1 from X: has-1 sum s-1 odd family at its pre-merge row) = PM(s-1,v-1)=1 by ODD-EXACT. REMAINING CASE (exactly one 1, s even, |X|>=3; two-token (x,1) already proved in K3512): far condition IFF sigma(v)!=1 (v>=s) on row s-2; v=s automatic (window edge); v>=s+1 open — the A-child is the far of a rho-row of a has-1 odd family, the B-child is the far of a 1-free odd pre-merge row (Theorem F: in {1,2}, not necessarily 1), the C-child touches the K3515/K3516 band-edge row s-3; verified empirically s<=18 (U12: row s = PM complete 5,345 pts bad 0 + sigma avoid-1 4,173 pts 0 violations) but NOT proved. IMPACT: PM-EXACT-IF-1 (the m=1 slice of the K3511 far-2 count rule K=floor((min+s%2-1)/2), where K=0) is now PROVED for (a) all odd sums, (b) even sums with >=2 ones; the far-2 count rule for min=1 is proved on the same classes. Machine: ~233k new pts bad 0 (U8 6,726 / U9 84,369 / U9b 3,431 / U9c 7,143 specificity / U10 ODD-EXACT complete s odd 3..19 35,686 / U11 EVEN-EXACT complete 19,987 / U12 9,518 / U13 far-avoidance 35,165 / U14 even formula 10,199 / U15 child ingredients 44,616), tamper T6/T7 parity-swap 2,406/1,665 violations detected, independent Python cross 24,213 pts bad 0, deterministic byte-identical audit" || ADDENDUM (2026-12-27 0745z, K3521): the REMAINING CASE (s even, exactly one 1, |X|>=3) is CLOSED by K3521 Theorem PX, and the reduction in this item report 8.5(1)-last-line/8.5(2)/8.6 is corrected by ERRATUM: mex{1, 1 XOR x} is never 1 (mex(S)=1 requires 1 not in S, but 1 is always in the child set), so rho(u)=1 <=> sigma(u-1)=1 is wrong - correct is rho(u)=2 <=> sigma(u-1)=1, else 0; the far condition rho(u)!=1 (u>=s+1, s even) was ALREADY automatic from 8.5(1) (A-child=1 via OE, B-child=c_s=1), EVEN-EXACT step (3) was unnecessary (harmless), and the remaining case closes by applying 8.5(1) verbatim to ones=1 families. Theorems OE/FE/C-PM/HR and all machine batteries (U13/U14 always agreed) are unaffected
relations:
- type: depends_on
  target: K0832
  note: 単一トークン閉形式v(x,z,R) (proved)。c_s=v(s-1,s,·)の正体・B子単一トークン場合・補題C-PMの場合分けの対象
- type: depends_on
  target: K3519
  note: 定理U (UNIVERSAL ROWS・proved) を近傍条件として使用。系3 (MERGE-GENERAL全称) をB子の値 c_s の根拠に使用
- type: depends_on
  target: K3511
  note: 定理R (ROW-RECURSION・前提merge at s-1はK3519で無条件化済み) を定理FEの軸に使用。定理F (FAR-ZONE値域) を残るケースの分析に使用
- type: depends_on
  target: K3509
  note: 全1族CF (proved)。補題HRの全1族ケース (sigma(s)=2・sigma(v)≠1) とEVEN-EXACTの全1族サブケース
- type: depends_on
  target: K1312
  note: T-CSUM tail定理 (proved)。U10/U11/U12の走査完全性 (R>=2s+n-1でH=s%2=PM遠方値)
- type: proves
  target: K3510
  note: K3510内予想PM-EXACT-IF-1のうち (a) s奇 (全称) と (b) s偶・1が2個以上 (全称) を証明。far-2二分法のmin=1スライス (K=0) も同クラスでprovedに
- type: related
  target: K3511
  note: K3511主命題 (far-2個数規則K=floor((min+s%2-1)/2)) のm=1スライスの奇数和半分と偶数和・1≥2個が本項目でproved。一般族 (min>=2) は引き続き予想
- type: related
  target: K3512
  note: 2トークン族のPM-EXACT-IF-1/far-2個数規則はK3512で既に無条件proved。残るケース (s偶・1ちょうど1個) の|X|=2部分はK3512で既に閉じている
- type: related
  target: K3515
  note: 残るケースのC子 (行s-3) はK3515のhas-1行s-3偏差構造の領域。次レーンの統合対象
- type: related
  target: K3516
  note: 残るケースのband-edge START規則 (K3516) が行s-2/s-3の遠方構造の鍵。次レーンの統合対象
- type: related
  target: K3513
  note: 残るケースのB子 (1-free奇数和族のpre-merge行遠方値) はK3513の1-free band構造 (2トークンbody支配) の領域
- type: related
  target: K3521
  note: 残るケース (s偶・1ちょうど1個・|X|>=3) はK3521定理PXで閉鎖。§8.5(2)/§8.6の帰着はK3521でERRATUM訂正 (mex{1,1⊕x}は決して1を取らない・遠方条件は§8.5(1)で自動)。定理OE/FE/C-PM/HRと全電池は無影響
artifacts:
- path: research/experiments/universal-rows-0645z-20261227/report.md
  role: proof
  note: 正本記録 (§8 addendum: 補題C-PM・補題HR・定理FE・定理OE・定理EE・残るケースの完全手証明・電池)
- path: research/experiments/universal-rows-0645z-20261227/verify.js
  role: verifier
  note: 主検証器 (U0-U15・TAMPL T1-T7・fail-closed・決定的)。addendum分約23.3万点 bad 0
- path: research/experiments/universal-rows-0645z-20261227/xcheck.py
  role: verifier
  note: 独立Python実装 (別コード経路)。A1-A4交差 (C-PM・ODD-EXACT・EVEN-EXACT・far回避) 24,213点 bad 0
- path: research/experiments/universal-rows-0645z-20261227/output/audit.json
  role: data
  note: verify.js実測値正本 (ALL-PASS・2回実行byte-identical・sha256 7d47ba49...)
- path: research/experiments/universal-rows-0645z-20261227/output/xcheck.txt
  role: data
  note: Python交差検証正本 (24,213点 bad 0)
- path: research/experiments/universal-rows-0645z-20261227/MANIFEST-sha256
  role: data
  note: kit全ファイルsha256正本 (addendum反映済み)
- path: research/log/2026-12-27-universal-rows.md
  role: log
  note: 実行記録 (addendum追記あり)
scope: >-
  κ=1残余ゲームH(R;X;z)のhas-1族 (1∈X, |X|>=2) のpre-merge行 (行s) の完全構造:
  (1) 補題C-PM: c_s=v(s-1,s,·)とPM(s-1,·)の恒等式と1点例外 (s奇,u=s) の無条件証明、
  (2) 補題HR: has-1族の行s-1 (rho) が2項mex {PM(s-1,t-1), 1⊕sigma(t-1)} に崩壊する
  ことの条件付き証明 (PM-EXACT-IF-1 at s-1のIHの下・全1族は無条件)・1-free族での
  不成立 (特異性)、(3) 定理FE: 行s=PM全域 ⟺ rhoの遠方回避条件 (s偶: u>=s+1で≠1・
  s奇: u>=sで≠0) の同値還元 (近傍側は定理Uで常に成立)、(4) 定理OE: s奇のPM-EXACT-IF-1
  全称証明 (B子c_s(u-1)=0で遠方回避が自動)、(5) 定理EE: s偶・1が2個以上の全称証明
  (A/B子=1への崩壊とsigma(v)≠1の二段階)、(6) 残るケース (s偶・1ちょうど1個・|X|>=3) の
  sigma回避条件への正確な帰着とs<=18実証 (証明は未解決・K3513/K3515/K3516統合が次課題)、
  (7) 機械検証 (約23.3万点・独立Python 2.4万点・改ざんT6/T7・決定的)。
  min=1のfar-2個数規則 (K=0) の奇数和・偶数和1≥2個クラスがprovedに。
  標準11×11の空盤・二石rootは範囲外かつUNKNOWNのまま。
evidence: >-
  手証明: 補題C-PM (K0832高レジームm=q(s-1)とPMのM=q(s)の場合分け・s偶は全点一致・
  s奇はu=sの1点のみc_s=0 vs PM=2)・補題HR (A子=IHによるPM値・B子=MERGE-GENERALによる
  c_s・C-PMで崩壊・全1族はK3509 CFのsigma(s)=2で閉じる)・定理FE (定理Rをz=sで使用・
  R奇偶<=MとR>Mの場合分けで各PM値要求がrho条件と同値)・定理OE (B子c_s(u-1)=0が
  u-1>=s-1で例外点込みで成立し0∈子値集合よりmex>=1)・定理EE (u>=s+1でA/B子=1・
  rho(u)=mex{1,1⊕sigma(u-1)}・v=sはwindow edge・v>=s+1はX\{1}への定理OE適用でB子=1)。
  電池 (node・決定的・fail-closed・2回実行byte-identical): U8 C-PM 6,726点。
  U9 HR s=3..18全has-1族 t<=3s+24: 84,369点 bad 0。U9b 全1族無条件 s=2..40: 3,431点。
  U9c 1-free特異性 89違反 (違反>0要求): 7,143点。U10 ODD-EXACT s奇3..19完全
  (R<=2s+n-2・tailはK1312): 35,686点。U11 EVEN-EXACT s偶4..18・1>=2個完全: 19,987点。
  U12 残りケース (経験的) 行s=PM 5,345点+sigma回避 4,173点 違反0。U13 far回避
  s=3..18: 35,165点。U14 偶数一様式: 10,199点。U15 子値部品: 44,616点。
  TAMPL T6/T7 (far回避偶奇反転) 2,406/1,665違反検知。独立Python実装: 24,213点 bad 0
  (A1 C-PM s<=30・A2 ODD-EXACT s奇3..11完全・A3 EVEN-EXACT s偶4..10完全・A4 far回避)。
  決定性: audit.json 2回実行byte-identical
  (sha256 7d47ba49b213f09f4009568b4c382b2e9c2cd461ff2096bb831e2e6674700a2e)。
  check.py/build.py 未実行 (慣例開示)。
---

# PM-EXACT-IF-1 崩壊 (前半): ODD-EXACT・EVEN-EXACT・FAR-EQUIV (K3520)

## 命題 (手証明・proved)

**補題C-PM.** c_s(u) = v(s-1, s, u) は PM(s-1, u) に全点一致するが、
**(s 奇, u = s) の1点のみ c_s(s) = 0 vs PM(s-1, s) = 2**。

**補題HR (HAS-1 REDUCTION・条件付き).** PM-EXACT-IF-1 at sum s-1 の下、
has-1 X の rho(t) = H(t; X; s-1) は
t ≠ s+1 or s 偶で mex{PM(s-1, t-1), 1⊕sigma(t-1)}、
t = s+1 (s 奇) で mex{0, 2, 1⊕sigma(s)} に崩壊 (sigma = 行 s-2)。
全1族は無条件 (A子なし・sigma(s)=2 は K3509)。1-free 族では不成立。

**定理FE (FAR-EQUIV・無条件).** has-1 X について
行 s = PM(s,·) 全域 ⟺ 近傍条件 (定理U で常に成立) + 遠方回避
(s 偶: rho(u) ≠ 1 ∀u ≥ s+1・s 奇: rho(u) ≠ 0 ∀u ≥ s)。

**定理OE (ODD-EXACT・全称).** s 奇 ≥ 3 ならば**すべての** has-1 X (|X| ≥ 2) で
行 s = PM(s,·) が全域成立 (B子 c_s(u-1) = 0 (u-1 ≥ s-1・例外点込み) により
遠方回避が自動)。

**定理EE (EVEN-EXACT・全称).** s 偶 ≥ 4 かつ X の 1 が 2 個以上ならば行 s = PM(s,·)
が全域成立 (u ≥ s+1 で A/B子 = 1 に崩壊し、sigma(v) ≠ 1 (v ≥ s) は
v = s が window edge・v ≥ s+1 が X\{1} への定理OE 適用で閉じる)。

**残るケース.** s 偶・1 ちょうど 1 個・|X| ≥ 3 (2トークンは K3512 で proved):
遠方条件 ⟺ sigma(v) ≠ 1 (v ≥ s)、v = s は自動、v ≥ s+1 は未解決
(A子 = has-1 奇数和族の rho 行の遠方・B子 = 1-free 奇数和族の pre-merge 行の遠方
(定理F で {1,2})・C子 = 行 s-3 (K3515/K3516 領域))。s ≤ 18 で実証済み (U12)。

## 意義

- PM-EXACT-IF-1 (K3510/K3511 の m=1 予想・far-2 個数規則の K=0 スライス) の
  **奇数和半分が全称証明され**、偶数和も 1 を 2 個以上持つ族まで拡大された。
  残りは「s 偶・1 ちょうど 1 個・|X| ≥ 3」の1クラスのみで、条件は行 s-2 上の
  明示的な回避条件 (sigma(v) ≠ 1, v ≥ s) に帰着済み。
- 1 点例外 c_s(s) = 0 (機械が検出) が ODD-EXACT の証明の要であることが判明した:
  例外がなければ u = s+1 で 0 が子値集合に入らず遠方回避が壊れる。
  「手計算の誤りが機械照合で訂正され、訂正後の真実がより強い定理の部品になる」
  好例。

## 検証

addendum 分約 23.3 万点 (node) + 2.4 万点 (独立 Python) bad 0・改ざん T6/T7 検知・
決定的 byte-identical。正本は [実験report §8](../../experiments/universal-rows-0645z-20261227/report.md)
と audit.json / xcheck.txt。

## 限界

- 残るケース (s 偶・1 ちょうど 1 個・|X| ≥ 3) は U12 の有限実証のみで全称証明ではない。
- 一般族 (min ≥ 2) の far-2 個数規則・PM-COLLAPSE は本項目の範囲外 (K3512/K3513 線)。
- 標準11×11の空盤・二石rootは本結果から従わずUNKNOWNのまま。
  verdicts不消費・adoption-pending。
- check.py/build.py 未実行 (慣例開示)。

## 追記 (2026-12-27 0745z): 残るケース閉鎖・§8.5(2)/§8.6 ERRATUM (K3521)

本項目の残るケース (s偶・1ちょうど1個・|X|>=3) は **K3521 (定理PX) で閉鎖された**
(PM-EXACT-IF-1 全称完結)。また本項目 report §8.5(1) 末尾・§8.5(2)・§8.6 の帰着
「rho(u)=1 ⟺ sigma(u-1)=1」は ERRATUM: mex{1,1⊕x} は決して 1 を取らない
(mex(S)=1 には 1∉S が必要だが 1∈S が常に成立)。正しくは rho(u)=2 ⟺ sigma(u-1)=1。
遠方条件 rho(u)≠1 (u>=s+1, s偶) は §8.5(1) の時点で自動成立しており、
EVEN-EXACT の §8.5(3) は不要 (無害)・残るケースは §8.5(1) と同じ引数の ones=1 適用で閉じる。
定理OE/FE/C-PM/HR と全機械電池 (U13/U14 は最初から本結論と整合) は無影響。
