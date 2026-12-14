id: K2331
title: "命題（4ブロックleftoverの完全なアフィンm-ray分解）: K2314の4ブロック残差leftover（10,419状態・255正準グループ・m<=110・cap 20m）について、census 26,954・dump 12,978・6族被覆2,559・K2313ラダー点1,500・DZ q=0（376メンバー・可視2）までの全会計をスクラッチ再現（全MATCH）した上で、255グループ＝226 cleanアフィンm-ray＋3 quasi ray（異常prefix 3メンバー）＋0 non-affine複数メンバーグループ＋26 singletonに完全分解されること（rayメンバー10,390・sporadic 29・sporadic m∈[1,36]・ray span内m-holes 3・push-chain形式254/255・違反はgrammar [(0,0),(0,2),(0,3)]のみ）。各clean rayはstate端点・incのm-アフィンスchemaを持ち、末尾2点フィットが全メンバーで厳密に成立する。新事実: (1) DZ q=0（K2328）のcap-20m可視2メンバー（(w,p)=(1,1)@m=2・inc=36、(2,1)@m=5・inc=100）は4ブロックdumpかつleftover内に位置する（K2328/K2329は3ブロック67側の位置のみを確定していた）;(2) 証明済み全族（6ラダー・K2313・DZ q=0）に一切被覆されないleftoverは9,881状態;(3) m=110で生存する83 ray（229 ray中）はm∈[111,115]の全mでcanonが存在し、in-window アフィンスchemaがstate・incとも点毎に厳密一致する（死・不一致0。K2330 R4のm>=111安定化と独立に整合する4ブロック側probeであり、普遍主張ではない）。会計開示: K2313 dump内1,500（P7 MATCH）・6族とのunion 3,095はK2314 T6の3,097と2点差（K2314-README開示済みの両ladder列挙間の差異・両値記録・いずれの主張にも影響なし）。C2のraw 3ブロックno-template残差2,529はresidue-67パイプラインの入力側であり、published 173はL3族被覆減算後。〔2026-12-14 step 2追記〕229 rayはrun-collapse後のpair列で45個の族テンプレートに集約されること（最大テンプレート(0,0),(0,1),(1,1),(2,2)が67 ray・inc傾き8..34・上位8テンプレートで164/229を担当——族化workloadは226個のray毎証明ではなく約45個のテンプレート証明）、inc傾き>20の146 windowed rayが全てK2330 R5のdeath law式 death_m=floor(-b/(a-20))+1 どおりの点で死亡すること（146/146 EXACT・0違反・4ブロックleftover側からの独立交差検証）、m=110生存とimmortal（傾き<=20）の完全二分（生存83 rayは全てimmortal・windowedの110生存は0——C8 probe生存者がちょうどimmortal rayであることの説明）。〔2026-12-14 step 3追記〕44 clean-rayテンプレートのうち可変run countを持つ22テンプレート（single-member 22を除く全て）で、全schema係数（state端点傾き・切片・inc傾き・切片）が可変countの次数<=2多線形閉形式で厳密に表されること（deg2 11・deg2-loo 1・deg2ns 8・lin 2・被覆204/226 clean rayメンバー・no-exact-form 0。例: 67 rayテンプレート(0,0),(0,1),(1,1),(2,2)は可変count (b,d)について inc=(4+2b+2d)m+(-4-2b-6d-2bd-2d^2) が全67メンバーで厳密一致）。可達count集合はアフィン従属（位置1,3,5が常に同値等）のため、fitは整数hull座標系で実行。唯一cascadeに抵抗した9メンバーテンプレート(0,0),(0,1),(1,1),(1,2),(1,1),(1,2),(1,1),(1,2),(1,1),(2,2)はleave-one-outで解決: 1メンバー（可変count全て1）がmerge退化異常（block2 hi端点が通常のf+3でなく1）であり、残り8メンバーはdeg2厳密形式（rank不足だが整合——係数ベクトルは非一意だが8点全て点毎検証済みの有効証明書）。閉形式はcensus可達メンバー（m∈[1,110]＋C8 probe範囲）で検証されたものであり、m・countに関する普遍性は記号grammar-replay証明待ち（K2332のpush-chain普遍証明が同方針の最初の成果）。"
kind: proposition
status: computed
date: 2026-12-14
topics: [s0-parabola-moment-curve, residual-census, affine-m-rays, b4-leftover, dz0-position, census-reproduction, push-chain-grammars]
aliases: [b4-leftover-affine-rays, b4-residual-1145z, leftover-ray-decomposition, dz0-4block-position]
relations:
  - type: extends
    target: K2314
    note: "K2314の4ブロックleftover（10,419状態・255正準グループ）をcensus・dump・6族被覆込みにスクラッチ再現（10,419/255 全MATCH）し、leftover自身をアフィンm-rayに完全分解。K2314のleftover定義が本キットのC2/C3で独立に再構築された。"
  - type: extends
    target: K2313
    note: "anchor-ladder点（S/TL/TR/BJ/BJp/BL）のdump内位置を再現: dump内1,500（P7 MATCH）・leftover内536・6族とのunion 3,095。K2314 T6 union 3,097との2点差（ladder列挙間・開示済み）は本項でも両値記録のまま。"
  - type: extends
    target: K2328
    note: "DZ q=0スライスの4ブロック側の位置づけを確定: 可視2メンバー（(1,1)@m=2・inc=36、(2,1)@m=5・inc=100）は4ブロックdumpかつleftover内。K2329が確定したのは3ブロック67側の位置（0被覆）のみで、4ブロック側は本項が初めて。"
  - type: extends
    target: K2310
    note: "4ブロック残差dump 12,978を10テンプレートsolver（0930z family_visibility・pin済みblob）からスクラッチ再現（12,978 MATCH・per-block no-template profile {2:159, 3:2529, 4:12978, 5:8863, 6:784, 7:1}）。"
  - type: related
    target: K2330
    note: "相補関係: K2330は>=5ブロック側のray構造とm>=111安定化（207 grammar）、本項は4ブロックleftover側（255グループ）。C8 probe（m∈[111,115]で83 ray全てcanon存在・schema厳密一致）はK2330 R3/R4と独立の手法による整合観測。11x11 census全体の構造化は両項で3ブロック（residue-67クローズ）・4ブロック（本項）・>=5ブロック（K2330）の全層が揃った。step 2でK2330 R5のdeath lawが4ブロックleftover側146/146で厳密再現（0違反）し、R4安定化（last death m=111）ともD3の二分が整合——B5法則の独立交差検証。"
  - type: related
    target: K2332
    note: "K2332はpush-chain族(0,0),(1,1)^kの普遍証明（記号grammar-replay）を確立。本項step 3が確定した22テンプレートの閉形式はまさにこの形式の記号証明の直接対象であり、K2332がその最初の実施例。"
  - type: related
    target: K2333
    note: "K2333（1200zキット・第3の独立実装系）が本項steps 1+2を再検証（全会計MATCH・死亡法則146/146含む）し、窓を[111,130]へ延長・4ブロック側安定化onset m=100・107/m会計整合を確定。本項step 3の閉形式はin-window schemaの延長と整合。"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-b4-residual-1145z-20261214/scripts/b4_build.py
    role: verifier
    note: "検証スクリプト（B4BUILD_OK checks=273、2回実行byte-identical、約1.2秒）。C1 census再現・C2 dump再現・C3 6族被覆・C4 K2313位置・C5 DZ q=0位置・C6 ray分解・C7 ヒストグラム・C8 beyond-window probe。依存はpin済みpublished blob（0930z q20_extract/family_visibility、0545z residual_ladders）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-b4-residual-1145z-20261214/README.md
    role: document
    note: "主張・手法（構造化であって被覆証明ではない）・273検査の内訳・2点差開示・再生手順。step 2（D1-D4）・step 3（F1-F3閉形式）追記済み。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-b4-residual-1145z-20261214/output/b4-log.json
    role: output
    note: "機械ログ（67,071 bytes・sha256 c32c178b9cb983110f2c1660a1c3637158d13d8b00aa6074069b35fd7aacb01d）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-b4-residual-1145z-20261214/scripts/b4_families.py
    role: verifier
    note: "step 2検証スクリプト（B4FAM_OK checks=12、2回実行byte-identical）。D1 テンプレートcensus・D2 death law 146/146・D3 二分・D4 sporadic会計。入力はb4-log.json（本キットpin済み）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-b4-residual-1145z-20261214/output/b4fam-log.json
    role: output
    note: "step 2機械ログ（31,395 bytes・sha256 854682ad7921b898b7a580ba67f040bd274ca4daeab8caec509c0738d7cbf542）。テンプレート表（メンバーray・傾き・count set）入り。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-b4-residual-1145z-20261214/MANIFEST-sha256
    role: manifest
    note: "キット7ファイルのsha256と依存pin（0930z q20_extract de8329e2・family_visibility 7dd6ffac、0545z residual_ladders 9ce771f6）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-b4-residual-1145z-20261214/scripts/b4_paramfam.py
    role: verifier
    note: "step 3検証スクリプト（B4FAM3_OK checks=297、2回実行byte-identical）。F1 可変count位置・固定関係・アフィンhull座標、F2 cascade fit（deg2→deg2ns→bilin→lin）＋leave-one-out異常検出、F3 閉形式係数表。入力はb4-log.json（本キットpin済み）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-b4-residual-1145z-20261214/output/b4fam3-log.json
    role: output
    note: "step 3機械ログ（16,369 bytes・sha256 df0654e233167a3d1dfa8f21bfe43c70813c00f8ecc87e5eff0af5d5f038dd4d）。クラスヒストグラム・hull次元・テンプレート毎閉形式係数表・異常メンバー識別入り。"
