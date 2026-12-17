# loophole-support-0315z — first 達成 witness の支持族定理（K2560）+ loophole 集合の直接確定 8/62（K2559 訂正）

## 概要

高速レーン 0315z セッションの追加成果 2 本。

1. **K2560: first 達成 witness の支持族定理（全称・初等証明）**:
   first(q0) を達成する任意の M（ncut5min(M) = first(q0) を持つ M）は
   2^s·m（s ∈ {0,1}・m の素因数はすべて ≡ 1 mod 4）の形。これは
   K2544 の INERT/TWO（minq = 最小 M の族制限）を first 達成側に拡張
   したもので、first witness 探索の探索空間を FIRSTHIT 族に制限できる
   （系）。証明は支配公式
   **ncut5min(p²M') = p·ncut5min(M') − (p−1)**（p ≡ 3 mod 4・
   gcd(p,q0)=1）と「p | q0 なら p² | M は全類非原始」「4 | M は
   偶数 q0 で全類非原始・奇数 q0 で ncut5min(4M') = 2·ncut5min(M')−1」
   による。
2. **K2559 訂正: loophole 集合は 8 分母 {9, 21, 25, 41, 46, 47, 53, 63}**
   （従来の 6 分母から q0=9・46 を追加）。witnessM 記録ベースの分類で
   2 件が抜けていたのを、minM 類の ncut5 直接計算で訂正。あわせて
   **dichotomy 法則（62/62）**: minM の原始類の ncut5 最小値は
   {first, nfull*} のいずれかちょうど（中間値なし）。8 分母すべてに
   対して witness M を認証（config_enum 実行 6 本・K2559 記録 2 本を
   出版 class_check.py で再検証）。

## 定理（K2560・全称・手証明）

> **first(q0) を達成する任意の M は 2^s·m（s ∈ {0,1}・m の素因数は
> すべて ≡ 1 (mod 4)）の形である。**

証明: M が原始 ≥5 点類を持ち ncut5min(M) = first(q0) とする。

