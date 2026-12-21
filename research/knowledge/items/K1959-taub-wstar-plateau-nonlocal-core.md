---
id: K1959
title: LP_W(d) の最小 UNSAT 窓 W*=τ_B は p=2207 の k=10..12 で 1081・k=13 で 11、他の 3 素数でも k=10..12 は約 1100–1490・k=13 は共通の 11 で、1081 の 3 連続プラトーは p=2207 固有である
kind: proposition
status: computed
topics: [geometry, maximum-safe, search-methods]
aliases: []
relations:
- type: depends_on
  target: K1730
  note: 補題S(LP の UNSAT ⇒ F_d の UNSAT)と W≤20 の τ_B
- type: depends_on
  target: K1733
  note: candidate-B の UNSAT 島 k=10..13 の説明対象
- type: depends_on
  target: K0718
  note: B_d によるモデル集合の分割
- type: supports
  target: K1960
  note: k=10..12 の UNSAT が非局所 core であることを定量化
artifacts:
- path: research/experiments/w85-taub-nonlocal-wstar-omp-20261217/output/w85_tau_table.json
  role: data
  note: p=2207 の全窓 W* 表(k=9 の ∞、k=10..12 の 1081、k=13 の 11)
- path: research/experiments/w85-taub-nonlocal-wstar-omp-20261217/output/p2207-k12-W1081-lp-drat/receipt.json
  role: certificate
  note: k=12 W=1081 の drat-trim VERIFIED 領収書
- path: research/experiments/w85-taub-nonlocal-wstar-omp-20261217/output/p2207-k13-W11-lp-drat/receipt.json
  role: certificate
  note: k=13 W=11 の drat-trim VERIFIED 領収書
- path: research/experiments/w87-wstar-other-primes-omp-20261217/output/w87_tau_p2531_main.json
  role: data
  note: p=2531 の k=10..13 W* と SAT 側 witness 検査
- path: research/experiments/w87-wstar-other-primes-omp-20261217/output/w87_tau_p2647_main.json
  role: data
  note: p=2647 の k=10..13 W*
- path: research/experiments/w87-wstar-other-primes-omp-20261217/output/w87_tau_p3251_main.json
  role: data
  note: p=3251 の k=10..13 W*
- path: research/experiments/w85-taub-nonlocal-wstar-omp-20261217/witness/w85_lp_k10_W1080.json
  role: data
  note: k=10 の最大 SAT 窓 W=1080 のモデル
- path: research/experiments/w87-wstar-other-primes-omp-20261217/witness/w87_lp_p2531_k11_W1221.json
  role: data
  note: p=2531 k=11 の最大 SAT 窓モデル(真空対 1263,1264,1265)
- path: research/experiments/w76-c4-witness-island-omp-20261217/output/w82_tau_ext_p2207.json
  role: data
  note: W82 の広窓スキャン(k=10 の W=1050/1080 SAT、W=1103 UNSAT)
- path: research/log/2026-12-17-taub-nonlocal-wstar-omp.md
  role: log
  note: W85 の定義・窓スキャン・DRAT 状態
- path: research/log/2026-12-17-wstar-other-primes-omp.md
  role: log
  note: W87 の他素数スキャン・プラトー判定・receipt 回収
- path: research/log/2026-12-17-c4-unknown-completion-omp.md
  role: log
  note: W82 の非局所性の定量化と W76 の τ_B=∞ の訂正
scope: "p=2207(h=1103) の k=9..13 と p=2531/2647/3251 の k=10..13。W は固定完全対 d=h−k を含む局所部分問題 LP_W(d)(V={h−W..h} の対ラベル、V 内に完全に入る禁止四つ組のみ課す)。W*=min{W: LP_W(d) UNSAT}。W85/W87 のスキャンは隣接する SAT/UNSAT 窓の両境界をソルバで確認した有限計算。"
evidence: "W85: p=2207 で k=9 は W=1103(全窓)SAT(大域 witness の射影、31,868 節検査違反 0)のため W*=∞。k=10,11,12 は W=1080 SAT / W=1081 UNSAT で W*=1081。k=13 は W=10 SAT / W=11 UNSAT で W*=11。W87: p=2207 の k=10,11 W=1081 receipt を回収し VERIFIED(k=12 と k=13 も VERIFIED)となり 4 点すべて DRAT 検証済み。W87: p=2531 は W*=1201,1222,1222,11、p=2647 は 1109,1123,1111,11、p=3251 は 1487,1472,1469,11。全 12 点の最大 SAT 窓モデルは節違反 0、W* は Cadical195 の UNSAT。k=13 は 4 素数すべて W*=11、386 節・12 対・conflicts=618・相対ラベル model_sha 同一。"
---
## 命題

