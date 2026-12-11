---
id: K2118
title: "余不変複体のブロック分解 — 死んだ軌道は部分複体を作り、生存軌道は自由な商複体になる。死→生ブロックは Z/2 → Z の準同型だから恒等的に 0 で、階数対称はこの商複体についての定理になる"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- "the dead -> live block of the coinvariant differential vanishes identically, so D is a subcomplex and L = C_H / D is a free quotient complex"
- "a homomorphism Z/2 -> Z is zero, and that single fact is why the coinvariant complex is block triangular"
- "d^2 = 0 on C_H is the three relations A^2 = 0, E^2 = 0 and E B + B A = 0, the last saying B: L -> D[-1] is a chain map"
- "rank H_k(C_H) = rank H_k(L), and any torsion C_H has that L lacks is 2-primary"
- "round 87's nonzero d^2 was a basis-scaling error: orbit-summed columns scale the rows and the columns by different factors"
- "死んだ軌道は部分複体 D を作り生存軌道は自由な商複体 L になる"
- "死→生ブロックは恒等的に 0、理由は Z/2 → Z の準同型が 0 であること"
- "階数対称は L についての定理であり、C_H の余分な torsion は 2 進的"
relations:
- type: depends_on
  target: K2116
  note: "加群構造 A（生存軌道は Z、死んだ軌道は Z/2）と階数対称 B を、複体のブロック分解として述べ直したもの"
- type: refutes
  target: K2117
  note: "round 87 は C_H の微分を d^2 = 0 にできなかった。原因は加群構造ではなく、軌道和で列を作ったときの中間基底の取り違え。本項 D がその特定"
artifacts:
- path: research/experiments/w3q-coinvariant-blocks-20261211/blocks.py
  role: solver
  note: "軌道分割（生成系のみ）・係数伝播による生存判定・不変鎖・A/B/C/E の 4 ブロック・3 関係式・不変複体・F_2 複体。セル模型だけを外部から受け取り、round 84–87 のコードは線形代数にしか使わない"
- path: research/experiments/w3q-coinvariant-blocks-20261211/test_blocks.py
  role: verifier
  note: "32 テスト。掃き出し 2 点の辺（死）・3 点の三角形を 2 点で入れ替え（三角形と短辺が死、長辺 2 本が生）・4 点の四面体（面 3 個のうち 2 個が死）で構造を手計算と照合。関係式が定数 0 でないことは、合成記録を壊して各述語が発火することで示す"
- path: research/experiments/w3q-coinvariant-blocks-20261211/verify.py
  role: verifier
  note: "成果物の再検査。死→生の消滅 32/32、階数対称 32/32、自由複体 L と C^H の普遍係数 32/32 行"
---

# 命題

`H` を有限群、`C` を有限単体的複体の整セル鎖複体とし、符号付き作用
`g∘s = sign(g,s)·g s` で `H`-加群とする。`C_H = C ⊗_{ZH} Z` を**余不変複体**、
`C^H = Hom_{ZH}(Z,C)` を**不変複体**という。

各次数で `C_H,k = L_k ⊕ D_k`、`L_k` を生存軌道の自由生成元、`D_k` を死んだ軌道の
`Z/2` 生成元とする。`d_k` のこの分解に関する 4 ブロックを

    d_k = [[ A_k , B_k ],
           [ C_k , E_k ]]

とする（`A_k: L_k → L_{k-1}`、`B_k: L_k → D_{k-1}`、`C_k: D_k → L_{k-1}`、
`E_k: D_k → D_{k-1}`）。

**A（`C = 0`）.** `C_k = 0` がすべての `k` で成り立つ。

*証明.* `C_k` は `Z/2` 加群から自由加群への準同型である。`D_k` の生成元 `[s]` は
`2[s] = 0` をみたすから、その像 `d([s])` も位数 2 を割る。一方 `L_{k-1}` は自由で
torsion を持たないので、位数 2 を割る元は 0 のみ。よって `C_k = 0`。∎

**B（部分複体と商）.** `d(D_k) ⊆ D_{k-1}` だから `D` は部分複体、`L = C_H / D` は
自由な商複体で、短完全列 `0 → D → C_H → L → 0` が存在する。`D` は 2-torsion のみ
から成るので `D ⊗ Q = 0`、したがって

    rank H_k(C_H) = rank H_k(L)、

かつ `H_*(C_H)` が `H_*(L)` に無い torsion を持つならそれは 2 進的である。

**C（3 つの関係式）.** `d^2 = 0` はブロックごとに

    A_{k-1} A_k = 0,   E_{k-1} E_k = 0,   E_{k-1} B_k + B_{k-1} A_k = 0

と同値である（最初は `Z` 上、残り 2 つは `F_2` 上——`Z/2` 加群は剰余しか覚えない）。
第 3 式は `B: L → D[-1]` が鎖写像であることを言う。`C = 0` により `C` を含む 2
ブロックは自動的に消える。よって `C_H` は `(L, D, B)` で完全に決まる。

**D（round 87 の `d^2 ≠ 0` の正体）.** 列を**源軌道全体の和**で作ると
`d([s])` が `|orbit|·d([s])` に置き換わる。これは `d^2 = 0` を保つのは、各行も同じ
因子で割り直すとき——すなわちすべての次数で基底を取り替えるとき——だけである。
round 87 は列だけを割ったので、積が中間軌道の位数を拾い、`H(3,4)/Δ`・Sylow 5 で
`d^2 = 36564` になった。各列を軌道の代表セルで読めば因子は消える。

# 検証

上の A・B・C は抽象的な主張だが、`verify.py` が 32 行（4 盤 × 2 側 ×
`{G, Sylow2, Sylow3, Sylow5}`、死んだ軌道 664 個）で機械的に確認している。

- `C = 0`: 32/32 行、違反 0。
- 階数対称 `rank H_*(C_H) = rank H_*(C^H)`: 32/32 行。
- 3 関係式: 32/32 行。
- 奇位数の行に死んだ軌道: 0/16 行（round 86 の「奇数位数なら死んだ軌道は無い」と一致）。
- 死んだ軌道を群全体の走査で判定し直した行: 26 行、不一致 0。

round 87 が到達できなかったのは、まさに `L` を構成できなかったからである。

# 注意

`C_H` は**自由複体ではない**（`Z/2` 和因子を持つ）。したがって普遍係数公式
`dim_F2 H_k(C;F_2) = rank H_k(C) + t_k + t_{k-1}` は `C_H` には適用できない。実際
`doily/Δ/G` では `t_3 = −1` を強制する。同公式は自由複体 `L` と `C^H` には
32/32 行で成り立つ。この非対称が、計算対象として `C_H` ではなく `L` を選ぶ理由で
ある。