(i) p ≡ 3 (mod 4) が M を割るとする。奇数べきなら r₂(M) = 0 で
表現が存在しない。p² | M なら、p は Z で慣性（−1 は mod p の
非平方数）なので、p | x² + y² ⟹ p | x ∧ p | y、ゆえに
reps(M) = p·reps(M/p²)。
  - p | q0 のとき: z = p·z' の残差は両成分とも p の倍数
    （q0 = p·k のもとで p·a mod pk は p の倍数）なので
    gcd(ρx, ρy, q0) ≥ p ≠ 1、すべての類が非原始。矛盾。
  - gcd(p, q0) = 1 のとき: 類対応 z' ↦ p·z' は残差類の全単射
    （p は mod q0 の単元）で原始性を保存する（Bezout: 
    gcd(pa, pb, q0) = gcd(a, b, q0)）。スパンは
    span(z の類) = p·span(z' の類)（w0 シフトは一様）なので
    **ncut5min(p²M') = p·ncut5min(M') − (p−1)**。first ≥ 2 より
    これは ncut5min(M') ≥ first より真に大きく、first を達成しない。
    矛盾。
(ii) 4 | M なら x² + y² ≡ 0 (mod 4) ⟹ x, y とも偶数、
  reps(4M') = 2·reps(M')。
  - q0 偶数なら残差は偶数で gcd ≥ 2、非原始。矛盾。
  - q0 奇数なら 2 は単元で同様に
    ncut5min(4M') = 2·ncut5min(M') − 1 > first。矛盾。∎

**系（first 探索の枝刈り）**: first(q0) の witness 探索（M 走査型）は
族 F = {2^s·∏p^e : p ≡ 1 (mod 4), s ∈ {0,1}} に制限できる。これは
K2544 FIRSTHIT（minq 探索の族制限）の first 側対応物。v₂ = 1 扇区は
(1+i) 回転でスパンが保存されないため支配されず、倍加二分法
（K2557 アドエンダム・first(2m) < first(m)）はまさにこの扇区で
起こる。なお minq と異なり first witness の v₂ は偶数 q0 でも
1 になりうる（q0=46 の witness 791282 = 2·17²·37²）。

## K2559 訂正: loophole 集合の直接確定

minM（K2544 完全表・大域最小証明済み）の原始類を独立再計算し
（62/62 で監査の類集合・点集合と完全一致）、各類の ncut5 を直接計算:

- **loophole（minM が first を達成しない）は 8 分母**:
  {9, 21, 25, 41, 46, 47, 53, 63}。K2559 出版時の 6 分母
  {21, 25, 41, 47, 53, 63} は witnessM 記録ベースで、q0=9・46 は
  first 表に witnessM が記録されていなかったため unknown に分類
  されていた。発生率は 6/62 → **8/62** に訂正。
- **dichotomy（62/62・全称予想）**: minM の原始類の ncut5 最小値は
  すべての q0 で {first(q0), nfull*(q0)} のいずれかちょうど。
  loophole ⟺ 最小値 = nfull* > first（minM の最良 5 点部分集合が
  フル bbox と一致し、中間の緩みがない）。
- 8 分母すべての witness M を認証（下表）。6 分母は config_enum_big.js
  （0130z 出版版・byte-identical）の s=first 実行、2 分母（53・63）は
  K2559 記録の M を出版 class_check.py で再検証。全 8 件で
  witness M > minM（比 1.02〜1.24）・witness 類の ncut5 = first。

| q0 | first | minM | minM 因子 | best5 | nfull* | witness M | witness 因子 | 比 | gcd |
|----|-------|-----------|-----------|-------|--------|-----------|--------------|-------|-----|
| 9 | 34 | 27,625 | 5³·13·17 | 35 | 35 | 32,045 | 5·13·17·29 | 1.160 | 1,105 |
| 21 | 82 | 929,305 | 5·13·17·29² | 89 | 89 | 1,022,125 | 5³·13·17·37 | 1.100 | 1,105 |
| 25 | 89 | 1,623,449 | 17·29·37·89 | 101 | 101 | 1,769,377 | 17·29·37·97 | 1.090 | 18,241 |
| 41 | 86 | 3,788,705 | 5·17·29²·53 | 94 | 94 | 4,119,025 | 5²·37·61·73 | 1.087 | 5 |
| 46 | 36 | 772,850 | 2·5²·13·29·41 | 37 | 37 | 791,282 | 2·17²·37² | 1.024 | 2 |
| 47 | 95 | 5,784,025 | 5²·13²·37² | 103 | 103 | 7,193,425 | 5²·53·61·89 | 1.244 | 25 |
| 53 | 107 | 10,414,625 | 5³·13²·17·29 | 108 | 108 | 11,153,545 | 5·13·29·61·97 | 1.071 | 1,885 |
| 63 | 190 | 45,351,085 | 5·13·37·109·173 | 213 | 213 | 51,642,565 | 5·13·37·109·197 | 1.139 | 262,145 |

算術観察（有限・ヒューリスティック）: minM・witness とも素因数は
すべて ≡ 1 mod 4（q0=46 は +単一の 2）で K2560 の定理と整合。
5/8 は minM と witness が大きな共通核を共有（q0=63 は
5·13·37·109 共通・最終素因子 173→197 の交換）。q0=21 の witness
1,022,125 は q0=29 の minM と一致。

## 検証

1. **支配公式 A**: 133/133（p ∈ {3,7,11,19,23}×奇数 q0・minM 上で
   ncut5min(p²M') = p·ncut5min(M') − (p−1) を直接計算）。
2. **B（p|q0 非原始）**: 12/12（p ≡ 3 mod 4 のみ）。
3. **C（4|M）**: 奇数 q0 支配 8/8・偶数 q0 非原始 31/31。
4. **D（支持族）**: 出版 witness 76 件・minM 62 件とも違反 0。
   witness の v₂ 分布 {0: 63, 1: 13}。
5. **E（dichotomy）**: 62/62・違反 0・loophole 集合 {9,21,25,41,46,47,53,63}。
6. **独立 witness 検証**: 出版 class_check.py が 8 witness すべてで
   ncut5 = first を再現（class-check-witnesses.txt・60 類）。
7. **決定性**: verify_support.py 3 回 byte-identical
   （sha256 729d42bb…）。
8. minM 類の独立再計算が 2250z 監査（nfull-audit.json）と
   62/62 で類集合・点集合とも完全一致。

## エピステミック状態

K2560 定理は全称・初等証明（手証明 + 支配公式の有限機械検証による
整合確認）。loophole 集合・dichotomy は q0=3..64 の有限計算
（dichotomy の全称形は予想）。算術観察（共通核・比の範囲）は
ヒューリスティック。11×11 空盤は UNKNOWN 不変・verdicts 不消費・
check.py/build.py 未実施（repo checkout なし・慣例開示）。

## 再現手順

```sh
# 1) 支配公式・支持族・dichotomy の全機械検証（~2分）
#    nfull-audit.json は 2250z kit の出版版（203KB・本 kit からは参照のみ）
python3 scripts/verify_support.py \
  ../census-first-appearance-n23-27-2250z-20261216/output/nfull-audit.json \
  first-table-q0-1-80.json first-table-q0-81-100.json outputs
# 2) witness 探索実行（例: q0=9・s=first）
node scripts/config_enum_big.js --q0 9 --s 34 --blocks 24 --json outputs/wit-q9-s34.json
# 3) 独立類解析（出版検証器）
python3 ../first-config-enum-0130z-20261217/scripts/class_check.py 32045 9
```

入力: nfull-audit.json（2250z kit 出版版・research/experiments/census-first-appearance-n23-27-2250z-20261216/output/・本 kit には同 sha256 の参照記録のみ）・
first-table-q0-1-80.json（0130z kit）・first-table-q0-81-100.json
（0315z kit）。config_enum_big.js は 0130z 出版版と byte-identical
（sha256 465e8ba7…）。
