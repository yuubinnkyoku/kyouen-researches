---
id: K3523
title: "既知Sp orbit全体へclosest-cover component flipを拡張: tracked transvection random productsで明示生成した39,000 known-orbit covers（38,993 nonB-fixed・literal10080外、38,996 distinct）は全件valid。26,000 sampled pairs（random-orbit/known-vs-transport/short-h targeted）すべてall-support・cross-sign両graphでsingle connected component、proper components0・candidate flip0。whole supportは25,997 pairs B-unstableだがflipは既知partnerへ戻るだけ。NonB-fixed known transportsでもincidence component flipから新cover0（bounded samples）"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- 39000 explicit nonBfixed known orbit covers validated
- 26000 known orbit pairs all single connected component no proper flip
- full known orbit closest-cover component flip sampled negative
relations:
- type: depends_on
  target: K3522
  note: "K3522はliteral Bfixed10080全50.8M pairsのexhaustive negative。本項はその外側の非B-fixed known-orbit transportsへclosest-cover flipを拡張したbounded sample。39000 explicit known-orbit covers追加検証"
- type: related
  target: K3481
  note: "B-minus候補k82がknown1428 transportと判明したのと同じ既知orbitの豊富なnonBfixed transports。Known orbit外新候補ではない"
- type: related
  target: K3458
  note: "新規explicit known-orbit transports39,000件（38,993 nonBfixed literal外）を独立検証。固定B非Bfixedは新orbit証拠でないことを大規模明示例で補強。Neworbit/asymmetric候補は依然0"
- type: related
  target: K3517
  note: "Trade capstoneとは独立な2cover探索のbounded negative。New2cover非存在/非対称非存在の証明ではない"
artifacts:
- path: research/experiments/w37-orbit-flips-round27-20261227/out/gen_summary_main.json
  role: certificate
  note: "39000 orbit covers=20000A+10000B+6000C+3000D, unique38996, all_size100/loads2 true, Bfixed7/nonBfixed38993,literalknown7/outside38993, elapsed38.7s seed270127"
- path: research/experiments/w37-orbit-flips-round27-20261227/out/aggregates_main.txt
  role: certificate
  note: "26000 pairs A10000/B10000/Csame1500/Cdiff1500/Dsame1500/Ddiff1500: 全scheme nc1, cross_equal, proper_components0, candidate flips0; whole_nonstable25997/stable3; overlap/support hist"
- path: research/experiments/w37-orbit-flips-round27-20261227/out/candidates_main.tsv
  role: log
  note: "headerのみ=候補flip0。pilot candidates.tsvも0"
- path: research/experiments/w37-orbit-flips-round27-20261227/out/pair_summary_main.tsv
  role: data
  note: "26,000 pairごとの overlap/component/B-stability/candidate counts"
- path: research/experiments/w37-orbit-flips-round27-20261227/out/orbit_covers_main_validation.tsv
  role: certificate
  note: "39,000 covers全件sizes100/loads2/Bfixed/census validation"
- path: research/experiments/w37-orbit-flips-round27-20261227/out/asset_check.json
  role: certificate
  note: "tracked known10080/known1428 subset/transvection2400 table SHA864964…/permutation,symplectic,H preservation checks"
- path: research/experiments/w37-orbit-flips-round27-20261227/out/aggregates_pilot.txt
  role: log
  note: "先行pilot900 covers/600 pairsも全nc1・candidate0"
- path: research/experiments/w37-orbit-flips-round27-20261227/src/gen_covers.py
  role: solver
  note: "random transvection products20..100でknown orbit covers生成、targeted短h pairs scheme C/D"
- path: research/experiments/w37-orbit-flips-round27-20261227/src/flip_scan.c
  role: verifier
  note: "signed difference component scanner under all-support/cross-sign both, B-stability, candidate flip validation、C++ scan1.95秒"
- path: research/experiments/w37-orbit-flips-round27-20261227/README.md
  role: source
  note: "最終要約・独立Python検証・scope（bounded sampled pairs、conformal subtrades除外せず）"
- path: research/experiments/w37-orbit-flips-round27-20261227/out/verify_summary.json
  role: certificate
  note: "独立Python integer-bitsetが全39000 covers再load検証・全26000 pairs両component graph・signed balance・flip identity・C TSV全field一致 ALL PASS、elapsed36.46秒"
- path: research/experiments/w37-orbit-flips-round27-20261227/src/verify.py
  role: verifier
  note: "独立Python検証実装。nc_all_hist{1:26000}, cross_equal26000, whole_Bstable3, proper0, candidates0"
