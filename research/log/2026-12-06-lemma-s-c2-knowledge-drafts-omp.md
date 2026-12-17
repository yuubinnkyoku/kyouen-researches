# W61: W57/W58 の知識化ドラフト(補題S・τ_B・C1制限版・C2定義修正)

- 日付: 2026-12-06
- 作業場所: `~/workspace/kyouen-omp/full`
- 入力:
  - `research/log/2026-12-06-c1-c2-window-conjectures-omp.md` (W57。§6 限界、§7 結論)
  - `research/log/2026-12-06-x1-x2-lemmas-omp.md` (W58。§8 まとめ、§9 結論)
  - `research/log/2026-12-01-113-completion-knowledge-draft-omp.md` (W55。書式)
  - `research/log/2026-11-18-cross-prime-conjectures-omp.md` (W47。§8 予想 C1–C4)
  - `research/log/2026-11-18-k-window-mechanism-proof-omp.md` (W48。§7 欠補題 X1/X2)
- 位置づけ: **知識化のドラフト**。本稿は `research/knowledge/items/` を変更しない。
  統合時に再採番してから K 項目として配置する。
- 規律:
  - 数値はすべて W57/W58 の成果物からの**直接引用**。新しい計算はしない。
  - **証明済み** / **計算で検証** / **[推定]** を混ぜない。W58 の区分をそのまま保つ。
  - 既存記録の現行文は正確に引用し、要約で置き換えない。
  - 確定事実(反証・補題S)と未決事項(X1/X2、p0(k) の証明)を節を分けて扱う。

---

## 0. 要旨

1. **対象項目は存在しない。** W47 の予想 C1–C4 と W48 の k 窓機構は、
   `research/knowledge/items/` に知識項目として記録されていない。
   W47 §10(54 行目)が「知識項目・generated ファイルへの変更は無し(本 log のみ)。」
   と明記している。したがって C1/C2 の差分案は「既存項目の更新」ではなく
   **新規 K 項目の追加**として扱う(before = W47 log の現行文)。
2. **新規 K 項目ドラフト**: 補題S(証明済み)と τ_B(計算検証)を 1 項目にまとめる。
   evidence 内で両者を分離する。仮番号 K9001。
3. **C1**: 全称命題は反証(p=101/503/2003/2011 に SAT)。
   等号不達成が既知の 4 素数(2207/2531/2647/3251)の k=4..40 に制限した版は支持。
4. **C2**: `K1_max` 定義を `K1_contig`(k=4 から連続する窓の上端)に修正。
   6 素数で `K1_contig/√p = 0.842–0.855`。
5. **X1/X2 は未決**。補題S は十分方向のみ。τ_B は k=13..44 を被覆するが
   k=7..12 の 6 点を落とす。τ_B の必要性と p0(k) の不等式は未証明。

---

## 1. 対象項目の特定

### 1.1 W47 の予想 C1–C4

`research/knowledge/items/` と `../kb`, `../repo`, `../wt-origin` の
`research/knowledge/items/` を、`予想 C1`〜`予想 C4`、`K1(p)`、`K2(p)`、
`0.80√p`、`0.90√p`、`定数サイズの高速窓`、`上端窓`、`K1_contig` で検索した。
**C1–C4 を主張文として持つ K 項目は存在しない**(ヒットは他分野の「予想 C1」のみ)。

現行の唯一の記録は W47 log §8 である。W47 自身の留保は 54 行目:

> 知識項目・generated ファイルへの変更は無し(本 log のみ)。

したがって §3.1 の before は「W47 §8 の現行文」を指す。

### 1.2 W48 の k 窓機構項目

同様に `窓機構`、`k 窓`、`k-window`、`W48`、`τ_B`、`補題S` で検索した。
**機構そのものを主張する K 項目は存在しない**。W48 log も知識項目を追加していない
(`知識項目` のヒットなし)。

データ側の最近接項目は K0717:

> title: p=2647 サイズ1322 形状クラス (1,1,3) の 100k/d 全 d 掃引は 67 UNSAT・1,256 UNKNOWN・0 SAT で完走した
> kind: computation
> status: computed

