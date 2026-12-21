---
id: K1739
title: "軌道商の厳密列挙器: g 不変な 3-ovoid は点軌道の合併なので 0/1 系になり、直線軌道あたり 1 本の等式で足りる。W(3,3) の 432 個の 2-ovoid を再現する較正と、位数 5 の 3-cover を実際に発見する直線側の正の対照を持ち、W(3,7) の位数 5 の類（5531904 元）と (2,2) の類 8（50400 元）を全数探索で排除した。C 実装 quotient_search が同じ木を 10^5 ノード/秒で走り、最後まで残っていた位数 3 の類 2（p3_01）を 1523683 ノードで完走して解 0、あわせて 12 代表元すべてを 1 つの表にまとめた（K1741）"
kind: verification
status: verified
topics: [geometry, search-methods, verification]
aliases:
- a g-invariant m-ovoid of W(3,q) is exactly a union of point orbits meeting every line orbit in m points
- the order-5 class of Sp(4,7) admits no invariant 3-ovoid by exhaustive quotient search
- the (2,2) class of 50400 elements of Sp(4,7) admits no invariant 3-ovoid by exhaustive quotient search
- the orbit quotient reproduces the 432 two-ovoids of W(3,3)
- the same enumerator finds the order-5 invariant 3-cover of W(3,7)
relations:
- type: depends_on
  target: K1735
  note: "どの代表元がどの類かを与え、類サイズで重み付けするのに使う。類 3 が位数 5、類 8 が (2,2) の 50400 元。"
- type: extends
  target: K1736
  note: "K1736 の補題が空になるセル（位数 5 の類、固定直線が全点固定の (2,1,1) 2 類、(2,2) の類 8）のうち、位数 5 の類と類 8 を本項が全数探索で排除する。(2,1,1) 2 類は K1738 が証明で排除するので、本項では扱わない。"
- type: related
  target: K1716
  note: "K1716 の enumerate_exact.py は点を直接変数にする最下行優先の全数列挙で、q=3 の 0/432/0 と q=5 の直線側 m=1 の 300 を出したが q=5 の m=3 は 40000001 ノードで打ち切った。本項は群で割ってから解くので、同じ W(3,7) の問題が 64〜130 変数の 0/1 系になる。較正で 432 を再現することは K1716 の独立実装との一致でもある"
- type: related
  target: K1734
  note: "K1734 は直線側で位数 3・5 の類に不変 3-cover を構成した。本項の直線側モデルは同じ位数 5 の類で 1 個を独立に再発見し、150 本が各点をちょうど 3 回覆うことを全 400 点で検査する。これが「この列挙器は解があるとき解を返す」ことの対照になっている"
- type: related
  target: K1741
  note: "本項の系と C 実装で、最後まで残っていた位数 3 の類 2（p3_01）を含む 9 類すべてが排除された。K1741 がその表と、そこから出る安定化群自明の結論をまとめている"
- type: related
  target: K1717
  note: "K1717 は MIP の実行時間を延ばしても q=7 の m=3 に届かないことを示した。本項は時間ではなく変数を減らす方向で同じセルを決着させた（位数 5 の類と類 8）。"
artifacts:
- path: research/experiments/w37-quotient-exact-20261206/quotient.py
  role: solver
  note: "軌道商の 0/1 系を作り、単位伝播（残需要 0 なら残りの軌道を 0、残需要が残り重みの和に等しければ 1）と、完了数の最も少ない等式での分岐で全数探索する。完了数は部分和 DP で数える。較正・点側・直線側・固定直線補題の前処理をすべて同じ実装で行う。--side lines は変数を直線軌道に取り、m-cover を探す（K1733 の双対により Q(4,q) の m-ovoid に対応する）"
- path: research/experiments/w37-quotient-exact-20261206/output/quotient_calibrate.json
  role: data
  note: "W(3,3)・恒等元・m=2 の較正。40 点軌道・40 直線軌道・|S|=20 の系で 805 ノード、解 432 個、すべて |S|=20 かつ全 40 直線で 3 点（m=2 なので 2 点）と一致。K1716 の記録 432 と一致する"
- path: research/experiments/w37-quotient-exact-20261206/output/quotient_runs_p5_02_points.json
  role: data
  note: "位数 5 の類の点側。80 個の点軌道（すべてサイズ 5）、80 個の直線軌道、|S|=150、81 本の等式。27519 ノードで完走し解 0。固定直線が 0 本なので K1736 の補題は空で、前処理による除去もない"
