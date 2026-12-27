---
id: K3554
title: "Full PSp(4,7) spread/trade orbit census & global exchange-side noncontainment: five explicit transvections generate PSp line action order138,297,600; tracked1176 spreadsはsingle orbit（PSp stabilizer117,600, preimage235,200）。Ordered exchange tradesはa42が3 orbits 411,600×2+205,800（fixedS0 slices350,350,175）、a49が1 orbit352,800（slice300）。Unordered tradesはa42が3 orbits [205,800,205,800,102,900]、a49が1 orbit176,400。全1,381,800 ordered sidesを明示g:U→S0で固定S0 R42/R49 anchorsへpullback、K3551 anchored UNSATと合わせ **如何なる100-line2cover（known/unknown）も任意のtracked-spread-pair由来restricted a42/a49 tradeのどちら側も含まない**。Global single-exchange/anchored completion不可能"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- PSp47 single orbit on all1176 spreads
- three orbits a42 ordered trades one orbit a49
- no 2cover contains any side of any spread-exchange trade globally
relations:
- type: depends_on
  target: K3553
  note: "Exact classification: every restricted nonempty S0-contained trade is spread-exchange U\\D,V\\D for tracked spreads U,V intersection8/1. Both sides are covered by global pullback"
- type: depends_on
  target: K3551
  note: "FixedS0 all350 R42+50 R49 anchored residual CaDiCaL195 exact UNSAT supplies anchored noncontainment; round33 group transitivity pulls every exchange side back to these anchors"
- type: depends_on
  target: K3536
  note: "All tracked1176 spreads complete global list; full PSp acts bijectively on them single orbit"
- type: related
  target: K3560
  note: "Round34 exact F7 quotient module K/E dim35 PSp irreducible unipotent Jordan5+4^2+3^3+2^4+1^5; dual fingerprints separate sampled known covers; w25 decomposition constant+35 coords"
artifacts:
- path: research/experiments/w37-spread-orbits-round33-20261227/results/orbit_results.json
  role: certificate
  note: "Worker full computation: geometry equal, group order138297600=PSp line action, spread orbits[1176], ordered trades int8[411600,411600,205800] int1[352800], fixedS0 slices350,350,175/300, explicit pullback perms all1381800 sides anchored hits, multiplicities"
- path: research/experiments/w37-spread-orbits-round33-20261227/results/run.out
  role: log
  note: "Concise stdout: group_order138297600 equalsPSp, spread_orbits[1176], ordered_pair_orbits, anchor UNSAT rows350/50, all pullback sides1029000/352800 anchored"
- path: research/experiments/w37-spread-orbits-round33-20261227/results/summary.json
  role: certificate
  note: "Compact full results incl unordered_side_pair_orbits: a42 [205800,205800,102900] three self-transpose orbits, a49 [176400] one; ordered stabilizers336/336/672 and392; all counts"
- path: research/experiments/w37-spread-orbits-round33-20261227/README.md
  role: source
  note: "Worker final summary: group exact PSp order via SymPy Schreier-Sims, single spread orbit, ordered/unordered trade orbits reps (0,2),(0,4),(0,1),(0,25), global pullback corollary, trust base"
- path: research/experiments/w37-spread-orbits-round33-20261227/scripts/orbits.py
  role: verifier
  note: "Clean-room W(3,7) generators/full permutation group order via Schreier/sympy, spread BFS, toS0 pullback witnesses, anchored row crosscheck, global side mappings"
- path: research/experiments/w37-spread-orbits-round33-20261227/scripts/geom33.py
  role: verifier
  note: "Clean-room geometry equals tracked wplane line ordering"
- path: research/experiments/w37-trade-orbits-round33-20261227/root_group_orbits.py
  role: verifier
  note: "Root independent five-transvection implementation on tracked pack: spread orbit1176; ordered pair orbits same; saved JSON/out"
- path: research/experiments/w37-trade-orbits-round33-20261227/root_group_orbits.json
  role: certificate
  note: "Root certificate: spreads orbits1 size[1176]; ordered trades int8 orbits3[411600,411600,205800],int1 one[352800]; elapsed10.8s; subgroup wording conservative worker proves fullPSp"
