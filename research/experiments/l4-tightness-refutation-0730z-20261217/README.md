# L4 tightness and class-level refutations — 0730z 2026-12-17（高速レーン s11）

## 目的

K2563 次課題2「ndiagMin ≤ 2n−8 の全称証明」（成立すれば全奇数 q0 ≥ 3 で
first(2q0) ≤ first(q0)−3）を検証した結果、**類レベルの強化はすべて反例で
偽**であり、L4（ndiagMin ≤ 2ncut5−4・奇数 M）はタイトであることを確定した。
あわせて倍化スラック恒等式の全クラス検証と鏡映対称性センサスを行った。

記法: n = ncut5(C)、d = ndiagMin(C)、slack = 2n−4−d、dgap = d−n。
類 = M の表現の q0-剰余類（点集合 (z+w0)/q0、gcd(w0x,w0y,q0)=1）。
slack は常に偶数（奇数 M では L1 から u=v=偶数、偶数 M でも類内で
u 値の偶奇が一様なため range は偶数）。

## 結果

### R1. 類レベル −8 補題は偽（反例・2実装検証済み）

- **M=576665 = 5·17·37·281, q0=3**: 4 クラス（各 16 点）、
  n=153, d=300 = 2n−6、**slack 2**。ndiagMin ≤ 2n−8 の反例。
- **M=883745 = 5·29·41·97, q0=3**: 4 クラス（各 16 点）、
  n=230, d=456 = 2n−4、**slack 0**。L4 が等号で達成される。
  config A（H = n−3・v-range 飽和＝対角コーナー対）の実現例。
- Node（verify_doubling.js）と独立 Python（verify_extremal.py・
  combinations 全列挙）で数値完全一致。

### R2. 類レベル −6 補題も偽（L4 はタイト）

M=883745 の slack 0 は ndiagMin = 2n−4 そのもので、−6 にも −8 にも
反例。L4 の定数 4 は改善不能。

### R3. 類レベル diag-gap も偽

**M=42025 = 205², q0=3**: 4 クラス（各 9 点）、n=105, d=104、
**dgap = −1**（d < n）。水平コード構造（中心が x = 0 上・type c 対称）。
偶数側では **M=84050 = 2·205²** の 4 クラスが n=105, d=208 = 2n−2、
**slack −2**（L4 自体の偶数 M 違反）。M=336200 = 4·5²·41²・
M=638450 = 2·5²·13·983 も同型（slack −2）。
slack は常に偶数なので −2 は可能な最小の負値。

### R4. L4 の偶数 M 拡張は偽（K2563 の M 奇数仮定は本質的）

R3 の M=84050・336200・638450（いずれも偶数 M・q0=3）が
ndiagMin = 2n−2 > 2n−4 を達成。広域偶数走査（99,136 クラス）で
slack −2 は 12 クラス（3 円 × 4 クラス）、slack 0/2 は偶数 M に存在しない。

### R5. K2563 実験記述の corpus 取り違え erratum

K2563 本文・frontmatter の「125,888 広域走査で最小 slack 4
（ndiagMin ≤ 2n−8 on all data）」は誤り。出版 0530z の probe_l4.js が
slack を計算したのは (a) witness 類 444 個と (b) 小走査
（奇数 q0=3..25・奇数 M ≤ 20000・1,124 類）のみで、広域走査
（probe_hardcase.js・125,888 類）は L4 違反の有無のみを検査し
slack 最小値は計算していなかった。小走査の最小 slack は実際に 4
（q0=3・M=325・outputs/smallscan.json で再現）だが、広域走査の
最小 slack は **0**（M=883745）。0530z 続報の「slack<4 は奇数 q0≥3
では 0 件」「slack=4 の実現は走査全域で M=325 のみ」も、それぞれ
1,916 円コーパス・小走査には成り立つが広域走査には成り立たない
（slack<4 は 8 類、slack=4 は 68 類）。**K2563 の主定理
（first(2q0) ≤ first(q0)−1）と L4（奇数 M）には影響しない。**

### R6. 倍化スラック恒等式（全称・初等証明・225,024 類で機械検証）

> **slack(C) = 2·(ncut5(C) − ncut5(S(C)) − 1)**

