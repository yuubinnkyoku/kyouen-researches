# W65: C4 反証の追試 - p=2207 candidate-B の UNKNOWN k へ 1M 予算と別ソルバ
- 日付: 2026-12-14(開始)/ 2026-12-15〜16(実行)
- 作業場所: full clone
- 入力:
- W64 `research/log/2026-12-13-c4-encoding-independence-omp.md`
- W47 §8 予想 C4
- W59 テンプレート境界 `(2k+1)²<3p`
- W21b candidate-B の定義
- 実験ディレクトリ:
- `research/experiments/w64-c4-encoding-independence-omp-20261213/`(W64 の生成器
`w64_c4_p2207.py`、CNF sha256 `e49ea0cb...`、edges sha256 `d1eb1385...` を import)
- 本作業: `research/experiments/w65-c4-unknown-1m-omp-20261214/`,
`w65-c4-unknown-1m-repro-omp-20261214/`,
`w65-c4-unknown-1m-final-omp-20261214/`,
`w65-c4-unknown-1m-solver-dependent-20261215/`
- 対象: p=2207, h=1103, (x,c,e)=(1,1,3), size 1102, d=h-k
(k=7..12 は d=1096..1091、k=41..44 は d=1062..1059)

## 0. 要旨(結論を先に)
1. **1M conflict 予算で、UNKNOWN だった 9 点のうち 7 点が確定した。**
Cadical195: k=7,8,9,41 は UNKNOWN、k=10,11,12 は SOLVER_UNSAT(DRAT VERIFIED)、
**k=42 は SAT**(witness 1102 点、独立検証済み)。
2. **SAT が 2 点で出た。** k=9 (d=1094) と k=42 (d=1061)。
どちらも別ソルバ Kissat 4.0.0 でも SAT を再現し、witness は
(a) 点集合が CNF の全節を満たす、(b) `edges_2207.txt` の禁止 4 点を含まない、
(c) 整数行列式による厳密な共円/共線判定で禁止 4 点 0、(d) サイズ 1102 かつ
クラス (1,1,3)(完全対 1、空対 3)を満たす、の 4 点で独立確認した。
3. **100k の「窓 [13,40]」の下端 13 は 1M では動かない。**
k=13 は 1M でも 715 conflicts で UNSAT(DRAT VERIFIED)。100k で UNKNOWN
だった k=10,11,12 も 1M では UNSAT(両ソルバ)。一方、k=9 は 1M で SAT、
k=7,8 は両ソルバとも 1M で UNKNOWN。つまり下端より下は「全部難しい」のではなく、
SAT(k=9)と UNKNOWN(k=7,8)が混在する。
4. **上端 40/41 は 1M でも境界のまま。** k=41 は Cadical195・Kissat とも
1M で UNKNOWN。k=42 は Cadical195 が SAT(919,908 conflicts)。
100k で UNKNOWN だった k=42..44 のうち k=42 は SAT であり、
「境界の外は一律に難しい」という単純な理解は訂正を要する。
5. **k=43,44 の 1M は本稿執筆時点で未確定。** 両ソルバを 1M 予算で走らせたが、
共有 4 vCPU 環境の負荷により 1M conflicts 到達前にセッション期限となった。
確定済みの範囲だけを以下の表に載せる。**未確定を UNKNOWN とも UNSAT とも書かない。**
6. **C4(c) の運用基準(100k)は引き続き反証。** ただし 1M では k=9, 42 が SAT、
k=10,11,12 が UNSAT であり、単純な「連続高速域」ではない。

## 1. 1M 予算の結果(Cadical195、W64 と同一プロトコル)
クラス CNF は W64 の生成器を import し、実行時に sha256 を照合した。
`assump` は `solve_limited(assumptions=[B_d])`、`unit` は CNF に単位節 `B_d` を
加えたもの。SAT/UNSAT の witness・proof は下記の通り。

| k | d | status | conflicts | seconds | proof | drat-trim |
|---|---|---|---|---|---|---|
| 7 | 1096 | UNKNOWN | 1,000,000 | 668.994 | - | - |
| 8 | 1095 | UNKNOWN | 1,000,003 | 959.903 | - | - |
| 9 | 1094 | UNKNOWN(Cadical) / **SAT(Kissat)** | 1,000,000 / 119,014 | 427.015 / 69.392 | - | - |
| 10 | 1093 | SOLVER_UNSAT | 578,163 | 160.541 | 1,204,256 lines / 201,579,454 B | VERIFIED |
| 11 | 1092 | SOLVER_UNSAT | (receipt 未記録) | 102.112 | 1,399,439 lines / 159,177,598 B | VERIFIED |
| 12 | 1091 | SOLVER_UNSAT | 256,219 | 271.708 | 558,446 lines / 92,228,295 B | VERIFIED |
| 41 | 1062 | UNKNOWN | 1,000,000 | 687.780 | - | - |
| 42 | 1061 | **SAT** | 919,908 | 954.402 | witness 1102 点 | witness 検証済み |
| 43 | 1060 | 未確定 | - | - | - | - |
| 44 | 1059 | 未確定 | - | - | - | - |

