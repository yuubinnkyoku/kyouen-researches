---
id: K3511
title: "PRE-MERGE COMPLETE: pre-merge行 z=s は (s, min(X)) のみで完全決定 (PM + 連続K個の遠方2・K=floor((min+s%2-1)/2))・ROW-RECURSION/FAR-ZONE/NEAR-EQUIV/MERGE-GENERAL帰結の還元定理群 (手・条件付き全称)・far-2個数規則解決・has-1行s-1の2形法則"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "PRE-MERGE COMPLETE (2026-12-27 0505z): CONJECTURE with complete machine verification s<=18 (all 1085 multisets) + spot s=19,20: for every multiset X with |X|>=2, s=sum(X), m=min(X), M=q(s+1), K=floor((m+(s mod 2)-1)/2): H(R;X;s) = PM(s,R) for ALL R, except H(M+2k;X;s)=2 for k=1..K (consecutive far-2s at odd positions only). PM(s,R)=2 (R odd<=M) / 0 (R even<=M) / s mod 2 (R>M). The pre-merge row depends ONLY on (s, min(X)). Instances: m=1 => K=0 => PM-EXACT-IF-1 (K3510 conjecture) is the m=1 special case; m=2, s even => 0; m=2, s odd => 1; (9,8)@s=17 and (9,9)@s=18 => K=4 matching the 0445z D3 observed maximum; the 0445z provisional 2-token readings (y=2: x mod 2, y=3: 1, y=4: 1+(x mod 2), y=5: 2, y=7: 3) all match; y=6 is 3 when s odd (the reading '2' conflated the s-even case). REDUCTION THEOREMS (hand, conditional on MERGE-GENERAL at sum s-1, which holds by the K3510 Scope Theorem for s<=19): (R) ROW-RECURSION: for z>=s, H(R;X;z)=mex{c_s(R-1), 1 XOR H(R-1;X;z-1)} with c_s(t)=v(s-1,s,t) z-independent; the entire fiber above row s-1 is determined by rho_X:=H(.;X;s-1) alone. (F) FAR-ZONE: for R>=M+1, c_s(R-1)=(s-1)mod 2 and H(R;X;s) in {s mod 2, 2} with value 2 IFF rho_X(R-1)=(s-1)mod 2 — this PROVES the form part of the K3510 far-2 dichotomy (deviations are 2s only, at rho-characterized positions). (N) NEAR-EQUIV: row s = PM on [0,M] IFF rho satisfies L1(s): rho(t)=0 for even t<=s-1, rho(t)!=1 for odd t<=q(s-1), and rho(s)=1 if s even. (G) MERGE-GENERAL at sum s follows from merge at sum s-1 + L1(s) + the far-zone value range (the K3510 Theorem A constraints then hold automatically: s even values in {0,2}; s odd O1-O4 all satisfied) — far-2 counts/positions are NOT needed for merge. Bottom lemmas (hand, universal): H(0;X;1)=0, H(1;X;1)=2, H(2;X;1)=1, H(1;X;0)=1 for ALL X with |X|>=2. DESCENT PROGRAM (next-lane target): L1(s) on row s-1 reduces to L2(s) on row s-2 (hand-derived), general level k reduces to level k+1 via A-children (level k-1 of sum s-1), B-children (level k-2 of sum s-1), C-child (level k+1); bottoms out at row 1 (automatic); completing it closes MERGE-GENERAL universally. NEW STRUCTURE LAW (machine s<=14): the has-1 row s-1 (rho) takes exactly 2 forms — one shared by ALL non-all-ones has-1 multisets, and CF(s,s-1,.) for the all-ones fiber; s even: the two coincide (single form). FAR-2 CENSUS CROSS-CHECK: 1-free multisets s<=18: 367 total, 231 with >=1 far-2 — exactly matches the 0445z D3 census (74 s<=14 + 157 s=15..18); parity law: s odd => every 1-free X has >=1 far-2; s even => far-2 IFF 2 not in X. Machine: ~555k points bad 0 (D0 1,170 / D1 310,896 / D2 29,526 / D3 34,080 / D4 6,028 / D5 forms / D7 6,028 / D8 512 / census-ext s=15..18 119,233 / spot s=19,20 262), tamper 5/5 detected, deterministic byte-identical audit" || MIN=1 SLICE PROVED (2026-12-27 0745z, K3521): the m=1 special case (K=0, i.e. PM-EXACT-IF-1) is now PROVED UNIVERSALLY for all has-1 X (odd sums K3520 OE, even sums K3521 PX) - the pre-merge row of every has-1 family equals PM exactly, no far-2s. The min>=2 slices of the far-2 count rule remain conjectural
relations:
- type: related
  target: K3529
  note: 未導出だったrhō (行s-1) の明示形がTheorem Bで解決。行s-2の2形法則の非全1側も明示化