K0717 は「100k 予算で決まる d の地図」であり、窓の機構については
限界節で「これは…クラス (1,1,3) の判定ではない」と限定している。
W58 の τ_B はこの K0717 の UNSAT 集合を被覆対象に取るので、
新規項目は K0717 に `depends_on` する。

### 1.3 関連する既存項目(変更対象ではない)

| id | title | 関係 |
|---|---|---|
| K0101 | 全奇素数で剰余放物線上界(p+3)/2を達成するという予想は反証された | A(p) の全称命題。C1 の「等号不達成」の前提側 |
| K0097 | 整数剰余放物線の安全最大は高々(p+3)/2、5..2203では等号 | 一般上界 |
| K0693 | p=2207では剰余放物線の等号…を達成できない(単一CNF独立監査済み) | C1 制限版の対象素数 |
| K0702 | p=2531でも…証人が存在しない(2例目・監査待ち) | 同上(監査待ち) |
| K0706 | p=2647では…達成できない(全d監査済み) | 同上 |
| K0708 | p=3251でも…達成できない(単一CNF独立schema・RUP/LRAT監査済み) | 同上 |
| K0974 | p=2207の全1,103 dのDRAT証明が…監査済み | 2207 の監査完了記録 |
| K0975 | p=3251の全量DRAT監査が完了 | 3251 の監査完了記録 |
| K0712 | 原点と一完全対を固定した安全集合は低側・高側・空対のSATへ厳密還元できる | 符号化の前提 |
| K0718 | 形状クラスCNFのモデル集合は完全対の仮定 B_d で互いに素に分割され… | candidate-B の前提 |
| K0722 | 候補B の易 UNSAT は学習節の履歴に依存せず… | 高速性の独立性 |
| K0724 | 候補B の assumption-UNSAT を単体の DRAT 証明へ落とす手続きは未取得である | candidate-B UNSAT の監査限界 |
| K0717 | (上記)100k/d 全 d 掃引 | τ_B の被覆対象データ |

C1/C2/τ_B の新規項目は、これらを**参照のみ**し、既存項目の本文を書き換えない。

---

## 2. 新規 K 項目ドラフト(補題S + τ_B)

仮番号 `K9001`。統合時に main 上の空き番号へ再採番する。

