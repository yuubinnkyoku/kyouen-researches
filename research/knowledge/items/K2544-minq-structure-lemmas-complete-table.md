---
id: K2544
title: "minq の構造補題（INERT・TWO・REDUCE・EX'・LIFT'）と完全表 q0=1..64: 全 62 値の大域最小確定・28 新値・LIFT 等号則の反例 m=15"
kind: proposition
status: proved
topics:
- circle-lattice-points
- number-theory
- geometry
- rational-center
- residue-class-parametrisation
aliases:
- minq global minima for every center denominator q0 up to 64
- INERT lemma minimal M has no 3mod4 prime factor
- TWO lemma v2 of minimal M and parity by q0 parity
- REDUCE monotonicity minq(q0') <= minq(q0) for q0' dividing q0
- EX' improved existence bound minq(q0) <= (1+q0^2)^4 for q0 >= 2
- LIFT' sufficient condition minq(2m) <= 2 minq(m)
- LIFT equality law refuted at m=15
- FIRSTHIT increasing-order scan proves global minimality
relations:
- type: extends
  target: K2543
  note: minq 探索（M≤2×10⁶・34 値）を構造補題で理論化し、制限族への帰着と FIRSTHIT により q0=1..64 全 62 値の大域最小を確定。K2543 の過小主張（大域最小性）を erratum として訂正
- type: corroborates
  target: K2543
  note: 出版 34 値は独立実装・独立再走査で完全再現。LIFT 等号則は K2543 出版後の新観察（反例 1 件）
- type: related
  target: K2547
  note: 完全表の n_full 列が witness 1 類の bbox だったことの erratum（62 値中 13 値を類不変量 nfull* に訂正）と、それに基づく初出検証（first(26)=26・first(38)=28）は K2547。minM・classes・witness 点の出版データ自体は 62/62 で再検証一致
artifacts:
- path: research/experiments/minq-structure-extension-2145z-20261216/scripts/xr_minq_ext.py
  role: verifier
  note: 制限族（2^s·∏p^e・p≡1 mod 4・∏(e+1)≥5・s∈{0,1}）を昇順完全走査（BOUND=10⁸・候補 2,489,263）。3 段パイプライン（合同フィルタ S(q0)・ペア gcd≥33 フィルタ・全類計数）。出版 34 値再導出一致 + 28 新値。3 回 byte-identical（sha256 8f454578…）。q0=63 が M=45,351,085 で最後
- path: research/experiments/minq-structure-extension-2145z-20261216/scripts/xr_ext_verify.py
  role: verifier
  note: 28 新値の独立再検証（ペア gcd フィルタ不使用・S(q0) 再計算・全類計数 4,331,716 回）。各 q0 で最初のヒットがちょうど V・V 未満なし・TWO/INERT/原始性/半径再検証。allPass・2 回 byte-identical
- path: research/experiments/minq-structure-extension-2145z-20261216/output/xr-minq-ext-1e8.json
  role: data
  note: 完全 minq 表 q0=1..64（minM・m・classes・center・R2・orbit・n_full・points・consistency・lift・reduce）
- path: research/experiments/minq-structure-extension-2145z-20261216/README.md
  role: documentation
  note: 補題証明全文（INERT・TWO・REDUCE・EX'・LIFT'・FIRSTHIT）・完全表・構造観察（素因数支持・偶奇・m∈{5,6}）・再現手順
- path: research/experiments/circle-center-denominator-xcheck-2145z-20261216/README.md
  role: verification
  note: K2543 全成果の第三者 xcheck（XR-2 大域最小 34/34・XR-EX' 構成検証 q0=2..64 を含む）
scope: 分母 q0 の有理中心をもつ格子円の minq（K2543 定義・盤に依存しない）。補題は全称。完全表は q0≤64 の有限確定（走査は M≤45,351,085 で全 q0 解決により打ち切り・FIRSTHIT により各値は大域最小）
evidence: hand_proofs_for_lemmas_plus_complete_increasing_order_scan_of_restricted_family_with_independent_no_gcd_filter_rescan
---

# minq の構造補題と完全表 q0=1..64

## 定義（K2543 から継承）

minq(q0) := 原始類 mod q0（gcd(u1,u2,q0)=1）が ≥5 個の M 表現を
含む最小の M ∈ Z（RC パラメトリーで中心 ((−u1) mod q0, (−u2) mod
q0)/q0・半径²=M/q0² の円の格子点数 m≥5 と等価）。

## 補題（すべて全称・手証明）

**INERT** q≡3 (mod 4)・q²|M のとき M の表現 z はすべて q|z
（−1 は mod q の非平方数）。reps(M)=q·reps(M/q²)。gcd(q,q0)=1
なら M works ⟺ M/q² works（M は最小でない）。q|q0 なら全類が
非原始で M は無効。奇数べきの q は r₂(M)=0。
**⟹ minq の M は 3mod4 素因数をもたない。**

**TWO** reps(2M)=(1+i)·reps(M)・reps(4M)=2·reps(M)。奇数 q0 では
両スカラー倍とも類の全単射で原始性を保存 ⟹ M works ⟺ 2M works
⟺ 4M works。偶数 q0 で v₂(M)≥2 なら全類非原始。
**⟹ v₂(minq)∈{0,1}（偶数 q0）・=0（奇数 q0: minq は奇数）。**

**REDUCE** q0'|q0 ⟹ minq(q0') ≤ minq(q0)（works する原始類は
mod q0' でも原始で同一類に ≥5 表現）。

