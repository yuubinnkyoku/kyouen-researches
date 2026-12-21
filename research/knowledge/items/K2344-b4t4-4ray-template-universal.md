---
id: K2344
title: "定理（4-rayテンプレート族 (0,0),(0,1)^b,(1,1),(1,2)^b,(1,1),(1,2)^e,(2,2),(2,3)^e の全称記号証明・K2331分解3 quasi ray中第3本(2,1)=K2342 quasi #3の完全定理化・系列初のオフ格子singleton定理）: 任意のくさび b>=e+1>=2（census格子関係 c=b・g=e を族の定義として採用・K2335 precedent）, m>=m0=2b+2e+9（K2331 step 5のdomain law 9+2b+2eと一致）で文法 T(b,e) が W(m) 上で完走（skipなし）し G'(b,e,m)=((-1-b,-b),(1-e,2-e),(4,m-5-2b-2e),(m-3-2b-2e,4m)) に厳密到達すること。総incは (4b+4e+8)m-(2b^2+8be+2e^2+14b+22e+24)（prefix部はK2341の6-ray prefixをL1-L7として自己完結に再証明・尾はL8 push (2,2) inc 2m-12-4b-2e・L9 push (2,3) t=0..e-2 inc 2m-12-4b-2e（t非依存）・L10最終push (2,3) t=e-1——全ステップinc>=4）。cap差が系列3例目の完全非分解形 20m-inc=2[(6-2b-2e)m+Q]（Q=b^2+4be+e^2+7b+11e+12・b方向判別式12e^2+12e+1はQ上非平方——K2337/K2339に続く3例目）だがe=1スライスは Q(b,1)=(b+3)(b+8) に分解し、K2342のcomputed e=f=1スライス（quasi #3のinc=(4b+12)m-2(b+3)(b+8)・m0=2b+11・G'端点）が全称昇格（スライス依存因数分解は系列初のパターン）。帰結: 2b+2e<=6 はちょうど1ペア (2,1) のみで全 m>=m0 で可視（不滅——cap差は定数100・傾き0。一行全称代数+ペア毎oracle）、2b+2e>=7 は m<=Q/(2b+2e-6) まで可視で death_m=floor(Q/(2b+2e-6))+1（K2330 R5死亡法則のこのテンプレートでの全称証明・m0<=110の全windowedペアで死亡点厳密検証済み）。window分類（D3b全称整数代数）: Gfun(b,e)=Q-m0(2b+2e-6)=-3b^2-4be-3e^2+b+5e+66 とおくと window=[m0,m0+floor(Gfun/(2b+2e-6))]・非空⟺Gfun>=0。Gfunはbについて（増分-6b-4e+2<0）・くさび上eについて（増分-4b-6e+4<0）厳密減少で、Gfun(5,1)=-22<0 が b>=5 を全滅させ、b∈{2,3,4}の厳密表から windowedペアはちょうど3本（(3,1) 長さ17・(3,2) 長さ5・(4,1) 長さ3）で、1点windowは全称的に存在しない（最近傍 (4,1) は Gfun=2D）。よってテンプレートのオン格子 m<=110 census足跡は4グループ（1 quasi+3 windowed ray）に確定し、オフ格子2 singleton（OL定理）と合わせてpublished b4-logのテンプレート6グループと厳密一致。HEADLINE 1（quasi ray第3本の完全定理化・3本完結）: quasi (2,1) グループ（K2342 quasi #3・groups[55]・mlo=13・mhi=110・holes=[14]・inc=[20,-100]・n_ray=96）の (a) anomalous prefix（m=13=m0-2）はちょうどE1b regime-exit状態 P(2,1,13)=((-3,-2),(0,1),(3,51),(53,53)) でinc 258（E1c2恒等式: P-total == INC'+6m+4b+4e+8——2つの退化ケース（e=1: L8 pushがblock2を空化・e>=2: t=e-2 pushがblock3を空化）の退化incは恒等的にregime値2e+2で、最終pushのみ逸脱 inc 8m+2e-4）、published b4-log.jsonのanomalous_prefixレコードと状態・incがbyte-equal（replay検証済み）。(b) prefixが(2,1)のみであることも全称証明: f(b,e)=cap(m0-2)-P-inc=-6b^2-8be-6e^2-6b+2e+58 はbについて（増分-12b-8e-6<0）・eについて（増分-8b-12e+2<0）厳密減少、f(2,1)=2>=0・f(3,1)=-42<0 → P prefixのcensus可視は(2,1)のみ（D3b(vii)・R2bで66中1ペアと確認）。(c) hole（m=14=m0-1）はちょうどE1 3-block edge（最終pushが4ブロックsingleton [4,4]を消滅させ4ブロック宇宙の外）で、最後のinc 2e+4 == 2m-12-4b-2e at m0-1 が恒等式（E1c）のため総incはray法則上（(2,1): 180=20*14-100——hole状態はinc-on-law・R2bで66中4ペア（ちょうどray可視4ペア）可視）。(d) ray本体は[m0,110]（n_ray=96=110-m0+1）、census端法則 mlo(ray)==m0 は構造的（E2/W2）。(e) 新規: m0-3層の全称分類（E3a-E3e）——e=1はx==y停滞（恒等式 m0(b,1)-3=2b+8 がちょうどK2341のm0(b,1)——e=1サブ族のm0-3は6-ray族のm0そのもの）、e>=2は2つのexit push（各inc 8m+2e-6）で完走するがcap差 6b^2+8be+6e^2+18b+10e-12 がb（増分12b+8e+24）・e（増分8b+12e+16）について厳密増加で角落点(3,2)=188>0よりm0-3層は全称不可視（R2b: 55中0ペア）。これにより3 quasi ray（F1=K2343・F2=K2341・F3=本項）がすべて全称定理化し、K2342均一性テーゼ（prefix@m0-2+hole@m0-1+ray@m0・quasi/clean二分=prefix可視性）の3族すべてが全称確定——K2331分解のquasi ray問題が完結。HEADLINE 2（系列初のオフ格子singleton定理・OL1-OL3）: K2338が4本のオフ格子singletonを族外開示したのと対照的に、本項ではcensusの2オフ格子singletonが定理に昇格。任意のくさび(b,e)（e>=2）と 1<=f<=e-1 に対し、オフ格子文法 (0,1)^b,(1,2)^b,(1,2)^e,(2,2),(2,3)^f がコーナー m=2b+e+f+8 で完走し（最終push t=f-1が4ブロックsingleton [4,4]を消滅・inc 2f+4==regime・OL1c）4ブロックコーナー状態 ((-1-b,-b),(1-e,1-e),(2-f,2-f),(5,4m)) に到達（OL1・no-mergeリンクはd_minus_s——singleton (2-f,2-f) のblock1へのmergeはちょうどf=eでこれがオン格子L10: オフ格子コーナー定理とオン格子定理は同一merge恒等式を格子関係f=e/f<=e-1で分割）、コーナー総inc=6b^2+4be+4bf+2e^2+2ef+2f^2+34b+14e+12f+40（OL2・記号）、可視性関数 V(b,e,f)=-6b^2-4be-4bf-2e^2-2ef-2f^2+6b+6e+8f+120 はb・e・fについて厳密減少で V(5,2,1)=-54（b>=5全滅）・V(4,3,1)=-16（b=4・e>=3全滅）の2 killにより可視コーナーはちょうど (3,2,1)（V=54・m=17・inc 286）と (4,2,1)（V=6・m=19・inc 374）の2本——published b4-logの2オフ格子singletonと状態・incがbyte-equal（R2c有限sweep: 2,690完走・0 biconditional違反・220コーナー状態byte-equal・ボックス内可視4ブロック完走はちょうにこの2点・R3でpublished記録とbyte-equal・replay検証済み）。新技法: (1) 尾(2,3)^eループのno-mergeリンクが新リンク種e_minus_t（K2338 d_minus_sの双対——wandering singleton (1-t,1-t) がblock1のHI 1-eにmergeする型・mergeはt=e-1でTIGHT恒等式 2-e=(1-e)+1・L10定義域m>=m0はmargin 0でTIGHT・系列のリンク種はr_minus_s/d_minus_s/e_minus_t/merge-every-step（K2343）の4種に）。(2) くさびは四重に構造的（W2+D4b: G'妥当性gap b+1-e>=2（m非依存）・L7 prefix no-mergeがちょうどe=b・L9ループ範囲t<=e-2がr_minus_sリンク内でマージンb-e+2>=3・L10 block-0 no-mergeがちょうどb=e-1）。(3) m=m0-1=2b+2e+8では4ブロックsingleton [4,4]消滅の3ブロック状態 ((-1-b,-b),(1-e,2-e),(5,4m)) に完走（E1・最後のinc 2e+4・E1c恒等式でhole状態はinc-on-law）、m=m0-2=2b+2e+7では停滞せず（E1b・K2336/K2338/K2340/K2341型）2ケースがSに収束し最終push inc 8m+2e-4でregime exit Pに到達。G'が妥当なブロック状態なのは m>=2b+2e+9 のときかつそのときに限り（E2: block2長恒等式 m-2b-2e-9）かつくさび b>=e+1 のときかつそのときに限り（W2——censusくさびは構造的定理。K2331 step 5のcensus端法則 mlo==m0 が構造的帰結・quasiのray本体にも拡張）。"
kind: proposition
status: proved
date: 2026-12-14
topics: [s0-parabola-moment-curve, b4-leftover, family-template, universal-proof, census-visibility, death-law, census-edge-law, window-classification, quasi-ray-structure, non-factored-cap-algebra, slice-dependent-factorization, off-lattice-singleton-theorem, e-minus-t-link, anomalous-prefix-theorem]
aliases: [b4t4-4ray-template-universal, 4-ray-template-proof, quasi-ray-third-theoremized, off-lattice-singleton-theorem, l3-b4t4-1700z]
relations:
  - type: extends
    target: K2331
    note: "K2331 step 2が特定した第9位テンプレート（6グループ=3 clean ray+1 quasi ray+2オフ格子singleton・可変count (b,c,e,g)・hull座標でcensus格子関係 c=b・g=e）の全称証明。step 3の閉形式inc=(4b+4e+8)m-(2b^2+8be+2e^2+14b+22e+24)とstep 5のdomain law m0=9+2b+2e が本項で記号証明された（fit→proof昇格）。step 5のcensus端法則 mlo==m0 はblock2長恒等式 m-2b-2e-9 の構造的帰結。これにより226 clean ray中166 ray（9/45テンプレート・残36）が証明済みに、3 quasi ray中3本がすべて定理化（quasi ray問題完結）。"
  - type: extends
    target: K2330
    note: "K2330 R5の死亡法則がこのテンプレートでは全称証明の帰結（20m-inc=2[(6-2b-2e)m+Q] から death_m=floor(Q/(2b+2e-6))+1）。K2331 step 2の146/146観測のこのテンプレート分（3 windowed ray）が証明済みに。"
  - type: depends_on
    target: K2318
    note: "証明機械は0930zキットの pair_push_family.py（MP多項式環・Dom/Oracle corner-substitution・sym_apply_poly・Faulhaber sum_shift・norm_state）を使用（pin済みblob・相対import）。prefix部L1-L7はK2341 verifierから自己完結に再証明。DomW（くさび）・DomOL（オフ格子コーナー・f:=1+S'置換）はpublished Domのサブクラス（published blobは無変更）。"
  - type: depends_on
    target: K2310
    note: "Theorem VIS のcensus意味論（inc=状態量・可視性⟺inc<=cap 20m）の上に可視性主張を置く。全ステップinc>=4が機械検証済みのため累積incは単調増加。"
  - type: related
    target: K2342
    note: "K2342のcomputed e=f=1スライス（quasi #3=groups[55]の閉形式 inc=(4b+12)m-2(b+3)(b+8)・m0=2b+11・G'端点・prefix可視f(b)=-6b^2-14b+54）が本項のe=1メンバーとして全称昇格。cap差のe=1スライス因数分解 (b+3)(b+8) はスライス依存因数分解（一般には非分解）という系列初のパターン。K2342均一性テーゼのF3側が全称確定し、3族すべて（F1/F2/F3）がprovedに。"
  - type: related
    target: K2341
    note: "本テンプレートのprefix部はK2341の6-rayテンプレートそのもの（(0,0),(0,1)^b,(1,1),(1,2)^b,(1,1),(1,2)^e）で、L1-L7を自己完結に再証明して流用。E1b regime-exit状態PはK2341のXと同型（最後のinc 8m+2e-4 vs K2341の8m+2e-2）。e=1サブ族のm0-3停滞は恒等式 m0(b,1)-3=2b+8=K2341のm0(b,1) で説明される。"
  - type: related
    target: K2343
    note: "3 quasi rayの定理化がF1（K2343）+F2（K2341）+F3（本項）で完結。quasi/clean二分=prefix可視性（狭義減少の可視性関数・非負根は唯一）が3族すべてで全称確定。"
  - type: related
    target: K2338
    note: "新リンク種e_minus_tはK2338 d_minus_sの双対（singletonがblock LOにmergeする型 vs block HIにmergeする型）。K2338が4オフ格子singletonを族外（R4有限開示）としたのと対照的に、本項は2オフ格子singletonをOL1-OL3で定理化（系列初）——オフ格子コーナーとオン格子L10が同一merge恒等式を格子関係で分割する構造。"
  - type: related
    target: K2333
    note: "K2333のimmortal census（83本）への寄与は0本（本テンプレートの(2,1)はquasi kindで83 clean immortalには含まれず、3 clean rayは全てwindowed）。累計62/83のまま。"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t4-universal-1700z-20261214/scripts/l3_b4t4.py
    role: verifier
    note: "証明スクリプト（B4T4PROOF_OK checks=228、2回実行byte-identical、<1秒）。L1-L10段階補題（4変数MP環(m,r,d,s)=(m,b,e,t)・corner oracle・prefixループはpublished r_minus_sリンク・尾ループは新リンク種e_minus_t・L10 mergeはTIGHT）・W1/W2くさび補題（四重に構造的）・E1/E1c/E1b/E1c2/E2 edge補題（E1は4ブロックsingleton [4,4]消滅の3ブロック状態・E1cでhole状態はinc-on-law・E1bは2ケース収束S→regime exit P・NO stall・E1c2でP-total==INC'+6m+4b+4e+8）・E3a-E3e m0-3層の全称分類（e=1停滞はK2341 m0恒等式・e>=2は全称不可視）・OL1/OL1c/OL2/OL3オフ格子コーナー定理（系列初・DomOL）・D1-D4恒等式・D3 cap代数（非分解Q+e=1スライス因数分解+1ペア不滅oracle+一行全称代数）・D3b window分類整数代数（Gfun減少性+Gfun(5,1) kill+b∈{2,3,4}厳密表・1点window全称的非存在・(vii) anomalous-prefix可視性関数fの単調性とf(2,1)/f(3,1)切断）・windowedペア死亡点sweep・R1 replay 2,244点+R1b edge/exit/layer 66+66+55+11点・R2 census biconditional 20,200点（可視121状態・可視ペアちょうど4・D3bと一致・0不一致）・R2b edge census biconditional（P prefix可視は66中1ペア(2,1)のみ・E1 hole状態は4ペア可視でinc-on-law・E3層は55中0ペア）・R2cオフ格子有限sweep（2,690完走・220コーナーbyte-equal・可視4ブロック完走はちょうど(3,2,1)@17と(4,2,1)@19）・R3 published b4-logとの6グループtie-in（3 ray+1 quasi+2 singleton・anomalous prefixはE1b P(2,1,13)とbyte-equal・inc 258・0 first-relation違反）・R4 off-lattice probe 348文法。依存はpin済みpublished blob（0930z q20_extract/pair_push_family/family_visibility/anchor_ladders、1145z b4-log.json）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t4-universal-1700z-20261214/output/b4t4_output.json
    role: output
    note: "機械ログ（定理サマリ・補題ログ34件・R1/R2/R2b/R2c/R3/R4統計・エピステミック開示入り）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t4-universal-1700z-20261214/output/l3_b4t4_stdout.txt
    role: output
    note: "stdoutログ（notes・checks 228・B4T4PROOF_OK終端行）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t4-universal-1700z-20261214/README.md
    role: document
    note: "主張・2つのHEADLINE（quasi #3完全定理化・3本完結／系列初のオフ格子singleton定理）・e_minus_tリンク・スライス依存因数分解・四重構造くさび・edge構造（E1/E1c/E1b/E1c2/E3層）・証明構成・合成マージン表・有限tie-in開示・再生手順。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t4-universal-1700z-20261214/MANIFEST-sha256
    role: document
    note: "キット5ファイル+依存pin 5本（0930z scripts 4本・1145z b4-log.json）のsha256。"
