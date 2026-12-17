# W64: C4(窓コアの符号化非依存性)の反証テスト — p=2207 candidate-B

- 日付: 2026-12-13(主掃引)/ 2026-12-14(検証・追試)
- 作業場所: full clone
- 入力:
  - W47 `research/log/2026-11-18-cross-prime-conjectures-omp.md` §8 予想 C4
  - W59 `research/log/2026-12-06-c1-template-determinant-omp.md` テンプレート境界 `(2k+1)²<3p`
  - W21b `research/log/2026-11-10-a2647-113-candidate-b-proof-omp.md`(candidate-B の定義)
  - 正本エンコーダ `research/experiments/parabola-p2207-no-equality-witness-20261107/search_shape_class.py`
- 本作業の実験ディレクトリ:
  - `research/experiments/w64-c4-encoding-independence-omp-20261213/`
    (主掃引、drat-trim による証明検証、1M 予算の追試)
  - `research/experiments/w64-c4-encoding-independence-omp-20261214/`
    (edges の独立再生成、assumption/unit の 2 プロトコル、別チェッカによる交差確認)

## 0. 要旨(結論を先に)

1. **C4 の運用上の主張は p=2207 で反証された。** candidate-B 相当の
   (1,1,3) サイズ 1102 クラスを p=2207 で作り、k=7..44 を 100k conflict 予算で
   解くと、`k=7..12` と `k=41..44` の 10/38 が UNKNOWN だった。
   残り 28/38 は SOLVER_UNSAT で、保存した DRAT 証明はすべて drat-trim で
   VERIFIED。SAT は 0 件。
2. **ただし C4(a) の文字通りの「多項式サイズの DRAT 証明を持つ」は反証されていない。**
   UNKNOWN は「短い証明が存在しない」ことの証拠ではない。実際 k=10 は
   1M 予算で 578,163 conflicts / 1,204,256 proof lines / 201,579,454 bytes の
   DRAT を出し、VERIFIED になった。これは入力 62,713 節に対して多項式サイズの
   範囲であり、C4(a) の反例ではない。
3. **W59 の境界 `(2k+1)²<3p` は上端だけを説明する。** p=2207 では
   `3p=6621`、`81²=6561<6621`、`83²=6889>6621` なので境界は k\*=41、
   内側は k≤40。candidate-B の高速域は 13..40 で、上端は k\*−1 に一致した。
   p=2647(candidate-B の W21b データ)でも高速域 7..44 の上端は
   k\*−1=44 に一致する。一方、下端は境界では説明できない:
   p=2207 の下端は 13 で、境界内の k=7..12 が UNKNOWN。
4. **「境界の内側では符号化非依存」という制限版も、100k 予算の意味では成り立たない。**
   同じ p=2207 で equality CNF は k=4..40 が高速(W47)だが、candidate-B は
   13..40 しか高速でない。境界内 k=7..12 で両符号化の挙動が異なる。
5. **窓コア [7,44] の p 非依存性は支持されない。** p=2207 の 2 符号化の
   共通高速域は [13,40] に縮む。上端 40 は両符号化で揃うが、下端は揃わない。

## 1. C4 と判定基準

W47 §8 C4 の原文(要約):

- (a) 主張: `d=h−k`、`k∈[7,44]` を強制ペアとして持つ任意の CNF 符号化は、
  多項式サイズの DRAT 証明を持つ。特に equality CNF と candidate-B の両方で高速。
- (b) 根拠: p=2647 の 2 符号化がともに k=7..44 で高速。
- (c) 反証手順: p=2207 で candidate-B 相当の (1,1,3) サイズ 1102 クラスを作り、
  k=7..44 を 100k 予算で解く。1 つでも UNKNOWN なら反証。

本稿は (c) の運用基準をそのまま実行する。したがって「C4 反証」は
**100k 予算で全 k が決着するという経験的主張の反証**を意味する。
(a) の多項式サイズ主張そのものの反証ではない。この区別を §7 で改めて述べる。

