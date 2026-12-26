# claim 2026-12-26 0645z: fam1-shape (i4r1shape)

- **status: CLOSED**
- session: 2026-12-26 0645z fastlane (compaction 継続)
- lane: fam1 形状 (K3339/K3342 の直接継続)

## claim

K3342 の次課題「z の (t,b) 閉形式」「canonical G = 25 の全称証明」と、
前半 (compaction 前) で設計した「k=3 fam1 I4R1/I1I5 のブランチ記号検証」を
完了する:

1. **K63-FAM1-SHAPE (K3346・全称)**: 全 fam1 I4R1/I1I5 インスタンスで
   k=3 (両 w0x)・close pair 唯一 (生 A-gap 18・canonical G=25)・
   Dx=3・Dy=0・z = −(8s+168)/25 (j=K') / −(8s+7)/25 (j=0)。
   証明: 補題 S0 (c 強制・β の象限分析)・S1 (軌道 {O_{K−4},O_{K−2},O_K})・
   C (gcd(α₀,ᾱ₀)=1) + 8 sub-class の記号一次検証
   (branch モード 536 チェック ALL PASS・Fraction 厳密演算)。
2. **反例**: M=98125=5⁴·157 は k=3・非 fam1・Dx=9 ≠ 3。
   「k=3 I4R1 ⟹ Dx=3」の字義全称版は偽 (fam1 スコープ版が正)。
3. **機械検証**: census s ≤ 31622 (219+41 インスタンス・520 クラス違反 0・
   M ≤ 10⁹ で旧 census 52+12 と一致)・oos (31622,60000] 147+29 インスタンス
   全予測成立・pattern ≤ 10⁹ (I4R1 30205 クラス k∈{2,3} のみ・
   I1I5 6906 クラスすべて k=3・k=3 内 fam1 ⟺ Dx=3 両方向完全一致)。

## 結果 (CLOSE 時点)

- branch: 8 sub-class (I4R1 s≡4,104,46,146 mod 150・
  I1I5 s≡46,296,454,704 mod 750) 536 チェック ALL PASS。
- census: checks 全 0 fail (k3/cp/G/shape/zform/orbit)。
- oos: 352 クラス all_ok=true。
- pattern: tally I4R1 {k=2:15100, k=3:15105, fam1∧Dx3:52, fam1∧¬Dx3:0,
  ¬fam1∧Dx3:0, ¬fam1∧¬Dx3:15053}・I1I5 {k=3:6906, fam1∧Dx3:12,
  fam1∧¬Dx3:0, ¬fam1∧Dx3:0, ¬fam1∧¬Dx3:6894}。
- K番号は出版時 K3346 (push 直前に直近 commit 履歴で空きを再確認。
  K3340-K3345・K3350-K3354・K3390-K3392 は使用済みで K3346 は空き)。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py は
  repo checkout なしのため未実施 (慣例開示)。

## 前半 (compaction 前) からの修正

- I1I5 residue class: s ≡ 46, 204 (mod 250) (旧計画 (102,148) は誤り)。
- c は自由パラメータでなく j で強制 (ブランチ表 4→2/族に崩壊)。
- branch_of_alpha 同伴チェックバグ修正 (±q, ±iq を同伴と判定)。
- s₀ は実インスタンスに限る (q 素数でないと goodness 一意性が崩れる)。

kit は research/experiments/i4r1shape-0645z-20261226/
(scripts/i4r1shape.py・outputs 4 種・README・MANIFEST-sha256)。