```markdown
---
id: K9001
title: 局所部分問題 LP の UNSAT は candidate-B の F_d の UNSAT を導き、局所 core 幅 τ_B は p=2647・k=13..44 を被覆する
kind: proposition
status: needs-review
topics: [geometry, maximum-safe, search-methods]
aliases: []
relations:
- type: depends_on
  target: K0717
  note: τ_B の被覆対象となる candidate-B(p=2647) の 100k/d 掃引
- type: depends_on
  target: K0712
  note: 固定原点・一完全対の reduced 符号化
- type: depends_on
  target: K0718
  note: B_d によるモデル集合の分割(補題S は F_d 単位で述べる)
artifacts:
- path: research/experiments/parabola-p2207-no-equality-witness-20261107/output/w7-assump-2647-1322-full100k.json
  role: data
  note: τ_B の真陽性・偽陰性判定に使う candidate-B 掃引 1,323 レコード
- path: research/experiments/cross-prime-k-window-20261118/checks/local_cnf.py
  role: solver
  note: 局所節集合の生成(edge_quadruples を V に制限して呼ぶ)
- path: research/experiments/cross-prime-k-window-20261118/output/wstar_law.json
  role: data
  note: equality core 幅 W_E(k)(§5.3 の空対説反証に使用)
- path: research/log/2026-12-06-x1-x2-lemmas-omp.md
  role: log
  note: 補題S の証明と τ_B の実測・比較表(§3.1, §5.2, §8)
scope: 補題S は candidate-B 符号化の F_d 一般(証明)。τ_B は p=2207/2647/3251、W≤20、k≤51 の有限全探索(計算)。candidate-B の実測 UNSAT は p=2647・size=1322・(1,1,3)・100k/d 予算の掃引に限る。
evidence: 補題S は W58 §3.1 の証明(証明済み)。τ_B の表と被覆は W58 §5.2 の全探索(計算検証、外部 verifier 未使用)。candidate-B の UNSAT/UNKNOWN は K0717 の掃引記録で、単体の DRAT ではない(K0724)。
---

## 命題

### 補題S(証明済み)

V を対の集合で d∈V とする。LP(V,d) を次で定める:

- B_d は真。
- 各 v∈V\{d} は L/H/N のいずれか 1 つ。
- V 内の N は高々 3 個。
- kept 辺 Q であって、0 と d/p−d を除いた残りの点がすべて ±V に入るものに対し、
  節「残りの点のうち少なくとも 1 つは選択されない」を課す。

**主張**: LP(V,d) が UNSAT なら F_d も UNSAT。

**証明**(W58 §3.1): F_d のモデル M を仮定する。M は各対に exactly-one を満たすので
V の各対は B/N/L/H のいずれか 1 つ。大域で B はちょうど 1 個、B_d が真なので
V\{d} に B はない。大域で N はちょうど 3 個なので V 内の N は高々 3 個。
LP の各節は F_d の該当節から 0 と d の項を除いたもので、M はその節を満たすから、
M の V への制限は LP(V,d) のモデル。矛盾。∎

**系**: C(d) :=「ある W≤20 で LP([h−W,h], d) が UNSAT」は F_d の UNSAT を導く。
solver 非依存の組合せ条件である。

**方向の限定**: 十分方向のみ。必要性(短い反証 ⇒ 局所 core)は一般に偽で、
大域基数制約や窓外の辺を使えるため局所 core を要求できない。

### τ_B(計算検証)

τ_B(k) = min{ W : LP_W(d) が UNSAT }(W≤20、なければ ∞)。

| p | τ_B 有限な k | 上端 |
|---|---|---|
| 2207 | 13..40 | 40 |
| 2647 | 13..44 | 44 |
| 3251 | 13..48 | 48 |

- 幅の値は 3 素数で k≤40 まで完全一致(11,11,11,12,11,12,...)。τ_B は p 非依存。
- 上端は first_all_wrap−1 と一致(41−1, 45−1, 49−1)。
- candidate-B(p=2647)の実測 UNSAT は k=7..44。比較:
  - 真陽性 32 点(k=13..44)。
  - 偽陽性 0(評価した k≤51 で、τ_B 有限の k はすべて実測 UNSAT)。
  - 偽陰性 6 点(k=7..12。実測 UNSAT、τ_B=∞)。
  - k=0..6 と k=45..51 は実測 UNKNOWN、τ_B=∞(矛盾しない)。
- 窓 38 点に対する被覆は 32/38。
- k≥52 の τ_B は未計算(W≤20 の走査は k≤51 まで)。散発 29 点(k≥472)は
  τ_B **未評価**であり「C が偽だから説明しない」とは言えない。

## 限界

- 補題S は UNSAT の含意のみ。LP の UNSAT を F_d の短い DRAT に持ち上げる長さ評価は
  W58 で `[INFERENCE]` と明記され、DRAT は生成・検証していない。
- τ_B の UNSAT は有限 CSP の全探索であり DRAT ではない。外部 verifier は通していない。
  このため status は proved ではなく needs-review とする。
- 偽陰性 6 点(k=7..12)の存在により、τ_B は X1 の C(d) の**十分条件の具体化**に留まる。
  必要性(下界)は未証明(X1 未決)。
```

---

## 3. 既存項目の更新差分案

### 3.1 C1(新規追加。update 対象は W47 log のみ)

**before**(W47 §8 の現行文。正確な引用):

> ### 予想 C1（定数サイズの高速窓）
>
> (a) 主張: 任意の奇素数 p（少なくとも p≡3 mod 4）と任意の整数 k∈[4,40] に対し、
> d=h−k の equality CNF F(p,d) は 100 行以下の DRAT 証明を持つ。
> より強く、F(p,d) は p と k に依存しない絶対定数 C 個以下の clause からなる
> UNSAT 部分集合を持つ。

W47 §2 の要約文(44 行目)も同旨:

> C1 定数サイズ窓（k=4..40 は任意の素数で ≤100 行の証明を持つ）、