## 2. CNF の構成と再現性

p=2207、h=1103、目標サイズ 1102、クラス `(x,c,e)=(1,1,3)`。
サイズは

`x + 2c + (h−c−e) = 1 + 2 + (1103−1−3) = 1102`

で一致する。エンコーダは正本の `search_shape_class.build(p, edges, 1, 1, 3)` を
import して使った(build のコピーではない)。

- 禁止四つ組の生成: `forbidden_edges.cpp`(放物線上の 4 点の共円/共線を
  整数行列式で判定)。p=2207 の出力は 639,621 行。
- クラス CNF に取り込まれた辺: 31,868(対の重複を除いた後)。
- 変数 14,320、節 62,713。
- `edges_2207.txt` sha256:
  `d1eb1385dce47715054f71ad4ffe7768dee44071eea5bbd0d5a4f8988e47c7f6`
- CNF sha256:
  `e49ea0cb69f7a1b5977c027a97798184efe03782a050dc2fa8201f4003700f1a`
- 仮定変数: `B_d = 4d−3`。

再現性の確認:

1. 20261213 の `forbidden_edges`(sha256 `bd8a07e0…`)で生成した
   `edges_2207.txt`。
2. 20261214 では別のビルドの `forbidden_edges.exe`
   (sha256 `2153bc89…`、w62 のバイナリと同一)を `probe_driver.run_gen` で
   実行して edges を再生成した。出力の sha256 は上記 `d1eb…` と一致。
3. 両者から `search_shape_class.build` で作った CNF の sha256 も
   `e49ea0cb…` で一致した。

つまり edges と CNF は、独立な 2 回の生成で同一だった。

## 3. 掃引プロトコル

### 3.1 主掃引(20261213)

- ソルバ: `pysat.solvers.Cadical195`(python-sat 1.9.dev21)
- k ごとに新しいソルバを作り、`with_proof=True`、
  `conf_budget(100000)`、`solve_limited(assumptions=[B_d])` を実行。
- UNSAT のとき DRAT 証明を保存し、`CNF ∧ B_d` に対して drat-trim
  (sha256 `92f0aa9575ed519d66a99b8b1b3dde6ece4618ae4c202a3a4b200265dda0aa7a`)
  で検証した。drat-trim に渡す CNF は、ヘッダの節数を +1 して
  単位節 `B_d 0` を追加したもの。仮定のままの CNF では証明は
  NOT VERIFIED になる(初回ログの FAILED はこのヘッダ/単位節の不備)。
- `recheck_w64.py` で全 UNSAT 証明を再検証し、receipt と集約 JSON を更新した。
- 本稿の数値を確定する前に、保存済みの全 28 証明を再度 drat-trim に通した:
  **28/28 VERIFIED、proof sha256 も receipt と一致**。

### 3.2 交差確認(20261214)

2 つのプロトコルを別途実行した。

- `assump`: クラス CNF に対する 1 個の CaDiCaL で、k を順に
  `solve_limited(assumptions=[B_d])`。学習節は共有。
- `proof_run`: k ごとに新しい CaDiCaL で、CNF に単位節 `B_d` を直接追加して
  `with_proof=True`。証明はリポジトリの incremental RUP/RAT チェッカで検証。

両プロトコルとも status の分割は主掃引と一致した
(k=7..12, 41..44 が UNKNOWN、13..40 が UNSAT)。
証明行数は主掃引と大きく異なる(例: k=13 は主掃引 866 行、20261214 の
proof_run は 33,320 行)。これは仮定として解くか単位節を CNF に入れるかの
違いによるものと考える [INFERENCE]。status の一致だけを交差確認に使う。

### 3.3 予算と用語

- 予算は 1 クエリあたり 100,000 conflicts。秒数は壁時計で、マシン負荷の影響を受ける。
- `SOLVER_UNSAT` はソルバが UNSAT を返したこと。DRAT 検証済みのものだけを
  「UNSAT 証明あり」と数える。
