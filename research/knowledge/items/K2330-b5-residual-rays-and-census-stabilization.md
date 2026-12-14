id: K2330
title: "命題（5・6・7ブロックcensus残差のaffine m-ray構造とcensusの安定化）: Addendum 17が次タスクとして掲げたまま未着手だった「5-block residual list」を初回 family-ize。m≤110・cap 20mのcensus（総26,954状態）のうち家族templateを1つも解かない≥5ブロック状態は 5ブロック8,863 + 6ブロック784 + 7ブロック1（K2312-era family-visibility kitの公開カウントと完全一致・classify()ヒット0）。（1）ray構造: ≥5ブロック残差のcanonical grammar（BFS親木経路）はすべてpush-chain形式（i≤j≤i+2・i広義単調、5ブロック391 + 6ブロック67 + 7ブロック1 = 459 grammar全件で成立）。5ブロック: 391 grammar = 273本のaffine m-ray（状態ブロック端点もincもmの1次式、末尾2点fit→全メンバー検証、8,744メンバー。うち1本はm=11の異常prefixとm=12のmerge holeを伴うquasi-ray: 同grammarのreplayはm=12で4ブロックに縮退、ブロック数はm依存）+ 119個のsporadic（すべてm∈[8,32]）。6ブロック: 67 grammar = 53 ray（770）+ 14 sporadic（m∈[12,24]）。7ブロック: sporadic 1個（m=21・inc=20m丁度のcap frontier状態）。（2）窓外予言の完全一致: m∈[111,130]の≥5ブロックcensus 1,340状態は全て既知grammarでray schemaと厳密一致（新grammar 0・不一致0）、逆方向もray予言1,340件がgrammar replay+censusで全確認。（3）census全体の安定化: m∈[1,1000]のevent profile（canon集合の変化点）は78イベント、最終誕生m=38・最終死亡m=111で[112,1000]はイベント0——**census canon集合はm≥111で定数（207 grammar）**。207 schemaを(111,112)でfitするとm∈[113,1000]の全mでcensus全体（状態+inc）を再現し、サンプルm=2000/5000/10^4/10^5/10^6でも一致。207のinc傾きはすべて≤20（傾き20が63個）。（4）死亡法則: checkableな489個の死亡canon全てがinc形式の傾き>20を持ち、予言死亡点 floor(-b/(a-20))+1 が観測死亡mと一致（違反0）。（5）push-chain族 (0,0),(1,1)^k: 一般スライス（m≠2k）は inc=2(k+1)(m-k)、縮退スライス m=2k は4ブロック状態で inc=2k²+16k・生存はk∈[1,12]（cap条件 2k²+16k≤40k と厳密一致）。k≤9は不滅（傾き≤20）、**k=10（inc=22m-220）のcensus寿命はm=110で尽きる——公開窓境界m=110はまさに最後の有限寿命族の寿命末端**。予想（未証明）: census canon集合は全m≥111で定数。"
kind: proposition
status: computed
date: 2026-12-14
topics: [s0-parabola-moment-curve, residual-census, 5-block-residual, affine-rays, census-stabilization, cap-frontier, push-chain, event-profile]
aliases: [b5-residual-rays, 5block-residual-list, census-event-profile, census-stabilization-111, chain-family-inc-closed-form, death-law]
relations:
  - type: extends
    target: K2310
    note: "Theorem VIS（census=incのsublevel set・minimax閾値r）の視点から、本項の死亡イベントはすべてincがcap 20mを跨ぐr>capイベントとして帰属された（S4死亡法則: inc形式傾き>20・予言死亡点=観測）。m=110で死ぬ(0,0),(1,1)^k k=10の寿命末端が公開窓[1,110]の境界と一致する事実は、K2310のvisibility楕円の有限寿命側の具体例。"
  - type: extends
    target: K2312
    note: "K2312が4ブロックdumpを初回 family-ize したのと同じ位置づけで、未着手だった≥5ブロック残差リスト（8,863+784+1）を初回 family-ize した: 391+67+1 grammarすべてpush-chain形式、326本のaffine ray + 133個の小m sporadic。K2312の公開カウント（8,863/784/1）は本キットが独立再構築で完全再現。"
  - type: extends
    target: K2313
    note: "K2313 anchor-push web（ladder系による浅い残差の組織化）の5/6/7ブロック対応物: ray=文法固定・m掃引の1パラメータ族、schema=ブロック端点のm一次形式。K2313のshell分類と同じ「grammar→affine schema」の手法を≥5ブロックに適用。"
  - type: extends
    target: K2316
    note: "K2316 R1-R6の残差census枠組みの上に: 3ブロック側の会計はK2329でクローズ済み。本項は≥5ブロック側の会計を「全状態がaffine rayまたは小m sporadicに載る（m≤130で完全検証）」とした。真の会計クローズには各rayの普遍到達証明（grammar replayの象徴化）が残る次タスク。"
  - type: related
    target: K2329
    note: "K2329は3ブロック残余67の会計クローズ監査。本項はその外側の≥5ブロック残差を開く。両者合わせてcensusの3+ブロック全領域の構造記述が揃い、207安定schemaの内訳（32 3-block・107 4-block・63 5-block・4 6-block）のうち≥5ブロック63+4の供給源が本項のray群。"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-b5-residual-1126z-20261214/scripts/b5_build.py
    role: verifier
    note: "≥5ブロック残差リスト構築（B5BUILD_OK checks=3）。census総26,954・classify()ヒット0・8,863/784/1がK2312-era公開カウントとMATCH。digest出力。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-b5-residual-1126z-20261214/scripts/b5_rays.py
    role: verifier
    note: "ray構造（B5RAYS_OK checks=326）。5ブロック273 ray（8,744メンバー・quasi 1本はm=11異常prefix+m=12 merge hole開示）+119 sporadic（m∈[8,32]）、6ブロック53 ray+14 sporadic。全ray: m1価・状態+incアフィン（末尾2点fit→全メンバー検証）。459 grammar全件push-chain形式。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-b5-residual-1126z-20261214/scripts/b5_extend.py
    role: verifier
    note: "窓外検証[111,130]（B5EXTEND_OK checks=3）。E1: ray予言1,340件全確認（replayがaffine状態+incを再現・census内・0 fail・0窓外merge hole）。E2: census≥5ブロック1,340状態全て既知grammar・schema厳密一致・新grammar 0。E3: canon集合変化はm=111の1イベントのみ（(0,0),(1,1)^10の死亡）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-b5-residual-1126z-20261214/scripts/b5_stab.py
    role: verifier
    note: "安定化（B5STAB_OK checks=5）。S1: [1,1000]で78イベント・最終誕生m=38・最終死亡m=111・[112,1000]は0イベント。S2: canon集合m∈[111,1000]で定数207。S3: (111,112)fitの207 schemaが[113,1000]全mとサンプルm≤10^6でcensus全体を再現・inc傾きすべて≤20。S4: 死亡法則489件検査・違反0。S5: (0,0),(1,1)^kの2スライス閉形式（一般 2(k+1)(m-k)・m=2k縮退 2k²+16kでk∈[1,12]生存=cap条件）・2,130点replay・違反0・k=10の寿命末端=m=110。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-b5-residual-1126z-20261214/README.md
    role: document
    note: "主張・手法・エピステミック状態（すべてCOMPUTED・全称定理ではない）・分割出力のRECONSTRUCTION手順（rays/stab jsonはparts連結で復元、組み立てhash検証済み）・依存キットpin（0930z q20_extract/anchor_ladders）。"
