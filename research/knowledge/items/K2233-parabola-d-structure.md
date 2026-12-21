---
id: K2233
title: "b1 モーメント合同式の数論的構造定理（記号証明）: D(k)=k²−5k+8 は Q(√−7) のノルム D=N((2k−5+√−7)/2) で奇素因数 p≠7 はすべて (−7|p)=1・7|D ⟺ k≡6 (mod 7) かつ v₇(D)=1（Theorem A）。4A ≡ −8(2k−5) (mod D) により gcd(2A,D) の奇部分は {1,7} に限る（Theorem B・K2231 の g=2^a·7^b 観察の定理化）。生存盤は各奇素因数 p∉{7}, p∤N で (N(2k−5)|p)=1 が必要（Theorem C・QR 必要条件）。出版18生存盤はすべて PASS・QR 単独で k≤10⁴ の7498盤中5106盤 (68%) をkill"
kind: proposition
status: proved
date: 2026-12-13
experiment: research/experiments/parabola-d-structure-0410z-20261213/
topics: [geometry, maximal-safe, counting-bounds, verification, parabola]
aliases:
- D(k) is a Q(sqrt(-7)) norm; odd prime factors are split primes (discriminant -7)
- 7 divides D iff k = 6 mod 7, always with v7(D)=1
- 4A = -8(2k-5) mod D; odd part of gcd(2A,D) is 1 or 7 (theorem form of K2231's observation)
- QR necessary condition for b1 survival: (N(2k-5)|p) = 1 for every odd p|D, p not 7, p not dividing N
- QR condition alone kills 5106 of 7498 boards for k <= 10^4 (68%), all 18 published survivors PASS
relations:
- type: extends
  target: K2231
  note: "K2231 §1 の観察（g=2^a·7^b・D の奇素因数は (−7|p)=1・Q(√−7) と同じ数体）を Theorem A/B として記号証明で定式化。掃引アルゴリズムの健全性の理論的根拠を与える"
- type: related
  target: K2229
  note: "K2229 の UFD 解析と同じ数体 Q(√−7)。D は (2k−5+√−7)/2 のノルムで、奇素因数の分裂性制限は K2229 と整合（本項の判定には UFD は未使用・初等合同式で完結）"
- type: related
  target: K2226
  note: "Theorem C は K2226 補題の生存条件（∃S: D | N+2A·S²）から導かれる必要条件の素因数ごとの読み下ろし。b1 掃引の前段フィルタとして使える"
artifacts:
- path: research/experiments/parabola-d-structure-0410z-20261213/README.md
  role: proof
  note: "§1 定理の陈述と証明の概略・§2 機械検証の構成・§3 エピステミクス"
- path: research/experiments/parabola-d-structure-0410z-20261213/scripts/verify_identities.py
  role: verifier
  note: "I3: v₇(D)=1・gcd(2A,D) 奇部分∈{1,7}・7|D⟺k≡6 (mod 7) を k=4..299,999 で検証。I4: D の奇素因数 p≠7 がすべて (−7|p)=1 を k=4..19,999 で検証。I5/I6: 全3点組モーメント恒等式と b2 代数をランダム2000ケースで検証"
- path: research/experiments/parabola-d-structure-0410z-20261213/scripts/qr_theorem.py
  role: verifier
  note: "Theorem C を出版18生存盤（k=4..4,616,155）で検証（全 PASS）・k≤10⁴ の7498盤で QR 単独 kill 力を測定（5106 kill・既知生存12盤はすべて QR-pass 内）"
- path: research/experiments/parabola-d-structure-0410z-20261213/output/
  role: data
  note: "identities.log（ALL PASS）・qr_theorem.log（18盤 PASS・QR-pass リスト）・MANIFEST-sha256"
- path: research/experiments/parabola-b1-bigint-d-structure-thirdparty-xcheck-0434z-20261213/
  role: verifier
  note: "0434z 第三者検証キット（出版キットコード不使用・45 check PASS・Theorem A/B/C と QR kill 力の独立再現・検証側バグ2件の開示含む）"
scope: "放物線零和盤 board(n)=[−n,n] の budget-1 モーメント法（K2226/K2231）に現れる整数 D=k²−5k+8・A=[k(k−3)/2]²−(k−2)・N=2n(n+1)(2n+1)/3 の数論的構造の全称定理（全 k≥4）。Theorem C は生存盤への必要条件"
evidence: "Theorem A: 4D=(2k−5)²+7 は恒等式で D=N((2k−5+√−7)/2)。p|D・p≠2,7 なら (2k−5)²≡−7 (mod p) なので (−7|p)=1。x=2k−5=7m なら 4D=7(7m²+1)・7m²+1≡1 (mod 7) なので v₇(D)=1・7|D⟺k≡6 (mod 7)。Theorem B: k²≡5k−8 (mod D) のもとで k³≡17k−40・k⁴≡45k−136 なので (k²−3k)²=k⁴−6k³+9k² ≡ (45k−136)−6(17k−40)+9(5k−8) = −12k+32 (mod D)。4A=(k²−3k)²−4(k−2) ≡ −12k+32−4k+8 = −16k+40 = −8(2k−5) (mod D)（I3 で k=4..299,999 を機械検証）。系: p|gcd(2A,D) 奇素数なら p|(2k−5)（Theorem B）かつ p|4D−(2k−5)²=7 なので p=7。Theorem C: 生存 ⟺ ∃S: D|N+2AS²。p|D・p∤N・p∤2A なら mod p で 2AS²≡−N は可解でなければならず、Theorem B より 2A≡−4(2k−5) (mod p) なので (−N·2A|p)=(N(2k−5)|p)=1 が必要。p|2A は p=7（Theorem B）か p=2 のみで、p=7 は v₇(D)=1（Theorem A）より S について線形条件になり Legendre 条件を生まない。機械検証: I3/I4（ALL PASS）・18生存盤の Theorem C 全 PASS（偽陰性なしの健全性確認）・QR 単独では k≤10⁴ で 7498盤中 5106盤をkill（68%）・QR-pass 2392盤中の実際のkill 2380盤より QR は強いが独立でない第一段フィルタ"
solution:
  board: 放物線零和盤 board(n) = [−n,n]（零和4点 = 共円4点と同値・飽和 = 極大安全）
  level: strong
  outcome: proved
  classification: [counting-bounds, maximal-safe]
  coverage: "全 k≥4・全 n（Theorem A/B は D(k)・A(k) の全称命題・Theorem C は b1 境界盤 n=n_b(k) の生存への必要条件）"
  conditions: 標準の飽和・安全定義（K2200 と同一）・K2226/K2231 のモーメント補題の前提
  verification: [paper-proof, machine-check]
  certificate: 記号証明（mod p / mod D の多項式合同）+ I3/I4 の有限交叉確認 + 18生存盤での Theorem C 全 PASS
  independent_check: "I3 は k=4..299,999・I4 は k=4..19,999（D~4×10¹⁰ まで試除）の独立機械検証。qr_theorem.py は18生存盤（K2231 出版リスト・ハードコード非依存で再導出）で PASS を確認。QR-pass リストの既知生存12盤包含も機械確認。0434z 第三者検証（research/experiments/parabola-b1-bigint-d-structure-thirdparty-xcheck-0434z-20261213/・出版キットコード不使用）で Theorem B を k=4..299,999・Theorem A 帰結を k=4..2,000・QR 単独 kill 5106/QR-pass 2392（k≤10⁴）・生存12盤の QR-pass 包含を独立実装で再現（Part1 21 + Part2 16 check PASS・検証側バグ2件はキット README に開示）"
  note: "Theorem C は必要条件のみ（PASS しても生存しない・QR-pass は存在主張ではない）。QR 条件は掃引の前段フィルタとして実装価値があるが、本項の主寄与は構造の全称定理化。K番号は仮番号（統合時に再採番されうる）。11×11 空盤には影響しない"
---

# K2233: D(k) 構造定理と QR 必要条件

## 1. 定理

D := k²−5k+8・A := [k(k−3)/2]²−(k−2)・N := 2n(n+1)(2n+1)/3 とする。

**Theorem A**. 4D = (2k−5)²+7、すなわち D = N((2k−5+√−7)/2)。
D の奇素因数 p ≠ 7 はすべて (−7|p) = 1。7 | D ⟺ k ≡ 6 (mod 7)、
かつ常に v₇(D) = 1。

**Theorem B**. 4A ≡ −8(2k−5) (mod D)。系: gcd(2A, D) の奇部分は
{1, 7} に限る（K2231 の観察 g = 2^a·7^b の定理化）。

**Theorem C**. b1 境界盤がモーメント条件を生き残る
（∃S: D | N + 2A·S²）なら、D の各奇素因数 p ∉ {7}・p ∤ N に対して
(N·(2k−5) | p) = 1 が必要。

## 2. 証明の骨子

- A: p | D・p ≠ 2,7 なら (2k−5)² ≡ −7 (mod p)。x = 7m なら
  4D = 7(7m²+1) で 7m²+1 ≡ 1 (mod 7)。
- B: k² ≡ 5k−8 (mod D) を繰り返し使う記号展開で
  (k²−3k)² ≡ 4(k−4)² ≡ −12k+32 (mod D) から 4A ≡ −8(2k−5)。
  p | gcd(2A, D) 奇素数なら p | (2k−5) かつ p | 4D−(2k−5)² = 7。
- C: mod p で 2A·S² ≡ −N は可解である必要があり
  2A ≡ −4(2k−5) (mod p)（Theorem B）より
  (−N·2A | p) = (N(2k−5) | p) = 1。p = 7 は v₇(D) = 1 より
  S への線形条件で Legendre 条件を生まない。∎

## 3. 機械検証と QR フィルタの効力

- I3/I4（`verify_identities.py`）: k=4..299,999 で Theorem A/B の
  帰結をすべて検証（ALL PASS）。
- 18生存盤（k=4..4,616,155）は Theorem C を全 PASS（必要条件の健全性）。
- QR 単独の kill 力（k≤10⁴・7498盤）: **5106 kill (68%)**。
  既知生存12盤はすべて QR-pass 内（矛盾なし）。

## 4. エピステミクス

- Theorem A/B/C は記号証明による全称定理。I3–I6 は有限交叉確認で、
  有限検証を全称主張の根拠にはしていない。
- Theorem C は必要条件。QR-pass は存在主張ではない。
- 11×11 空盤には影響しない。K番号は仮番号。

## 5. 第三者検証（0434z・2026-12-13）

0434z 長期レーンが出版キットコード不使用の独立実装で再現
（`research/experiments/parabola-b1-bigint-d-structure-thirdparty-xcheck-0434z-20261213/`・45 check PASS）:
Theorem B を k=4..299,999・Theorem A 帰結を k=4..2,000・
QR 単独 kill 5106/2392（k≤10⁴）・生存12盤の QR-pass 包含。
検証側バグ2件（Tonelli-Shanks 更新漏れ・pin-rule parity 見落としに
よる k=232 偽アラーム）はキット README に開示済み。