**after**(新規 K 項目ドラフト。仮番号 K9002):

```markdown
---
id: K9002
title: k=4..40 の定数サイズ短反証という予想は、等号を達成する小素数で反証され、等号不達成が既知の4素数に制限すると支持される
kind: proposition
status: refuted
topics: [geometry, maximum-safe, search-methods]
aliases: []
relations:
- type: depends_on
  target: K0097
  note: 一般上界(p+3)/2
- type: depends_on
  target: K0101
  note: 全奇素数での等号達成予想の反証と、等号不達成素数の限定
- type: depends_on
  target: K0693
  note: p=2207 の等号不達成(単一CNF独立監査)
- type: depends_on
  target: K0702
  note: p=2531 の等号不達成(監査待ち)
- type: depends_on
  target: K0706
  note: p=2647 の全 d 監査
- type: depends_on
  target: K0708
  note: p=3251 の等号不達成(独立schema監査)
artifacts:
- path: research/experiments/w57-c1-c2-attack-omp-20261206/output/full_scan.json
  role: data
  note: 2207/2531/2647/3251 の k=4..40 をフル CNF・100k conflicts で解いた結果
- path: research/experiments/w57-c1-c2-attack-omp-20261206/output/full_small.json
  role: data
  note: p=101/503 等の小さな素数の k=4..40 スキャン(SAT と証人復元を含む)
- path: research/experiments/w57-c1-c2-attack-omp-20261206/output/full_2003_2011.json
  role: data
  note: p=2003/2011 の k=4..40 スキャン(k=39 に SAT)
- path: research/experiments/w57-c1-c2-attack-omp-20261206/output/template_proof_audit.json
  role: certificate
  note: F(k,m*(k)) の CaDiCaL DRAT を drat_check_minimal.exe で検証した 37 件(全 VERIFIED)
- path: research/experiments/w57-c1-c2-attack-omp-20261206/output/template_check.json
  role: data
  note: 実 CNF 上端窓と F(k,m*(k)) の集合一致チェック
- path: research/experiments/w57-c1-c2-attack-omp-20261206/lib.py
  role: solver
  note: window_model(F(k,W)) と m*(k) の実装
scope: equality CNF F(p,h-k)、k=4..40。反証は p=101/503/2003/2011 の有限計算(等号証人付き)。制限版の支持は p=2207/2531/2647/3251 の 37 点/素数(テンプレート一致+DRAT 検証)。
evidence: 全称命題は p=101(k=4)/503(k=19)/2003(k=39)/2011 の SAT で反証(等号証人を独立復元・検証、witness_ok=True)。制限版は 4 素数 148 点すべて UNSAT、テンプレート F(k,m*(k)) との集合一致 37/37・37/37・37/37・36/36(3251 の k=24 は監査 CNF 欠損、辺から再構成)、DRAT 37/37 VERIFIED(≤45 行、≤544 節、≤15 変数)。
---

## 命題

W47 §8 C1 の文字通りの全称命題「任意の奇素数 p(少なくとも p≡3 mod 4)・任意の
k∈[4,40] で F(p,h−k) は 100 行以下の DRAT 証明を持つ」は偽である。

反例: p=101(k=4)、503(k=19)、2003(k=39)、2011 に SAT 割当があり、
その k に反証証明は存在しない。SAT 割当から復元した等号証人は
禁止辺を含まないことを確認した(witness_ok=True)。p=503 は 503≡3 mod 4、
p=2003 も 3 mod 4 なので、p≡3 mod 4 への限定では救えない。

## 制限版

「等号不達成が既知の 4 素数 2207/2531/2647/3251 の k=4..40」に制限すると支持される。

- 4 素数 × 37 点で UNSAT 148/148、UNKNOWN 0。
- 実 CNF の上端窓が p 非依存テンプレート `F(k,m*(k))` と集合として一致
  (2207 37/37、2531 37/37、2647 37/37、3251 36/36。3251 の k=24 は監査 CNF 欠損、
  辺ファイルから再構成)。
- `F(k,m*(k))` は DRAT 検証済みで ≤45 行(≤544 節、≤15 変数)UNSAT。

## 限界

- 制限版は 4 素数の有限計算。p≥2207 の全素数で k=4..40 が UNSAT とは証明していない。
- 「≤100 行」はテンプレートコアで ≤45 行だが、実 CNF のソルバ証明は 57 行(3251)まで。
  「実 CNF の証明」と「コアの証明」を混同しない。
- 2531/2647 の edge ファイルは全数再生成していない(17/43/101/503/2003 でのみ
  生成器とのバイト一致を確認)。2531/2647 は W47 の個数と既存ファイルに依拠。
- 反証は p≤2011 の有限計算による。p≥2207 の全素数への一般化はしない。
- p の閾値(p≤2011 で SAT、p≥2207 で UNSAT)はテスト範囲の観察であり、定理ではない。
```

