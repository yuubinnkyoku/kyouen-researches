---
id: K1716
title: "W(3,q) の点側 (m-ovoid) と直線側 (m-cover) を同じ整数計画 Nx = m·1 の別の辺として q=2,3,5 で exact に決めた: 点側は q=3 で m=2 のみ、q=5 で m=2,3,4 のみで、これは BLT §9 の予想 {偶数 m} ∪ {(q+1)/2} と完全一致する。一方で直線側は q=2,3,5 のすべてで非自明な全 m が実現する。q=2 は W(3,2) ≅ Q(4,2) の自己双対により両側が一致し（{1,2}）、対照になる。feasible 判定は座標で検証した witness を持ち、infeasible 判定は既知の定理（Thas の奇数 q 非存在、補集合、K1695 の全数 0）と一致する。付随して、2-cover は (q+1)-正則・三角形なし・二部でない H グラフと同値で二部性は 2 本の互いに素な spread への分解と同値であること、W(3,q) で pairwise に交わる 3 直線は必ず共点であること（q=3,5,7 で全数確認）を与える さらに q=3 では MIP ではなく完全探索で厳密な個数を出し、点側 0/432/0・直線側 36/324/36 (m=1,2,3) を得た（432 は K1695 の個数、36 は spread の全数と一致し、補集合対称で m=1 と m=3 が等しい）。capped なしなので打ち切りなしの厳密値"
kind: computation
status: computed
topics: [geometry, search-methods, verification]
aliases:
- both-sides m-ovoid spectrum of W(3,q) for q = 2, 3, 5
- the point side obeys the Bamberg-Law-Penttila conjecture at q = 3 and q = 5
- the line side is full for every q tested
- q = 2 is the self-dual control where both sides agree
- the two-cover dictionary via an 8-regular triangle-free graph H
- three pairwise meeting isotropic lines are always concurrent
relations:
- type: depends_on
  target: K1692
  note: "直線側の値を Q(4,q) の点側として読むために、双対辞書 m-cover of W(3,q) = m-ovoid of Q(4,q) を使う。この辞書は K1692 が m=3 で実物を両方向に検証している。辞書自体は古典的で本項の新規性ではない"
- type: related
  target: K1695
  note: "K1695 は Sp(4,3) や点側で全数解き、3-ovoid が 0 個・2-ovoid が 432 個と報告した。本項は同じ q=3 を全く別の方法（MIP）で解き、点側 m=3 が infeasible・m=2 が feasible という同じ結論を独立に得た。個数 432 は再現していない（存在・非存在の別のみ）"
- type: related
  target: K1519
  note: "K1519 は一貫する予想の形（点側 = {偶数 m} ∪ {(q+1)/2}）を記録した。本項は q=3,5 でその予想が完全に成立することを exact に示し、q=2,3,5,7 で直線側が全 m になるという対照を与える。予想の証明ではない"
- type: related
  target: K1708
  note: "K1708 は q=7 で 1 つの Singer 部分群に不変な解だけを数えた（点側 1,0,4,0,6,0,4,0,1・直線側 1,1,0,0,12,0,0,1,1、ただし JSON の実値は直線側 m=2 が 0）。本項は q=3,5 で不変性を課さず全解を対象にした点で相補的であり、『対称還元の外側に解がある』ことを q=3,5 で実証する"
- type: related
  target: K1687
  note: "K1687 は Q(4,9) を 4 本の互いに素な spread の合併と補集合で埋めた。本項の H の解析はその方法の限界を説明する: k 本の互いに素な spread の合併は k-cover なので Q(4,q) の k-ovoid を与えるが、H が二部でない 2-cover はこの形に書けない。q=7 の 2-cover (K1717) は実際に非二部である"
- type: related
  target: K1717
  note: "K1717 が q=7 の直線側 m=2,6 をオブジェクトで実現した。本項の法則（直線側は全 m）の q=7 側の根拠がそれである"