**EX'** q0≥2 に対し g=1+q0i・z_j=g^j·ḡ^(4−j) (j=0..4) は相異なり
（ρ=g/ḡ の位数 >4: Re(ρ)<0 かつ ρ∈{−1,−i} は q0=0,1 でのみ）・
すべて ≡(1,0) (mod q0) で |z_j|²=(1+q0²)⁴。中心 ((q0−1)/q0,0) は
既約。**⟹ minq(q0) ≤ (1+q0²)⁴ (q0≥2)**（出版 EX の
(2q0²+2q0+1)⁴ より真に小さい・q0=1 では ρ=i で z_0=z_4 が衝突）。

**LIFT'** 奇数 m≥3 で minq(m) の witness M に反対偶奇座標の
good class u が存在すれば (1+i)u は mod 2m で原始（両座標奇・
奇素因子は gcd(u1,u2,m)=1 に矛盾）で、**minq(2m) ≤ 2·minq(m)**。

**FIRSTHIT** INERT+TWO により minq(q0) は制限族
{2^s·∏p^e : p≡1 (mod 4), ∏(e+1)≥5, s∈{0,1}（奇数 q0 は s=0）}
に属する。族の昇順完全走査の最初のヒットは大域最小（works する
任意の M は族内 M'≤M に帰着）。ヒットなしなら「BOUND 以下に
存在せず」も証明される。

## 完全表（q0=1..64・全 62 値が大域最小）

出版 34 値（K2543・同一スクリプトで再導出一致）+ **28 新値**:
33:2166905・35:5138981・36:2111525・37:2401165・39:8246005・
40:3129361・41:3788705・43:4096105・44:3360565・45:15597517・
47:5784025・48:4938245・49:6255001・50:3246898・51:16419065・
52:6834085・53:10414625・54:2295850・55:18684889・56:8117245・
57:14585405・58:2044250・59:13818025・60:13926757・61:17732065・
62:2101250・**63:45351085（最大）**・64:5499125。

全表（m・n_full・orbit・witness 点）は kit
`minq-structure-extension-2145z-20261216/output/xr-minq-ext-1e8.json`
と README を参照。

## 構造観察（機械検証・3 回 byte-identical）

1. **TWO の実証**: 奇数 q0 は 32/32 で奇数 M。偶数 q0 は v₂=1 が
   15 個・v₂=0 が 17 個（q0=60 は奇数 witness 13,926,757）。
2. **INERT の実証**: 62 witness はすべて 1mod4 素因数のみ。素因数
   支持: 5(49 q0)・13(43)・17(36)・29(24)・37(18)・41(17)・53(9)・
   61(6)・73(5)・89(5)・101(3)・109(3)・97(2)・113(1)・173(1)。