**C1 の注記**: K0101/K0097 は A(p) の全称命題を扱う別命題であり、この差分で書き換えない。
K9002 は「(p,d) の CNF に対する短反証予想」を扱う別項目とする。

### 3.2 C2(新規追加。update 対象は W47 log のみ)

**before**(W47 §8 C2(a) の現行文。正確な引用):

> (a) 主張: K1(p) := max{k : F(p,h-k) が 10 conflicts 以下で解ける(2647 は
> conflicts が無いため proof_lines≤100 で代用)} は
> 0.80√p ≤ K1(p) ≤ 0.90√p を満たす(p≥2000)。実測は K1=40,45,48 で
> K1/√p = 0.851, 0.875, 0.842。幅 w=K1-3 は 0.75√p ≤ w ≤ 0.85√p。
> K1(p) は p とともに増えるが、d や d/h では一定にならない。

**after**(新規 K 項目ドラフト。仮番号 K9003):

```markdown
---
id: K9003
title: 上端窓の上端は「k=4 から連続する窓の上端」として定義する必要があり、その K1_contig/√p は p≥2000 の6素数で 0.842–0.855 である
kind: proposition
status: computed
topics: [geometry, maximum-safe, search-methods]
aliases: []
relations:
- type: depends_on
  target: K0717
  note: p=2647 の 100k/d 掃引(窓の実測)
- type: supports
  target: K9002
  note: 同一テンプレート F(k,m*(k)) の一致による窓の上端測定
artifacts:
- path: research/experiments/w57-c1-c2-attack-omp-20261206/output/k1_scan.json
  role: data
  note: p=2207,2531,2647,3251,2003,2011 の k=0..120 スキャン
- path: research/experiments/w57-c1-c2-attack-omp-20261206/output/k1_scan_extra.json
  role: data
  note: p=503,787,1019,1283,1511 のスキャン(k=103 の孤立点を含む)
- path: research/experiments/w57-c1-c2-attack-omp-20261206/output/k1_scan_extra.log
  role: log
  note: 追加スキャンの実行ログ
- path: research/experiments/w57-c1-c2-attack-omp-20261206/output/divergence_scan.log
  role: log
  note: 上端窓とテンプレートの不一致位置の走査ログ
scope: equality CNF F(p,h-k) の k=0..120 スキャン、p=503..3251 の 9 素数。K1_contig は k=4 から連続して UNSAT(10-conflict 予算)である最後の k。p≥2000 に限れば 6 素数での有限計算。
evidence: K1_max(W47 の文字通り定義)は p=1019 で k=103 の孤立点を拾い 3.227 になる。K1_contig では p=1019 は 0.877。p≥2000 の 6 素数(2003,2011,2207,2531,2647,3251)で K1_contig/√p = 0.842–0.855。
---

## 命題

W47 C2 の `K1(p) = max{k : F(p,h−k) が 10 conflicts 以下}` という定義は、
窓の連続性を要求しないため窓外の孤立点を拾う。上端窓の上端を測る定義としては
不適切で、次の区別が必要である。

- `K1_max`: W47 の文字通りの max(10-conflict 予算。予算超過は実測 conflicts を記す)。
- `K1_contig`: k=4 から連続して UNSAT である最後の k(最初の SAT の直前)。
- `K1_templ`: 実 CNF の上端窓が `F(k,m*(k))` と一致する最後の k。

実例: p=1019 では k=4..28 が連続 UNSAT、k=29 以降 SAT だが、k=103 に孤立した
4-conflict UNSAT がある。`K1_max` は 103、`K1_max/√p`=3.227 で、C2 の [0.80,0.90] の
外に出る。`K1_contig` は 28(0.877)。

`K1_templ = K1_contig` はテストした 4 素数で一致し、最初のテンプレート不一致は
`K1+1`(3251 は 49、2207 は 41、2531 は 44、2647 は 45)。

## 実測(p≥2000)

| p | √p | K1_contig | K1_contig/√p | 最初のテンプレート不一致 | 備考 |
|---|---|---|---|---|---|
| 2003 | 44.75 | 38 | 0.849 | 39 | k=40 は conf=11 |
| 2011 | 44.84 | 38 | 0.847 | 39 | |
| 2207 | 46.98 | 40 | 0.851 | 41 | k=41 は conf=67 |
| 2531 | 50.31 | 43 | 0.855 | 44 | k=43 は conf=5、k=44 は予算超過 |
| 2647 | 51.46 | 44 | 0.855 | 45 | k=45 は conf=12 |
| 3251 | 57.01 | 48 | 0.842 | 49 | k=49 は conf>10 |

したがって C2 の [0.80√p, 0.90√p] は、K1 を `K1_contig` と解釈し、
p≥2000 の 6 素数に限れば支持される。p<2000 では 503 が 0.803、787 が 0.891、
1283 が 0.865、1511 が 0.849 で同じ帯に入る。

## 限界

- **定義の修正が必要**。W47 の文字通りの `K1_max` は p=1019 で 3.23 になり、
  定義のままでは C2 は成立しない(p=1019<2000 なので p≥2000 の主張自体は未反証)。
- テストした p≥2000 は 6 素数。C2 の反証手順が挙げる p=2371, 3001, 4001 は
  edge ファイルが無く未テスト。
- 機構(`p0≈1.37k²`、`k*≈0.85√p`)は隣接 2-3 点からの線形外挿による **`[INFERENCE]`** で、
  証明ではない。p0(k) の不等式は未証明。
- K1_contig/√p のばらつきの一部は整数丸め(`K1_contig = k*−1`)による。
  漸近比 0.85-0.86 は推定。
- τ_B による機構説明は K9001 を参照するが、τ_B は k=7..12 を説明しない(未決)。
```