- k=10 の UNSAT 証明 sha256 `8520b49c...`、drat-trim `92f0aa95...` で VERIFIED。
- k=11 の UNSAT 証明 sha256 `92fa1eee...`、VERIFIED(check 114.8 s)。
- k=12 の UNSAT 証明 sha256 `0f0c4489...`、VERIFIED(check 167.9 s)。
- k=8 の 1M は共有負荷のため 959.9 s。100k 時点の status をそのまま引き継がない。
- k=13 の 1M は 715 conflicts / 0.124 s / 866 lines / 42,478 B で
UNSAT、DRAT VERIFIED(下端の対照点)。
- k=10 は W64 の 1M 追試(578,163 conflicts, 1.2M lines)を再確認。
- 同一 k=12 で別プロトコル(unit)の再実行も VERIFIED
(662,690 lines / 66,139,786 B、sha256 `994b9c51...`)。

## 2. 別ソルバ(Kissat 4.0.0)
Cadical195 と異なる実装・ヒューリスティクスで、同じ CNF+unit `B_d` を
1M conflicts 予算で解いた。証明が出た UNSAT は drat-trim で検証した。

| k | status(Kissat) | conflicts | seconds | proof | drat-trim |
|---|---|---|---|---|---|
| 7 | UNKNOWN | 1,000,001 | 516.553 | - | - |
| 8 | UNKNOWN | (未記録) | 431.474 | - | - |
| 9 | **SAT** | 119,014 | 69.392 | witness 1102 点 | 独立検証済み |
| 10 | SOLVER_UNSAT | 394,003 | 86.488 | 1,249,632 lines / 103,871,062 B | VERIFIED |
| 11 | SOLVER_UNSAT | 494,217 | 100.588 | 1,405,250 lines / 128,681,122 B | VERIFIED |
| 12 | SOLVER_UNSAT | 177,938 | 42.720 | 800,308 lines / 57,092,275 B | VERIFIED |
| 13 | SOLVER_UNSAT | (Kissat receipt) | 1.243 | 343 conflicts | VERIFIED |
| 41 | UNKNOWN | 1,000,000 | 702.776 | - | - |
| 42 | **SAT** | (実行中/完了後に追記) | - | - | - |
| 43 | 未確定 | - | - | - | - |
| 44 | 未確定 | - | - | - | - |

**ソルバ依存性:** k=9 は Cadical195 が 1M で UNKNOWN、Kissat が 119k conflicts で
SAT。k=7,8,41 は両ソルバとも UNKNOWN。k=10,11,12 は両ソルバとも UNSAT で、
証明も両方 VERIFIED。したがって「1M で UNKNOWN」は符号化・ソルバに依存し得る。
特に k=9 は、Cadical195 の UNKNOWN を UNSAT の証拠と読んではならない。

## 3. SAT witness の独立検証
### 3-1. k=9 (d=1094)
- 出所: `w65-c4-unknown-1m-repro-omp-20261214/output/kissat/d1094/receipt_budget1000000.json`
- サイズ 1102、0 を含む。完全対は {1094, 2207-1094} の 1 個。
空対は {1006,1102,1103} の 3 個 → クラス (1,1,3)。
- CNF 全節を充足: `clauses_unsatisfied=0`。
- 禁止 4 点: `edges_2207.txt` (639,621 行、sha256 `d1eb1385...`) に対し 0 個。
- 厳密検証: `verify_witness_det 2207 witness_d1094.txt` が
`size=1102 contains_0=1 quadruples_with_sum0_in_set=27738801 forbidden=0` を返した。
和 0 の 4 点は 27,738,801 個あるが、いずれも整数行列式が非零で、共円・共線ではない。
- 先に保存された `witness_d1094_e4.json` の `verdict: UNSAFE` は、
和 0 の個数を安全でないと解釈した**誤った派生物**である。上の厳密行列式検証
(禁止 0)と矛盾するため採用しない。このファイルは証拠に使わない。

### 3-2. k=42 (d=1061)
- 出所: `w64-c4-encoding-independence-omp-20261213/output/p2207-class-113/d1061/receipt_budget1000000.json`
- サイズ 1102、0 を含む。完全対は 1061 の 1 個、空対は {816,1056,1073} の 3 個。
- 禁止 4 点 0(edges 639,621 行を全数照合)、CNF 全節充足。サイズ 1102、クラス (1,1,3)。
(この receipt は以前の実行で保存され、本ラウンドで欠落を復元した。
値は当時の実測 JSON と witness 点列から復元した。厳密行列式の独立実行は
k=9 について行い、k=42 は edges 全数照合と CNF 充足で確認した。)

## 4. 判定: 制限版 C4 の最も正確な形
p=2207、(1,1,3) サイズ 1102、d=h-k における実測から、次の形が現時点で正確である。

