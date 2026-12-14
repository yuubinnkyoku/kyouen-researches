id: K2331
title: "命題（4ブロックleftoverの完全なアフィンm-ray分解）: K2314の4ブロック残差leftover（10,419状態・255正準グループ・m<=110・cap 20m）について、census 26,954・dump 12,978・6族被覆2,559・K2313ラダー点1,500・DZ q=0（376メンバー・可視2）までの全会計をスクラッチ再現（全MATCH）した上で、255グループ＝226 cleanアフィンm-ray＋3 quasi ray（異常prefix 3メンバー）＋0 non-affine複数メンバーグループ＋26 singletonに完全分解されること（rayメンバー10,390・sporadic 29・sporadic m∈[1,36]・ray span内m-holes 3・push-chain形式254/255・違反はgrammar [(0,0),(0,2),(0,3)]のみ）。各clean rayはstate端点・incのm-アフィンスchemaを持ち、末尾2点フィットが全メンバーで厳密に成立する。新事実: (1) DZ q=0（K2328）のcap-20m可視2メンバー（(w,p)=(1,1)@m=2・inc=36、(2,1)@m=5・inc=100）は4ブロックdumpかつleftover内に位置する（K2328/K2329は3ブロック67側の位置のみを確定していた）;(2) 証明済み全族（6ラダー・K2313・DZ q=0）に一切被覆されないleftoverは9,881状態;(3) m=110で生存する83 ray（229 ray中）はm∈[111,115]の全mでcanonが存在し、in-window アフィンスchemaがstate・incとも点毎に厳密一致する（死・不一致0。K2330 R4のm>=111安定化と独立に整合する4ブロック側probeであり、普遍主張ではない）。会計開示: K2313 dump内1,500（P7 MATCH）・6族とのunion 3,095はK2314 T6の3,097と2点差（K2314-README開示済みの両ladder列挙間の差異・両値記録・いずれの主張にも影響なし）。C2のraw 3ブロックno-template残差2,529はresidue-67パイプラインの入力側であり、published 173はL3族被覆減算後。〔2026-12-14 step 2追記〕229 rayはrun-collapse後のpair列で45個の族テンプレートに集約されること（最大テンプレート(0,0),(0,1),(1,1),(2,2)が67 ray・inc傾き8..34・上位8テンプレートで164/229を担当——族化workloadは226個のray毎証明ではなく約45個のテンプレート証明）、inc傾き>20の146 windowed rayが全てK2330 R5のdeath law式 death_m=floor(-b/(a-20))+1 どおりの点で死亡すること（146/146 EXACT・0違反・4ブロックleftover側からの独立交差検証）、m=110生存とimmortal（傾き<=20）の完全二分（生存83 rayは全てimmortal・windowedの110生存は0——C8 probe生存者がちょうどimmortal rayであることの説明）。〔2026-12-14 step 3追記〕44 clean-rayテンプレートのうち可変run countを持つ22テンプレート（single-member 22を除く全て）で、全schema係数（state端点傾き・切片・inc傾き・切片）が可変countの次数<=2多線形閉形式で厳密に表されること（deg2 11・deg2-loo 1・deg2ns 8・lin 2・被覆204/226 clean rayメンバー・no-exact-form 0。例: 67 rayテンプレート(0,0),(0,1),(1,1),(2,2)は可変count (b,d)について inc=(4+2b+2d)m+(-4-2b-6d-2bd-2d^2) が全67メンバーで厳密一致）。可達count集合はアフィン従属（位置1,3,5が常に同値等）のため、fitは整数hull座標系で実行。唯一cascadeに抵抗した9メンバーテンプレート(0,0),(0,1),(1,1),(1,2),(1,1),(1,2),(1,1),(1,2),(1,1),(2,2)はleave-one-outで解決: 1メンバー（可変count全て1）がmerge退化異常（block2 hi端点が通常のf+3でなく1）であり、残り8メンバーはdeg2厳密形式（rank不足だが整合——係数ベクトルは非一意だが8点全て点毎検証済みの有効証明書）。閉形式はcensus可達メンバー（m∈[1,110]＋C8 probe範囲）で検証されたものであり、m・countに関する普遍性は記号grammar-replay証明待ち（K2332のpush-chain普遍証明が同方針の最初の成果）。〔2026-12-14 step 4追記〕step 3閉形式のbox検証（b4_boxverify.py・4,021,737検査・2回実行byte-identical・~35秒）: (1) 226 clean ray全てを文法replay（pin済みsym_apply）で零から再導出し、10,087メンバー状態全てが保存schema（state・累積inc）と厳密一致——C6 schemaの独立再証明。(2) 22フィットテンプレート×可変count box（各次元[1, max(12, census_max+4)]・上限20）×m∈[1,150]の直接replay: state閉形式が144,986状態で厳密一致（HARD不一致0・残る76,761は予測block配置が退化〔lo>hi・非sort-disjoint〕する小m域の構造不一致のみ）。(3) 重要修正: step 3のfit inc多項式はlattice-restricted証明書——可達count格子上でのみ正しく、boxの47,102点でstate一致かつincのみ外挿誤差（例: deg2-looテンプレートで+2）。真の普遍incは状態関数 inc=norm(state)−norm(W(m))（各stepの2(y−x)+2がtelescope）でstate形式から導出される。可達格子が可変count空間で全次元のテンプレート（67 ray deg2等）はbox全体でincまで外挿一致。(4) m∈[111,150]にcensus可視（inc<=20m）のbox状態3,320（既存census窓外の新領域）うち2,880がstate-exact（2,800 full）・440はdomain端のmerge退化・HARD 0。証明目標の更新: state形式の記号grammar-replay証明とincの導出化。〔2026-12-14 step 5追記〕自然定義域法則（b4_domain.py・399,952検査・2回実行byte-identical）: (1) 全22フィットテンプレートで、state閉形式の予測が非退化（lo<=hi・sort-disjoint）かつreplay一致となる最小m（m0）が可変countの厳密線形形式 m0=c0+Σci·vi で表されること（box sampling違反0。例: 67 rayテンプレート m>=b+2d+5・30 rayテンプレート m>=7+2b+2d・18 rayテンプレート m>=5+b+d。係数は0..4の小非負整数でper-pair寄与則を示唆）。(2) census端法則: フィットテンプレートのcensusメンバー204 ray全てで rayの最初のメンバーm（mlo）がm0(counts)と厳密一致（204/204・例外0）——schemaの妥当定義域[m0,∞)とcensus可視域は下端を共有し、上端は可視性死亡（step 2 D2のdeath law）。この2法則が記号grammar-replay証明の最初の補題目標。〔2026-12-14 step 6追記〕step 2が特定した最大テンプレート(0,0),(0,1)^b,(1,1),(2,2)^d（67 ray）がK2334で全称記号証明されたこと（全b,d>=1・m>=b+2d+5で文法完走・F(b,d,m)厳密到達・step 3閉形式inc=(4+2b+2d)m+(-4-2b-6d-2bd-2d^2)の多項式恒等式化・b+d<=8の28ペア不滅・b+d>=9の死亡点death_m=floor((2+b+3d+bd+d^2)/(b+d-8))+1の全称決定・step 5のcensus端法則mlo==m0がblock2長恒等式m-b-2d-5の構造的帰結）。系としてテンプレートのm<=110 census足跡は69正準グループ（67 ray＋2 singleton (b,d)=(4,10)@m=29・(1,15)@m=36、ともにdeath=m0+1の1点可視windowed ray）に完全確定。〔2026-12-14 step 7追記〕第2位のテンプレート(0,0),(0,1)^b,(1,1),(1,2)^b,(1,1),(2,2)^d（30 ray・census格子関係 c==b を族の定義として採用）がK2335で全称記号証明されたこと（全b,d>=1・m>=2b+2d+7で文法完走・F(b,d,m)=((-1-b,-b),(1,d+1),(d+3,m-2b-d-4),(m-2b-d-2,4m))厳密到達・step 3閉形式inc=(6+4b+2d)m+(-2b^2-4bd-2d^2-10b-10d-12)の多項式恒等式化・2b+d<=7の9ペア不滅・2b+d>=8の死亡点death_m=floor((b+d+2)(b+d+3)/(2b+d-7))+1の全称決定・step 5のcensus端法則mlo==m0がblock2長恒等式m-2b-2d-7の構造的帰結・(1,2)ループの条件付きmergeをDom r_minus_sリンクで初解決・1点可視windowの全称的非存在（D3b整数代数）により足跡はちょうど30 ray・0 singleton）。これにより226 clean ray中97 ray・83 immortal ray中37 rayが証明済みに。〔2026-12-14 step 8追記〕第3位のテンプレート(0,0),(0,1)^b,(1,1),(1,2)^d（18 ray・くさび形定義域 1<=d<=b-1）がK2336で全称記号証明されたこと（全b>=2, 1<=d<=b-1, m>=b+d+5で文法完走・F(b,d,m)=((-1-b,-1-b),(-d,-d),(2,m-3-b-d),(m-1-b-d,4m))厳密到達・step 3閉形式inc=(2b+2d+4)m+(-2bd-4d-2b-4)の多項式恒等式化・cap差の因数分解形20m-inc=2[(8-b-d)m+(b+2)(d+1)]・b+d<=8の12ペア不滅（傾き・切片の一行全称代数+ペア毎oracle）・b+d>=9の死亡点death_m=floor((b+2)(d+1)/(b+d-8))+1の全称決定・window分類（G=(b+2)(d+1)-(s-8)(s+5)がくさび上で凹2次式かつbについて厳密減少、corner負値でs>=12全window空、s∈{9,10,11}厳密表）によりwindowedペアちょうど8本・1点windowちょうど2本(8,2)@m=15,(6,5)@m=16（ともにG=0で可視点は定義域端m0そのもの・inc(m0)==20m0厳密一致）・足跡18 ray（12 immortal+6 windowed）+2 singleton=20正準グループ確定（published b4-logの2 singletonがcap代数の構造的帰結と確定）・くさび関係d<=b-1がW2（d>=bならblock0/block1 gap b+1-d<=1でFはいかなるmでも不妥当）により構造的定理に昇格——step 7のc==b有限開示と対照的な認識論的向上・m=m0-2でも停滞せずregime exit（E1b・最後のinc 8m+2d））。これにより226 clean ray中115 ray・83 immortal ray中49 rayが証明済みに。〔2026-12-14 step 9追記〕第4位のテンプレート(0,0),(0,1)^b,(1,1),(1,2)^b,(1,1),(1,2)^b,(1,1),(2,2)^e（15 ray・census格子関係 c=d=b を族の定義として採用・K2335 precedent）がK2337で全称記号証明されたこと（全b,e>=1・m>=3b+2e+9で文法完走・F(b,e,m)=((-1-b,1-b),(2,2+e),(4+e,m-5-3b-e),(m-3-3b-e,4m))厳密到達・step 3閉形式inc=(8+6b+2e)m+(-6b^2-6be-2e^2-24b-14e-24)の多項式恒等式化・cap差が因数分解形でなく 20m-inc=2[(6-3b-e)m+(3b^2+3be+e^2+12b+7e+12)]（切片は有理数上分解不能——斉次2次部の判別式-3が非平方。K2334/35/36の因数分解型と対照的な初の非分解型cap代数）・3b+e<=6の3ペア(1,1),(1,2),(1,3)不滅（傾き16,18,20・一行全称代数+ペア毎oracle）・3b+e>=7の死亡点death_m=floor((3b^2+3be+e^2+12b+7e+12)/(3b+e-6))+1の全称決定・window分類（G=-6b^2-6be-e^2+3b+10e+66がbについて厳密減少、G(4,e)=-e^2-14e-18<0でb>=4全window空、b∈{1,2,3}厳密表）によりwindowedペアちょうど15本・1点windowちょうど3本(1,10)@m=32,(2,6)@m=27,(3,2)@m=22（G=3,0,1でsingletonのcap差は2Gと厳密一致: 634/640・540==540・438/440）・足跡15 ray（3 immortal+12 windowed）+3 singleton=18正準グループ確定（published b4-logの3 singletonがcap代数の構造的帰結と確定。K2334のdeath=m0+1型2本・K2335の0本・K2336のG=0型2本に続く4つ目のパターンはG>0型2本+G=0型1本の混在）・2つの(1,2)^bループが各々「非mergeループ(L4a/L7a)+最終merge(L4b/L7b)」で同一Dom r_minus_sリンクにより解決（条件付きmergeループの2回使用は初）・m=m0-1でblock2消滅の3ブロック状態へ完走（E1・最後のinc 4）・m=m0-2でx==y停滞（E1b・L9 margin t=e-2がちょうど0でtightに構造化）・step 5のcensus端法則mlo==m0がblock2長恒等式m-3b-2e-9の構造的帰結）。これにより226 clean ray中130 ray・83 immortal ray中52 rayが証明済みに。〔2026-12-14 step 10追記〕第5位のテンプレート(0,0),(0,1)^b,(1,1),(1,2)^d,(2,2),(2,3)^d（12 ray・census格子関係 c=f を族の定義として採用・くさび b>=d+1）がK2338で全称記号証明されたこと（全くさびb>=d+1>=2・m>=b+2d+7で文法完走・F(b,d,m)=((-1-b,-1-b),(-d,1-d),(3,m-b-2d-4),(m-b-2d-2,4m))厳密到達・step 3閉形式inc=(6+2b+4d)m-(d+1)(4b+2d+12)の多項式恒等式化・cap差がSEMI-FACTORED形 20m-inc=2[(7-b-2d)m+(d+1)(2b+d+6)]（切片は線形因数に分解するが括弧全体は分解しない——7-b-2dは切片を割らない（b=7-2dで切片(d+1)(20-3d)≠0・d=1で34）。K2334/35/36の完全分解型・K2337の完全非分解型に続く第3のcapパターン）・b+2d<=7の5ペア(2,1),(3,1),(3,2),(4,1),(5,1)不滅（傾き・切片の一行全称代数+ペア毎oracle）・b+2d>=8の死亡点death_m=floor((d+1)(2b+d+6)/(b+2d-7))+1の全称決定・window分類（G=-b^2-2bd+2b-3d^2+7d+55がbについて（増分-2b-2d+1<0）・くさび上dについて（増分-6d+4-2b<0）厳密減少、G(8,d)=-3d^2-9d+7<0でb>=8全window空、b∈{2..7}厳密表）によりwindowedペアちょうど7本・1点windowの全称的非存在（最近傍(5,3)はG=4=Dで長さちょうど2）・オン格子足跡12 ray（5 immortal+7 windowed）・オン格子singleton 0で確定——published b4-logのテンプレート16グループのうち4 singletonはc≠fのオフ格子（f=2<c・(4,3,2)@15,(5,3,2)@16,(6,3,2)@17,(5,4,2)@17）で族外（K2337の3 singletonが構造的オン格子帰結だったのと対照的な初のオフ格子singletonテンプレート）・(2,3)ループのno-mergeリンクがループ自身のカウントに相対（d_minus_s・DomWD——初のループ相対no-mergeリンク・最終mergeはt=d-1でtight恒等式）・くさび関係b>=d+1がW2により構造的定理（gap b+1-d<=1がm非依存）・m=m0-1でblock3消滅の3ブロック状態へ完走（E1・最後のinc 2d+4）・m=m0-2で停滞せず2ケースがY=((-1-b,-1-b),(-d,-d),(2-d,2-d),(4,4m))に収束してregime exit（E1b・最後のinc 8m+2d-2・marginはd=1/d=2/t=d-3でtight）・step 5のcensus端法則mlo==m0がblock2長恒等式m-b-2d-7の構造的帰結）。これにより226 clean ray中142 ray・83 immortal ray中57 rayが証明済みに。"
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
  - type: related
    target: K2334
    note: "step 2が特定した最大テンプレート（67 ray・可変count (b,d)）の全称記号証明（1240zキット・B4TPROOF_OK checks=11,489・2回実行byte-identical）。step 3の閉形式とstep 5の定義域法則がこのテンプレートで証明済みに昇格し、テンプレートのcensus足跡69グループ（67 ray＋2 singleton）が確定。残り44テンプレート（162 ray相当）は未証明。"
  - type: related
    target: K2335
    note: "step 2が特定した第2位テンプレート（30 ray・可変count (b,c,d)でcensus格子関係 c==b）の全称記号証明（1303zキット・B4T30PROOF_OK checks=5,570・2回実行byte-identical）。step 3の閉形式とstep 5の定義域法則がこのテンプレートで証明済みに昇格。足跡はちょうど30 ray（9 immortal+21 windowed・singleton 0——1点windowの全称的非存在がK2334の67-rayテンプレートと対照的）。残り43テンプレートは未証明。"
  - type: related
    target: K2336
    note: "step 2が特定した第3位テンプレート（18 ray・可変count (b,d)・くさび形格子関係 1<=d<=b-1）の全称記号証明（1315zキット・B4T18PROOF_OK checks=11,162・2回実行byte-identical）。step 3の閉形式とstep 5の定義域法則がこのテンプレートで証明済みに昇格。足跡は18 ray+2 singleton=20グループ（2つの1点windowはG=0型・inc(m0)==cap厳密一致で、K2334のdeath=m0+1型singleton・K2335の0 singletonと対照的な3パターン目）。くさび関係d<=b-1はW2により構造的定理（K2335のc==b有限開示と対照）。残り42テンプレートは未証明。"
  - type: related
    target: K2337
    note: "step 2が特定した第4位テンプレート（15 ray・可変count (b,c,d,e)でcensus格子関係 c=d=b）の全称記号証明（1400zキット・B4T15PROOF_OK checks=3,617・2回実行byte-identical）。step 3の閉形式とstep 5の定義域法則（m0=9+3b+2e）がこのテンプレートで証明済みに昇格。足跡は15 ray+3 singleton=18グループ（3つの1点windowは2本がG>0型・1本がG=0型の混在で、K2334のdeath=m0+1型・K2335の0本・K2336のG=0型に続く4つ目のパターン）。cap差がこのテンプレートでは有理数上分解不能（K2334/35/36の因数分解型と対照的な初の非分解型）。残り41テンプレートは未証明。"
  - type: related
    target: K2338
    note: "step 2が特定した第5位テンプレート（12 ray・可変count (b,c,d,f)でcensus格子関係 c=f・くさび b>=d+1）の全称記号証明（1430zキット・B4T12PROOF_OK checks=7,175・2回実行byte-identical）。step 3の閉形式とstep 5の定義域法則（m0=7+b+2d）がこのテンプレートで証明済みに昇格。足跡は12オン格子ray+4オフ格子singleton=16グループ（4 singletonはc≠fで族外・R4有限開示。K2337の3 singletonが構造的オン格子帰結だったのと対照的な初のオフ格子singletonテンプレート。1点windowは全称的非存在——最近傍(5,3)がG=4=Dの長さ2）。cap差はSEMI-FACTORED型（切片は分解・括弧全体は非分解）で、K2334/35/36の完全分解型・K2337の完全非分解型に続く第3パターン。(2,3)ループのno-mergeリンクd_minus_sは初のループ相対リンク。残り40テンプレートは未証明。"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-b4-residual-1145z-20261214/scripts/b4_build.py
    role: verifier
    note: "検証スクリプト（B4BUILD_OK checks=273、2回実行byte-identical、約1.2秒）。C1 census再現・C2 dump再現・C3 6族被覆・C4 K2313位置・C5 DZ q=0位置・C6 ray分解・C7 ヒストグラム・C8 beyond-window probe。依存はpin済みpublished blob（0930z q20_extract/family_visibility、0545z residual_ladders）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-b4-residual-1145z-20261214/README.md
    role: document
    note: "主張・手法（構造化であって被覆証明ではない）・273検査の内訳・2点差開示・再生手順。step 2（D1-D4）・step 3（F1-F3閉形式）・step 4（BV1-BV3 box検証）・step 5（D1-D3定義域法則）追記済み。"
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
    note: "キット11ファイルのsha256と依存pin（0930z q20_extract de8329e2・family_visibility 7dd6ffac、0545z residual_ladders 9ce771f6）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-b4-residual-1145z-20261214/scripts/b4_paramfam.py
    role: verifier
    note: "step 3検証スクリプト（B4FAM3_OK checks=297、2回実行byte-identical）。F1 可変count位置・固定関係・アフィンhull座標、F2 cascade fit（deg2→deg2ns→bilin→lin）＋leave-one-out異常検出、F3 閉形式係数表。入力はb4-log.json（本キットpin済み）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-b4-residual-1145z-20261214/output/b4fam3-log.json
    role: output
    note: "step 3機械ログ（16,369 bytes・sha256 df0654e233167a3d1dfa8f21bfe43c70813c00f8ecc87e5eff0af5d5f038dd4d）。クラスヒストグラム・hull次元・テンプレート毎閉形式係数表・異常メンバー識別入り。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-b4-residual-1145z-20261214/scripts/b4_boxverify.py
    role: verifier
    note: "step 4検証スクリプト（B4FAM4_OK checks=4,021,737、2回実行byte-identical、~35秒）。BV1 226 ray零から再導出・BV2 box直接replay検証・BV2-INC inc外挿誤差の検出と分類・BV3 窓外可視会計。入力はb4-log.json＋b4fam3-log.json（本キットpin済み）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-b4-residual-1145z-20261214/output/b4fam4-log.json
    role: output
    note: "step 4機械ログ（20,206 bytes・sha256 6881d1ea40d631fa213924e0edb028e6166bc7898bec2b1c12fa82977033db92）。テンプレート毎統計・inc-only例・hard不一致例入り。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-b4-residual-1145z-20261214/scripts/b4_domain.py
    role: verifier
    note: "step 5検証スクリプト（B4FAM5_OK checks=399,952、2回実行byte-identical）。D1 box内最小非退化一致m・D2 線形形式fit（違反0検査）・D3 census mloとの照合（204/204）。入力はb4-log.json＋b4fam3-log.json（本キットpin済み）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-b4-residual-1145z-20261214/output/b4fam5-log.json
    role: output
    note: "step 5機械ログ（8,951 bytes・sha256 4fc858cde6e779c65a5584dafa60ff97ad1c89e43ca7473b001d2b1e104f7c8b）。テンプレート毎定義域形式・mlo照合表入り。"