- `UNKNOWN` は予算切れ。UNSAT の証拠ではない。SAT でもない。
- SAT が出た場合は witness の点集合と禁止辺に対する安全検査を記録する設計だが、
  本掃引では SAT は 0 件だった。

## 4. 結果(100k 予算、p=2207、サイズ 1102、クラス (1,1,3))

`inside` は `(2k+1)²<3p`(p=2207 では k≤40)。
proof は gzip 保存前の生バイト数。

| k | d | inside | status | conflicts | secs | proof lines | proof bytes | drat-trim |
|---:|---:|:---:|---|---:|---:|---:|---:|---|
| 7 | 1096 | yes | UNKNOWN | 100002 | 56.502 | — | — | — |
| 8 | 1095 | yes | UNKNOWN | 100003 | 53.300 | — | — | — |
| 9 | 1094 | yes | UNKNOWN | 100000 | 56.201 | — | — | — |
| 10 | 1093 | yes | UNKNOWN | 100005 | 50.621 | — | — | — |
| 11 | 1092 | yes | UNKNOWN | 100003 | 48.590 | — | — | — |
| 12 | 1091 | yes | UNKNOWN | 100001 | 40.899 | — | — | — |
| 13 | 1090 | yes | SOLVER_UNSAT | 715 | 0.108 | 866 | 42478 | VERIFIED |
| 14 | 1089 | yes | SOLVER_UNSAT | 437 | 0.088 | 578 | 22697 | VERIFIED |
| 15 | 1088 | yes | SOLVER_UNSAT | 695 | 0.106 | 805 | 43771 | VERIFIED |
| 16 | 1087 | yes | SOLVER_UNSAT | 545 | 0.113 | 675 | 33762 | VERIFIED |
| 17 | 1086 | yes | SOLVER_UNSAT | 592 | 0.090 | 737 | 39534 | VERIFIED |
| 18 | 1085 | yes | SOLVER_UNSAT | 441 | 0.084 | 527 | 24459 | VERIFIED |
| 19 | 1084 | yes | SOLVER_UNSAT | 1712 | 0.466 | 2035 | 233982 | VERIFIED |
| 20 | 1083 | yes | SOLVER_UNSAT | 855 | 0.103 | 949 | 42770 | VERIFIED |
| 21 | 1082 | yes | SOLVER_UNSAT | 544 | 0.087 | 698 | 34184 | VERIFIED |
| 22 | 1081 | yes | SOLVER_UNSAT | 602 | 0.035 | 756 | 32928 | VERIFIED |
| 23 | 1080 | yes | SOLVER_UNSAT | 596 | 0.090 | 704 | 32909 | VERIFIED |
| 24 | 1079 | yes | SOLVER_UNSAT | 574 | 0.086 | 719 | 33537 | VERIFIED |
| 25 | 1078 | yes | SOLVER_UNSAT | 770 | 0.102 | 961 | 40606 | VERIFIED |
| 26 | 1077 | yes | SOLVER_UNSAT | 596 | 0.099 | 767 | 34767 | VERIFIED |
| 27 | 1076 | yes | SOLVER_UNSAT | 461 | 0.091 | 649 | 24387 | VERIFIED |
| 28 | 1075 | yes | SOLVER_UNSAT | 652 | 0.104 | 803 | 40215 | VERIFIED |
| 29 | 1074 | yes | SOLVER_UNSAT | 757 | 0.188 | 959 | 45215 | VERIFIED |
| 30 | 1073 | yes | SOLVER_UNSAT | 630 | 0.098 | 863 | 35244 | VERIFIED |
| 31 | 1072 | yes | SOLVER_UNSAT | 1427 | 0.169 | 1759 | 75258 | VERIFIED |
| 32 | 1071 | yes | SOLVER_UNSAT | 1829 | 0.407 | 2561 | 203676 | VERIFIED |
| 33 | 1070 | yes | SOLVER_UNSAT | 603 | 0.086 | 728 | 34366 | VERIFIED |
| 34 | 1069 | yes | SOLVER_UNSAT | 802 | 0.133 | 945 | 50008 | VERIFIED |
| 35 | 1068 | yes | SOLVER_UNSAT | 862 | 0.101 | 1093 | 49205 | VERIFIED |
| 36 | 1067 | yes | SOLVER_UNSAT | 730 | 0.117 | 907 | 45207 | VERIFIED |
| 37 | 1066 | yes | SOLVER_UNSAT | 678 | 0.099 | 820 | 42971 | VERIFIED |
| 38 | 1065 | yes | SOLVER_UNSAT | 454 | 0.101 | 600 | 26137 | VERIFIED |
| 39 | 1064 | yes | SOLVER_UNSAT | 572 | 0.067 | 732 | 30037 | VERIFIED |
| 40 | 1063 | yes | SOLVER_UNSAT | 1074 | 0.162 | 1372 | 76723 | VERIFIED |
| 41 | 1062 | no | UNKNOWN | 100001 | 37.197 | — | — | — |
| 42 | 1061 | no | UNKNOWN | 100000 | 33.814 | — | — | — |
| 43 | 1060 | no | UNKNOWN | 100002 | 38.100 | — | — | — |
| 44 | 1059 | no | UNKNOWN | 100001 | 40.125 | — | — | — |