- type: depends_on
  target: K0832
  note: 単一トークン閉形式v(x,z,R) (proved)。定理R/F/Nの子値の正体。高レジーム (z>=x+1) のz非依存性がA/B子の一致の鍵
- type: depends_on
  target: K1312
  note: T-CSUM tail定理 (proved)。行の遠方tailが有限範囲に落ちることの担保 (走査範囲の妥当性)
- type: extends
  target: K3510
  note: MERGE-GENERAL予想のpre-merge行構造 gapを (s,min) 完全決定で埋める。PM-EXACT-IF-1はm=1特殊例・far-2二分法の形式部分は定理Fで条件付き証明・far-2個数規則 (K3510 open) をK=floor((min+s%2-1)/2)で解決
- type: depends_on
  target: K3510
  note: Theorem A・Lemma T (0445z手証明済み) とScope Theorem (s<=18 merge既証明) を組み立てに使用。定理Gの証明の部品
- type: related
  target: K3509
  note: 全1族CF。行s-1の2形法則の一方 (CF(s,s-1,·)) と・CF(k,k,·)=PM(k,·) であることがm=1場合の整合
- type: related
  target: K3519
  note: 降下プログラムがK3519補題AB (A/B子普遍値2(u mod 2)) で完了 (レベルk制約ファミリーの一般形を経由せず直接閉じた)。L1(s)・PM-NEAR・MERGE-GENERAL還元がすべて無条件化しK3510主予想はproved昇格。本項目のfar-2個数規則 (一般族)・PM-EXACT-IF-1 (遠方を含む完全形) は普遍窓[0,z+1]の外で予想のまま (2トークン族の個数規則はK3512で無条件proved)
- type: related
  target: K3520
  note: 本項目主命題のm=1スライス (K=0・PM-EXACT-IF-1) のうちs奇 (全称) とs偶・1が2個以上 (全称) がK3520 (ODD-EXACT/EVEN-EXACT・補題C-PM/HAS-1還元/FAR-EQUIV) でprovedに。残るm=1クラス (s偶・1ちょうど1個・|X|>=3) はsigma回避条件 (行s-2) に帰着済み。一般族 (min>=2) のfar-2個数規則は引き続き予想
- type: related
  target: K3521
  note: 主命題far-2個数規則のmin=1スライス (K=0・PM-EXACT-IF-1) が全称proved (s奇=K3520・s偶=K3521)。min>=2スライスは引き続き予想
artifacts:
- path: research/experiments/premerge-complete-reduction-0505z-20261227/verify.js
  role: verifier
  note: 主検証器 (D0-D8・TAMPL・fail-closed・決定的)。388,252点 bad 0・改ざん5種全検知
- path: research/experiments/premerge-complete-reduction-0505z-20261227/report.md
  role: proof
  note: 正本記録 (PRE-MERGE COMPLETE明示形・定理R/F/N/G手証明・降下戦略・電池・限界)
- path: research/experiments/premerge-complete-reduction-0505z-20261227/census-ext.js
  role: verifier
  note: s=15..18 scope battery (0445z Scope Theorem範囲・引数s指定・JSON出力)
- path: research/experiments/premerge-complete-reduction-0505z-20261227/spot-s19-20.js
  role: verifier
  note: s=19,20外挿スポット (scope外でもcount rule成立を確認)
- path: research/experiments/premerge-complete-reduction-0505z-20261227/output/audit.json
  role: data
  note: verify.js実測値正本 (ALL-PASS・2回実行byte-identical・sha256 165fa29f...)
- path: research/experiments/premerge-complete-reduction-0505z-20261227/output/census-ext-s15.json
  role: data
  note: s=15 scope battery正本 (18,375点 bad 0)
- path: research/experiments/premerge-complete-reduction-0505z-20261227/output/census-ext-s16.json
  role: data
  note: s=16 scope battery正本 (24,610点 bad 0)
- path: research/experiments/premerge-complete-reduction-0505z-20261227/output/census-ext-s17.json
  role: data
  note: s=17 scope battery正本 (32,856点 bad 0)
- path: research/experiments/premerge-complete-reduction-0505z-20261227/output/census-ext-s18.json
  role: data
  note: s=18 scope battery正本 (43,392点 bad 0)
- path: research/experiments/premerge-complete-reduction-0505z-20261227/engine.js
  role: verifier
  note: 生残余エンジン (K3510キットとsha256一致 865b2f71...)
- path: research/experiments/premerge-complete-reduction-0505z-20261227/vtoken.js
  role: verifier
  note: K0832閉形式vの転写 (K3510キットとsha256一致 0be18a3d...)