---

## 命題

冒頭titleのとおり。対象はK2331が4ブロックleftoverの226 clean ray+3 quasi ray+26 singletonを45族テンプレートに集約したうちの第9位族（6グループ=3 clean ray+1 quasi ray+2オフ格子singleton）。文法は push-chain 形式: seed (0,0)、(0,1) を b 回、(1,1)、(1,2) を b 回、(1,1)、(1,2) を e 回、(2,2)、(2,3) を e 回。族の定義はcensus hull座標 (b,c,e,g) についての格子関係 c=b・g=e（K2335のc==bと同じ認識論的位置づけ・off-latticeはR4有限probeで開示、ただしg=f<=e-1のオフ格子はOLコーナー定理の対象）。定義域はくさび b>=e+1>=2（W2+D4bにより四重に構造的定理）。本項の中心的な新規性は2つ: (1) K2331分解の3 quasi rayのうち第3本 (2,1)（=K2342 quasi #3）が完全定理化され、3 quasi rayの定理化が完結したこと、(2) censusの2オフ格子singleton (3,2,1)@17・(4,2,1)@19 がコーナー定理（OL1-OL3）として全称証明されたこと（系列初のオフ格子singleton定理。K2338は4本を族外開示していた）。

## 新構造

- **quasi ray第3本の完全定理化と3本完結**: anomalous prefix（m0-2）はE1b regime-exit状態Pとbyte-equal（incはE1c2恒等式で精確予言・(2,1)で258）、hole（m0-1）はE1 3-block edgeでE1c恒等式によりinc-on-law（(2,1)で180=20*14-100）、ray本体は[m0,110]（端法則 mlo==m0 が構造的）、prefixの一意性がf単調性定理（D3b(vii)）で全称証明。F1（K2343）・F2（K2341）・F3（本項）の3族すべてでK2342均一性テーゼが全称確定し、quasi/clean二分=prefix可視性がK2331分解の全quasi rayに対して定理になった。
- **m0-3層の全称分類（新辺型）**: e=1ではm0-3でx==y停滞するが、これは恒等式 m0(b,1)-3=2b+8=K2341のm0(b,1) による（e=1サブ族のm0-3は6-ray族のm0そのもの=K2341 E2閾値）。e>=2では2つのexit pushで完走するが、cap差がb・eについて厳密増加（増分12b+8e+24・8b+12e+16）で角落点(3,2)=188>0のため全称不可視（E3e）。K2342が観測した「quasi #3のみのm0-3 skip」が構造的に説明された。
- **系列初のオフ格子singleton定理（OL1-OL3）**: オフ格子文法（c=b・g=f<=e-1）がコーナーm=2b+e+f+8で完走し、コーナー状態・総inc（OL2閉形式）・可視性関数V（b・e・f厳密減少+2 kill）がすべて記号証明され、可視コーナーがちょうどpublished 2 singleton（(3,2,1) inc 286・(4,2,1) inc 374）とbyte-equal。オフ格子コーナーとオン格子L10が同一merge恒等式（2-e=(1-e)+1）を格子関係f=e/f<=e-1で分割する構造で、オン格子定理とオフ格子定理が単一の証明装置に統合された。
- **新リンク種e_minus_t**: 尾(2,3)^eループのno-mergeリンク。wandering singleton (1-t,1-t) がblock1のHI端 1-e にmergeする型で、K2338 d_minus_s（LO端merge）の双対。系列のループリンク種はr_minus_s・d_minus_s・e_minus_t・merge-every-step（K2343）の4種となった。
- **cap代数のスライス依存因数分解（系列初のパターン）**: cap差は一般には非分解（判別式12e^2+12e+1非平方・K2337/K2339に続く3例目）だが、e=1スライスはQ(b,1)=(b+3)(b+8)に分解し、K2342のcomputedスライスが全称昇格。テンプレートの構造複雑度とcap代数の因数分解可能性の関係に「スライス依存」という新たな自由度が加わった。