scope: "既知Sp orbitの明示valid covers（Bfixed10080からtracked transvection random productsで移送）39,000件と、そのうち26,000 sampled pairsのincidence-component差分解のみ。Full known orbit全pairのexhaustive censusではなく、candidate0はcomponent flip方式に関するbounded negative。Connected difference内の任意conformal sub-trade、全known transports、orbit外cover非存在は意味しない。ExplicitのnonB-fixed known transports検証自体は各cover独立loads確認済み。新orbit/非対称2cover非存在の証明ではない。"
evidence: |
  **(1) 39,000 explicit known-orbit coversの生成・独立validation**
  Round26のexhaustive closest-flip negative（K3522）はliteral B-fixed10080のみ対象。
  Round27は既知Sp orbit全体へ拡張。Tracked known10080 masksの各Kを、
  tracked symplectic transvection表（2400行、SHA864964…）のrandom product
  g（20..100個）で移送しs=g(K)を明示生成。A10000,B10000,C3000,D3000
  合計 **39,000 covers、distinct38,996**。
  - 全件size100、400点loadsすべて2（loads_hist`{2:15,600,000}`=39,000×400）、
    distinct/valid検証TSV保持。A/B/C/D各role列挙。
  - **38,993 coversがnon-B-fixedかつliteral known10080外**、7件は偶然B-fixed
    （すなわちliteral既知10080内、A4/B1/D2）。B-fixedでないこと自体は
    known orbit外の証拠でないことを、既知orbitの明示移送体39,000件が示す。
  - Tracked known1428 subset、transvection table SHA一致・全行symplectic/H保存、
    asset_check JSON保存。
  
  **(2) 26,000 sampled pairsのcomponent census**
  Pair scheme:
  ```
    scheme     pairs  内容
    A          10000  independent random-orbit pairs（random g1K1, g2K2）
    B          10000  literal B-fixed K vs random gK
    C_same      1500  shared random gで移送した2 covers（短い差h）
    C_diff      1500  shared g + short h1..6違い
    D_same      1500  literal K vs short hK
    D_diff      1500  literal K vs short hK（diff）
  ```
  C++ `flip_scan.c`が各pairのsigned difference d=t−s support componentsを
  all-support adjacencyとcross-sign-only adjacency両方で全数調べ、B-stability、
  flip後loadsを検証。Wall scan **1.95秒**（main）。
  ```
    結果（pilot600 pairsも同一傾向）
    pairs scanned                 26,000
    nc_hist                       1:26,000  (全pair単一connected component)
    cross_equal / cross_unequal  26,000 / 0
    empty_diff                    0
    whole_Bstable                 3  （両cover偶然B-fixedのpair）
    whole_nonstable               25,997
    proper components             0
    candidates emitted/valid      0 / 0
    invalid candidates            0
    walk-resistant candidates     N/A（候補なし、spwalk未起動）
  ```
  All-support/cross-sign両graphとも全26,000 pairs single connected entire support。
  Overlap範囲A8..51、B7..48、C6..46、D8..50。Support sizes A98..184、B104..186、
  C_same112..188、C_diff108..182、D_same100..184、D_diff100..182。
  Whole supportは非B-fixed known transports間で25,997 pairs B-unstableだが、
  唯一のcomponent=whole supportをflipすると既知partner t/sに戻るだけ。
  Proper componentがないので非B-stable partial flip候補は0。
  
  **(3) 独立Python検証・限界**
  WorkerはC++ scanとは別にPython integer bitsetで**全39,000 covers・全26,000 pairs**
  を再検証（36.46秒）：Nから点load再計算、B-fixedness、literal membership、
  all-support/cross-sign両component graph、各componentのsigned balance、
  whole-difference flip identity、C pair_summary全field一致を確認。**ALL PASS**。
  - これは **sampled26,000 pairs**のstrong negativeであり、full known orbit
    （数百万オーダー）の全pair exhaustiveではない。Pilot600 pairs＋main26,000。
  - Connected signed difference内の任意conformal sub-tradeは排除しない。
  - 新orbit/非対称2cover非存在、他trade family/m4 covers非存在を意味しない。
  - K3522のliteral Bfixed10080 exhaustive negativeを、nonB-fixed known
    transportsのsampleへ拡張し、component flip方向から新coverは得られなかった。
  - Tracked `w37-orbit-flips-round27-20261227` source/gen/scan/logs/results。
---

## 要約

既知Sp orbitのnon-B-fixed transportsへRound26 closest-cover flipsを拡張しました。
Tracked transvection random productsで**39,000 explicit known-orbit covers**
（38,996 distinct、全件valid、うち**38,993がnon-B-fixed・literal10080外**）を
生成し、**26,000 pairs**をall-support/cross-sign両component定義で検査。
全pairがsingle connected component（nc=1）、proper components0、候補flip0、
invalid0でした。Whole supportは25,997 pairsでB-unstableですが、flipすると
既知partnerへ戻るだけです。Pilot600 pairsも同じ。独立Python検証は全件ALL PASS。
Bounded sampleでcomponent flipからの新cover0であり、full orbit非網羅・
conformal sub-trades非排除・新orbit非存在の証明ではありません。
