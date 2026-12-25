---
id: K3293-mixcen
kind: theorem-package
status: proved
topics: product-code, minimum-weight, census-formula, kernel-orbit, free-action, rep-invariance, all-parity, general-k, complete-classification
aliases: [MIXCEN, THM-MIXCEN all-parity general k>=2 min-word census #min(Prod E_d_i) = (1/2^{max(e-1,0)}) Sigma_{alpha-tuples with Prod alpha = M*} Pi C(d_i, s_i) e = number of even dims s_i = (d_i - alpha_i)/2 M* = max{Prod alpha < N} from K3290 THM-GENMIN, proof: kernel (c_i in {0, 1_d_i}, even #ones) acts FREELY on vector tuples, word <-> (u_i)/kernel-orbit with orbit size 2^{max(e-1,0)} (K3289 LEM-KDIM), Prod alpha = N - 2 wt is REP-INVARIANT (K3290 character-sum factorization) so min word iff every rep has Prod alpha = M*, vector-tuple count per alpha-tuple = Pi C(d_i, s_i), e=0 recovers K3290 THM-ODDCEN with correction 1, all-4 dims (K3292 COR-HAD) gives #min = (8^k - 2^k)/2^{k-1} e.g. k=4: 4080/8 = 510 words deriving K3289 OBS-E4-HAD count arithmetically, combined with K3291/K3292 closed forms both min value and min-word count are closed computations for arbitrary dims, mixcen 32 mixed cases 1584544 words exact agreement incl (6,6,3) 33 words (3,3,6,6) 36 words (4,4,4,4) 510 words]
relations:
  - type: resolves-open
    target: K3290
    note: "open_questions「偶数因子を含む一般次元での min 語センサス (カーネル軌道の重複計数・語 ↔ rep 全単射の喪失)」を THM-MIXCEN で解決。カーネルの自由作用と Πα の rep 不変性により、全奇の THM-ODDCEN に kernel 補正 1/2^{max(e−1,0)} を付けるだけで全パリティに拡張される。"
  - type: resolves-open
    target: K3292
    note: "open_questions「偶数因子込みでの min 語センサス (語 ↔ rep 全単射の喪失・カーネル軌道の重複計数・B1/B2/B3 のタプル重複)」を解決。全 4 では #min = (8^k − 2^k)/2^{k−1} となり K3289 OBS-E4-HAD の語数 510 が算術導出される。"
  - type: depends_on
    target: K3290
    note: "THM-GENMIN (最適化 characterization・Πα の rep 不変性) と THM-ODDCEN (全奇センサス = 補正 1 の特例) を基盤に使用。mixcen 32 案例で公式 vs 全語列挙の完全一致を機械検証。"
  - type: depends_on
    target: K3289
    note: "LEM-KDIM (カーネル = F_2^e 偶数和定数・軌道サイズ 2^{max(e−1,0)}・自由作用) を引用。"
  - type: related
    target: K3292
    note: "THM-MIXMSTAR/COR-HAD と組み合わせると min 値 (閉形式) と min 語数 (最適化 + センサス和) の両方が任意次元で閉じた計算になる。全 4 レジームでは #min = (8^k−2^k)/2^{k−1} = 2^{2k+1} − 2^... (k=4: 510)。"
  - type: related
    target: K3288
    note: "LEM-E3MIN の min 語がスライス族 (クリーンレジーム) であるという観察の計数側が全パリティで算術化される。"
artifacts:
  - research/experiments/mixcen-2145z-20261225/README.md
  - research/experiments/mixcen-2145z-20261225/scripts/verify_mixcen.py
  - research/experiments/mixcen-2145z-20261225/outputs/verify_mixcen.json
  - research/experiments/mixcen-2145z-20261225/outputs/verify_mixcen.log
open_questions: "M*-タプルの族構造 (A/B1/B2/B3) を使った混合パリティの min 語数の閉形式 (タプル重複の族間接続: A-タプルと B1-タプルが同一カーネル軌道に入る場合の整理)。min 語の Aut 作用への接続 (K3235/K3288 の min-slice recovery の一般レジーム条件)。全 4 以外で x = 1 (wt = N) の語が min 語数に現れるか (M* = 0 レジームでのみ wt = N 語が非 min 扱いになることの整理)。"
date: 2026-12-25
session: 2026-12-25 2145z fastlane
---

# MIXCEN: 全パリティ min 語センサスの一般公式（K3293）

Π_{i=1..k} E_{d_i} の最小語の個数を**任意の次元パリティ**で
与える。K3290 THM-ODDCEN (全奇) の kernel 補正付き一般化で
あり、K3290/K3292 が open として残した「偶数因子込みの
min 語センサス (カーネル軌道の重複計数)」を解決する。
K3291/K3292 の閉形式 M* と組み合わせると、min 値と min 語数
の両方が任意次元で閉じた計算になる。

## THM-MIXCEN (全称証明)

**主張**:
#min(Π E_{d_i}) = (1/2^{max(e−1,0)})·Σ_{α-タプル: Πα = M*}
Π_i C(d_i, s_i)。
e = 偶数次元の個数・s_i = (d_i−α_i)/2・M* = max{Πα_i < N}。

**証明**:
1. カーネル (c_i) (c_i ∈ {0, 1_{d_i}}・1_{d_i} ∈ E_{d_i} ⟺
   d_i 偶・#ones 偶数) はベクトルタプル (u_i) への加法作用
   として**自由** ((u_i) + (c_i) = (u_i) ⟹ c = 0)。語 ↔
   カーネル軌道で軌道サイズは一律 2^{max(e−1,0)}
   (K3289 LEM-KDIM)。
2. 各 rep の Πα は wt = (N−Πα)/2 (K3290 文字和積分解) を
   通じて wt だけで決まり **rep 不変**。よって語が min
   (wt = min) ⟺ すべての rep で Πα = M*。
3. Πα = M* を与える α-タプルごとのベクトルタプル数は
   Π C(d_i, s_i) (各 s_i を持つ u_i は C(d_i, s_i) 個)。
   これらの総和 = #min 語 × 2^{max(e−1,0)}。∎

**帰着**:
- e = 0: 補正 1 で K3290 THM-ODDCEN に一致。
- 全 4 (K3292 COR-HAD レジーム): M* = 0・α-タプルは
  「少なくとも 1 個の α_i = 0」で Σ = (8^k − 2^k)
  (α = 4: 1 ベクトル・α = 0: 6 ベクトル・α = −4: 1 ベクトル)。
  #min = (8^k − 2^k)/2^{k−1}: k=2: 30・k=3: 126・k=4: 510。
  K3289 OBS-E4-HAD の語数 510 が算術だけで出る。

## 機械検証 (mixcen-2145z-20261225)

verify_mixcen.py (stdlib のみ・決定的) 4 チェック:
- mixcen: 32 混合案例 1,584,544 語の全語列挙で min 値・
  min 語数が公式と完全一致 ((6,6,3) 33 語・(3,3,6,6) 36 語・
  (3,3,3,6) 24 語・(4,4,4,4) 510 語など)。
- all4cen: (4,4)/(4,4,4)/(4,4,4,4) の min 語数 30/126/510
  を公式と全語列挙の両方で確認。
- oddreg: 全奇 12 案例の回帰 (K3290 oddcen 値と完全一致)。
- obsreg4: (4,4,4,4) の 510 を算術のみで導出。
ALL PASS・決定性 (別 cwd 再実行・log byte-identical・11.4s)。

## エピステミックな位置づけ

- THM-MIXCEN は**全称証明** (自由作用 + rep 不変性)。
  検証器は独立検証 (158 万語の列挙で反例 0)。
- min 値 (K3292 閉形式)・min 語数 (本項目) ともに閉じた
  計算になった。残る open は min 語の Aut 作用への接続と
  混合パリティでの語数の族別閉形式 (タプル重複の整理)。