### 3.3 X1/X2 が未決である旨の注記(新規項目の本文に必ず入れる)

W58 §9 の結論をそのまま使う:

> - **X1: 未決**。根拠: 十分方向(補題 S)のみ証明。字面の <=> は実測 S に対して
> 29 点で反例。最良の C=τ_B は 6 点(7..12)を落とし、必要性の下界がない。
> - **X2: 未決**。根拠: τ_B が 13..44 と上端を p 非依存に説明するが、
> k=7..12 と k=0..6 の障害を説明しない。次数説と空対-core 説は反証。

補足すべき点(混同防止):

1. X1 の字面の反例 29 点は「短い」を実測 S(≤100k conflicts)で代用した場合の話。
   T(多項式長/定数長 DRAT)に対する反例かは不明(29 点の DRAT 長を測っていない)。
2. れ W48 X1 の主張形は「C(d) が存在して p=2647 で C(d) ⇔ 7 ≤ h−d ≤ 44」。
   C のクラスを指定しない限り検証不能(有限真理値表を埋め込む C が存在し得る)。
3. X2 の「空対が core を殺す」説は N_req=1(k=4..20 の全 17 点)で反証。
   次数説は k=7..12 の pd 平均 2066.3 > k=0..6 の 1858.4 なのに高速である点で反証。
4. τ_B は X2 の正の構造だが、k=7..12 の 6 点は局所 core を持たず非局所な反証を使う。
   したがって「k≤6 に局所 core がない」ことは言えても、100k を超えることの証明ではない。

---

## 4. 数値の出所(すべて W57/W58 からの引用)