- path: research/experiments/premerge-complete-reduction-0505z-20261227/cf.js
  role: verifier
  note: K3509全1族CF (D5の全1族rho照合用・K3510キットとsha256一致 cc006de0...)
- path: research/experiments/premerge-complete-reduction-0505z-20261227/MANIFEST-sha256
  role: data
  note: kit全ファイルsha256正本
- path: research/log/2026-12-27-premerge-complete-reduction.md
  role: log
  note: 実行記録 (発見経緯・デバッグ・教訓)
scope: >-
  κ=1残余ゲームH(R;X;z)の任意マルチセットX (|X|>=2) のpre-merge行 z=sum(X) について
  (1) 明示完全形 PRE-MERGE COMPLETE (PM + 遠方連続K個の2・K=floor((min+s%2-1)/2)・
  位置M+2k) の予想 (全称・conjectured・s<=18全1,085族+s=19,20スポットで機械完全検証)、
  (2) 還元定理群 ROW-RECURSION / FAR-ZONE / NEAR-EQUIV / MERGE-GENERAL帰結 (手証明・
  merge at sum s-1 の下で条件付き全称・s<=19ではK3510 Scope Theoremにより条件が充足)、
  (3) far-2個数規則 (K3510 open問題の解決予想) とhas-1行s-1の2形法則 (s<=14機械検証)、
  (4) 降下プログラム (L1制約のレベル帰着・下底補題手証明済み・全称証明の残作業を明示)。
  MERGE-GENERAL全称証明への残ギャップはL1(s)制約の降下のみに正確に局所化された。
  標準11×11の空盤・二石rootは範囲外かつUNKNOWNのまま。
evidence: >-
  電池 (node・決定的・fail-closed・2回実行でaudit JSON byte-identical): D0: H vs Hraw
  (空ショートカットなし) 1,170点 bad 0。D1: ROW-RECURSION s=3..14全492族・z∈{s,s+1,s+2}・
  R<=3s+24: 全A/B子値=v(s-1,z,R-1) (z非依存) + 行=mex{c,1 XOR 行z-1} 310,896点 bad 0。
  D2: PRE-MERGE COMPLETE s=3..14全X 29,526点 bad 0。census-ext: s=15..18 (0445z Scope
  範囲) 各s全マルチセット (175/230/296/384族) 18,375+24,610+32,856+43,392点 bad 0。
  D3: far-zone law (far-2 ⟺ rho(R-1)=(s-1)%2・偶数R無逸脱・rho(偶数遠方)≠(s-1)%2)
  34,080点 bad 0 (s=15..18はcensus-extで同内容検証)。D4: L1制約 6,028点 bad 0。
  D5: 2形法則 s=3..14 (s偶数1形・s奇数2形・全1族rho=CF(s,s-1,·)) 全PASS。D7:
  NEAR-EQUIV手証明の全分岐を正確に照合 6,028点 bad 0。D8: 下底補題 (H(0;X;1)=0,
  H(1;X;1)=2, H(2;X;1)=1, H(1;X;0)=1・|X|>=2) 512点 bad 0。SPOT: s=19,20外挿
  (10,9)K=4・(17,2)K=1・(15,4)K=2・(13,6)K=3・(11,8)K=4・(10,10)K=4・(18,2)K=0・
  (16,4)K=1・(14,6)K=2・(12,8)K=3・(15,3,1)K=0・(14,5)K=2 の262点 bad 0・far-2位置
  連続帯・近傍PM全一致。TAMPL: K+1 (1違反)・位置シフト (2)・PM閾値+2 (2)・近傍分岐
  反転 (9)・far-zone値 (s-1)%2→s%2 (41) 全検知。交叉検証: 1-free s<=18の367族中
  far-2保有231族 = 0445z D3の231/367と完全一致 (s<=14: 74 + s=15..18: 157)。
  (9,8)@s=17 K=4・(9,9)@s=18 K=4 は0445z D3の観測最大4と整合。手証明: 定理R (子の
  merge帰着と高レジームz非依存)・定理F (5場合分けのmex計算)・定理N (s偶奇×R偶奇の
  全分岐mex計算)・定理G (Theorem A制約の自動充足: s偶E1/E2・s奇O1-O4)・下底補題
  (定義的直接計算)。check.py/build.py未実行 (慣例開示)。
---

# PRE-MERGE COMPLETE: pre-merge行の (s, min(X)) 完全決定と MERGE-GENERAL への普遍還元 (K3511)

## 主命題 (conjectured・s<=18完全機械検証+s=19,20スポット)

すべてのトークン多重集合 X (|X|>=2)、s=sum(X)、m=min(X)、M=q(s+1)、
K=floor((m+(s mod 2)-1)/2) に対して:

  H(R;X;s) = PM(s,R) (全R)、ただし H(M+2k;X;s) = 2 (k=1..K)。