- path: research/experiments/w37-quotient-exact-20261206/output/quotient_runs_q7_22a_points.json
  role: data
  note: "(2,2) の類 8 の点側。64 個の点軌道（8 個の固定点 + サイズ 7 が 56 個）、58 個の直線軌道、|S|=150。3817 ノードで完走し解 0"
- path: research/experiments/w37-quotient-exact-20261206/output/quotient_runs_p5_02_lines.json
  role: certificate
  note: "正の対照。同じ位数 5 の類を直線側で解くと 600 ノードで解が 1 個見つかり、150 本の直線が 400 点すべてをちょうど 3 回覆うことを検査して bad_points=0。K1734 が構成した不変 3-cover の独立再発見"
- path: research/experiments/w37-quotient-exact-20261206/output/quotient_runs_p3_01_lines.json
  role: data
  note: "位数 3 の類 2 の直線側。49 ノードで完走し解 0。直線側で解を持つのは類 1（p3_00）だけで、そちらの直線側探索は完走していない"
- path: research/experiments/w37-quotient-exact-20261206/quotient_search.c
  role: solver
  note: "同じ 0/1 系を全数探索する C 実装。方程式は sum_i w_i x_i = rhs で重みは一般（1 や 3 を仮定しない）。単位伝播 + 完了数最小の等式での分岐、ノード上限・時間上限と capped フラグ。--heur/--branch/--varpick/--nu で探索順を変えられるので、分枝順に依らないことを検査できる"
- path: research/experiments/w37-quotient-exact-20261206/dump_system.py
  role: source
  note: "model_for を呼んで系をテキストに落とす。幾何を C 側で再実装しないための境界で、dump_matches_model で Python 側の系と一致することを検査する"
- path: research/experiments/w37-quotient-exact-20261206/census_all.py
  role: source
  note: "9 類 12 代表元を回して較正（432）と正の対照（p5_02 直線側が非零）を同時に検査し、解が 0 でないセルや capped のセルがあれば例外で止まる"
- path: research/experiments/w37-quotient-exact-20261206/output/census_prime_order.json
  role: data
  note: "12 代表元の status/solutions/nodes/capped と 2 個の対照。all_excluded=true, calibration_ok=true, positive_control_ok=true"
---

本項は当初 K1737 として push したが、別レーンの K1737（six-row non-tangent family census）と番号が衝突したため K1739 に再採番した。K1736 と K1738 からの参照も K1739 に更新してある。

## モデル

`g` を `W(3,q)` の automorphism、`S` を `g` 不変な m-ovoid とする。`S` が `<g>` 軌道の合併であることと、`g` が直線を直線に移すことから、`S` は次の 0/1 系の解と 1 対 1 に対応する。

```
sum_{点軌道 O} |O| x_O = m * (点数) / (q+1)              (サイズ)
sum_{点軌道 O} w(l, O) x_O = m    （各直線軌道 l の代表直線について）
```

`w(l, O)` は代表直線 `l` の点のうち `O` に入るものの個数。直線の条件は軌道ごとに 1 本の代表で足りる。

## 較正

`W(3,3)`、`g = 恒等元`、`m = 2` で解くと `805` ノードで解 `432` 個。すべて `|S| = 20` で、40 本すべての直線とちょうど 2 点で交わる。K1716 が別実装（点を直接変数にする最下行優先の全数列挙）で出した 432 と一致する。

## W(3,7) の結果

| セル | 類 | 元数 | 点軌道 | 直線軌道 | ノード | 解 |
|---|---|---|---|---|---|---|
| p5_02 | 3 | 5531904 | 80 | 80 | 27519 | 0 |
| q7_22a | 8 | 50400 | 64 | 58 | 3817 | 0 |

どちらも `capped=False`（打ち切りなし）で探索木を使い切っている。したがって「解 0」は浮動小数点ソルバの判定ではなく、商空間上の全数証明である。

位数 5 の類には固定点も固定直線もないので K1736 の補題は空であり、この 2 セルは補題では落ちない。本項の探索が唯一の根拠になる。

## 正の対照

同じ `quotient.py` を `--side lines` で走らせると、変数が直線軌道になり、各点をちょうど m 回覆う直線集合（m-cover）を探す。位数 5 の類で `600` ノード、解 `1` 個。150 本の直線が 400 点すべてをちょうど 3 回覆うことを全点で検査して一致した。K1734 が直線側で構成した不変 3-cover の独立再発見であり、「この実装は解があるときに解を返す」ことの証拠になる。点側で 0 が出るのはモデルが常に infeasible だからではない。

## C 実装による完走