artifacts:
- path: research/experiments/w3q-both-sides-spectrum-20261206/spectrum_mip.py
  role: solver
  note: "本体。q を引数に取り、F_q の交代形式から W(3,q) を構成して GQ(q,q) を assert し、transvection 群の軌道が点でも直線でも n/n であることを確認してから x[0]=1 の対称性破りを使う。点側は N（行=直線）、直線側は Nᵀ（行=点）に対して Nx = m·1, x∈{0,1}^n を HiGHS で解く。feasible なら witness を座標から再検証して histogram が {m:n} になることを assert"
- path: research/experiments/w3q-both-sides-spectrum-20261206/gfext.py
  role: solver
  note: "GF(p^m) の表（add/mul/neg/inv）と、その上の W(3,q) 構成。要素は p 進 m 桁を多項式とみなす。__main__ で GF(4)/GF(8)/GF(9) の体公理と W(3,8)=585・W(3,9)=820 の GQ 性を自己検査する"
- path: research/experiments/w3q-both-sides-spectrum-20261206/spectrum_mip_ff.py
  role: solver
  note: "gfext 上で同じ整数計画 Nx = m·1 を回すドライバ。素数冪 q を扱える。symmetry break は transvection 群の推移性を確認した側だけで使う。q=3 で旧実装と同じ結論 (m=1,2 とも optimal) を出し、直線への orbit も 40/40 で一致する"
- path: research/experiments/w3q-both-sides-spectrum-20261206/enumerate_exact.py
  role: solver
  note: "完全探索。状態 = 選んだ対象と各制約の被覆数、次の制約は常に最小添字の未飽和制約なので解は一意な経路で 1 回だけ生成される。点側と直線側は対象と制約を入れ替えた同じ探索。得た解は全数（先頭 2000 件）を座標で再検証"
- path: research/experiments/w3q-both-sides-spectrum-20261206/output/enum_q3.json
  role: data
  note: "q=3 の厳密な個数。点側 0/432/0、直線側 36/324/36 (m=1,2,3)。capped=false、ノード数は最大 67419"
- path: research/experiments/w3q-both-sides-spectrum-20261206/spreads.py
  role: solver
  note: "spread の全数探索。作業点をビットマスクで持ち、未被覆の最小添字点を通る直線だけを分枝するので各 spread は一意な経路で 1 回だけ生成される。得られた spread は全点をちょうど 1 回覆うことを assert。互いに素な組の判定は直線ごとの spread 添字ビットセットで行う"
- path: research/experiments/w3q-both-sides-spectrum-20261206/output/spreads_small_q.json
  role: data
  note: "q=3: 36 spreads, q=5: 300 spreads, どちらも disjoint pair 0、探索は cap に達していない (capped=false)"
- path: research/experiments/w3q-both-sides-spectrum-20261206/output/spectrum_q2.json
  role: data
  note: "q=2 の対照。点側 m=1,2 と直線側 m=1,2 がすべて optimal で 5/10 点・5/10 本。W(3,2) ≅ Q(4,2) の自己双対性から両側一致が必須で、実装の対照になる。n=15"
- path: research/experiments/w3q-both-sides-spectrum-20261206/output/spectrum_q3.json
  role: data
  note: "q=3。点側 m=1 infeasible・m=2 optimal（20 点）・m=3 infeasible、直線側 m=1 optimal（10 本）・m=2 optimal（20 本）・m=3 optimal（30 本）。n=40"
- path: research/experiments/w3q-both-sides-spectrum-20261206/output/spectrum_q5.json
  role: data
  note: "q=5。点側 m=1 infeasible・m=2 optimal（52 点）・m=3 optimal（78 点）・m=4 optimal（104 点）・m=5 infeasible、直線側 m=1..5 すべて optimal（26/52/78/104/130 本）。n=156"
- path: research/experiments/w3q-both-sides-spectrum-20261206/analyse.py
  role: solver
  note: "q=3,5 の全 witness を座標で保存し、2-cover の導出グラフ H（頂点=選んだ直線、辺=点）の正則性・三角形数・二部性・色類が spread かどうかを判定する。H の解析は m=2 のときだけ意味を持つ（m=1 では各点が 1 本しか持たない）ので m≠2 では座標保存のみ"