PM(s,R) = 2 (R奇<=M) / 0 (R偶<=M) / s mod 2 (R>M)。
pre-merge行は (s, min(X)) のみで決まる (sum不変性を超えた分解非依存)。

## 還元定理群 (手・merge at sum s-1 の下で条件付き全称)

1. **ROW-RECURSION (定理R)**: z>=s で H(R;X;z)=mex{c_s(R-1), 1 XOR H(R-1;X;z-1)}、
   c_s(t)=v(s-1,s,t) は z 非依存。行 z>=s の全体は rho_X=H(.;X;s-1) のみで決まる。
2. **FAR-ZONE (定理F)**: R>=M+1 で h_s ∈ {s mod 2, 2}、=2 ⟺ rho_X(R-1)=(s-1) mod 2。
   far-2二分法の形式部分 (逸脱は値2のみ・rhoで位置特徴付け) が条件付き証明される。
3. **NEAR-EQUIV (定理N)**: 行 s = PM on [0,M] ⟺ L1(s): rho(t)=0 (偶t<=s-1)・
   rho(t)≠1 (奇t<=q(s-1))・[s偶] rho(s)=1。
4. **MERGE-GENERAL帰結 (定理G)**: merge at s-1 + L1(s) + far-zone値域 ⟹ merge at s
   (Theorem A制約は自動充足・far-2個数は不要)。

## 構造法則 (機械検証)

- **far-2個数規則** (K3510 open解決・予想): K=floor((min+(s%2)-1)/2)。s奇: 全1-free X
  が保有。s偶: 2∉X のとき保有・2∈X は 0。has-1 (min=1) は常に 0 (=PM-EXACT-IF-1)。
- **2形法則**: has-1 X の行 s-1 は s偶で単一形 (全1族を含む)・s奇でちょうど2形
  (非全1族共通 + 全1族 CF(s,s-1,·))。
- **位置**: far-2 は奇数 R=M+2..M+2K の連続帯のみ。rho は偶数遠方で (s-1)%2 を取らない。

## 降下プログラム (全称証明の残作業・正確に局所化)

L1(s) (行 s-1 制約) ⟸ L2(s) (行 s-2 制約・手導出済み) ⟸ ... 一般レベルkは
A子 (sum s-1 のレベルk-1)・B子 (レベルk-2)・C子 (レベルk+1) に帰着。
下底は行 1 の普遍値 (手証明: H(0;X;1)=0・H(1;X;1)=2・H(2;X;1)=1・H(1;X;0)=1)。
レベルk制約ファミリーの一般形の決定と機械検証が残作業。完了で MERGE-GENERAL 全称証明。
**→ 完了 (2026-12-27 0645z・K3519)**: 補題ABにより各mexが{2(u mod 2), 1⊕w_{z-1}(u)}の2値に崩壊することを利用し、制約ファミリーの一般形を経由せず直接閉じた (定理U: 行zの[0,z+1]窓は全マルチセットで普遍パターン)。

## 検証

約55万点 bad 0 (詳細はreport.md・audit.json)。改ざん5種全検知・決定性byte-identical。
0445z D3 census (231/367) と完全交叉整合。

## 限界

- 全称は予想 (s<=18完全+s=19,20スポット)。定理R/F/N/Gは条件付き (s<=19で条件充足済み)。
- 降下はK3519で完了し、定理R/F/N/Gの条件 (merge at sum s-1) は全称で充足 (K3510主予想はproved昇格)。本項目の主命題 (far-2個数を含む完全形) は引き続き予想。
- 追記 (同日 0645z addendum・K3520): m=1スライス (K=0) のうちs奇とs偶・1が2個以上はK3520でproved。残るm=1クラス (s偶・1ちょうど1個・|X|>=3) は行s-2のsigma回避条件に帰着済み (s<=18実証)。
- 追記 (同日 0745z・K3521): m=1スライス (K=0) が**全称でprovedに完結** (s偶・1ちょうど1個・|X|>=3 もK3521定理PXで閉鎖・K3520帰着のERRATUM込み)。has-1族のpre-merge行=PM正確が全称成立。
- 標準11×11の空盤・二石rootは範囲外かつUNKNOWNのまま。verdicts不消費・adoption-pending。
- 行 s-1 自身の閉形式 (rhō の明示形) は未導出。→ 解決 (2026-12-27 1030z・K3529 Theorem B): 非全1 has-1 族の行 s-1 は 2(R mod 2) (R<=s-1) / 1 (R=s) / 1 (R=s+1) / [s偶]0・[s奇]1 (R>=s+2) と確定、行 s-2 も同時に閉形式化。check.py/build.py未実行 (慣例開示)。
