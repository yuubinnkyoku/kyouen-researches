---
id: K2134
title: "錐の長完全列を死軌道をもつ 16 行すべてで実行：4 つの帰結が積分の答えがある 90 次元で 90/90 成立し、位数 4 の元は積分の答えがある 90 次元中 2 次元（W(3,3)/Sylow2 の 3 次）にだけ現れる。H(3,4) の Sylow-2 の 2 行 18 次元に初めて数値を与える"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "16 dead-orbit rows, 108 degrees: H_*(L) 108/108 against round 89, dim H_*(D;F_2) 108/108 against round 91, dim H_*(C_H;F_2) 108/108 against round 88's from-scratch computation, zero violations of the four block relations"
- "the four consequences of the cone sequence hold on every degree with an integral answer: rank 90/90, torsion order 90/90, odd part 90/90, exponent bound 90/90"
- "K2133's splitting criterion holds on the 80 degrees where H_k(L) is 2-torsion-free, and no element of order 4 appears on any of them"
- "the census, over the 90 degrees with an integral answer: Tor H_k(C_H) has a summand of order 4 in exactly two of them, W(3,3)/M/Sylow2 and W(3,3)/delta/Sylow2 in degree 3, with [2,4,4] where H_3(L) is Z^3 + (Z/2)^3; the 18 predicted degrees have no invariant factors and are outside the census"
- "H(3,4)/M/Sylow2 and H(3,4)/delta/Sylow2 are computed for the first time (18 degrees): the sequence needs only H_*(L) and the mod-2 bridge, not the full coinvariant Smith form that round 89 could not afford"
- "the largest predicted order is 2^17 in degree 4 of H(3,4)/delta/Sylow2, where C_4(D) has 51 chains but H_4(D) is 16-dimensional and the map out of it has rank 3, so coker contributes 13 and the kernel 2^4; it is the least supported number in the artifact"
- 錐の 4 つの帰結
- 位数 4 の census
- H(3,4) の Sylow-2 の初めての数値
- 108 次元の 3 つのゲート
relations:
- type: supports
  target: K2132
  note: "4 つの帰結を死軌道をもつ 16 行すべてで確かめる。round 92 が撤回した数値の再計算であり、入力側のゲートを先に通してから測る"
- type: supports
  target: K2133
  note: "分裂判定を 80 次数で確かめ、位数 4 が現れる 2 次数がどちらも仮定の外（H_3(L) が 2-torsion をもつ）であることを示す"
- type: verifies
  target: K2131
  note: "round 91 の 32 行の dim H_*(D;F_2) と mod 2 Betti を、同じ台の模型から独立に再計算して一致を確認する（108/108）"
artifacts:
- path: research/experiments/w3q-cone-repair-20261211/run.py
  role: solver
  note: "16 の死軌道行を回す駆動器。ゲート（L・D・C_H の mod 2 Betti・鎖の rank 不等式）を先に通し、そのあとで 4 つの帰結と分裂判定を測る。144 秒"
- path: research/experiments/w3q-cone-repair-20261211/verify.py
  role: verifier
  note: "台の複体から全数を再計算。mod 2 Betti を生のブロックから、次元等式を mod 2 の連結写像で、全集計キーと digest を再計算する。破れ 0"
- path: research/experiments/w3q-cone-repair-20261211/output/repair.json
  role: data
  note: "32 行 108 次元の予測・ゲート・census。digest 96cd1b84ce7c3f2f4481335a25a538884201bce7ea242dabd6ad51cfdfa7f3c8（elapsed_seconds を除く内容の sha256）"
- path: research/experiments/w3q-cone-repair-20261211/output/verify.log
  role: data
  note: "検証器の出力。digest 一致・集計の再計算一致・次元等式の破れ 0・ブロック関係の破れ 0"
---

## 何を計算したか

台 4 種 × 2 面 × `{G, Sylow2, Sylow3, Sylow5}` の 32 行のうち、死軌道をもつのは 16 行。
残り 16 行は `D = 0` なので `K2130` の分裂定理で計算なしに決まる。本計算は 16 行すべて、
108 次数を扱う。うち 90 次数には round 89 の積分の答えがある。

`K2132` の 4 つの帰結を、入力側のゲートを先に通してから測る。

| ゲート | 結果 |
| --- | --- |
| `H_*(L)` 対 round 89 の保存値 | 108 / 108 |
| `dim H_*(D;F_2)` 対 round 91 の保存値 | 108 / 108 |
| `dim H_*(C_H;F_2)` 対 round 88 の台からの直接計算 | 108 / 108 |
| 4 つのブロック関係（法 2） | 破れ 0 |
| `rank d_k + rank d_(k+1) <= dim C_k`（108 次数） | 破れ 0 |