集計(実測):

- status: UNSAT 28、UNKNOWN 10、SAT 0。
- UNSAT の proof lines: 最小 527、中央値 804、最大 2,561。
- UNSAT の proof bytes: 最小 22,697、中央値 39,874.5、最大 233,982。
  UNSAT 28 件の合計は 1,471,033 bytes。
- UNSAT 28 件の求解時間合計は 3.58 秒、conflicts 合計は 21,205。
- 高速域は **13..40 の 28 連続点**で、その外側は両端とも UNKNOWN。
  k=12(UNKNOWN、100k 打ち切り)から k=13(715 conflicts、0.108 秒)への
  遷移は崖状で、中間の難易度上昇は観測されていない。

### 4.1 1M 予算の追試(実測)

100k の UNKNOWN が「単に予算不足」か「本当に重い」かを一部の k でだけ追試した。

| k | budget | status | conflicts | secs | proof lines | proof bytes | 検証 |
|---:|---:|---|---:|---:|---:|---:|---|
| 7 | 1,000,000 | UNKNOWN | 1000000 | 668.994 | — | — | — |
| 10 | 1,000,000 | SOLVER_UNSAT | 578163 | 160.541 | 1204256 | 201579454 | VERIFIED |
| 41 | 1,000,000 | UNKNOWN | 1000000 | 687.780 | — | — | — |

- k=10 の証明 sha256 は
  `8520b49c8f8ce7b2b97afd4449e18bc75ae2f5f20c8aa1a8c78dc2b14d3d5498`。
  入力 CNF を再構成して sha256 `e49ea0cb…` を確認したうえで、
  `CNF ∧ B_d` に対して drat-trim で再検証した(結果は §3.1 の全件検証と同じ)。
- k=7 は 1M conflicts でも UNKNOWN。k=41 も 1M で UNKNOWN。
- k=8, 9, 11, 12, 42..44 は 1M 追試をしていない。したがって 1M 予算で
  下端・上端がどこまで動くかは未測定。
- k=10 が 578k conflicts で解けることは、100k UNKNOWN が
  「多項式サイズ証明の非存在」を意味しないことの直接例である。

## 5. 境界 `(2k+1)²<3p` との関係

W59 のキャリー境界は `k²+k < (3p−1)/4`、同値に `(2k+1)²<3p`。
境界値 `k*(p)=min{k : (2k+1)²≥3p}` と、内側 `k≤k*−1` は次の通り。

