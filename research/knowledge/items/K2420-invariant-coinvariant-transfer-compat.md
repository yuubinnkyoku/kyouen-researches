---
id: K2420
title: "不変複体と余不変複体は移送で結ばれるが整係数では一致しない — 自由階数は 108/108 一致、Sylow 行は両エンジンとも 54/54 で p-primary、全体行の差 11 次数はすべて |G| の素因子の内側にあり、round 99 が立てたエンジン欠陥の疑いは取り下げる"
kind: verification
status: verified
topics: [geometry, verification]
aliases:
- "the invariant complex C^P and the coinvariant complex C_P are related by the transfer N = sum g, whose kernel and cokernel are annihilated by |P|, so no integral equality is forced"
- "C_P = C tensor^L_{ZP} Z and C^P = RHom_{ZP}(Z,C) are different derived functors and there is no general comparison map in either direction"
- "the two published tables agree on free ranks in 108 of 108 degrees, 30 of them with nonzero rank"
- "both engines independently report p-primary torsion on all 54 Sylow-p degrees, reproducing K2115's Sylow localisation with a disjoint code base"
- "all 11 global-row differences between the tables live in primes dividing |G| = 2^7*3^4*5, so none of them is evidence of a defect"
- "round 99's suspicion that one of the two engines is wrong is withdrawn: K2118 measures only rank H_*(L) = rank H_*(C^H), never integral equality of C^H and C_H"
- "不変複体と余不変複体は移送で結ばれるが整係数で一致するとは限らない"
- "自由階数は 108/108 一致し、Sylow 行の torsion は p のみ"
- "round 99 のエンジン欠陥の疑いは取り下げ"
relations:
- type: depends_on
  target: K2114
  note: "移送対の定理（N: C_P -> C^P、kernel と cokernel は |P| で消える）が、どの素数で一致が強制されるかを決める。本項の判定はすべてこの定理の帰結"
- type: verifies
  target: K2115
  note: "Sylow-p 複体の torsion の素数が p のみという主張を、別のコードベース（round 97 の余不変エンジン）で 54/54 次数について再確認した"
- type: related
  target: K2118
  note: "K2118 が測ったのは rank H_*(L) = rank H_*(C^H) だけで、C^H と C_H の整係数一致は主張していない。round 99 はそこを読み違えて食い違いを欠陥と記録した。本項がその撤回"
- type: related
  target: K2142
  note: "余不変側の型表。本項は K2142 の数値を変更せず、K2113/K2115 の不変側の数値も変更しない。両者が一致しない次数を列挙するだけ"
- type: related
  target: K2113
  note: "不変複体 C^G の 8 行の出所。本項はその数値を書き換えない"
artifacts:
- path: research/experiments/w3q-invariant-coinvariant-audit-20261212/transfer_compat.py
  role: solver
  note: "16 行 108 次数の照合。階数一致・Sylow 行の p-primary 性・素数台の比較・全体行の差の列挙を行い、verdict を印字する。素数台が p 以外を含まない次数を『内容なし』として数え、合格に数えない"
- path: research/experiments/w3q-invariant-coinvariant-audit-20261212/output/transfer_compat.json
  role: data
  note: "上記の出力。行ごと次数ごとに (余不変 rank/torsion, 不変 rank/torsion, rank_agree) と totals（rank 108/108、Sylow 54/54 p-primary、他素数比較 0 件、全体行の差 11）"
- path: research/experiments/w3q-invariant-coinvariant-audit-20261212/compare.py
  role: verifier
  note: "K2113 の invariant.json と K2142 の types.json を次数ごとに並べ、奇数部分の食い違いだけを列挙する。round 99 の主張をそのまま検査する版（54 次数中 2 件）"
- path: research/experiments/w3q-invariant-coinvariant-audit-20261212/sylow_transfer_test.py
  role: verifier
  note: "空振りした最初の検定。Sylow 行で p 以外の素数部分の一致を見る。本番は 54/54 違反 0 だが、内容のある次数が 0 件で、対照（p の代わりに 2 を落とす）も落ちなかったため判定に使わない。対照 2（盤を取り違える）は 16 件の違反を出し、機構自体は壊れていないことを示す"
---

# 主張

2 つの公表表は別々のコードベースが作っている。

| 対象 | 表 | 項目 |
|---|---|---|
| 不変複体 `C^P` | `w3q-invariant-lattice-20261211`, `w3q-transfer-lattice-20261211` | K2113, K2115 |
| 余不変複体 `C_P` | `w3q-torsion-type-20261211` | K2142 |

両者は 16 行（4 盤 × 2 面 × 群）で比べられる。測定したのは次の 4 点。

1. **自由階数は 108/108 次数で一致する**（うち非零階数の次数が 30）。移送 `N` は
   `C_P → C^P` を誘導し、kernel と cokernel は `|P|` で消えるので、階数は一致が
   強制される。ここは内容のある一致である。
2. **Sylow 行 54 次数で、両表とも torsion の素数は p のみ。** これは K2115 の
   Sylow 局所化の主張を、独立なエンジンで再確認したことになる。
