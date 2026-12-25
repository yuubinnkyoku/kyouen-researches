---
id: K3262-holc-pk-orbits
kind: theorem-package
status: proved
topics: permutation-group, holomorph, conjugacy-class, full-cycle, prime-power, orbit-structure, multiplier-image, crt, class-number
aliases: [HOLC-PK-ORBITS, COR-PK Hol(C_{p^k}) has exactly k orbits typed by ord_U(a), COR-PK im mu_j = 1 + p^j Z/p^k, COR-PK ratio = class number = p^{k-1}, COR-PK2 Hol(C_{2^k}) k-1 orbits ratio 2^{k-2}, COR-CRT orbit count and ratio factor over prime powers, #orbits >= 3 smallest example Hol(C_27) 3 orbits, Hol(C_81) 4 orbits, Hol(C_64) 5 orbits, subgroup classification c'c^{-1} = 1 mod p^j]
relations:
  - type: depends_on
    target: K3260
    note: "LEM-MU（im μ は U(N) の部分群で軌道不変量）・THM-COUNT（#full = (|G|/N)·Σ_O φ(N)/|im μ_O|）・R の定義を継承し、その open「#orbits ≥ 3 の例の探索」を Hol(C_N) 族内で解決する。"
  - type: generalizes
    target: K3259
    note: "Hol(C_8) / Hol(C_9) の軌道データ（2 軌道 / 3 軌道・ratio 2 / 3・im μ {1,4,7}）を素冪の一般則（COR-PK / COR-PK2）へ昇格する。"
  - type: related
    target: K3261
    note: "K3260 open #3 を Hol(C_N) 族内で完全に解決する。一般推移群での軌道数の組合せ論は open のまま。"
  - type: related
    target: K3277
    note: "open「1+p^jZ ⊆ E_{p^k} の軌道論的意味（Hol ∩ A の多軌道構造）」を K3277 THM-HOL-A が解決（N 奇の Hol(C_N)∩A_N 完全決定: per-orbit 分裂規則・ratio 2 倍化・im μ_{G'} = im μ_O ∩ E_N）。"
artifacts:
  - research/experiments/holc-pk-orbits-1315z-20261225/README.md
  - research/experiments/holc-pk-orbits-1315z-20261225/scripts/holc_pk_orbits_verify.py
  - research/experiments/holc-pk-orbits-1315z-20261225/outputs/holc_pk_orbits_verify.json
  - research/experiments/holc-pk-orbits-1315z-20261225/outputs/holc_pk_orbits_verify.log
open_questions: "一般の推移群 G（Hol(C_N) 以外）での #orbits(R(G)) の上界・下界の組合せ論（K3260 open #3 の一般部）。leak 家族 Aut(E_m×E_n) の正規化群の乗数構造への COR-PK 型解析の適用（K3260 open #1）。Hol(C_{p^k}) の im μ_j = 1+p^jZ と K3261 の E_{p^k}（符号核）の交わりの一般則: 1+p^jZ ⊆ E_{p^k} は常に成り立つ（k 偶で E = U、k 奇で (a/p) = +1）。【K3277 で解決】この包含の軌道論的な意味は Hol∩A の非 translation 軌道の分裂安全性であり、Hol(C_N)∩A_N（N 奇）の多軌道構造は K3277 THM-HOL-A で完全決定（分裂 ⟺ N 非平方 ∧ im μ_O ⊆ E_N ⟺ 全 translation 型素冪成分の指数偶・ratio(Hol∩A) = ratio(Hol)·(1+[N 非平方])）。"
date: 2026-12-25
session: 2026-12-25 1315z fastlane
---

# K3262: Hol(C_{p^k}) の軌道構造の完全決定と #orbits >= 3 の初例

## 主張（proved・全称）

### COR-PK（p 奇素数・k >= 1）
Hol(C_{p^k}) の R 上の共役軌道（R := full p^k-cycle を含む ⟨c⟩ 型部分群・K3260 の定義）は **ちょうど k 個**で、タイプ j := ord_U(a)（m_{a,c} の a の位数、a = 1 で j = 0）により分類される:

- #full = (p-1)·p^{2k-2}・|R| = p^{k-1}・ratio = 類数 = p^{k-1}。
- 軌道 0 = {⟨t⟩}（サイズ 1・im μ_0 = U(p^k)）。
- 軌道 j >= 1（a の位数 p^j・j = 1..k-1）のサイズは (p-1)·p^{j-1}・im μ_j = 1 + p^j Z/p^k（位数 p^{k-j}）。
- 部分群分類: ⟨m_{a,c}⟩ = ⟨m_{a,c'}⟩ ⟺ c'c^{-1} ≡ 1 (mod p^j)。

証明の骨子: (i) full ⟺ (ord(a) = p^j, b ∈ U)（Σ_{i<p^j} a^i ≡ p^j (mod p^k) と m^{p^j} = t_{b·p^j} の位数評価）。(ii) 部分群等式は m^v（v ≡ 1 mod p^j）の第 2 座標 c·Σ_{i<v} a^i ≡ cv (mod p^k) で判定。(iii) 軌道内推移性: m_{u,0} 共役で c ↦ uc であり U(p^k) はアーベルなので剰余類上推移的。(iv) im μ_j = 1 + p^j Z は μ(m_{u,0}) = u から。

### COR-PK2（p = 2・k >= 2）
Hol(C_{2^k}) では #full = 2^{2k-3}・軌道数 = k - 1・ratio = 2^{k-2}:

- タイプ j（2 <= j <= k-2・a = 1 + 2^j の奇倍数）: サイズ 2^{j-1}・im μ_j = 1 + 2^j Z/2^k。
- タイプ 1（a = 1 + 2^{k-1}・位数 2）: サイズ 1・im μ_1 = U(2^k)。
- a ≡ 3 (mod 4) は非正則: (1+a) の対消去により v_2(Σ_{i<v} a^i) >= j+1 となり full を与えない。

### COR-CRT（全 N）
N = ∏ q_i^{k_i} に対し Hol(C_N) ≅ ∏ Hol(C_{q_i^{k_i}})（CRT 成分別作用）であり、R・軌道・im μ・#full・ratio はすべて素冪成分の積。したがって全 N で

#orbits(Hol(C_N)) = ∏_{q 奇} k_q · max(1, k_2 - 1)、ratio = ∏_{q 奇} q^{k_q - 1} · 2^{max(0, k_2 - 2)}

### K3260 open #3 の解決（#orbits >= 3 の例）
- Hol(C_27)（3 軌道: サイズ {1, 2, 6}・im μ 位数 {18, 9, 3}・ratio 9）が最小例。
- 一般に Hol(C_{p^k})（k >= 3）は k 軌道、Hol(C_{2^k})（k >= 4）は k-1 軌道、CRT により任意個の軌道を構成できる（例: N = 27·25 = 675 は 3·2 = 6 軌道）。

## 検証（computed・有限アンカー）

`scripts/holc_pk_orbits_verify.py`（stdlib のみ・決定的・約 6.5 秒）が 5 checks ALL PASS:

1. **census**: N = 2..60 ∪ {63, 64, 72, 81}（63 N 値）の完全センサス。THM-COUNT 整合（#full = (|Hol|/N)·Σ_O φ(N)/|im μ_O|・|O|·|im μ| = |Hol|/N・#full = |R|·φ(N)）。
2. **cor_pk**: COR-PK（p^k ∈ {9, 25, 27, 49, 81}）+ COR-PK2（2^k ∈ {4, ..., 64}）: #full・|R|・軌道数・サイズ・im μ（**集合として** 1 + p^j Z まで完全一致）・乗数位数タイプ。
3. **cor_crt**: 63 ケース全てで積予言一致（#full・軌道数・ratio）。
4. **orbit3**: N = 27（3 軌道 {1,2,6}・im μ 位数 {18,3,9}・ratio 9）・N = 81（4 軌道 {1,2,6,18}・ratio 27）・センサス内 #orbits >= 3 は {16: 3, 27: 3, 32: 4, 48: 3, 54: 3, 64: 5, 72: 4, 81: 4}。
5. **k3260_regression**: Hol(C_5) 4/1/1・Hol(C_7) 6/1/1・Hol(C_8) 8/2/2/2（サイズ [1,1]・im μ 両方 U(8)）・Hol(C_9) 18/3/2/3・im μ 第 2 軌道 = {1,4,7}（K3259/K3260 出版値と完全一致）。

決定性: 別 cwd での再実行で log は byte-identical、JSON は meta.elapsed_sec 以外 byte-identical。

## エピステミック状態

- COR-PK / COR-PK2 / COR-CRT は**全称証明**（紙・初等）。Hol(C_N) 族の軌道構造は全 N で閉形式として決定された。
- センサスは N <= 81 の**有限完全計算**（computed）。一般推移群 G での軌道数の組合せ論（K3260 open #3 の一般部）は open のまま。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費。