`W*(k,p) := min{ W : LP_W(d) が UNSAT }`(なければ ∞)とすると、
実測は次のとおり。

| p | h | k=10 | k=11 | k=12 | k=13 |
|---:|---:|---:|---:|---:|---:|
| 2207 | 1103 | **1081** | **1081** | **1081** | **11** |
| 2531 | 1265 | 1201 | 1222 | 1222 | **11** |
| 2647 | 1323 | 1109 | 1123 | 1111 | **11** |
| 3251 | 1625 | 1487 | 1472 | 1469 | **11** |

- p=2207 の k=9 は W=1103(=h、全窓)が SAT なので `W*(9)=∞`。
- **1081 が k=10..12 で 3 連続するプラトーは p=2207 固有**。これは
  `W*=h−t` の閾値対 `t=22` が k=10..12 で一定だからで、W=1081 で新たに
  入る 210 節はすべて対 22 を含む。他の素数では t が変わるため値は揃わない
  (p=2531 の k=11,12 が t=43 で 1222 の 2 連続になるのが唯一の例外)。
- **k=13 は 4 素数すべて `W*=11`**。CNF 386 節・12 対・conflicts=618 で、
  相対ラベルのモデル SHA が同一の p 非依存な近傍 core である。
- 定性構造「k=10..12 は h 近傍までの巨大窓(W*≈0.84h–0.97h)、
  k=13 は 11 の局所 core」は 4 素数に共通する。
- W82 の `τ_B=∞` は W≤120 の観測に限られていた。W=1050/1080 が SAT で
  W=1103 が UNSAT となり、k=10..12 の core は窓幅 1,050 超の
  **非局所 core** であることが確定した。

## 根拠

- **DRAT 検証済み**: p=2207 の k=10,11,12(W=1081)と k=13(W=11)は
  drat-trim で VERIFIED。証明サイズは k=10 が 169,816,086 bytes、
  k=11 が 237,553,179 bytes、k=12 が 69,085,829 bytes、k=13 が 23,859 bytes。
- **SAT 側**: 各点で W*−1 のモデルを保存し、kept 四つ組節と CNF 節を
  独立再評価して違反 0。p=2207 の最大 SAT 窓モデルの空対は
  {1100,1102,1103}(k=10)、{1098,1102,1103}(k=11)、
  {1101,1102,1103}(k=12)で、W82 の W=960 観測 {1098,1101,1103} と同型の
  「h 近傍 3 空対」を持つ。
- **他素数**: 12 点の W* は Cadical195 の UNSAT 判定のみで DRAT 未生成。
  W* で新規に入る節はすべて閾値対 t を含む(12/12)。
- **W82 の広窓**: p=2207 k=10 は W=1050 SAT、W=1080 SAT、W=1103 UNSAT。
  k=12 は W=1050 SAT、W=1103 UNSAT。W=960 の k=10 局所モデルは
  低対番号(対 1..52 など)の四つ組で破綻する。

## 限界

- p=2531/2647/3251 の UNSAT はソルバ判定のみで DRAT 証明を生成していない。
  p=2207 の 4 点だけが外部検証済みである。
- 各素数で k=10..13 のみを走査した。k=14 以降や、W* が h に近い理由の
  p 非依存性は未測定(4 素数以外は未走査)。
- W*=h 近傍の UNSAT は「全対をラベルする窓」であり、これは candidate-B
  全体の UNSAT と同値な条件に近い。局所 core の存在を示すが、
  短い DRAT の存在や一般の窓幅の上界は示さない。
- W82 の detached ジョブ(p=2531 k=7,8,9 の 2M、p=2531 k=44、p=3251
  k=7,8,9 の 1M)は receipt なしで終了しており、本項の W* 表とは独立に
  UNKNOWN のまま。W85 の p=2207 以外のグローバル判定には触れない。
- 閾値対 t と W* の関係は実測の整理であり、`W*=h−t` を一般に導く証明はない。