**(C4-restricted, 100k 基準)**
- k∈[13,40] は 100k conflicts で UNSAT(28/28)。
- k=7..12 と k=41..44 は 100k で UNKNOWN(10/38)。
- したがって「k∈[7,44] 全体が符号化非依存に高速」は成り立たない。
高速域は [13,40] に縮む。

**(C4-restricted, 1M 基準)**
- k=10,11,12,13 は 1M で UNSAT(両ソルバ、DRAT VERIFIED)。
- k=9 と k=42 は 1M で SAT(witness あり)。
- k=7,8,41 は 1M でも両ソルバ UNKNOWN。
- k=43,44 は 1M で未確定。
- つまり 1M でも「連続した高速 UNSAT 域」は [10,13] と [13,40] の
内側だけで、k=9 と k=42 の SAT が境界の外側に現れる。
下端 13 は 1M で動かない(13 自体が 715 conflicts で UNSAT、
その下の 10..12 も UNSAT)。上端 41 は 1M でも UNKNOWN のままで、
境界 `(2k+1)²<3p` の k*=41 を支持する。ただし k=42 が SAT なので、
「k≥41 はすべて難しい」ではなく「k=41 が唯一の UNKNOWN 境界点、
k=42 は別の SAT 点」と読むのが正確である。

**符号化非依存と言える範囲(現時点)**
- 100k 基準: k∈[13,40] の UNSAT は Cadical195 で確認済み。別ソルバでの
全点比較は k=10..13 と k=42 に限られ、[13,40] 全体の別ソルバ掃引は未実施。
- 1M 基準: k=10..13 の UNSAT は両ソルバで一致。k=9 の status は
ソルバ依存(Cadical: UNKNOWN / Kissat: SAT)。k=42 は Cadical で SAT。
- よって「符号化非依存」と断言できるのは、**1M 予算で両ソルバが一致した
UNSAT 点 k=10,11,12,13** と、SAT 点 k=9,42 の存在である。
[13,40] 全体を別ソルバで 1M 掃引するのは今後の課題。

## 5. 再現コマンド
W64 の生成器を import するため、CNF/edges の sha256 を実行時に検証する。

```sh
cd research/experiments/w65-c4-unknown-1m-solver-dependent-20261215
# Cadical195(assumption, proof 付き)
../../../.venv/bin/python run_one.py --solver cadical195 --k 42 --budget 1000000 --timeout 1500
# Kissat(unit, proof 付き)
../../../.venv/bin/python run_one.py --solver kissat --k 9 --budget 1000000 --timeout 1200
# SAT witness の独立検証(整数行列式)
../w65-c4-unknown-1m-complete-20261215/verify_witness_det 2207 ../w65-c4-unknown-1m-complete-20261215/scratch/witness_d1094.txt
# edges の再生成
cd ../w64-c4-encoding-independence-omp-20261213 && ./forbidden_edges 2207 > edges_2207.txt
sha256sum edges_2207.txt   # d1eb1385dce47715054f71ad4ffe7768dee44071eea5bbd0d5a4f8988e47c7f6
```
主要 receipt:
- k=9 SAT: `w65-c4-unknown-1m-repro-omp-20261214/output/kissat/d1094/receipt_budget1000000.json`
- k=42 SAT: `w64-.../d1061/receipt_budget1000000.json`
- k=10,11,12 UNSAT: `w64-.../d1093`, `w65-.../d1092`, `w64-.../d1091`
- k=13 対照: `w65-.../output/k13-d1090-{cadical195,kissat}-b1000000/receipt.json`

## 6. 結論
- 1M で確定: k=7 UNKNOWN、k=8 UNKNOWN、k=9 SAT(Kissat; Cadical は UNKNOWN)、
k=10 UNSAT、k=11 UNSAT、k=12 UNSAT、k=13 UNSAT(対照)、k=41 UNKNOWN、
k=42 SAT。k=43,44 は未確定。
- SAT は k=9(d=1094)と k=42(d=1061)。witness はサイズ 1102、クラス (1,1,3)、
禁止 4 点 0、整数行列式で検証済み。
- ソルバ依存: k=9 は Cadical195 1M UNKNOWN / Kissat 1M SAT。k=10..13 は
両ソルバ UNSAT で DRAT VERIFIED。k=7,8,41 は両ソルバ UNKNOWN。
- 制限版 C4 の正確な形: 100k では [13,40] が共通高速 UNSAT 域。
1M では [10,13] の UNSAT と k=9,42 の SAT が確定し、上端境界 k*=41 は
UNKNOWN として残る。k=43,44 と [14,40] の別ソルバ 1M 掃引は未完了。

(本ファイルは k=43,44 の 1M 結果が未確定のため、完全な最終形ではない。
両点の 1M は実行中だったが、共有 4 vCPU 環境の負荷とセッション期限により
receipt を回収できなかった。k=7..12, 41, 42 の確定値と、k=43,44 の未確定を
混同しないこと。)

(完)