| 帰結 | 結果 |
| --- | --- |
| rank `rank H_k(C_H) = rank H_k(L)` | 90 / 90 |
| 位数 `2^dim coker(delta_(k+1)) · abs(Tor ker(delta_k))` | 90 / 90 |
| 奇数部分 = `H_k(L)` のそれ | 90 / 90 |
| 指数 `exponent_2 H_k(C_H) <= 1 + exponent_2 H_k(L)` | 90 / 90 |

`K2133` の分裂の等式そのものは位数と不変因子からは検査できない（同じ位数の非分裂拡大と
区別が付かない）ので、独立な鍵としては報告しない。測っているのは P2 と P5 である。
| 位数 4 の不在（`H_k(L)` が 2-torsion なし、`K2133` の P5） | 80 / 80 |

3 番目のゲートが最重要である。列から組み立てた次元勘定を、mod 2 の複体全体の独立計算と
突き合わせており、`K2133` の「Tor 項」の欠落を見つけたのはこれである。

## census：位数 4 はどこに現れるか

積分の答えがある 90 次数のうち位数 4 の元をもつのは 2 次数だけ。

| 行 | 次数 | `Tor H_k(C_H)` | `Tor H_k(L)` |
| --- | --- | --- | --- |
| `W(3,3)/M/Sylow2` | 3 | `[2, 4, 4]` | `[2, 2, 2]` |
| `W(3,3)/delta/Sylow2` | 3 | `[2, 4, 4]` | `[2, 2, 2]` |

どちらも `W(3,3)` の Sylow 2 部分群、中間次数で、`H_3(L)` が既に `Z/2` を 3 個もつ次数で
ある。`K2133` と整合し、round 91 が「拡張が作った」と観測した `Z/4` に機構を与える。

ただし「`H_3(L)` が既に `Z/2` を 3 個もつ次数だから」という帰属は、継承を示唆する書き方
として誤りである。`(Z/2)^3` は位数 4 の元を 1 つももたないので、そこから位数 4 が継承
されることはありえない。正しい機構は拡大であり、`Z/4` の存在はその次数で錐が分裂しない
ことの証明である（`K2136`）。round 94 は同じ 2 行について鎖の水準で分裂を独立に判定し、
両行とも分裂しないことを確認した（`K2137`）。
残り 80 次数では `H_k(L)` が 2-torsion をもたず、`K2133` が位数 4 を禁じ、実際に現れない。

## 新しい数値

`H(3,4)` の Sylow-2 の 2 行は、これまで積分の計算が存在しなかった（round 89 は「大きすぎる」
として飛ばし、round 92 も同じ 2 行に届いていない）。錐の列は `C_H` 全体の Smith 標準形を
要さず、`H_*(L)`（最も広い次数で 282 と 192）と mod 2 の橋だけで足りる。

| 次数 | `H(3,4)/M/Sylow2` rank, 位数 | `H(3,4)/delta/Sylow2` rank, 位数 |
| --- | --- | --- |
| 0 | 1, 1 | 1, 1 |
| 1 | 0, 1 | 0, 1 |
| 2 | 0, 4 | 0, 4 |
| 3 | 11, 16 | 0, 2 |
| 4 | 0, 1 | 1, 131072 |
| 5 | 0, 1 | 1, 1 |
| 6 | 0, 16 | 0, 1024 |
| 7 | 0, 1 | 0, 1 |
| 8 | 0, 1 | 0, 1 |

## 限界

- 2 行 18 次数の数値は**予測**である。`H_*(L)`・`H_*(D)`・`dim H_*(C_H;F_2)` は他の
  エンジンと一致するが、積分の答え自体に第二の計算はない。
- `2^17`（`H(3,4)/delta/Sylow2` の 4 次）は最も支持の弱い数値である。`C_4(D)` は 51 鎖だが
  `H_4(D)` は 16 次元で、そこからの写像の階数が 3 なので coker が 13、核が `2^4` を寄与する。
  桁は定理の形から出るが、独立な確認はない。
- P1–P5 と census は round 89 の保存値との比較である（独立エンジンだが再計算ではない）。
- 60 列を超える幅では、certify.py の逆行列の検証はランダムベクトル上の検査になる。`A V = Uinv S`
  と `A = Uinv S Vinv` の二つの恒等式は全幅で厳密なので、欠陥はその両方を通り抜ける必要がある。
- モデルそのもの（round 88 のブロック記録）は所与として扱う。ブロック
  関係・mod 2 Betti・round 89 の別モデルとの一致が、共有された誤りの可能性に対する
  検査である。
- `H(3,4)` の Sylow-5 の 2 行は死軌道をもたないので本計算の対象外（`D = 0` で自明）。