## 先行結果との関係

- K2331 step 3の閉形式とstep 5のdomain law（m0=9+2b+2e）がこのテンプレートで全称昇格した。
- K2331 step 5のcensus端法則（mlo==m0）のこのテンプレート分がE2（block2長恒等式 m-2b-2e-9）で構造化された（quasiグループのray本体にも拡張）。
- K2342のF3 computedスライス（閉形式・m0・prefix可視性関数）がすべて全称定理へ昇格した。
- 死亡法則（K2330 R5・K2331 step 2の146/146観測）のこのテンプレート分3本が全称証明に含まれた。
- published b4-logのテンプレート6正準グループ（3 ray+1 quasi+2 singleton）はcensus可視集合（R2・可視ペアちょうど4）+OLコーナー定理と完全一致。1点windowは全称的に存在しない（最近傍(4,1): Gfun=2D）。

## 対象範囲

すべてのくさび b>=e+1>=2, m>=2b+2e+9（W(m) の定義域でm>=1）。量化は全称。座標系・census意味論は公開プロトコル（相対座標A=0、cap 20m、skip条件 x==y または x==y+2）に固定。m<m0 では G' は妥当な状態ではなく（E2）、m=m0-1 では3ブロック退化状態に完走し（E1・inc-on-law）、m=m0-2 では停滞せずregime exit状態Pに到達し（E1b）、m=m0-3 はe=1で停滞（K2341閾値恒等式）・e>=2で全称不可視に完走する（E3層）。off-wedge（e>=b）ではblock0/block1 gap b+1-e<=1 がm非依存にG'を不妥当化（W2）。off-latticeのうち c!=b は範囲外（R4有限開示: 348文法中264停滞・84族外完走・0がG'到達）。g=f（1<=f<=e-1）のoff-latticeはOLコーナー定理がコーナー点を全称決定し、非コーナー点はR2cのbiconditional有限sweepで開示。可視性はK2310のcensus意味論（cap 20m）に相対。

