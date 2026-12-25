---
id: K3270
title: "K2569 対称性強制予想は奇数側・偶数側とも反証 — 奇数: 非対称 slack 0 類 M=3265445（q0=11・w0=(2,5)・5 点・ncut5=198・ndiagMin=392）ほか 11 オービット 88 類。偶数: 非対称 slack 0 類 M=3272650（q0=9）ほか 4 オービット 32 類。拡張センサス 622,388 奇数 + 505,864 偶数類で奇数 L4 違反 0・偶数 L4 違反 40（すべて a/b 対称）・c/d 最小 slack 4（奇数）/8（偶数）不変・witness との交差 0"
kind: proposition
status: refuted
topics:
- rational-center
- circle-lattice-points
- class-invariant
- first-appearance
- number-theory
aliases:
- refuted (odd side): K2569's odd-side conjecture "slack <= 4 => lattice-reflection symmetric (equivalently asymmetric => slack >= 6)" is FALSE. Counterexample: primitive class M=3265445=5*17*41*937, q0=11, w0=(2,5), exactly 5 lattice points (-160,-36),(-132,98),(-124,108),(-76,146),(35,161) on the circle centered (2/11,5/11) radius^2=M/121; ncut5=198 (x-range 195, y-range 197), ndiagMin=392 (u-range 108, v-range 392), slack = 2*198-4-392 = 0; center fixes no Z^2-preserving reflection (2cx=4/11, 2cy=10/11, cx-cy=-3/11, cx+cy=7/11 all non-integer), and any reflection symmetry of a concyclic set with >=3 non-collinear points must fix the circumcenter, so the class is asymmetric
- refuted (even side, same session addendum): K2569's even-side conjecture "all even-M classes with slack <= 4 are symmetric (types a/b only)" is ALSO FALSE. Even-M extension census (M<=4e6, q0=3..49, M=0,2 mod 4): 32 asymmetric classes with slack<=4 in 4 complete orbits: (3036370,11) slack 0 size 5, (3272650,9) slack 0 size 8, (1596130,11) slack 4 size 5, (2785450,11) slack 4 size 8. Even-band calibration: 99,136 published classes reproduced exactly (slackHist {4:12, 6:4, 8:40, ..., -2:12}); even L4 violations extend 12 -> 40, ALL remaining type a/b symmetric; even a/b classes newly reach slack 0 (M=1817810 q0=3, M=1149850 q0=7) and slack 2 (M=1036850/2544050/3534980 q0=3) which the published band had none of; even c/d minimum slack 8 (M=2605114, q0=5)
- census: extension of the published probe_symtab2 census in 2 directions (1e6 < M <= 4e6, odd q0 = 35..49): 496,500 new classes on top of the reproduced 125,888 published ones (622,388 total, odd M = 1 mod 4). The 88 asymmetric slack<=4 classes form exactly 11 complete w0-orbits (8 classes each) at (M,q0) = (3265445,11) slack 0; (2082925,7),(2852005,19),(2984605,9),(3850925,11) slack 2; (1630525,11),(1954745,23),(2488085,11),(3240625,13),(3439085,7),(3908125,9) slack 4. All in 1e6 < M <= 4e6 with q0 <= 23 (zero in the q0=35..49 extension alone); all M divisible by 5 with >=4 prime factors 1 mod 4 counted with multiplicity (observation)
- unaffected: "optimal class => slack >= 4" (the surviving route to first(2q0) <= first(q0)-3) is untouched: the 11 counterexample orbits have ZERO overlap with the 49 published witnesses (q0=3..99, witnessM list). Via K2568's identity the counterexamples are classes whose doubling drops ncut5 by only 1 (slack 0) or 2 (slack 2), but they do not achieve first(q0)
- survives: Lemma CD (type c/d => slack >= 4) holds on the extension band: 168,324 c/d classes, minimum slack exactly 4 (M=2679421, q0=5, w0=(0,4), 8 points, n=401, nd=794); c/d slack<=10 detail in census-cdlow.jsonl (252 records)
- L4 extension: zero violations of ndiagMin <= 2*ncut5-4 on all 622,388 odd classes (5x the published finite support); L4 equality (slack 0) is now realized both by a symmetric class (M=883745, type a/b) and by an asymmetric one (M=3265445), so L4 tightness does not depend on symmetry
- verification: 2 implementations agree (census port of verify_doubling.js + independent verify_counter.js: direct sqrt rep enumeration, binary-search + sliding-window feasibility for the 5-subset minima, direct enumeration of all 4 lattice-reflection families fixing the circumcenter); odd 632/632 detail records PASS (88/88 asymmetric slack<=4), even 200/200 PASS (32/32 asymmetric slack<=4); q0=37 witness (M=2401165) cross-check exact match with published witness-slack.json (8 classes, n=80, nd=116, s=40); odd census deterministic 3x byte-identical, even details/cdlow 3x byte-identical (summary data fields identical, meta.elapsedSec only varies)
relations:
- type: refutes
  target: K2569
  note: 奇数側予想（slack ≤ 4 ⟹ 格子鏡映対称・非対称 ⟹ slack ≥ 6）の反証。最小反例 M=3265445・q0=11・w0=(2,5)・slack 0・非対称。偶数側予想も同一セッションの追加走査で反証（M=3272650・q0=9 ほか 4 オービット 32 類）。K2569 は全体として反証確定