3. **p 以外の素数での一致は 0 件しか比較できていない。** つまりこの向きの検定は
   空振りである（下記「空振りした検定」）。
4. **全体行の差は 11 次数**で、現れる素数はすべて `{2,3,5}`、すなわち
   `|G| = 51840 = 2^7·3^4·5` の素因子の内側にある。

# なぜ整係数の一致が強制されないか

`C_P = C ⊗^L_{ZP} Z` と `C^P = RHom_{ZP}(Z,C)` は**別の導来関手**である。一般の
`P` 加群について両者を結ぶ比較写像はどちら向きにも存在しない。存在するのは移送
`N = Σ_{g∈P} g` が誘導する `C_P → C^P` で、その kernel と cokernel は `|P|` で
消える。したがって

- `|P|` を割らない素数 `q` では `q` 部分が一致する（強制される）。
- `|P|` を割る素数については**何も強制されない**。

`H(3,4)` の全体行で `Z/9`（余不変）と `Z/6`（不変）が食い違うのは、3 が `|G|` を
割るからである。同じ次数の `Z/30` と `Z/2 ⊕ Z/18` も同様で、5 も `|G|` を割る。
**欠陥の証拠にはならない。**

# 測定した差（全体行、11 次数）

| 盤 | 面 | 次数 | 余不変 `C_G` | 不変 `C^G` | 素数 |
|---|---|---|---|---|---|
| GQ(2,4) | M | 5 | `Z/2` | 0 | 2 |
| GQ(2,4) | Δ | 4 | `Z/2` | 0 | 2 |
| GQ(2,4) | Δ | 5 | `Z/2` | 0 | 2 |
| H(3,4) | M | 2 | `Z/2` | 0 | 2 |
| H(3,4) | M | 4 | `Z/9` | `Z/6` | 2, 3 |
| H(3,4) | M | 6 | `Z/2` | 0 | 2 |
| H(3,4) | Δ | 2 | `Z/2` | 0 | 2 |
| H(3,4) | Δ | 4 | `Z/2 ⊕ Z/18` | `Z/30` | 2, 3, 5 |
| H(3,4) | Δ | 6 | `(Z/2)²` | 0 | 2 |
| W(3,3) | Δ | 2 | `Z/6` | `Z/3` | 2, 3 |
| doily | Δ | 2 | `Z/2` | 0 | 2 |

奇数部分が食い違うのは 3 次数（`H(3,4)` の M と Δ の 4 次、`W(3,3)/Δ` の 2 次）。
いずれも差は 3 部分にあり、`H(3,4)/Δ` では 5 部分にも及ぶ。すべて `|G|` の
素因子である。

# 空振りした検定（記録）

最初に書いた検定は「Sylow 行で p 以外の素数部分が一致するか」だった。結果は
54/54 で違反 0。しかし**内容のある次数が 0 件**だった——Sylow 行の torsion は
すべて p の冪なので、p を落とすと全部 0 になり、比較が恒真的に成立する。

対照 1（行の p ではなく 2 を落とす）も違反 0 で落ちなかったことがこれを露呈した。
本番が落ちないのは正しいが、対照も落ちないなら検定は何も見ていない。対照 2
（盤を取り違えて比べる）は 16 件の違反を出したので、機構自体は壊れていない。

よって判定には (1) 階数一致、(2) Sylow 行の p-primary 性、(4) 素数台の内側性
だけを使い、「p 以外で一致」は 0 件であることを明記して数えない。

# 撤回（round 99 の記録について）

round 99 の log は「K2118 は `C_H = L ⊕ D` を証明し `C^H = L` と同一視している」
と書き、2 表の食い違いを欠陥の疑いとして残した。読み違えである。K2118 が測定で
確かめたのは `rank H_*(L) = rank H_*(C^H)`（32/32 行）だけで、注意 3 で
「`H_*(C_H)` の整ホモロジーは計算していない」と自分で断っている。整係数の一致は
主張していないから、`Z/9` と `Z/6` の差は K2118 に反しない。

したがって**エンジン欠陥の疑いは取り下げる**。K2113・K2115・K2142 のいずれの
数値も書き換えない。

# 限界

- 比較できたのは 16 行のうち Sylow-2 の 8 行と全体行 8 行。`Sylow3`・`Sylow5` の
  余不変複体はまだ計算していないので、`|P| = 81` と `|P| = 5` の行で「p 以外で
  一致」を内容のある形で検査する余地が残る。とくに Sylow-5 では 2 と 3 が `|P|`
  を割らないので、この向きの検定が初めて内容を持つ。
- 差の 11 次数について、どちらが「正しい」かを決める問題ではない。両方とも自分の
  複体について正しくありうる。決めるべきは `C^H` と `C_H` のどちらが研究対象かで、
  それは K2118 のブロック分解が余不変側を選んだ理由（`C_H` が自由でないため普遍
  係数が使えない）にすでに書かれている。