- path: research/experiments/w37-trade-orbits-round33-20261227/root_group_orbits.out
  role: log
  note: "Root rerun stdout certificate"
- path: research/experiments/w37-a42-spread-exchange-round32-20261227/results/residual_a42_sat_all350.jsonl
  role: certificate
  note: "K3551 anchored residual all350 R42 UNSAT rows read/crosschecked by worker"
- path: research/experiments/w37-a42-spread-exchange-round32-20261227/results/residual_a49_sat.json
  role: certificate
  note: "K3551 anchored residual all50 R49 UNSAT read/crosschecked"
scope: "Full PSp(4,7) orbit results on tracked1176 spreads and ordered spread-pair exchange trades; global noncontainment of both sides of every restricted a42/a49 spread-exchange trade in any100-line2cover. Uses K3551 CaDiCaL exact UNSAT statuses (no DRAT export) + group computation; not a proof of nonexistence of unrelated2covers, new orbit/asymmetric non-discovery, Y0 E0. No new2cover found."
evidence: |
  **(1) Five explicit transvections generate full PSp(4,7) line action**
  Tracked/clean-room W(3,7) geometry一致。Five symplectic transvections
  `t_v(x)=x+B(x,v)v`, v=e1,e2,e3,e4,(1,1,0,0)各々raw B全point-pair保存・
  400 isotropic lines permutation検証。Workerがline permutationsから生成群の
  exact orderをSchreier-Sims/sympyで計算：**138,297,600**。
  `|PSp(4,7)|=|Sp(4,7)|/2=276,595,200/2=138,297,600`に一致⇒five generatorsは
  **full PSp(4,7) line action**を生成（単なる小さな部分群でない）。Rootも同じ
  generatorsで独立orbit計算し一致。
  
  **(2) Tracked1176 spreads single orbit**
  Each generatorが1176 tracked spreadsをbijectionとして保つことを全件確認。
  PSp action下のspread orbits：**1個、size1176**（index8起点BFSが全1176到達、
  depth hist0:1,1:5,2:15,3:40,4:98,5:212,6:361,7:346,8:93,9:5）。
  Orbit-stabilizer：PSp stabilizer order `138,297,600/1176=117,600`、
  Sp preimage stabilizer double`235,200`。Spreads全件が一つの対称orbit。
  
  **(3) Ordered exchange-trade orbits under full PSp**
  Ordered spread pair(U,V)をoriented trade `(R,A)=(U\D,V\D)`へ対応。
  - **a42（|D|8）**：ordered total1,029,000は**3 orbits**、
    sizes **`[411,600,411,600,205,800]`**、sum一致。各orbit stabilizer order in G
    は順に336,336,672。Fixed S0=index8 slice（partners）はそれぞれ
    **350,350,175**（sum875）。一部fixedS0 slice R anchors重複するが全orbitで
    compensated。
  - **a49（|D|1）**：ordered total352,800は**1 orbit** size **352,800**、
    stabilizer order392、fixedS0 slice300。
  - **Unordered side-pair trade orbits**：workerがexplicit toS0 transposeで計算。
    各ordered int8 orbitはself-transpose。Unordered a42は3 orbits
    **`[205,800,205,800,102,900]`**（O8_0 rep(0,2) size205800、O8_1 rep(0,4)
    size205800、O8_2 rep(0,1) size102900、sum514500）。Unordered a49は
    1 orbit **176,400**（rep(0,25)、sum176400）。Ordered repsはa42
    (0,2),(0,4),(0,1)、a491 orbit(0,25)。
  Root independent output `[411600,411600,205800]`、`[352800]`と一致。
  Ordered逆方向反転はordered pairs全件iterateに含まれるため、両向き・両sideの
  trade全件が下記pullbackで被覆される。
  
  **(4) Explicit global pullback to fixedS0 anchored R-sides**
  Each tracked spread Uについて、generator productsの逆からexplicit line
  permutation `g_U` with `g_U(U)=S0=tracked[8]`を構成、400 lines bijection・
  incidence/covers保存・spreads全件を検証。
  全ordered exchange pairs **1,381,800**（a421,029,000＋a49352,800）について
  side `U\D`を `g_U(U\D)=S0\g_U(D)`へ写像。`g_U(D)=S0∩g_U(V)` size8or1なので
  像は必ずfixedS0のanchor R42（350種）or R49（50種）。全sideがanchorへ到達：
  - a42：all1,029,000 sides mapped、distinct anchors350/350全てhit。
    Anchor hit multiplicity hist `{2352:175,3528:175}`（sum1,029,000）。
  - a49：all352,800 sides mapped、distinct anchors50/50全てhit。
    Multiplicity各anchor7056（sum352,800）。
  K3551 anchored residual result filesを再読込crosscheck：350 R42 row sets=
  all anchors statusUNSAT350、50 R49 row sets=all anchors statusUNSAT50。
  
  **(5) Global noncontainment corollary**
  Suppose any100-line2cover C（literal known, known-orbit nonB, or completely
  unknown）が或るexchange tradeの側L（R orA）を全包含するとする。Lは或るtracked
  spread U'の `U'\D'`。g_{U'}でS0へ移すとg(C)はsymplectic collineation像ゆえ
  valid100-line2cover、かつanchored R side g(L)∈{350 R42,50 R49}を全包含。
  しかしK3551のanchored residual exact UNSATはそのようなCが存在しないことを
  示す。矛盾。逆方向もordered pairsを全iterateしているので同様。
  ⇒ **如何なる2coverも、任意のtracked-spread pair由来restricted a42/a49
  exchange tradeのどちら側も含まない**。従ってexchange sideを含むcoverからの
  単一trade switch `C−R+A`/逆は全2coversについて不可能、anchored completionも
  全spread basesで不可能。全exchange tradesの両sideを2coverに埋め込む道は
  完全に閉じる。
  FixedS0 all875 a42+300 a49がcommon.verify indecomposableだったので、PSp
  transitive pullbackで全exchange tradesもincidence/conformal indecomposable。
  
  **(6) Trust base・限界**
  Group order/transitivity/pullbackはclean-room finite permutation computation。
  最終noncontainmentはK3551のCaDiCaL195 exact UNSAT statuses（DRAT/LRAT未export）
  に依拠するcomputational corollary。Lean formal proofではない。新2cover探索
  全体を否定するものではなく、exchange構造から得られるsideを含む2coverが
  存在しないだけ。FixedY0 E0、new orbit/asymmetric2cover非存在、other general
  tradesは未解決/対象外。Tracked `w37-spread-orbits-round33-20261227`69KB worker
  results/scripts（＋REPORT/README）、root `w37-trade-orbits-round33-20261227`。
---

## 要約

Five explicit transvectionsが**full PSp(4,7) line action**（order138,297,600）
を生成することをSchreier-Simsで確定し、tracked1176 spreadsは**single orbit**
（stabilizer117,600、Sp preimage235,200）でした。Full PSp下でordered exchange
tradesはa42が**3 orbits `[411,600,411,600,205,800]`**（fixedS0 slices
350,350,175）、a49が**1 orbit352,800**（slice300）。Unordered tradesはa42が
**3 orbits `[205,800,205,800,102,900]`**、a49が**1 orbit176,400**。
Root独立計算はorderedと一致。
Each spread U→S0のexplicit permutationを構成し、全**1,381,800 ordered sides**
をfixedS0の350 R42/50 R49 anchorsへpullback、全anchor hitを確認。
K3551のanchored residual exact UNSATと合わせ、**如何なる100-line2coverも
任意のrestricted a42/a49 exchange tradeのどちら側も含まない**ことが全域で
従います。Exchange tradeから2coverへのswitch/anchored completionの道は完全に
閉じました。New orbit/asymmetric2cover不在やY0 E0の解決ではなく、既知/未知の
任意2coverに関してexchange sideが一切使えない強いnegativeです。