| p | h | 3p | k\* | 内側 | equality CNF の高速域(W47) | candidate-B の高速域(100k、実測) |
|---:|---:|---:|---:|---|---|---|
| 2207 | 1103 | 6621 | 41 | k≤40 | 4..40 | 13..40 |
| 2647 | 1323 | 7941 | 45 | k≤44 | 4..45(proof≤100) | 7..44(W21b) |

読み取れること:

1. **上端は境界で説明できる。** candidate-B の高速域の最大 k は
   p=2207 で 40、p=2647 で 44 であり、どちらも k\*−1。
   「candidate-B の高速窓は境界の内側に収まる」という制限版は、
   この 2 点では支持される。
2. **下端は境界で説明できない。** p=2207 の下端 13 は境界から遠い。
   境界内の k=7..12 が candidate-B では 100k UNKNOWN である。
   p=2647 の下端 7 と比べても p 依存で、`(2k+1)²<3p` の関数ではない。
3. **境界内での符号化非依存性は成り立たない(100k の意味で)。**
   p=2207 の境界内 k=7..12 で、equality CNF は高速(W47)、
   candidate-B は UNKNOWN。両符号化の共通高速域は 13..40 であり、
   C4 の主張する [7,44] より狭い。
4. **C4 のコア [7,44] は p=2647 の 2 符号化の共通域として選ばれたもの**で、
   p 非依存のコアではない。p=2207 では共通域が [13,40] に縮む。
   上端 40 は両符号化で一致するが、下端は一致しない。

境界は「equality CNF のテンプレートが実際の CNF と一致する範囲」の条件であり、
candidate-B のカーディナリティ符号化や探索のしきい値を直接拘束するものではない。
今回の p=2207 の下端 13 は、その範囲外の現象として残る。

## 6. 判定

### 6.1 文字通りの C4(a)

**反証されていない。** 本実験で得たのは UNKNOWN(予算切れ)であり、
多項式サイズ証明の非存在の証明ではない。k=10 は 1M 予算で
1,204,256 行の DRAT 証明を持ち、これは入力 62,713 節に対して
多項式サイズの範囲にある。SAT も 0 件なので、クラスの UNSAT 性に対する
反例もない。C4(a) の真偽は未決着。

### 6.2 C4(c) の運用基準

**反証された。** p=2207、k=7..44、100k 予算で 10/38 が UNKNOWN。
内訳は k=7..12(境界内)と k=41..44(境界外)。
W47 §8(c) の「1 つでも UNKNOWN なら反証」に従えば、C4 の経験的主張
「[7,44] は p によらず高速」は p=2207 で成立しない。

### 6.3 制限版

- 「高速窓の上端は k\*−1」: p=2207 と p=2647 の candidate-B で整合。
  ただし 2 点だけの観測であり、予想として残す。
- 「境界の内側では符号化非依存に高速」: p=2207 の k=7..12 で
  equality と candidate-B が食い違うため、100k 基準では支持されない。
- 「candidate-B の高速域は p とともに狭くなる」: p=2647 の 38 点
  (7..44)から p=2207 の 28 点(13..40)への縮小は観測されたが、
  2 素数のみで法則化できない。

## 7. 限界

1. **UNKNOWN の意味。** 予算切れは UNSAT の証拠でも、短い証明の非存在の
   証拠でもない。§6.1 の区別を崩さない。
2. **1 素数・1 クラス・1 符号化族。** p=2207 の (1,1,3) サイズ 1102 のみ。
   C4(a) の「任意の CNF 符号化」は検証していない。
   equality CNF との比較は W47 の既存データに依拠する。
3. **ソルバ依存。** CaDiCaL195(python-sat 1.9.dev21)の 100k conflict 予算。
   別ソルバや別ヒューリスティクスでは status が変わり得る。