Python 実装は同じ木を sec あたり 500 ノード程度しか進めないので、`p3_01` の 150 万ノードは 1 時間を超える。同じ系を読む C 実装 `quotient_search` を書き（幾何は `dump_system.py` が `model_for` 経由で渡すので、C 側に幾何の再実装はない）、次の表を得た。

| セル | 状態 | 解 | ノード | 時間 |
|---|---|---|---|---|
| `W(3,3)` 恒等・m=2（較正） | exhausted | 432 | 805 | 0.003 s |
| `p3_00` | trivial_fail | 0 | 0 | 0.009 s |
| `p3_01` | exhausted | 0 | 1523683 | 14.9 s |
| `p5_02` 点側 | exhausted | 0 | 27519 | 0.15 s |
| `p5_02` 直線側（正の対照） | exhausted | 140 | 30769 | 0.16 s |
| `q7_22a` | exhausted | 0 | 3817 | 0.01 s |
| `p7_03` = `q7_211a` | exhausted | 0 | 650521 | 2.9 s |
| `q7_211b` | exhausted | 0 | 647347 | 2.9 s |
| `p7_04` = `q7_22b` | exhausted | 0 | 1 | 0.01 s |
| `p7_05` = `q7_4b` | exhausted | 0 | 1 | 0.01 s |
| `q7_4a` | exhausted | 0 | 1 | 0.01 s |

`p5_02` の 27519 と `q7_22a` の 3817、較正の 805 は Python 実装のノード数と完全に一致する。木が同一であることの直接の証拠で、C 移植が別の探索をしていないことの担保になる。直線側の 140 という個数は本項の時点では新しい（K1734 が構成した不変 3-cover を 1 個だけ確認していた）。

`p7_04`・`p7_05`・`q7_4a` が 1 ノードで終わるのは、固定直線上に 3 個未満しか固定点がないためで、系に `7 x_0 + x_1 = 3` のような単独で不可能な等式が入る。これは K1736 の補題の「許される `f_S` が無い」分岐にあたる。

あわせて `fixed_line_forcing` の不具合を 2 件直した。`poss` が空になる分岐（補題が単独で矛盾を出すセル）で `forced_out` キーを付けずに log に積んでいたため、`model_for` が `KeyError` で落ちていた。`p7_04`、`p7_05`、`q7_22b`、`q7_4a`、`q7_4b` がこれに当たり、いずれも補題で落ちるセルなので、表から静かに抜けていた。

もう 1 件は forcing の条件そのものである。`poss` は許される `f_S` の集合なので、固定点を落としてよいのは `poss == [0]` のときだけ（`f_S = 0` が唯一の可能値）だが、実装は `m not in poss` で判定していた。`f_L >= m` のときは両者が一致するので位数 3・7 のセルでは表に出ないが、`p = 2`, `m = 3`, `f_L = 2` では `poss = [1]` であり、`f_S = 1` を否定して固定点を落とす誤りになる。第 41 巡に外側の対合（K1741）で初めて `p = 2` のセルを通したときに踏んだ。修正後に 9 類の全数表を再実行すると、ノード数が 1523683 / 27519 / 650521 / 647347 / 3817 / 1 / 1 / 1 と 1 つも変わらないので、9 類の結論はこの修正の影響を受けない。

## 限界

- 探索は有限計算による証明（ exhaustion ）であって、数学的な構造理解ではない。なぜ位数 5 の類が 3-ovoid を持てないのかは分かっていない。
- 位数 3 の類 2（`p3_01`）は当初未決だった。固定直線補題の前処理で 10 個の固定点を落とすと 130 変数・145 本の系になり、Python 実装では約 530 ノード/秒（`--node-cap 20000` が 37.9 秒）なので 300 万ノード上限が約 95 分にあたり、方程式の順序を変えた 4 通り（`--shuffle 11, 23, 47, 89`）でも上限に届かなかった。同じ系を C 実装 `quotient_search` で走らせると 1523683 ノード・14.9 秒で完走し、解 0。分枝順を変えた 4 通り（`--heur short --branch var --varpick deg` など）も 1519886〜2733045 ノードでいずれも `exhausted`・解 0 だった。つまり未決の原因は探索空間の大きさではなく実装の速度だった
- 直線側の位数 3 の類 1 も完走していない。直線側には解が存在するので、完走させると非零の個数が出るはずで、まだ数えていない。
- モデルの正しさは「軌道の合併 ↔ 0/1 解」の 1 対 1 に依存する。入射の向きを間違えると気づきにくい（第 37 巡に点側と直線側の写像を取り違えた実例がある）ため、較正と正の対照を必ず通す。