L3（ncut5(S(C)) = ndiagMin(C)/2+1）と定義の代入のみで出る。
新規性は (a) slack を「倍化での ncut5 の低下量 − 1 の 2 倍」と読み替えた
こと、(b) 偶数 M への拡張: 類は一様に E（w0x ≡ w0y mod 2）または
O（w0x ≢ w0y）で、E なら D = S(C)、O なら D = S(C)−(1/2,1/2) が
2M mod 2q0 の類（偶数 M では M/2 mod q0 の類に一致する非原始像）に
落ちる。k ≡ k′ (mod 2) 論法は M の偶奇に依存しない。
検証: probe_symtab2.js が 125,888 奇数 + 99,136 偶数 = 225,024 類で
恒等式と偶数パリティ規則を全点検査（違反 0）。
系: slack 0 ⟺ ncut5(S(C)) = ncut5(C)−1（倍化でちょうど 1 落ちる）。
first(2q0) ≤ first(q0)−1 は「倍化で必ず 1 以上落ちる」、−3 改良は
「最適類では 3 以上落ちる」と読める。

### R7. 鏡映対称性センサス（構造発見・0 反例）

類 C（中心 w0/q0）が格子を保つ鏡映対称をもつのは
中心が 4 本の格子線のいずれかにあるとき:
- **type a**: w0x+w0y = q0（中心は x+y = 1 上）— ρ(x,y) = (1−y, 1−x)... 
  一般には c = (w0x+w0y)/q0 ∈ Z、ρ(x,y) = (c−y, c−x)
- **type b**: w0x = w0y（中心は x = y 上）— ρ(x,y) = (y+c, x−c)
- **type c**: w0x = 0（中心は x = 0 上）— ρ(x,y) = (−x, y)
- **type d**: w0y = 0（中心は y = 0 上）— ρ(x,y) = (x, −y)

**センサス結果（probe_symtab2.json）**:
- 奇数 125,888 類のうち対称 93,400（74%）・非対称 32,488。
- **slack ≤ 4 ⟹ 対称（76 類すべて、非対称 0 類）**。
  type a/b は slack 0/2 に到達し、type c/d は slack 4 どまり。
- **非対称類の最小 slack は 6**（M=40885・q0=9・w0=(5,6)・5 点・
  n=36, d=62）。非対称 ⟹ slack ≥ 6 ⟺ ndiagMin ≤ 2n−10。
- 偶数 99,136 類でも slack ≤ 4 の全 24 類（slack −2 の 12 類を含む）が
  すべて対称（type a/b）。L4 偶数違反も対称類でしか起きない。
- 対称性は実際の点集合写像で独立検証（verify_extremal.py の
  symVerified、全 true）。

**予想（対称性強制）**: slack ≤ 4（奇数）/ slack ≤ 4（偶数含む）ならば
類は格子鏡映対称。言い換え: 非対称類は ndiagMin ≤ 2n−10。
コーパス全域で反例 0。L4 証明の鏡映構成（タイトケースから鏡映を
強制する）の自然な延長で、ニアタイト構成が中心を格子線上に
強制する機構が予想される。

### R8. 最適類では −8 が成立（有限・392/392）

49 witness（奇数 q0=3..99）の最終 witnessM の全類 392 個の
最小 slack は **4**（q0=3・M=325 の 4 類のみ。他は ≥ 10）。
類レベル −8 は偽だが **ncut5 最適類に限れば全データで成立**。
first(2q0) ≤ first(q0)−3 への残された経路:
「最適類 ⟹ slack ≥ 4」の全称証明（対称性予想と組み合わせると
非対称最適類は slack ≥ 6、対称最適類の slack ≥ 4 を別途示せばよい）。
first レベルの有限裏付けは 24/24（奇数 q0=3..49 で
first(q0)−first(2q0) ≥ 3、等号は q0=3 のみ）。

### R9. 最適類の対称性クロス集計（batch 2・probe_opt_sym.js）

392 witness 類の内訳: **非対称 264 類（67%）・最小 slack 14**
（最小例は q0=11・M=27625・w0=(6,1)・n=30・d=42）、
対称 128 類（c: 54・d: 54・a: 10・b: 10）・最小 slack 4（M=325）。
「最適類 ⟹ slack ≥ 4」の両分岐（非対称 ⟹ ≥ 6〔予想〕・
対称 ⟹ ≥ 4）が witness 全データで余裕をもって成立。
非対称最適類の実測最小 14 は予想の 6 よりさらに強い。