- path: research/experiments/w3q-both-sides-spectrum-20261206/output/objects_and_structure.json
  role: data
  note: "q=3,5 の全 witness の座標と H の解析。q=3 の 2-cover は H が 20 頂点 4-正則 40 辺 三角形 0 非二部、q=5 は 52 頂点 6-正則 156 辺 三角形 0 非二部。つまりどちらも 2 本の互いに素な spread の和ではない"
- path: research/experiments/w3q-both-sides-spectrum-20261206/split_cover.py
  role: solver
  note: "4-cover の内部に 2-cover があるかを試す。q=5 では 4-cover が 1 個だけ見つかり、それを除いた 2 個目は infeasible（HiGHS 網羅）なので W(3,5) の 4-cover は一意と思われる。その唯一の 4-cover は 2-cover に分割しない"
- path: research/experiments/w3q-both-sides-spectrum-20261206/output/split_cover_q7.json
  role: data
  note: "q=7 の 4-cover 探索。110 秒で timeout し、分解の試行に到達していない（負の結果ではない）"
scope: "q=2,3,5 の非自明な全 m（1 ≤ m ≤ q）と、そこから読める Q(4,q) の点側。**q=7 の点側 m=3,5（Q9.1）は決めていない。**feasible 判定は座標検証済み witness を持つが、infeasible 判定は HiGHS の branch-and-bound 網羅（浮動小数点）であり証明ではない。q=2,3,5 の範囲では全ての infeasible 判定が既知の独立な事実（Thas の奇数 q 非存在定理、補集合対称、K1695 の全数 0）と一致するので校正としては強いが、それを q=7 に外挿はしない。個数・分類・軌道分解は行っていない。"
evidence: |
  **(1) 表**（非自明な m のみ。m=0 は空集合、m=q+1 は全体で常に存在）:

  | q | 点側 (m-ovoid) | 直線側 (m-cover) | n |
  |---|---|---|---|
  | 2 | {1,2} | {1,2} | 15 |
  | 3 | {2} | {1,2,3} | 40 |
  | 5 | {2,3,4} | {1,2,3,4,5} | 156 |

  q=2 で両側が一致するのは `W(3,2) ≅ Q(4,2)` の自己双対性から必須で、実装の
  対照になっている。q=3,5 で両側が食い違うので、少なくとも q ≥ 3 では
  「点側と直線側は別問題」であり、K1663 の非自己双対性の主張と整合する。

  **(2) 校正**: infeasible と出たのは q=3 の点側 m=1,3 と q=5 の点側 m=1,5 だけ。
      m=1 は Thas の定理（奇数 q の W(3,q) に ovoid は無い）、m=q+1 は補集合で
      自明、q=3 の点側 m=3 は K1695 の全数結果（3-ovoid 0 個）と一致する。
      よって全 4 cell が独立に既知の事実と合う。feasible 側はすべて 400 点/400 直線
      相当の全数交点ヒストグラムを座標から再計算して `{m: n}` を確認した。

  **(3) 法則**: 奇数 q について、点側の実現値は BLT §9 の予想
      `{偶数 m} ∪ {(q+1)/2}` と q=3,5 で完全に一致し、直線側は q=2,3,5,7 で
      全 m になる。q=7 の直線側の内訳は m=0,8 が自明、m=1,7 が spread とその補集合
      (K1707, K1708)、m=3,5 が K1692 の 3-cover とその補集合、m=2,6 が K1717。
      双対により直線側は `Q(4,q)` の点側なので、これは `Q(4,3)` と `Q(4,5)` の
      m-ovoid スペクトルが全 m で完成していることも意味する。

  **(4) H の辞書**: 2-cover `Y` に対し、頂点 = `Y` の直線、辺 = 点 とするグラフ H は
      `(q+1)`-正則・単純・三角形なし（各点は `Y` の直線をちょうど 2 本通るので
      3 本が共点することはない）。さらに **H が二部 ⟺ Y が互いに素な 2 本の
      spread の和**。実在の 2-cover は q=3,5,7 いずれも H が非二部。

  **(5) 共点補題**: W(3,q) で pairwise に交わる 3 直線は必ず 1 点で共点。
      直線の交差グラフの三角形を q=3,5,7 で全数調べ（160 / 3120 / 22400 組）、
      3 直線の共通部分がちょうど 1 点でないものは **0 組**だった。

  **(8) q=3 の厳密な個数**: MIP ではなく完全探索（未被覆の最小制約で分枝するので
      各解は一意な経路で 1 回だけ生成される。2026-12-06 の `enumerate_exact.py`）で
      q=3 の全 m を数えた。解は全て座標で再検証した。

      | 側 | m=1 | m=2 | m=3 |
      |---|---|---|---|
      | 点側 (m-ovoid) | 0 | **432** | 0 |
      | 直線側 (m-cover) | **36** | **324** | **36** |

      3 重に整合する: (a) 点側 m=2 の 432 は K1695 が別実装で得た個数と一致、
      (b) 直線側 m=1 の 36 は (7) の spread 全数と一致、(c) q+1=4 なので補集合が
      m ↔ 4−m の全単射を作るから m=1 と m=3 の個数は等しく、実際 36=36。
      さらに同じスクリプトを q=5 の直線側 m=1 に走らせると **300** で、これも
      (7) の q=5 の spread 全数と一致する。よってこの完全探索は q=3 の 432、
      q=3 の 36、q=5 の 300 という 3 つの独立な既知の個数を再現しており、
      個数えの道具としては校正済みである（q=5 の直線側 m≥2 は **40,000,001 ノードで打ち切られ、m=2 は 272 個見つかった時点で
      停止したので 272 は下界であって個数ではない**。m≥3 は走行していない。
      つまりこの完全探索は q=3 の個数えには十分だが q=5 では劣化する
      （272 個 / 4×10⁷ ノード ≒ 147,000 ノード/解）。q=5 の個数は別の方法が必要）。
      この解集合を点への忠実作用の全体 PSp(4,3)（位数 25920）で軌道に分けると、
      **q=5 の点側 m=1 も完全探索で 0**（963,245 ノード、capped=false）。これは
      Thas の非存在定理を q=5 で『個数えとして』網羅確認したもので、MIP の
      infeasible 判定より強い（解を 1 個も作らずに 0 と言っている）。
      spread 36・3-cover 36・2-ovoid 432 は各 1 軌道だが 2-cover 324 個だけが
      162+162 の 2 軌道に分かれ、補集合がその 2 類を入れ替える。詳細は K1731。
      点側も m=1 と m=3 が 0 で揃う。よって **Q(4,3) は ovoid を 36 個、
      2-ovoid を 324 個、3-ovoid を 36 個持つ**（双対）。capped=false、
      探索ノードは最大 67419 なので打ち切りなしの厳密値。

  **(6b) 素数冪への拡張**: 本体の構成は整数 mod q の逆元で点を正規化するので
      **素数 q でしか正しくない**（mod 8 は体ではなく、q=8 を渡すと点が 585 個でなく
      2341 個になって assert が落ちる。q=9 も同様）。これを解くため、GF(p^m) の
      加算・乗算・逆元を前計算した表として実装し（`gfext.py`）、そこで W(3,q) を
      構成し直した。体の公理（全ての非零元が逆元を持つこと）と GQ(q,q) の公理
      （直線あたり q+1 点・点あたり q+1 直線・2 直線は高々 1 点で交わる・
      交わる直線対が n(q+1)q 個）を assert している。
      **検証**: q=3,5,7 で新構成と旧構成が同じ点/直線数を与え、点グラフと
      直線交差グラフのスペクトルが完全一致する（同型不変量なので、体の実装が
      正しければ一致するはず）。これで **W(3,4) 85 点・W(3,8) 585 点・W(3,9) 820 点**
      が構成できる。q=8 は K1688 (even-q) が m=2..7 を未決として残した値であり、
      次に試す価値のある完成予想の検証点である。
      **外部との照合**: 同じドライバを q=4 に走らせると点側も直線側も m=1..4 が
      すべて optimal で、サイズは 17/34/51/68。これは K1688
      (even-q census, 独立実装) が報告した 17/34/51/68/85 と一致する。つまり
      F₄ の実装は他実装と独立に一致しており、自己双対な偶数 q で両側が一致する
      という予言も再現している。
      **q=8 は決まらなかった**: K1688 が m=2..7 を未決として残した q=8 について、
      直線側 m=2 を 1500 秒回したが **timeout**（`spectrum_q8_line_m2.json`、
      585 変数）。

      ```figure
      W(3,8) over GF(2^3): 585 points, 585 lines, GQ verified
      transvection orbits: points 585/585, lines 585/585
      line  m=2: timeout
      ```

      q=7 の m=2 は 256 秒で解けたので、変数が 400→585 に増えただけで
      1500 秒でも足りない。**timeout は存在について何も言わない**（q=7 直線側
      m=3 の負の校正と同じ扱い）。q=8 の m=2..7 は依然として未決である。

  **(7) spread の全数**: W(3,q) の spread（q²+1 本の互いに素な直線で全点を覆う、
      つまり 1-cover）を q=3,5 で全数列挙した。**q=3 は 36 個、q=5 は 300 個**で、
      どの 2 つも互いに素でない（disjoint pair は 0 組）。よって素数 q=3,5 では
      「互いに素な 2 本の spread」構成が使えないことが網羅的に確認できた。
      一方 q=3,5 には 2-cover が存在する（表 (1)）ので、2-cover は spread の合併
      では作れないことが具体的に確定する。q=9=3² で 4 本の互いに素な spread が
      取れる（K1687）のと対照的で、素数性が効いていることが分かる。q=7 の spread
      全数は 400 直線では本項の DFS の範囲外なので何も主張しない。

  **(6) spread との関係**: k 本の互いに素な spread の合併は k-cover なので、双対で
      `Q(4,q)` の k-ovoid になる。K1687 が `Q(4,9)` を 4 本の spread で埋めたのは
      この筋。素数 q=7 では 2 本も取れない（K1692 の記録）ので、この方法では
      m=2,6 に到達できず、(5) の非二部性がその障害を実際に回避していることを示す。