4. **1M 追試は 3 点のみ。** k=7, 10, 41。他の UNKNOWN の 1M での挙動は未測定。
5. **証明サイズは UNSAT 点のみ。** 最小証明サイズの測定ではない。
   proof lines/bytes は CaDiCaL が出した証明の大きさで、C4(a) の
   「多項式サイズ」の判定に使える上限ではあるが、下界ではない。
6. **別チェッカの結果。** 主掃引は drat-trim、20261214 はリポジトリの
   incremental RUP/RAT チェッカ。両方で UNSAT 側は VERIFIED だが、
   UNKNOWN 側の検証はない(証明が存在しないため)。

## 8. 再現コマンド

作業ディレクトリ:

```sh
cd research/experiments/w64-c4-encoding-independence-omp-20261213
```

主掃引(記録済みの d はスキップされる再開可能設計):

```sh
uv run --locked --with python-sat==1.9.dev21 python w64_c4_p2207.py \
    --budget 100000 --ks 7..44
```

証明の再検証(全 UNSAT について `CNF ∧ B_d` を作り直して drat-trim):

```sh
uv run --locked --with python-sat==1.9.dev21 python recheck_w64.py
```

集約:

```sh
uv run --locked --with python-sat==1.9.dev21 python w64_summarize.py
```

1M 追試:

```sh
uv run --locked --with python-sat==1.9.dev21 python probe_budget.py \
    --ks 7,41 --budget 1000000
uv run --locked --with python-sat==1.9.dev21 python probe_budget.py \
    --ks 10 --budget 1000000
```

edges の再生成(必要な場合):

```sh
./forbidden_edges 2207 > edges_2207.txt
sha256sum edges_2207.txt
# d1eb1385dce47715054f71ad4ffe7768dee44071eea5bbd0d5a4f8988e47c7f6
```

独立交差確認(20261214):

```sh
cd ../w64-c4-encoding-independence-omp-20261214
TEMP=/tmp uv run --locked --with python-sat==1.9.dev21 python w64_c4_sweep.py
```

主要ファイル:

- 集約: `20261213/output/w64_c4_p2207.json`
- 集約サマリ: `20261213/output/w64_c4_summary.json`
- CNF メタ: `20261213/output/cnf_meta.json`
- d ごとの receipt: `20261213/output/p2207-class-113/d<d>/receipt.json`
- 証明: 同 `proof.drat.gz`、入力 CNF: 同 `input.cnf.gz`
- 1M 追試: 同 `receipt_budget1000000.json`、`proof_budget1000000.drat.gz`
- 交差確認: `20261214/output/w64-assump-2207-1102-1_1_3-k7-44-100k.json`
  および `20261214/output/w64-drat-2207-1102-1_1_3-k7-44/`

## 9. 結論

p=2207 の candidate-B 相当 (1,1,3) サイズ 1102 クラスで、k=7..44 の
100k conflict 掃引を行った。結果は **UNSAT 28、UNKNOWN 10、SAT 0**。
UNSAT 側の DRAT 証明は全件 drat-trim で VERIFIED。

- **C4(c) の運用基準では C4 は反証された。** k=7..12 と k=41..44 が UNKNOWN。
- **C4(a) の文字通りの多項式サイズ主張は反証されていない。** UNKNOWN は
  予算切れであり、k=10 は 1M 予算で 1.2M 行の検証済み証明を持つ。
- **境界 `(2k+1)²<3p` は上端 k\*=41 を説明する。** candidate-B の高速域
  13..40 の上端は k\*−1 に一致し、p=2647 の 7..44 でも同じ。
- **境界内の符号化非依存性は 100k 基準では成り立たない。** p=2207 の
  境界内 k=7..12 で、equality CNF は高速、candidate-B は UNKNOWN。
  共通高速域は [13,40] に縮む。
- **残る未決着:** 1M で k=7..12 と k=42..44 がどうなるか、別ソルバでの
  status、そして C4(a) の多項式サイズ主張の一般的な証明/反証。

(完)