### R10. dgap ≤ 0 の完全分類（batch 2・probe_dgap0.js）

広域コーパス（奇数+偶数・225,024 類）で dgap = ndiagMin−ncut5 ≤ 0
の類は**ちょうど 28 類・7つの M 値**で、**すべて type c または d**
（軸平行対称・中心が x=0 または y=0 上）:
42025 = 205²・168100 = 4·205²・319225 = 565²・672400 = 16·205²・
900601 = 949²・574925 = 5²·13·29·61・908905 = 5·17³·37。
うち 5 つは平方数または 4×平方数（軸上の点 (m,0),(0,m) を含む
水平コード構造）。

**機構（代数・verify_extremal.py の sym 検証と /tmp mech 検証で確認）**:
鏡映の (u,v) = (x−y, x+y) 座標への作用は
- type a: ペアは u を共有（u 保存・v ↦ 2−v）
- type b: ペアは v を共有（v 保存・u ↦ −u）
- type c: (u,v) ↦ (−v,−u)（交換）
- type d: (u,v) ↦ (v,u)（交換）

a/b は対角座標を 1 つ保存するため対角スプレッドが**強制的に上がる**
（slack 0/2・偶数 −2 は a/b のみ）。c/d は u と v を交換するため
ペアごとの符号選択が符号圧縮として働き、**両レンジを圧縮できる**
（dgap < 0 が実現）が slack < 4 には届かない。
この非対称性が K2569 センサスの type 分離
（a/b が slack 0/−2・c/d が 4 どまり）を説明する。

## エピステミック状態

- R1〜R4 は反例による反証（有限・2 実装で数値一致・決定性確認済み）。
- R6 は全称・初等証明（L3 からの代入）+ 225,024 類の機械検証。
- R7 の「slack ≤ 4 ⟹ 対称」は**予想**（有限センサス・反例 0・未証明）。
- R8 は有限計算（392 類）。全称主張ではない。
- K2563 主定理・L4（奇数 M）は影響なし。R5 は実験記述の erratum。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。

## ファイル

| ファイル | 役割 |
|---|---|
| `scripts/verify_doubling.js` | 0530z 出版検証器（無変更コピー・classesOf/ncut5/ndiagMin/doubledClassDirect） |
| `scripts/probe_diaggap.js` | 広域センサス v2（slack/diag ヒストグラム・slack≤4 詳細・偶数違反） |
| `scripts/probe_symtab2.js` | 最終センサス（恒等式全類検証・対称性クロス集計・偶数低slack） |
| `scripts/probe_smallscan.js` | 小走査（M ≤ 20000・1,124 類）の最小 slack 4 再現（R5） |
| `scripts/probe_witness_slack.js` | 49 witness 全 392 類の slack（R8） |
| `scripts/probe_opt_sym.js` | 最適類の対称性クロス集計（R9） |
| `scripts/probe_dgap0.js` | dgap ≤ 0 の完全分類（R10） |
| `scripts/verify_extremal.py` | 独立 Python 検証（反例 6 円 + M=40885 + M=325・対称写像検証つき） |
| `data/witness-table.json` | witness 表（0530z 出版 outputs-verify.json から抜粋・q0=3..99 奇数 49 本） |
| `outputs/probe-diaggap.json` | センサス v2 出力 |
| `outputs/probe-symtab2.json` | 最終センサス出力 |
| `outputs/smallscan.json` | 小走査出力 |
| `outputs/witness-slack.json` | witness slack 出力 |
| `outputs/opt-sym.json` | 最適類対称性クロス集計出力 |
| `outputs/dgap0.json` | dgap ≤ 0 分類出力（28 類・素因数分解つき） |
| `outputs/extremal-python.json` | 独立 Python 検証出力 |
| `MANIFEST-sha256` | 全ファイル SHA-256 |

## 再現

```sh
node scripts/probe_diaggap.js      # ~40s: センサス
node scripts/probe_symtab2.js      # ~90s: 恒等式+対称性
node scripts/probe_smallscan.js    # ~2s
node scripts/probe_witness_slack.js # ~10s
node scripts/probe_opt_sym.js      # ~10s
node scripts/probe_dgap0.js        # ~90s
python3 scripts/verify_extremal.py # ~20s
```

すべて決定性確認済み（3 回実行で byte-identical・MANIFEST 参照）。
Node v22・Python 3（標準ライブラリのみ）。