---

## 何をしたか

`W(3,q)` の点側（各直線がちょうど m 点と交わる点集合）と直線側（各点をちょうど m 本
が通る直線集合）は、どちらも同じ接続行列 `N` に対する `N x = m·1, x ∈ {0,1}^n` の
別の辺である。点側は `N`（行=直線）、直線側は `Nᵀ`（行=点）を読む。q を引数にした
実装で q=2,3,5 の非自明な全 m を HiGHS で解き、feasible な cell はすべて witness を
座標から再検証した。

結果、点側は q=3 で `{2}`、q=5 で `{2,3,4}` となり、BLT §9 の予想
`{偶数 m} ∪ {(q+1)/2}` と完全に一致した。直線側は q=2,3,5 のすべてで全 m が実現した。
q=2 は `W(3,2) ≅ Q(4,2)` の自己双対性から両側が一致するはずで、実際に一致した。

## 何が新しいか

q=7 の点側（K1653, K1695, K1708）と Q(4,9)（K1687）は記録があったが、q=2,3,5 の
**両側を同じ実装で exact に決めた表**は無かった。そこから「奇数 q で点側は予想どおり
に絞られ、直線側は全 m になる」という対照が q=3,5 の完全な表として出る。付随して
2-cover の H 辞書（二部性 = 2 本の spread への分解）と共点補題が、`Q(4,9)` を
spread の合併で埋めた K1687 の方法が素数 q でなぜ m=2,6 に届かないかの説明になる。

## 範囲と限界

決めたのは q=2,3,5 であって **q=7 の点側 m=3,5（Q9.1）ではない**。infeasible は
HiGHS の網羅だが浮動小数点であり証明ではない。q=2,3,5 では全ての infeasible が既知の
独立な事実と一致するので校正は強いが、それを q=7 に外挿はしない。個数・分類・
軌道分解は行っていない。