- type: related
  target: K2567
  note: 同項の「対称性強制予想が本項の反例の構造的説明を与える」という見通しは撤回（K2569 反証）。類レベル −8/−6 反証・L4 タイト性・「最適類 ⟹ slack ≥ 4」の有限支持はすべて無傷
- type: related
  target: K2563
  note: 次課題2 の構造ルート (i)（K2569 経由）は閉じた。残る経路は「最適類 ⟹ slack ≥ 4」の直接証明（反例類は全て非最適なので無影響）。L4 の機械支持は 622,388 類に拡張（違反 0）
- type: related
  target: K2568
  note: 反例類は slack 0/2 すなわち倍化で ncut5 が 1/2 しか落ちない類として恒等式で特徴づけられる（難クラスだが first(q0) 非達成で −3 問題に無害）
artifacts:
- path: research/experiments/slack-symmetry-ext-1705z-20261225/README.md
  role: proof
  note: 反証パッケージ・拡張センサス・検証構成・エピステミック状態
- path: research/experiments/slack-symmetry-ext-1705z-20261225/scripts/census_slack_ext.js
  role: verifier
  note: 奇数 M 拡張センサス（出版 verify_doubling.js 逐語移植+バケット高速化・前セッションで 2 バグ修正+selftest 済み）
- path: research/experiments/slack-symmetry-ext-1705z-20261225/scripts/census_even_ext.js
  role: verifier
  note: 偶数 M 拡張センサス（K2569 偶数側検証・同一コードの M 歩進のみ変更）
- path: research/experiments/slack-symmetry-ext-1705z-20261225/outputs/census-even-summary.json
  role: data
  note: 偶数 M 集計（出版帯 99,136 類完全再現・拡張帯 406,728 類・L4 違反 40）
- path: research/experiments/slack-symmetry-ext-1705z-20261225/outputs/census-even-details.jsonl
  role: data
  note: 偶数 M slack ≤ 8 の 200 類明細
- path: research/experiments/slack-symmetry-ext-1705z-20261225/outputs/census-even-cdlow.jsonl
  role: data
  note: 偶数 M c/d 類 slack ≤ 10 の 44 レコード
- path: research/experiments/slack-symmetry-ext-1705z-20261225/outputs/verify-counter-even.jsonl
  role: data
  note: 偶数 M 独立検証全出力（200 レコード・全 PASS）
- path: research/experiments/slack-symmetry-ext-1705z-20261225/scripts/verify_counter.js
  role: verifier
  note: 独立検証器（別アルゴリズム: 直接 sqrt 全走査・二分探索+sliding-window・鏡映 4 族直接全列挙）
- path: research/experiments/slack-symmetry-ext-1705z-20261225/scripts/selftest_metrics.js
  role: verifier
  note: メトリクス自己テスト（56 類ブルートフォース照合 0 不一致）
- path: research/experiments/slack-symmetry-ext-1705z-20261225/outputs/census-summary.json
  role: data
  note: 集計（pub 帯完全再現 125,888 類・拡張帯 496,500 類・L4 違反 0）
- path: research/experiments/slack-symmetry-ext-1705z-20261225/outputs/census-details.jsonl
  role: data
  note: slack ≤ 8 全 632 類明細（argmin 部分集合・ペア構造）
- path: research/experiments/slack-symmetry-ext-1705z-20261225/outputs/census-cdlow.jsonl
  role: data
  note: c/d 類 slack ≤ 10 の 252 レコード（Lemma CD 研究用）
- path: research/experiments/slack-symmetry-ext-1705z-20261225/outputs/verify-counter.jsonl
  role: data
  note: 独立検証全出力（632 レコード・全 PASS）
- path: research/experiments/slack-symmetry-ext-1705z-20261225/MANIFEST-sha256
  role: manifest
  note: 全ファイル SHA-256・決定性 3 回 byte-identical
scope: 反証は有限計算で完結（全称命題の否定は反例 1 つで厳密・2 実装一致・鏡映非存在は初等論証・奇数側・偶数側の両方で反例あり）。センサス数値は有限（M ≤ 4e6・q0 ≤ 49・奇数 M ≡ 1 mod 4・偶数 M ≡ 0, 2 mod 4）。Lemma CD・「最適類 ⟹ slack ≥ 4」は有限観測のまま。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）
evidence: counterexample_M3265445_q0_11_w0_2_5_slack0_asymmetric_machine_verified_two_implementations_independent_reflection_enumeration_88_asym_slack_le4_in_11_complete_orbits_odd_side_even_side_both_refuted_even_32_asym_in_4_orbits_min_M3272650_q0_9_census_622388_odd_plus_505864_even_classes_odd_l4_zero_violations_even_l4_violations_40_all_ab_symmetric_cd_min_slack4_odd_8_even_witness_overlap_zero_determinism_3x
---