3. **m の分布**: q0≥3 では witness の m∈{5,6} のみ（5 が 36 個・
   6 が 26 個）。
4. **LIFT 等号則（観察・全称予想は否定）**: minq(2m)=2·minq(m)
   （m 奇数・m≤31）は 16 対中 15 成立。**反例 m=15**:
   minq(30)=811801 < 2·571909=1143818（witness が奇数 M・LIFT'
   の不等号は成立）。等号の一般条件は未解決。
5. **REDUCE**: 62 値すべてで違反 0。
6. **n_full**: 新値の n_full は 41（q0=62）〜 213（q0=63）で
   すべて >22 ⟹ n≤22 盤の分母集合は不変（出版センサスと整合）。
   K2543 の初出予測 first(q0)∈{n_full,n_full−1} の n_full 側
   データが q0≤64 で全揃い。

## エピステミック状態

- 補題 INERT・TWO・REDUCE・EX'・LIFT'・FIRSTHIT: 全称・手証明
  （kit README・スクリプト docstring に証明全文）。
- 完全表: 62 値とも大域最小として証明済み（出版 34 = K2543 kit
  完全走査 + XR-2 独立再走査・新 28 = FIRSTHIT + xr_ext_verify.py
  のフィルタ独立再走査）。
- LIFT 等号則: 有限観察（反例で全称予想は refuted）。LIFT' は定理。
- 決定性: 拡張 3 回 byte-identical（sha256 8f454578…）・独立検証
  2 回 byte-identical。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費。

## 次の課題

1. q0=65..128 への拡張（EX' 上界とのギャップ: q0=63 で
   minq=4.5×10⁷ vs (1+3969)⁴≈2.5×10¹⁴）。
2. LIFT 等号の成立条件の理論化（m=15 型反例のメカニズム: 偶数 q0
   で奇数 witness が 2·minq(m) を下回る条件）。
3. 素因数支持の理論化（5・13・17・29 優位の理由・q0 と素因数選択
   の関係・q0=63 の粗さ 45,351,085 ≈ 2.6×q0=61）。
4. m∈{5,6} の理論的説明（witness で m≥7 が現れない理由）。

## 2250z 追記（n_full 列 erratum・K2547）

**erratum（本項の完全表 n_full 列・13 値・in-place 検証済み）**:
出版 n_full は各 q0 の witness 1 類（center/points フィールドの類）
のフル bbox だった。類不変量

> nfull*(q0) := minM(q0) の原始類（≥5 表現）全部のうちの
> フル類 bbox の最小値

をガウス整数因数分解による全表現列挙で計算し直すと、**62 値中
13 値**（q0=9:37→35・11:31→30・19:43→38・23:55→53・26:28→26・
28:61→60・29:70→64・32:56→49・43:95→89・46:38→37・51:152→146・
59:127→125・61:139→135）が訂正される。13 値はすべて未出現 q0 で、
出現済み分母（q0∈{3,4,5,6,7,8,10,14,22,18,34}）は出版=nfull* で
不変（K2543/K2546 の盤フィット則検証は影響なし）。minM・classes
集合・witness bbox（=出版 n_full）は 62/62 で再検証一致しており、
出版データ自体の誤りではない（allPass・kit
`census-first-appearance-n23-27-2250z-20261216/output/nfull-audit.json`）。

決定的だったのは q0=26: n=26 センサスで cd=26 の m≥5 円 24 個
（すべて M=123250）が実際に出現し first(26)=26 が確定したが、
出版 n_full(26)=28 のままでは盤フィット則（first∈{n_full,n_full−1}）
に違反する。nfull*(26)=26（8 つの size-5 類・bbox 24×26/26×24・
witness (7,13) 型の size-6 類 bbox 27×28 ではない）の訂正で
first(26)=26=nfull*(26) となり則は存続する。13 ケースの argmin は
すべて 5 点類（witness は 6 点類）。逆に q0=18 では 6 点類が最小
bbox をとる: 類サイズと bbox の順序は M 依存。

上記構造観察 6 の「n_full 側データが全揃い」は nfull* に読み替えて
使用すること（予測リストの更新版は K2547）。