## 現在の根拠

機械検証済み証明（kit READMEの証明アーキテクチャ参照）:

1. 単一段階補題 L1-L10 はすべて4変数MP環（m,b,e,t・正確なFraction係数）上の機械検証（sym_apply_poly と Dom/Oracle corner-substitution、K2318/K2332/K2334-K2343テンプレート）。状態鎖 W→B(t)→E(t)→M1→N(t)→[prefix]→H(t)→G'。prefixループはpublished r_minus_sリンク、尾ループは新e_minus_tリンク、L10 mergeはTIGHT恒等式、L10定義域はm0でTIGHT（margin 0）。
2. inc総和は2経路で独立検証: D1望遠鏡（sum_shift/Faulhaber）とD2 norm恒等式。D2によりincが状態量であることが確定し、census所属が inc<=20m に還元される。
3. cap代数 D3: 20m-inc=2[(6-2b-2e)m+Q] が多項式恒等式（Qは一般非分解・e=1スライスは(b+3)(b+8)に分解）。2b+2e<=6の1ペア(2,1)は傾き0・切片2Q=100>0の定数gapで不滅（ペア毎oracle証明も併用）。2b+2e>=7の死亡点は恒等式の整数論として厳密（death_m=floor(Q/D)+1・m0<=110の全windowedペアで検証）。
4. D3b window分類（全称）: Gfun=Q-m0*D=-3b^2-4be-3e^2+b+5e+66。window=[m0,m0+floor(Gfun/D)]・非空⟺Gfun>=0。Gfunはb（-6b-4e+2<0）・くさび上e（-4b-6e+4<0）厳密減少、Gfun(5,1)=-22<0がb>=5を全滅、b∈{2,3,4}の厳密表からwindowedペアちょうど3本・1点windowの全称的非存在、および(vii) anomalous-prefix可視性関数 f=-6b^2-8be-6e^2-6b+2e+58 のb/e厳密減少性（増分-12b-8e-6<0・-8b-12e+2<0）と f(2,1)=2>=0・f(3,1)=-42<0 によるprefixの(2,1)一意性。
5. E3層（全称）: e=1停滞のK2341閾値恒等式 m0(b,1)-3=2b+8、e>=2の2 exit pushとE3d総inc、E3e cap差 6b^2+8be+6e^2+18b+10e-12 のb/e厳密増加性（増分12b+8e+24・8b+12e+16）と角落点(3,2)=188>0による全称不可視。
6. OLコーナー定理（全称）: OL1 コーナー完走と4ブロック状態（d_minus_sリンク・OL1c inc恒等式）、OL2 コーナー総incの記号閉形式、OL3 可視性関数Vのb/e/f厳密減少性とV(5,2,1)=-54・V(4,3,1)=-16の2 killによる可視コーナー完全決定（(3,2,1) V=54・(4,2,1) V=6）。
7. 有限tie-in（computationとして開示）: R1 公開q20_extract.sym_applyによるreplay grid 2,244点（くさび b∈[2,12], e∈[1,min(b-1,11)], m∈[m0,m0+30]∪{200,500,1000}・完走・状態・ステップinc・総inc・norm望遠鏡・0不一致）+R1b edge 66点（m0-1で3ブロック状態到達・inc-on-law）+exit 66点（m0-2でregime exit状態P到達・総inc==INC'+6m+4b+4e+8・NO stall）+m0-3層55点+11停滞（e=1）、R2 公開q20_extract.bfsによるcensus biconditional 20,200点（m0<=110の全くさび(b,e)・m∈[m0,110]・所属⟺inc<=20m・BFS inc==閉形式・可視121状態・可視ペアちょうど4（D3bと一致）・0不一致。biconditional妥当性: 全pushがi<=jゆえy>x・inc>=4で文法pathは単調・r(X)=inc(X)）、R2b edge census biconditional（P状態は66中1ペア(2,1)のみ可視・D3b(vii)と一致・E1 hole状態は4ペア可視でinc-on-law・E3層は55中0ペアでE3eと一致）、R2cオフ格子有限sweep（くさびbox・2,690完走・210停滞・0 biconditional違反・220コーナー状態byte-equal・可視4ブロック完走はちょうど(3,2,1)@17と(4,2,1)@19・開示観測: (3,2,1)文法の5ブロック状態m∈[18,25]が8点census可視だがpublished抽出では他canon携帯・4ブロック宇宙の外）、R3 published b4-log.jsonとのtie-in（6正準グループ・3 rayはmlo==m0 3/3・inc==閉形式・mhi==予言・連続・holeなし・quasi (2,1)はmlo==m0-2・holes==[m0-1]・n_ray==96==110-m0+1・anomalous_prefixはE1b P(2,1,13)と状態・inc byte-equal（replay検証）・2 singletonはOL2閉形式とbyte-equal（replay検証）・可視(b,e)集合と完全一致・0 first-relation違反）、R4 off-lattice probe 348文法（c!=b or g>e・264停滞・84族外完走・0がG'到達）。

## 限界

- 合成帰納はREADMEに明示した人間が読む議論（各段階は機械検証済みだが、合成自体は証明支援系で形式化していない）。
- 可視性双条件の「inc<=cap ⟺ census所属」方向は公開bfsコードの予算完全性という意味論的議論に依存（K2332 S2・K2334-K2343 R2と同じ開示）。
- 対象はこの1テンプレート（オン格子f=e族+オフ格子コーナーf<=e-1）のみ。83本のimmortal rayの残り21本（他36テンプレート相当）・26 singletonのうち本テンプレート以外の24本は未証明。immortality conjecture全体はopen。
- off-latticeのうち c!=b は本項の範囲外（有限実験で開示済み）。OLコーナー定理はコーナー点のみを全称決定し、非コーナーのoff-lattice完走はR2cの有限sweepとして開示。
- 可視性はK2310のcensus意味論（cap 20m）に相対。
- 11×11空盤はUNKNOWN、verdicts不消費、check.py/build.py未実行（repo checkoutなし・fast-lane慣例・開示）、実行環境はscheduled taskでユーザーPCに到達不可。