# K2569 対称性強制予想の反証（奇数側・偶数側）

## 反証

> **定理（反証）**: K2569 の奇数側予想「slack(C) ≤ 4 ならば類 C は
> 格子を保つ鏡映対称をもつ（非対称 ⟹ slack ≥ 6）」は偽。

**反例**: M = 3265445 = 5·17·41·937（奇数）・q0 = 11（奇数 ≥ 3）・
w0 = (2,5)（原始: gcd(2,5,11)=1）の類。

- 点集合は 5 点: (−160,−36), (−132,98), (−124,108), (−76,146), (35,161)。
  中心 (2/11, 5/11)・半径² = M/121 の円上（全点機械検証済み）。
- ncut5 = 198（x-range 195・y-range 197）。
- ndiagMin = 392（u = x−y の range 108・v = x+y の range 392）。
  5 点類なので 5 点部分集合は一意。
- slack = 2·198 − 4 − 392 = **0**。
- **非対称**: Z² を保つ鏡映は 4 族 x↦k−x・y↦k−y・(x,y)↦(y+c,x−c)・
  (x,y)↦(c−y,c−x)（k, c ∈ Z）で、点集合の鏡映対称は外接円の中心を
  固定する（≥3 点の非共線な共円点集合は円を決定するため）。
  中心 (2/11, 5/11) について 2cx = 4/11・2cy = 10/11・
  cx−cy = −3/11・cx+cy = 7/11 はいずれも整数でないので、
  中心を固定する鏡映は存在しない。

仮定（slack ≤ 4・原始・奇数 M・奇数 q0 ≥ 3）を満たし結論が偽。

## 反例の全体像

拡張センサス（1e6 < M ≤ 4e6 × q0 = 3..49、M ≤ 1e6 × q0 = 35..49）で
非対称かつ slack ≤ 4 の類は 88 個。slack 0 が 8 類（M=3265445 の
1 オービット）・slack 2 が 32 類（4 オービット）・slack 4 が 48 類
（6 オービット）。11 個の (M, q0) の各 8 類 = w0 の完備オービット
（明細はキット README の表）。

## 偶数側の反証（同一セッションの追加走査）

K2569 偶数側予想「slack ≤ 4 の偶数 M 類は対称（a/b のみ）」も反証。
偶数 M 拡張センサス（M ≤ 4e6・q0 = 3..49・出版帯 99,136 類は完全再現）で
非対称 slack ≤ 4 が **32 類**（4 完備オービット）: (3036370, 11) と
(3272650, 9) が slack 0、(1596130, 11) と (2785450, 11) が slack 4。
独立検証 200/200 PASS（うち非対称 32/32）。偶数側の副次観察:
L4 違反（slack −2）は 12 → 40 類だがすべて a/b 対称のまま・
a/b が slack 0/2 に到達（出版帯には 0 件だった）・c/d の最小は 8。

## 影響と無影響

- **K2569 は奇数側・偶数側とも反証確定**（対称性強制は slack の
  必要条件ではない）。
- **「最適類 ⟹ slack ≥ 4」は無傷**: 11 オービットと 49 出版 witness
  （q0 = 3..99）の witnessM は 0 交差。first(2q0) ≤ first(q0)−3 への
  残る経路は「最適類 ⟹ slack ≥ 4」の直接証明に絞られたまま。
- **Lemma CD（c/d ⟹ slack ≥ 4）は拡張帯でも生存**（168,324 c/d 類の
  最小 slack 4・M=2679421）。
- **L4（奇数 M）は 622,388 類で違反 0**（出版支持の 5 倍）。L4 等号
  （slack 0）は対称類（M=883745）でも非対称類（M=3265445）でも
  実現し、タイト性は対称性に依存しない。

## 機構の観察（有限・未理論化）

反例の 5 点構成は bbox 195×197（ほぼ正方形）で v = x+y が
W+H = 392 をちょうど飽和し（対角コーナー対）、u = x−y は 108 に
圧縮されている。K2569 が予想した「ニアタイト構成が中心の格子線上
配置を強制する」機構は、v 飽和 + u 圧縮の構成では働かない。
反例 M はすべて 5 の倍数かつ ≡ 1 (mod 4) の素因数を重複込み
4 個以上もち、表現数が豊富で剰余分割が「5 点だけ残る」極端な
分割を作りやすい（観察）。

## エピステミック状態

反証は有限計算で完結し、2 実装（逐語移植センサス + 別アルゴリズム
独立検証器）で数値一致。非対称性は鏡映 4 族の直接全列挙に加えて
「格子鏡映は外接円中心を固定する」初等論証で二重に裏付けられる。
センサス・Lemma CD・最適類版の有限支持は計算で、全称証明ではない。
11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
（repo checkout なし・慣例開示）。