| 数値 | 値 | 出所 |
|---|---|---|
| SAT 数(k=4..40) | 101:35, 503:22, 787:15, 1019:12, 1103:12, 1283:9, 1511:7, 2003:1, 2011:2 | W57 §3.2 |
| 最初の SAT k | 101:4, 503:19, 2003:39, 2011:39 | W57 §3.2 |
| 証人検算 | 101(k=4)/503(k=19)/2003(k=39) witness_ok=True | W57 §3.2 |
| 制限版 4 素数 | 148/148 UNSAT、UNKNOWN 0 | W57 §3.1 |
| テンプレート一致 | 2207 37/37、2531 37/37、2647 37/37、3251 36/36 | W57 §2 |
| テンプレート DRAT | 37/37 VERIFIED、≤45 行、≤544 節、≤15 変数 | W57 §1.1 |
| 実 CNF 証明最大 | 57 行(3251) | W57 §7-5 |
| K1_contig p≥2000 | 38,38,40,43,44,48 | W57 §4.2 |
| K1_contig/√p p≥2000 | 0.849,0.847,0.851,0.855,0.855,0.842 | W57 §4.2 |
| K1_max(p=1019) | 103(3.227)、孤立点 conf=4 | W57 §4.1 |
| K1_templ=K1_contig | 最初の不一致は 41/44/45/49 | W57 §4.2 |
| 補題S | 証明済み(十分方向のみ) | W58 §3.1 |
| τ_B | 2207:13..40、2647:13..44、3251:13..48 | W58 §5.2 |
| τ_B 被覆 | 真陽性 32/38、偽陽性 0、偽陰性 6(7..12) | W58 §5.2 |
| 窓外反例 | 29 点(k=472..1322) | W58 §3.3 |
| pd 帯平均 | 1858.4 / 1699.9 / 206.4(k0–6/k7–44/k45–199) | W58 §4.3 |
| pd(k=7..12) 平均 | 2066.3 | W58 §4.4 |
| N_req | k=4..20 すべて 1 | W58 §5.3 |
| W_E(k) | 5,6,5,5,5,6,6,6,6,6,6,7,6,7,7,7,7,8 | W58 §5.3 |
| 機構 | p0≈1.37k²、k*≈0.85√p(`[INFERENCE]`) | W57 §5 |

新しい計算・再実行はしていない。

---

## 5. 統合時に必要な作業

1. **再採番**: K9001(補題S+τ_B)、K9002(C1)、K9003(C2)を main の空き番号へ。
   `items/` 内の id 衝突を確認し、本文中の `Kn` 参照も同時に更新する。
   なお本 clone では K0717 と K0768 の本文がほぼ同一の項目として併存している。
   新規項目からは K0717 のみを参照し、再採番時にこの重複の扱いを決める。
2. **C1/C2 の扱い**: `items/` に対象項目が存在しないため「更新」ではなく
   §3.1/§3.2 の新規項目を追加する。K0101/K0097 は変更しない。
3. **X1/X2 の未決注記**: K9001 と K9003 の限界節に §3.3 の 4 点を反映する。
   「未決」を確定事実と混ぜない。
4. **artifact パスの確認**: W57/W58 の実験ディレクトリは現在 untracked
   (`research/experiments/w57-c1-c2-attack-omp-20261206/`、
   `research/experiments/cross-prime-k-window-20261118/`)。
   統合前に git 管理下へ入れるか、artifact を追跡済みの正本に差し替える。
   `research/log/2026-12-06-x1-x2-lemmas-omp.md` も同様。
5. **検証**:
   ```sh
   uv sync --locked
   uv run --locked python tools/knowledge/check.py
   uv run --locked python -m unittest discover -s tools/knowledge/tests
   uv run --locked python tools/knowledge/build.py
   git diff --exit-code -- README.md research/knowledge/generated
   ```
   注: 本作業時点の `check.py` は 711 items・2389 errors(既存の broken link 等)で
   失敗している。今回追加するドラフト由来の error と既存 error を切り分ける。
6. **本 log の位置づけ**: ドラフトのまま残す。統合後も当時の一次資料として
   書き換えない(AGENTS.md の log 規約)。

(完)
